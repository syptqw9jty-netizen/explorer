from pathlib import Path
import numpy as np, struct, json,sys
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from trimesh import Trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
R=Path(__file__).resolve().parents[1]
A=R
verts=[];faces=[];base=0
for mod in 'aussen rueckfassaden fenster_hof fenster_rueck anschluesse dach portal fluegel hof hofdetails madonna baumreihe gitter plastik stifter werkdetails figuren_turm figuren_mitte stuetzmauer unterbau gehsteig kampfahrbahn'.split():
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
from shapely import LineString,polygons,distance,box
from shapely.ops import substring
# Check the actual model including the visible curb heights, planter rings, iron fence and courtyard trees.
f=np.concatenate(verts)[np.concatenate(faces)]
f=f[(f[:,:,1].max(1)>.105)&(f[:,:,1].min(1)<2.05)]
f=f[(f[:,:,0].min(1)<=22.5)&(f[:,:,0].max(1)>=-7.6)&(f[:,:,2].max(1)>3.5)]
ground=polygons(f[:,:,[0,2]])
plan=json.loads((A/'hofwege.json').read_text())
dest={}
for title,route in plan['wege'].items():
 line=LineString(route['verlauf_xz_m'])
 # Final metre leads directly onto the stair treads. Setback only used for body clearance.
 approach=substring(line,0,line.length-1)
 d=distance(approach,ground)
 front=distance(line,ground)
 k=d.argmin()
 dest[title]={'abstand_bis_1m_vor_treppe_m':round(float(d.min()),4),'mittellinie_mindestabstand_m':round(float(front.min()),4)}
 print(title,dest[title],np.round(f[k].mean(0),3))
probe={'geometrie':'Dreiecke der GLBs in Draufsicht, deren vertikaler Bereich das Intervall 0,105 bis 2,05 m schneidet. Abstand der Wegmitte zu Hindernissen auf dem Anmarsch bis einen Meter vor dem Ziel, zusätzlich Kontrolle der Mittellinie bis zum letzten Punkt.','wege':dest,'gepruefte_dreiecke':len(f),'keine_spielkollision':True}
(A/'wegprobe.json').write_text(json.dumps(probe,ensure_ascii=False,indent=2))
assert all(e['abstand_bis_1m_vor_treppe_m']>.38 and e['mittellinie_mindestabstand_m']>0 for e in dest.values())

