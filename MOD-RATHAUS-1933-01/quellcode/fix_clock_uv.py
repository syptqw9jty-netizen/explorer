import json,struct
from pathlib import Path
import numpy as np
from gltf_util import read,array
p=Path('MOD-RATHAUS-1933-01/rathaus_innen_og.glb');g,b=read(p);raw=bytearray(b)
for mesh in g['meshes']:
 for pr in mesh['primitives']:
  if g['materials'][pr['material']]['name']!='RH33_Uhrblaetter':continue
  k=pr['attributes']['TEXCOORD_0'];ac=g['accessors'][k];view=g['bufferViews'][ac['bufferView']];uv=array(g,b,k);pp=array(g,b,pr['attributes']['POSITION']);sec=(uv[:,0]>.5)&(pp[:,1]>6.9)&(pp[:,1]<7.6);uv[sec,0]-=.5;uv[:,1]=1-uv[:,1]
  if ac['componentType']==5123:ar=np.rint(np.clip(uv,0,1)*65535).astype('<u2')
  else:ar=uv.astype('<f4')
  off=view.get('byteOffset',0)+ac.get('byteOffset',0);raw[off:off+len(ar.tobytes())]=ar.tobytes()
js=json.dumps(g,ensure_ascii=False,separators=(',',':')).encode();js+=b' '*((-len(js))%4);p.write_bytes(struct.pack('<III',0x46546c67,2,28+len(js)+len(raw))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(raw),b'BIN\0')+raw)
