"""Neue Modell-Lieferungen vom Zweig zulieferung aufbereiten.
python3 pipeline.py  → holt den Zweig, findet neue/geänderte MOD-…-Ordner mit GLB, prüft, backt Eckenschatten, rendert Vorher/Nachher,
legt Ergebnis in /home/claude/out/bereit/ ab und schreibt /home/claude/out/neu.json (Liste der bearbeiteten Dateien)."""
import subprocess, json, os, sys, struct, io, re
sys.path.insert(0, '/home/claude/werk')
R = '/home/claude/explorer'; Z = '/home/claude/zl'; O = '/home/claude/out'
DONE = O + '/erledigt.json'
done = json.load(open(DONE)) if os.path.exists(DONE) else {}
sh = lambda c: subprocess.run(c, shell=True, capture_output=True, text=True, cwd=R).stdout
sh('git fetch -q --depth=50 --filter=blob:none origin +refs/heads/zulieferung:refs/remotes/origin/zulieferung')
files = sh('git ls-tree -r origin/zulieferung').splitlines()
glbs = [(l.split()[2], l.split('\t')[1]) for l in files if l.endswith('.glb')]
neu = []
for blob, path in glbs:
    d = path.split('/')[0]
    if not d.startswith('MOD-') or done.get(path) == blob or not re.search(os.environ.get('NUR', '.'), path): continue
    os.makedirs(f'{Z}/{d}', exist_ok=True)
    for l in files:
        p = l.split('\t')[1]
        if p.startswith(d + '/') and not p.endswith(('.jpg', '.png')) or p == path:
            subprocess.run(f'git show origin/zulieferung:"{p}" > "{Z}/{p}"', shell=True, cwd=R)
    neu.append((d, path, blob))
out = []
for d, path, blob in neu:
    src = f'{Z}/{path}'; name = os.path.basename(path)
    b = open(src, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n])
    # vorhandene Eckenschatten: wie groß?
    from PIL import Image
    from gio import GLB
    g = GLB(src); occ = []
    for m in j.get('materials', []):
        if 'occlusionTexture' in m:
            t = j['textures'][m['occlusionTexture']['index']]
            w, h = Image.open(io.BytesIO(g.img[t['source']])).size; occ.append(max(w, h))
    grob = bool(occ) and max(occ) < 512
    args = '--neu' if (grob or not occ) else ''
    try: karte = json.load(open(f'{Z}/{d}/karte.json'))
    except Exception: karte = {}
    if 'dom.glb' in str(karte.get('ausrichtung', '')):
        args += ' --max 2048 --zusatz /home/claude/explorer/daemmerungsrand/v/m/dom.glb /home/claude/out/bereit/dom_west.glb /home/claude/out/bereit/dom_paradies.glb'
    ziel = f'{O}/ao/{name}'
    if occ and not grob:
        subprocess.run(f'cp "{src}" "{ziel}"', shell=True); arbeit = f'unverändert (Eckenschatten von ChatGPT, {min(occ)}–{max(occ)} px)'
    else:
        r = subprocess.run(f'python3 /home/claude/werk/aobake.py "{src}" "{ziel}" {args} --skip "Schatten$" --json "{ziel}.json"', shell=True, capture_output=True, text=True)
        arbeit = ('Eckenschatten neu gebacken (geliefert ' + f'{min(occ)}–{max(occ)} px)' if occ else 'Eckenschatten gebacken') if r.returncode == 0 else 'FEHLER ' + r.stderr[-300:]
    val = subprocess.run(f'node /home/claude/werk/val.mjs "{ziel}"', shell=True, capture_output=True, text=True).stdout.strip()
    cmp_ = subprocess.run(f'python3 /home/claude/werk/vergleich.py "{src}" "{ziel}"', shell=True, capture_output=True, text=True).stdout.strip()
    bereit = name.replace('-', '_'); subprocess.run(f'cp "{ziel}" "{O}/bereit/{bereit}"', shell=True)
    # Vorher/Nachher-Ansicht der Eckenschatten, Kamera aus der Modellgröße
    import numpy as np, aobake
    P = np.concatenate([q['P'] for q in aobake.prim_list(GLB(ziel))]); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; h = hi[1] - lo[1]; wdt = hi[0] - lo[0]
    cam = [float(c[0] + wdt * .25), float(lo[1] + 1.7), float(hi[2] + max(h, wdt) * .9), float(c[0]), float(lo[1] + h * .45), float(c[2])]
    J = []
    for tag, f in (('vor', src), ('nach', ziel)):
        J.append({'out': f'{O}/bild/p_{bereit}_{tag}_ao.jpg', 'licht': 'tag', 'aoview': 1, 'w': 600, 'h': 600, 'boden': float(lo[1]), 'kamera': cam, 'modelle': [{'f': f}]})
        J.append({'out': f'{O}/bild/p_{bereit}_{tag}_tag.jpg', 'licht': 'tag', 'w': 600, 'h': 600, 'boden': float(lo[1]), 'schatten': 40, 'kamera': cam, 'modelle': [{'f': f}]})
    json.dump(J, open('/tmp/pj.json', 'w'))
    subprocess.run('node render.mjs /tmp/pj.json', shell=True, cwd='/home/claude/werk/render', capture_output=True)
    from tafel import tafel
    B = f'{O}/bild/p_{bereit}_'
    tafel(f'{d} · Eckenschatten geliefert / aufbereitet', [''], ['geliefert', 'aufbereitet', 'Spiel-Licht geliefert', 'Spiel-Licht aufbereitet'],
          [[B + 'vor_ao.jpg', B + 'nach_ao.jpg', B + 'vor_tag.jpg', B + 'nach_tag.jpg']], f'{O}/pruef/zu-{bereit[:-4]}.jpg', breite=1600)
    out.append(dict(ordner=d, datei=name, bereit=bereit, blob=blob, arbeit=arbeit, validator=val, vergleich=cmp_, mb=round(os.path.getsize(ziel) / 1e6, 2)))
    print(d, name, arbeit, '|', val.split('|')[0].strip(), '|', cmp_[:60], flush=True)
json.dump(out, open(O + '/neu' + os.environ.get('TAG', '') + '.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'neue Modelle')
