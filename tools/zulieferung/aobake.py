"""Bake ambient occlusion (corner shadows) into glTF occlusionTexture, R channel of the metal/roughness texture,
read through a new second UV set (TEXCOORD_1). Same layout as ChatGPT's MOD-ECKENSCHATTEN-01 (Regel 10):
strength 0.96, reach 1.15 m. Positions, UV0, colours and node structure stay unchanged (vertices are only split at chart seams).

usage: python3 aobake.py in.glb out.glb [--rays 48] [--reach 1.15] [--dichte 40] [--max 1024] [--json report.json]
"""
import sys, io, json, math, re, argparse, time
import numpy as np
from PIL import Image
import xatlas
from embreex import rtcore_scene as rtcs
from embreex.mesh_construction import TriangleMesh
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from gio import GLB, Acc, prune_textures

SKIP = re.compile(r'Scheibe|Glas|glas|Opal|Schattenfuge|Auslagenlicht|Fensterglas', re.I)


def quat_mat(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def node_mats(j):
    W = {}
    def rec(i, P):
        n = j['nodes'][i]
        if 'matrix' in n: M = np.array(n['matrix']).reshape(4, 4).T
        else:
            M = np.eye(4); R = quat_mat(n.get('rotation', [0, 0, 0, 1])); S = np.diag(n.get('scale', [1, 1, 1]))
            M[:3, :3] = R @ S; M[:3, 3] = n.get('translation', [0, 0, 0])
        W[i] = P @ M
        for c in n.get('children', []): rec(c, W[i])
    for s in j.get('scenes', []):
        for r in s['nodes']: rec(r, np.eye(4))
    return W


def prim_list(g):
    j = g.j; W = node_mats(j); out = []
    for ni, n in enumerate(j['nodes']):
        if 'mesh' not in n or ni not in W: continue
        for pi, p in enumerate(j['meshes'][n['mesh']]['primitives']):
            if p.get('mode', 4) != 4: continue
            P = g.acc[p['attributes']['POSITION']].f()
            I = g.acc[p['indices']].raw.astype(np.int64) if 'indices' in p else np.arange(len(P))
            M = W[ni]; Pw = P @ M[:3, :3].T + M[:3, 3]
            Nn = g.acc[p['attributes']['NORMAL']].f()[:, :3] if 'NORMAL' in p['attributes'] else None
            if Nn is not None:
                Nw = Nn @ np.linalg.inv(M[:3, :3]).T; Nw /= np.linalg.norm(Nw, axis=1, keepdims=True) + 1e-12
            else: Nw = None
            out.append(dict(node=ni, mesh=n['mesh'], prim=pi, p=p, P=Pw.astype(np.float32), I=I.reshape(-1, 3), N=Nw, M=M))
    return out


def fib_hemi(n):
    k = np.arange(n) + 0.5
    r = np.sqrt(k / n); phi = k * math.pi * (3 - math.sqrt(5))
    return np.stack([r * np.cos(phi), r * np.sin(phi), np.sqrt(1 - r * r)], 1).astype(np.float32)  # cosine weighted


def raster(uv, I, P, N, size):
    """returns pixel index, world pos, shading normal, geometric normal for every covered texel"""
    W = size
    pix = uv * W - 0.5
    idx_l, pos_l, nrm_l, ng_l = [], [], [], []
    A = pix[I[:, 0]]; B = pix[I[:, 1]]; C = pix[I[:, 2]]
    for t in range(len(I)):
        a, b, c = A[t], B[t], C[t]
        x0 = max(int(math.floor(min(a[0], b[0], c[0]))), 0); x1 = min(int(math.ceil(max(a[0], b[0], c[0]))), W - 1)
        y0 = max(int(math.floor(min(a[1], b[1], c[1]))), 0); y1 = min(int(math.ceil(max(a[1], b[1], c[1]))), W - 1)
        if x1 < x0 or y1 < y0: continue
        d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(d) < 1e-12: continue
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        xs = xs.ravel(); ys = ys.ravel()
        l1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / d
        l2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / d
        l3 = 1 - l1 - l2
        e = -0.02
        m = (l1 >= e) & (l2 >= e) & (l3 >= e)
        if not m.any(): continue
        l1, l2, l3, xs, ys = l1[m], l2[m], l3[m], xs[m], ys[m]
        # clamp barycentrics so samples stay on the triangle
        L = np.clip(np.stack([l1, l2, l3], 1), 0, None); L /= L.sum(1, keepdims=True)
        i0, i1, i2 = I[t]
        pos = L[:, :1] * P[i0] + L[:, 1:2] * P[i1] + L[:, 2:] * P[i2]
        ng = np.cross(P[i1] - P[i0], P[i2] - P[i0]); ng /= np.linalg.norm(ng) + 1e-12
        if N is not None:
            nn = L[:, :1] * N[i0] + L[:, 1:2] * N[i1] + L[:, 2:] * N[i2]
            nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12
            if np.dot(nn.mean(0), ng) < 0: ng = -ng
        else: nn = np.repeat(ng[None], len(pos), 0)
        idx_l.append(ys * W + xs); pos_l.append(pos); nrm_l.append(nn); ng_l.append(np.repeat(ng[None], len(pos), 0))
    if not idx_l: return None
    idx = np.concatenate(idx_l); pos = np.concatenate(pos_l); nrm = np.concatenate(nrm_l); ng = np.concatenate(ng_l)
    # one sample per texel (last wins, like a z-less raster)
    _, keep = np.unique(idx[::-1], return_index=True); keep = len(idx) - 1 - keep
    return idx[keep], pos[keep].astype(np.float32), nrm[keep].astype(np.float32), ng[keep].astype(np.float32)


def trace(scene, pos, nrm, ng, rays, reach, seed=7):
    H = fib_hemi(rays)
    rng = np.random.default_rng(seed)
    n = len(pos); ao = np.zeros(n, np.float32)
    # tangent frames
    up = np.where(np.abs(nrm[:, 1:2]) < 0.9, np.array([[0, 1, 0]], np.float32), np.array([[1, 0, 0]], np.float32))
    t = np.cross(up, nrm); t /= np.linalg.norm(t, axis=1, keepdims=True); bt = np.cross(nrm, t)
    rot = rng.random(n).astype(np.float32) * 2 * math.pi
    cr, sr = np.cos(rot)[:, None], np.sin(rot)[:, None]
    t, bt = t * cr + bt * sr, -t * sr + bt * cr
    org = pos + ng * 0.004 + nrm * 0.002
    CH = max(1, 1500000 // rays)
    for s in range(0, n, CH):
        e = min(n, s + CH); m = e - s
        d = (H[None, :, 0:1] * t[s:e, None] + H[None, :, 1:2] * bt[s:e, None] + H[None, :, 2:3] * nrm[s:e, None])
        g = ng[s:e, None]
        dn = (d * g).sum(-1, keepdims=True)
        d = np.where(dn < 0.02, d - (dn - 0.02) * g, d)  # keep rays above the true surface
        d /= np.linalg.norm(d, axis=-1, keepdims=True)
        o = np.repeat(org[s:e, None], rays, 1)
        dist = scene.run(o.reshape(-1, 3).astype(np.float32), d.reshape(-1, 3).astype(np.float32),
                         dists=np.full(m * rays, reach, np.float32), query='DISTANCE').reshape(m, rays)
        dist = np.minimum(dist, reach)
        w = np.clip(1 - dist / reach, 0, 1) ** 0.6
        ao[s:e] = 1 - w.mean(1)
    return ao


def finish(size, idx, val):
    img = np.zeros(size * size, np.float32); msk = np.zeros(size * size, np.float32)
    img[idx] = val; msk[idx] = 1
    img = img.reshape(size, size); msk = msk.reshape(size, size)
    import cv2
    # light masked blur (denoise, stays inside charts thanks to the padding)
    k = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]], np.float32)
    num = cv2.filter2D(img * msk, -1, k, borderType=cv2.BORDER_REPLICATE); den = cv2.filter2D(msk, -1, k, borderType=cv2.BORDER_REPLICATE)
    sm = np.where(den > 0, num / np.maximum(den, 1e-6), 0)
    out = np.where(msk > 0, sm, 0); m = msk.copy()
    # dilate into the padding so bilinear filtering and mipmaps never pull in background
    for _ in range(10):
        num = cv2.filter2D(out * m, -1, np.ones((3, 3), np.float32), borderType=cv2.BORDER_REPLICATE)
        den = cv2.filter2D(m, -1, np.ones((3, 3), np.float32), borderType=cv2.BORDER_REPLICATE)
        grow = (m == 0) & (den > 0)
        out = np.where(grow, num / np.maximum(den, 1e-6), out); m = np.where(grow, 1, m)
    out = np.where(m > 0, out, 1.0)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--rays', type=int, default=48); ap.add_argument('--reach', type=float, default=1.15)
    ap.add_argument('--dichte', type=float, default=40.0); ap.add_argument('--max', type=int, default=1024)
    ap.add_argument('--staerke', type=float, default=0.96); ap.add_argument('--boden', type=float, default=None)
    ap.add_argument('--nur', default=None, help='regex: only these materials')
    ap.add_argument('--json', default=None)
    ap.add_argument('--zusatz', nargs='*', default=[], help='weitere GLB nur als Verdecker (gleiches Koordinatensystem)')
    ap.add_argument('--neu', action='store_true', help='vorhandene (grobe) Eckenschatten neu backen')
    ap.add_argument('--skip', default=None, help='regex: diese Materialien auslassen')
    a = ap.parse_args()
    t0 = time.time()
    g = GLB(a.inp); j = g.j
    PR = prim_list(g)
    mats = j['materials']
    # occluders: everything not alpha-blended, plus the ground
    V, F, off = [], [], 0
    for q in PR:
        if mats[q['p'].get('material', 0)].get('alphaMode') == 'BLEND': continue
        V.append(q['P']); F.append(q['I'] + off); off += len(q['P'])
    for zf in a.zusatz:
        for q in prim_list(GLB(zf)):
            V.append(q['P']); F.append(q['I'] + off); off += len(q['P'])
    allP = np.concatenate(V[:len(PR)]) if False else np.concatenate([q['P'] for q in PR])
    lo, hi = allP.min(0), allP.max(0)
    gy = a.boden if a.boden is not None else float(lo[1])
    c = (lo + hi) / 2; r = float(max(hi - lo)) * 2 + 10
    V.append(np.array([[c[0] - r, gy, c[2] - r], [c[0] + r, gy, c[2] - r], [c[0] + r, gy, c[2] + r], [c[0] - r, gy, c[2] + r]], np.float32))
    F.append(np.array([[0, 2, 1], [0, 3, 2]]) + off)
    scene = rtcs.EmbreeScene()
    TriangleMesh(scene, np.concatenate(V).astype(np.float32), np.concatenate(F).astype(np.int32))
    report = {'eingang': a.inp, 'strahlen': a.rays, 'reichweite_m': a.reach, 'staerke': a.staerke, 'boden_y': gy, 'materialien': {}}
    by_mat = {}
    for q in PR: by_mat.setdefault(q['p'].get('material', 0), []).append(q)
    samplers = j.setdefault('samplers', [])
    for mi, qs in by_mat.items():
        m = mats[mi]; nm = m.get('name', '')
        if m.get('alphaMode') == 'BLEND' or SKIP.search(nm): continue
        if a.skip and re.search(a.skip, nm): continue
        if 'occlusionTexture' in m and not a.neu: continue
        if a.nur and not re.search(a.nur, nm): continue
        area = 0
        for q in qs:
            P, I = q['P'], q['I']; area += 0.5 * np.linalg.norm(np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]), axis=1).sum()
        if area < 0.5: continue
        need = math.sqrt(area * 1.6) * a.dichte
        size = int(min(a.max, max(256, 2 ** math.ceil(math.log2(need)))))
        at = xatlas.Atlas()
        for q in qs: at.add_mesh(q['P'], q['I'].astype(np.uint32), q['N'] if q['N'] is not None else None)
        co = xatlas.ChartOptions(); po = xatlas.PackOptions()
        po.resolution = size; po.padding = 4; po.bilinear = True; po.rotate_charts = True
        at.generate(co, po)
        W_ = max(at.width, at.height)
        idx_all, pos_all, nrm_all, ng_all = [], [], [], []
        newmesh = []
        for k, q in enumerate(qs):
            vmap, ind, uv = at[k]
            uv = uv.astype(np.float32).copy()
            newmesh.append((vmap, ind, uv))
            Pn = q['P'][vmap]; Nn = q['N'][vmap] if q['N'] is not None else None
            r_ = raster(uv, ind.astype(np.int64), Pn, Nn, size)
            if r_ is None: continue
            idx_all.append(r_[0]); pos_all.append(r_[1]); nrm_all.append(r_[2]); ng_all.append(r_[3])
        idx = np.concatenate(idx_all); pos = np.concatenate(pos_all); nrm = np.concatenate(nrm_all); ng = np.concatenate(ng_all)
        _, keep = np.unique(idx[::-1], return_index=True); keep = len(idx) - 1 - keep
        idx, pos, nrm, ng = idx[keep], pos[keep], nrm[keep], ng[keep]
        ao = trace(scene, pos, nrm, ng, a.rays, a.reach)
        AO = finish(size, idx, ao)
        # ORM image: R = AO (UV1), G/B = the material's own roughness/metal tile (UV0), else white (factors apply)
        pb = m.setdefault('pbrMetallicRoughness', {})
        old = pb.get('metallicRoughnessTexture')
        occ_alt = m.get('occlusionTexture')
        getrennt = occ_alt is not None and (old is None or occ_alt['index'] != old['index'])
        if getrennt:
            # vorhandene eigene AO-Karte (z. B. 16-64 px) ersetzen, Rauheit/Metall bleiben unberührt
            ao8 = np.clip(AO * 255 + 0.5, 0, 255).astype(np.uint8)
            buf = io.BytesIO(); Image.fromarray(np.dstack([ao8, ao8, ao8]), 'RGB').save(buf, 'JPEG', quality=92, subsampling=0)
            g.img.append(buf.getvalue())
            base = re.sub(r'[^A-Za-z0-9]+', '_', nm).strip('_')
            j.setdefault('images', []).append({'name': base + '_AO', 'mimeType': 'image/jpeg', 'bufferView': 0})
            samplers.append({'magFilter': 9729, 'minFilter': 9987, 'wrapS': 33071, 'wrapT': 33071})
            j.setdefault('textures', []).append({'sampler': len(samplers) - 1, 'source': len(j['images']) - 1})
            m['occlusionTexture'] = {'index': len(j['textures']) - 1, 'texCoord': 1, 'strength': occ_alt.get('strength', a.staerke)}
            old = 'erledigt'
        if old != 'erledigt':
            if old is not None and old.get('texCoord', 0) == 1:
                # Rauheit/Metall liegen im alten UV1-Atlas (wird neu erzeugt): je Material Median aus dem alten Atlas, als Fläche
                tex = j['textures'][old['index']]; src = np.asarray(Image.open(io.BytesIO(g.img[tex['source']])).convert('RGB'))
                Hh, Ww = src.shape[:2]; smp = []
                for q in qs:
                    a1 = q['p']['attributes'].get('TEXCOORD_1')
                    if a1 is None: continue
                    cuv = g.acc[a1].f()[q['I']].mean(1)
                    smp.append(src[np.clip((cuv[:, 1] * Hh).astype(int), 0, Hh - 1), np.clip((cuv[:, 0] * Ww).astype(int), 0, Ww - 1)])
                med = np.median(np.concatenate(smp), 0).astype(np.uint8) if smp else np.array([255, 255, 255], np.uint8)
                gb = np.empty((size, size, 2), np.uint8); gb[:] = med[1:3]; sampler = tex.get('sampler')
            elif old is not None:
                tex = j['textures'][old['index']]
                src = Image.open(io.BytesIO(g.img[tex['source']])).convert('RGB').resize((size, size), Image.BICUBIC)
                gb = np.asarray(src)[:, :, 1:3]; sampler = tex.get('sampler')
            else:
                gb = np.full((size, size, 2), 255, np.uint8)
                bt = pb.get('baseColorTexture') or m.get('normalTexture')
                sampler = j['textures'][bt['index']].get('sampler') if bt else None
            rgb = np.dstack([np.clip(AO * 255 + 0.5, 0, 255).astype(np.uint8), gb])
            buf = io.BytesIO(); Image.fromarray(rgb, 'RGB').save(buf, 'JPEG', quality=92, subsampling=0, optimize=False)
            g.img.append(buf.getvalue())
            base = re.sub(r'[^A-Za-z0-9]+', '_', nm).strip('_')
            j.setdefault('images', []).append({'name': base + '_ORM', 'mimeType': 'image/jpeg', 'bufferView': 0})
            if sampler is None:
                samplers.append({'magFilter': 9729, 'minFilter': 9987, 'wrapS': 10497, 'wrapT': 10497}); sampler = len(samplers) - 1
            j.setdefault('textures', []).append({'sampler': sampler, 'source': len(j['images']) - 1})
            ti = len(j['textures']) - 1
            pb['metallicRoughnessTexture'] = {'index': ti, 'texCoord': 1} if (isinstance(old, dict) and old.get('texCoord', 0) == 1) else {'index': ti}
            if old is None:
                pb.setdefault('roughnessFactor', 1.0); pb.setdefault('metallicFactor', 1.0)
            m['occlusionTexture'] = {'index': ti, 'texCoord': 1, 'strength': a.staerke}
        # rewrite primitives: split vertices at chart seams, add TEXCOORD_1
        for (vmap, ind, uv), q in zip(newmesh, qs):
            p = q['p']; vmap = vmap.astype(np.int64)
            for key, ai in list(p['attributes'].items()):
                A = g.acc[ai]; p['attributes'][key] = g.add(Acc(A.raw[vmap].copy(), A.normalized, 34962))
            u16 = np.round(np.clip(uv, 0, 1) * 65535).astype(np.uint16)
            t1 = g.add(Acc(u16, True, 34962))
            if 'TEXCOORD_0' not in p['attributes']:
                p['attributes']['TEXCOORD_0'] = t1  # ORM tile is uniform in G/B, so the atlas can serve as UV0 too
            p['attributes']['TEXCOORD_1'] = t1
            it = np.uint16 if len(vmap) < 65536 else np.uint32
            p['indices'] = g.add(Acc(ind.astype(it).reshape(-1), False, 34963))
        cov = len(idx) / (size * size)
        report['materialien'][nm] = {'kante_px': size, 'flaeche_m2': round(float(area), 1), 'texel_pro_m': round(size / math.sqrt(area * 1.6), 1),
                                     'abgetastet': int(len(idx)), 'belegung': round(cov, 3), 'rot_mittel': round(float(AO[AO < 1].mean() * 255), 1) if (AO < 1).any() else 255,
                                     'rot_p05': int(np.percentile(ao * 255, 5)), 'sekunden': round(time.time() - t0, 1)}
        print(nm, report['materialien'][nm], flush=True)
    j['asset']['generator'] = (j['asset'].get('generator', '') + ' · Eckenschatten Claude').strip(' ·')
    prune_textures(g); g.save(a.out)
    report['sekunden'] = round(time.time() - t0, 1)
    if a.json: json.dump(report, open(a.json, 'w'), ensure_ascii=False, indent=1)
    print('fertig', a.out, report['sekunden'], 's')


if __name__ == '__main__':
    main()
