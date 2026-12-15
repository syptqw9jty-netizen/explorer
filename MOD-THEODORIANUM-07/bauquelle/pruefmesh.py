import numpy as np, json,struct,math
from pathlib import Path
C=math.cos(3.016580274820314); S=math.sin(3.016580274820314)
M=np.array([[C,-S],[S,C]])
def welt(p):return np.array(p)@M+[575,-85]
def lokal(p):return (np.array(p)-[575,-85])@M.T
def glb(path):
 d=Path(path).read_bytes();n=struct.unpack_from('<I',d,12)[0];g=json.loads(d[20:20+n])
 def attr(i):
  a=g['accessors'][i];v=g['bufferViews'][a['bufferView']]
  dt={5126:'<f4',5125:'<u4',5123:'<u2',5122:'<i2',5121:'u1',5120:'i1'}[a['componentType']];dim={'VEC3':3,'VEC2':2,'SCALAR':1}[a['type']]
  r=np.ndarray((a['count'],dim),dtype=dt,buffer=d,offset=28+n+v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',dim*np.dtype(dt).itemsize),np.dtype(dt).itemsize)).copy()
  return r/np.iinfo(dt).max if a.get('normalized') else r
 for node in g['nodes']:
  if 'mesh' not in node: continue
  assert 'rotation' not in node and 'matrix' not in node
  for p in g['meshes'][node['mesh']]['primitives']:
   a=attr(p['attributes']['POSITION']).astype(float)*node.get('scale',1)+node.get('translation',0)
   f=attr(p['indices']).reshape(-1,3)if 'indices'in p else np.arange(len(a)).reshape(-1,3)
   yield g['materials'][p['material']].get('name',''),a[f]
if __name__=='__main__':
 for m in ['t000','t022','t023','t028']:
  print(m)
  for mat,V in glb(m+'.glb'):
   V[:,:,[0,2]]=lokal(V[:,:,[0,2]])
   F=V[((V.max(1)>[-17,-10,-32])&(V.min(1)<[38,40,39])).all(1)]
   if len(F): print(mat,len(F),F.min((0,1)).round(2),F.max((0,1)).round(2))
