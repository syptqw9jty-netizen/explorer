from shapely import Polygon, Point, LineString, box, constrained_delaunay_triangles
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from shapely.geometry import mapping
from pathlib import Path
import math,json
# The historic view fixes the relative order of statue, grass and path intersection.
# Prioritise the portal axis and the midpoints of the paths over freehand triangular patches.
mad=(4.30,16.60);centerxz=(11.40,18.831696)
gate=(7.223,30.2865)
z0=10.30;z1=22.90;z2=26.49
platform=box(mad[0]-1.70,mad[1]-1.70,mad[0]+1.70,mad[1]+1.70)
baseplate=box(mad[0]-.99,mad[1]-.99,mad[0]+.99,mad[1]+.99)
# Segment destinations at the foot of the five flights in model coordinates.
front=(19.37,18.831696);side0=(19.744,10.76);side1=(19.1412,26.49)
quer=(8.981,5.66);clock=(1.03,7.4)
join=(5.86,8.35)
# A single cut per continuous path. Both curb lines therefore have the same direction.
def ray(p,q,w):
 dx,dz=q[0]-p[0],q[1]-p[1]
 return LineString([p,(q[0]+.8*dx,q[1]+.8*dz)]).buffer(w/2,cap_style='flat')
def soften(poly,r):
 return orient(poly.buffer(-r,join_style='mitre').buffer(r,quad_segs=4),sign=1)
legs=[(front,2.54),(side0,1.96),(side1,1.96),(gate,2.74),(join,2.12)]
tracks=unary_union([ray(centerxz,pt,w) for pt,w in legs]+[Point(centerxz).buffer(2.24,quad_segs=20)])
envelope=Polygon([(-.55,z0),(17.65,z0),(17.65,z2),(9.90,z2),(7.22,z1),(-.55,z1)])
raw=envelope.difference(tracks)
# Trim the figure lawn to its rectangular centre lines, retaining the two chamfers at the junction.
gardens=[soften(p.intersection(box(-.55,z0,9.15,z1)),.43) if p.contains(platform) else soften(p,.31) for p in raw.geoms if p.area>2]
# Rear bed framing the transverse walk past the clock tower.
back=Polygon([(-6.43,z0),(-.55-2.12,z0),(-.55-2.12,z1),(-6.43,z1)])
gardens.append(soften(back,.31))
focus=next(i for i,poly in enumerate(gardens) if poly.contains(platform))
# Rectangular stone footing entirely surrounded by lawn.
gardens[focus]=gardens[focus].difference(platform)
paths={
 'Kamp zum Hauptportal':[gate,centerxz,front],
 'Kamp zum linken Treppenturm':[gate,centerxz,side0],
 'Kamp zum rechten Treppenturm':[gate,centerxz,side1],
 'Kamp zum Querflügel':[gate,centerxz,join,quer],
 'Kamp zum Uhrturm':[gate,centerxz,join,clock],
 'Querweg vor dem Turm':[(-1.61,24.3),(-1.61,9.68),clock]
}
trees=[(-5.51,24.47),(13.14,30.45),(1.24,25.89)]
grilles=[Point(t).buffer(.675)for t in trees]
pillars=[Point(t).buffer(.45)for t in [(5.40,29.553),(9.046,31.02)]]
def audit():
 out={}
 for name,points in paths.items():
  line=LineString(points)
  bank=min(g.distance(line)for g in gardens)-.051
  side=min(bank,baseplate.distance(line),min(p.distance(line) for p in grilles+pillars))
  out[name]={'verlauf_xz_m':points,'laenge_m':round(line.length,3),'freie_breite_m':round(2*side,3),'abstand_zur_untersten_sockelstufe_m':round(line.distance(baseplate),3)}
 return {'wege':out,'rasenfelder':len(gardens),'sockel_xz_m':mad,'wegemitte_xz_m':centerxz,'einfassung_xz_m':list(platform.bounds),'min_rasen_um_einfassung_m':round(gardens[focus].exterior.distance(platform),3),'definition':'Doppelter Mindestabstand der Wegmittellinie zu Rasen inklusive 5,1 cm Randstein, Sockelstufe, Baumscheiben und Torpfeilern. Von der Tormitte bis vor die Stufen. Die Prüfung umfasst die modellierten Hofhindernisse in der Ebene. Sie ersetzt keine Kollisionsprüfung im Spiel.'}
if __name__=='__main__':
 print(json.dumps(audit(),ensure_ascii=False,indent=1))
 for g in gardens:print(round(g.area,2),g.bounds)

