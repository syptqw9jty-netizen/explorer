import json,copy,io,sys,numpy as np
from pathlib import Path
from PIL import Image
from gltf_util import read,array,Writer
R=Path('MOD-RATHAUS-1933-01');g,b=read('work/rathaus_bestand.glb');out={}
for fn,mask in [('rathaus_aussen_korpus.glb',lambda i:i<3),('rathaus_aussen_details.glb',lambda i:i>=3)]:
 w=Writer();used=sorted(set(p['material']for i,m in enumerate(g['meshes'])if mask(i)for p in m['primitives']));mats={};texs={};verts_before=0;verts_after=0;tri=0
 def tex(k):
  if k not in texs:
   v=g['textures'][k];im=g['images'][v['source']];bv=g['bufferViews'][im['bufferView']];raw=b[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']]
   if v['source']in [1,2]:
    p=Image.open(io.BytesIO(raw));p.thumbnail((1024,1024),Image.Resampling.LANCZOS);z=io.BytesIO();p.save(z,'JPEG',quality=90,subsampling=0,optimize=True);raw=z.getvalue()
   texs[k]=w.tex(raw,im.get('name','Bestandskarte'),im.get('mimeType','image/jpeg'))
  return texs[k]
 for k in used:
  m=copy.deepcopy(g['materials'][k]);m['extras']={'quelle':'Vorhandenes Projektmodell rh_nah.glb, main cd0431d','optimierung':'Geometrie unveraendert. Geteilte Materialkarten, kompakte Normalen; Datenkarten max.1024, Fassadenfarbe2048.'}
  for name in ['normalTexture','occlusionTexture','emissiveTexture']:
   if name in m:m[name]['index']=tex(m[name]['index'])
  for name in ['baseColorTexture','metallicRoughnessTexture']:
   if name in m['pbrMetallicRoughness']:m['pbrMetallicRoughness'][name]['index']=tex(m['pbrMetallicRoughness'][name]['index'])
  mats[k]=len(w.g['materials']);w.g['materials'].append(m)
 for i,mesh in enumerate(g['meshes']):
  if not mask(i):continue
  pp=[]
  for pr in mesh['primitives']:
   a={k:array(g,b,v) for k,v in pr['attributes'].items()if k!='TANGENT'};n=len(a['POSITION']);verts_before+=n
   # exact float32 positions, normals and UV0 drive lossless reindexing
   keys=list(a);record=np.ascontiguousarray(np.concatenate([a[k]for k in keys],axis=1),'<f4');_,ix,inv=np.unique(record.view(np.dtype((np.void,record.dtype.itemsize*record.shape[1]))).ravel(),return_index=True,return_inverse=True)
   inds=inv[array(g,b,pr['indices']).ravel().astype('i')];attrs={}
   for k in keys:
    data=a[k][ix];typ='VEC'+str(data.shape[1]);
    if k=='NORMAL':attrs[k]=w.acc(np.rint(np.clip(data,-1,1)*32767),typ,5122,True)
    else:attrs[k]=w.acc(data,typ)
   verts_after+=len(ix);tri+=len(inds)//3;pp.append({'attributes':attrs,'indices':w.acc(inds,'SCALAR',5123 if len(ix)<65536 else 5125),'material':mats[pr['material']]})
  w.mesh(mesh['name'],pp,{'bestand_identisch':True})
 w.g['extensionsUsed']=['KHR_mesh_quantization'];w.g['asset']['extras']={'source':'syptqw9jty-netizen/explorer/daemmerungsrand/v/m/rh_nah.glb','source_commit':'cd0431d3c9d4aa1330f816b31c6c87340eaa5484','kompatibilitaet':'three.js r128','topologie':'Identische Dreiecke und identische Positionen; doppelte Eckdaten zusammengefasst.','lizenz':'Unveraendert aus dem vorhandenen Nutzerprojekt, keine neue CC0-Erklaerung fuer fremden Bestand.'};w.save(R/fn)
 out[fn]={'bytes':(R/fn).stat().st_size,'dreiecke':tri,'eckdaten_vorher':verts_before,'eckdaten_nachher':verts_after};print(fn,out[fn],flush=True)
Path('work/aussen_manifest.json').write_text(json.dumps(out,indent=2))
