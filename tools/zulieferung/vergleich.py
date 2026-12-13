import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from gio import GLB
import aobake
def info(f):
    g = GLB(f); PR = aobake.prim_list(g)
    P = np.concatenate([q['P'] for q in PR]); tris = sum(len(q['I']) for q in PR)
    pos = set(map(tuple, np.round(P, 3).tolist()))
    mats = sorted(m.get('name') for m in g.j['materials'])
    ex = {m['name']: m.get('extras') for m in g.j['materials'] if m.get('extras')}
    return dict(tris=tris, lo=P.min(0).round(4).tolist(), hi=P.max(0).round(4).tolist(), pos=pos, mats=mats, ex=ex, nodes=[n.get('name') for n in g.j['nodes']])
for a, b in zip(sys.argv[1::2], sys.argv[2::2]):
    A, B = info(a), info(b)
    ok = A['tris'] == B['tris'] and A['lo'] == B['lo'] and A['hi'] == B['hi'] and A['mats'] == B['mats'] and A['ex'] == B['ex'] and A['nodes'] == B['nodes']
    d = len(A['pos'] ^ B['pos'])
    print(('GLEICH ' if ok and d == 0 else 'ABWEICHUNG ') + b.split('/')[-1], 'Dreiecke', A['tris'], B['tris'], 'Positionsdifferenz', d, 'bbox', A['lo'] == B['lo'] and A['hi'] == B['hi'], 'Materialien+Extras', A['mats'] == B['mats'] and A['ex'] == B['ex'], 'Knoten', A['nodes'] == B['nodes'])
