"""Lageprobe gegen ALLE Kacheln im Umkreis.
python3 kachelprobe.py probe.json out.png
probe.json: {"mitte":[x,z],"radius":R,"modelle":[{"name":..,"glb":..,"x":..,"z":..,"r":..,"sperre":[[...]]}],"punkte":{"name":[x,z]},"ausblenden":{"name":{"Material":[[a,b]]}}}
Für jedes Modell: Grundriss aus der Modellhülle (lokal min/max x,z) in Weltlage. Gesucht werden Kachel-Dreiecke (über 0,6 m) in diesem Grundriss,
zusammengefasst zu zusammenhängenden Teilen (gemeinsame Eckpunkte). Teile ganz innen = sauber zu entfernen; Teile, die nur teilweise
hineinragen = Konflikt (Schnitt würde offene Wände hinterlassen)."""
import sys, json, math, os
sys.path.insert(0, '/home/claude/werk')
import numpy as np
from gio import GLB
import aobake
from PIL import Image, ImageDraw
T = '/home/claude/explorer/daemmerungsrand/w/t/'
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
mx, mz = cfg['mitte']; R = cfg['radius']
idx = json.load(open(T + 'index.json'))
def welt(m, lx, lz):
    c, s = math.cos(m['r']), math.sin(m['r'])
    return m['x'] + lx * c + lz * s, m['z'] - lx * s + lz * c
def imP(P, x, z):
    ins = np.zeros(len(x), bool); n = len(P)
    for i in range(n):
        x1, z1 = P[i]; x2, z2 = P[(i + 1) % n]
        cond = ((z1 > z) != (z2 > z)) & (x < (x2 - x1) * (z - z1) / ((z2 - z1) or 1e-12) + x1)
        ins ^= cond
    return ins
for m in cfg['modelle']:
    if 'G' in m: m['hoehe'] = 0; continue
    g = GLB(m['glb']); P = np.concatenate([q['P'] for q in aobake.prim_list(g)]); lo, hi = P.min(0), P.max(0)
    m['G'] = [welt(m, lo[0], hi[2]), welt(m, hi[0], hi[2]), welt(m, hi[0], lo[2]), welt(m, lo[0], lo[2])]
    m['hoehe'] = float(hi[1])
tiles = [t for t in idx if t['n'] != 'Boden' and math.hypot(t['x'] - mx, t['z'] - mz) < t['r'] + R]
S = 8; W = int(2 * R * S)
im = Image.new('RGB', (W, W), (250, 248, 242)); d = ImageDraw.Draw(im)
px = lambda x, z: ((x - mx + R) * S, (z - mz + R) * S)   # Norden (−z) oben, Osten rechts
bericht = {}
for t in tiles:
    g = GLB(T + t['f']); mats = g.j['materials']
    for pi, q in enumerate(aobake.prim_list(g)):
        Pw = q['P']; I = q['I']; nm = mats[q['p'].get('material', 0)].get('name', '?')
        cx = Pw[:, 0][I].mean(1); cz = Pw[:, 2][I].mean(1); cy = Pw[:, 1][I].mean(1)
        sel = np.where((abs(cx - mx) < R) & (abs(cz - mz) < R) & (cy > .6))[0]
        if not len(sel): continue
        for k in sel[::1]:
            a = I[k]; d.polygon([px(Pw[v, 0], Pw[v, 2]) for v in a], fill=(200, 196, 188))
        # zusammenhängende Teile über gemeinsame Eckpunkte (Union-Find)
        par = {}
        def f(a):
            while par.setdefault(a, a) != a: par[a] = par[par[a]]; a = par[a]
            return a
        Vk = np.round(Pw * 1000).astype(np.int64)   # gleiche Lage = gleicher Punkt (Kacheln haben getrennte Eckpunkte je Fläche)
        key = {}
        for v in np.unique(I[sel]): key.setdefault(tuple(Vk[v]), v)
        rep = lambda v: key[tuple(Vk[v])]
        for k in sel:
            a, b, c = (rep(v) for v in I[k]); ra, rb, rc = f(a), f(b), f(c); par[rb] = ra; par[f(c)] = ra
        grp = {}
        for k in sel: grp.setdefault(f(rep(I[k][0])), []).append(k)
        for m in cfg['modelle']:
            Gm = m['G']; inn = imP(Gm, cx, cz)
            for r_, ks in grp.items():
                ks = np.array(ks); n_in = int(inn[ks].sum())
                if not n_in: continue
                ganz = n_in == len(ks)
                xs = cx[ks]; zs = cz[ks]
                e = dict(kachel=t['f'], netz=t['n'], prim=pi, material=nm, dreiecke=len(ks), innen=n_in,
                         ganz_innen=ganz, bereich=[int(ks.min()), int(ks.max())], hoehe=round(float(Pw[:, 1][I[ks]].max()), 2),
                         huelle=[round(float(xs.min()), 2), round(float(xs.max()), 2), round(float(zs.min()), 2), round(float(zs.max()), 2)])
                bericht.setdefault(m['name'], []).append(e)
                col = (220, 70, 60) if ganz else (240, 160, 30)
                for k in ks:
                    d.polygon([px(Pw[v, 0], Pw[v, 2]) for v in I[k]], fill=col)
for m in cfg['modelle']:
    d.polygon([px(*p) for p in m['G']], outline=(30, 70, 200), width=3)
    for sp in m.get('sperre', []): d.polygon([px(*p) for p in sp], outline=(40, 150, 60), width=2)
    x0, z0 = px(*m['G'][0]); d.text((x0 + 4, z0 + 4), m['name'], fill=(30, 70, 200))
for n, p in cfg.get('punkte', {}).items():
    x, z = px(*p); d.ellipse([x - 5, z - 5, x + 5, z + 5], fill=(0, 0, 0)); d.text((x + 7, z - 6), n, fill=(0, 0, 0))
for i in range(-int(R), int(R) + 1, 10):   # 10-m-Raster
    d.line([px(mx + i, mz - R), px(mx + i, mz + R)], fill=(225, 225, 225)); d.line([px(mx - R, mz + i), px(mx + R, mz + i)], fill=(225, 225, 225))
reg = json.load(open('/home/claude/explorer/daemmerungsrand/w/gk/reg.json'))
regtreffer = []
for e in reg:
    g4 = e.get('g')
    if not g4 or g4[1] > mx + R or g4[3] < mx - R or g4[0] > mz + R or g4[2] < mz - R: pass
    if not g4: continue
    x0, z0, x1, z1 = g4
    if x1 < mx - R or x0 > mx + R or z1 < mz - R or z0 > mz + R: continue
    d.rectangle([px(x0, z0), px(x1, z1)], outline=(150, 60, 170), width=2); d.text((px(x0, z0)[0] + 2, px(x0, z0)[1] + 2), e['k'], fill=(150, 60, 170))
    for m in cfg['modelle']:
        G = m['G']; gx = [p[0] for p in G]; gz = [p[1] for p in G]
        ox = min(x1, max(gx)) - max(x0, min(gx)); oz = min(z1, max(gz)) - max(z0, min(gz))
        if ox > .5 and oz > .5: regtreffer.append((m['name'], e['k'], e.get('n', ''), round(ox, 1), round(oz, 1)))
d.text((6, 6), f"Kacheln: {', '.join(t['f'] for t in tiles)} · rot: Teil ganz im Grundriss · orange: ragt nur hinein · blau: Modellhülle · grün: Sperre · Raster 10 m", fill=(0, 0, 0))
im.save(out)
json.dump(dict(kacheln=[t['f'] for t in tiles], modelle={m['name']: dict(G=[[round(float(a), 3), round(float(b), 3)] for a, b in m['G']], hoehe=m['hoehe']) for m in cfg['modelle']}, treffer=bericht),
          open(out.rsplit('.', 1)[0] + '.json', 'w'), ensure_ascii=False, indent=1)
for t in regtreffer: print('Register', t)
for n, L in bericht.items():
    print('==', n)
    for e in sorted(L, key=lambda e: (e['kachel'], e['material'], e['bereich'][0])):
        print('  ', e['kachel'], e['netz'], e['material'], e['bereich'], 'Dreiecke', e['dreiecke'], 'innen', e['innen'], 'GANZ' if e['ganz_innen'] else 'TEIL', 'h', e['hoehe'], e['huelle'])
