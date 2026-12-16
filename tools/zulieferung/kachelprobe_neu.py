"""Kachel t022/t023 so verändern, wie es das Spiel mit dem Einbausatz täte (kl stauchen, dann Schnitt nach Dreiecksmitte in G), als GLB speichern."""
import sys, json
sys.path.insert(0, '/home/claude/werk')
import numpy as np
from gio import GLB, Acc
import aobake
T = '/home/claude/explorer/daemmerungsrand/w/t/'
E = json.load(open('/home/claude/out/lage/einbau.json'))
def imP(P, x, z):
    ins = np.zeros(len(x), bool); n = len(P)
    for i in range(n):
        x1, z1 = P[i]; x2, z2 = P[(i + 1) % n]
        ins ^= ((z1 > z) != (z2 > z)) & (x < (x2 - x1) * (z - z1) / ((z2 - z1) or 1e-12) + x1)
    return ins
for f in ['t022.glb', 't023.glb']:
    g = GLB(T + f); mats = g.j['materials']; n_kl = 0; n_cut = 0
    for q in aobake.prim_list(g):
        p = q['p']; nm = mats[p.get('material', 0)].get('name'); P = q['P'].copy(); I = q['I']; M = q['M']
        for h in E:
            for e in h['kl']:
                if e['k'] != f or nm not in e['m']: continue
                vs = np.unique(np.concatenate([I[a:b + 1].ravel() for a, b in e['m'][nm]]))
                d = P[vs, 0] * e['n'][0] + P[vs, 2] * e['n'][1] - e['c']; m = d < 0
                P[vs[m], 0] -= d[m] * e['n'][0]; P[vs[m], 2] -= d[m] * e['n'][1]; n_kl += int(m.sum())
        C = P[I].mean(1); keep = np.ones(len(I), bool)
        for h in E: keep &= ~imP(h['G'], C[:, 0], C[:, 2])
        n_cut += int((~keep).sum())
        # zurück in lokale Koordinaten
        Ml = np.linalg.inv(M); Pl = P @ Ml[:3, :3].T + Ml[:3, 3]
        A = g.acc[p['attributes']['POSITION']]
        g.acc[p['attributes']['POSITION']] = Acc.from_float(Pl, A); g.acc[p['attributes']['POSITION']].target = 34962
        Ik = I[keep].reshape(-1); it = g.acc[p['indices']].raw.dtype
        g.acc[p['indices']] = Acc(Ik.astype(it), False, 34963)
    g.save(f'/home/claude/out/lage/{f[:-4]}_neu.glb'); print(f, 'gestaucht', n_kl, 'Eckpunkte, geschnitten', n_cut, 'Dreiecke')
