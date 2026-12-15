"""Theodorianum: source-derived school volumes and speculative furnishings.
Own geometry and procedural maps, CC0. Coordinates: +Y up, +Z towards Kamp.
Run with Python 3 (numpy, Pillow). Bake AO with bake_ao.py afterwards.
"""
from pathlib import Path
import math, json, struct, random, io, shutil
from collections import defaultdict
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT
OUT.mkdir(parents=True,exist_ok=True)
TEX=OUT/'texturen';TEX.mkdir(exist_ok=True)
random.seed(1933)
S=.104
def pt(p,y=0): return np.array([(p[0]-507)*S,y,(p[1]-737)*S],float)
def lerp(a,b,t):return np.array(a)*(1-t)+np.array(b)*t
def unit(v):return np.array(v)/np.linalg.norm(v)

# No historical image is embedded in a material.
rng=np.random.default_rng(1933)
def noise(n,amp=1):
 a=np.zeros((n,n),float)
 for q,w in [(8,.40),(32,.25),(128,.17),(n,.18)]:
  im=Image.fromarray(np.uint8(rng.random((q,q))*255)).resize((n,n),Image.Resampling.BICUBIC)
  a+=(np.array(im)/255-.5)*w*amp
 return a
def texture(name,col,mode='stone',n=512):
 v=noise(n,21);a=np.clip(np.array(col)[None,None,:]+v[:,:,None],0,255).astype('uint8')
 im=Image.fromarray(a);d=ImageDraw.Draw(im)
 if mode=='wood':
  for j in range(220):
   x=random.randrange(n);c=tuple(max(0,z-random.randint(3,13)) for z in col)
   d.line([(x,0),(x+random.randint(-4,4),n)],fill=c,width=1)
 elif mode=='slate':
  for j,y in enumerate(range(0,n,64)):
   for x in range(-48,n,64):
    q=x+(j%2)*32;shade=random.randint(-12,10);co=tuple(int(max(0,min(255,c+shade)))for c in col)
    d.rounded_rectangle((q,y,q+61,y+62),radius=4,fill=co,outline=tuple(max(0,c-20)for c in col),width=2)
 elif mode=='tiles':
  for j,y in enumerate(range(0,n,64)):
   for x in range(-48,n,52):
    q=x+(j%2)*26;shade=random.randint(-14,12);co=tuple(int(max(0,min(255,c+shade)))for c in col)
    d.rectangle((q,y,q+50,y+62),fill=co,outline=tuple(max(0,c-27)for c in col),width=2)
    d.line((q+4,y,q+4,y+59),fill=tuple(min(255,c+10)for c in co),width=2)
 elif mode=='floor':
  for j,y in enumerate(range(0,n,128)):
   for x in range(-80,n,128):
    q=x+(j%2)*64;d.rectangle((q,y,q+126,y+126),outline=tuple(max(0,c-24)for c in col),width=2)
 elif mode=='boards':
  for x in range(0,n,42):
   d.line((x,0,x,n),fill=tuple(max(0,c-35)for c in col),width=2)
   y=random.randrange(n);d.line((x,y,x+42,y),fill=tuple(max(0,c-25)for c in col),width=2)
 elif mode=='books':
  d.rectangle((0,0,n,n),fill='#251f1b');x=0
  while x<n:
   w=32;co=random.choice(['#55493a','#77513b','#5b6150','#403d39','#7a6652','#524a39','#6a4846'])
   d.rectangle((x+1,3,x+w-1,n-3),fill=co)
   for y in [22,39,n-35]:d.line((x+3,y,x+w-3,y),fill='#ad986b',width=2)
   x+=w
 im.save(TEX/f'{name}.jpg',quality=90)
 # Restrained micro-normal in tangent space; independent roughness maps.
 h=np.array(im.convert('L'),dtype=float)/255
 gy,gx=np.gradient(h);norm=np.stack([-gx*.7,gy*.7,np.ones_like(h)],-1);norm/=np.linalg.norm(norm,axis=2,keepdims=True)
 Image.fromarray(np.uint8(np.clip((norm*.5+.5)*255,0,255))).save(TEX/f'{name}_normal.jpg',quality=94)
 rough=Image.fromarray(np.uint8(np.clip(207+noise(n,15),0,255)))
 rough.save(TEX/f'{name}_rauheit.jpg',quality=89)

for args in [('putz',(174,167,149)),('stein',(181,172,151)),('schiefer',(64,68,72),'slate'),('dach',(104,71,57),'tiles'),('holz',(82,57,38),'wood'),('rahmen',(197,191,173),'wood'),('boden',(144,137,119),'floor'),('dielen',(102,79,53),'boards'),('innen',(207,201,181)),('taefel',(109,115,96),'wood'),('buecher',(99,79,60),'books'),('pflaster',(125,122,110),'floor')]:texture(*args)

MATS=[
 ('TH_Putz','putz',1,.91,0),('TH_Werkstein','stein',1,.87,0),('TH_Schiefer','schiefer',2.4,.91,0),
 ('TH_Dach','dach',2.1,.9,0),('TH_Holz','holz',1.8,.72,0),('TH_Rahmen','rahmen',1.6,.76,0),
 ('TH_Boden','boden',2.0,.91,0),('TH_Dielen','dielen',2.5,.84,0),('TH_Innenputz','innen',3,.94,0),
 ('TH_Taefelung','taefel',1.5,.87,0),('TH_Buecher','buecher',1,.8,0),('TH_Eisen',None,1,.6,.75),
 ('TH_Messing',None,1,.4,.7),('TH_Tafel',None,1,.97,0),('TH_Scheibe',None,1,.18,0),('TH_Pflaster','pflaster',3,.95,0),
 ('TH_Skulptur','stein',1.8,.85,0),('TH_Papier',None,1,.96,0),('TH_Scheibe_Innen',None,1,.21,0)]
P,ST,SL,RF,WD,FW,FL,BO,IN,TA,BK,IR,BR,CH,GL,PA,SC,PP,GI=range(len(MATS))
COLS={IR:[.14,.15,.15,1],BR:[.46,.34,.15,1],CH:[.042,.059,.049,1],GL:[.36,.42,.42,.22],PP:[.61,.57,.45,1],GI:[.48,.55,.55,.17]}

class Kit:
 def __init__(self,name):self.name=name;self.groups=defaultdict(list);self.extras={};self.children=[]
 def face(self,mat,vs,uv=None,c=1):
  v=np.array(vs,float);n=np.cross(v[1]-v[0],v[2]-v[0]);ln=np.linalg.norm(n)
  if ln<1e-8:return
  n/=ln
  if uv is None:
   ax=np.argmax(abs(n));axes=[i for i in range(3) if i!=ax];uv=v[:,axes]/MATS[mat][2]
   if mat==BK:uv=np.array([(0,1),(1,1),(1,0),(0,0)])[:len(v)]
  for j in range(1,len(v)-1):
   ids=[0,j,j+1];self.groups[mat].append((v[ids],np.repeat(n[None,:],3,0),np.array(uv)[ids],np.tile([c,c,c,1],(3,1))))
 def box(self,mat,center,dim,c=1,basis=None):
  o=np.array(center);b=np.eye(3) if basis is None else np.array(basis)
  v=[o+b@np.array([a*dim[0]/2,d*dim[1]/2,e*dim[2]/2]) for e in(-1,1) for a,d in[(-1,-1),(1,-1),(1,1),(-1,1)]]
  buv=None
  if mat==BK:
   j=random.randrange(16);u0=j/16+.004;u1=(j+1)/16-.004;buv=[(u0,1),(u1,1),(u1,0),(u0,0)]
  for inds in [(4,5,6,7),(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
   self.face(mat,[v[i]for i in(inds if np.linalg.det(b)>0 else tuple(reversed(inds)))],uv=buv,c=c)
 def prism(self,mat,poly,y0,y1,c=1):
  v=[pt(p,y0)for p in poly];w=[pt(p,y1)for p in poly]
  # Pixel polygons here are clockwise when seen from above.
  self.face(mat,v,c=c);self.face(mat,list(reversed(w)),c=c)
  for i in range(len(v)):self.face(mat,[v[(i+1)%len(v)],v[i],w[i],w[(i+1)%len(v)]],c=c)
 def rod(self,mat,a,b,r=.04,k=8,c=1,r2=None):
  a=np.array(a);b=np.array(b);u=unit(b-a);v=np.cross(u,[0,1,0])
  if np.linalg.norm(v)<.01:v=np.cross(u,[1,0,0])
  v=unit(v);w=np.cross(u,v);r2=r if r2 is None else r2
  p=[a+r*(v*math.cos(i*math.tau/k)+w*math.sin(i*math.tau/k))for i in range(k)]
  q=[b+r2*(v*math.cos(i*math.tau/k)+w*math.sin(i*math.tau/k))for i in range(k)]
  for i in range(k):j=(i+1)%k;self.face(mat,[p[i],p[j],q[j],q[i]],c=c)
  self.face(mat,list(reversed(p)),c=c);self.face(mat,q,c=c)
 def orb(self,mat,pos,r,stretch=(1,1,1),k=10,l=6,c=1):
  for j in range(l):
   for i in range(k):
    pts=[]
    for u,v in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]:
     a=u*math.tau/k;b=(v/l-.5)*math.pi
     pts.append(np.array(pos)+np.array(stretch)*r*np.array([math.cos(b)*math.cos(a),math.sin(b),math.cos(b)*math.sin(a)]))
    self.face(mat,list(reversed(pts[1:] if j==0 else pts[:-1] if j==l-1 else pts)),c=c)
 def slab(self,poly,y,mat=FL,holes=()):
  # Convex slab divided in strips to leave actual rectangular stair openings.
  if not holes:self.prism(mat,poly,y-.18,y);return
  # For the rectified square stair/tower slabs only.
  x0=min(p[0]for p in poly);x1=max(p[0]for p in poly);z0=min(p[1]for p in poly);z1=max(p[1]for p in poly)
  xs=sorted(set([x0,x1]+[x for h in holes for x in[h[0],h[2]]if x0<x<x1]));zs=sorted(set([z0,z1]+[z for h in holes for z in[h[1],h[3]]if z0<z<z1]))
  for a,b in zip(xs,xs[1:]):
   for c,d in zip(zs,zs[1:]):
    if not any(h[0]<(a+b)/2<h[2]and h[1]<(c+d)/2<h[3]for h in holes):self.prism(mat,[(a,c),(b,c),(b,d),(a,d)],y-.18,y)

PARTS={n:Kit(n)for n in['aussen','erdgeschoss','erstes_og','zweites_og','treppen','dach','nebenbauten','fenster_hof','fenster_rueck','werkdetails','rueckfassaden','hof','portal','plastik','gitter','baumreihe','fluegel']}
EXT=PARTS['aussen'];ROOF=PARTS['dach'];STAIR=PARTS['treppen']
LEVELS=[.90,5.30,9.70];EAVE=14.15
ROOMS=[];DOORS=[];OPENINGS=[]
DETAIL=PARTS['werkdetails'];WF=PARTS['fenster_hof'];WR=PARTS['fenster_rueck']

HOF=PARTS['hof'];ART=PARTS['plastik'];PORT=PARTS['portal'];RAIL=PARTS['gitter'];TREE=PARTS['baumreihe']
PARTS.update({n:Kit(n) for n in ['anschluesse', 'figuren_mitte', 'figuren_turm', 'stifter', 'madonna', 'hofdetails']})
JOIN=PARTS['anschluesse'];GARD=PARTS['hofdetails'];MARY=PARTS['madonna']
Y=np.array([0.,1.,0.])
def material(name,color,rough=.86,metal=0.,tex=None,size=1.):
 j=len(MATS);MATS.append(('TH_'+name,tex,size,rough,metal));COLS[j]=[*color,1.]
 return j
# Exterior solids use a darker stone than the rendered lime finish as in both
# photographs. The hue and the degree of exposure to rain are reconstructions.
BASE=material('Sockel',(.59,.62,.65),.9,0,'stein',1.8)
CARVE=material('Portalstein',(.56,.51,.475),.88,0,'stein',1.5)
SOOT=material('Vertiefung',(.036,.030,.023))
PATINA=material('Patina',(.105,.121,.112),.64,.34)
MILK=material('Brustfeld',(.44,.415,.32))
BARK=material('Borke',(.086,.059,.039))
GRASS=material('Winterrasen',(.84,.80,.71),.93,0,'rasen',3.65)
WOOD=material('Eiche',(.56,.47,.38),.69,0,'holz',1.67)
IRON=material('Gusseisen',(.045,.054,.056),.61,.39)
COLS[GL]=[.047,.082,.107,.52];COLS[BR]=[.39,.246,.105,1]
COLS[SC]=[.85,.80,.70,1.];MATS[SC]=('TH_Skulptur','kalk',2,.89,0)
def field(n,scale):
 grid=rng.standard_normal((scale,scale)).astype('float32')
 grid=np.pad(grid,2,mode='wrap')
 return np.array(Image.fromarray(grid).resize((n+4*int(n/scale),)*2,Image.Resampling.BICUBIC))[2*int(n/scale):2*int(n/scale)+n,2*int(n/scale):2*int(n/scale)+n]
def maps(name,col,mode,n=512):
 a=field(n,8)*2.8+field(n,32)*2.2+field(n,128)*3.2+field(n,n)*3.85
 hh=a.copy();x,y=np.meshgrid(np.arange(n)/n,np.arange(n)/n)
 if mode=='wall':
  yy=(1-y)*14.15
  a+=field(n,4)*2+field(n,64)*1.6
  streak=np.array(Image.fromarray(rng.normal(0,1,(14,320)).astype('float32')).resize((n,n),Image.Resampling.BICUBIC))
  for line in [.72,5.08,9.43,14.07]:
   a-=np.exp(-abs(yy-line+.07)/.235)*np.clip(14+streak*3,6,24)
  a-=np.exp(-np.maximum(yy-.7,0)*2.1)*np.clip(16+4*streak,10,26)
  a-=np.clip(field(n,128)-1.4,0,2)*5
 if mode=='stone':
  a+=field(n,16)*2.0+field(n,n)*3.5
  pits=np.maximum(field(n,256)-1.45,0)*20;a-=pits;hh-=pits*.95
  a+=2.2*np.sin(y*813+field(n,8)*3)
 if mode=='grass':
  a+=field(n,128)*10+field(n,n)*12+field(n,16)*6;hh=a*1.1
 if mode=='roof':
  row=np.floor(y*14);v=(y*14)%1;u=(x*12+row*.5)%1
  sc=rng.normal(0,1,(14,12))[row.astype(int),np.floor(x*12+row*.5).astype(int)%12]
  a+=sc*5-19*np.exp(-v*5)+6*np.sin(u*math.pi*2)-30*(u<.039)-28*(v<.043)
  hh=a+14*np.sin(u*math.pi*2)+v*16
 if mode=='cobble':
  row=np.floor(y*19);v=(y*19)%1;u=(x*15+row*.5+.032*field(n,32))%1
  vv=v+.024*field(n,32);seam=np.minimum(.50-np.abs(u-.5),.50-np.abs(vv-.5))-.18*np.abs(2*u-1)**5*np.abs(2*vv-1)**5
  c=rng.normal(0,1,(19,15))[row.astype(int),np.floor(x*15+row*.5).astype(int)%15]
  a+=10*c-23*np.clip(1-seam*13,0,1)+field(n,n)*6;hh=45*np.clip(seam*8,0,1)+.67*a
 pix=np.clip(np.array(col)+a[:,:,None],0,255).astype('uint8')
 Image.fromarray(pix).save(TEX/(name+'.jpg'),quality=85,optimize=True)
 gy,gx=np.gradient(hh);d=np.stack([-gx,gy,gx*0+39],-1);d/=np.linalg.norm(d,axis=2,keepdims=True)
 Image.fromarray(np.uint8(127.5+127.48*d)).save(TEX/(name+'_normal.jpg'),quality=83,optimize=True)
 Image.fromarray(np.uint8(np.clip(217+a*.55,0,255))).save(TEX/(name+'_rauheit.jpg'),quality=84)
for m in [('putz',(159,145,124),'wall',1024),('stein',(111,100,86),'stone'),('kalk',(183,177,163),'stone'),('rasen',(104,103,71),'grass'),('pflaster',(130,120,105),'cobble',1024),('dach',(91,66,55),'roof',1024),('schiefer',(60,66,72),'roof',512)]:maps(*m)
# Locally generated, tileable relief and surface maps. Scalar roughness is in G.
def pbr(name,rgb,elev,rough,slope):
 gy=(np.roll(elev,1,0)-np.roll(elev,-1,0))*.5
 gx=(np.roll(elev,1,1)-np.roll(elev,-1,1))*.5
 normal=np.stack([gx,-gy,gx*0+slope],-1);normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
 for suffix,arr in [('',rgb),('_normal',127.5+127.48*normal),('_rauheit',rough)]:
  Image.fromarray(np.uint8(np.clip(arr,0,255))).save(TEX/(name+suffix+'.jpg'),quality=87,optimize=True)
r4=np.random.default_rng(411)
def paving():
 # Staggered setts with variable widths, joint depth, worn crowns, rust-coloured inclusions.
 n=1024;x,z=np.meshgrid(np.arange(n)/n,np.arange(n)/n)
 t=field(n,16)*.027+field(n,64)*.015+field(n,256)*.011
 v=z*21+t;row=np.floor(v).astype(int)%21;v%=1
 u=x*16+.5*(row%2)+.041*field(n,16)+.022*field(n,64)+.014*field(n,256)
 col=np.floor(u).astype(int)%16;u%=1
 jitter=r4.uniform(-.135,.135,(21,16))
 # Interpolate the coarse stagger onto a shared edge every course.
 shift=jitter[row,col]*(1-u)+jitter[row,(col+1)%16]*u
 u=x*16+.5*(row%2)+shift+.041*field(n,16)+.022*field(n,64)+.015*field(n,256)
 col=np.floor(u).astype(int)%16;u%=1
 grain=field(n,n)*5.1+field(n,128)*3.2+field(n,512)*5.2
 crown=np.clip(1-((np.abs(u-.5)*2)**5+(np.abs(v-.5)*2)**5)**.2,0,1)
 stone=np.clip((crown-.013)*7,0,1)
 var=r4.normal(0,1,(21,16))[row,col]
 color=r4.normal(0,1,(21,16))[row,col]
 tone=grain+stone*(8*var+19)+field(n,8)*3+field(n,32)*2.9+10*crown
 rgb=np.array([119,113,102])+tone[:,:,None]+color[:,:,None]*stone[:,:,None]*np.array([3.7,1.,-3.1])
 pbr('pflaster',rgb,stone*(29+3*var)+crown*21+.55*grain,228-stone*29+grain,38)
paving()
def weathermap(n):
 fleck=field(n,16)*.5+field(n,32)*.37+field(n,128)*.31+field(n,n)*.22
 verdi=np.clip((fleck-.06)*.81,0,1)
 tone=field(n,n)*6.+field(n,16)*4.+field(n,64)*4.5
 rgb=np.array([89,86,75])+verdi[:,:,None]*np.array([6,32,34])+tone[:,:,None]
 pbr('guss',rgb,tone*.30+verdi*5,152+verdi*55+tone,34)
 x,z=np.meshgrid(np.arange(n)/n,np.arange(n)/n)
 ridges=(np.sin(x*math.tau*43+field(n,8)*3.8+field(n,64)*1.3)+1)**3
 bark=tone*.6+field(n,32)*4.-ridges*3.1
 pbr('rinde',np.array([90,73,58])+bark[:,:,None],bark*1.25,220+bark*.38,25)
 grass=field(n,128)*12+field(n,256)*11+field(n,n)*12+field(n,16)*6+field(n,8)*3
 pbr('rasen',np.array([96,96,66])+grass[:,:,None]+np.clip(fleck+.24,0,1)[:,:,None]*np.array([14,6,6]),grass*.77,232+grass*.26,35)
weathermap(512)
MATS[BARK]=('TH_Rinde','rinde',1.22,.91,0);COLS[BARK]=[.74,.71,.67,1]
BRONZE=material('Bronzeguss',(.93,.99,.985),.84,.48,'guss',.76)
GILT=material('Abrieb',(.30,.20,.088),.49,.62)
DRY=material('HalmeAlt',(.184,.144,.071))
LEAF=material('Laub',(.14,.081,.033))
DARKLEAF=material('LaubDunkel',(.092,.065,.037))
GREEN=material('HalmeWinter',(.091,.11,.041))
PEBBLE=material('Grauwacke',(.55,.57,.60),.87,0,'stein',1.3)


def basis(u,n):return np.column_stack([u,Y,n])
def edge_at(p0,p1,t):
 a=pt(p0);b=pt(p1);u=unit(b-a);n=np.array([u[2],0,-u[0]])
 return lerp(a,b,t),u,n
def band(k,ma,a,b,r=.04,count=5):
 k.rod(ma,a,b,r,k=count)
def line(k,ma,coords,r=.03,seg=6):
 for p,q in zip(coords,coords[1:]):
  if np.linalg.norm(q-p)>1e-6:k.rod(ma,p,q,r,k=seg)
def arch(k,ma,ctr,u,n,rx,ry,r,steps=16,start=0,end=math.pi):
 line(k,ma,[ctr+u*rx*math.cos(t)+Y*ry*math.sin(t)for t in np.linspace(start,end,steps+1)],r,6)
def cornerstones(k,o,u,n,ht,off=.345):
 for j in range(int(ht/.55)):
  w=.41 if j%2==0 else .235
  k.box(ST,o+u*w*.5+n*off+Y*(.275+j*.55),[w,.53,.069],basis=basis(u,n))
def profile(k,ma,c,u,n,L,y):
 for yy,h,d in [(-.14,.074,.22),(-.079,.057,.29),(0,.11,.375),(.086,.056,.446)]:
  k.box(ma,c+n*.39+Y*(yy+y),[L,h,d],basis=basis(u,n))
def scroll(k,ma,c,u,n,r,side,phase=0.):
 p=[]
 for t in np.linspace(0,1,23):
  a=t*math.tau*1.2+phase;p.append(c+(u*side*math.cos(a)+Y*math.sin(a))*r*(1-.89*t))
 line(k,ma,p,r*.115,6)
 k.orb(ma,p[-1],r*.165,k=8,l=4)


def frame(k,origin,u,n,w,h,mat=FW,t=.066,depth=.095):
 b=np.column_stack([u,[0,1,0],n])
 for s in[-1,1]:
  k.box(mat,origin+u*s*(w-t)/2,[t,h,depth],basis=b)
  k.box(mat,origin+np.array([0,s*(h-t)/2,0]),[w-2*t,t,depth],basis=b)

def window(k,a,u,n,x,y,w=2.05,h=2.15,pair=True,trim=True):
 o=a+u*x+np.array([0,y,0]);b=np.column_stack([u,[0,1,0],n])
 if k.name in ['aussen','dach']:
  k=WF if np.dot(n,np.array([10-o[0],0,15-o[2]]))>0 else WR
 g=o+n*.115
 k.face(GL,[g-u*w/2-[0,h/2,0],g+u*w/2-[0,h/2,0],g+u*w/2+[0,h/2,0],g-u*w/2+[0,h/2,0]],uv=[(0,1),(1,1),(1,0),(0,0)])
 # The former trim was buried in the 68 cm wall. Outer stone and frame now sit
 # on the actual exterior face; the sash is about 17 cm behind that face.
 frame(k,o+n*.18,u,n,w,h,FW,.073,.105)
 if w>1.3:
  k.box(ST,o+n*.295,[.143,h+.03,.30],basis=b)
  for xx in [-w*.25,w*.25]:
   frame(k,o+u*xx+n*.202,u,n,w*.5-.088,h-.14,FW,.036,.064)
   k.box(FW,o+u*xx+n*.23,[.026,h-.20,.045],basis=b)
 else:k.box(FW,o+n*.23,[.026,h-.11,.048],basis=b)
 bars=5 if h>2 else 4 if h>1.15 else 2
 for i in range(1,bars):
  k.box(FW,o+n*.227+[0,-h/2+i*h/bars,0],[w-.12,.053 if i==bars-2 else .025,.066],basis=b)
 if 15.45<o[0]<16.65 and o[1]<17 and n[0]<-.8:
  k.box(MILK,o+n*.13+[0,-h*.35,0],[w-.12,.275*h,.012],basis=b)
 if trim:
  for sign in [-1,1]:
   k.box(ST,o+u*sign*(w/2+.065)+n*.372,[.13,h+.22,.15],basis=b)
   k.box(ST,o+u*sign*(w/2+.137)+n*.417,[.035,h+.25,.055],basis=b)
   # Two joints divide the upright into plausible stone lengths, not extra ornaments.
   for yy in [-h*.19,h*.22]:k.box(IR,o+u*sign*(w/2+.065)+n*.450+[0,yy,0],[.125,.006,.003],basis=b)
  for yy,ww,hh,dep in [(-h/2-.055,w+.36,.13,.35),(-h/2-.144,w+.26,.045,.27),(-h/2-.178,w+.21,.035,.20),(h/2+.055,w+.29,.13,.20),(h/2+.139,w+.33,.037,.24)]:
   k.box(ST,o+n*.385+[0,yy,0],[ww,hh,dep],basis=b)
  # A shallow drip groove on the sill underside and dark hinge pins.
  k.box(IR,o+n*.539+[0,-h/2-.12,0],[w+.20,.008,.008],basis=b)
  for sign in[-1,1]:
   for yy in[-h*.30,h*.30]:k.box(IR,o+u*sign*(w*.5-.08)+n*.26+[0,yy,0],[.021,.10,.018],basis=b)
 OPENINGS.append({'type':'fenster','position_xyz':[round(float(t),3)for t in o],'breite_m':w,'hoehe_m':h,'lage':'Rekonstruktion nach Plan und Fotografien','teilung':'Doppelfenster mit Steinpfosten' if w>1.3 else 'Einzelfenster mit Sprossen'})


def mould(k,a,u,n,L,y,stone=ST):
 b=np.column_stack([u,[0,1,0],n])
 for yy,hh,depth,off in[(-.075,.045,.080,.400),(-.030,.038,.12,.410),(.020,.065,.19,.425),(.073,.035,.24,.425)]:
  k.box(stone,a+u*L/2+n*off+[0,y+yy,0],[L,hh,depth],basis=b)

def wall(k,p0,p1,h=EAVE,thick=.68,holes=(),mat=P,base=0,win=True):
 a=pt(p0);b=pt(p1);u=unit(b-a);n=np.array([u[2],0,-u[0]]);L=np.linalg.norm(b-a);bs=np.column_stack([u,[0,1,0],n])
 xs=sorted(set([0,L]+[max(0,min(L,x))for q in holes for x in[q[0]-q[2]/2,q[0]+q[2]/2]]))
 ys=sorted(set([base,h]+[max(base,min(h,y))for q in holes for y in[q[1]-q[3]/2,q[1]+q[3]/2]]))
 for x0,x1 in zip(xs,xs[1:]):
  for y0,y1 in zip(ys,ys[1:]):
   if x1-x0<.001 or y1-y0<.001:continue
   x=(x0+x1)/2;y=(y0+y1)/2
   if any(abs(x-q[0])<q[2]/2-.001 and abs(y-q[1])<q[3]/2-.001 for q in holes):continue
   if k==EXT and mat==P:
    # Front and reverse planes are continuous across adjacent bays. Only return
    # faces exposed in an opening or on the outline are constructed.
    def blank(xx,yy):
     return xx<0 or xx>L or yy<base or yy>h or any(abs(xx-q[0])<q[2]*.5 and abs(yy-q[1])<q[3]*.5 for q in holes)
    def at(xx,yy,sign):return a+u*xx+n*sign*thick*.5+[0,yy,0]
    for sign in [1,-1]:
     v=[at(xx,yy,sign)for xx,yy in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]]
     if sign==1:v=v[::-1]
     k.face(P,v,uv=[(float((p-a)@u)/10,(1-p[1]/14.15) if y1<=14.15 else (.573-(p[1]-14.15)/25.5))for p in v])
    for xx,yy,i,j in [(x0-.0001,y,3,0),(x1+.0001,y,1,2),(x,y0-.0001,0,1),(x,y1+.0001,2,3)]:
     if blank(xx,yy):
      c1,c2=[[(x0,y0),(x1,y0),(x1,y1),(x0,y1)][q] for q in [i,j]]
      k.face(P,[at(*c1,1),at(*c2,1),at(*c2,-1),at(*c1,-1)])
   else:k.box(mat,a+u*x+[0,y,0],[x1-x0,y1-y0,thick],c=random.uniform(.965,1),basis=bs)
 for q in holes:
  if len(q)<5 or q[4]=='w':
   if win:window(k,a,u,n,*q[:4])
 return a,u,n,L

def wallrow(k,p0,p1,ts,door=None,h=EAVE):
 L=np.linalg.norm(pt(p1)-pt(p0));hs=[]
 for floor in range(4 if h>17 else 3):
  for t in ts:
   if h>17 and p0 in [SMALL_A[3],SMALL_B[3]] and floor<2:
    if floor==0 and p0==SMALL_B[3]:continue
    hs.append((L*.60 if p0==SMALL_B[3] else t*L,2.17+floor*3.48,.97,1.88,'w'))
   else:hs.append((t*L,(LEVELS[floor]if floor<3 else 14.15)+1.65,1.76 if h>17 else 2.,1.76 if h>17 else 2.12,'w'))
 if door:
  t,w,y,height=door;hs=[q for q in hs if not(q[1]<4.8 and abs(q[0]-t*L)<w*.6+1)]
  hs.append((t*L,y+height/2,w,height,'d'))
 a,u,n,L=wall(k,p0,p1,h,holes=hs)
 # Inset base and continuous shallow Renaissance string courses.
 bs=np.column_stack([u,[0,1,0],n])
 # Photography shows the upper band rising above the two flanking consoles.
 for y in ([.64,5.08,9.43,13.97] if h<17 else [.64,5.08,9.43,13.97,17.55]):
  spans=[(0,L,y)]
  if door and y<1:
   x=door[0]*L;spans=[(0,x-door[1]/2,y),(x+door[1]/2,L,y)]
  if h>17 and p0 in [SMALL_A[3],SMALL_B[3]] and y==5.08:spans=[]
  if p0==CLASS[3] and p1==CLASS[0] and y==9.43:
   spans=[];last=0
   for mid in [L*.318,L*.615]:
    spans.extend([(last,mid-.60,y),(mid-.60,mid+.60,y+.81)])
    for side in (-1,1):
     k.box(ST,a+u*(mid+side*.60)+n*.383+[0,y+.405,0],[.13,.91,.16],basis=bs)
    last=mid+.60
   spans.append((last,L,y))
  for lo,hi,yy in spans:
   if hi<=lo:continue
   if y<1:
    k.box(BASE,a+u*(lo+hi)/2+n*.036+[0,.31,0],[hi-lo,.62,.76],basis=bs)
    k.box(ST,a+u*(lo+hi)/2+n*.353+[0,.68,0],[hi-lo,.084,.205],basis=bs)
   else:
    k.box(ST,a+u*(lo+hi)/2+n*.345+[0,yy,0],[hi-lo,.14,.12],basis=bs)
    mould(DETAIL,a+u*lo,u,n,hi-lo,yy)

 return a,u,n,L

LIB=[(374,468),(507,446),(544,668),(404,690)]
TOWER=[(450,690),(545,672),(559,775),(465,795)]
ANN=[(358,704),(450,688),(465,795),(374,815)]
CROSS=[(545,668),(838,620),(840,729),(559,776)]
CLASS=[(713,752),(840,731),(839,1063),(712,1063)]
SMALL_A=[(663,775),(714,766),(715,817),(665,824)]
SMALL_B=[(663,1012),(714,1012),(714,1063),(663,1063)]

# Exterior source-derived masses. Shared junctions have walk-through openings.
wallrow(EXT,LIB[0],LIB[1],[.25,.72])
wallrow(EXT,LIB[1],LIB[2],[.13,.35,.59,.83])
wallrow(EXT,LIB[3],LIB[0],[.12,.32,.52,.73,.92])
wallrow(EXT,ANN[0],ANN[1],[.47]);wallrow(EXT,ANN[3],ANN[0],[.23,.73]);wallrow(EXT,ANN[2],ANN[3],[.5])
wallrow(EXT,CROSS[0],CROSS[1],[.09,.22,.35,.48,.61,.74,.87])
crossfront=wallrow(EXT,CROSS[2],CROSS[3],[.54,.71,.89],door=(.89,1.53,LEVELS[0],2.65))
wallrow(EXT,CROSS[1],CROSS[2],[],door=(.72,1.14,LEVELS[0],2.50))
wallrow(EXT,CLASS[1],CLASS[2],[.08,.20,.32,.44,.56,.68,.80,.92])
wallrow(EXT,CLASS[2],CLASS[3],[.28,.72])
# Courtyard facade, four paired windows per storey, central historical portal.
front=wallrow(EXT,CLASS[3],CLASS[0],[.251,.383,.548,.68],door=(.466,1.69,LEVELS[0],2.75))

# Clock face generated as an exact, small technical dial, without external imagery.
from PIL import ImageFont
clock=Image.new('RGB',(512,512),'#3b3e39');cd=ImageDraw.Draw(clock)
cd.ellipse((9,9,503,503),outline='#a69764',width=7);cd.ellipse((30,30,482,482),outline='#aa9e76',width=2)
font=ImageFont.truetype('DejaVuSerif.ttf',40)
for j,lab in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
 angle=j*math.tau/12;x=256+190*math.sin(angle);y=256-190*math.cos(angle);box=cd.textbbox((0,0),lab,font=font);cd.text((x-(box[2]-box[0])/2,y-25),lab,font=font,fill='#c4b789')
clock.save(TEX/'uhr.jpg',quality=95)
CLOCK=len(MATS);MATS.append(('TH_Zifferblatt','uhr',1,.70,.1))
# Exporter accepts an ordinary flat neutral normal alongside the clock's colour map.
Image.new('RGB',(8,8),(128,128,255)).save(TEX/'uhr_normal.jpg',quality=95)
def clockface(k,o,u,n):
 for j in range(64):
  aa=j*math.tau/64;bb=(j+1)*math.tau/64
  p=o+u*1.08*math.sin(aa)+[0,1.08*math.cos(aa),0];q=o+u*1.08*math.sin(bb)+[0,1.08*math.cos(bb),0]
  k.face(CLOCK,[o,p,q],uv=[(.5,.5),(.5+.5*math.sin(aa),.5-.5*math.cos(aa)),(.5+.5*math.sin(bb),.5-.5*math.cos(bb))])
  for rr,th in[(1.16,.045),(1.24,.064)]:k.rod(ST,o+u*rr*math.sin(aa)+[0,rr*math.cos(aa),0],o+u*rr*math.sin(bb)+[0,rr*math.cos(bb),0],th,k=6)
 k.rod(BR,o+n*.07,o+n*.07+u*.58+[0,.25,0],.028,k=6);k.rod(BR,o+n*.08,o+n*.08+u*.02+[0,.84,0],.024,k=6)

# Main tower has additional storeys above the school; source photo controls proportions.
for edge in range(4):
 p0,p1=TOWER[edge],TOWER[(edge+1)%4];L=np.linalg.norm(pt(p1)-pt(p0));holes=[]
 for y in [2.4,6.85,11.35,15.75,19.65,23.5]:
  for t in ([.286,.705] if y==23.5 else [.378,.68] if edge==2 else [.33,.67]):
   holes.append((L*t,y,1.46 if y!=11.35 else 1.55,3.01 if y==11.35 else 1.34,'w'))
 if edge==2:
  holes=[q for q in holes if q[1]!=2.4];holes.extend([(L*.50,2.32,1.70,2.84,'d'),(L*.82,2.51,1.48,2.06,'w')])
 if edge in[0,1,3]:
  # Rooms and corridors enter the tower via true openings in the shared walls.
  for y in LEVELS:
   holes=[q for q in holes if abs(q[1]-(y+1.65))>1.0 or abs(q[0]-L*.5)>1.65]
   holes.append((L*.5,y+1.34,2.1,2.68,'d'))
 a,u,n,L=wall(EXT,p0,p1,26.65,holes=holes)
 bs=np.column_stack([u,[0,1,0],n])
 for y in [5.1,9.5,14.05,18.3,22.0,26.2,26.5]:EXT.box(ST,a+u*L/2+[0,y,0],[L+.12,.13 if y<26 else .22,.85],basis=bs)
 if edge in[1,2]:
  o=a+u*(L/2)+n*.44+[0,23.55,0]
  clockface(DETAIL,o+n*.080,u,n)
  for sign in (-1,1):
   for j in range(3):
    cy=o+n*.083+Y*(.8-j*.80)+u*sign*(1.12-.14*abs(j-1))
    scroll(DETAIL,ST,cy,u,n,.25,sign,.8)
  for j in range(12):
   t=math.pi*2*j/12.
   DETAIL.orb(BR,o+n*.11+(u*math.sin(t)+Y*math.cos(t))*1.205,.044,k=7,l=4)
 for origin,direction in [(a,u),(a+u*L,-u)]:cornerstones(DETAIL,origin,direction,n,26.35)
 for y in [5.1,9.5,14.05,18.3,22.0,26.39]:mould(DETAIL,a,u,n,L,y)
 profile(DETAIL,ST,a+u*L*.5,u,n,L+.5,26.58)
 for j in range(17):
  DETAIL.box(ST,a+u*((j+.5)/17*L)+n*.421+Y*26.11,[.17,.23,.197],basis=bs)
# Low curved slate cover and small central roof light on the annex.
for j,(hh,fac) in enumerate([(14.14,1.10),(14.37,1.025),(14.85,.89),(15.52,.796),(16.13,.77),(16.28,.78),(17.65,.18)]):
 center=np.mean([pt(c)for c in ANN],0)
 ring=[center+fac*(pt(c)-center)+Y*hh for c in ANN]
 if j==0:ROOF.face(SL,ring)
 if j>0:
  for i in range(4):ROOF.face(SL,[ring[i],ring[(i+1)%4],previous[(i+1)%4],previous[i]])
 if j in [1,5]:line(ROOF,IR,ring+[ring[0]],.069)
 previous=ring
ROOF.face(SL,ring[::-1])
for corner in TOWER:
 o=lerp(pt(corner),pt((506,736)),.09)+Y*26.62
 ROOF.rod(SL,o,o+Y*.23,.66,k=8,r2=.65);ROOF.rod(SL,o+Y*.23,o+Y*.63,.65,k=8,r2=.21)
 ROOF.rod(IR,o+Y*.56,o+Y*1.72,.035,k=6);ROOF.orb(BR,o+Y*1.46,.092,k=7,l=5)


def hipped(k,poly,eave,top,mat=RF):
 q=[pt(p,eave)for p in poly];center=np.mean(q,0)
 if k==ROOF:
  def off(i):
   return unit(np.cross(Y,q[(i+1)%4]-q[i]))
  q=[p+.54*(off(i-1)+off(i))/(1+off(i-1)@off(i)) for i,p in enumerate(q)]
  k.face(ST,q)
  for j,v in enumerate(q):
   w=q[(j+1)%4];t=unit(w-v);d=np.cross(Y,t)
   k.box(ST,(v+w)/2-.078*d-.054*Y,[np.linalg.norm(w-v)+.048,.14,.204],basis=basis(t,d))
   k.rod(SL,v-.09*Y,w-.09*Y,.041,k=7)
 center[1]=top
 # Elongated hipped roof, with ridge following the long axis.
 e0=np.linalg.norm(q[1]-q[0]);e1=np.linalg.norm(q[2]-q[1]);axis=unit(q[2]-q[1]) if e1>e0 else unit(q[1]-q[0]);length=max(e0,e1)-min(e0,e1)
 r0=center-axis*length/2;r1=center+axis*length/2
 if e1>e0:
  k.face(mat,[r0,q[1],q[0]]);k.face(mat,[r0,r1,q[2],q[1]]);k.face(mat,[r1,q[3],q[2]]);k.face(mat,[r1,r0,q[0],q[3]])
 else:
  k.face(mat,[r0,r1,q[1],q[0]]);k.face(mat,[r1,q[2],q[1]]);k.face(mat,[r1,r0,q[3],q[2]]);k.face(mat,[r0,q[0],q[3]])
 for j,p in enumerate(q):
  topedge=(r0 if j in ([0,1] if e1>e0 else [0,3]) else r1)
  k.rod(mat,p,topedge,.084,k=9)
 k.rod(mat,r0+[0,.03,0],r1+[0,.03,0],.10,k=8)

for poly,hi in[(LIB,20.2),(CROSS,20.1),(CLASS,20.35)]:hipped(ROOF,poly,EAVE,hi)

def cap(k,center,width,base,height):
 o=pt(center);rings=30;segments=40
 # Rounded square hips. The historical roof is curved, rather than a six-plane pyramid.
 knots=[(0,1.05),(.045,1.01),(.12,.87),(.28,.64),(.48,.43),(.68,.30),(.84,.20),(.94,.11),(1,.015)]
 if width>8:knots=[(0,1.04),(.08,1.0),(.35,.91),(.57,.81),(.735,.67),(.85,.46),(1,.19)]
 elif width<4:knots=[(0,1.04),(.12,1),(.4,.83),(.62,.67),(.78,.45),(.9,.17),(1,.045)]
 else:knots=[(0,1.03),(.055,.86),(.14,.68),(.29,.47),(.48,.35),(.55,.33),(.59,.35),(.615,.275),(.72,.18),(.86,.074),(1,.026)]
 def radius(t):
  for i in range(len(knots)-1):
   a,ra=knots[i];bb,rb=knots[i+1]
   if a<=t<=bb:
    q=(t-a)/(bb-a);dt=bb-a
    m0=(rb-knots[i-1][1])/(bb-knots[i-1][0]) if i else (rb-ra)/dt
    m1=(knots[i+2][1]-ra)/(knots[i+2][0]-a) if i+2<len(knots) else (rb-ra)/dt
    return (2*q**3-3*q*q+1)*ra+(q**3-2*q*q+q)*dt*m0+(-2*q**3+3*q*q)*rb+(q**3-q*q)*dt*m1
  return knots[-1][1]
 def corner(a):
  co=math.cos(a);si=math.sin(a);power=.29
  x,z=math.copysign(abs(co)**power,co),math.copysign(abs(si)**power,si)
  return np.array([.985*x+.15*z,0,-.17*x+1.06*z]) if width>8 else np.array([x,0,z])
 for j in range(rings):
  t0=j/rings;t1=(j+1)/rings;r0=width*radius(t0)/2;r1=width*radius(t1)/2
  for i in range(segments):
   a=i*math.tau/segments;bb=(i+1)*math.tau/segments
   aa=o+corner(a)*r0+[0,base+t0*height,0];ab=o+corner(bb)*r0+[0,base+t0*height,0]
   ba=o+corner(a)*r1+[0,base+t1*height,0];bc=o+corner(bb)*r1+[0,base+t1*height,0]
   k.face(SL,[ba,bc,ab,aa],uv=[(i/segments*width*4/2.4,t1*height/2.4),((i+1)/segments*width*4/2.4,t1*height/2.4),((i+1)/segments*width*4/2.4,t0*height/2.4),(i/segments*width*4/2.4,t0*height/2.4)])
 k.face(SL,[o+corner(i*math.tau/segments)*width*radius(1)/2+Y*(base+height) for i in reversed(range(segments))])
 # Closed slate soffit beneath the overhanging skirt.
 k.face(SL,[o+corner(i*math.tau/segments)*width*radius(0)/2+[0,base,0] for i in range(segments)])
 # Fine metal hip strips and rolled bottom edge.
 for a in[math.pi/4+i*math.pi/2 for i in range(4)]:
  for j in range(20):
   t0=j/20;t1=(j+1)/20
   p=o+corner(a)*(width*radius(t0)/2+.023)+[0,base+t0*height+.016,0];q=o+corner(a)*(width*radius(t1)/2+.023)+[0,base+t1*height+.016,0]
   k.rod(IR,p,q,.018,k=5)
 for i in range(segments):
  a=i*math.tau/segments;bb=(i+1)*math.tau/segments
  k.rod(IR,o+corner(a)*width*radius(0)/2+[0,base+.005,0],o+corner(bb)*width*radius(0)/2+[0,base+.005,0],.035,k=5)
 k.rod(IR,o+[0,base+height-.08,0],o+[0,base+height+.75,0],.029,k=8)

cap(ROOF,(506,736),10.75,26.68,5.6)
o=pt((506,736));lantern_r=1.56
for i in range(8):
 a=i*math.tau/8;bb=(i+1)*math.tau/8
 p=o+[lantern_r*math.cos(a),31.75,lantern_r*math.sin(a)];q=o+[lantern_r*math.cos(bb),31.75,lantern_r*math.sin(bb)]
 ROOF.rod(WD,p,p+[0,2.55,0],.092,k=8)
 u=unit(q-p);normal=np.array([u[2],0,-u[0]]);bas=np.column_stack([u,[0,1,0],normal]);mid=(p+q)/2;length=np.linalg.norm(q-p)
 # Closed plinth, dark bell opening and actual louvres replace the empty cage.
 ROOF.box(SL,mid+[0,.30,0],[length,.60,.12],basis=bas)
 ROOF.box(IR,mid-normal*.09+[0,1.48,0],[length-.14,1.65,.065],basis=bas)
 for j in range(9):ROOF.box(WD,mid+[0,.81+j*.152,0],[length-.16,.062,.17],basis=bas)
 for yy in[.60,2.35]:ROOF.box(WD,mid+[0,yy,0],[length+.12,.105,.15],basis=bas)
 for h in[31.9,34.2]:ROOF.rod(SL,o+[lantern_r*math.cos(a),h,lantern_r*math.sin(a)],o+[lantern_r*math.cos(bb),h,lantern_r*math.sin(bb)],.12,k=8)
cap(ROOF,(506,736),3.7,34.25,3.8)
ROOF.rod(BR,o+[0,38.5,0],o+[0,39.3,0],.030,k=8)
for j in range(8):
 a=j*math.tau/8;ROOF.rod(BR,o+[.10*math.sin(a),38.99+.10*math.cos(a),0],o+[.38*math.sin(a),38.99+.38*math.cos(a),0],.017,k=5)

sideentries=[]
for poly in[SMALL_A,SMALL_B]:
 for e in[0,2,3]:
  inward=(e==2 and poly==SMALL_A) or (e==0 and poly==SMALL_B)
  pos=.42 if poly==SMALL_A else .55
  if inward:sideentries.append(edge_at(poly[e],poly[(e+1)%4],pos))
  wallrow(EXT,poly[e],poly[(e+1)%4],[.5],door=(pos,1.23,.9,2.38) if inward else None,h=17.6)
 center=np.mean(poly,axis=0);cap(ROOF,center,6.42,17.65,5.7)
 o=pt(center)
 ROOF.orb(BR,o+Y*23.42,.156,stretch=(1,1.54,1))
 ROOF.rod(IR,o+Y*23.63,o+Y*24.12,.071,k=8,r2=.008)
 # Seams and the square vent beneath the cap.
 for j in range(4):
  a=j*math.tau/4;d=np.array([math.cos(a),0,math.sin(a)]);u=np.array([-d[2],0,d[0]])
  b=basis(u,d);c=o+d*1.14+Y*20.17
  ROOF.box(IRON,c,[.54,.60,.09],basis=b)
  for ii in range(5):ROOF.box(SL,c+d*.047+Y*(ii*.092-.184),[.47,.044,.055],basis=b)
  ROOF.box(SL,c+Y*.33,[.70,.09,.45],basis=b)
  ROOF.box(SL,o+d*1.058+Y*21.02,[2.09,.079,.263],basis=b)


def gable(k,a,u,n,width,base,height):
 # Curved contour and scrolls derived from the 1912 courtyard photograph.
 left=[(-.5,0),(-.5,.335),(-.439,.36),(-.395,.412),(-.355,.444),(-.306,.455),(-.26,.452),(-.219,.485),(-.203,.55),(-.249,.565),(-.249,.596),(-.22,.599),(-.22,.656),(-.18,.656),(-.15,.682),(-.111,.704),(-.083,.752),(-.078,.796),(-.102,.813),(-.102,.84),(0,.84)]
 # A simple ear clip avoids the invalid triangle fan of a concave silhouette.
 points=left+[(-x,y)for x,y in reversed(left[:-1])]
 def triang(poly):
  area=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1]for i in range(len(poly)))
  order=list(range(len(poly))) if area>0 else list(reversed(range(len(poly))));out=[]
  def cross(a,b,c):return(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
  while len(order)>3:
   found=False
   for j in range(len(order)):
    i0,i1,i2=order[j-1],order[j],order[(j+1)%len(order)];aa,bb,cc=[poly[t]for t in[i0,i1,i2]]
    if cross(aa,bb,cc)<=1e-10:continue
    if any(cross(aa,bb,poly[q])>=-1e-10 and cross(bb,cc,poly[q])>=-1e-10 and cross(cc,aa,poly[q])>=-1e-10 for q in order if q not in[i0,i1,i2]):continue
    out.append([i0,i1,i2]);order.pop(j);found=True;break
   if not found:break
  if len(order)==3:out.append(order)
  return out
 front=[a+u*x*width+[0,base+y*height,0]+n*.41 for x,y in points];back=[p-n*.42 for p in front]
 for ids in triang(points):
  k.face(P,[front[q]for q in reversed(ids)],uv=[(.45+points[q][0]*.63,.65-points[q][1]*.476)for q in reversed(ids)]);k.face(P,[back[q]for q in ids],uv=[(.45+points[q][0]*.63,.65-points[q][1]*.476)for q in ids])
 for i in range(len(front)):
  j=(i+1)%len(front);k.face(ST,[back[i],back[j],front[j],front[i]])
  for offset,r in[(.05,.062),(.13,.027)]:k.rod(ST,front[i]+n*offset,front[j]+n*offset,r,k=8)
 # Recessed attic window, strong horizontal cornice and circular upper aperture.
 k.box(IR,a+n*.429+[0,base+1.15,0],[1.84,1.75,.026],basis=np.column_stack([u,[0,1,0],n]))
 window(k,a+n*.328,u,n,0,base+1.15,1.80,1.64)
 for yy,ww in[(base+.05,width+.20),(base+2.35,width+.10)]:
  k.box(ST,a+n*.45+[0,yy,0],[ww,.14,.35],basis=np.column_stack([u,[0,1,0],n]))
 center=a+n*.475+[0,base+height*.56,0]
 k.rod(IR,center-n*.025,center+n*.012,.30,k=32)
 for j in range(32):
  aa=j*math.tau/32;bb=(j+1)*math.tau/32
  k.rod(ST,center+u*.36*math.sin(aa)+[0,.36*math.cos(aa),0],center+u*.36*math.sin(bb)+[0,.36*math.cos(bb),0],.062,k=6)
 for sign in[-1,1]:
  for j in range(22):
   t=j/21*math.tau*1.1;tt=(j+1)/21*math.tau*1.1;r=.42*(1-j/26);rr=.42*(1-(j+1)/26)
   p=a+u*sign*(width*.336+r*math.cos(t))+[0,base+height*.408+r*math.sin(t),0]+n*.54
   q=a+u*sign*(width*.336+rr*math.cos(tt))+[0,base+height*.408+rr*math.sin(tt),0]+n*.54
   k.rod(ST,p,q,.052,k=6)
 for sign in (-1,1):
  xx=sign*width*.216
  k.rod(ST,a+u*xx+n*.486+Y*(base+height*.60),a+u*xx+n*.486+Y*(base+height*.73),.093,k=9,r2=.042)
  k.orb(ST,a+u*xx+n*.486+Y*(base+height*.725),.087,k=8,l=4)
 for t,ww in [(.57,.53),(.645,.475),(.827,.25)]:
  if t!=.57:k.box(ST,a+n*.492+Y*(base+height*t),[width*ww,.095,.23],basis=basis(u,n))
 # The projecting gable has closed cheeks and a continuous saddle intersecting the main hip.
 bs=basis(u,n)
 half=width*.5-.035
 def g(x,y,d):return a+u*x+n*d+Y*(base+y)
 def oriented(k,m,points,normal):
  if np.dot(np.cross(points[1]-points[0],points[2]-points[0]),normal)<0:points=points[::-1]
  k.face(m,points)
 front_d=.105;rear_d=-6.66;span=front_d-rear_d
 for sign in (-1,1):
  x=sign*half
  k.box(P,g(x-.122*sign,1.116,front_d-span/2),[.25,2.38,span],basis=bs)
  for dy,w0,dz,mat in [(2.17,.146,.114,ST),(2.295,.249,.108,SL),(.026,.135,.119,ST)]:
   k.box(mat,g(x,dy,front_d-span/2),[w0,dz,span],basis=bs)
  aa=g(x+sign*.145,2.337,.045);bb=g(0,4.59,.045)
  v=[aa,bb,bb-span*n,aa-span*n]
  oriented(k,RF,v,Y);oriented(k,SL,[p-.09*Y for p in v],-Y)
  oriented(k,SL,[aa,aa-span*n,aa-span*n-.09*Y,aa-.09*Y],u*sign)
  k.rod(SL,aa,aa-span*n,.073,k=8)
  k.rod(ST,aa,bb,.078,k=8)
  for dist in [.077,.51,1.08,1.66,2.24,2.84]:
   k.box(ST,g(x-.02*sign,2.059,-dist),[.134,.164,.124],basis=bs)
  k.box(ST,g(x-.038*sign,1.12,-.06),[.113,2.29,.214],basis=bs)
 for d,normal in [(front_d,n),(rear_d,-n)]:
  oriented(k,P,[g(-half,-.018,d),g(half,-.018,d),g(half,2.32,d),g(0,4.565,d),g(-half,2.32,d)],normal)
 oriented(k,ST,[g(-half,-.023,front_d),g(half,-.023,front_d),g(half,-.023,rear_d),g(-half,-.023,rear_d)],-Y)
 k.rod(RF,g(0,4.59,.023),g(0,4.59,rear_d),.10,k=10)

 # Crown and base seen against the skyline in the frontal photograph.
 for yy,ww,hh in [(base+height*.836,.745,.133),(base+height*.85,.605,.085)]:
  k.box(ST,a+n*.465+Y*yy,[ww,hh,.379],basis=bs)
 for j in range(13):
  aa=j*math.tau/13;c0=a+n*.478+Y*(base+height*.90)
  d=(u*math.sin(aa)+Y*math.cos(aa))
  k.rod(ST,c0+d*.253,c0+d*(.519 if j%2==0 else .44),.024,k=6,r2=.011)
  k.orb(ST,c0+d*(.519 if j%2==0 else .44),.033,k=6,l=3)

 c=a+n*.47+[0,base+height*.90,0]
 for j in range(24):
  aa=j*math.tau/24;bb=(j+1)*math.tau/24
  k.rod(ST,c+u*.29*math.sin(aa)+[0,.25*math.cos(aa),0],c+u*.29*math.sin(bb)+[0,.25*math.cos(bb),0],.037,k=5)
 for xx in[-.24,0,.24]:k.rod(ST,c+u*xx+[0,.15,0],c+u*(xx*.7)+[0,.47,0],.033,k=6)

for a,b in[(CLASS[3],CLASS[0]),(CLASS[2],CLASS[3])]:
 q=pt(a);v=unit(pt(b)-q);n=np.array([v[2],0,-v[0]]);mid=q+(pt(b)-q)*(.466 if a==CLASS[3] else .50);gable(ROOF,mid,v,n,5.40 if a==CLASS[3] else 6.10,EAVE,7.0)



def statue(k,pos,u,n,height=1.65,variant=0,ma=SC,bracket=True):
 bishop=variant==11;mad=variant==12;fine=bishop or mad
 k=PARTS['stifter'] if bishop else MARY if mad else PARTS['figuren_turm'] if variant>=7 else PARTS['figuren_mitte'] if variant>=4 else ART
 sc=height/(1.82 if fine else 1.65);b=basis(u,n)
 def at(x,y,z=0):return pos+sc*(u*x+Y*y+n*z)
 def ball(x,y,z,sx,sy,sz,m=ma,q=8,v=5):
  k.orb(m,at(x,y,z),sc,stretch=(sz,sy,sx),k=q,l=v)
 def panel(x,y,z,w,h,d,m=ma):
  k.box(m,at(x,y,z),sc*np.array([w,h,d]),basis=b)
 def tube(points,r,m=ma,sides=6):
  path=[at(*p) for p in points];last=None;radii=r if isinstance(r,list) else [r]*len(path)
  for i,p in enumerate(path):
   axis=unit(path[min(i+1,len(path)-1)]-path[max(i-1,0)])
   t=n if abs(n@axis)<.89 else u
   if i>0:t=old
   v=unit(np.cross(axis,t));w=np.cross(axis,v);old=-w
   ring=[p+radii[i]*sc*(math.cos(a*math.tau/sides)*v+math.sin(a*math.tau/sides)*w)for a in range(sides)]
   if last is None:k.face(m,ring[::-1])
   else:
    for j in range(sides):k.face(m,[last[j-1],last[j],ring[j],ring[j-1]])
   last=ring
  k.face(m,last)
 def lathe(rows,count,fn,m=ma):
  prev=None
  for r in rows:
   ring=[at(*fn(j*math.tau/count,r)) for j in range(count)]
   if prev is None:k.face(m,ring)
   else:
    for j in range(count):k.face(m,[ring[j-1],ring[j],prev[j],prev[j-1]])
   prev=ring
  k.face(m,prev[::-1])
 if bracket:
  for elev,width,ht,dp in [(-.042,.638,.085,.59),(-.116,.56,.064,.50),(-.179,.483,.06,.465),(-.255,.36,.103,.38),(-.349,.27,.112,.35)]:
   panel(0,elev,-.034,width,ht,dp,ST)
  k.rod(ST,at(0,-.52,-.088),at(0,-.193,-.088),.042*sc,k=10,r2=.216*sc)
  for side in (-1,1):
   tube([(side*.018,-.426,.01),(side*.106,-.284,.097),(side*.196,-.172,.142),(side*.147,-.151,.159)], [.024,.041,.046,.023],ST)
  ball(0,-.449,.035,.065,.09,.054,ST)
 if bishop:
  panel(0,-.052,-.049,.77,.13,.61,CARVE);panel(0,.002,-.033,.69,.067,.55,ST)
 if mad:
  k.rod(BRONZE,at(0,-.02),at(0,.058),.32*sc,k=28,r2=.302*sc)
  k.rod(BRONZE,at(0,.047),at(0,.089),.29*sc,k=28,r2=.257*sc)
  for i in range(10):
   a=math.tau*i/10;ball(.246*math.sin(a),.089,.246*math.cos(a),.061,.059,.053,q=9)
 lean=.036*math.cos(variant*1.83) if not fine else (-.032 if mad else .008)
 sign=1 if variant%2 else -1
 turn=math.sin(variant*2.35)*.39 if not fine else -.19 if mad else .071
 # Multiple weighted folds, gathered around the supporting leg and about the waist.
 rows=[(.073,.243,.182),(.093,.248,.18),(.131,.246,.178),(.223,.237,.17),(.383,.222,.168),(.52,.202,.16),(.645,.202,.151),(.755,.191,.144),(.854,.176,.138),(.928,.153,.127),(.985,.157,.128),(1.082,.182,.148),(1.154,.213,.141),(1.215,.214,.123),(1.248,.174,.124),(1.288,.081,.082)]
 def robe(a,r):
  y,w,d=r;pleat=(.091*math.cos(a*9+1.93*y+.51*variant)+.04*math.sin(14*a-3*y)+.027*math.cos(5*a+2.35*y))*(1.36-.61*y)
  return [lean*y+.032*math.sin(y*3.3)*sign+w*math.sin(a)*(1+pleat),y+(.021*math.sin(4*a+variant)+.01*math.sin(7*a))/(1+18*(y-.073)**2),d*math.cos(a)*(1+pleat)+.016*math.sin(y*3)]
 lathe(rows,60 if fine else 34,robe)
 for i in [-1,1]:
  ball(i*.105,.064,.117+sign*i*.033,.071,.047,.124,q=10)
  # Long, swept edge of the cope, with raised piping on the border.
  edge=[(i*.109+lean,1.252,.096),(i*.168+lean,1.18,.117),(i*.139+lean,1.044,.138),(i*.082+lean,.914,.162),(i*.094+lean,.783,.167),(i*.128,.589,.161),(i*.17,.369,.143),(i*.196,.129,.135)]
  tube(edge,[.035,.051,.041,.035,.036,.044,.04,.031],ma,9)
  if fine:
   tube([(x-i*.023,y,z+.031)for x,y,z in edge],.011)
   for j in range(3,8):
    x,y,z=edge[j];ball(x,y,z+.034,.011,.016,.011,q=7,v=4)
   for a in [.36,.87,1.4,2.1,2.74]:
    tube([robe(i*a+(1-r[0])*.25,r) for r in rows[:11]], [.012,.014,.017,.021,.022,.021,.018,.014,.012,.01,.006],sides=7)
 # Sash and neck, overlapping cowl and scalloped collar.
 for level in ([.94,.97] if not bishop else [1.223,1.253]):
  tube([(lean+(.162 if not bishop else .15)*math.sin(t),level-(.028 if not bishop else .062)*math.cos(t),.145*math.cos(t))for t in np.linspace(-1.75,1.75,17)],.019)
 tube([(lean,1.219,0),(lean,1.341,.012),(lean,1.40,.008)],[.085,.071,.079],sides=12)
 if fine or variant%3==0:
  for dy in [0,.021]:
   tube([(lean+.105*math.sin(t),1.284+dy-.051*math.cos(t),.098*math.cos(t)+.018)for t in np.linspace(-math.pi,math.pi,19)],.016,sides=7)
 # Face in its own turned frame with nose, supraorbital ridges, eyelids, ears, lips and chin.
 def head(cx,cy,cz,scale=1,angle=0,beard=False,young=False,veil=False,detail=False):
  def pt0(x,y,z):return (cx+scale*(x*math.cos(angle)+z*math.sin(angle)),cy+scale*y,cz+scale*(z*math.cos(angle)-x*math.sin(angle)))
  def pearl(x,y,z,w,h,d,m=ma,q=7,v=4):
   ball(*pt0(x,y,z),w*scale,h*scale,d*scale,m,q,v)
  def trim(points,rad,m=ma,sides=5):tube([pt0(*p)for p in points],rad*scale,m,sides)
  face=[(-.148,.033,.039,.045),(-.132,.061,.064,.039),(-.104,.083,.086,.022),(-.073,.089,.097,.012),(-.038,.106,.102,.008),(-.012,.107,.099,.009),(.017,.106,.094,.009),(.039,.108,.107,.004),(.081,.109,.106,0),(.111,.099,.089,-.009),(.143,.064,.058,-.014),(.152,.028,.03,-.01)]
  lathe(face,24 if detail else 14,lambda a,r:pt0(math.sin(a)*r[1],r[0],math.cos(a)*r[2]+r[3]))
  lathe([(-.059,.014,.014,.116),(-.048,.022,.022,.122),(-.023,.014,.018,.117),(.035,.013,.012,.098)],10,lambda a,r:pt0(math.sin(a)*r[1],r[0],r[3]+math.cos(a)*r[2]))
  for i in [-1,1]:
   pearl(i*.109,-.026,.001,.017,.036,.018)
   pearl(i*.018,-.05,.116,.012,.011,.012)
   # Sculpted sockets and upper lid. The shadow falls in a shallow undercut.
   trim([(i*.011,.024,.107),(i*.037,.031,.104),(i*.061,.029,.092),(i*.08,.017,.075)],.010)
   trim([(i*.019,.004,.105),(i*.036,.009,.106),(i*.051,.008,.103),(i*.067,.003,.088)],.0059)
   pearl(i*.042,.0001,.097,.019,.009,.009,q=8)
   if detail:
    trim([(i*.022,-.003,.102),(i*.039,-.009,.105),(i*.061,-.006,.095)],.0046)
    pearl(i*.042,.001,.106,.0045,.0048,.0026,ma)
    trim([(i*.107,-.048,.012),(i*.116,-.014,.016),(i*.112,.003,.002)],.005)
    trim([(i*.013,-.012,.103),(i*.022,-.036,.11),(i*.017,-.048,.129)],.0053)
   if beard:
    trim([(i*.008,-.064,.115),(i*.026,-.067,.121),(i*.046,-.083,.113),(i*.058,-.108,.108)],.011)
  trim([(-.032,-.085,.105),(-.012,-.079,.115),(0,-.082,.115),(.012,-.079,.115),(.032,-.085,.105)],.0058)
  trim([(-.027,-.089,.107),(0,-.093,.113),(.027,-.089,.107)],.005)
  if beard:
   for j in range(-4,5):
    x=j*.018;rise=(j/4)**2
    trim([(x,-.11+.056*rise,.098-.026*rise),(x*.95,-.145+.035*rise,.101-.023*rise),(x*.68+.008,-.179+.025*rise,.083-.021*rise),(x*.56,-.207+.031*rise,.077-.008*rise)],.015)
  for j in range(11 if detail else 7):
   ang=1.05+(math.tau-2.1)*j/(10 if detail else 6)
   trim([(.091*math.sin(ang),.102,.089*math.cos(ang)),(.108*math.sin(ang+.06),.053,.109*math.cos(ang+.06)),(.106*math.sin(ang),-.027,.121*math.cos(ang)),(.094*math.sin(ang-.12),-.095 if not young else -.046,.084*math.cos(ang-.12))],.023 if not veil else .035)
  if veil:
   for i in [-1,1]:
    trim([(0,.14,.012),(.087*i,.117,.017),(.127*i,.06,-.003),(.14*i,-.09,-.017),(.188*i,-.222,-.03),(.194*i,-.338,-.062)],.045)
    trim([(.017*i,.122,.079),(.099*i,.074,.07),(.118*i,-.018,.044),(.139*i,-.142,.038),(.18*i,-.234,.053)],.017)
  elif not bishop:
   for j in range(-3,4):
    pearl(.027*j,.129-.006*j*j,.052,.034,.029,.043,q=7)
 head(lean,1.449,.013,1,turn,bishop or variant in (0,3,5,8,10),False,mad or variant in(2,6,9),fine)
 def crown(x,y,z,w,m=ma):
  for dy in [0,.027]:
   tube([(x+w*math.sin(a),y+dy,z+w*math.cos(a)) for a in np.linspace(0,math.tau,21)],w*.105,m)
  for j in range(8):
   a=j*math.tau/8
   tube([(x+w*math.sin(a),y+.025,z+w*math.cos(a)),(x+w*1.16*math.sin(a),y+.077,z+w*1.16*math.cos(a))],[.019,.009],m)
   ball(x+w*1.16*math.sin(a),y+.079,z+w*1.16*math.cos(a),.013,.014,.013,m,7,4)
 if bishop:
  # Raised bands and a distinctive two-faced mitre, turning with the head.
  lathe([(1.524,.117,.119),(1.572,.134,.119),(1.63,.151,.117),(1.683,.138,.101),(1.806,.009,.063)],24,lambda a,r:(lean+math.sin(a)*r[1],r[0],math.cos(a)*r[2]+.009))
  for y in [1.532,1.565]:
   tube([(lean+.126*math.sin(t),y,.124*math.cos(t)+.01)for t in np.linspace(0,math.tau,23)],.011)
  for i in [-1,1]:
   tube([(lean+i*.133,1.61,.064),(lean+i*.128,1.673,.061),(lean+i*.006,1.805,.067)],.009)
   tube([(lean+i*.014,1.56,.129),(lean+i*.014,1.674,.112),(lean+i*.005,1.798,.076)],.008)
   tube([(i*.144,1.218,.157),(i*.089,1.115,.181),(0,1.039,.176)],.007)
  panel(lean,1.646,.134,.099,.019,.017)
  panel(lean,1.647,.136,.019,.124,.017)
  panel(0,1.0,.187,.021,.119,.022);panel(0,1.015,.187,.086,.019,.019)
  # Crozier with tapering volute, knop and collar.
  tube([(-.312,.027,.194),(-.312,1.489,.194)],.014,sides=10)
  for y,wide in [(1.372,.021),(1.4,.032),(1.438,.023),(.083,.022)]:
   ball(-.312,y,.194,wide,wide*1.1,wide,q=12,v=6)
  curve=[(-.228-(.084-.008*t)*math.cos(t),1.466+(.123-.014*t)*math.sin(t),.194)for t in np.linspace(0,6.34,32)]
  tube(curve,.014,sides=8)
  ball(*curve[-1],.022,.023,.02)
 elif mad or variant in [1,5,8]:
  crown(lean,1.544,.013,.128)
  if mad:
   for a in [0,math.pi/2]:
    tube([(lean+.129*math.cos(t)*math.sin(a),1.584+.127*math.sin(t),.012+.129*math.cos(t)*math.cos(a))for t in np.linspace(0,math.pi,17)],.012)
   ball(lean,1.727,.012,.028,.027,.026)
   panel(lean,1.78,.013,.015,.089,.017);panel(lean,1.79,.013,.068,.018,.017)
 elif variant in (0,3,7):
  lathe([(1.536,.113,.112),(1.564,.138,.13),(1.596,.127,.121),(1.635,.045,.04)],15,lambda a,r:(lean+math.sin(a)*r[1],r[0],math.cos(a)*r[2]))

 # Separate shoulder, flared sleeve, cuff and grasp. The hands vary with the object carried.
 def hand(x,y,z,d=1,sz=1,vertical=False):
  ball(x,y,z,.045*sz,.056*sz,.037*sz,q=10 if fine else 7)
  for j in range(4):
   off=(j-1.5)*.017*sz
   if vertical:
    tube([(x+off,y+.021*sz,z+.019*sz),(x+off*.9,y+.053*sz,z+.01*sz),(x+off*.83,y+(.091-abs(j-1)*.008)*sz,z+.008*sz)],.0097*sz,sides=5)
   else:
    tube([(x+d*.018*sz,y+off,z+.018*sz),(x-d*.014*sz,y+off,z+.036*sz),(x-d*.041*sz,y+off-.004*sz,z+.024*sz)],.0103*sz,sides=5)
  tube([(x+d*.034*sz,y+.004*sz,z+.012*sz),(x+d*.012*sz,y+.043*sz,z+.031*sz),(x-d*.01*sz,y+.04*sz,z+.017*sz)],.014*sz,sides=6)
 book=variant in (0,2,4,7,9)
 for d in (-1,1):
  lift=False
  if bishop:
   target=(-.309,1.055,.202) if d<0 else (.111,1.078,.221)
   lift=d==1
  elif mad:target=(-.191,1.022,.215) if d<0 else (.288,.926,.194)
  elif book:target=(d*.118,1.011+.04*d*sign,.214)
  elif d==sign:target=(d*.18,1.143,.181);lift=True
  else:target=(d*.055,.845+.055*math.sin(variant),.198)
  x,y,z=target
  shoulder=(lean+d*.164,1.174,.014);elbow=(d*.225,.882+.036*math.cos(variant+d),.049)
  cuff=(.84*x+.16*elbow[0],y-.047,z-.039)
  tube([shoulder,(d*.212+lean,1.1,.035),elbow,(elbow[0],elbow[1]+.014,.101),cuff],[.082,.092,.093,.083,.052],sides=12)
  ball(*elbow,.085,.083,.081,q=9)
  tube([elbow,cuff,target],[.064,.061,.038],sides=10)
  tube([tuple(np.array(cuff)+t*(np.array(target)-cuff))for t in [-.11,.16]],[.071,.066],sides=10)
  for f in [-.04,.015,.057]:
   tube([(lean+d*(.174+f),1.182,.087),(d*(.225+f),1.074,.108),(elbow[0]+d*f,.904,.136),(x*.55+elbow[0]*.45,y*.54+.427,.188)],.012)
  hand(x,y,z,d,1,lift)
 if book:
  panel(0,1.04,.183,.22,.29,.068)
  for z in [.142,.225]:panel(0,1.04,z,.246,.312,.023)
  panel(.118,1.04,.182,.027,.297,.09)
  for y in [.939,1.149]:panel(0,y,.241,.205,.013,.012)
 elif mad:
  # Madonna with a clothed infant at her left side, a small orb and sceptre.
  head(-.214,1.333,.185,.695,.21,False,True,False,True)
  lathe([(.992,.114,.095),(1.04,.123,.105),(1.105,.074,.065),(1.185,.099,.071),(1.22,.056,.055),(1.26,.034,.038)],20,lambda a,r:(-.204+r[1]*math.sin(a),r[0],.184+r[2]*math.cos(a)))
  for d in (-1,1):
   tube([(-.2+d*.057,1.025,.211),(-.203+d*.059,.971,.26),(-.21+d*.075,.902,.273)],[.044,.039,.028],sides=9)
   ball(-.21+d*.076,.897,.286,.034,.034,.046)
   target=(-.082,1.20,.275) if d>0 else (-.338,1.245,.24)
   tube([(-.20+d*.067,1.181,.19),(-.203+d*.107,1.128,.223),target],[.043,.036,.023],sides=9)
   hand(*target,d,.61,d<0)
  ball(-.066,1.245,.263,.055,.055,.055,q=12,v=7)
  tube([(.249,.716,.171),(.39,1.452,.237)],.013,sides=10)
  for t,r in [(1.37,.029),(1.406,.019),(1.459,.042),(1.503,.019)]:
   ball(.39+.191*(t-1.452),t,.237,r,r*1.14,r)
  for d in [-1,1]:
   tube([(.39,1.438,.237),(.39+d*.053,1.492,.237),(.39+d*.031,1.525,.237)],.011)
  for j in range(4):
   tube([(-.207,.852-j*.057,.091),(-.108,.732-j*.06,.17),(.001,.69-j*.06,.193),(.128,.73-j*.046,.15),(.20,.87-j*.048,.07)],.019,sides=8)
 elif variant in [1,8]:
  ball(-sign*.052,.935,.191,.069,.069,.069,q=10,v=6)


def niche(k,o,u,n,w,h):
 c=o+Y*(h-w*.5)
 k.box(SOOT,o+Y*(h-w*.5)*.5,[w,h-w*.5,.047],basis=basis(u,n))
 for i in range(14):
  aa,ab=np.array([i,i+1])*math.pi/14
  k.face(SOOT,[c+n*.024,c+n*.024+(u*math.cos(ab)+Y*math.sin(ab))*w*.5,c+n*.024+(u*math.cos(aa)+Y*math.sin(aa))*w*.5])
 arch(k,ST,c+n*.038,u,n,w*.5,w*.5,.056)
 for side in (-1,1):
  k.box(ST,o+u*w*.5*side+n*.029+Y*(h-w*.5)*.5,[.104,h-w*.5,.088],basis=basis(u,n))
a,u,n,L=front
idx=0
for elev,ts in[(2.99,[.318,.615]),(7.43,[.318,.615]),(11.77,[.318,.466,.615])]:
 for t in ts:
  if elev==2.99:niche(ART,a+u*(L*t)+n*.372+Y*(elev-.03),u,n,.68,1.945)
  statue(ART,a+u*(L*t)+n*.625+Y*elev,u,n,1.73,idx);idx+=1
# The two towers carry two further figures apiece, on the inner front corners.
for poly,t in [(SMALL_A,.122),(SMALL_B,.884)]:
 a,u,n=edge_at(poly[3],poly[0],t)
 for elev in [7.56,11.67]:
  statue(ART,a+n*.625+Y*elev,u,n,1.67,idx);idx+=1


def door(k,o,u,n,w,h,y,open_angle=65):
 o=np.array(o);bs=np.column_stack([u,[0,1,0],n]);o[1]=y+h/2
 frame(k,o+n*.04,u,n,w+.13,h+.08,WD,.09,.19)
 # Leaf rotates about the left jamb, inward. Door state is described for the integrator.
 angle=math.radians(open_angle);v=u*math.cos(angle)-n*math.sin(angle);nn=n*math.cos(angle)+u*math.sin(angle);b=np.column_stack([v,[0,1,0],nn]);leaf=o-u*w/2+v*w/2-n*.13
 k.box(WD,leaf,[w-.045,h-.025,.075],basis=b)
 for dy in[-.63,.40]:frame(k,leaf+nn*.044+[0,dy,0],v,nn,w-.20,.84,WD,.050,.035)
 k.rod(BR,leaf+v*(w*.36)+nn*.11+[0,-.20,0],leaf+v*(w*.36-.15)+nn*.11+[0,-.20,0],.026,k=6)
 DOORS.append({'position_xyz':o.tolist(),'lichtmass_m':[w,h],'offen_grad':open_angle,'beleg':'Türlage nach Grundriss, Blatt und Beschläge Vorschlag'})

def entrance(o,u,n,w,h,kind):
 k=PORT; b=basis(u,n);ma=CARVE;foot=.90;R=w/2;spring=foot+h-.68
 def at(x,y,z=.50):return o+u*x+Y*y+n*z
 def box(m,x,y,z,width,height,depth):k.box(m,at(x,y,z),[width,height,depth],basis=b)
 def stone(x,y,z,width,height,depth):box(ma,x,y,z,width,height,depth)
 def surround(x,y,z,width,height,depth,m=ma,g=.04):
  frame(k,at(x,y,z),u,n,width,height,m,g,depth)
 def ledge(y,width,z=.58):
  for dh,dw,d,t in [(0,0,.37,.11),(.092,.082,.448,.069),(.163,.19,.508,.074)]:
   stone(0,y+dh,z,width+dw,t,d)
 # Thresholds join the external paving to the preserved school level.
 num=6 if kind=='turm' else 5
 for j in range(num):
  hh=.035+(.90-.035)*(num-j)/num;ww=w+(.98 if kind=='turm' else .58)+j*.134;z=.575+j*.284
  box(ST,0,hh*.5,z,ww,hh,.301);box(ST,0,hh-.026,z+.15,ww+.026,.064,.061)
  for sign in (-1,1):
   box(BASE,sign*(ww*.324),hh+.0009,z,.008,.003,.278)
 # Dark oak doors divided into fields. Main double leaves are kept in a
 # separate module, so a walk-through preview can hide them without masonry.
 m=PARTS['fluegel'] if kind=='haupt' else k
 for side in (-1,1):
  angle=0.
  v=u*math.cos(angle)+side*n*math.sin(angle);nn=n*math.cos(angle)-side*u*math.sin(angle)
  p=at(side*R,foot,.16)-v*side*R*.5
  def plank(mat,x,y,z,ww,hh,depth):m.box(mat,p+v*x+Y*y+nn*z,[ww,hh,depth],basis=basis(v,nn))
  plank(WOOD,0,h*.5,0,R-.009,h-.012,.084)
  for i in range(5):plank(SOOT,(i-2)*R/5,.5*h,.044,.006,h-.04,.006)
  for y,ht in [(h*.205,h*.27),(h*.571,h*.36),(h*.873,h*.17)]:
   for j,mat in enumerate([WOOD,SOOT,WD]):
    frame(m,p+nn*(.063+j*.012)+Y*y,v,nn,R-.104-j*.065,ht-j*.067,mat,[.051,.019,.032][j],.038)
   plank(WD,0,y,.051,R-.248,ht-.158,.03)
  for yh in [.158*h,.69*h]:
   plank(IRON,side*R*.29,yh,.117,R*.395,.054,.03)
   for xx in [.15,.34,.45]:m.orb(BR,p+v*side*xx*R+Y*yh+nn*.135,.016,k=6,l=4)
  handle=p-v*side*(R*.5-.124)+Y*1.042+nn*.114
  m.rod(IRON,handle,handle+nn*.04,.077,k=12)
  m.rod(BR,handle+nn*.04,handle+nn*.109,.029,k=8)
  arch(m,BR,handle+nn*.108-Y*.063,v,nn,.055,.073,.013,16,0,math.tau)
  plank(IRON,-side*(R*.5-.125),.802,.126,.055,.122,.025)
 DOORS.append({'position_xyz':at(0,foot+h*.5,0).tolist(),'lichtmass_m':[w,h],'offen_grad':[0,0],'beleg':'Portal '+kind+' nach Bild und Plan, Türblätter und Beschlag rekonstruiert'})
 for side in (-1,1):
  x=side*(R+.107)
  box(BASE,side*(R+.267),.463,.59,.614,.871,.616)
  stone(x,(spring+foot)/2,.461,.208,spring-foot,.43)
  stone(x,spring,.465,.30,.15,.515)
  for i in range(5):stone(x,foot+(i+.5)*(spring-foot)/5,.676,.213,(spring-foot)/5-.011,.055)
  xx=side*(R+.313)
  for yy,ww,hh in [(.999,.469,.223),(1.19,.385,.17),(1.321,.415,.086),(spring+.22,.405,.159),(spring+.377,.473,.109)]:
   stone(xx,yy,.53,ww,hh,.48)
  k.rod(ma,at(xx,1.35,.657),at(xx,spring+.154,.657),.161,k=14,r2=.131)
  for yy,rad in [(1.37,.19),(1.435,.166),(spring+.09,.15),(spring+.166,.18)]:
   k.rod(ma,at(xx,yy-.026,.657),at(xx,yy+.026,.657),rad,k=14)
  for j in range(-2,3):
   a=j*.52
   band(k,ma,at(xx+.159*math.sin(a),1.445,.658+.159*math.cos(a)),at(xx+.131*math.sin(a),spring+.071,.658+.131*math.cos(a)),.013)
  stone(xx,spring+.581,.476,.294,.468,.268)
 # Individually jointed masonry wedge blocks with two raised archivolts.
 for i in range(17):
  t0=(i+.02)*math.pi/17;t1=(i+.98)*math.pi/17
  def q(t,r,z):return at((R+r)*math.cos(t),spring+(.673+r)*math.sin(t),z)
  for j in range(2):
   z=[.301,.704 if i!=8 else .781][j]
   vv=[q(t0,0,z),q(t1,0,z),q(t1,.202,z),q(t0,.202,z)]
   k.face(ma,vv if j else vv[::-1])
   if j:
    for t in range(4):k.face(ma,[back[t],back[(t+1)%4],vv[(t+1)%4],vv[t]])
   else:back=vv
  # The spandrel behind the arch closes the rectangular opening.
  p0=q(t0,.133,.411);p1=q(t1,.133,.411)
  k.face(ma,[p0,p1,p1+Y*(spring+.958-p1[1]),p0+Y*(spring+.958-p0[1])])
 for rad in [.022,.189]:arch(k,ma,at(0,spring,.708),u,n,R+rad,.673+rad,.031,22)
 top=spring+.949
 stone(0,top-.028,.493,w+1.013,.177,.393)
 for side in [-1,1]:
  k.orb(ma,at(side*(R+.129),top-.23,.692),.101,stretch=(1,1,.6),k=10,l=5)
 ledge(top+.047,w+1.154)
 if kind!='haupt':
  if kind=='turm':
   arch(k,ma,at(0,top-.34,.592),u,n,1.472,.998,.086,26,.603,math.pi-.603)
   for j in range(13):
    xx=(j-6)*.17;stone(xx,top+.248+.151*(1-(xx/1.125)**2),.49,.18,.12+.284*(1-(xx/1.125)**2),.25)
   k.orb(ma,at(0,top+.46,.675),.248,stretch=(.89,1,.30))
  else:
   for side in [-1,1]:
    band(k,ma,at(0,top+.68,.57),at(side*(R+.63),top+.214,.57),.085,8)
    scroll(k,ma,at(side*.269,top+.36,.60),u,n,.152,side,.24)
   k.orb(ma,at(0,top+.768,.61),.168,k=9,l=6)
  return
 # Stepped portal base, central recessed sculpture, deep volutes and crest.
 stone(0,top+.454,.508,1.84,.435,.352)
 surround(0,top+.455,.704,1.653,.317,.082,ma,.056)
 box(SOOT,0,top+.449,.689,1.533,.202,.019)
 ledge(top+.697,1.839)
 niche(k,at(0,top+.87,.523),u,n,1.094,2.284)
 statue(ART,at(0,top+.925,.82),u,n,1.78,11,ST,False)
 for sign in (-1,1):
  xx=sign*.656
  for yy,rad in [(top+.936,.152),(top+1.042,.125),(top+2.55,.138)]:
   k.rod(ma,at(xx,yy-.06,.667),at(xx,yy+.06,.667),rad,k=12)
  k.rod(ma,at(xx,top+1.07,.667),at(xx,top+2.51,.667),.103,k=14,r2=.078)
  line(k,ma,[at(sign*1.19,top+.302,.63),at(sign*.93,top+.78,.65),at(sign*.82,top+1.52,.62),at(sign*.66,top+1.97,.615)],.084)
  scroll(k,ma,at(sign*.987,top+.584,.699),u,n,.267,sign,.76)
  scroll(k,ma,at(sign*.855,top+1.606,.662),u,n,.208,sign,1.54)
  scroll(k,ma,at(sign*.56,top+2.808,.675),u,n,.221,sign,1.51)
  for h1 in [.31,.45,.56]:
   k.orb(ma,at(sign*(1.243-h1*.43),top+h1,.701),.083,stretch=(1.03,1.4,.95),k=7,l=5)
 for r in [.646,.724]:arch(k,ma,at(0,top+2.58,.675),u,n,r,r,.062,18)
 # The source gives the silhouette of the armorial cartouche but no readable lettering.
 cc=at(0,top+4.087,.587)
 k.orb(ma,cc,.60,stretch=(.91,1.04,.345),k=16,l=10)
 # Shallow, undecorated shield in the recessed cartouche.
 face=[(-.304,.283),(0,.386),(.304,.283),(.276,-.131),(.20,-.26),(0,-.415),(-.20,-.26),(-.276,-.131)]
 vs=[cc+n*.259+u*xx+Y*yy for xx,yy in face]
 for i in range(len(vs)):
  m0=vs[i];m1=vs[(i+1)%len(vs)]
  k.face(ma,[cc+n*.329,m0,m1]);band(k,ma,m0,m1,.023)

 arch(k,ma,cc+n*.19,u,n,.449,.511,.054,29,0,math.tau)
 arch(k,ST,cc+n*.22,u,n,.318,.402,.026,24,0,math.tau)
 for side in (-1,1):
  for dh in [-.31,.27]:scroll(k,ma,cc+n*.071+u*side*.489+Y*dh,u,n,.233,side,.29)
  for j in range(5):
   a=.815+j*.35;k.orb(ma,cc+u*side*math.sin(a)*.631+Y*math.cos(a)*.794,.097,stretch=(1,1.71,.78),k=7,l=4)
  band(k,ma,cc+u*side*.34+Y*.51,cc+u*side*.21+Y*.84,.062)
 k.orb(ma,cc+Y*.823,.131,k=8,l=4)
 ledge(top+3.294,.815)
entrance(*edge_at(CLASS[3],CLASS[0],.466),1.69,2.75,'haupt')
entrance(*edge_at(TOWER[2],TOWER[3],.50),1.70,2.84,'turm')
entrance(*edge_at(CROSS[2],CROSS[3],.89),1.53,2.65,'quer')
for entry in sideentries:entrance(*entry,1.23,2.38,'seite')


# Chimneys either side of the courtyard gable (photograph, 1912).
for z in[11.10,26.35]:
 x=25.2;bottom=16.30;top=21.5
 ROOF.box(BASE,[x,(bottom+top)/2,z],[.98,top-bottom,1.68],c=.72)
 for yy in[bottom+.30+i*.31 for i in range(14)]:
  for side in[-1,1]:ROOF.box(IR,[x+side*.492,yy,z],[.004,.012,.94])
  for side in[-1,1]:ROOF.box(IR,[x,yy,z+side*.842],[.84,.012,.004])
 for yy,ww,dd,hh in[(21.36,1.04,1.12,.14),(21.50,1.13,1.22,.13),(21.60,.91,1.0,.07)]:ROOF.box(ST,[x,yy,z],[ww+.16,hh,dd+.79],c=.82)
 ROOF.box(IR,[x,21.64,z],[.59,.015,.69])
for z in[13.12,24.34]:
 x=22.3;y=15.37;u=np.array([0,0,-1]);n=np.array([-1,0,0]);bas=np.column_stack([u,[0,1,0],n]);o=np.array([x,y,z])
 for sign in[-1,1]:
  ROOF.box(P,o+u*sign*.3325,[.165,.92,.72],basis=bas)
  ROOF.box(P,o+[0,sign*.3825,0],[.50,.155,.72],basis=bas)
 ROOF.box(P,o-n*.36,[.83,.92,.06],basis=bas)
 window(ROOF,o,u,n,0,0,.50,.61,trim=False)
 # Move small-window origin up to the dormer rather than the wall-row reference.
 # The window function adds y to its world origin; zero gives the chosen centre.
 for sign in[-1,1]:
  v=[o+u*sign*.559+n*.519+Y*.445,o+n*.519+Y*.981,o-n*.79+Y*.981,o+u*sign*.559-n*.79+Y*.445]
  if np.cross(v[1]-v[0],v[2]-v[0])[1]<0:v.reverse()
  ROOF.face(SL,v)
  ROOF.rod(SL,o+u*sign*.559+n*.506+Y*.451,o+n*.506+Y*.981,.048,k=7)
 ROOF.face(ST,[o+u*.48+n*.425+Y*.45,o-u*.48+n*.425+Y*.45,o+n*.425+Y*.932])

for p0,p1,locs in [(CLASS[3],CLASS[0],[.178,.765]),(CLASS[1],CLASS[2],[.025,.967]),(CROSS[2],CROSS[3],[.586,.973]),(LIB[3],LIB[0],[.06,.964]),(ANN[2],ANN[3],[.926]),(ANN[3],ANN[0],[.046])]:
 a,u,n=edge_at(p0,p1,0);b=pt(p1)
 band(ROOF,PATINA,a+n*.569+Y*14.052,b+n*.569+Y*14.052,.085,10)
 for t in locs:
  origin=lerp(a,b,t);p=origin+n*.584
  line(ROOF,PATINA,[p+n*.181+Y*.154,p+Y*.388,p+Y*13.67,p+n*.10+Y*13.886,p+n*.10+Y*14.046],.056,9)
  ROOF.rod(PATINA,p+Y*13.701,p+Y*13.976,.064,k=10,r2=.129)
  for yy in [.54,2.4,4.35,6.45,8.69,10.69,12.78]:
   ROOF.rod(IRON,p+Y*yy,p+Y*(yy+.051),.077,k=8)
   ROOF.rod(IRON,p+Y*yy,p-n*.29+Y*yy,.025,k=6)
  ROOF.rod(IRON,p+Y*.389,p+Y*1.35,.067,k=8)


# Closure of wing joints. Leave the openings in shared stairhall walls passable.
for poly,h in [(TOWER,26.65),(SMALL_A,17.60),(SMALL_B,17.60)]:
 JOIN.prism(ST,poly,h-.043,h+.102)
 for i,a0 in enumerate(poly):
  b0=poly[(i+1)%4];o,u,n=edge_at(a0,b0,.5)
  length=np.linalg.norm(pt(a0)-pt(b0))
  JOIN.box(ST,o+Y*(h-.012),[length+.8,.126,.875],basis=basis(u,n))
for poly in [SMALL_A,SMALL_B]:
 wall(JOIN,poly[1],poly[2],17.62,base=14.038)
# Round the exposed ends of the contact edges with actual solid jambs.
for px,h in [((544,668),14.16),((545,672),14.16),((559,776),14.16),((840,730),14.15),((404,690),14.15),((450,689),14.16),((465,795),14.16)]:
 JOIN.box(P,pt(px,h/2),[.665,h,.686])
wall(JOIN,LIB[3],(452,682.46),EAVE,thick=.49)
wall(JOIN,(450,682),(450,691),EAVE,thick=.53)
wall(JOIN,(544,666),(545,674),EAVE,thick=.61)
wall(JOIN,(839,727),(840,733),EAVE,thick=.565)
for q in [[(404,689),(451,681),(452,690),(404,699)],[(450,681),(544,666),(546,674),(450,692)],[(713,749),(840,728),(840,732),(713,754)],[(542,667),(547,666),(560,776),(556,774)]]:
 JOIN.prism(ST,q,14.01,14.155)
# Closed leaf on the outer end of the cross wing with structural stone jambs.
o,u,n=edge_at(CROSS[1],CROSS[2],.72);b=basis(u,n)
door(JOIN,o+n*.239,u,n,1.146,2.5,.9,0)
frame(JOIN,o+n*.358+2.146*Y,u,n,1.35,2.64,ST,.151,.22)
JOIN.box(ST,o+n*.4+3.546*Y,[1.72,.145,.339],basis=b)
for j in range(5):
 h=(5-j)*.18
 JOIN.box(ST,o+n*(.438+j*.286)+Y*h/2,[1.665+.109*j,h,.31],basis=b)
for sign in(-1,1):
 for j in range(5):
  JOIN.box(ST,o+n*.432+u*sign*.681+Y*(1.125+j*.512),[.178,.50,.156],basis=b)
# Slate saddles at the eaves returning into the clock tower. No invented windows in firewalls.
for e in [0,1,3]:
 a0,b0=TOWER[e],TOWER[(e+1)%4];c,t,d=edge_at(a0,b0,.5);L=np.linalg.norm(pt(a0)-pt(b0))
 JOIN.box(SL,c+14.17*Y+d*.63,[L+.06,.17,1.26],basis=basis(t,d))
for p0,p1,locs in [(CROSS[0],CROSS[1],[.044,.952]),(LIB[0],LIB[1],[.94]),(LIB[1],LIB[2],[.943]),(CLASS[2],CLASS[3],[.112])]:
 a,u,n=edge_at(p0,p1,0);b=pt(p1)
 JOIN.rod(PATINA,a+n*.551+Y*14.045,b+n*.551+Y*14.045,.078,k=10)
 for t in locs:
  o=lerp(a,b,t)+n*.545
  line(JOIN,PATINA,[o+n*.19+.156*Y,o+Y*.42,o+Y*13.72,o+n*.042+Y*14.044],.055,9)
  for yy in [.43,2.25,4.30,6.53,8.69,10.8,12.77,13.71]:
   JOIN.rod(IRON,o+Y*yy,o+Y*(yy+.062),.072,k=8)
   JOIN.rod(IRON,o+Y*yy,o-n*.255+Y*yy,.022,k=6)
  JOIN.rod(IRON,o+Y*.411,o+Y*1.231,.066,k=9)
  JOIN.rod(PATINA,o+Y*13.73,o+Y*14.061,.062,k=12,r2=.116)
# Close two short returns between unequal offsets of intersecting plan lines.
wall(JOIN,(404,689),(405.2,698),EAVE,thick=.684)
wall(JOIN,(713,749),(713,754),EAVE,thick=.659)
for px in [(840,730),(838,620),(839,1063),(374,468),(507,446)]:
 for j in range(25):
  JOIN.box(ST,pt(px,.285+j*.562),[.84 if j%2==0 else .798,.554,.813 if j%2==0 else .862])
 for yy in [5.08,9.43,13.97]:JOIN.box(ST,pt(px,yy),[.925,.145,.92])
 JOIN.box(BASE,pt(px,.331),[.856,.666,.87])

# Interior floors/partitions follow the three 1912 plans after the 1890-93 conversion.
def partition(k,p0,p1,y,doort=.70,w=1.05,height=4.18):
 L=np.linalg.norm(pt(p1)-pt(p0));ts=[] if doort is None else (doort if isinstance(doort,list) else [doort]);holes=[(L*t,y+1.26,w,2.52,'d')for t in ts]
 a,u,n,L=wall(k,p0,p1,y+height,thick=.30,holes=holes,mat=IN,base=y,win=False)
 for t in ts:door(k,a+u*L*t,u,n,w,2.48,y,open_angle=74)
 return a,u,n,L

def table(k,x,z,y,w=1.42,d=.58,h=.73,bench=True):
 k.box(WD,[x,y+h,z],[w,.065,d])
 for s in[-1,1]:
  k.box(IR,[x+s*(w/2-.12),y+h/2,z],[.055,h,.40])
  if bench:k.box(IR,[x+s*(w/2-.12),y+.23,z+.64],[.055,.46,.32])
 k.box(WD,[x,y+.16,z],[w-.11,.07,.07])
 if bench:
  k.box(WD,[x,y+.46,z+.64],[w,.07,.28]);k.box(WD,[x,y+.73,z+.80],[w,.20,.052])

def chair(k,x,z,y):
 k.box(WD,[x,y+.46,z],[.43,.055,.44]);k.box(WD,[x,y+.87,z+.21],[.43,.42,.045])
 for s in[-1,1]:
  for t in[-1,1]:k.box(WD,[x+s*.16,y+.23,z+t*.15],[.043,.46,.043])
def room(k,id,name,poly,y,kind='klasse',src='S.104/106/108'):
 ROOMS.append({'id':id,'name':name,'geschoss':LEVELS.index(y)if y in LEVELS else-1,'bodenhoehe_m':y,'polygon_xz_m':[[round(t,3)for t in pt(p)[[0,2]]]for p in poly],'belegt':f'Raumfunktion und Lage: Festschrift 1912, {src}. Fortbestand 1933 nicht raumweise nachgewiesen.','vorschlag':'Maßstabsübertragung, Oberflächenfarben und sämtliche bewegliche Einrichtung.','ausstattung':kind})
 k.slab(poly,y,BO if kind in['klasse','aula','zeichnen']else FL)
 vs=np.array([pt(p)for p in poly]);mn=vs.min(0);mx=vs.max(0);cx=(mn[0]+mx[0])/2;cz=(mn[2]+mx[2])/2
 if kind=='klasse':
  slope=(vs[1,2]-vs[0,2])/(vs[1,0]-vs[0,0])
  mn[2]=max(mn[2],vs[0,2]+slope*(cx-vs[0,0])+abs(slope)*1.45+.32)
  for i in range(3):
   for j in range(4):table(k,cx+(i-1)*1.97,mn[2]+1.85+j*1.24,y)
  table(k,cx,mn[2]+.85,y,1.6,.72,.77,False)
  k.box(CH,[cx,y+2.10,mn[2]+.23],[2.65,1.19,.06]);frame(k,np.array([cx,y+2.10,mn[2]+.28]),np.array([1,0,0]),np.array([0,0,1]),2.78,1.31,WD,.07,.075)
  k.box(WD,[cx,y+.19,mn[2]+.72],[2.75,.38,1.18]);chair(k,cx+.9,mn[2]+1.06,y+.38)
 if kind in['direktor','lehrer','schuldiener']:
  table(k,cx,cz,y,2.0,.9,.80,False);chair(k,cx,cz+.76,y)
  for dx in[-1.3,1.3]:chair(k,cx+dx,cz-1.0,y)
  k.box(WD,[mn[0]+.58,y+1.05,cz],[.85,2.1,2.20])
  for dx in[-.35,.35]:k.box(PP,[cx+dx,y+.85,cz],[.39,.025,.28])
 return mn,mx

# Floor shell surfaces. Library/assembly hall ceilings are handled separately.
for floor,key in enumerate(['erdgeschoss','erstes_og','zweites_og']):
 k=PARTS[key];y=LEVELS[floor]
 for poly in[ANN,CROSS,CLASS]:
  # The stair bay in CROSS is not covered by a hidden floor slab.
  if poly==CROSS:
   left=[CROSS[0],(602,659),(612,767),CROSS[3]]
   right=[(602,659),CROSS[1],CROSS[2],(612,767)]
   k.slab(right,y);k.prism(FL,[(550,741),(607,732),(612,767),(559,776)],y-.18,y)
  else:k.slab(poly,y,BO if poly==CLASS else FL)
 # Open tower well: walking landings are independent of the flights.
 for pp in [
  [(451,690),(545,673),(550,701),(453,701)],
  [(453,701),(462,701),(462,770),(461,770)],
  [(505,701),(550,701),(558,770),(505,770)],
  [(461,770),(558,770),(559,775),(465,795)]]:
  k.prism(FL,pp,y-.18,y)
 # Classroom wing: four rooms and a continuous corridor.
 edges=[752,826,904,981,1063]
 for j,(lo,hi)in enumerate(zip(edges,edges[1:])):
  po=[(745,lo),(839,lo),(839,hi),(745,hi)]
  room(k,f'{floor}-K{j+1}',f'Klassenraum {floor*6+j+1:02}',po,y)
  partition(k,(744,lo),(744,hi),y,.26)
  partition(k,(744,lo),(839,lo),y,None)
 # Corridor panelling, no modern fixtures.
 for lo,hi in zip(edges,edges[1:]):
  for l,r in ([(lo,907.5)]if floor==0 and lo==904 else [(lo,hi)]):
   if r-l>4:
    a=pt((716.4,(l+r)/2),y+.551);k.box(TA,a,[.044,1.102,(r-l)*S-.10])
  if floor==0 and lo==904:
   a=pt((716.4,(928+hi)/2),y+.551);k.box(TA,a,[.044,1.102,(hi-928)*S-.10])
 # The four vaulted corridor bays are visible geometry, not painted arches.
 for lo,hi in zip(edges,edges[1:]):
  left=pt((716,lo));right=pt((744,hi));xm=(left[0]+right[0])/2;rad=(right[0]-left[0])/2
  for q in range(10):
   t0=math.pi*q/10;t1=math.pi*(q+1)/10
   # Correct winding faces the interior underside.
   k.face(IN,list(reversed([[xm+rad*math.cos(t0),y+3.03+.77*math.sin(t0),left[2]],[xm+rad*math.cos(t1),y+3.03+.77*math.sin(t1),left[2]],[xm+rad*math.cos(t1),y+3.03+.77*math.sin(t1),right[2]],[xm+rad*math.cos(t0),y+3.03+.77*math.sin(t0),right[2]]])))
 # Classroom ceiling slabs, and plaster transverse walls over the doors.
 for lo,hi in zip(edges,edges[1:]):k.prism(IN,[(745,lo),(839,lo),(839,hi),(745,hi)],y+4.12,y+4.26)
 # North/cross wing corridor and classroom on each level.
 partition(k,(608,737),(838,699),y,[.20,.68])
 partition(k,(686,648),(697,722),y,None)
 if floor==0:
  room(k,'0-K5','Klassenraum 05',[(607,661),(686,648),(697,722),(609,736)],y)
  room(k,'0-K6','Klassenraum 06',[(686,648),(832,624),(838,698),(697,722)],y)
 elif floor==1:
  room(k,'1-K5','Klassenraum 11',[(607,661),(686,648),(697,722),(609,736)],y)
  room(k,'1-PH','Physikalisches Lehrzimmer',[(686,648),(795,630),(804,705),(697,722)],y,'physik','S.102 und 106')
  for x,z in[(23,-6),(25,-7),(27,-7)]:
   table(k,x,z,y,1.8,.9,.86,False)
   k.rod(BR,[x,y+.9,z],[x,y+1.5,z],.05,k=10);k.orb(GI,[x,y+1.58,z],.16,k=10,l=6)
  for j in range(2):
   room(k,f'1-PH{j}','Physik-Sammlung / Nebenraum '+str(j+1),[(795,630+j*34),(832,624+j*34),(836,660+j*36),(800,666+j*36)],y,'sammlung','S.102 und 106')
  partition(k,(795,630),(804,705),y,.7,.90)
  partition(k,(797,665),(835,659),y,.6,.85)
 else:
  room(k,'2-K5','Klassenraum 17',[(607,661),(686,648),(697,722),(609,736)],y)
  room(k,'2-ZE','Zeichensaal',[(686,648),(832,624),(838,698),(697,722)],y,'zeichnen','S.102 und 108')
  for x in[21.2,24.0,26.8,29.5]:
   for z in[-6.3,-2.9]:table(k,x,z,y,1.6,.96,.80,False);chair(k,x,z+.73,y)
  k.orb(SC,[30.5,y+1.2,-4],.3,k=12,l=8)
  k.box(SC,[28.5,y+1.1,-4],[.55,.55,.55])
 if floor:
  room(k,f'{floor}-K6',f'Klassenraum {12 if floor==1 else 18:02}',ANN,y)
  partition(k,(450,692),(464,793),y,.48)
 # Library wing: ground floor administration and natural history collection; upper floors single halls.
 if floor==0:
  room(k,'0-NA','Naturwissenschaftliche Sammlung (Doppelraum)',[(378,470),(447,458),(484,676),(405,687)],y,'sammlung','S.102 und 104')
  partition(k,(447,458),(484,676),y,[.22,.55,.88])
  for j,(lo,hi,name,kind)in enumerate([(451,543,'Direktor / Konferenz','direktor'),(543,610,'Lehrerzimmer','lehrer'),(610,673,'Schuldiener','schuldiener')]):
   xl=448+(lo-451)*.165;xr=509+(lo-451)*.165;xll=448+(hi-451)*.165;xrr=509+(hi-451)*.165
   room(k,'0-V'+str(j),name,[(xl,lo),(xr,lo-10),(xrr,hi-10),(xll,hi)],y,kind,'S.102 und 104')
   if j:partition(k,(xl,lo),(xr,lo-10),y,None)
  # Natural collection examples are deliberately unlabelled, not claims about the school's inventory.
  for z in[-9.5,-15,-20,-25]:
   x=-9.2;k.box(WD,[x,y+.55,z],[1.3,1.1,2.2]);k.box(GI,[x,y+1.5,z],[1.24,.76,2.14])
   for dz in[-.6,0,.6]:k.orb(ST,[x,y+1.2,z+dz],.15,stretch=(1.4,.8,1),k=8,l=4)
  room(k,'0-UT','Utensilienzimmer / Sammlungserweiterung',ANN,y,'sammlung','S.102, Zuordnung des EG-Anbaus nicht eindeutig')
 elif floor==1:
  room(k,'1-BI','Theodorianische Bibliothek',LIB,y,'bibliothek','S.102 und 106')
  # Iron gallery is specifically attested; its detail dimensions are not.
  for x in[-10.8,.45]:
   k.box(IR,[x,y+2.5,-18.5],[1.15,.12,18.6])
   for z in[-27,-23,-19,-15,-11]:
    k.rod(IR,[x,y+.03,z],[x,y+3.70,z],.052,k=8)
    for yy in[y+2.61,y+3.58]:k.rod(IR,[x-.56,yy,z],[x+.56,yy,z],.026,k=6)
   k.rod(IR,[x+(1 if x<0 else-1)*.52,y+3.6,-27.5],[x+(1 if x<0 else-1)*.52,y+3.6,-9.6],.030,k=6)
  for z in[-26,-22,-18,-14,-10]:
   for x in[-7.6,-3.3]:
    for yy in[.12,.81,1.50,2.19,2.88]:
     k.box(WD,[x,y+yy,z],[2.75,.055,.60])
     if yy<2.8:
      # Segmented real book volumes, with procedural undecorated spines.
      for i in range(12):
       h=random.uniform(.36,.56);k.box(BK,[x-1.25+i*.224,y+yy+.035+h/2,z+.02],[.19,h,.42],c=random.uniform(.79,1))
    for dx in[-1.35,1.35]:k.rod(IR,[x+dx,y,z],[x+dx,y+3.56,z],.033,k=6)
  for z in[-24,-17,-10]:table(k,-5,z,y,2.4,1.0,.80,False);chair(k,-5,z+.75,y)
  # Iron beams with shallow vaults between them.
  for z in[-27,-23,-19,-15,-11,-7]:k.box(IR,[-4.7,y+4.08,z],[13.2,.19,.09])
  for z0 in[-27,-23,-19,-15,-11]:
   for j in range(8):
    z1=z0+j*.5;z2=z1+.5;h1=y+3.99+.22*math.sin(math.pi*j/8);h2=y+3.99+.22*math.sin(math.pi*(j+1)/8)
    k.face(IN,[[-11.3,h1,z1],[1.0,h1,z1],[1.0,h2,z2],[-11.3,h2,z2]])
 else:
  room(k,'2-AU','Aula über der Bibliothek',LIB,y,'aula','S.102 und 108')
  k.box(BO,[-5.0,y+.23,-26.2],[11.3,.46,3.4])
  for z in[-20.8,-19.2,-17.6,-16.0,-14.4,-12.8,-11.2]:
   for x in[-8.5,-7.3,-6.1,-3.8,-2.6,-1.4]:chair(k,x,z,y)
  table(k,-4.8,-26.3,y+.46,2.5,1.10,.86,False)
  k.box(WD,[-4.8,y+1.58,-24.6],[.76,1.20,.57])
  # Wooden ceiling follows the hall into the roof, with restrained structural ribs.
  temp=Kit('aula_decke');hipped(temp,LIB,y+4.08,y+7.05,BO)
  for mat,tris in temp.groups.items():
   for tri in tris:k.face(mat,list(reversed(tri[0])))
  for z in[-25,-21,-17,-13]:
   for side in[-1,1]:k.rod(WD,[-5+side*6.1,y+4.12,z],[-5,y+6.85,z],.075,k=6)
 # Cross wing ceilings; source calls for vaults, with simple barrel bays as an approximation.
 for i in range(8):
  x0=10+i*2.7;x1=x0+2.7
  for j in range(8):
   t0=math.pi*j/8;t1=math.pi*(j+1)/8
   zz=-1.95;rad=1.32
   k.face(IN,list(reversed([[x0,y+3.02+.72*math.sin(t0),zz+rad*math.cos(t0)],[x1,y+3.02+.72*math.sin(t0),zz+rad*math.cos(t0)],[x1,y+3.02+.72*math.sin(t1),zz+rad*math.cos(t1)],[x0,y+3.02+.72*math.sin(t1),zz+rad*math.cos(t1)]])))

# Four staircases, each with a genuine walking flight and no horizontal slab across its opening.
STAIRS=[]
def stairs(name,center,w=1.65,run=3.0,stories=2,orient=0):
 o=pt(center);ca=math.cos(orient);sa=math.sin(orient);basis=np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])
 def tr(v):return o+basis@np.array(v)
 for floor in range(stories):
  y=LEVELS[0]+4.4*floor
  for half in range(2):
   for j in range(13):
    h=(j+1)*2.2/13;z=-run/2+(j+.5)*run/13
    x=-w*.55 if half==0 else w*.55
    zz=z if half==0 else-z
    STAIR.box(ST,tr([x,y+half*2.2+h-.075,zz]),[w,.15,run/13+.012],basis=basis,c=.93)
    if j%3==0:STAIR.rod(IR,tr([x+(w*.43 if half==0 else-w*.43),y+half*2.2+h,zz]),tr([x+(w*.43 if half==0 else-w*.43),y+half*2.2+h+.94,zz]),.022,k=6)
   STAIR.box(ST,tr([0,y+(half+1)*2.2-.08,run/2+.55 if half==0 else-run/2-.55]),[w*2.2,.16,1.1],basis=basis)
   x=-w*.12 if half==0 else w*.12
   STAIR.rod(WD,tr([x,y+half*2.2+1.0,(-run/2 if half==0 else run/2)]),tr([x,y+(half+1)*2.2+1.0,(run/2 if half==0 else-run/2)]),.035,k=8)
  STAIR.box(IR,tr([0,y+2.15,0]),[.06,4.4,.06],basis=basis)
 STAIR.extras['treppen']='Vier Erschließungskerne nach Plan 1912, Stufenhöhe/Geometrie interpretiert; keine Spielkollision implementiert.'
 STAIRS.append({'name':name,'zentrum_xyz':o.tolist(),'laeufe':stories*2,'geschoss_m':4.4,'stufen_pro_lauf':13,'breite_m':w,'typ':'zweiläufige Annäherung; historische Treppenform im Detail offen'})
stairs('Turm',(478,741),1.42,3.0)
stairs('Nordflügel',(580,703),1.55,3.15,3)
stairs('Klassentrakt Süd',(690,794),1.20,2.35)
stairs('Klassentrakt Nord',(689,1037),1.20,2.35)

# Outbuilding: the remote gym is separately streamed. Footprint follows the 1912 site plan,
# elevation and equipment are explicitly conjectural, so it is never auto-enabled in the viewer.
k=PARTS['nebenbauten'];gym=[(-525,470),(-417,445),(-395,604),(-500,628)]
for i in range(4):
 a,b=gym[i],gym[(i+1)%4];L=np.linalg.norm(pt(b)-pt(a));holes=[(L*t,3.3,1.3,2.4,'w')for t in[.18,.40,.62,.84]]
 wall(k,a,b,6.0,holes=holes)
k.slab(gym,.22,BO);hipped(k,gym,6.0,10.4)
for z in[-20,-16,-12]:
 k.rod(WD,[-99,.8,z],[-95,.8,z],.07,k=8)

# Approximate street boundary taken from the site plan. The left corner turns
# towards Kamp. The garden follows the radial paths in the courtyard picture.
def plane(k,ma,coords,base,top):
 low=[np.array([x,base,z])for x,z in coords];high=[np.array([x,top,z])for x,z in coords]
 for p,q in zip(range(len(low)),list(range(1,len(low)))+[0]):
  k.face(ma,[low[q],low[p],high[p],high[q]])
 k.face(ma,high[::-1])
plane(HOF,PA,[(-11,6.82),(6,3.98),(21.64,1.42),(21.5,33.9),(16.21,33.9),(-.85,27.04),(-8.12,26.26)],-.145,.035)
from hofgeometrie import gardens,focus,centerxz,mad,platform,audit,constrained_delaunay_triangles,Point,mapping
mary=np.array([mad[0],0.,mad[1]])
probe=audit()
assert all(x['freie_breite_m']>1.8 for x in probe['wege'].values())
assert probe['min_rasen_um_einfassung_m']>1.60
probe['rasen_xz']=[mapping(g)for g in gardens]
(OUT/'hofwege.json').write_text(json.dumps(probe,ensure_ascii=False,indent=2))

rgen=random.Random(137)
def bed(garden):
 # True hollow lawn around the plinth. The triangulated turf stops at the stone edges.
 for tri in constrained_delaunay_triangles(garden).geoms:
  verts=[np.array([x,.082,z])for x,z in list(tri.exterior.coords)[:3]]
  if np.cross(verts[1]-verts[0],verts[2]-verts[0])[1]<0:verts.reverse()
  HOF.face(GRASS,verts)
 for edge in [garden.exterior]+list(garden.interiors):
  pts=[np.array(p) for p in list(edge.coords)[:-1]]
  for pa,pb in zip(pts,pts[1:]+pts[:1]):
   a3=np.array([pa[0],.082,pa[1]]);b3=np.array([pb[0],.082,pb[1]])
   HOF.face(GRASS,[b3-.048*Y,a3-.048*Y,a3,b3])
 pts=[np.array(p) for p in list(garden.exterior.coords)[:-1]]
 centroid=np.array(garden.centroid.coords[0])
 for p,q in zip(pts,pts[1:]+pts[:1]):
  a=np.array([p[0],.078,p[1]]);b=np.array([q[0],.078,q[1]]);u=unit(b-a);n=np.cross(Y,u)
  L=np.linalg.norm(b-a);N=max(1,int(L/.493+.49))
  for j in range(N):
   o=lerp(a,b,(j+.5)/N)
   HOF.box([BASE,BASE,BASE,ST][rgen.randrange(4)],o,[max(.024,L/N-.006),.085+rgen.random()*.009,.091],basis=basis(u,n))
   if L>.22:
    HOF.box(PEBBLE,o+n*.124-Y*.026,[L/N-.006,.052,.143],basis=basis(u,n))
  # Dry tuft clusters along edges and irregularly scattered leaf litter beyond.
  for j in range(int(2.1*L)):
   pt0=lerp(p,q,rgen.random());v0=lerp(pt0,centroid,rgen.uniform(.077,.91))
   if not garden.contains(Point(v0).buffer(.115)):continue
   o=np.array([v0[0],.079,v0[1]])
   for m in range(6):
    v=o+rgen.uniform(-.041,.041)*n+rgen.uniform(-.043,.043)*u
    tip=v+Y*rgen.uniform(.034,.091)+u*rgen.uniform(-.039,.039)+n*rgen.uniform(-.043,.043)
    tri=[v-u*.009,v+u*.009,tip]
    ma=rgen.choice([DRY,GREEN,GREEN])
    GARD.face(ma,tri);GARD.face(ma,tri[::-1])
  for j in range(int(L*1.17)):
   o=lerp(a,b,rgen.random())+n*rgen.uniform(.226,.495);o[1]=.039
   angle=rgen.uniform(0,math.tau);v=np.array([math.cos(angle),0,math.sin(angle)]);t=np.cross(Y,v)
   m=rgen.choice([LEAF,DARKLEAF,DRY]);tip=o+.051*v+Y*.006
   for side in (-1,1):
    p1=[o-.04*v,o+.012*Y,tip,o+.027*t*side]
    GARD.face(m,p1 if side==1 else p1[::-1])
for garden in gardens:bed(garden)
# Dry grass tufts near the joint of the foundation. The five paths stay unobstructed.
for j in range(125):
 angle=rgen.random()*math.tau;t=np.array([math.cos(angle),0.,math.sin(angle)]);v=np.cross(Y,t)
 loc=mary+t*((1.78+rgen.random()*.23)/max(abs(t[0]),abs(t[2])))+Y*.077
 for i in range(4):
  base=loc+rgen.uniform(-.041,.041)*v
  tip=base+Y*rgen.uniform(.047,.094)+t*rgen.uniform(-.028,.051)+v*rgen.uniform(-.032,.034)
  tri=[base-.009*v,base+.009*v,tip];m=rgen.choice([DRY,GREEN,GREEN])
  GARD.face(m,tri);GARD.face(m,tri[::-1])
# Tree openings only. No circle or pedestal marker in the path junction.
def pavingring(origin,rmin,rmax,segments,h,shift=0):
 for j in range(segments):
  a0=(j+.017+shift)*math.tau/segments;a1=(j+.983+shift)*math.tau/segments
  pts=[origin+Y*h+(np.array([math.sin(ang),0,math.cos(ang)]))*radius for ang,radius in [(a0,rmin),(a0,rmax),(a1,rmax),(a1,rmin)]]
  m=rgen.choice([ST,BASE,PEBBLE,ST])
  GARD.face(m,pts)
  for i in range(4):GARD.face(m,[pts[i-1],pts[i-1]-Y*.014,pts[i]-Y*.014,pts[i]])
# Low continuous foundation with two offset courses of rectilinear stone slabs.
HOF.box(BASE,mary+Y*.06,[3.4,.07,3.4])
for side in range(4):
 ang=math.tau*side/4;n=np.array([math.sin(ang),0.,math.cos(ang)]);u=np.array([-n[2],0,n[0]])
 for lo,hi,pieces in [(.979,1.355,5),(1.355,1.70,7)]:
  length=(hi+lo)/pieces
  for j in range(pieces):
   HOF.box(ST,mary+Y*.088+u*(-lo+(j+.5)*length)+n*(lo+hi)*.5,[length-.009,.048,hi-lo-.008],basis=basis(u,n))

# Profiled dark pedestal, bronze child and four angel heads. No assumed active water.
for y,w,h in [(.126,1.98,.176),(.269,1.63,.118),(.378,1.46,.11),(.526,1.16,.21),(.717,1.,.181),(1.228,.866,.856),(1.73,.98,.159),(1.856,1.13,.106),(1.989,1.014,.163),(2.17,.799,.212),(2.309,.896,.066)]:
 HOF.box(ST if y<.43 else CARVE,mary+Y*y,[w,h,w])
for y,w,d in [(.264,1.73,.043),(.469,1.31,.064),(.646,1.11,.061),(.803,1.04,.061),(1.626,.972,.068),(1.692,1.03,.057),(1.928,1.127,.059),(2.07,.938,.083),(2.259,.88,.056)]:
 HOF.box(CARVE,mary+Y*y,[w,d,w])
for a in range(4):
 n=np.array([math.cos(a*math.pi/2),0,math.sin(a*math.pi/2)]);u=np.array([-n[2],0,n[0]])
 frame(HOF,mary+n*.439+Y*1.24,u,n,.60,.665,CARVE,.043,.049)
 frame(HOF,mary+n*.442+Y*1.24,u,n,.492,.558,CARVE,.015,.025)
 c=mary+n*.509+1.301*Y
 MARY.orb(BRONZE,c,.119,stretch=(1,1.06,1),k=14,l=10)
 for side in [-1,1]:
  MARY.orb(BRONZE,c+n*.11+u*side*.043+.014*Y,.015,k=8,l=4)
  line(MARY,BRONZE,[c+n*.118+side*.016*u+.028*Y,c+n*.109+side*.044*u+.04*Y,c+n*.091+side*.072*u+.027*Y],.013)
  MARY.orb(BRONZE,c+u*.091*side+Y*.069,.042,k=9,l=6)
  MARY.orb(BRONZE,c+u*.057*side+Y*.11,.044,k=9,l=5)
  for j in range(5):
   MARY.rod(BRONZE,c+u*(.089*side)+Y*(-.066+.017*j)-n*.027,c+u*side*(.161+.014*j)+Y*(-.029+.035*j)-n*.017,.028,k=7,r2=.009)
 MARY.orb(BRONZE,c+n*.116,.024,stretch=(1,1.39,1))
 MARY.orb(BRONZE,c+.126*Y,.042)
 MARY.rod(BRONZE,c+n*.103-Y*.041,c+n*.174-Y*.052,.024,k=12)
 MARY.rod(SOOT,c+n*.172-Y*.052,c+n*.176-Y*.052,.015,k=12)
statue(MARY,mary+Y*2.351,np.array([-1.,0.,0.]),np.array([0.,0.,1.]),1.78,12,BRONZE,False)
# Perforated round tree surrounds. Stand clear of the main paths and the gate.
for x,z in [(-5.51,24.47),(13.14,30.45),(1.24,25.89)]:
 p=np.array([x,0.,z])
 pavingring(p,.50,.671,19,.062)
 GARD.rod(SOOT,p+.031*Y,p+.044*Y,.499,k=36)
 for ri in (.259,.374,.486):
  line(GARD,IRON,[p+.056*Y+ri*np.array([math.sin(t),0,math.cos(t)])for t in np.linspace(0,math.tau,25)],.015,5)
 for j in range(26):
  t=j*math.tau/26;v=np.array([math.sin(t),0,math.cos(t)])
  GARD.box(IRON,p+.372*v+.052*Y,[.247,.026,.021],basis=basis(v,np.cross(Y,v)))
# Stone gutter runs with small iron grates at drain lines in the paved parts.
for a0,b0,intervals in [(CLASS[3],CLASS[0],[(.176,.39),(.54,.77)]),(CROSS[2],CROSS[3],[(.54,.82),(.945,.989)]),(TOWER[2],TOWER[3],[(.112,.31),(.676,.939)])]:
 o,t,n=edge_at(a0,b0,0);b=pt(b0);bs=basis(t,n)
 for lo,hi in intervals:
  length=np.linalg.norm(b-o)*(hi-lo);N=int(length/.36)
  for j in range(N):
   p=lerp(o,b,lo+(j+.5)*(hi-lo)/N)+n*.863
   for side in [-1,1]:
    GARD.box(PEBBLE,p+.032*Y+n*side*.139,[length/N-.007,.049,.104],basis=bs)
   GARD.box(BASE,p+.026*Y,[length/N-.006,.033,.179],basis=bs)
  for t0 in [lo,hi]:
   p=lerp(o,b,t0)+n*.86
   GARD.box(SOOT,p+Y*.046,[.403,.03,.365],basis=bs)
   for j in range(9):GARD.box(IRON,p+t*(j-4)*.044+Y*.069,[.019,.019,.36],basis=bs)
   for side in [-1,1]:GARD.box(IRON,p+n*.175*side+Y*.066,[.422,.027,.039],basis=bs)

# Street-side piers and ironwork. The clear opening is a reconstruction.
def fence(p,q,bays):
 a=np.array([p[0],0.,p[1]]);b=np.array([q[0],0.,q[1]]);u=unit(b-a);n=np.cross(Y,u);bs=basis(u,n);L=np.linalg.norm(b-a)/bays
 for i in range(bays+1):
  o=lerp(a,b,i/bays)
  if i==0 and p==(-.85,27.04):continue
  for yy,w,h in [(.14,.81,.29),(.34,.746,.104),(.447,.651,.105),(1.34,.543,1.696),(2.219,.63,.084),(2.319,.746,.116),(2.411,.802,.07)]:
   RAIL.box(ST,o+Y*yy,[w,h,w],basis=bs)
  for side in (-1,1):frame(RAIL,o+n*side*.269+Y*1.33,u,n,.38,1.41,BASE,.041,.039)
  verts=[o+Y*2.446+u*dx*.408+n*dz*.408 for dx,dz in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  for j in range(4):RAIL.face(ST,[verts[j],verts[(j+1)%4],o+Y*2.733])
 for i in range(bays):
  o=lerp(a,b,(i+.5)/bays)
  RAIL.box(BASE,o+Y*.159,[L-.48,.319,.384],basis=bs)
  RAIL.box(ST,o+Y*.364,[L-.48,.092,.464],basis=bs)
  for yy in [.477,.598,1.61,1.819]:
   RAIL.box(IRON,o+Y*yy,[L-.492,.036,.055],basis=bs)
  count=round((L-.54)/.153)
  for j in range(count):
   c=o+u*((j+.5)/count-.5)*(L-.55);ht=1.928+.057*(j%2)
   RAIL.box(IRON,c+Y*((.42+ht)*.5),[.023,ht-.42,.023],basis=bs)
   RAIL.rod(IRON,c+Y*(ht-.012),c+Y*(ht+.103),.046,k=4,r2=.003)
   if j%2==0:
    RAIL.rod(IRON,c+Y*(ht-.058),c+Y*(ht-.025),.035,k=6)
    if j<count-1:arch(RAIL,IRON,c+u*.077+Y*1.692,u,n,.073,.075,.009,8,0,math.tau)
fence((-8.12,26.26),(-.85,27.04),2)
fence((-.85,27.04),(5.4,29.553),2)
fence((9.046,31.02),(16.21,33.9),2)
# Small specimen trees are kept in a removable module. A bare winter crown
# shows the architecture. Species, exact position and branching are estimated.
prng=random.Random(2773)
def branch(root,axis,L,r,level):
 axis=unit(axis);end=root+axis*L
 TREE.rod(BARK,root,end,r,k=7 if level>2 else 4,r2=r*.64)
 if level<1:return
 for j in range(2 if level<3 else 3):
  a=prng.random()*math.tau
  d=np.array([math.cos(a),prng.uniform(.09,.87),math.sin(a)])
  branch(lerp(root,end,1 if j==0 else prng.uniform(.56,.94)),axis*.68+d*prng.uniform(.48,1.12),L*prng.uniform(.58,.85),r*prng.uniform(.38,.72),level-1)
for x,z,sz in [(-5.51,24.47,1.04),(13.14,30.45,.91),(1.24,25.89,.83)]:
 c=np.array([x,.036,z])
 TREE.rod(BARK,c,c+Y*2.48*sz,.167,k=10,r2=.118)
 TREE.rod(BARK,c,c+Y*.37,.257,k=9,r2=.157)
 for i in range(5):
  a=i*math.tau/5+.1;branch(c+Y*(2.033+.097*i)*sz,np.array([math.cos(a),prng.uniform(.68,1.8),math.sin(a)]),sz*prng.uniform(1.45,2.04),.087,4 if i%2 else 5)


# Unassigned tower service levels: intentionally no invented classroom function or decoration.
for yy in[14.2,18.4,22.2]:
 PARTS['treppen'].slab([(462,690),(547,690),(547,782),(462,782)],yy,BO,holes=[(478,700,501,735)])
 for j in range(19):
  t=j/18;a=pt((489,711),yy+.17+j*.22);PARTS['treppen'].box(WD,a,[1.15,.095,.17])
 for dx in[-.63,.63]:PARTS['treppen'].rod(WD,pt((489,711),yy)+[dx,0,0],pt((489,711),yy+4.18)+[dx,0,0],.065,k=6)

def export(k,path):
 data=bytearray();views=[];acc=[];meshes=[];nodes=[];images=[];textures=[];materials=[]
 def blob(b,target=None,stride=None):
  while len(data)%4:data.append(0)
  v={'buffer':0,'byteOffset':len(data),'byteLength':len(b)}
  if target:v['target']=target
  if stride:v['byteStride']=stride
  views.append(v);data.extend(b);return len(views)-1
 def accessor(a,typ,component=5126):
  a=np.array(a,dtype='<f4' if component==5126 else '<u4');vi=blob(a.tobytes(),34962 if component==5126 else 34963)
  d={'bufferView':vi,'componentType':component,'count':len(a),'type':typ}
  if typ=='VEC3':d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  acc.append(d);return len(acc)-1
 texmap={}
 def tex(name):
  if name not in texmap:
   vi=blob((TEX/name).read_bytes());images.append({'bufferView':vi,'mimeType':'image/jpeg','name':name});textures.append({'source':len(images)-1,'sampler':0});texmap[name]=len(textures)-1
  return texmap[name]
 used=sorted(k.groups);matmap={}
 for m in used:
  nm,f,t,rough,metal=MATS[m];pbr={'baseColorFactor':COLS.get(m,[1,1,1,1]),'roughnessFactor':rough,'metallicFactor':metal}
  d={'name':nm,'pbrMetallicRoughness':pbr,'doubleSided':False,'extras':{'herkunft':'eigene Geometrie / prozedurale Materialien','tag_emissive_linear':[0,0,0],'abend_emissive_linear':[.012,.010,.006]if m==GL else[0,0,0]}}
  if f:
   pbr['baseColorTexture']={'index':tex(f+'.jpg')};d['normalTexture']={'index':tex(f+'_normal.jpg'),'scale':.35 if m==PA else .43 if m in [PATINA,GRASS,BARK] else .28}
  if m in[GL,GI]:d['alphaMode']='BLEND';d['doubleSided']=True
  materials.append(d);matmap[m]=len(materials)-1
 ps=[]
 for m in used:
  a=k.groups[m];p=np.concatenate([x[0]for x in a]);n=np.concatenate([x[1]for x in a]);uv=np.concatenate([x[2]for x in a]);c=np.concatenate([x[3]for x in a]);ps.append({'attributes':{'POSITION':accessor(p,'VEC3'),'NORMAL':accessor(n,'VEC3'),'TEXCOORD_0':accessor(uv,'VEC2'),'COLOR_0':accessor(c,'VEC4')},'material':matmap[m]})
 meshes.append({'name':'TH_'+k.name,'primitives':ps});nodes.append({'name':'TH_'+k.name,'mesh':0,'extras':k.extras})
 doc={'asset':{'version':'2.0','generator':'Theodorianum source-derived reconstruction, CC0'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':nodes,'meshes':meshes,'accessors':acc,'bufferViews':views,'buffers':[{'byteLength':len(data)}],'materials':materials,'textures':textures,'images':images,'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':10497,'wrapT':10497}]}
 s=json.dumps(doc,separators=(',',':'),ensure_ascii=False).encode();s+=b' '*((-len(s))%4);data+=b'\0'*((-len(data))%4)
 path.write_bytes(struct.pack('<III',0x46546c67,2,12+8+len(s)+8+len(data))+struct.pack('<II',len(s),0x4e4f534a)+s+struct.pack('<II',len(data),0x004e4942)+data)
 print(k.name,len(path.read_bytes()),sum(len(q)*3 for q in k.groups.values())//3,flush=True)

# Rear wall atlas is separate, so the school complex does not rely on one coarse AO image.
rear=PARTS['rueckfassaden']
for mat,tris in list(EXT.groups.items()):
 keep=[]
 for tri in tris:
  center=tri[0].mean(0);normal=tri[1][0]
  if abs(normal[1])<.3 and np.dot(normal,np.array([10-center[0],0,15-center[2]]))<0:rear.groups[mat].append(tri)
  else:keep.append(tri)
 EXT.groups[mat]=keep
for mat in list(EXT.groups):
 if not EXT.groups[mat]:del EXT.groups[mat]

for n,k in PARTS.items():
 if n not in ['treppen','nebenbauten']:export(k,OUT/f'{n}_roh.glb')
(OUT/'raeume.json').write_text(json.dumps(ROOMS,ensure_ascii=False,indent=2))
(OUT/'treppen.json').write_text(json.dumps(STAIRS,ensure_ascii=False,indent=2))
(OUT/'oeffnungen.json').write_text(json.dumps(OPENINGS,ensure_ascii=False,indent=2))
(OUT/'tueren.json').write_text(json.dumps(DOORS,ensure_ascii=False,indent=2))
print('ROOMS',len(ROOMS),'CLASSROOMS',sum(q['ausstattung']=='klasse'for q in ROOMS),'DOORS',len(DOORS))
