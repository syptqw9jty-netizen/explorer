import json, math, subprocess, sys, glob
sys.path.insert(0, '/home/claude/werk')
from tafel import tafel
E_ = json.load(open('/home/claude/out/lage/einbau.json'))
reg = {e['k']: e for e in json.load(open('/home/claude/explorer/daemmerungsrand/w/gk/reg.json'))}
GK = '/home/claude/explorer/daemmerungsrand/w/gk/m/'
T = '/home/claude/explorer/daemmerungsrand/w/t/'
vor, nach, cut = [], [], []
for h in E_:
    nach.append(dict(f=f"/home/claude/out/bereit/kamp/{h['n']}.glb", pos=[h['x'], h['y'], h['z']], rot=h['r']))
    if h['reg_steht']:
        e = reg[h['reg']]; m = e['m']; th = math.atan2(m[2], m[0]); b = e['b']
        vor.append(dict(f=GK + e['e'][0][1], pos=[m[3], m[7], m[11]], rot=th))
        cut.append(dict(x=m[3], z=m[11], r=th, b=[b[0] - .8, b[2] + .8, b[1] - .8, b[3] + .8]))
vor = [dict(f=T + 't022.glb', schnitt=cut)] + vor
nach = [dict(f='/home/claude/out/lage/t022_neu.glb')] + nach
K = {'west': [585, 1.8, -113.5, 640, 6, -124], 'mitte': [640, 1.8, -122.5, 700, 7, -145], 'ost': [702, 1.8, -146, 770, 7, -168],
     'west_rueck': [668, 1.8, -128, 600, 7, -116], 'luft_west': [610, 48, -55, 625, 2, -128], 'luft_ost': [730, 48, -85, 730, 2, -158]}
J = []
for kn, c in K.items():
    for tag, mo in (('vor', vor), ('nach', nach)):
        J.append(dict(out=f'/tmp/er_{kn}_{tag}.jpg', licht='tag', w=820, h=520, boden=0.0, schatten=90, kamera=c, fov=62, modelle=mo))
json.dump(J, open('/tmp/er.json', 'w'))
r = subprocess.run(['node', 'render.mjs', '/tmp/er.json'], cwd='/home/claude/werk/render', capture_output=True, text=True); print(r.stdout[-1500:], r.stderr[-800:])
tafel('Kamp · heute (Registerhäuser, Kachelschnitt) / mit Einbausatz (neue Häuser, Schnitt in der Hülle, Stauchung) · Geometrieprobe außerhalb des Spiels',
      list(K), ['heute', 'Einbausatz'], [[f'/tmp/er_{k}_vor.jpg', f'/tmp/er_{k}_nach.jpg'] for k in K], '/home/claude/out/pruef/zu-kamp-einbau-probe.jpg', breite=1640)
