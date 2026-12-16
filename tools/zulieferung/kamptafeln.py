import json, sys, subprocess, glob, os
sys.path.insert(0, '/home/claude/werk')
from tafel import tafel
A = json.load(open('/home/claude/out/analyse.json')); B = json.load(open('/home/claude/out/batchB.json'))
L = [(k, e) for k, e in B.items() if e['ao'] == 'neu gebacken' and 'KAMP' in k]
J = []; rows = []
for k, e in L:
    a = A[k]; w, h, d = a['masse']; n = e['name'].split('/')[-1]
    cam = [w * .45, 1.7 + h * .12, max(h, w) * 1.15 + 2, 0, h * .45, -2]
    src = '/home/claude/zl/' + k; dst = f"/home/claude/out/bereit/{e['name']}.glb"; r = []
    for tag, f in (('v', src), ('n', dst)):
        for ao in (1, 0):
            o = f'/tmp/kt_{n}_{tag}{ao}.jpg'; r.append(o)
            J.append(dict(out=o, licht='tag', aoview=ao, w=420, h=420, boden=0, schatten=25, kamera=cam, modelle=[dict(f=f)]))
    rows.append((n, [r[0], r[2], r[1], r[3]]))
json.dump(J, open('/tmp/kt.json', 'w'))
subprocess.run(['node', 'render.mjs', '/tmp/kt.json'], cwd='/home/claude/werk/render', capture_output=True)
for i in range(0, len(rows), 5):
    ch = rows[i:i + 5]
    tafel(f'Kamp · Eckenschatten neu gebacken ({i // 5 + 1}/{(len(rows) + 4) // 5})', [r[0] for r in ch], ['AO geliefert', 'AO aufbereitet', 'Spiel-Licht geliefert', 'Spiel-Licht aufbereitet'],
          [r[1] for r in ch], f'/home/claude/out/pruef/zu-kamp-ao-{i // 5 + 1}.jpg', breite=1600)
print(len(rows), 'Häuser')
