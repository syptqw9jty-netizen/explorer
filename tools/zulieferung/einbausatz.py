"""Einbausatz für die Kamp-Häuser: Schnitt G = Hülle des neuen Hauses, Kachelblöcke, die nur teilweise hineinragen, werden an die Hauswand gestaucht (kl),
Blöcke, die überwiegend drin liegen, fallen über den Schnitt. Prüfbild mit gestauchten Blöcken.
python3 einbausatz.py → /home/claude/out/lage/einbau.json, einbau.js, kamp_lage.jpg"""
import sys, json, math, glob, re
sys.path.insert(0, '/home/claude/werk')
import numpy as np
from gio import GLB
import aobake
from PIL import Image, ImageDraw, ImageFont
T = '/home/claude/explorer/daemmerungsrand/w/t/'; Z = '/home/claude/zl'; O = '/home/claude/out'
reg = {e['k']: e for e in json.load(open('/home/claude/explorer/daemmerungsrand/w/gk/reg.json'))}
def imP(P, x, z):
    ins = np.zeros(len(x), bool); n = len(P)
    for i in range(n):
        x1, z1 = P[i]; x2, z2 = P[(i + 1) % n]
        ins ^= ((z1 > z) != (z2 > z)) & (x < (x2 - x1) * (z - z1) / ((z2 - z1) or 1e-12) + x1)
    return ins
def hull(pts):
    pts = sorted(set(map(tuple, pts)))
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
def gesch(x, z):
    return math.hypot(x, z) < 120 or math.hypot(x - 512, z + 180) < 105 or math.hypot(x - 385, z + 55) < 130 or math.hypot(x - 658, z + 384) < 95
def runs(ix):
    ix = sorted(set(int(i) for i in ix)); R = []
    for i in ix:
        if R and i == R[-1][1] + 1: R[-1][1] = i
        else: R.append([i, i])
    return R
# Kacheln laden
tiles = {}
for f in ['t022.glb', 't023.glb', 't028.glb', 't032.glb', 't033.glb']:
    g = GLB(T + f); L = []
    for q in aobake.prim_list(g):
        nm = g.j['materials'][q['p'].get('material', 0)].get('name', '?'); P = q['P']; I = q['I']
        L.append(dict(nm=nm, P=P, I=I, c=P[I].mean(1)))
    tiles[f] = L
# Häuser
H = []
for kf in sorted(glob.glob(Z + '/MOD-KAMP*/karte.json')):
    d = kf.split('/')[-2]; c = json.load(open(kf))
    glb = glob.glob(f'{Z}/{d}/*.glb')[0]
    g = GLB(glb); P = np.concatenate([q['P'] for q in aobake.prim_list(g)])
    x, y, z = c['position_xyz']; r = c['rotation_y_rad']; co, si = math.cos(r), math.sin(r)
    # Grundriss: Hülle aller Punkte bis 3 m Höhe (Erdgeschoss, Sockel, Treppen), Überstände darüber zählen nicht
    Q = P[P[:, 1] < 3.0]
    W = np.stack([x + Q[:, 0] * co + Q[:, 2] * si, z - Q[:, 0] * si + Q[:, 2] * co], 1)
    G = hull(np.round(W, 3).tolist())
    Pall = np.stack([x + P[:, 0] * co + P[:, 2] * si, z - P[:, 0] * si + P[:, 2] * co], 1)
    k = c.get('register'); e = reg.get(k) if k else None
    steht = bool(e) and (not gesch((e['g'][0] + e['g'][2]) / 2, (e['g'][1] + e['g'][3]) / 2) or k == 'P04/KAM13')
    m = re.match(r'MOD-KAMP(\d+)', d); nr = m.group(1); hof = 'HOF' in d
    n = f'kamp{nr}' + ('_backhaus' if hof else '')
    H.append(dict(id=d, n=n, glb=glb, x=x, y=y, z=z, r=r, G=G, hoch=float(P[:, 1].max()), reg=k, reg_steht=steht, hull_all=hull(np.round(Pall, 3).tolist())))
# Kachelblöcke: je Material fortlaufende Dreiecke mit gemeinsamen Punkten = ein Körper; Dach (Ziegel/Schiefer) und Fenster werden dem Wandkörper zugeordnet
def koerper(L):
    K = []
    for pi, q in enumerate(L):
        if q['nm'] == 'Fenster': continue
        P, I = q['P'], q['I']; key = np.round(P * 100).astype(np.int64); cur = None; ps = set()
        for t in range(len(I)):
            k3 = {tuple(key[v]) for v in I[t]}
            if cur is not None and k3 & ps: cur['t'].append(t); ps |= k3
            else:
                cur = dict(pi=pi, t=[t]); ps = set(k3); K.append(cur)
    for k in K:
        q = L[k['pi']]; V = q['P'][q['I'][k['t']].ravel()]; k['lo'] = V.min(0); k['hi'] = V.max(0)
        k['wand'] = not re.search(r'Ziegel|Schiefer|Dach|Pfanne', q['nm'])
    return K
def ecken(k, L):
    q = L[k['pi']]; V = q['P'][q['I'][k['t']].ravel()]; xz = np.unique(np.round(V[:, [0, 2]], 2), axis=0)
    return xz
ergebnis = []
blk = {f: koerper(L) for f, L in tiles.items()}
for h in H:
    G = h['G']; A = sum(G[i][0] * G[(i + 1) % len(G)][1] - G[(i + 1) % len(G)][0] * G[i][1] for i in range(len(G))) / 2
    gx = [p[0] for p in G]; gz = [p[1] for p in G]; bb = (min(gx) - 2, max(gx) + 2, min(gz) - 2, max(gz) + 2)
    kl, weg, ganz, quer = [], [], 0, 0
    for f, L in tiles.items():
        for k in blk[f]:
            if not k['wand'] or k['hi'][1] < .6: continue
            if k['hi'][0] < bb[0] or k['lo'][0] > bb[1] or k['hi'][2] < bb[2] or k['lo'][2] > bb[3]: continue
            q = L[k['pi']]; C = q['P'][q['I'][k['t']]].mean(1); inn = imP(G, C[:, 0], C[:, 2])
            if not inn.any(): continue
            if inn.all(): ganz += 1; continue
            E_ = ecken(k, L); ein = imP(G, E_[:, 0], E_[:, 1])
            # zugehörige Dächer und Fenster (über dem Grundriss des Körpers)
            mat = {q['nm']: [[int(min(k['t'])), int(max(k['t']))]] if max(k['t']) - min(k['t']) + 1 == len(k['t']) else runs(k['t'])}
            Vall = [q['P'][q['I'][k['t']].ravel()]]
            for k2 in blk[f]:
                if k2['wand']: continue
                c2 = (k2['lo'] + k2['hi']) / 2
                if k['lo'][0] - .5 < c2[0] < k['hi'][0] + .5 and k['lo'][2] - .5 < c2[2] < k['hi'][2] + .5 and k2['lo'][1] > k['hi'][1] - 1.5 and (k2['hi'][0] - k2['lo'][0]) < (k['hi'][0] - k['lo'][0]) + 3 and (k2['hi'][2] - k2['lo'][2]) < (k['hi'][2] - k['lo'][2]) + 3:
                    q2 = L[k2['pi']]; mat.setdefault(q2['nm'], []).extend(runs(k2['t'])); Vall.append(q2['P'][q2['I'][k2['t']].ravel()])
            for pi, q3 in enumerate(L):
                if q3['nm'] != 'Fenster': continue
                cc = q3['c']; lo, hi = k['lo'] - .2, k['hi'] + .2
                s3 = np.where((cc[:, 0] > lo[0]) & (cc[:, 0] < hi[0]) & (cc[:, 1] > lo[1]) & (cc[:, 1] < hi[1]) & (cc[:, 2] > lo[2]) & (cc[:, 2] < hi[2]))[0]
                if len(s3): mat.setdefault('Fenster', []).extend(runs(s3))
            mat = {a: runs([i for r_ in b for i in range(r_[0], r_[1] + 1)]) for a, b in mat.items()}
            V = np.concatenate(Vall)
            best = None
            for i in range(len(G)):
                ax, az = G[i]; bx, bz = G[(i + 1) % len(G)]; tx, tz = bx - ax, bz - az; Ln = math.hypot(tx, tz)
                if Ln < .5: continue
                tx /= Ln; tz /= Ln; nx, nz = (tz, -tx) if A > 0 else (-tz, tx)
                cpl = nx * ax + nz * az; dd = E_[:, 0] * nx + E_[:, 1] * nz - cpl
                # nur gültig, wenn genau die Ecken im Grundriss diesseits dieser Kante liegen (Block ragt nur über diese Wand hinein)
                if not np.array_equal(dd < 1e-3, ein): continue
                tief = float(-dd.min())
                # die gestauchte Fläche muss im Bereich der Wand liegen (längs der Kante)
                tt = (E_[ein, 0] - ax) * tx + (E_[ein, 1] - az) * tz
                if tt.min() < -1.0 or tt.max() > Ln + 1.0: continue
                if best is None or tief < best[0]: best = (tief, nx, nz, cpl + .05)
            ent = dict(k=f, m=mat, ecken_innen=int(ein.sum()), dreiecke=len(k['t']), lage=[round(float(k['lo'][0]), 1), round(float(k['lo'][2]), 1), round(float(k['hi'][0]), 1), round(float(k['hi'][2]), 1)])
            if best is not None and best[0] <= 8:
                ent.update(n=[round(best[1], 6), round(best[2], 6)], c=round(best[3], 4), tiefe=round(best[0], 2)); kl.append(ent)
            else:
                # Anteil außerhalb gering → ganz ausblenden, sonst bleibt der Schnitt (wie heute beim Registerhaus)
                aus = 1 - inn.mean()
                ent['aussen_anteil'] = round(float(aus), 2)
                (weg if aus < .25 and (k['hi'][0] - k['lo'][0]) < 25 and (k['hi'][2] - k['lo'][2]) < 25 else []).append(ent)
                if not (aus < .25): quer += 1
    h.update(kl=kl, weg=weg, ganz=ganz, quer=quer); ergebnis.append(h)
    print(h['n'], 'Register', h['reg'], 'steht' if h['reg_steht'] else 'steht nicht (Schutzzone)', '| ganz innen', ganz, '| stauchen', len(kl), [e['tiefe'] for e in kl], '| ausblenden', len(weg), '| nur Schnitt', quer, flush=True)
json.dump([{k: v for k, v in h.items() if k not in ('glb',)} for h in ergebnis], open(O + '/lage/einbau.json', 'w'), ensure_ascii=False, indent=0)
