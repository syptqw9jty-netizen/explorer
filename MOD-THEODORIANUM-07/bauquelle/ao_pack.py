import sys
from pathlib import Path
import json,struct,io
from PIL import Image,ImageFilter
ROOT=Path(__file__).resolve().parents[1]
A=ROOT
for path in A.glob('*.glb'):
 if path.stem not in ['aussen', 'rueckfassaden', 'fenster_hof', 'fenster_rueck', 'werkdetails', 'dach', 'hof', 'portal', 'plastik', 'gitter', 'baumreihe', 'fluegel', 'erdgeschoss', 'erstes_og', 'zweites_og', 'anschluesse', 'figuren_mitte', 'figuren_turm', 'stifter', 'madonna', 'hofdetails']:continue
 if len(sys.argv)>1 and path.stem not in sys.argv[1:]:continue
 b=path.read_bytes();n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n]);buf=b[28+n:];replacements={}
 for im in g.get('images',[]):
  if '_ao'in im.get('name','').lower():
   vi=im['bufferView'];v=g['bufferViews'][vi];data=buf[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
   q=Image.open(io.BytesIO(data)).convert('RGB').filter(ImageFilter.GaussianBlur(.45));out=io.BytesIO();q.save(out,'JPEG',quality=84,optimize=True);replacements[vi]=out.getvalue();(A/'texturen'/f'{path.stem}_ao.jpg').write_bytes(out.getvalue())
 new=bytearray()
 for i,v in enumerate(g['bufferViews']):
  data=replacements.get(i,buf[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']])
  while len(new)%4:new.append(0)
  v['byteOffset']=len(new);v['byteLength']=len(data);new.extend(data)
 g['buffers'][0]['byteLength']=len(new);s=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();s+=b' '*(-len(s)%4);new+=b'\0'*(-len(new)%4)
 path.write_bytes(struct.pack('<III',0x46546c67,2,28+len(s)+len(new))+struct.pack('<II',len(s),0x4e4f534a)+s+struct.pack('<II',len(new),0x004e4942)+new)
 print(path.name,len(b),path.stat().st_size)
