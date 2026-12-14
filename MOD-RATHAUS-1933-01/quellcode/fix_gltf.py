import json,struct
from pathlib import Path
for p in Path('MOD-RATHAUS-1933-01').glob('*.glb'):
 b=p.read_bytes();n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n]);buf=b[28+n:];g['extensionsRequired']=['KHR_mesh_quantization']
 for m in g['meshes']:
  for pr in m['primitives']:
   a=pr['attributes']
   if 'TEXCOORD_1'in a and 'TEXCOORD_0'not in a:a['TEXCOORD_0']=a['TEXCOORD_1']
 s=json.dumps(g,ensure_ascii=False,separators=(',',':')).encode();s+=b' '*((-len(s))%4);out=struct.pack('<III',0x46546c67,2,28+len(s)+len(buf))+struct.pack('<I4s',len(s),b'JSON')+s+struct.pack('<I4s',len(buf),b'BIN\0')+buf;p.write_bytes(out)
