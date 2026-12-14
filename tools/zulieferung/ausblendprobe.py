"""Prüft Ausblendlisten ({Material: [[a,b],..]} je Netz, Dreiecksindizes je Material) gegen die neuen Modellhüllen.
python3 ausblendprobe.py probe-cfg.json plan.json(aus kachelprobe) out.png
cfg zusätzlich: "ausblenden": {"t034.glb/C_3_2": {"Putz sand": [[0,11]], ...}}
Meldet: (1) ausgeblendete Dreiecke, deren Eckpunkte weit außerhalb jeder neuen Hülle liegen (Loch im Bestand),
(2) verbleibende Bestandsdreiecke (über 0,6 m), deren Mitte in einer neuen Hülle liegt (Durchstoßen, Doppelwand)."""
import sys, json, math
sys.path.insert(0, '/home/claude/werk')
import numpy as np
from gio import GLB
import aobake
from PIL import Image, ImageDraw
T = '/home/claude/explorer/daemmerungsrand/w/t/'
cfg = json.load(open(sys.argv[1])); plan = json.load(open(sys.argv[2])); out = sys.argv[3]
mx, mz = cfg['mitte']; R = cfg['radius']
H = {n: m['G'] for n, m in plan['modelle'].items()}
def imP(P, x, z):
    ins = np.zeros(np.shape(x), bool); n = len(P)
    for i in range(n):
        x1, z1 = P[i]; x2, z2 = P[(i + 1) % n]
        ins ^= ((z1 > z) != (z2 > z)) & (x < (x2 - x1) * (z - z1) / ((z2 - z1) or 1e-12) + x1)
    return ins
def dist_aussen(P, x, z):
    """Abstand eines Punktes zur Hülle (0 innen)."""
    if imP(P, np.array([x]), np.array([z]))[0]: return 0.0
    best = 1e9; n = len(P)
    for i in range(n):
        ax, az = P[i]; bx, bz = P[(i + 1) % n]; vx, vz = bx - ax, bz - az
        t = max(0, min(1, ((x - ax) * vx + (z - az) * vz) / (vx * vx + vz * vz)))
        best = min(best, math.hypot(x - (ax + t * vx), z - (az + t * vz)))
    return best
S = 8; W = int(2 * R * S); im = Image.new('RGB', (W, W), (250, 248, 242)); d = ImageDraw.Draw(im)
px = lambda x, z: ((x - mx + R) * S, (z - mz + R) * S)
loch = []; durch = []
for tf in plan['kacheln']:
    g = GLB(T + tf); mats = g.j['materials']
    nodes = {}
    for q in aobake.prim_list(g):
        Pw = q['P']; I = q['I']; nm = mats[q['p'].get('material', 0)].get('name', '?')
        mesh = q.get('mesh_name') or q.get('name') or '?'
        cx = Pw[:, 0][I].mean(1); cz = Pw[:, 2][I].mean(1); cy = Pw[:, 1][I].mean(1)
        sel = np.where((abs(cx - mx) < R) & (abs(cz - mz) < R) & (cy > .6))[0]
        if not len(sel): continue
        aus = np.zeros(len(I), bool)
        for key, L in cfg.get('ausblenden', {}).items():
            if key.split('/')[0] == tf:
                for a, b in L.get(nm, []): aus[a:b + 1] = True
        schon = np.zeros(len(I), bool)
        for G in cfg.get('schnitt', []): schon |= imP(G, cx, cz)
        inn = np.zeros(len(I), bool)
        for G in H.values(): inn |= imP(G, cx, cz)
        for k in sel:
            poly = [px(Pw[v, 0], Pw[v, 2]) for v in I[k]]
            if schon[k]: d.polygon(poly, fill=(170, 205, 235)); continue
            if aus[k]:
                dmax = max(min(dist_aussen(G, Pw[v, 0], Pw[v, 2]) for G in H.values()) for v in I[k])
                if dmax > .6: loch.append((tf, nm, int(k), round(dmax, 2))); d.polygon(poly, fill=(240, 160, 30))
                else: d.polygon(poly, fill=(120, 190, 120))
            elif inn[k]:
                durch.append((tf, nm, int(k), round(float(Pw[:, 1][I[k]].max()), 2))); d.polygon(poly, fill=(220, 60, 50))
            else: d.polygon(poly, fill=(200, 196, 188))
for n, G in H.items():
    d.polygon([px(*p) for p in G], outline=(30, 70, 200), width=3); d.text((px(*G[0])[0] + 4, px(*G[0])[1] + 4), n, fill=(30, 70, 200))
for i in range(-int(R), int(R) + 1, 10):
    d.line([px(mx + i, mz - R), px(mx + i, mz + R)], fill=(225, 225, 225)); d.line([px(mx - R, mz + i), px(mx + R, mz + i)], fill=(225, 225, 225))
d.text((6, 6), 'hellblau: schon geschnitten (Spiel) · grün: ausgeblendet, unter neuer Hülle · orange: ausgeblendet, ragt >0,6 m hinaus (Loch) · rot: bleibt, steckt in neuer Hülle', fill=(0, 0, 0))
im.save(out)
from collections import Counter
print('Loch (ausgeblendet, außerhalb):', len(loch)); [print('  ', k, v) for k, v in Counter((a, b) for a, b, c, e in loch).items()]
print('  max Überstand', max([e for *_, e in loch] or [0]))
print('Durchstoßen (bleibt, innen):', len(durch))
grp = {}
for a, b, c, e in durch: grp.setdefault((a, b), []).append(c)
for k, v in grp.items(): print('  ', k, 'Indizes', sorted(v)[:40], 'n', len(v))
