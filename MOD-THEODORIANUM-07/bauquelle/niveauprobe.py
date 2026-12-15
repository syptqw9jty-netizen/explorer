"""Abnahmetest für 06, mit optionalen read-only Kachelkopien im Arbeitsverzeichnis."""
from pruefmesh import *
from trimesh import Trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
from shapely import Polygon, Point, LineString, MultiPoint, unary_union, box, contains_xy
from PIL import Image
D=Path(__file__).resolve().parents[1]
J=json.loads((D/'hoehenprofil.json').read_text())
o=np.array(J['tor_lokal_xz']);n=np.array(J['normal_zum_kamp']);u=np.array(J['querachse']);h=J['position_xyz_m'][1]
def write(name,data):(D/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def geom(keys):
 v=np.concatenate([q for k in keys.split()for m,q in glb(D/(k+'.glb'))]).reshape(-1,3)
 return RayMeshIntersector(Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False))
def measure(tree,pts,y=2.15,dir=-1):
 rays=np.column_stack([pts[:,0],np.broadcast_to(y,(len(pts),)),pts[:,1]])
 xyz,i,f=tree.intersects_location(rays,np.tile([0,dir,0],(len(pts),1)),multiple_hits=False)
 vz=np.full(len(pts),np.nan);vz[i]=xyz[:,1];return vz
tree=geom('stuetzmauer unterbau gehsteig hof gitter hofdetails baumreihe aussen portal anschluesse')
# Centre and 10 lateral lines. Keep test probes outside 4mm paving joints.
ss=np.linspace(-1.35,1.35,11);tt=[2.19,1.60,1.284,.952,.623,.21,-.19]
zz=[-.805,-.637,-.469,-.301,-.133,.035,.035]
q=np.array([o+t*n+s*u for t in tt for s in ss])
y=measure(tree,q).reshape((len(tt),len(ss)))
print('Stufen (min / max)',np.c_[y.min(1),y.max(1)].round(3))
err=np.abs(y-np.array(zz)[:,None])
assert np.isfinite(y).all() and err.max()<.023
# Test dense cross sections, exclude the tiny recessed joints from step height comparisons.
t=np.arange(-.5,2.38,.006);allp=np.array([o+a*n+s*u for s in ss for a in t])
yy=measure(tree,allp).reshape((len(ss),-1))
assert np.isfinite(yy).all()
dy=np.diff(yy,axis=1)
assert abs(dy).max()<.19
print('Maximum Sprung',abs(dy).max())
# Upward probe of free headspace from 6 cm above individual surfaces.
up=measure(tree,allp,yy.flatten()+.06,1)
blocked=(up-yy.flatten()<2.05)
print('Freiraum',blocked.sum())
assert not blocked.any()
# Verify the upper edge across the width of the gate.
pav=np.array([o+n*z+u*s for s in np.linspace(-1.45,1.45,40)for z in [.015,-.015]])
delta=measure(tree,pav).reshape((-1,2))
print('Podestkante',np.abs(delta[:,0]-delta[:,1]).max())
S=np.array(J['gehweg_stationen_x_z_bord_z_gegen_y_gehweg_z_innen'])
pill=J['stuetzkante']['lokal_xz_m']
gitter=geom('gitter')
# Sample cap elevations between pillars, derive actual exposed height.
exposed=[]
for aa,bb in [(pill[0],pill[1]),(pill[1],pill[2]),(pill[3],pill[4])]:
 for ratio in [.25,.75]:
  p=np.array(aa)*(1-ratio)+np.array(bb)*ratio
  w=np.array(bb)-aa;out=np.array([-w[1],w[0]])/np.linalg.norm(w)
  top=measure(gitter,np.array([p+out*.143]),.45)[0]
  walk=measure(tree,np.array([p+out*.59]),.45)[0]
  exposed.append({'feld':len(exposed)+1,'sichtbar_m':round(float(top-walk),3),'abdeckung_lokal_m':round(float(top),3),'gehweg_lokal_m':round(float(walk),3)})
print(exposed)
assert all(np.isfinite(q['sichtbar_m'])for q in exposed)
assert exposed[-1]['sichtbar_m']>exposed[0]['sichtbar_m']+.25
pr=dict(verfahren='Erster vertikaler Strahltreffer in den exportierten GLBs. Messung mit Embree, ohne Spielelogik. Lageangaben in Metern.',stufen=[{'abstand_vom_tor':a,'soll_y':b,'ist_y_mitte':round(float(c[5]),4),'ist_y_min':round(float(c.min()),4),'ist_y_max':round(float(c.max()),4)}for a,b,c in zip(tt,zz,y)],anstieg_m=round(float(y[-1,5]-y[0,5]),4),messlinien=len(ss),gepruefte_breite_m=2.7,bodenproben=len(allp),fehlende_bodentreffer=int(np.isnan(yy).sum()),max_einzelsprung_m=round(float(abs(dy).max()),5),kopffrei_bis_m=2.05,hindernisse=int(blocked.sum()),uebergang_hof_m=round(float(np.max(abs(delta[:,0]-delta[:,1]))),4),mauer_inkl_gittersockel=exposed)
write('niveauprobe.json',pr)
if not Path('t000.glb').exists():quit()
from hashlib import sha1
def githash(p):
 d=Path(p).read_bytes();return sha1(b'blob '+str(len(d)).encode()+bytes([0])+d).hexdigest()
tfiles=['t000','t022','t023','t028']
tiles={};masks=json.loads((D/'bauquelle/maske_05.json').read_text())
mask=unary_union([Polygon(v)for v in masks['KK']])
foot=Polygon(J['boden']['lokal_xz_m'])
walkzone=Polygon(J['strassenkorridor']['lokal_xz_m'])
newroad=Polygon([[p[0],p[1]+.195] for p in S]+[[p[0],p[2]]for p in S[::-1]])
steps=Polygon([o+n*j+u*i for i,j in [(-1.96,0),(1.96,0),(1.96,2),(-1.96,2)]])
front=LineString(pill)
for name in tfiles:
 tile=tiles[name]={'sha':githash(name+'.glb'),'nahe_dreiecke':0,'restliche_wandkontakte':[]}
 for mat,F in glb(name+'.glb'):
  A=F[:,:,[0,2]].mean(1)
  F[:,:,[0,2]]=lokal(F[:,:,[0,2]])
  test=((F.max(1)>[-17,-.30,-32])&(F.min(1)<[38,40,52])).all(1)
  tile['nahe_dreiecke']+=int(test.sum())
  if not test.any():continue
  if name=='t000' and mat=='Fahrweg':
   road=unary_union([Polygon(t[:,[0,2]])for t in F[test]])
   tile['bisherige_fahrbahn_m2']={nm:round(road.intersection(p).area,3)for nm,p in [('schulkoerper_mit_hof',foot),('treppe_mit_wangen',steps)]}
   tile['vorschlag_fahrbahn_m2']={nm:round(newroad.intersection(p).area,3)for nm,p in [('schulkoerper_mit_hof',foot),('treppe_mit_wangen',steps)]}
   tile['freie_wegstrecke_vor_stufen_m']=round(steps.distance(newroad),3)
   tile['alte_fahrbahn_entfernung_tormitte_m']=round(road.distance(Point(o)),3)
   tile['kuerzester_querschnitt_x_konstant_m']=round(float((S[:,2]-S[:,1]-.195).min()),3)
   assert steps.disjoint(newroad) and foot.disjoint(newroad)
  if name=='t000':continue
  ignored=contains_xy(mask,A[:,0],A[:,1])&(F[:,:,1].mean(1)>1)
  if name=='t022':
   for i,j in masks['ausK'].get(mat,[]):ignored[i:j+1]=True
  for i in np.where(test & ~ignored &(F[:,:,1].min(1)<1.17)&(F[:,:,1].max(1)>1.4))[0]:
   geo=MultiPoint(F[i][:,[0,2]]).convex_hull
   zones=[k for k,v in [('Unterbau',foot),('Treppenfeld',steps),('Fahrbahn',newroad),('Strassenkorridor',walkzone)]if geo.intersects(v)]
   if zones:tile['restliche_wandkontakte'].append(dict(material=mat,dreieck=int(i),zone=zones,mitte_lokal_xz=lokal(A[i]).round(3).tolist()))
 print(name,tile['nahe_dreiecke'],len(tile['restliche_wandkontakte']))
samples=[]
for place,p in [('Tormitte',o),('Antritt',o+n*1.79),('Hofkreuzung',np.array([11.4,18.831696])),('Mauer links',np.array(pill[0])),('Mauer rechts',np.array(pill[-1]))]:
 x,z=welt(p);i=int((x+1250)//250);j=int((z+1350)//250);f=f'{i}_{j}.png'
 pix=Image.open(f).convert('RGB').getpixel((int((x+1250)*2)%500,int((z+1350)*2)%500))[0]
 samples.append(dict(ort=place,welt_xz=[x,z],kachel=f,hoehe_aus_raster_m=min(.7,pix/200)))
write('kachelprobe.json',dict(verfahren='Kachelgeometrie am Lagevorschlag in der XZ-Ebene. Nahe Dreiecke per AABB. Vergleich der Fahrbahn t000 mit Grundriss und Treppenfeld. Für Hochbauten werden wandartige Dreiecke mit y_min unter 1,17 und y_max über 1,4 m betrachtet. Vereinfachte 05-Ausblendung über Masken und Dreieckslisten. Keine vollständige Laufzeit- oder Kollisionssimulation.',kacheln=tiles,bestehendes_hoehenraster=samples,hinweis='Die Kacheln sind nur Prüfquellen. Spielflächen, Höhenraster, Nachbarschaft am Turmflügel und Sperren vor Einbau abgleichen.'))
