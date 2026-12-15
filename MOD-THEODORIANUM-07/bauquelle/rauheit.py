"""Embed linear channel G for roughness, B=1 for the material's metallic factor."""
from pathlib import Path
import struct,json,io,sys
from PIL import Image
A=Path(__file__).resolve().parents[1]

for name in ['hof','madonna','baumreihe','stifter','plastik','figuren_mitte','figuren_turm','dach','portal','fluegel','aussen','rueckfassaden','anschluesse','hofdetails']:
 p=A/(name+'.glb')
 if not p.exists():continue
 raw=p.read_bytes();n=struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:20+n])
 b=bytearray(raw[28+n:28+n+g['buffers'][0]['byteLength']])
 cache={}
 for m in g['materials']:
  r=m['pbrMetallicRoughness']
  if 'baseColorTexture'not in r or 'metallicRoughnessTexture'in r:continue
  key=g['images'][g['textures'][r['baseColorTexture']['index']]['source']]['name'].split('.')[0]
  if key not in ['putz','stein','kalk','guss','rinde','rasen','pflaster','schiefer','dach','holz']:continue
  if key not in cache:
   if len(g['images'])>=15:continue
   chan=Image.open(A/'texturen'/(key+'_rauheit.jpg')).convert('L')
   chan.thumbnail((512,512));ones=Image.new('L',chan.size,255)
   out=io.BytesIO();Image.merge('RGB',(chan,chan,ones)).save(out,'JPEG',quality=91,subsampling=0,optimize=True)
   while len(b)%4:b.append(0)
   img=out.getvalue();g['bufferViews'].append({'buffer':0,'byteOffset':len(b),'byteLength':len(img)});b.extend(img)
   g['images'].append({'bufferView':len(g['bufferViews'])-1,'name':key+'_MR','mimeType':'image/jpeg'})
   cache[key]=len(g['textures']);g['textures'].append({'source':len(g['images'])-1})
  r['metallicRoughnessTexture']={'index':cache[key]}
  r['roughnessFactor']=min(1,r.get('roughnessFactor',1)*1.13)
 if not cache:continue
 g['buffers'][0]['byteLength']=len(b)
 j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*(-len(j)%4);b+=b'\0'*(-len(b)%4)
 p.write_bytes(struct.pack('<III',0x46546c67,2,28+len(j)+len(b))+struct.pack('<II',len(j),0x4e4f534a)+j+struct.pack('<II',len(b),0x004e4942)+b)
 print(name,p.stat().st_size,len(g['images']),list(cache))
