import json, math, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from gio import GLB
import aobake
def lok(x, z, px, pz, r):
    dx, dz = x - px, z - pz; c, s = math.cos(r), math.sin(r)
    return dx * c - dz * s, dx * s + dz * c   # inverse of three.js rotation.y
def bbox(f):
    g = GLB(f); P = np.concatenate([q['P'] for q in aobake.prim_list(g)]); return P.min(0), P.max(0)
# Aufruf: python3 lage.py <Ordner mit MOD-…-Lieferungen vom Zweig zulieferung>/ lage.json
Z = sys.argv[1].rstrip('/') + '/'
out = {}
# Eckhaus
k = json.load(open(Z + 'MOD-LEITBAU-03/karte.json'))['standort']
px, py, pz = k['pivot_xyz_m']; r = k['drehung_y_rad']
lo, hi = bbox(Z + 'MOD-LEITBAU-03/eckhaus.glb')
alt = [lok(x, z, px, pz, r) for x, z in k['vier_ecken_bestand_xz_m']]
print('eckhaus front lokal', [tuple(round(v, 3) for v in lok(x, z, px, pz, r)) for x, z in k['frontpunkte_xz_m']])
print('  alt ecken lokal', [tuple(round(v, 2) for v in a) for a in alt], 'modell bbox', lo.round(2), hi.round(2))
out['eckhaus'] = dict(x=px, y=py, z=pz, r=r, alt=alt, lo=lo.tolist(), hi=hi.tolist())
# Buergerhaus
k = json.load(open(Z + 'MOD-WESTERN-01/karte.json'))['standort']
px, py, pz = k['pivot_xyz_m']; r = k['drehung_y_rad']
lo, hi = bbox(Z + 'MOD-WESTERN-01/buergerhaus.glb')
print('buergerhaus front lokal', [tuple(round(v, 3) for v in lok(x, z, px, pz, r)) for x, z in k['frontpunkte_xz_m']], 'bbox', lo.round(2), hi.round(2))
b, t, h = k['bestand_wand_b_t_h_m']
out['buergerhaus'] = dict(x=px, y=py, z=pz, r=r, alt=[(-b / 2, 0), (b / 2, 0), (b / 2, -t), (-b / 2, -t)], lo=lo.tolist(), hi=hi.tolist())
# Schlechtendahl (nur Probe)
k = json.load(open(Z + 'MOD-SCHLECHTENDAHL-01/karte.json'))['standort']
px, py, pz = k['vergleichspunkt_xyz_m']; r = k['bestand_und_modell_ausrichtung_y_rad']
lo, hi = bbox(Z + 'MOD-SCHLECHTENDAHL-01/schlechtendahl.glb')
print('schlechtendahl front lokal', [tuple(round(v, 3) for v in lok(x, z, px, pz, r)) for x, z in k['frontpunkte_xz_m']], 'bbox', lo.round(2), hi.round(2))
b, t, h = k['bestand_wand_b_t_h_m']
out['schlechtendahl'] = dict(x=px, y=py, z=pz, r=r, alt=[(-b / 2, 0), (b / 2, 0), (b / 2, -t), (-b / 2, -t)], lo=lo.tolist(), hi=hi.tolist())
for n, o in out.items():
    xs = [a[0] for a in o['alt']]; zs = [a[1] for a in o['alt']]
    # Grundriss des alten Baukörpers (Wandflucht) plus 5 cm, nach vorn 30 cm für Bänke und Gesimse; Dachüberstände des Modells schneiden nicht in Nachbarn
    o['schnitt'] = [round(min(xs) - .05, 2), round(max(xs) + .05, 2), round(min(zs) - .05, 2), 0.3]
    print(n, 'Schnittbox lokal', o['schnitt'])
json.dump(out, open(sys.argv[2], 'w'), indent=1)
