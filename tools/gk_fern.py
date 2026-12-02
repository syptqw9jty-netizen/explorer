#!/usr/bin/env python3
"""Fernstadt fuer die Gesamtkarte: alle Fernstufen (LOD2) der Paket-Haeuser in EINER Datei.

Statt hunderter Einzeldateien mit je eigenem Fassadenbild entstehen zwei Netze:
  fass  – Fassaden mit einem gemeinsamen Atlas (w/gk/fern_atlas_2k.jpg, Telefon _1k)
  rest  – Daecher, Sockel, Kanten mit Eckfarben (Mittelwert der Bibliothekstextur), ohne Bild
Jede Ecke traegt die Hausnummer (_HID = Index in reg.json). Das Spiel blendet damit einzelne
Haeuser aus, sobald ihre Nah- oder Mittelstufe geladen ist, und die geschuetzten Orte ganz.
Hoehe: Gelaendehoehe aus w/hoe (wie hAt im Spiel: min(0,7, Wert/200)), tiefste der vier Ecken.

Aufruf: python3 tools/gk_fern.py daemmerungsrand
"""
import json, math, os, struct, sys
import numpy as np
from PIL import Image

D = sys.argv[1]
G = os.path.join(D, 'w', 'gk')
reg = json.load(open(os.path.join(G, 'reg.json')))
lib = json.load(open(os.path.join(G, 'lib.json')))
HT = {}


def hoe(x, z):
    gx = (x + 1250) * 2; gz = (z + 1350) * 2; i = int(gx // 500); j = int(gz // 500)
    if (i, j) not in HT:
        f = os.path.join(D, 'w', 'hoe', '%d_%d.png' % (i, j))
        HT[(i, j)] = np.array(Image.open(f).convert('RGB'))[:, :, 0] if os.path.exists(f) else None
    t = HT[(i, j)]
    if t is None:
        return 0.0
    return min(0.7, t[int(gz) - j * 500, int(gx) - i * 500] / 200.0)


def read_glb(f):
    b = open(f, 'rb').read()
    l0 = struct.unpack('<I', b[12:16])[0]
    j = json.loads(b[20:20 + l0])
    l1 = struct.unpack('<I', b[20 + l0:24 + l0])[0]
    return j, b[28 + l0:28 + l0 + l1]


CT = {5126: ('f4', 4), 5123: ('u2', 2), 5125: ('u4', 4), 5121: ('u1', 1)}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}


def acc(j, bin_, k):
    a = j['accessors'][k]; bv = j['bufferViews'][a['bufferView']]
    dt, sz = CT[a['componentType']]; n = NC[a['type']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    stride = bv.get('byteStride', sz * n)
    raw = np.frombuffer(bin_, dtype=np.uint8, count=stride * (a['count'] - 1) + sz * n, offset=off)
    out = np.lib.stride_tricks.as_strided(raw, shape=(a['count'], sz * n), strides=(stride, 1)).copy()
    return out.view('<' + dt).reshape(a['count'], n).astype(np.float64 if dt == 'f4' else np.int64)


avgcache = {}


def avg(fn):
    if fn not in avgcache:
        im = Image.open(os.path.join(G, 'tex', fn)).convert('RGB').resize((8, 8))
        avgcache[fn] = np.array(im).reshape(-1, 3).mean(0) / 255.0
    return avgcache[fn]


# Atlas: ein Feld je Haus mit Fassadenbild
fass_keys = []
for idx, e in enumerate(reg):
    if e['a'] != 'm':
        continue
    j, _ = read_glb(os.path.join(G, 'm', e['e'][-1][1]))
    for m in j['materials']:
        if m['name'].startswith('gk:low_') and lib.get(m['name'], {}).get('map'):
            fass_keys.append((idx, lib[m['name']]['map']))
            break
N = len(fass_keys); COLS = math.ceil(math.sqrt(N)); ROWS = math.ceil(N / COLS)
cell = {}
for res, tag in ((2048, '2k'), (1024, '1k')):
    cw = res // COLS; ch = res // COLS
    at = Image.new('RGB', (res, res), (90, 85, 78))
    for n, (idx, fn) in enumerate(fass_keys):
        c, r = n % COLS, n // COLS
        im = Image.open(os.path.join(G, 'tex', fn)).convert('RGB').resize((cw - 2, ch - 2), Image.LANCZOS)
        at.paste(im, (c * cw + 1, r * ch + 1))
        if tag == '2k':
            cell[idx] = (c * cw + 1, r * ch + 1, cw - 2, ch - 2, res)
    at.save(os.path.join(G, 'fern_atlas_%s.jpg' % tag), quality=84, optimize=True)

parts = {'fass': {'p': [], 'n': [], 't': [], 'h': [], 'i': []}, 'rest': {'p': [], 'n': [], 'c': [], 'h': [], 'i': []}}
for idx, e in enumerate(reg):
    if e['a'] != 'm':
        continue
    m = e['m']; M = np.array([[m[0], m[1], m[2], m[3]], [m[4], m[5], m[6], m[7]], [m[8], m[9], m[10], m[11]]])
    y0 = min(hoe(*p) for p in [(e['g'][0], e['g'][1]), (e['g'][2], e['g'][1]), (e['g'][2], e['g'][3]), (e['g'][0], e['g'][3])])
    j, bn = read_glb(os.path.join(G, 'm', e['e'][-1][1]))
    for me in j['meshes']:
        for pr in me['primitives']:
            mat = j['materials'][pr['material']]; name = mat['name']
            if ':boden:' in name:
                continue
            P = acc(j, bn, pr['attributes']['POSITION'])
            Nn = acc(j, bn, pr['attributes']['NORMAL'])
            I = acc(j, bn, pr['indices']).reshape(-1) if 'indices' in pr else np.arange(len(P))
            Pw = P @ M[:, :3].T + M[:, 3]; Pw[:, 1] += y0
            Nw = Nn @ M[:, :3].T; Nw /= np.maximum(1e-6, np.linalg.norm(Nw, axis=1, keepdims=True))
            if name.startswith('gk:low_') and idx in cell:
                T = acc(j, bn, pr['attributes']['TEXCOORD_0'])
                x, y, w, h, res = cell[idx]
                T = np.clip(T, 0, 1); T[:, 0] = (x + T[:, 0] * w) / res; T[:, 1] = (y + T[:, 1] * h) / res
                q = parts['fass']; base = sum(len(a) for a in q['p'])
                q['p'].append(Pw); q['n'].append(Nw); q['t'].append(T); q['h'].append(np.full(len(Pw), idx)); q['i'].append(I + base)
            else:
                s = lib.get(name, {}); col = np.array(mat.get('pbrMetallicRoughness', {}).get('baseColorFactor', [1, 1, 1, 1])[:3])
                if s.get('map'):
                    col = col * avg(s['map'])
                q = parts['rest']; base = sum(len(a) for a in q['p'])
                q['p'].append(Pw); q['n'].append(Nw); q['c'].append(np.tile(col, (len(Pw), 1))); q['h'].append(np.full(len(Pw), idx)); q['i'].append(I + base)

# GLB schreiben
blob = bytearray(); views = []; accs = []; meshes = []; nodes = []


def add(arr, dt, typ, target, minmax=False):
    global blob
    a = np.ascontiguousarray(arr.astype(dt))
    while len(blob) % 4:
        blob += b'\0'
    off = len(blob); blob += a.tobytes()
    views.append({'buffer': 0, 'byteOffset': off, 'byteLength': a.nbytes, **({'target': target} if target else {})})
    acc_ = {'bufferView': len(views) - 1, 'componentType': {'float32': 5126, 'uint32': 5125}[str(a.dtype)],
            'count': len(a), 'type': typ}
    if minmax:
        acc_['min'] = a.min(0).tolist(); acc_['max'] = a.max(0).tolist()
    accs.append(acc_)
    return len(accs) - 1


mats = [{'name': 'gk:fern_fass', 'pbrMetallicRoughness': {'metallicFactor': 0, 'roughnessFactor': 0.92}},
        {'name': 'gk:fern_rest', 'pbrMetallicRoughness': {'metallicFactor': 0, 'roughnessFactor': 0.9}}]
for k, nm in (('fass', 0), ('rest', 1)):
    q = parts[k]
    P = np.concatenate(q['p']); Nn = np.concatenate(q['n']); Hh = np.concatenate(q['h']).astype(np.float32); I = np.concatenate(q['i'])
    at = {'POSITION': add(P, np.float32, 'VEC3', 34962, True), 'NORMAL': add(Nn, np.float32, 'VEC3', 34962), '_HID': add(Hh, np.float32, 'SCALAR', 34962)}
    if k == 'fass':
        at['TEXCOORD_0'] = add(np.concatenate(q['t']), np.float32, 'VEC2', 34962)
    else:
        at['COLOR_0'] = add(np.concatenate(q['c']), np.float32, 'VEC3', 34962)
    ii = add(I, np.uint32, 'SCALAR', 34963)
    meshes.append({'name': k, 'primitives': [{'attributes': at, 'indices': ii, 'material': nm}]})
    nodes.append({'name': 'fern_' + k, 'mesh': len(meshes) - 1})
    print(k, 'Ecken', len(P), 'Dreiecke', len(I) // 3)
gl = {'asset': {'version': '2.0', 'generator': 'gk_fern.py'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(nodes)))}],
      'nodes': nodes, 'meshes': meshes, 'materials': mats, 'accessors': accs, 'bufferViews': views,
      'buffers': [{'byteLength': len(blob)}]}
js = json.dumps(gl, separators=(',', ':')).encode(); js += b' ' * ((4 - len(js) % 4) % 4)
while len(blob) % 4:
    blob += b'\0'
body = struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(blob), 0x004E4942) + bytes(blob)
open(os.path.join(G, 'fern.glb'), 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + len(body)) + body)
print('Atlas', N, 'Haeuser', COLS, 'Spalten', 'Datei MB', round(os.path.getsize(os.path.join(G, 'fern.glb')) / 1e6, 1))
