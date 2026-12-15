"""Ambient occlusion in linear vertex colours, calculated from assembled meshes with local ray length limits."""
from pruefmesh import glb
from werkstein06 import *
from trimesh import Trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
def contact():
 names=['unterbau','stuetzmauer','gehsteig','kampfahrbahn']
 faces=[]
 for key in names+['hof','gitter','aussen','rueckfassaden','anschluesse','portal']:
  for mat,V in glb(D/(key+'.glb')):
   faces.append(V[(V.min(1)[:,1]<2.75)])
 v=np.concatenate(faces).reshape(-1,3)
 tree=RayMeshIntersector(Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False))
 for key in names:
  bb=bytearray((D/(key+'.glb')).read_bytes());l=struct.unpack_from('<I',bb,12)[0];g=json.loads(bb[20:20+l])
  def arr(i,t):
   a=g['accessors'][i];v=g['bufferViews'][a['bufferView']]
   return np.frombuffer(bb,t,count=v['byteLength']//np.dtype(t).itemsize,offset=28+l+v.get('byteOffset',0)).reshape(a['count'],-1)
  for prim in g['meshes'][0]['primitives']:
   a=prim['attributes'];pts=arr(a['POSITION'],'f');norm=arr(a['NORMAL'],'f')
   co=arr(a['COLOR_0'],'B');I=arr(prim['indices'],'H' if g['accessors'][prim['indices']]['componentType']==5123 else 'I').reshape(-1,3)
   centers=np.zeros_like(pts);ct=np.zeros(len(pts))
   for j in range(3):np.add.at(centers,I[:,j],pts[I].mean(1));np.add.at(ct,I[:,j],1)
   ctr=centers/ct[:,None];rays=pts+norm*.004+(ctr-pts)*.055
   total=np.zeros(len(pts));oc=np.zeros(len(pts))
   for j in range(72):
    y=(j+.5)/36-1;ang=j*2.39996323
    dr=A([math.cos(ang)*math.sqrt(1-y*y),y,math.sin(ang)*math.sqrt(1-y*y)])
    cosine=np.sum(norm*dr,axis=1);ix=np.where(cosine>.035)[0]
    if not len(ix):continue
    weight=cosine[ix]*(1.45+.53*y)
    # Limited-distance intersections using Embree's primary-hit triangle and exact ray/plane distance.
    hit=tree.intersects_first(rays[ix],np.tile(dr,(len(ix),1)))
    total[ix]+=weight
    ok=np.where(hit>=0)[0];IDs=ix[ok]
    q=v.reshape(-1,3,3)[hit[ok]];w=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
    dist=np.sum((q[:,0]-rays[IDs])*w,axis=1)/(np.sum(w*dr,axis=1)+1e-20)
    oc[IDs]+=weight[ok]*np.clip(1-dist/1.53,0,1)**1.5
   factor=np.clip(1.-.91*oc/np.maximum(total,.001),.32,1.)
   if key=='stuetzmauer':factor*=.79
   if 'Fuge' in g['materials'][prim['material']]['name']:factor=np.maximum(factor,.7)
   if key=='gehsteig':factor*=.79
   if key=='unterbau':factor*=.76
   co[:,:3]=np.round(co[:,:3]*factor[:,None])
  (D/(key+'.glb')).write_bytes(bb);print(key,'AO ok',flush=True)
if __name__=='__main__':contact()
