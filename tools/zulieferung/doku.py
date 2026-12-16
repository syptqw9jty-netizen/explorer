"""Tabelle für AUFBEREITUNG.md aus Analyse, Stapelprotokollen, KTX2-Dateien und Einbausatz."""
import json, os, io, sys, glob
sys.path.insert(0, '/home/claude/werk')
from gio import GLB
from PIL import Image
O = '/home/claude/out'; A = json.load(open(O + '/analyse.json'))
L = {}
for t in 'AB': L.update(json.load(open(f'{O}/batch{t}.json')))
E = {h['n']: h for h in json.load(open(O + '/lage/einbau.json'))}
def gpu(f):
    g = GLB(f); return sum(w * h * 4 * 4 / 3 for w, h in [Image.open(io.BytesIO(r)).size for r in g.img]) / 1e6
zeilen = ['| Datei in `bereit/` | Lieferung | Dreiecke | Eckenschatten (größtes Material) | Bilder · GPU roh | KTX2 Datei · GPU | Lage / Einbau |', '|---|---|---|---|---|---|---|']
for k, e in sorted(L.items(), key=lambda x: x[1]['name']):
    if '/bd12/' in '/' + e['name'] + '/' : continue
    a = A[k]; n = e['name']; f = f'{O}/bereit/{n}.glb'; kt = f'{O}/bereit/ktx2/{n}.glb'
    am = e.get('ao_mat', {}); neu = max([v['texel_pro_m'] for v in am.values() if v['kante_px'] >= 512] or [0])
    big = max(am.items(), key=lambda x: x[1]['flaeche_m2']) if am else None
    aos = (f"neu, {a['ao_px']} px → {big[1]['kante_px']} px ({big[0]}, {big[1]['texel_pro_m']:.0f} Texel/m)" if big else 'neu') if e['ao'] == 'neu gebacken' else f"wie geliefert ({a['ao_px']} px)"
    g = GLB(f); nb = len(g.img)
    kts = f"{os.path.getsize(kt)/1e6:.1f} MB · ~{gpu(f)/4:.0f} MB".replace('.', ',') if os.path.exists(kt) and os.path.getsize(kt) > 0 else 'offen'
    h = E.get(n.split('/')[-1]); lage = ''
    if h: lage = (('ersetzt ' + h['reg']) if h['reg_steht'] else 'Registerhaus steht nicht (Schutzzone)') + (f", {len(h['kl'])} Block gestaucht" if h['kl'] else '')
    zeilen.append(f"| `{n}.glb` | {k.split('/')[0]} | {format(a['dreiecke'],',').replace(',','.')} | {aos} | {nb} · {gpu(f):.0f} MB | {kts} | {lage} |")
open(O + '/doku_tabelle.md', 'w').write('\n'.join(zeilen) + '\n'); print('\n'.join(zeilen))
