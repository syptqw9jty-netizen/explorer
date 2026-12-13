"""Minimal GLB reader/writer: decodes every accessor to numpy and rebuilds one clean binary buffer on save.
Keeps JSON (materials, extras, nodes, samplers) untouched except for the parts the caller edits."""
import json, struct
import numpy as np

CT = {5126: np.float32, 5123: np.uint16, 5121: np.uint8, 5122: np.int16, 5120: np.int8, 5125: np.uint32}
CT_INV = {np.dtype(v): k for k, v in CT.items()}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
NC_INV = {1: 'SCALAR', 2: 'VEC2', 3: 'VEC3', 4: 'VEC4', 16: 'MAT4'}


class Acc:
    """raw: stored values (original component type); norm: normalized flag."""
    def __init__(self, raw, normalized=False, target=None):
        self.raw = raw; self.normalized = normalized; self.target = target

    def f(self):
        a = self.raw.astype(np.float32)
        if self.normalized:
            info = np.iinfo(self.raw.dtype)
            a = a / info.max
            if info.min < 0: a = np.maximum(a, -1.0)
        return a

    @staticmethod
    def from_float(a, like=None):
        """encode float array with the component type of `like` (keeps quantization)"""
        if like is None or not like.normalized and like.raw.dtype == np.float32:
            return Acc(np.ascontiguousarray(a, np.float32))
        dt = like.raw.dtype
        if like.normalized:
            info = np.iinfo(dt)
            v = np.round(np.clip(a, -1 if info.min < 0 else 0, 1) * info.max).astype(dt)
            return Acc(v, True)
        return Acc(np.round(a).astype(dt))


class GLB:
    def __init__(self, path):
        b = open(path, 'rb').read()
        assert b[:4] == b'glTF'
        n = struct.unpack('<I', b[12:16])[0]
        self.j = json.loads(b[20:20 + n])
        off = 20 + n
        self.bin = b''
        if off < len(b):
            ln = struct.unpack('<I', b[off:off + 4])[0]
            self.bin = b[off + 8:off + 8 + ln]
        self.acc = [self._dec(i) for i in range(len(self.j.get('accessors', [])))]
        self.img = []
        for im in self.j.get('images', []):
            bv = self.j['bufferViews'][im['bufferView']]
            o = bv.get('byteOffset', 0)
            self.img.append(self.bin[o:o + bv['byteLength']])
        for _, _, p in self.prims():
            for v in p['attributes'].values(): self.acc[v].target = 34962
            if 'indices' in p: self.acc[p['indices']].target = 34963

    def _dec(self, i):
        a = self.j['accessors'][i]
        assert 'sparse' not in a
        dt = CT[a['componentType']]; nc = NC[a['type']]
        bv = self.j['bufferViews'][a['bufferView']]
        st = bv.get('byteStride', 0); off = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
        isz = np.dtype(dt).itemsize; sz = isz * nc; cnt = a['count']
        if st and st != sz:
            rows = np.frombuffer(self.bin, np.uint8, count=st * (cnt - 1) + sz, offset=off)
            arr = np.stack([rows[k * st:k * st + sz] for k in range(cnt)]).view(dt).reshape(cnt, nc)
        else:
            arr = np.frombuffer(self.bin, dt, count=cnt * nc, offset=off).reshape(cnt, nc)
        if nc == 1: arr = arr.reshape(cnt)
        return Acc(arr.copy(), a.get('normalized', False), bv.get('target'))

    def add(self, acc):
        self.acc.append(acc); return len(self.acc) - 1

    def prims(self):
        for mi, m in enumerate(self.j['meshes']):
            for pi, p in enumerate(m['primitives']):
                yield mi, pi, p

    def save(self, path):
        j = self.j
        # collect used accessors
        used = set()
        for _, _, p in self.prims():
            used |= set(p['attributes'].values())
            if 'indices' in p: used.add(p['indices'])
            for t in p.get('targets', []): used |= set(t.values())
        for s in j.get('skins', []):
            if 'inverseBindMatrices' in s: used.add(s['inverseBindMatrices'])
        for an in j.get('animations', []):
            for s in an['samplers']: used |= {s['input'], s['output']}
        order = sorted(used); remap = {o: n for n, o in enumerate(order)}
        out = bytearray(); bvs = []; accs = []

        def put(data, target=None):
            while len(out) % 4: out.append(0)
            bv = {'buffer': 0, 'byteOffset': len(out), 'byteLength': len(data)}
            if target: bv['target'] = target
            out.extend(data); bvs.append(bv); return len(bvs) - 1

        old = j.get('accessors', [])
        for o in order:
            A = self.acc[o]; raw = np.ascontiguousarray(A.raw)
            nc = 1 if raw.ndim == 1 else raw.shape[1]
            d = {'bufferView': None, 'componentType': CT_INV[raw.dtype], 'count': int(raw.shape[0]), 'type': NC_INV[nc]}
            if A.normalized: d['normalized'] = True
            data = raw.tobytes()
            # vertex attributes with 1/2-byte components must be 4-byte aligned per element
            isz = raw.dtype.itemsize
            if A.target != 34963 and (isz * nc) % 4:
                pad = 4 - (isz * nc) % 4
                stride = isz * nc + pad
                rows = np.zeros((raw.shape[0], stride), np.uint8)
                rows[:, :isz * nc] = raw.reshape(raw.shape[0], -1).view(np.uint8).reshape(raw.shape[0], isz * nc)
                bi = put(rows.tobytes(), A.target)
                bvs[bi]['byteStride'] = stride
            else:
                bi = put(data, A.target)
            d['bufferView'] = bi
            if o < len(old):
                for k in ('min', 'max', 'name'):
                    if k in old[o] and k != 'min' and k != 'max': d[k] = old[o][k]
            if A.target != 34963:
                fl = raw.reshape(raw.shape[0], -1)
                d['min'] = [x.item() for x in fl.min(0)]; d['max'] = [x.item() for x in fl.max(0)]
                if nc == 1: d['min'], d['max'] = d['min'], d['max']
            accs.append(d)
        # only POSITION needs min/max; keep for all vertex attrs except drop for matrices/indices is fine
        for i, im in enumerate(j.get('images', [])):
            im['bufferView'] = put(self.img[i])
        j['accessors'] = accs; j['bufferViews'] = bvs
        for _, _, p in self.prims():
            p['attributes'] = {k: remap[v] for k, v in p['attributes'].items()}
            if 'indices' in p: p['indices'] = remap[p['indices']]
            for t in p.get('targets', []):
                for k in t: t[k] = remap[t[k]]
        for s in j.get('skins', []):
            if 'inverseBindMatrices' in s: s['inverseBindMatrices'] = remap[s['inverseBindMatrices']]
        for an in j.get('animations', []):
            for s in an['samplers']: s['input'] = remap[s['input']]; s['output'] = remap[s['output']]
        while len(out) % 4: out.append(0)
        j['buffers'] = [{'byteLength': len(out)}]
        js = json.dumps(j, ensure_ascii=False, separators=(',', ':')).encode('utf8')
        while len(js) % 4: js += b' '
        total = 12 + 8 + len(js) + 8 + len(out)
        with open(path, 'wb') as f:
            f.write(b'glTF' + struct.pack('<II', 2, total))
            f.write(struct.pack('<I', len(js)) + b'JSON' + js)
            f.write(struct.pack('<I', len(out)) + b'BIN\x00' + bytes(out))


def prune_textures(g):
    """drop textures/images/samplers no material references any more"""
    j = g.j
    def refs(m):
        out = []
        def walk(o):
            if isinstance(o, dict):
                if 'index' in o and len(o) <= 4 and isinstance(o['index'], int) and any(k in o for k in ('texCoord', 'strength', 'scale')) or ('index' in o and set(o) <= {'index', 'texCoord', 'scale', 'strength', 'extensions', 'extras'}):
                    out.append(o)
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(m); return out
    R = [r for m in j.get('materials', []) for r in refs(m)]
    used_t = sorted({r['index'] for r in R})
    tmap = {o: n for n, o in enumerate(used_t)}
    T = [j['textures'][i] for i in used_t]
    for r in R: r['index'] = tmap[r['index']]
    used_i = sorted({t['source'] for t in T if 'source' in t})
    imap = {o: n for n, o in enumerate(used_i)}
    j['images'] = [j['images'][i] for i in used_i]; g.img = [g.img[i] for i in used_i]
    for t in T:
        if 'source' in t: t['source'] = imap[t['source']]
    used_s = sorted({t['sampler'] for t in T if 'sampler' in t})
    smap = {o: n for n, o in enumerate(used_s)}
    if 'samplers' in j: j['samplers'] = [j['samplers'][i] for i in used_s]
    for t in T:
        if 'sampler' in t: t['sampler'] = smap[t['sampler']]
    j['textures'] = T
    if not j.get('samplers'): j.pop('samplers', None)
