"""Stauchung von Kachelblöcken, die in ein neues Modell ragen.
python3 klemm.py cfg.json  →  druckt Liste für das Spiel: [{k:kachel, m:{Material:[[a,b]]}, n:[nx,nz], c:wert}, ...]
cfg: {"wand": [[x,z],...] (Grundriss des neuen Hauses), "abstand": 0.05,
      "bloecke": [{"kachel":"t022.glb","mat":{"Putz grau":[[102,113]],"Ziegel dunkel":[[34,37]]}}, ...]}
Für jeden Block: die Wandkante des Grundrisses, über die der Block am tiefsten hineinragt; Ebene = diese Kante, um 'abstand' nach außen.
Im Spiel werden alle Eckpunkte des Blocks, die diesseits der Ebene liegen, senkrecht auf die Ebene geschoben."""
import sys, json, math
sys.path.insert(0, '/home/claude/werk')
import numpy as np
from gio import GLB
import aobake
T = '/home/claude/explorer/daemmerungsrand/w/t/'
cfg = json.load(open(sys.argv[1])); W = cfg['wand']; ab = cfg.get('abstand', .05)
# Umlaufsinn: Normale nach außen
A = sum(W[i][0] * W[(i + 1) % len(W)][1] - W[(i + 1) % len(W)][0] * W[i][1] for i in range(len(W))) / 2
out = []
for b in cfg['bloecke']:
    g = GLB(T + b['kachel']); mats = g.j['materials']; V = []
    for q in aobake.prim_list(g):
        nm = mats[q['p'].get('material', 0)].get('name', '')
        for a, e in b['mat'].get(nm, []): V.append(q['P'][np.unique(q['I'][a:e + 1])])
    V = np.concatenate(V)
    # Fenster des Blocks (eigenes Material, liegen 1–5 cm vor der Wand) mitnehmen
    lo, hi = V.min(0) - .2, V.max(0) + .2
    for q in aobake.prim_list(g):
        nm = mats[q['p'].get('material', 0)].get('name', '')
        if nm != 'Fenster' or nm in b['mat']: continue
        Q3 = q["P"][q["I"]]; c = Q3.mean(1)
        k = np.where((c[:, 0] > lo[0]) & (c[:, 0] < hi[0]) & (c[:, 1] > lo[1]) & (c[:, 1] < hi[1]) & (c[:, 2] > lo[2]) & (c[:, 2] < hi[2]))[0]
        if len(k):
            # zusammenhängende Bereiche
            R = []; a = k[0]; p = k[0]
            for t in k[1:]:
                if t != p + 1: R.append([int(a), int(p)]); a = t
                p = t
            R.append([int(a), int(p)]); b['mat'] = dict(b['mat'], Fenster=R)
    best = None
    for i in range(len(W)):
        ax, az = W[i]; bx, bz = W[(i + 1) % len(W)]; tx, tz = bx - ax, bz - az; L = math.hypot(tx, tz); tx /= L; tz /= L
        nx, nz = (tz, -tx) if A > 0 else (-tz, tx)          # nach außen
        c = nx * ax + nz * az
        d = V[:, 0] * nx + V[:, 2] * nz - c                 # <0: innen (diesseits)
        # nur Punkte, die längs der Kante im Kantenbereich liegen (±1 m)
        tief = float(-d.min())
        # Block soll überwiegend außen liegen (sonst ist es nicht diese Kante)
        aussen = float((d > 0).mean())
        if tief > 0 and aussen > .3 and (best is None or tief < best[0]): best = (tief, i, nx, nz, c + ab, aussen)
    if best is None: print('kein Schnitt', b); continue
    tief, i, nx, nz, c, aussen = best
    print(f"{b['kachel']} {b['mat']} Kante {i} Tiefe {tief:.2f} m, außen {aussen:.0%}")
    out.append(dict(k=b['kachel'], m=b['mat'], n=[round(nx, 6), round(nz, 6)], c=round(c, 4)))
print(json.dumps(out, ensure_ascii=False).replace('"k"', 'k').replace('"m"', 'm').replace('"n"', 'n').replace('"c"', 'c').replace('"', "'"))
