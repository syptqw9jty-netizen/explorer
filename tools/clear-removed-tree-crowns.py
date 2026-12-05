"""Remove distant crown fragments belonging to trees removed from circulation.
The city stores merged leaf patches, not tree objects. Associate each triangle
with the nearest original crown centre. Keep distant and near representations
consistent. Run after build-urban-surfaces.py and clear-street-furniture.py.
"""
from pathlib import Path
import json,struct,subprocess,tempfile
import numpy as np
from scipy.spatial import cKDTree
from glbread import load
ROOT=Path(__file__).resolve().parents[1];G=ROOT/'daemmerungsrand'
BASE=json.loads((G/'w/natur/innenstadt-boden.json').read_text())['sourceCommit']
def crowns(html):return json.JSONDecoder().raw_decode(html[html.index('\n KR:')+5:])[0]
old=np.asarray(crowns(subprocess.check_output(['git','show',BASE+':daemmerungsrand/westerntor.html'],cwd=ROOT,text=True)))
keep={tuple(k[:2]) for k in crowns((G/'westerntor.html').read_text())};gone=np.array([tuple(k[:2]) not in keep for k in old]);tree=cKDTree(old[:,:2]);report={}
for name in ['t000.glb','t001.glb']:
 path=G/'w/t'/name
 raw=path.read_bytes() if name=='t000.glb' else subprocess.check_output(['git','show',BASE+':daemmerungsrand/w/t/'+name],cwd=ROOT)
 with tempfile.NamedTemporaryFile(suffix='.glb') as tmp:
  tmp.write(raw);tmp.flush();parts=load(tmp.name)
 jl=struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:20+jl]);bl=struct.unpack_from('<I',raw,20+jl)[0];binary=bytearray(raw[28+jl:28+jl+bl]);removed=0
 assert len(g['meshes'])==1 and len(g['meshes'][0]['primitives'])==len(parts)
 for prim,(mat,p,ix) in zip(g['meshes'][0]['primitives'],parts):
  if not mat.startswith(('Laub','Sommerlaub')):continue
  _,nearest=tree.query(p[ix].mean(1)[:,[0,2]]);drop=gone[nearest]
  if not drop.any():continue
  removed+=int(drop.sum());indices=np.asarray(ix[~drop].flatten(),'<u4')
  binary.extend(b'\0'*((-len(binary))%4));off=len(binary);binary.extend(indices.tobytes())
  bv=len(g['bufferViews']);g['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':indices.nbytes,'target':34963});prim['indices']=len(g['accessors']);g['accessors'].append({'bufferView':bv,'componentType':5125,'count':len(indices),'type':'SCALAR'})
 g['buffers'][0]['byteLength']=len(binary);j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4);binary.extend(b'\0'*((-len(binary))%4))
 if removed:path.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(j)+len(binary))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(binary),b'BIN\0')+binary)
 report[name]={'crownTrianglesRemoved':removed,'bytes':path.stat().st_size}
index=G/'w/t/index.json';d=json.loads(index.read_text())
for t in d:
 if t['f'] in report:t['b']=report[t['f']]['bytes']
index.write_text(json.dumps(d,separators=(',',':'),ensure_ascii=False))
(G/'w/natur/innenstadt-baumkronen.json').write_text(json.dumps({'sourceCommit':BASE,'removedCrownCentres':int(gone.sum()),'method':'Merged crown fragments assigned to nearest original crown centre','tiles':report},indent=2)+'\n')
print(json.dumps(report,indent=2))
