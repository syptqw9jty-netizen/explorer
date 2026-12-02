"""Pader: Ufermauern, Abdeckplatten, Bruecken, Maske (Boden ueber dem Wasser ausblenden) und Flusslinie nach Neuhaus.
Quelle: Wasserflaeche der Stadtkachel t000 (Pader-Arme) und Fahrweg (Bruecken = Fahrweg, der den Fluss quert).
Ausgabe: daemmerungsrand/w/pader/pader.json + pader.bin + maske.png"""
import sys,os,json,math,numpy as np
sys.path.insert(0,os.path.dirname(__file__));from glbread import load
from shapely.geometry import Polygon,LineString,Point,MultiPolygon
from shapely.ops import unary_union
from PIL import Image,ImageDraw
import shapely
R=os.path.join(os.path.dirname(__file__),'..','daemmerungsrand')
M=load(R+'/w/t/t000.glb')
W=[m for m in M if m[0]=='Wasser'][0];F=[m for m in M if m[0]=='Fahrweg'][0]
was=unary_union([Polygon(W[1][t][:,[0,2]]) for t in W[2]]).buffer(0.01).buffer(-0.01).simplify(0.05)
was=MultiPolygon([g for g in getattr(was,'geoms',[was]) if g.area>20])
fw=unary_union([Polygon(F[1][t][:,[0,2]]).buffer(0) for t in F[2] if abs(np.cross(F[1][t][1]-F[1][t][0],F[1][t][2]-F[1][t][0])[1])>1e-3]).buffer(0.02)
P0=np.array([-136.6,-974.4]);D0=np.array([-0.95,-0.32]);D0/=np.linalg.norm(D0)
# --- Flusslinie ---
K=[P0.tolist(),[-180,-989],[-240,-1030],[-295,-1110],[-335,-1230],[-365,-1360],[-430,-1480],[-560,-1680],[-720,-1900],[-1000,-2300],[-1300,-2750],[-1650,-3200],[-2000,-3650],[-2350,-4050],[-2650,-4450],[-2900,-4850]]
S=[]
for k in range(len(K)-1):
  p0,p1,p2,p3=[np.array(K[max(0,min(len(K)-1,k+o))]) for o in (-1,0,1,2)]
  n=max(1,math.ceil(np.linalg.norm(p2-p1)/8))
  for t in range(n):
    u=t/n;S.append(0.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
S.append(np.array(K[-1],float));S=np.array(S)
# gleichmaessig 8 m, dann maeandern (erst ab 250 m, sanft einsetzend)
L=np.r_[0,np.cumsum(np.hypot(*np.diff(S,axis=0).T))];ss=np.arange(0,L[-1],8.0)
S=np.c_[np.interp(ss,L,S[:,0]),np.interp(ss,L,S[:,1])]
T=np.gradient(S,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.c_[-T[:,1],T[:,0]]
ramp=np.clip((ss-250)/300,0,1);ramp=ramp*ramp*(3-2*ramp)
off=(30*np.sin(ss/190)+15*np.sin(ss/71+1.3)+6*np.sin(ss/29+0.4))*ramp
S=S+N*off[:,None]
for it in range(2):S[1:-1]=(S[:-2]+2*S[1:-1]+S[2:])/4
Wd=np.clip(3.0+ss/120,3.0,4.6)+0.5*np.sin(ss/97+2)*ramp
# --- Bruecken ---
br=[];
for g in getattr(fw.intersection(was),'geoms',[fw.intersection(was)]):
  if g.geom_type!='Polygon' or g.area<4:continue
  # quert den Fluss, wenn er die Wasserflaeche (oertlich) zerteilt
  um=was.intersection(g.buffer(25));n0=len(getattr(um,'geoms',[um]));rest=um.difference(g.buffer(0.05));n1=len([q for q in getattr(rest,'geoms',[rest]) if q.area>3])
  if n1<=n0:continue
  sd=g.boundary.difference(was.boundary.buffer(0.25));ls=sd.length
  r=np.array(g.minimum_rotated_rectangle.exterior.coords);la,lb=np.linalg.norm(r[1]-r[0]),np.linalg.norm(r[2]-r[1]);lo,ku=max(la,lb),min(la,lb)
  if not(lo<=25 or(lo<=30 and ku>=8.5)) or g.area>250:continue
  if np.dot(np.array(g.centroid.coords[0])-P0,D0)>-2:continue
  br.append(g)
brU=unary_union(br) if br else Polygon()
print('Bruecken',len(br),[round(b.area) for b in br])
# --- Geometrie ---
G={'mauer':[[],[],[]],'kappe':[[],[],[]],'bruecke':[[],[],[]]}
def quad(part,a,b,c,d,n,uv):
  P,Nn,U=G[part];a,b,c,d=[np.array(v,float) for v in (a,b,c,d)]
  if np.dot(np.cross(b-a,c-a),n)<0:a,b,c,d=d,c,b,a;uv=uv[::-1]
  for v,t in zip((a,b,c,a,c,d),(uv[0],uv[1],uv[2],uv[0],uv[2],uv[3])):P.extend(v);Nn.extend(n);U.extend(t)
def ende(m):return np.dot(m-P0,D0)>-0.5
YT,YB=0.1,-2.2
for g in was.geoms:
  for ring in [g.exterior]+list(g.interiors):
    c=np.array(ring.coords);u=0
    for i in range(len(c)-1):
      a,b=c[i],c[i+1];e=b-a;l=np.linalg.norm(e)
      if l<1e-3:continue
      m=(a+b)/2;nn=np.array([-e[1],e[0]])/l
      if not g.buffer(0.001).contains(Point(m+nn*0.05)):nn=-nn
      if ende(m):u+=l;continue
      n3=[nn[0],0,nn[1]]
      quad('mauer',[a[0],YB,a[1]],[b[0],YB,b[1]],[b[0],YT,b[1]],[a[0],YT,a[1]],n3,[(u/2.2,YB/2.2),((u+l)/2.2,YB/2.2),((u+l)/2.2,YT/2.2),(u/2.2,YT/2.2)])
      # Abdeckplatte (nicht auf Bruecken)
      if not brU.buffer(0.6).contains(Point(m)):
        ex=e/l*0.25;a2=a-ex;b2=b+ex;i0=nn*0.34;o0=-nn*0.28;yk=0.15
        quad('kappe',[*(a2+i0)[:1],yk,(a2+i0)[1]],[*(b2+i0)[:1],yk,(b2+i0)[1]],[*(b2+o0)[:1],yk,(b2+o0)[1]],[*(a2+o0)[:1],yk,(a2+o0)[1]],[0,1,0],[(u/1.1,0),((u+l)/1.1,0),((u+l)/1.1,0.55),(u/1.1,0.55)])
        quad('kappe',[*(a2+i0)[:1],-0.08,(a2+i0)[1]],[*(b2+i0)[:1],-0.08,(b2+i0)[1]],[*(b2+i0)[:1],yk,(b2+i0)[1]],[*(a2+i0)[:1],yk,(a2+i0)[1]],n3,[(u/1.1,0),((u+l)/1.1,0),((u+l)/1.1,0.2),(u/1.1,0.2)])
        quad('kappe',[*(b2+o0)[:1],-0.25,(b2+o0)[1]],[*(a2+o0)[:1],-0.25,(a2+o0)[1]],[*(a2+o0)[:1],yk,(a2+o0)[1]],[*(b2+o0)[:1],yk,(b2+o0)[1]],[-nn[0],0,-nn[1]],[(u/1.1,0),((u+l)/1.1,0),((u+l)/1.1,0.3),(u/1.1,0.3)])
      u+=l
# Bruecken: Gelaender (Bruestung), Stirnseiten, Unterseite
YD,YU=0.02,-0.62
for g in br:
  seiten=g.boundary.difference(was.boundary.buffer(0.25))
  for ln in getattr(seiten,'geoms',[seiten]):
    if ln.length<1:continue
    c=np.array(ln.coords);u=0
    for i in range(len(c)-1):
      a,b=c[i],c[i+1];e=b-a;l=np.linalg.norm(e)
      if l<1e-3:continue
      nn=np.array([-e[1],e[0]])/l;m=(a+b)/2
      if g.buffer(0.001).contains(Point(m+nn*0.05)):nn=-nn   # nn zeigt nach aussen
      # Verlaengerung ueber die Ufer: an Enden der Linie
      a1=a-(e/l*1.2 if i==0 else 0);b1=b+(e/l*1.2 if i==len(c)-2 else 0)
      n3=[nn[0],0,nn[1]];ni=-nn*0.38;yh=0.95
      quad('bruecke',[a1[0],YU,a1[1]],[b1[0],YU,b1[1]],[b1[0],yh,b1[1]],[a1[0],yh,a1[1]],n3,[(u/1.6,YU/1.6),((u+l)/1.6,YU/1.6),((u+l)/1.6,yh/1.6),(u/1.6,yh/1.6)])
      A,B=a1+ni,b1+ni
      quad('bruecke',[B[0],YD,B[1]],[A[0],YD,A[1]],[A[0],yh,A[1]],[B[0],yh,B[1]],[-nn[0],0,-nn[1]],[(u/1.6,0),((u+l)/1.6,0),((u+l)/1.6,0.6),(u/1.6,0.6)])
      quad('bruecke',[a1[0],yh,a1[1]],[b1[0],yh,b1[1]],[B[0],yh,B[1]],[A[0],yh,A[1]],[0,1,0],[(u/1.6,0),((u+l)/1.6,0),((u+l)/1.6,0.24),(u/1.6,0.24)])
      u+=l
  tr=shapely.constrained_delaunay_triangles(g)
  for t in tr.geoms:
    c=np.array(t.exterior.coords)[:3]
    e1,e2=c[1]-c[0],c[2]-c[0]
    if e1[0]*e2[1]-e1[1]*e2[0]<0:c=c[::-1]
    P,Nn,U=G['bruecke']
    for v in c:P.extend([v[0],YU,v[1]]);Nn.extend([0,-1,0]);U.extend([v[0]/1.6,v[1]/1.6])
# --- Maske: 255 Wasser, 200 Flussband vor der Stadt, 128 Wasser unter Bruecken ---
X0,Z0,RS=-380.0,-1400.0,0.75;X1,Z1=690.0,-290.0;NW,NH=int((X1-X0)/RS),int((Z1-Z0)/RS);SS=3
im=Image.new('L',(NW*SS,NH*SS),0);dr=ImageDraw.Draw(im)
f=lambda p:((p[0]-X0)/RS*SS,(p[1]-Z0)/RS*SS)
def fill(geom,v):
  for g in getattr(geom,'geoms',[geom]):
    if g.geom_type!='Polygon' or g.is_empty:continue
    dr.polygon([f(p) for p in g.exterior.coords],fill=v)
    for h in g.interiors:dr.polygon([f(p) for p in h.coords],fill=0)
rect_z=-1360
band=LineString(S[(S[:,1]>rect_z-40)]).buffer(18,cap_style=2)
fill(band,200)
schnitt=Polygon([P0+D0*0.5+np.array([-D0[1],D0[0]])*40,P0+D0*0.5-np.array([-D0[1],D0[0]])*40,P0+D0*200-np.array([-D0[1],D0[0]])*40,P0+D0*200+np.array([-D0[1],D0[0]])*40])
wE=was.buffer(-0.15).difference(schnitt)
fill(wE,255);fill(brU.intersection(wE),128)
im=im.resize((NW,NH),Image.BOX);im.save(R+'/w/pader/maske.png',optimize=True)
# --- schreiben ---
bin=bytearray();meta={'v':1,'maske':{'x0':X0,'z0':Z0,'r':RS,'w':NW,'h':NH},'p0':P0.tolist(),'d0':D0.tolist(),'yw':-1.1,'teile':{},
  'linie':[[round(float(x),2),round(float(z),2),round(float(w),2)] for (x,z),w in zip(S,Wd)]}
for k,(P,Nn,U) in G.items():
  a=np.array(P,'<f4');b=np.array(Nn,'<f4');c=np.array(U,'<f4');meta['teile'][k]={'n':len(a)//3,'o':len(bin)}
  bin+=a.tobytes()+b.tobytes()+c.tobytes()
open(R+'/w/pader/pader.bin','wb').write(bin);json.dump(meta,open(R+'/w/pader/pader.json','w'))
import pickle;pickle.dump((was,br,S,Wd),open('/tmp/pb.pkl','wb'))
print({k:v['n'] for k,v in meta['teile'].items()},'bin',len(bin)//1024,'KB','linie',len(S),'m',round(ss[-1]),'maske',NW,NH)
# --- Flusskarte: R = Abstand zum Ufer (0..6 m), G/B = Fliessrichtung (zum Ausgang P0 hin, entlang der Arme) ---
import heapq
from scipy import ndimage
FR=1.5;FW,FH=int((X1-X0)/FR),int((Z1-Z0)/FR)
im2=Image.new('L',(FW*4,FH*4),0);d2=ImageDraw.Draw(im2)
for g in was.geoms:
  d2.polygon([((p[0]-X0)/FR*4,(p[1]-Z0)/FR*4) for p in g.exterior.coords],fill=255)
  for h in g.interiors:d2.polygon([((p[0]-X0)/FR*4,(p[1]-Z0)/FR*4) for p in h.coords],fill=0)
wm=np.array(im2.resize((FW,FH),Image.BOX))>100
dist=ndimage.distance_transform_edt(wm)*FR
# geodaetischer Abstand vom Ausgang
geo=np.full(wm.shape,np.inf);pq=[]
ci,cj=int((P0[0]-X0)/FR),int((P0[1]-Z0)/FR)
for j in range(cj-4,cj+5):
  for i in range(ci-4,ci+5):
    if 0<=j<FH and 0<=i<FW and wm[j,i]:geo[j,i]=0;heapq.heappush(pq,(0.0,j,i))
while pq:
  c,j,i=heapq.heappop(pq)
  if c>geo[j,i]:continue
  for dj,di,w in ((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,1.414),(1,-1,1.414),(-1,1,1.414),(-1,-1,1.414)):
    a,b=j+dj,i+di
    if 0<=a<FH and 0<=b<FW and wm[a,b]:
      n=c+w*(1+0.6/(0.3+dist[a,b]))   # lieber durch die Mitte
      if n<geo[a,b]:geo[a,b]=n;heapq.heappush(pq,(n,a,b))
okg=np.isfinite(geo)
_,(j2,i2)=ndimage.distance_transform_edt(~okg,return_indices=True)
G2=np.where(okg,geo,0)[j2,i2]
gz,gx=np.gradient(ndimage.gaussian_filter(G2,1.2))
fx,fz=-gx,-gz;l=np.hypot(fx,fz)+1e-6;fx,fz=fx/l,fz/l
ok=wm&np.isfinite(geo)
fx[~ok]=-0.45;fz[~ok]=-0.89
fx=ndimage.gaussian_filter(fx,1.5);fz=ndimage.gaussian_filter(fz,1.5);l=np.hypot(fx,fz)+1e-6;fx,fz=fx/l,fz/l
# ausserhalb: Werte des naechsten Wasserfelds (damit am Rand nicht gemischt wird)
_,(jj,ii)=ndimage.distance_transform_edt(~wm,return_indices=True)
fx,fz=fx[jj,ii],fz[jj,ii]
rgb=np.dstack([np.clip(dist/6,0,1)*255,(fx*0.5+0.5)*255,(fz*0.5+0.5)*255]).astype(np.uint8)
Image.fromarray(rgb,'RGB').save(R+'/w/pader/fluss.png',optimize=True)
meta['fluss']={'x0':X0,'z0':Z0,'r':FR,'w':FW,'h':FH};json.dump(meta,open(R+'/w/pader/pader.json','w'))
print('Flusskarte',FW,FH,'erreicht',int(ok.sum()),'von',int(wm.sum()))
