import sys,time,copy,json,io,math
from pathlib import Path
import numpy as np
import xatlas
from PIL import Image
from scipy.ndimage import distance_transform_edt
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
from gltf_util import read,array,Writer
R=Path('MOD-RATHAUS-1933-01');W=Path('work')
# Secondary UV atlas, spatial AO via cosine weighted rays; no geometry simplification.
def unit(q):return q/np.maximum(np.linalg.norm(q,axis=1)[:,None],1e-10)
def raster(p,n,uv,t,sz):
 qq=uv[t]*sz;low=np.maximum(0,np.ceil(qq.min(1)-.5).astype('i'));hi=np.minimum(sz-1,np.floor(qq.max(1)-.5).astype('i'));dim=np.maximum(hi-low+1,0);count=dim.prod(1);total=count.sum();out=[]
 starts=np.cumsum(count)-count
 for c0 in range(0,len(t),2000):
  ct=count[c0:c0+2000];f=np.repeat(np.arange(c0,min(c0+2000,len(t))),ct);jj=np.arange(ct.sum())-np.repeat(np.cumsum(ct)-ct,ct);dx=dim[f,0];x=low[f,0]+jj%dx;y=low[f,1]+jj//dx;q=qq[f];aa=q[:,1]-q[:,0];bb=q[:,2]-q[:,0];dd=np.stack([x,y],1)+.5-q[:,0]
  cross=lambda a,b:a[:,0]*b[:,1]-a[:,1]*b[:,0];det=cross(aa,bb);ok=abs(det)>1e-10;det[~ok]=1;u=cross(dd,bb)/det;v=cross(aa,dd)/det;wt=np.stack([1-u-v,u,v],1);keep=ok&(wt.min(1)>-1e-7)
  idx=t[f[keep]];weights=wt[keep].astype('f');pos=np.einsum('ij,ijk->ik',weights,p[idx]);norm=unit(np.einsum('ij,ijk->ik',weights,n[idx]));out.append((x[keep]+y[keep]*sz,pos,norm))
 return np.concatenate([o[0]for o in out]),np.concatenate([o[1]for o in out]),np.concatenate([o[2]for o in out])
def cast(scene,p,n,rays=16):
 ans=np.empty(len(p),'f')
 for off in range(0,len(p),90000):
  pp=p[off:off+90000].astype('f');nn=n[off:off+90000].astype('f');ref=np.zeros_like(nn);ref[:,1]=1;ref[abs(nn[:,1])>.86]=[1,0,0];xx=unit(np.cross(nn,ref));yy=np.cross(nn,xx);occ=np.zeros(len(pp),'f');orig=np.ascontiguousarray(pp+nn*.006,'f')
  for i in range(rays):
   z=(i+.5)/rays;t=math.pi*(3-math.sqrt(5))*i;dr=np.ascontiguousarray(nn*math.sqrt(z)+xx*(math.cos(t)*math.sqrt(1-z))+yy*(math.sin(t)*math.sqrt(1-z)),'f');d=scene.run(orig,dr,query='DISTANCE');occ+=np.maximum(0,1-np.minimum(d,1.3)/1.3)**1.1
  ans[off:off+len(pp)]=np.clip(1-.93*occ/rays,.22,1)
 return ans
for filename in sys.argv[1:]:
 start=time.time();path=R/filename;g,b=read(path);prims=[p for m in g['meshes']for p in m['primitives']];opaque=[];Ps=[];Ns=[];Ts=[];ofs=0;ids=[]
 for i,p in enumerate(prims):
  if g['materials'][p['material']].get('alphaMode','OPAQUE')=='BLEND':continue
  pp=array(g,b,p['attributes']['POSITION']);nn=array(g,b,p['attributes']['NORMAL']);tt=array(g,b,p['indices']).reshape(-1,3).astype('u4');Ps.append(pp);Ns.append(nn);Ts.append(tt+ofs);opaque.append((i,ofs,len(pp),len(tt)));ofs+=len(pp)
 pall=np.concatenate(Ps).astype('f');nall=np.concatenate(Ns).astype('f');tall=np.concatenate(Ts).astype('u4');scene=EmbreeScene();geom=TriangleMesh(scene,pall,tall)
 atlas=xatlas.Atlas();atlas.add_mesh(pall,tall,nall);co=xatlas.ChartOptions();co.max_iterations=1;po=xatlas.PackOptions();po.resolution=1024;po.padding=2;po.texels_per_unit=0;atlas.generate(co,po);vm,idx,uv=atlas[0];sz=1024
 print(filename,'atlas',len(pall),len(vm),len(tall),'secs',round(time.time()-start,1),flush=True)
 # xatlas may choose a slightly different atlas size; UVs are normalized so sampling at 1024 remains consistent.
 px,pos,norm=raster(pall[vm],nall[vm],uv,idx,sz);a=cast(scene,pos,norm)
 img=np.zeros(sz*sz,'u1');img[px]=np.uint8(np.rint(a*255));img=img.reshape(sz,sz);mask=img==0;img=img[tuple(distance_transform_edt(mask,return_distances=False,return_indices=True))];rgb=np.stack([img,np.full_like(img,210),np.zeros_like(img)],-1)
 Image.fromarray(rgb).save(W/(filename.replace('.glb','_ao.jpg')),quality=95,subsampling=0)
 # Rebuild all original material/image data; every original triangle coordinate is retained.
 w=Writer();w.g['materials']=copy.deepcopy(g['materials']);txmap={}
 for i,tx in enumerate(g.get('textures',[])):
  im=g['images'][tx['source']];v=g['bufferViews'][im['bufferView']];data=b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']];new=w.tex(data,im.get('name','Texture'),im['mimeType']);txmap[i]=new
 ao=w.image(rgb,'RH33_AO_Rot',92)
 for m in w.g['materials']:
  if m.get('alphaMode','OPAQUE')!='BLEND':m['occlusionTexture']={'index':ao,'texCoord':1,'strength':.9}
 # split atlas indices into original primitive face order, check each coordinate before storing
 mp={};faceoff=0
 for i,off,nv,nt in opaque:
  ix=idx[faceoff:faceoff+nt];faceoff+=nt;used,inv=np.unique(ix,return_inverse=True);old=vm[used]-off
  if old.min()<0 or old.max()>=nv:raise ValueError('atlas reordered faces across primitives')
  mp[i]=(old,inv.reshape(-1),uv[used])
 kk=0
 for mesh,node in zip(g['meshes'],g['nodes']):
  out=[]
  for p in mesh['primitives']:
   data={name:array(g,b,a)for name,a in p['attributes'].items()};t=array(g,b,p['indices']).ravel().astype('u4')
   if kk in mp:
    old,t,uv2=mp[kk];data={name:ar[old]for name,ar in data.items()};data['TEXCOORD_1']=uv2
   attrs={}
   for name,ar in data.items():
    if name=='TANGENT':continue
    typ='VEC'+str(ar.shape[1]);
    if name=='NORMAL':attrs[name]=w.acc(np.rint(np.clip(ar,-1,1)*32767),typ,5122,True)
    elif name=='TEXCOORD_1':attrs[name]=w.acc(np.rint(np.clip(ar,0,1)*65535),typ,5123,True)
    else:attrs[name]=w.acc(ar,typ)
   out.append({'attributes':attrs,'indices':w.acc(t,'SCALAR',5123 if len(data['POSITION'])<65536 else 5125),'material':p['material']});kk+=1
  w.mesh(mesh['name'],out,node.get('extras'))
 w.g['extensionsUsed']=['KHR_mesh_quantization'];w.g['asset']=copy.deepcopy(g['asset']);w.g['asset'].setdefault('extras',{})['ambient_occlusion']={'typ':'Geometrische Hemisphaerenstrahlen','rays':16,'uv':1,'resolution':1024,'radius_m':1.3};w.save(path)
 report={'file':filename,'bytes':path.stat().st_size,'triangles':len(tall),'sampled_texels':int(len(np.unique(px))),'ao_mean':round(float(a.mean()),4),'ao_min':round(float(a.min()),4),'seconds':round(time.time()-start,1)}
 (W/(filename.replace('.glb','_ao.json'))).write_text(json.dumps(report,indent=2));print(report,flush=True)
