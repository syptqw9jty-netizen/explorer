import json,struct,io,copy
from pathlib import Path
import numpy as np
from PIL import Image
DT={5126:'<f4',5125:'<u4',5123:'<u2',5122:'<i2',5121:'u1',5120:'i1'}
SZ={'VEC3':3,'VEC2':2,'SCALAR':1,'VEC4':4,'MAT4':16}
def read(path):
 b=Path(path).read_bytes();n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n]);return g,b[28+n:]
def array(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];off=v.get('byteOffset',0)+a.get('byteOffset',0);dt=np.dtype(DT[a['componentType']]);d=SZ[a['type']]
 if 'byteStride'in v:
  z=np.ndarray((a['count'],d),dtype=dt,buffer=b,offset=off,strides=(v['byteStride'],dt.itemsize)).copy()
 else:z=np.frombuffer(b,dtype=dt,count=a['count']*d,offset=off).reshape(-1,d).copy()
 if a.get('normalized'):
  info=np.iinfo(dt);z=np.maximum(-1,z.astype('f')/info.max)
 return z
class Writer:
 def __init__(self):self.g={'asset':{'version':'2.0','generator':'Rathaus 1933 · Quellenbasierte Rekonstruktionsstudie'},'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'meshes':[],'materials':[],'textures':[],'images':[],'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':10497,'wrapT':10497}],'bufferViews':[],'accessors':[]};self.b=bytearray()
 def raw(self,b,target=None,stride=None):
  while len(self.b)%4:self.b.append(0)
  v={'buffer':0,'byteOffset':len(self.b),'byteLength':len(b)}
  if target:v['target']=target
  if stride:v['byteStride']=stride
  self.g['bufferViews'].append(v);self.b.extend(b);return len(self.g['bufferViews'])-1
 def acc(self,a,typ='VEC3',component=5126,normalized=False):
  a=np.ascontiguousarray(a,dtype=DT[component]);stride=None
  if a.ndim==2 and a.shape[1]==3 and component in [5120,5121,5122,5123]:
   stride=4 if a.dtype.itemsize==1 else 8;pad=np.zeros((len(a),stride//a.dtype.itemsize),a.dtype);pad[:,:3]=a;v=self.raw(pad.tobytes(),34962,stride)
  else:v=self.raw(a.tobytes(),34963 if typ=='SCALAR'else 34962)
  z={'bufferView':v,'componentType':component,'count':int(len(a)),'type':typ}
  if normalized:z['normalized']=True
  if component==5126 and typ=='VEC3':z.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  self.g['accessors'].append(z);return len(self.g['accessors'])-1
 def tex(self,data,name,mime='image/jpeg'):
  idx=len(self.g['images']);self.g['images'].append({'bufferView':self.raw(data),'mimeType':mime,'name':name});self.g['textures'].append({'source':idx,'sampler':0});return idx
 def image(self,a,name,quality=90):
  if not isinstance(a,Image.Image):a=Image.fromarray(np.uint8(a))
  s=io.BytesIO();a.save(s,'JPEG',quality=quality,subsampling=0,optimize=True);return self.tex(s.getvalue(),name)
 def mesh(self,name,prims,extras=None):
  mi=len(self.g['meshes']);self.g['meshes'].append({'name':name,'primitives':prims});n={'name':name,'mesh':mi}
  if extras:n['extras']=extras
  self.g['nodes'].append(n);self.g['scenes'][0]['nodes'].append(len(self.g['nodes'])-1)
 def save(self,path):
  self.g['buffers']=[{'byteLength':len(self.b)}];s=json.dumps(self.g,separators=(',',':'),ensure_ascii=False).encode();s+=b' '*((-len(s))%4);b=bytes(self.b);b+=b'\0'*((-len(b))%4);out=struct.pack('<III',0x46546c67,2,28+len(s)+len(b))+struct.pack('<I4s',len(s),b'JSON')+s+struct.pack('<I4s',len(b),b'BIN\0')+b;Path(path).write_bytes(out)
