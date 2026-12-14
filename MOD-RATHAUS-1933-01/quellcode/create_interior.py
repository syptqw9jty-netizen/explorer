import math,json,collections,io
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from gltf_util import Writer
R=Path('MOD-RATHAUS-1933-01');W=Path('work');R.mkdir(exist_ok=True)
rng=np.random.default_rng(1933)
# Architectural coordinates: east x, north y, height z; shared survey orientation.
ang=.068;C,S=math.cos(ang),math.sin(ang)
def tf(p):
 p=np.array(p,dtype=float);x=p[...,0]*C-p[...,1]*S;z=-p[...,0]*S-p[...,1]*C;return np.stack([x,p[...,2],z],axis=-1)
materials={}
noise=rng.normal(0,1,(512,512));Y,X=np.mgrid[:512,:512];slow=np.sin(X/63)*np.sin(Y/81)+.4*np.sin((X+Y)/45)
def linear(a):return tuple(((np.array(a)/255+.055)/1.055)**2.4)
def mat(name,c,rough=.8,metal=0,kind=None,extra=None):
 materials[name]={'c':c,'rough':rough,'metal':metal,'kind':kind,'extra':extra or {}};return name
stone=mat('RH33_Kalksandstein',(158,149,130),.91,kind='stone');lime=mat('RH33_Kalkputz',(215,208,186),.93,kind='lime');oak=mat('RH33_Eiche',(103,72,42),.64,kind='oak');trim=mat('RH33_Eiche_Profile',(81,55,33),.57,kind='oak');flooroak=mat('RH33_Dielen',(128,91,53),.68,kind='oak');iron=mat('RH33_Schmiedeeisen',(38,38,34),.6,.7);brass=mat('RH33_Messing',(142,109,54),.42,.65);paper=mat('RH33_Papier',(208,198,168),.93);glass=mat('RH33_Vitrinenglas',(110,142,146),.19,.12,extra={'alpha':.16});window=mat('RH33_Fensterglas',(114,140,146),.23,.05,extra={'alpha':.24});tile=mat('RH33_Ofenkachel',(102,113,91),.28,kind='glaze');dark=mat('RH33_Schattenfuge',(30,27,23),1);ceiling=mat('RH33_Decke',(213,203,177),.94,kind='lime');clay=mat('RH33_Keramik',(141,109,77),.84);cloth=mat('RH33_Stoff',(91,91,73),.92);red=mat('RH33_Buch_Rotbraun',(93,48,38),.8);green=mat('RH33_Buch_Oliv',(65,70,48),.82);blue=mat('RH33_Buch_Schiefer',(52,63,67),.83);opal=mat('RH33_Leuchtglas',(227,208,159),.33,extra={'abend_emissive_linear':[.72,.45,.16],'emissive':[.06,.04,.018]});dialmat=mat('RH33_Uhrblaetter',(225,217,187),.65)
D=collections.defaultdict(lambda:[[],[],[],[]]);F=[]
def face(group,m,pts,uv=None):
 p=np.array(pts,float);n=np.cross(p[1]-p[0],p[2]-p[0]);ln=np.linalg.norm(n)
 if ln<1e-10:return
 n=n/ln;k=len(D[(group,m)][0]);D[(group,m)][0].extend(p);D[(group,m)][1].extend([n]*len(p));
 if uv is None:
  u=(p[1]-p[0]);u=u/np.linalg.norm(u);v=np.cross(n,u);uv=np.stack([(p-p[0])@u,(p-p[0])@v],-1)
 D[(group,m)][2].extend(uv)
 for i in range(1,len(p)-1):D[(group,m)][3].append([k,k+i,k+i+1])
def box(g,m,c,s,b=0):
 x,y,z=c;a,d,h=np.array(s)*.5
 if b>0:
  b=min(b,a*.35,d*.35,h*.35);xy=[(-a+b,-d), (a-b,-d),(a,-d+b),(a,d-b),(a-b,d),(-a+b,d),(-a,d-b),(-a,-d+b)]
  q0=[(x+u*(1-b/max(a,d)),y+v*(1-b/max(a,d)),z-h) for u,v in xy];q1=[(x+u,y+v,z-h+b) for u,v in xy];q2=[(x+u,y+v,z+h-b) for u,v in xy];q3=[(x+u*(1-b/max(a,d)),y+v*(1-b/max(a,d)),z+h) for u,v in xy]
  face(g,m,q0[::-1]);face(g,m,q3)
  for aa,bb in [(q0,q1),(q1,q2),(q2,q3)]:
   for i in range(8):j=(i+1)%8;face(g,m,[aa[i],aa[j],bb[j],bb[i]])
 else:
  q=[(x+u*a,y+v*d,z+w*h)for w in [-1,1]for v in [-1,1]for u in [-1,1]]
  for ix in [[0,2,3,1],[4,5,7,6],[0,1,5,4],[1,3,7,5],[3,2,6,7],[2,0,4,6]]:face(g,m,[q[i]for i in ix])
def tube(g,m,points,r=.025,n=8):
 p=np.array(points,float)
 for a,b in zip(p,p[1:]):
  d=b-a;d/=np.linalg.norm(d);u=np.cross(d,[0,0,1] if abs(d[2])<.9 else [0,1,0]);u/=np.linalg.norm(u);v=np.cross(d,u);ring=[r*(math.cos(t)*u+math.sin(t)*v)for t in np.linspace(0,2*math.pi,n,endpoint=False)]
  aa=[a+q for q in ring];bb=[b+q for q in ring]
  for i in range(n):j=(i+1)%n;face(g,m,[aa[i],aa[j],bb[j],bb[i]])
  face(g,m,aa[::-1]);face(g,m,bb)
def cyl(g,m,c,r,h,n=12):tube(g,m,[(c[0],c[1],c[2]-h/2),(c[0],c[1],c[2]+h/2)],r,n)
def arch(g,m,x,y,z,r,thick=.28,depth=.34,n=24):
 # ring with its spring at z and clear width 2r in the north/south direction
 for i in range(n):
  t=i*math.pi/n;u=(i+1)*math.pi/n
  pts=[]
  for xx in [x-depth/2,x+depth/2]:
   for rad,a in [(r,t),(r,u),(r+thick,u),(r+thick,t)]:pts.append((xx,y+rad*math.cos(a),z+rad*math.sin(a)))
  for ids in [[0,3,2,1],[4,5,6,7],[0,1,5,4],[3,7,6,2],[0,4,7,3],[1,2,6,5]]:face(g,m,[pts[q]for q in ids])
def plane_wall(g,m,axis,pos,start,end,z0,z1,t=.22,holes=[]):
 # rectangle wall, exact rectangular openings; all jambs are physical geometry
 coords=sorted(set([start,end]+[q for h in holes for q in h[:2] if start<q<end]))
 for a,b in zip(coords,coords[1:]):
  mid=(a+b)/2;hs=sorted([(max(z0,h[2]),min(z1,h[3]))for h in holes if h[0]<=mid<=h[1]and h[3]>z0 and h[2]<z1]);segments=[];v=z0
  for lo,hi in hs:
   if lo>v:segments.append((v,lo))
   v=max(v,hi)
  if v<z1:segments.append((v,z1))
  for lo,hi in segments:
   if axis=='x':box(g,m,(pos,mid,(lo+hi)/2),(t,b-a,hi-lo))
   else:box(g,m,(mid,pos,(lo+hi)/2),(b-a,t,hi-lo))
def cornice(g,m,x0,x1,y0,y1,z):
 for zz,sz,w in [(z,.12,.14),(z+.13,.09,.19)]:
  box(g,m,((x0+x1)/2,y0,zz),(x1-x0,w,sz));box(g,m,((x0+x1)/2,y1,zz),(x1-x0,w,sz));box(g,m,(x0,(y0+y1)/2,zz),(w,y1-y0,sz));box(g,m,(x1,(y0+y1)/2,zz),(w,y1-y0,sz))
def floor(g,x0,x1,y0,y1,z,m=stone,boards=False):
 if boards:
  nw=math.ceil((y1-y0)/.24);wd=(y1-y0)/nw
  for j in range(nw):
   yy=y0+(j+.5)*wd
   for a in range(math.ceil((x1-x0)/3.2)):
    xa=x0+a*3.2;xb=min(x1,xa+3.2);box(g,m,((xa+xb)/2,yy,z-.045),(xb-xa-.007,wd-.006,.09))
 else:box(g,m,((x0+x1)/2,(y0+y1)/2,z-.07),(x1-x0,y1-y0,.14))
def door(g,x,y,z,w=1.2,h=2.4,axis='x',leaf=True):
 def b(m,cc,ss,bevel=0):
  if axis=='y':cc=(x+cc[1],y+cc[0],z+cc[2]);ss=(ss[1],ss[0],ss[2])
  else:cc=(x+cc[0],y+cc[1],z+cc[2])
  box(g,m,cc,ss,bevel)
 for yy in [-w/2-.085,w/2+.085]:b(trim,(0,yy,h/2),(.18,.14,h+.1),.01)
 b(trim,(0,0,h+.075),(.2,w+.32,.16),.01)
 if leaf:
  b(oak,(.05,0,h/2),(.08,w-.045,h-.04),.01)
  for yy in [-w*.24,w*.24]:
   for zz in [h*.23,h*.66]:b(trim,(-.005,yy,zz),(.045,w*.38,h*.3),.015)
  b(brass,(-.065,w*.34,h*.46),(.045,.15,.035),.01)
def window_frame(g,axis,p,u,z,w=1.4,h=2.0):
 holes=(u-w/2,u+w/2,z,z+h)
 def b(m,c,s):
  if axis=='x':box(g,m,(p+c[0],u+c[1],z+c[2]),s)
  else:box(g,m,(u+c[1],p+c[0],z+c[2]),(s[1],s[0],s[2]))
 b(window,(0,0,h/2),(.025,w-.12,h-.12))
 for a in [-w/2,w/2]:b(trim,(0,a,h/2),(.1,.07,h+.08))
 for v in [0,h*.72,h]:b(trim,(0,0,v),(.1,w+.09,.07))
 b(trim,(0,0,h/2),(.09,.052,h));b(stone,(0,0,-.045),(.35,w+.25,.1))
 return holes
# EG and upper rooms: exact interior arrangement remains a hypothesis, bounds match the supplied hull.
EG=.756;OG=4.55;CEIL=9.18
hall='RH33_EG_Halle_Belegt_Teilmasse_angenahert'

for rect in [(-9.2,10.74,-10.65,10.65),(12.06,14.4,-10.65,10.65),(10.74,12.06,-10.65,2.7),(10.74,12.06,7.5,10.65)]:floor(hall,*rect,EG)
# Calm large stone pavers with narrow joints, distinct from an invented decorative pattern.
for ix in range(27):
 for iy in range(6):
  xx=-9.15+(ix+.5)*.84;yy=-2.52+(iy+.5)*.84
  box(hall,stone,(xx,yy,EG+.008),(.829,.829,.018))
plane_wall(hall,lime,'y',-3.05,-9.2,1.35,EG,4.35,holes=[(-6.8,-5.4,EG,3.18),(-1.0,.4,EG,3.18)])
plane_wall(hall,lime,'y',3.05,-9.2,1.35,EG,4.35,holes=[(-6.8,-5.4,EG,3.18),(-1.0,.4,EG,3.18)])
# Main lower hall arch on paired columns: documented structure, no guessed portrait heads.
arch(hall,stone,1.0,0,2.52,2.1,.26,.58,30)
for yy in [-2.32,2.32]:
 for xx in [.66,1.34]:
  cyl(hall,stone,(xx,yy,1.68),.16,1.5,12);box(hall,stone,(xx,yy,.88),(.42,.42,.24),.018);box(hall,stone,(xx,yy,2.49),(.44,.44,.17),.016)
for yy in [-3.02,3.02]:box(hall,stone,(-3.9,yy,1.05),(10.2,.17,.5),.012)
for x in [-6.1,-.3]:
 for y in [-3.045,3.045]:door(hall,x,y,EG,1.4,2.42,'y',False)
# Hall barrel / groin approximation, neutral plaster ribs. Ceiling kept separate for cutaway.
ceilg='RH33_EG_Decken_Vorschlag'
for k in range(3):
 xa=-9.15+k*3.4;xb=xa+3.4
 for i in range(20):
  t=math.pi*i/20;u=math.pi*(i+1)/20
  y1=2.95*math.cos(t);y2=2.95*math.cos(u);z1=3.55+.76*math.sin(t);z2=3.55+.76*math.sin(u)
  face(ceilg,ceiling,[(xa,y1,z1),(xb,y1,z1),(xb,y2,z2),(xa,y2,z2)])
# Museum suites, west and east, with plain doorways and individual windows.
for side in [-1,1]:
 g='RH33_EG_Museum_'+('Nord' if side>0 else 'Sued')+'_Nutzung_belegt_Anordnung_Vorschlag'
 ya,yb=((-10.65,-3.3)if side<0 else(3.3,10.65))
 outer=side*10.67
 wh=[]
 for u in [-6.5,-2.1,2.3,6.7,11.1]:wh.append(window_frame(g,'y',outer,u,1.64,1.62,1.82))
 plane_wall(g,lime,'y',outer,-9.2,14.4,EG,4.35,.2,wh)
 plane_wall(g,lime,'x',-9.15,ya,yb,EG,4.35,.2,[])
 plane_wall(g,lime,'x',4.0,ya,yb,EG,4.35,.2,[(side*6.9-.7,side*6.9+.7,EG,3.18)])
 door(g,4.0,side*6.9,EG,1.4,2.42,'x',False)
 plane_wall(g,lime,'x',14.3,ya,yb,EG,4.35,.22,[(side*7.2-.75,side*7.2+.75,1.65,3.55)])
 window_frame(g,'x',14.25,side*7.2,1.65,1.5,1.9)
 box(ceilg,ceiling,(2.55,side*6.95,4.4),(23.5,7.35,.14))
 # Wainscot and quiet plinth, not invented figurative decoration.
 for xx in [-9.04,3.9]:box(g,trim,(xx,side*6.95,1.14),(.09,7.32,.72))
# central stair enclosure toward the east, holes remain free along all flights
stairs='RH33_Treppenhaus_dreilaeufig_Belegt_Geometrie_Vorschlag'
plane_wall(stairs,lime,'y',4.65,1.35,14.4,EG,CEIL,.2,[(10.7,12.1,EG,3.18),(10.7,12.1,OG,7.1)])
plane_wall(stairs,lime,'y',-4.65,1.35,14.4,EG,CEIL,.2,[(10.7,12.1,EG,3.18),(10.7,12.1,OG,7.1)])
for zz in [EG,OG]:
 for yy in [-4.65,4.65]:door(stairs,11.4,yy,zz,1.4,2.42,'y',False)
# Actual three flights: east, north, west; all nosings and handrails are physical geometry.
rise=(OG-EG)/24;run=.31;nav=[]
def flight(start,direction,n,z0):
 start=np.array(start);dr=np.array(direction);per=np.array([-dr[1],dr[0]]);width=1.82
 for i in range(n):
  xy=start+dr*(i+.5)*run;top=z0+(i+1)*rise;s=(run+.015,width,.13)if abs(dr[0])>.5 else(width,run+.015,.13)
  box(stairs,stone,(xy[0],xy[1],top-.065),s,.012)
  # full solid support of the flight, no floating treads
  zbottom=z0-.16;dep=top-zbottom;box(stairs,stone,(xy[0],xy[1],zbottom+dep*.5),(.31,width,dep)if abs(dr[0])>.5 else(width,.31,dep))
  if i%2==0:
   for side in [-1,1]:
    p=xy+per*side*.88;tube(stairs,iron,[(p[0],p[1],top+.05),(p[0],p[1],top+.94)],.019,6)
 for side in [-1,1]:
  a=start+per*side*.88;b=start+dr*n*run+per*side*.88
  tube(stairs,trim,[(a[0],a[1],z0+.98),(b[0],b[1],z0+n*rise+.98)],.043,8)
  # Reversible quiet wrought iron loops; exact 1878 scroll pattern is unresolved.
  for i in range(4):
   c=start+dr*(i+.5)*n*run/4+per*side*.88;z=z0+(i+.5)*n*rise/4+.5
   points=[(c[0]+dr[0]*.15*math.cos(t),c[1]+dr[1]*.15*math.cos(t),z+.23*math.sin(t))for t in np.linspace(0,2*math.pi,16)]
   tube(stairs,iron,points,.011,5)
 end=start+dr*n*run;nav.append({'start':[float(start[0]),float(start[1]),z0],'end':[float(end[0]),float(end[1]),z0+n*rise],'width':width,'steps':n})
flight([4.75,-2.48],[1,0],8,EG)
floor(stairs,7.23,9.25,-3.39,-1.56,EG+8*rise)
flight([8.31,-1.56],[0,1],8,EG+8*rise)
floor(stairs,7.23,9.25,.92,3.39,EG+16*rise)
flight([7.23,2.48],[-1,0],8,EG+16*rise)
# final connection to upper north gallery
floor(stairs,1.15,4.75,1.56,3.39,OG)
plane_wall(stairs,lime,'x',14.3,-4.65,4.65,EG,CEIL,.22,[(-2.8,-1.2,2,4.0),(1.2,2.8,2,4.0),(-2.8,-1.2,5.25,7.35),(1.2,2.8,5.25,7.35)])
for z in [2,5.25]:
 for yy in [-2,2]:window_frame(stairs,'x',14.25,yy,z,1.6,2.1)
# upper foyer slabs surround rather than close the stairwell
upper='RH33_OG_Vorraum_Vorschlag'
for dims in [(1.15,4.76,-4.5,4.5),(9.26,14.4,-4.5,4.5),(4.76,9.26,-4.5,-3.4),(4.76,9.26,3.4,4.5)]:floor(upper,*dims,OG,oak)
for yy in [-3.45,3.45]:
 tube(upper,trim,[(4.85,yy,OG+.99),(9.21,yy,OG+.99)],.04)
 for xx in np.arange(4.9,9.2,.43):tube(upper,iron,[(xx,yy,OG+.04),(xx,yy,OG+.99)],.017,6)
# Great western room, floor and four stoves. Colors and panel divisions are proposals.
saal='RH33_OG_Festsaal_Raumtyp_belegt_Ausstattung_angenahert'
floor(saal,-9.12,1.15,-9.95,9.95,OG,flooroak,True)
plane_wall(saal,lime,'x',1.18,-10.0,10.0,OG,CEIL,.23,[(-1.12,1.12,OG,7.38)])
door(saal,1.18,0,OG,2.24,2.84,'x',False)
plane_wall(saal,lime,'x',-9.2,-10,10,OG,CEIL,.23,[(-7.65,-6.15,OG,6.98),(6.15,7.65,OG,6.98),(-3.48,-2.02,OG,6.98),(2.02,3.48,OG,6.98)])
for yy in [-6.9,-2.75,2.75,6.9]:door(saal,-9.2,yy,OG,1.5,2.4,'x',False)
for yy in [-10,10]:
 wh=[window_frame(saal,'y',yy,u,5.1,1.7,2.34)for u in [-6.7,-2.1]]
 plane_wall(saal,lime,'y',yy,-9.2,1.15,OG,CEIL,.2,wh)
 for zz,hh in [(OG+.16,.32),(OG+1.08,.12)]:box(saal,trim,(-4.05,yy,zz),(10.2,.13,hh),.008)
 for xx in np.arange(-8.5,1,.95):box(saal,trim,(xx,yy,OG+.65),(.055,.105,.92))
for xx in [-9.1,1.08]:
 for a,b in [(-9.85,-1.25),(1.25,9.85)]:box(saal,trim,(xx,(a+b)/2,OG+.65),(.11,b-a,1.16))
cornice(saal,stone,-9.0,1,-9.85,9.85,8.94)
box('RH33_OG_Decke_abnehmbar',ceiling,(-4,0,9.23),(10.32,20.0,.14))
# Western bay walkway and corner bays, lower ceiling follows the facade.
gallery='RH33_OG_Ausluchten_Verbindungsgang_Belegt'
floor(gallery,-14.5,-9.32,-10.0,10.0,OG,oak,True)
for yy in [-10,10]:plane_wall(gallery,lime,'y',yy,-14.5,-9.32,OG,7.1,.18,[])
for zz in [OG+.1,6.7]:box(gallery,stone,(-14.55,0,zz),(.2,20.1,.18))
for yy in np.arange(-9.2,10,1.15):window_frame(gallery,'x',-14.52,yy,4.88,1.08,1.45)
box('RH33_OG_Decke_abnehmbar',ceiling,(-11.98,0,7.05),(5.16,20.0,.12))
# Four tile stoves; count documented, surfaces and position provisional.
for xx in [-7.8,-.4]:
 for yy in [-8.9,8.9]:
  g='RH33_OG_Vier_Kacheloefen_Anzahl_belegt_Form_Vorschlag'
  box(g,stone,(xx,yy,OG+.16),(1.15,1.15,.32),.025)
  box(g,tile,(xx,yy,OG+1.55),(1.03,1.03,2.48),.028)
  for zz in np.arange(OG+.5,OG+2.7,.32):
   for axis in ['x','y']:
    for side in [-1,1]:box(g,stone,(xx+(.522*side if axis=='x'else 0),yy+(.522*side if axis=='y'else 0),zz),(.014,1.018,.012)if axis=='x'else(1.018,.014,.012))
  for off in [-.25,.25]:
   for side in [-1,1]:box(g,stone,(xx+.523*side,yy+off,OG+1.55),(.012,.012,2.38));box(g,stone,(xx+off,yy+.523*side,OG+1.55),(.012,.012,2.38))
  for zz,siz in [(OG+.32,1.13),(OG+2.85,1.17),(OG+2.98,1.06)]:box(g,tile,(xx,yy,zz),(siz,siz,.12),.018)
  box(g,iron,(xx-.525,yy,OG+.66),(.045,.38,.38),.03)
  tube(g,iron,[(xx,yy,OG+3.02),(xx,yy,9.13)],.09,12)
# table and chair prototypes, placed in parallel rows; removable furniture marked as suggestions
furn='RH33_OG_Bestuhlung_Vorschlag'
def chair(g,x,y,z,rot=0):
 # object oriented to +x at zero, no copied historical chair design
 def b(m,c,s,be=0):
  xx=x+c[0]*math.cos(rot)-c[1]*math.sin(rot);yy=y+c[0]*math.sin(rot)+c[1]*math.cos(rot);ss=s if abs(math.sin(rot))<.5 else(s[1],s[0],s[2]);box(g,m,(xx,yy,z+c[2]),ss,be)
 for xx in [-.23,.23]:
  for yy in [-.23,.23]:b(trim,(xx,yy,.24),(.06,.06,.48),.008)
 b(oak,(0,0,.49),(.59,.59,.085),.02);b(cloth,(.02,0,.55),(.51,.51,.055),.012)
 for yy in [-.23,.23]:b(trim,(-.25,yy,.83),(.06,.06,.65),.008)
 b(oak,(-.25,0,1.02),(.07,.49,.28),.012)
def table(g,x,y,z,w=1.9,d=.9):
 box(g,oak,(x,y,z+.77),(w,d,.09),.02)
 for xx in [-w/2+.12,w/2-.12]:
  for yy in [-d/2+.12,d/2-.12]:box(g,trim,(x+xx,y+yy,z+.38),(.08,.08,.72),.012)
 box(g,trim,(x,y,z+.62),(w-.15,d-.14,.17),.008)
for row in range(5):
 for col in range(6):chair(furn,-5.6+row*1.12,-4.2+col*1.48,OG,math.pi)
table(furn,-7.2,0,OG,1.05,3.6)
# Museum furniture and anonymous exhibits (no claim of object identity).
def vitrine(g,x,y,z,w=2.35,d=.95):
 for xx in [-w/2+.09,w/2-.09]:
  for yy in [-d/2+.09,d/2-.09]:box(g,trim,(x+xx,y+yy,z+.4),(.08,.08,.8),.009)
 box(g,oak,(x,y,z+.85),(w,d,.17),.014)
 for xx in [-w/2,w/2]:box(g,trim,(x+xx,y,z+1.16),(.055,d,.58));box(g,glass,(x,y,z+1.46),(w-.05,d-.05,.025))
 for yy in [-d/2,d/2]:box(g,glass,(x,y+yy,z+1.16),(w-.05,.025,.59));box(g,trim,(x,y+yy,z+1.48),(w,.045,.045))
 for xx in [-w/2,w/2]:box(g,glass,(x+xx,y,z+1.16),(.025,d-.05,.59))
 for j in range(3):
  xx=x+(j-1)*w/3.5;cyl(g,clay,(xx,y,z+1.03),.14+.025*j,.17+.035*j,12)
for side in [-1,1]:
 g='RH33_EG_Museum_Moebel_Vorschlag'
 for xx in [-5.2,.0,7.2]:vitrine(g,xx,side*6.75,EG)
 # bookcases 1933 existence documented, arrangement and spines are illustrative
 for xx in [-6.2,-2.7]:
  yy=side*10.15;box(g,oak,(xx,yy,EG+1.45),(2.9,.45,2.9),.012)
  for zz in [EG+.12,EG+.68,EG+1.24,EG+1.8,EG+2.36,EG+2.88]:box(g,trim,(xx,yy-side*.25,zz),(2.88,.5,.055))
  for k in range(4):
   for j in range(17):
    mm=[red,green,blue,oak][(j+2*k)%4];hh=.29+.13*((j*7)%11)/10;box(g,mm,(xx-1.29+j*.16,yy-side*.245,EG+.16+k*.56+hh/2),(.12,.25,hh),.005)
# southeast tourist office (use documented, exact dividing walls and equipment are hypotheses)
g='RH33_EG_Verkehrsverein_Suedost_Nutzung_belegt'
plane_wall(g,lime,'y',-6.0,9.4,14.4,EG,4.35,.16,[(10.4,11.7,EG,3.12)])
plane_wall(g,lime,'x',9.4,-10.65,-6,EG,4.35,.16,[])
table(g,11.8,-8.25,EG,2.1,1.04);chair(g,12.8,-8.25,EG,math.pi);chair(g,10.45,-8.7,EG);box(g,paper,(11.5,-8.2,EG+.841),(.42,.31,.022));box(g,iron,(12.15,-8.3,EG+.91),(.36,.34,.17),.015)
# eastern upper rooms / small hall on south side
for side in [-1,1]:
 g='RH33_OG_'+('Kueche_Nord'if side>0 else'Kleiner_Saal_Sued')+'_Vorschlag'
 ya,yb=((4.9,10.64)if side>0 else(-10.64,-4.9))
 floor(g,1.4,14.3,ya,yb,OG,flooroak,True)
 wh=[window_frame(g,'y',side*10.64,u,5.1,1.6,2.26)for u in [3.0,7.1,11.3]]
 plane_wall(g,lime,'y',side*10.64,1.4,14.4,OG,CEIL,.18,wh)
 plane_wall(g,lime,'x',14.3,ya,yb,OG,CEIL,.18,[(side*7.6-.8,side*7.6+.8,5.1,7.36)])
 window_frame(g,'x',14.26,side*7.6,5.1,1.6,2.26)
 box('RH33_OG_Decke_abnehmbar',ceiling,(7.9,side*7.76,9.23),(12.9,5.74,.14))
 if side<0:
  for xx in [3.2,6.4,9.6]:
   table(g,xx,-7.6,OG,2.7,.9)
   for off in [-.8,.8]:chair(g,xx+off,-6.75,OG,math.pi/2);chair(g,xx+off,-8.45,OG,-math.pi/2)
 else:
  box(g,stone,(12.3,9.94,OG+.82),(2.9,1.0,.16),.02);box(g,stone,(12.3,9.94,OG+.98),(1.1,.7,.25),.025)
  table(g,7.3,7.7,OG,2.8,1.3);box(g,oak,(3.0,9.96,OG+1.45),(2.9,.65,2.9),.012)
# Simple suspended lantern fixtures, not a reconstruction of a specific undocumented model.
for fl,z in [('EG',4.27),('OG',9.12)]:
 g='RH33_'+fl+'_Leuchten_Vorschlag'
 pts=[(-6.5,0),(-2.5,0),(11.6,0)]if fl=='EG'else[(-3.8,-5),(-3.8,5),(12,0)]
 for xx,yy in pts:
  tube(g,iron,[(xx,yy,z),(xx,yy,z-.65)],.019,6)
  for r,zz in [(.22,z-.67),(.29,z-1.1),(.2,z-1.17)]:cyl(g,iron,(xx,yy,zz),r,.05,12)
  box(g,opal,(xx,yy,z-.91),(.31,.31,.39),.015)
  for ax in [-1,1]:
   for ay in [-1,1]:tube(g,iron,[(xx+ax*.18,yy+ay*.18,z-.71),(xx+ax*.18,yy+ay*.18,z-1.12)],.014,6)
# Astronomical clock at western wall. Basic display structure, not the lost exact carved housing.
clock='RH33_OG_Astronomische_Uhr_Standort_belegt_Gehaeuse_Vorschlag'
cx,cy,cz=-8.82,0,OG
box(clock,trim,(cx,cy,cz+.14),(.55,1.55,.28),.022);box(clock,oak,(cx+.03,cy,cz+2.14),(.46,1.32,3.95),.024)
for yy in [-.66,.66]:box(clock,trim,(cx+.32,yy,cz+2.15),(.16,.12,4.0),.012)
box(clock,trim,(cx+.07,cy,cz+4.22),(.64,1.66,.25),.024);box(clock,trim,(cx+.08,cy,cz+4.36),(.61,1.54,.04),.01)
# Physical dials are mapped to a clean atlas created from documented numeric layout.
im=Image.new('RGB',(1024,1024),(225,215,183));dr=ImageDraw.Draw(im);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',27);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
# Atlas fields: a main 12-hour dial, a 24-hour dial, 20 small geographic dials, calendar and moon.
def drawdial(x,y,r,num=12,roman=False):
 dr.ellipse((x-r,y-r,x+r,y+r),fill=(227,219,192),outline=(57,47,30),width=max(2,int(r*.025)))
 for k in range(60):
  t=2*math.pi*k/60;rr=r*(.84 if k%5==0 else .9);dr.line([(x+math.sin(t)*rr,y-math.cos(t)*rr),(x+math.sin(t)*r*.96,y-math.cos(t)*r*.96)],fill=(62,51,33),width=2)
 for k in range(1,num+1):
  t=2*math.pi*k/num;a=x+math.sin(t)*r*.70;b=y-math.cos(t)*r*.70;st=str(k)
  f=font if r>90 else small;dr.text((a,b),st,fill=(44,36,26),font=f,anchor='mm')
 dr.line([(x,y),(x-r*.11,y-r*.56)],fill=(40,35,25),width=max(2,int(r*.025)));dr.line([(x,y),(x+r*.62,y+r*.08)],fill=(40,35,25),width=max(2,int(r*.018)))
 dr.ellipse((x-3,y-3,x+3,y+3),fill=(44,36,25))
drawdial(255,255,235);drawdial(763,255,235,24)
for j in range(4):
 for i in range(5):drawdial(60+i*113,568+j*113,49)
drawdial(780,745,158);dr.arc((710,700,844,835),0,360,fill=(72,65,50),width=2)
im.save(W/'uhr_atlas.jpg',quality=93)
materials[dialmat]['atlas']=im
# a disk facing east (+x); front at x=cx+.29
# custom UV charts sample image; the physical proportions use a 0.94m main dial.
def disk(y,z,r,uvrect):
 n=32 if r>.3 else 16;pts=[(cx+.284,y,z)]+[(cx+.284,y+r*math.cos(t),z+r*math.sin(t))for t in np.linspace(0,2*math.pi,n+1)]
 u0,v0,u1,v1=uvrect
 for i in range(n):
  t=i*2*math.pi/n;t2=(i+1)*2*math.pi/n
  pp=[pts[0],pts[i+1],pts[i+2]];uv=[((u0+u1)/2,(v0+v1)/2),((u0+u1)/2+(u1-u0)*.5*math.cos(t),(v0+v1)/2+(v1-v0)*.5*math.sin(t)),((u0+u1)/2+(u1-u0)*.5*math.cos(t2),(v0+v1)/2+(v1-v0)*.5*math.sin(t2))]
  face(clock,dialmat,pp,uv)
 
 for rr in [r+.015,r+.035]:
  for i in range(n):
   a=i*math.pi*2/n;b=(i+1)*math.pi*2/n
   face(clock,brass,[(cx+.286,y+(rr-.006)*math.cos(a),z+(rr-.006)*math.sin(a)),(cx+.286,y+(rr+.006)*math.cos(a),z+(rr+.006)*math.sin(a)),(cx+.286,y+(rr+.006)*math.cos(b),z+(rr+.006)*math.sin(b)),(cx+.286,y+(rr-.006)*math.cos(b),z+(rr-.006)*math.sin(b))])
disk(0,cz+3.73,.47,(.02,.52,.48,.98));disk(0,cz+2.7,.29,(.52,.52,.98,.98));disk(0,cz+1.88,.255,(.52,.52,.98,.98));disk(0,cz+.52,.30,(.6,.10,.95,.45))
for j in range(10):
 zz=cz+.85+j*.25
 for side in [-1,1]:disk(side*.46,zz,.075,(.01,.385,.105,.48))
# visible pendulum, moon phase placeholder and little calendar dial
cyl(clock,brass,(cx+.32,0,cz+1.2),.075,.07,12);tube(clock,brass,[(cx+.3,0,cz+1.45),(cx+.3,0,cz+.85)],.012,6)
# Cellar retained as a distinct streaming unit: six western groin bays + two eastern barrels.
cell='RH33_KG_Gewoelbe_Bauform_belegt_Masse_angenahert';K=-2.45
floor(cell,-9.2,14.3,-10.6,10.6,K,stone)
for axis,p,lo,hi in [('x',-9.18,-10.6,10.6),('x',14.3,-10.6,10.6),('y',-10.6,-9.2,14.3),('y',10.6,-9.2,14.3)]:plane_wall(cell,stone,axis,p,lo,hi,K,.45,.35,[])
# west: 2 columns in a row divide 3 x 2 bays, low groin vaults
for yy in [-3.53,3.53]:box(cell,stone,(-4.0,yy,K+1.26),(.8,.8,2.52),.02)
for xa,xb in [(-9.2,-4.0),(-4.0,1.2)]:
 for ya,yb in [(-10.6,-3.53),(-3.53,3.53),(3.53,10.6)]:
  for i in range(16):
   for j in range(16):
    def p(u,v):
     dx=(2*u-1);dy=(2*v-1);zz=-.65+1.05*min(math.sqrt(max(0,1-dx*dx)),math.sqrt(max(0,1-dy*dy)));return(xa+(xb-xa)*u,ya+(yb-ya)*v,zz)
    face(cell,stone,[p(i/16,j/16),p(i/16,(j+1)/16),p((i+1)/16,(j+1)/16),p((i+1)/16,j/16)])
# east two parallel north/south barrel vaults, no post-1939 shelter partitions
for xa,xb in [(1.6,7.65),(7.95,14.0)]:
 for i in range(28):
  a=math.pi*i/28;b=math.pi*(i+1)/28;xm=(xa+xb)/2;r=(xb-xa)/2
  face(cell,stone,[(xm+r*math.cos(a),-10.4,-1.7+r*.70*math.sin(a)),(xm+r*math.cos(a),10.4,-1.7+r*.70*math.sin(a)),(xm+r*math.cos(b),10.4,-1.7+r*.70*math.sin(b)),(xm+r*math.cos(b),-10.4,-1.7+r*.70*math.sin(b))])
plane_wall(cell,stone,'x',1.4,-10.6,10.6,K,.45,.32,[(-1,1,K,-.4)])
plane_wall(cell,stone,'x',7.8,-10.6,10.6,K,-1.0,.3,[(-1,1,K,-.4)])
# unobtrusive cellar access stair, position remains a study assumption
for i in range(18):box(cell,stone,(11.4,7.25-i*.25,K+(i+1)*(EG-K)/18-.06),(1.25,.26,.12),.01)
# no invented attic use; exposed structural study rather than a furnished contemporary museum
attic='RH33_DG_Dachtragwerk_nur_Studie'
for x in [-7,-2,3,8,13]:
 tube(attic,oak,[(x,-9.0,9.6),(x,0,17.4),(x,9.0,9.6)],.11,4);tube(attic,oak,[(x,-8.7,9.8),(x,8.7,9.8)],.12,4);tube(attic,oak,[(x,0,9.8),(x,0,17.4)],.09,4)
# write three independent streamable models; group names keep evidence status visible in DCC
plans={'rathaus_innen_eg.glb':lambda g:'_EG_'in g or'Treppenhaus'in g,
 'rathaus_innen_og.glb':lambda g:'_OG_'in g,
 'rathaus_keller_dach.glb':lambda g:'_KG_'in g or'_DG_'in g}
summary={}
for filename,pred in plans.items():
 w=Writer();used=sorted(set(m for (g,m)in D if pred(g)));mi={}
 for name in used:
  q=materials[name];m={'name':name,'pbrMetallicRoughness':{'baseColorFactor':list(linear(q['c']))+[q['extra'].get('alpha',1)],'metallicFactor':q['metal'],'roughnessFactor':q['rough']},'doubleSided':True,'extras':q['extra']}
  if q['kind']or q.get('atlas'):
   k=q['kind'];arr=np.zeros((512,512,3),'f')+q['c']
   if k=='oak':v=2.8*noise+4*np.sin(Y*.23+3*np.sin(X/71))+5*np.sin(Y*.071+np.sin(X/57))+1.1*slow
   elif k=='stone':v=2.2*noise+3*slow
   elif k=='lime':v=.65*noise+1.6*slow
   else:v=.8*noise+.9*slow
   arr=np.uint8(np.clip(arr+v[:,:,None],0,255));idx=w.image(q['atlas'] if q.get('atlas')else arr,name+'_Farbe',92)
   m['pbrMetallicRoughness']['baseColorFactor']=[1,1,1,1];m['pbrMetallicRoughness']['baseColorTexture']={'index':idx}
  if q['extra'].get('alpha'):m['alphaMode']='BLEND';m['extras']['kein_occluder']=True
  if q['extra'].get('emissive'):m['emissiveFactor']=q['extra']['emissive']
  mi[name]=len(w.g['materials']);w.g['materials'].append(m)
 for g in sorted(set(g for g,m in D if pred(g))):
  prims=[]
  for (gg,m),(p,n,uv,t)in D.items():
   if gg!=g:continue
   p=tf(p).astype('f');n=tf(n).astype('f');uv=np.array(uv,dtype='f');t=np.array(t,dtype='u4').reshape(-1)
   # compact normalized normals are fully supported by the runtime glTF loader
   ni=w.acc(np.rint(n*32767),'VEC3',5122,True)
   pr={'attributes':{'POSITION':w.acc(p),'NORMAL':ni,'TEXCOORD_0':w.acc(uv,'VEC2')},'indices':w.acc(t,'SCALAR',5123 if len(p)<65536 else 5125),'material':mi[m]};prims.append(pr)
  w.mesh(g,prims,{'historische_Einordnung':'Belegte Merkmale und geometrische Vorschlaege sind im Namen und in belege.json getrennt.','studie_1933':True})
 w.g['extensionsUsed']=['KHR_mesh_quantization'];w.g['asset']['extras']={'jahr':1933,'masseinheit':'Meter','lizenz_neue_geometrie':'CC0-1.0','exakte_Raummasse_1933':False,'originalgetreue_Inventaraufstellung':False};w.save(R/filename)
 summary[filename]={'bytes':(R/filename).stat().st_size,'dreiecke':sum(len(v[3])for (g,m),v in D.items()if pred(g)),'gruppen':len(w.g['nodes'])}
 print(filename,summary[filename],flush=True)
(W/'innen_manifest.json').write_text(json.dumps({'models':summary,'stair_flights_architectural_xyz':nav,'EG':EG,'OG':OG,'ceiling_saal':CEIL,'orientation_radians':ang},indent=2))
