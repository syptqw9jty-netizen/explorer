"""Keep vertex positions exact. Pack normals and the light map after the tangent step."""
import numpy as np
from pathlib import Path
import struct,json,sys
A=Path(__file__).resolve().parents[1]

for path in sorted(A.glob('*.glb')):
 if '_roh' in path.stem or path.stem in ['treppen','nebenbauten']:continue
 if len(sys.argv)>1 and path.stem not in sys.argv[1:]:continue
 b=path.read_bytes();n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n]);data=b[28+n:];rep={}
 for m in g['meshes']:
  for p in m['primitives']:
   for attr in ['NORMAL','TEXCOORD_1']:
    if attr not in p['attributes']:continue
    a=g['accessors'][p['attributes'][attr]]
    if a['componentType']!=5126:continue
    i=a['bufferView'];v=g['bufferViews'][i];q=3 if attr=='NORMAL' else 2
    assert a.get('byteOffset',0)==0 and v['byteLength']==a['count']*q*4
    x=np.frombuffer(data,dtype='<f4',count=a['count']*q,offset=v.get('byteOffset',0)).reshape(-1,q)
    if q==3:
     y=np.zeros((len(x),4),dtype='<i2');y[:,:3]=np.round(np.clip(x,-1,1)*32767).astype('<i2')
     a['componentType']=5122;v['byteStride']=8
    else:
     if x.min()<-.00002 or x.max()>1.00002:continue
     y=np.round(np.clip(x,0,1)*65535).astype('<u2');a['componentType']=5123;v['byteStride']=4
    a['normalized']=True;rep[i]=y.tobytes()
    for name in ['min','max']:
     if name in a:a[name]=getattr(y,name)(axis=0)[:q].tolist()
 new=bytearray()
 for i,v in enumerate(g['bufferViews']):
  offset=v.get('byteOffset',0);part=rep.get(i,data[offset:offset+v['byteLength']])
  while len(new)%4:new.append(0)
  v['byteOffset']=len(new);v['byteLength']=len(part);new.extend(part)
 g['buffers'][0]['byteLength']=len(new);s=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();s+=b' '*(-len(s)%4);new+=b'\0'*(-len(new)%4)
 path.write_bytes(struct.pack('<III',0x46546c67,2,28+len(s)+len(new))+struct.pack('<II',len(s),0x4e4f534a)+s+struct.pack('<II',len(new),0x004e4942)+new)
 print(path.name,len(b),path.stat().st_size,flush=True)

