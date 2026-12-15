"""Reduce baked occlusion memory in the streamed meshes. Keep the master maps alongside."""
from pathlib import Path
import struct,json,io
from PIL import Image
A=Path(__file__).resolve().parents[1]

for p in A.glob('*.glb'):
 if '_roh' in p.stem or p.stem in ('treppen','nebenbauten'):continue
 raw=p.read_bytes();n=struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:20+n]);b=raw[n+28:];change={}
 for im in g['images']:
  if not im['name'].lower().endswith('_ao'):continue
  vi=im['bufferView'];v=g['bufferViews'][vi]
  ch=Image.open(io.BytesIO(b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']])).convert('L')
  limit=512 if p.stem in ('baumreihe','gitter','hofdetails','fluegel') else 2048 if p.stem in ('aussen','portal','hof') else 1024
  if ch.width<=limit:continue
  ch.thumbnail((limit,limit),Image.Resampling.LANCZOS)
  out=io.BytesIO();ch.save(out,'JPEG',quality=91,optimize=True);change[vi]=out.getvalue()
 if not change:continue
 buf=bytearray()
 for i,v in enumerate(g['bufferViews']):
  while len(buf)%4:buf.append(0)
  offset=v.get('byteOffset',0);data=change.get(i,b[offset:offset+v['byteLength']])
  v['byteOffset']=len(buf);v['byteLength']=len(data);buf.extend(data)
 g['buffers'][0]['byteLength']=len(buf)
 j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*(-len(j)%4);buf+=b'\0'*(-len(buf)%4)
 p.write_bytes(struct.pack('<III',0x46546c67,2,28+len(j)+len(buf))+struct.pack('<II',len(j),0x4e4f534a)+j+struct.pack('<II',len(buf),0x004e4942)+buf)
 print(p.name,len(raw),p.stat().st_size)
