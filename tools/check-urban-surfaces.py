"""Independent checks of exported street geometry, masks and runtime placements.
Reads the finished GLB/raster files; does not call the surface generator.
"""
from pathlib import Path
import sys, json, subprocess, tempfile, math
import numpy as np
import shapely
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from PIL import Image
from glbread import load
from stadtrand import vegetation
ROOT=Path(__file__).resolve().parents[1];G=ROOT/'daemmerungsrand'
info=json.loads((G/'w/natur/innenstadt-boden.json').read_text());base=info['sourceCommit'];core=Polygon(info['core'])
parts=load(G/'w/t/t000.glb')
def triangles(parts,names):return np.concatenate([p[ix] for n,p,ix in parts if n in names])
def poly(ts):return unary_union([Polygon(t[:,[0,2]]) for t in ts if Polygon(t[:,[0,2]]).area>1e-7])
roadtri=triangles(parts,['Fahrweg','Fahrbahn · historisches Kopfsteinformat']);walktri=triangles(parts,['Gehwegplatten']);road=poly(roadtri);walk=poly(walktri);hard=road.union(walk)
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'source.glb';p.write_bytes(subprocess.check_output(['git','show',base+':daemmerungsrand/w/t/t000.glb'],cwd=ROOT));old=load(p)
raw=poly(triangles(old,['Fahrweg']));oldwalk=poly(triangles(old,['Gehwegplatten']));water=poly(triangles(old,['Wasser']))
for ts in [roadtri,walktri]:
 assert np.isfinite(ts).all()
 assert (np.cross(ts[:,1]-ts[:,0],ts[:,2]-ts[:,0])[:,1]>0).all(),'downward surface'
assert road.intersection(walk).area<.01,'overlapping exported road and sidewalk'
assert hard.intersection(water.buffer(-.05)).intersection(core).area<.01,'paving inside water'
# Original inner traffic corridor must remain open. No new transverse cap.
newwalk=walk.difference(oldwalk.buffer(.005));inner=raw.buffer(-1.65,join_style=2).intersection(core)
# Im Westerntor-Ensemble gilt der handgebaute Boden, nicht der versetzte Fahrweg der Quelle.
detail=poly(triangles(old,['Fahrbahn · historisches Kopfsteinformat']));wtzone=detail.union(oldwalk).buffer(30)
assert newwalk.intersection(inner.difference(wtzone)).area<.1,'new sidewalk blocks original through corridor'
assert road.covers(detail.buffer(-.05)),'authored Westerntor carriageway lost'
# Die Straßenbahn fährt nie über Gehweg: Westerntor bis Marienplatz.
lb=json.loads((G/'w/leben.json').read_text());tram=LineString([(x,-z) for x,z in lb['linie']])
widths=[];off=[]
for d in np.arange(0,tram.length,2.0):
 q=tram.interpolate(d)
 if not road.buffer(.02).covers(q):off.append((round(q.x,1),round(q.y,1)))
 if not(-60<q.x<398):continue
 if 20<q.x<330:
  a=tram.interpolate(max(0,d-1));b=tram.interpolate(d+1);t=np.array([b.x-a.x,b.y-a.y]);t/=np.linalg.norm(t);n=np.array([-t[1],t[0]])
  c=road.intersection(LineString([(q.x-n[0]*9,q.y-n[1]*9),(q.x+n[0]*9,q.y+n[1]*9)]));widths.append(c.length)
  assert c.length>7,'Westernstrasse drive lane pinched at '+str(round(q.x))
assert not off,('tram over non-road',off[:20])
# Existing authored green areas stay green, including patches in streamed tiles.
greenparts=[triangles(old,['Ufergrün'])]
for tile in json.loads((G/'w/t/index.json').read_text()):
 if tile['f']=='t000.glb' or tile['n'].startswith('T01') or not core.intersects(Point(tile['x'],tile['z']).buffer(tile['r'])):continue
 for n,p,ix in load(G/'w/t'/tile['f']):
  if n.startswith(('Wiese','Ufergrün')):greenparts.append(p[ix])
green=poly(np.concatenate(greenparts))
assert newwalk.intersection(green.buffer(-.03)).area<.01,'new paving inside protected green area'
# No generated walking island detached from any source street.
sourceSupport=raw.union(oldwalk).buffer(.02);shapely.prepare(sourceSupport)
for p in (list(walk.geoms) if hasattr(walk,'geoms') else [walk]):
 # Vorflächen, die an eine (ggf. bereinigte) Fahrbahn grenzen, sind angebunden.
 if p.area>.1 and p.intersects(core):assert p.intersects(sourceSupport) or p.distance(road)<.3,'detached pavement'
field,x0,z0=vegetation(G/'w/natur/stadtwiesen.bin');yy,xx=np.where(field);points=shapely.points(xx+x0+.5,yy+z0+.5)
remaining=int(np.count_nonzero(shapely.contains(hard.buffer(-.05),points)))
assert remaining==0,('grass cells in finished circulation',remaining)
# Compare actual floor heights to collision raster well away from rasterized edges.
authored=poly(triangles(load(G/'v/m/rosenstrasse_m.glb'),['walk','cobbles','gravel'])).buffer(.8)
heightchecks=0;worst=0.;cache={};heightfail=[]
for ts,surface in [(roadtri,road),(walktri,walk)]:
 inset=surface.intersection(core).buffer(-.8).difference(authored);shapely.prepare(inset)
 for t in ts:
  x,y,z=t.mean(0)
  if not inset.contains(Point(x,z)):continue
  i,j=math.floor((x+1250)/250),math.floor((z+1350)/250);key=f'{i}_{j}'
  if key not in cache:cache[key]=np.asarray(Image.open(G/'w/hoe'/f'{key}.png'))
  px=int((x+1250-i*250)*2);pz=int((z+1350-j*250)*2);r=float(cache[key][pz,px])/200
  if r>=.7:continue # authored stairs/interior heights are intentionally preserved
  diff=abs(y-r);worst=max(worst,diff);heightchecks+=1
  if diff>=.045:heightfail.append([key,round(float(x),2),round(float(z),2),round(float(y),3),r])
assert not heightfail,('walking height mismatches',len(heightfail),heightfail[:30])
edge=json.loads((G/'w/natur/strassenraender.json').read_text());dry=road.buffer(.008).difference(water.buffer(.6))
for key in ['inlets','covers']:
 for s in edge[key]:
  x,z,y,nx,nz=s[:5]
  fp=Point(x,z).buffer(.45) if key=='covers' else Polygon([(x+nx*u-nz*v,z+nz*u+nx*v) for u,v in [(-.25,-.25),(.25,-.25),(.25,.25),(-.25,.25)]])
  assert dry.covers(fp),(key,x,z,'outside dry roadway')
def nat(html):
 a=html.index('var NAT=');b=html.index('/* Stadt und Natur: feste',a)
 out=subprocess.check_output(['node','-e','let V3=function(){};'+html[a:b]+';console.log(JSON.stringify(NAT))'],text=True);return json.loads(out)
current=nat((G/'westerntor.html').read_text());previous=nat(subprocess.check_output(['git','show',base+':daemmerungsrand/westerntor.html'],cwd=ROOT,text=True))
assert set(current)==set(previous),'lost NAT fields'
for key in ['GM','M']:assert current[key]==previous[key],('changed unrelated nature data',key)
treeclear=hard.buffer(.39);shapely.prepare(treeclear);roadclear=road.buffer(.24);shapely.prepare(roadclear)
for tree in current['P']['B']:assert not treeclear.contains(Point(tree[1],tree[2])),'tree on pavement'
for tree in current['KR']:assert not treeclear.contains(Point(tree[0],tree[1])),'far tree on pavement'
for vs in current['P']['K'].values():
 for v in vs:assert not roadclear.contains(Point(v[1],v[2])),'prop on drive lane'
report={'roadWalkOverlapM2':road.intersection(walk).area,'westernCrossSections':len(widths),'westernMinimumDriveWidthM':round(min(widths),3),'grassCellsInsidePaving':remaining,'heightSamples':heightchecks,'maxHeightDifferenceM':round(worst,4),'inlets':len(edge['inlets']),'covers':len(edge['covers']),'decorationsRemoved':sum(map(len,previous['P']['K'].values()))-sum(map(len,current['P']['K'].values())),'treesRemoved':len(previous['P']['B'])-len(current['P']['B']),'farTrunksRemoved':len(previous['KR'])-len(current['KR']),'tileBytes':(G/'w/t/t000.glb').stat().st_size}
print(json.dumps(report,indent=2));Path('/tmp/urban-validation.json').write_text(json.dumps(report,indent=2)+'\n')
