import sys
"""Remove unused colour streams and rewrite tightly packed GLB buffers."""
from pathlib import Path
import struct,json
ROOT=Path(__file__).resolve().parents[1]

def read(path):
 b=path.read_bytes();n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n]),b[28+n:]
def write(path,g,b):
 t=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();t+=b' '*(-len(t)%4);b+=b'\0'*(-len(b)%4)
 path.write_bytes(struct.pack('<III',0x46546c67,2,28+len(t)+len(b))+struct.pack('<II',len(t),0x4e4f534a)+t+struct.pack('<II',len(b),0x004e4942)+b)
for path in ROOT.glob('*.glb'):
 if path.stem not in ['aussen', 'rueckfassaden', 'fenster_hof', 'fenster_rueck', 'werkdetails', 'dach', 'hof', 'portal', 'plastik', 'gitter', 'baumreihe', 'fluegel', 'erdgeschoss', 'erstes_og', 'zweites_og', 'anschluesse', 'figuren_mitte', 'figuren_turm', 'stifter', 'madonna', 'hofdetails']:continue
 if len(sys.argv)>1 and path.stem not in sys.argv[1:]:continue
 before=path.stat().st_size;g,b=read(path)
 for me in g['meshes']:
  for p in me['primitives']:p['attributes'].pop('COLOR_0',None)
 used=set()
 for me in g['meshes']:
  for p in me['primitives']:
   used.update(p['attributes'].values())
   if 'indices'in p:used.add(p['indices'])
 used=sorted(used);amap={a:i for i,a in enumerate(used)};g['accessors']=[g['accessors'][i]for i in used]
 for me in g['meshes']:
  for p in me['primitives']:
   p['attributes']={k:amap[v]for k,v in p['attributes'].items()}
   if 'indices'in p:p['indices']=amap[p['indices']]
 usedv={a['bufferView']for a in g['accessors']};usedv.update(im['bufferView']for im in g.get('images',[]))
 vm={};new=[];out=bytearray()
 for i in sorted(usedv):
  v=g['bufferViews'][i];q=b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
  while len(out)%4:out.append(0)
  vv={**v,'byteOffset':len(out)};vm[i]=len(new);new.append(vv);out.extend(q)
 for a in g['accessors']:a['bufferView']=vm[a['bufferView']]
 for im in g.get('images',[]):im['bufferView']=vm[im['bufferView']]
 g['bufferViews']=new;g['buffers']=[{'byteLength':len(out)}]
 # Slightly temper baked occlusion to preserve detail in the neutral game light.
 for m in g['materials']:
  if 'occlusionTexture'in m:m['occlusionTexture']['strength']=.65
 write(path,g,bytes(out));print(path.name,before,path.stat().st_size)
