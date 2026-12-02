#!/usr/bin/env python3
"""Baut die Gesamtkarte (GK) fuer Der Besucher aus den ChatGPT-Paketen PB1932_P01..P12.

- Liest daten/Register.json aus dem Nachtstand (Weltmatrix je Objekt, Westerntor-Ursprung =
  Spielkoordinaten).
- Kopiert die gewaehlten GLB nach daemmerungsrand/w/gk/m/<Paket>/ und biegt alle Texturpfade auf
  eine gemeinsame Materialbibliothek w/gk/tex/ um (eine Datei je Inhalt, 1K statt 2K-Kopien).
- Fernfassaden-Atlanten (1024) werden auf 512 verkleinert (nur in LOD2, also ab ca. 90 m).
- Materialnamen bekommen einen Inhaltsschluessel (gk:<name>:<hash>), damit gleiche Materialien
  ueber alle Haeuser hinweg im Spiel nur einmal existieren (Materialcache mat()).
- Schreibt w/gk/reg.json (kompakt) und w/gk/inventar.json (Herkunft jeder Datei).
Die Originalpakete werden nicht veraendert.

Aufruf: python3 tools/gk_build.py <Ordner mit entpackten Paketen> <daemmerungsrand>
"""
import hashlib, json, os, re, struct, sys
from PIL import Image

SRC, DST = sys.argv[1], sys.argv[2]
PK = {
    'P01': 'P01_Bahnhofstrasse', 'P03': 'P03_Schildern_Markt_Domplatz',
    'P03a': 'P03a_Marienplatz16_Vorgaengerhaus', 'P04': 'P04_Kamp_Heiersstrasse_Koenigstrasse_Grube',
    'P05a': 'P05a_Kirchen', 'P05b': 'P05b_Uekern_Busdorf_Abdinghof',
    'P06b': 'P06b_Paderquellen_Muehlenstrasse', 'P07': 'P07_Liboriberg_Stadtring',
    'P08a': 'P08a_Riemeke_Personstrasse', 'P11': 'P11_Strassenverkehr_PESAG_Bathe',
}
REQ_OK = {'P01', 'P03', 'P04', 'P08a', 'P11'}   # Requisiten, die draussen stehen
OUT = os.path.join(DST, 'w', 'gk')
os.makedirs(os.path.join(OUT, 'tex'), exist_ok=True)

reg = json.load(open(os.path.join(SRC, 'Nachtstand_Gesamtkarte', 'daten', 'Register.json')))
texmap = {}      # Quellpfad -> Bibliotheksname
LIB = {}         # Materialname -> Texturdateien
inv = {'texturen': {}, 'modelle': {}}


def h(b, n=10):
    return hashlib.sha256(b).hexdigest()[:n]


def lib_tex(src_path):
    """Quelltextur -> Name in der Bibliothek (Inhalt dedupliziert)."""
    if src_path in texmap:
        return texmap[src_path]
    p = src_path
    fern = '/fernfassaden/' in p
    m = re.search(r'/(2k)/([^/]+)_2k\.(jpg|png)$', p)
    if m:   # 2K-Kopie durch die 1K-Fassung derselben Reihe ersetzen
        alt = p.replace('/2k/', '/1k/').replace('_2k.', '_1k.')
        if os.path.exists(alt):
            p = alt
    raw = open(p, 'rb').read()
    stem = os.path.splitext(os.path.basename(p))[0]
    ext = os.path.splitext(p)[1].lower()
    if fern:
        im = Image.open(p).convert('RGB')
        if max(im.size) > 512:
            im = im.resize((512, 512 * im.size[1] // im.size[0]), Image.LANCZOS)
        name = 'fern_' + stem + '_' + h(raw, 6) + '.jpg'
        dst = os.path.join(OUT, 'tex', name)
        if not os.path.exists(dst):
            im.save(dst, quality=82, optimize=True)
    else:
        im = Image.open(p)
        name = stem + '_' + h(raw, 6) + ext
        dst = os.path.join(OUT, 'tex', name)
        if not os.path.exists(dst):
            if max(im.size) > 1024:
                k = 1024 / max(im.size)
                im = im.resize((round(im.size[0] * k), round(im.size[1] * k)), Image.LANCZOS)
                (im.convert('RGB').save(dst, quality=88, optimize=True) if ext == '.jpg' else im.save(dst, optimize=True))
            else:
                open(dst, 'wb').write(raw)
    texmap[src_path] = name
    inv['texturen'].setdefault(name, []).append(os.path.relpath(src_path, SRC))
    return name


def read_glb(f):
    b = open(f, 'rb').read()
    l0 = struct.unpack('<I', b[12:16])[0]
    j = json.loads(b[20:20 + l0])
    rest = b[20 + l0:]
    return j, rest


def write_glb(f, j, rest):
    js = json.dumps(j, separators=(',', ':'), ensure_ascii=False).encode()
    js += b' ' * ((4 - len(js) % 4) % 4)
    body = struct.pack('<II', len(js), 0x4E4F534A) + js + rest
    open(f, 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + len(body)) + body)


def convert(pkg, rel):
    srcf = os.path.join(SRC, PK[pkg], rel)
    outrel = pkg + '/' + rel.replace('/', '_')
    dst = os.path.join(OUT, 'm', outrel)
    if os.path.exists(dst):
        return outrel
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    j, rest = read_glb(srcf)
    base = os.path.dirname(srcf)
    for im in j.get('images', []):
        if 'uri' in im:
            src = os.path.normpath(os.path.join(base, im['uri']))
            im['uri'] = '../../tex/' + lib_tex(src)
    # Material-Schluessel aus Inhalt (Faktoren + Texturdateien)
    for m in j.get('materials', []):
        tex = []
        for k, v in m.get('pbrMetallicRoughness', {}).items():
            if isinstance(v, dict) and 'index' in v:
                tex.append(j['images'][j['textures'][v['index']]['source']].get('uri'))
        for k in ('normalTexture', 'occlusionTexture', 'emissiveTexture'):
            if k in m:
                tex.append(j['images'][j['textures'][m[k]['index']]['source']].get('uri'))
        sig = json.dumps([{k: v for k, v in m.items() if k != 'name'}, tex], sort_keys=True).encode()
        m['name'] = 'gk:' + (m.get('name') or 'm') + ':' + h(sig, 8)
        # Texturen aus dem GLB nehmen: das Spiel setzt sie aus der Bibliothek (einmal geladen fuer alle)
        slots = {}
        def lib(ti):
            return j['images'][j['textures'][ti]['source']]['uri'].split('/')[-1]
        pbr = m.get('pbrMetallicRoughness', {})
        if 'baseColorTexture' in pbr:
            slots['map'] = lib(pbr.pop('baseColorTexture')['index'])
        if 'metallicRoughnessTexture' in pbr:
            slots['mr'] = lib(pbr.pop('metallicRoughnessTexture')['index'])
        if 'normalTexture' in m:
            nt = m.pop('normalTexture'); slots['nor'] = lib(nt['index']); slots['ns'] = nt.get('scale', 1)
        if 'occlusionTexture' in m:
            m.pop('occlusionTexture')
        if 'emissiveTexture' in m:
            slots['emi'] = lib(m.pop('emissiveTexture')['index'])
        LIB[m['name']] = slots
    for k in ('textures', 'images', 'samplers'):
        j.pop(k, None)
    write_glb(dst, j, rest)
    inv['modelle'][outrel] = os.path.relpath(srcf, SRC)
    return outrel


out = []
for e in reg:
    p = e['paket']
    if p not in PK or e['option'] is not None:
        continue
    if e['art'] == 'modelle' or (e['art'] == 'requisiten' and p in REQ_OK):
        ebs = []
        for eb in sorted(e['ebenen'], key=lambda q: q['l']):
            ebs.append([eb['l'], convert(p, eb['f']), eb['t']])
        M = e['matrix']
        out.append({'k': e['key'], 'n': e['name'], 'a': e['art'][0], 'e': ebs,
                    'm': [round(M[i], 6) for i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)],
                    'g': [round(v, 2) for v in e['grenze']]})

json.dump(out, open(os.path.join(OUT, 'reg.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(LIB, open(os.path.join(OUT, 'lib.json'), 'w'), separators=(',', ':'))
# Handy-Fassung: halbe Kantenlaenge (Fernfassaden 256)
os.makedirs(os.path.join(OUT, 'tex512'), exist_ok=True)
for f in os.listdir(os.path.join(OUT, 'tex')):
    d = os.path.join(OUT, 'tex512', f)
    if os.path.exists(d):
        continue
    im = Image.open(os.path.join(OUT, 'tex', f))
    k = 0.5
    im2 = im.resize((max(64, round(im.size[0] * k)), max(64, round(im.size[1] * k))), Image.LANCZOS)
    (im2.convert('RGB').save(d, quality=85, optimize=True) if f.endswith('.jpg') else im2.save(d, optimize=True))
json.dump(inv, open(os.path.join(OUT, 'inventar.json'), 'w'), ensure_ascii=False, indent=0)
sz = lambda d: sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs)
print('Objekte', len(out), 'Modelle', len(inv['modelle']), 'Texturen', len(os.listdir(os.path.join(OUT, 'tex'))))
print('MB Modelle', round(sz(os.path.join(OUT, 'm')) / 1e6, 1), 'MB Texturen', round(sz(os.path.join(OUT, 'tex')) / 1e6, 1))

# Grundriss je Objekt (lokale Grenzen der Fernstufe; Knoten haben keine eigene Transformation)
for e in out:
    j, _ = read_glb(os.path.join(OUT, 'm', e['e'][-1][1]))
    mn = [1e9] * 3; mx = [-1e9] * 3
    for me in j['meshes']:
        for pr in me['primitives']:
            a = j['accessors'][pr['attributes']['POSITION']]
            for i in range(3):
                mn[i] = min(mn[i], a['min'][i]); mx[i] = max(mx[i], a['max'][i])
    e['b'] = [round(mn[0], 2), round(mn[2], 2), round(mx[0], 2), round(mx[2], 2), round(mx[1], 1)]
json.dump(out, open(os.path.join(OUT, 'reg.json'), 'w'), ensure_ascii=False, separators=(',', ':'))

# Telefon, Relief und Rauheit: Viertel der Kantenlaenge (w/gk/tex256)
os.makedirs(os.path.join(OUT, 'tex256'), exist_ok=True)
for f in os.listdir(os.path.join(OUT, 'tex')):
    if f.startswith('fern_') or not ('_nor' in f or '_orm' in f or '_rough' in f):
        continue
    d = os.path.join(OUT, 'tex256', f)
    if not os.path.exists(d):
        im = Image.open(os.path.join(OUT, 'tex', f))
        im2 = im.resize((max(64, im.size[0] // 4), max(64, im.size[1] // 4)), Image.LANCZOS)
        (im2.convert('RGB').save(d, quality=88) if f.endswith('.jpg') else im2.save(d))
