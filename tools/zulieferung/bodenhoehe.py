"""Bodenhöhe aus t000 (Boden) und Kachel-Flächen unter 0,6 m an Weltpunkten. python3 bodenhoehe.py x,z x,z ..."""
import sys, json; sys.path.insert(0, '/home/claude/werk')
import numpy as np; from gio import GLB; import aobake
T = '/home/claude/explorer/daemmerungsrand/w/t/'
pts = [tuple(map(float, a.split(','))) for a in sys.argv[1:]]
idx = json.load(open(T + 'index.json'))
def hoehe(f, x, z):
    res = []
    for q in aobake.prim_list(GLB(T + f)):
        P = q['P']; I = q['I']; A = P[I]  # n,3,3
        mnx = A[:, :, 0].min(1); mxx = A[:, :, 0].max(1); mnz = A[:, :, 2].min(1); mxz = A[:, :, 2].max(1)
        k = np.where((mnx <= x) & (mxx >= x) & (mnz <= z) & (mxz >= z))[0]
        for i in k:
            a, b, c = A[i]; v0 = c - a; v1 = b - a; v2 = np.array([x, 0, z]) - a
            d00 = v0[0]*v0[0]+v0[2]*v0[2]; d01 = v0[0]*v1[0]+v0[2]*v1[2]; d11 = v1[0]*v1[0]+v1[2]*v1[2]; d20 = v2[0]*v0[0]+v2[2]*v0[2]; d21 = v2[0]*v1[0]+v2[2]*v1[2]
            den = d00*d11-d01*d01
            if abs(den) < 1e-9: continue
            u = (d11*d20-d01*d21)/den; v = (d00*d21-d01*d20)/den
            if u >= -1e-4 and v >= -1e-4 and u+v <= 1+1e-4:
                y = a[1]+u*(c[1]-a[1])+v*(b[1]-a[1])
                if y < 1.0: res.append(round(float(y), 3))
    return res
for x, z in pts:
    out = {}
    for t in idx:
        if (x - t['x'])**2 + (z - t['z'])**2 < (t['r'] + 5)**2:
            h = hoehe(t['f'], x, z)
            if h: out[t['f']] = sorted(set(h))
    print(x, z, out)
