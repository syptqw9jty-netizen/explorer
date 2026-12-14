import sys,copy
import numpy as np
from gltf_util import read,array,Writer
from pathlib import Path
for path in sys.argv[1:]:
 g,b=read(path);w=Writer();w.g['materials']=copy.deepcopy(g['materials'])
 for tx in g.get('textures',[]):
  im=g['images'][tx['source']];v=g['bufferViews'][im['bufferView']];w.tex(b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']],im.get('name','Texture'),im['mimeType'])
 changed=0
 for mesh,node in zip(g['meshes'],g['nodes']):
  pp=[]
  for p in mesh['primitives']:
   at={}
   for k,i in p['attributes'].items():
    z=array(g,b,i);typ=g['accessors'][i]['type']
    if k=='NORMAL':at[k]=w.acc(np.rint(z*32767),typ,5122,True)
    elif k.startswith('TEXCOORD')and z.min()>=-.00001 and z.max()<=1.00001:at[k]=w.acc(np.rint(np.clip(z,0,1)*65535),typ,5123,True);changed+=1
    else:at[k]=w.acc(z,typ)
   ti=array(g,b,p['indices']).ravel();pp.append({'attributes':at,'indices':w.acc(ti,'SCALAR',5123 if len(array(g,b,p['attributes']['POSITION']))<65536 else 5125),'material':p['material']})
  w.mesh(mesh['name'],pp,node.get('extras'))
 w.g['asset']=copy.deepcopy(g['asset']);w.g['extensionsUsed']=['KHR_mesh_quantization'];w.save(path);print(path,Path(path).stat().st_size,'uvs',changed)
