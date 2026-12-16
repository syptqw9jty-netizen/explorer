"""Prüfbild: Kacheln vorher (grau) und nach Schnitt G + Stauchung (kl) + Wegnahme, je Ausschnitt."""
import sys, json, math
sys.path.insert(0, '/home/claude/werk'); sys.path.insert(0, '/home/claude/skript')
import numpy as np
from gio import GLB
import aobake
from PIL import Image, ImageDraw, ImageFont
T = '/home/claude/explorer/daemmerungsrand/w/t/'; O = '/home/claude/out'
E = json.load(open(O + '/lage/einbau.json'))
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
def imP(P, x, z):
    ins = np.zeros(len(x), bool); n = len(P)
    for i in range(n):
        x1, z1 = P[i]; x2, z2 = P[(i + 1) % n]
        ins ^= ((z1 > z) != (z2 > z)) & (x < (x2 - x1) * (z - z1) / ((z2 - z1) or 1e-12) + x1)
    return ins
tiles = {}
for f in ['t022.glb', 't023.glb', 't028.glb', 't032.glb', 't033.glb']:
    g = GLB(T + f); tiles[f] = [dict(nm=g.j['materials'][q['p'].get('material', 0)].get('name'), P=q['P'].copy(), I=q['I']) for q in aobake.prim_list(g)]
def bild(mx, mz, R, out, titel):
    S = 900 / (2 * R); px = lambda x, z: ((x - mx + R) * S, (z - mz + R) * S)
    ims = []
    for nach in (0, 1):
        im = Image.new('RGB', (900, 900), (250, 248, 242)); d = ImageDraw.Draw(im)
        moved = {}; cutw = {}
        if nach:
            for h in E:
                for e in h['kl']:
                    for nm, R_ in e['m'].items():
                        for a, b in R_:
                            for q_i, q in enumerate(tiles[e['k']]):
                                if q['nm'] != nm: continue
                                vs = np.unique(q['I'][a:b + 1]); P = q['P']; dd = P[vs, 0] * e['n'][0] + P[vs, 2] * e['n'][1] - e['c']
                                m = dd < 0; P[vs[m], 0] -= dd[m] * e['n'][0]; P[vs[m], 2] -= dd[m] * e['n'][1]
                                moved.setdefault((e['k'], q_i), set()).update(range(a, b + 1))
                for e in h['weg']:
                    for nm, R_ in e['m'].items():
                        for q_i, q in enumerate(tiles[e['k']]):
                            if q['nm'] == nm:
                                for a, b in R_: cutw.setdefault((e['k'], q_i), set()).update(range(a, b + 1))
        for f, L in tiles.items():
            for q_i, q in enumerate(L):
                P, I = q['P'], q['I']; c = P[I].mean(1)
                s = np.where((abs(c[:, 0] - mx) < R) & (abs(c[:, 2] - mz) < R) & (c[:, 1] > .6))[0]
                if not len(s): continue
                keep = np.ones(len(s), bool)
                if nach:
                    for h in E: keep &= ~imP(h['G'], c[s, 0], c[s, 2])
                    w = cutw.get((f, q_i))
                    if w: keep &= ~np.isin(s, list(w))
                mv = moved.get((f, q_i), set())
                for t, kp in zip(s, keep):
                    if not kp: continue
                    col = (236, 150, 40) if t in mv else ((120, 120, 120) if q['nm'] == 'Fenster' else (196, 192, 184))
                    d.polygon([px(P[v, 0], P[v, 2]) for v in I[t]], fill=col)
        for h in E:
            d.polygon([px(*p) for p in h['G']], outline=(30, 70, 200), width=2)
            cx = np.mean([p[0] for p in h['G']]); cz = np.mean([p[1] for p in h['G']])
            d.text(px(cx - 2, cz), h['n'].replace('kamp', 'K'), fill=(30, 70, 200), font=F)
        for i in range(-int(R), int(R) + 1, 10):
            d.line([px(mx + i, mz - R), px(mx + i, mz + R)], fill=(228, 228, 228)); d.line([px(mx - R, mz + i), px(mx + R, mz + i)], fill=(228, 228, 228))
        d.text((8, 8), ('nachher: Schnitt in der Hülle, orange = gestaucht' if nach else 'heute (Kacheln ohne Registerhäuser)'), fill=(0, 0, 0), font=F)
        ims.append(im)
        if not nach:  # Lagen zurücksetzen nicht nötig: Stauchung erst im zweiten Durchgang
            pass
    o = Image.new('RGB', (1820, 960), (243, 239, 232)); dd = ImageDraw.Draw(o)
    dd.text((10, 10), titel, fill=(32, 27, 24), font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 26))
    o.paste(ims[0], (0, 55)); o.paste(ims[1], (920, 55)); o.save(out, quality=85)
bild(612, -130, 48, O + '/pruef/zu-kamp-einbau-west.jpg', 'Kamp 5–23 · Hülle (blau), Kachelblöcke heute / nach Schnitt und Stauchung')
tiles = {f: [dict(nm=q['nm'], P=q['P'], I=q['I']) for q in L] for f, L in tiles.items()}
