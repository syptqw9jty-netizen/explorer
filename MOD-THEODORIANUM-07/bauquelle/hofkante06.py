"""Only applied to the copy of the complete 05 model. Re-triangulate the concave edge."""
from werkstein06 import *
bb=bytearray((D/'hof.glb').read_bytes());l=struct.unpack_from('<I',bb,12)[0];g=json.loads(bb[20:20+l])
p=g['meshes'][0]['primitives'][1]
def arr(i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];t={5123:'H',5126:'f',5122:'h',5120:'b',5121:'B',5125:'I'}[a['componentType']]
 return np.frombuffer(bb,dtype=t,count=v['byteLength']//np.dtype(t).itemsize,offset=28+l+v.get('byteOffset',0)).reshape(a['count'],-1)
idx=arr(p['indices']).reshape(-1,3)
if idx[-5].tolist()==[26,21,16]:quit()
assert idx[-5:-2].tolist()==[[27,21,7],[26,6,12],[26,12,16]]
pos,no,uv,ao,tan=[arr(p['attributes'][k]) for k in ['POSITION','NORMAL','TEXCOORD_0','TEXCOORD_1','TANGENT']]
idx[-5:-2]=[[26,21,16],[21,6,16],[6,12,16]]
ix=[26,6,16]
ao[21]=np.round(np.r_[uv[21],1.]@np.linalg.solve(np.c_[uv[ix],np.ones(3)],ao[ix]))
no[21]=no[26];tan[21]=tan[26]
(D/'hof.glb').write_bytes(bb)
