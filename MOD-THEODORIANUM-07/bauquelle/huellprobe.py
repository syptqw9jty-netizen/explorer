from pathlib import Path
import numpy as np, struct, json,sys
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from trimesh import Trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
R=Path(__file__).resolve().parents[1]
A=R
verts=[];faces=[];base=0
for mod in 'aussen rueckfassaden fenster_hof fenster_rueck anschluesse dach portal fluegel'.split():
 path=A/(mod+('_roh' if '--raw' in sys.argv else '')+'.glb')
 data=path.read_bytes();n=struct.unpack_from('<I',data,12)[0];g=json.loads(data[20:20+n])
 def attr(i):
  a=g['accessors'][i];v=g['bufferViews'][a['bufferView']]
  dt={5126:'<f4',5125:'<u4',5123:'<u2'}[a['componentType']];dim=3 if a['type']=='VEC3' else 1
  return np.ndarray((a['count'],dim),dtype=dt,buffer=data,offset=28+n+v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',dim*np.dtype(dt).itemsize),np.dtype(dt).itemsize)).copy()
 for m in g['meshes']:
  for p in m['primitives']:
   v=attr(p['attributes']['POSITION'])
   f=attr(p['indices']).reshape(-1,3)if 'indices'in p else np.arange(len(v)).reshape(-1,3)
   verts.append(v);faces.append(f.astype(int)+base);base+=len(v)
mesh=Trimesh(np.concatenate(verts),np.concatenate(faces),process=False)
tree=RayMeshIntersector(mesh)
shapes=[[(374,468),(507,446),(544,668),(404,690)],[(450,690),(545,672),(559,775),(465,795)],[(358,704),(450,688),(465,795),(374,815)],[(545,668),(838,620),(840,729),(559,776)],[(713,752),(840,731),(839,1063),(712,1063)],[(663,775),(714,766),(715,817),(665,824)],[(663,1012),(714,1012),(714,1063),(663,1063)]]
body=unary_union([Polygon((np.array(p)-[507,737])*.104).buffer(.31,join_style=2)for p in shapes]).buffer(-.31,join_style=2)
if body.geom_type=='MultiPolygon':body=body.buffer(.34,join_style=2).buffer(-.31,join_style=2)
edges=np.asarray(body.exterior.coords);origin=[];direction=[];indices=[]
for i,(a,b)in enumerate(zip(edges,edges[1:])):
 length=np.linalg.norm(b-a);u=(b-a)/length;out=np.array([-u[1],u[0]])
 if length<.1:continue
 if body.contains(Point((a+b)*.5+out*.005)):out*=-1
 for t in np.arange(.054,length,.116):
  pt=a+t*u+out*1.1
  for y in np.arange(.06,14.14,.122):
   origin.append((pt[0],y,pt[1]));direction.append((-out[0],0,-out[1]));indices.append(i)
def test(ori,dire,lim):
 loc,r,t=tree.intersects_location(ori,dire,multiple_hits=False);dist=np.full(len(ori),1000.)
 dist[r]=np.linalg.norm(loc-ori[r],axis=1)
 ix=np.where(dist>lim)[0]
 return ix
origin=np.array(origin);direction=np.array(direction);indices=np.array(indices)
miss=test(origin,direction,1.66)
print('exterior',len(origin),'miss',len(miss))
for i in np.unique(indices[miss]):
 pts=(origin+direction*1.1)[miss[indices[miss]==i]]
 print(i,len(pts),np.round(pts.min(0),3),np.round(pts.max(0),3))
import shapely
x,z=np.meshgrid(np.arange(-16,35,.134),np.arange(-31,34,.134))
inside=shapely.contains_xy(body,x,z)
ro=np.array([x[inside],0*z[inside]+45,z[inside]]).T
miss2=test(ro,np.tile([0.,-1.,0.],(len(ro),1)),31.15)
print('roof',len(ro),'miss',len(miss2))
if len(miss2):print(ro[miss2].min(0),ro[miss2].max(0),ro[miss2][:5])
(A/'huellprobe.json').write_text(json.dumps({'waende':{'anzahl':len(origin),'ohne_nahen_treffer':len(miss),'schritt_xz_m':.116,'schritt_y_m':.122,'max_abstand_ab_wandachse_innen_m':.56},'daecher':{'anzahl':len(ro),'ohne_treffer_ab_13_85_m':len(miss2),'raster_m':.134},'verfahren':'Erster Dreieckstreffer in beide Flächenrichtungen auf GLB-Außenmodulen einschließlich Glas und Türen. Waagerechte Strahlen um den vereinigten Gebäudegrundriss, senkrechte Strahlen über dem Grundriss. Ohne Dekor und Raumausstattung. Keine Aussage über Einzelspalten zwischen Proben oder topologisch geschlossene Volumen.'},ensure_ascii=False,indent=2))

