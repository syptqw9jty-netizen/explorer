import sys
"""Precompute tangent frames; normalized signed bytes use standard KHR_mesh_quantization.
The host game already uses this extension for its city tiles (Three.js r128).
"""
from pathlib import Path
import json,struct,io
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
A=ROOT
for path in A.glob('*.glb'):
 if path.stem not in ['aussen', 'rueckfassaden', 'fenster_hof', 'fenster_rueck', 'werkdetails', 'dach', 'hof', 'portal', 'plastik', 'gitter', 'baumreihe', 'fluegel', 'erdgeschoss', 'erstes_og', 'zweites_og', 'anschluesse', 'figuren_mitte', 'figuren_turm', 'stifter', 'madonna', 'hofdetails']:continue
 if len(sys.argv)>1 and path.stem not in sys.argv[1:]:continue
 b=path.read_bytes();n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n]);data=bytearray(b[28+n:28+n+g['buffers'][0]['byteLength']])
 def access(i):
  a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];ct=a['componentType'];dt={5126:'<f4',5125:'<u4',5123:'<u2'}[ct];dim={'VEC3':3,'VEC2':2,'SCALAR':1}[a['type']]
  return np.ndarray((a['count'],dim),dtype=dt,buffer=data,offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',dim*np.dtype(dt).itemsize),np.dtype(dt).itemsize)).copy()
 for me in g['meshes']:
  for p in me['primitives']:
   if 'TANGENT'in p['attributes']or'normalTexture'not in g['materials'][p['material']]:continue
   a=p['attributes'];pos=access(a['POSITION']);nor=access(a['NORMAL']);uv=access(a['TEXCOORD_0']);idx=access(p['indices']).reshape(-1,3)
   e1=pos[idx[:,1]]-pos[idx[:,0]];e2=pos[idx[:,2]]-pos[idx[:,0]];d1=uv[idx[:,1]]-uv[idx[:,0]];d2=uv[idx[:,2]]-uv[idx[:,0]]
   det=d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0];factor=np.divide(1.,det,out=np.zeros_like(det),where=abs(det)>1e-10)
   t=(e1*d2[:,1,None]-e2*d1[:,1,None])*factor[:,None];bb=(e2*d1[:,0,None]-e1*d2[:,0,None])*factor[:,None]
   tans=np.zeros_like(pos);bit=np.zeros_like(pos)
   for j in range(3):np.add.at(tans,idx[:,j],t);np.add.at(bit,idx[:,j],bb)
   tang=tans-nor*np.sum(tans*nor,axis=1)[:,None];length=np.linalg.norm(tang,axis=1);bad=length<1e-7
   if bad.any():
    q=np.cross(nor[bad],np.array([0,1,0]));mask=np.linalg.norm(q,axis=1)<.01;q[mask]=np.cross(nor[bad][mask],np.array([1,0,0]));tang[bad]=q
   tang/=np.linalg.norm(tang,axis=1)[:,None];w=np.where(np.sum(np.cross(nor,tang)*bit,axis=1)<0,-1.,1.)
   q=np.round(np.column_stack([tang,w])*127).astype(np.int8)
   while len(data)%4:data.append(0)
   vi=len(g['bufferViews']);g['bufferViews'].append({'buffer':0,'byteOffset':len(data),'byteLength':q.nbytes,'target':34962});data.extend(q.tobytes())
   a['TANGENT']=len(g['accessors']);g['accessors'].append({'bufferView':vi,'componentType':5120,'count':len(q),'type':'VEC4','normalized':True})
 for key in['extensionsUsed','extensionsRequired']:
  if 'KHR_mesh_quantization'not in g.setdefault(key,[]):g[key].append('KHR_mesh_quantization')
 # Keep the biggest exterior module inside the agreed 5 MB budget without reducing geometry.
 if len(data)>4_950_000:
  repl={}
  for im in g.get('images',[]):
   if '_ao'in im.get('name',''):
    vi=im['bufferView'];v=g['bufferViews'][vi];imdata=bytes(data[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]);q=Image.open(io.BytesIO(imdata)).convert('RGB');out=io.BytesIO();q.save(out,'JPEG',quality=69,optimize=True);repl[vi]=out.getvalue();(A/'texturen'/f'{path.stem}_ao.jpg').write_bytes(out.getvalue())
  old=data;data=bytearray()
  for i,v in enumerate(g['bufferViews']):
   chunk=repl.get(i,bytes(old[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]))
   while len(data)%4:data.append(0)
   v['byteOffset']=len(data);v['byteLength']=len(chunk);data.extend(chunk)
 g['buffers'][0]['byteLength']=len(data);s=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();s+=b' '*(-len(s)%4);data+=b'\0'*(-len(data)%4)
 path.write_bytes(struct.pack('<III',0x46546c67,2,28+len(s)+len(data))+struct.pack('<II',len(s),0x4e4f534a)+s+struct.pack('<II',len(data),0x004e4942)+data)
 print(path.name,path.stat().st_size)
