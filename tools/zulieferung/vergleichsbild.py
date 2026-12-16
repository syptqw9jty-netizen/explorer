"""python3 vergleichsbild.py titel out.jpg geliefert.glb aufbereitet.glb [kamera-json]  → Tafel AO geliefert/aufbereitet + Spiel-Licht"""
import sys, json, subprocess
sys.path.insert(0, '/home/claude/werk')
import numpy as np, aobake
from gio import GLB
from tafel import tafel
titel, out, a, b = sys.argv[1:5]
P = np.concatenate([q['P'] for q in aobake.prim_list(GLB(b))]); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; h = hi[1] - lo[1]; w = hi[0] - lo[0]; d = hi[2] - lo[2]
# Front +Z (Straße), etwas seitlich, Augenhöhe
cam = json.loads(sys.argv[5]) if len(sys.argv) > 5 else [float(c[0] + w * .35), float(lo[1] + 1.7 + h * .15), float(hi[2] + max(h, w) * 1.0), float(c[0]), float(lo[1] + h * .45), float(c[2] + d * .25)]
tmp = '/tmp/vb_' + out.split('/')[-1].replace('.jpg', '')
J = []
for tag, f in (('vor', a), ('nach', b)):
    J.append({'out': f'{tmp}_{tag}_ao.jpg', 'licht': 'tag', 'aoview': 1, 'w': 640, 'h': 640, 'boden': float(lo[1]), 'kamera': cam, 'modelle': [{'f': f}]})
    J.append({'out': f'{tmp}_{tag}_tag.jpg', 'licht': 'tag', 'w': 640, 'h': 640, 'boden': float(lo[1]), 'schatten': max(25, float(max(w, d, h))), 'kamera': cam, 'modelle': [{'f': f}]})
json.dump(J, open(tmp + '.json', 'w'))
r = subprocess.run(['node', 'render.mjs', tmp + '.json'], cwd='/home/claude/werk/render', capture_output=True, text=True)
if r.returncode: print(r.stdout[-500:], r.stderr[-800:]); sys.exit(1)
tafel(titel, [''], ['Eckenschatten geliefert', 'Eckenschatten aufbereitet', 'Spiel-Licht geliefert', 'Spiel-Licht aufbereitet'],
      [[f'{tmp}_vor_ao.jpg', f'{tmp}_nach_ao.jpg', f'{tmp}_vor_tag.jpg', f'{tmp}_nach_tag.jpg']], out, breite=1800)
print(out)
