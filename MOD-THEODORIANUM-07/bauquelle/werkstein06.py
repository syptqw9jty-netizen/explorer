"""CC0. Procedural limestone, paving and metre-based GLB writer for the Kamp."""
from pathlib import Path
import math, json, struct, random, io
from collections import defaultdict
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image
D=Path(__file__).resolve().parents[1]
A=np.array
def unit(t):return t/np.linalg.norm(t)
def r3(x,y):return A([x[0],y,x[1]])
Y=A([0,1.,0])
def tex(name,N,seed,base):
 rng=np.random.default_rng(seed)
 yy,xx=np.mgrid[:N,:N]/N
 def band(n,ratio=1):
  z=rng.normal(size=(int(n*ratio),n));p=map_coordinates(z,[yy*z.shape[0],xx*n],order=3,mode='grid-wrap')
  return p/p.std()
 cloud=band(6)+.47*band(14);stain=np.clip(band(13)*.75+cloud+.3*band(64)-.85,0,2.4)
 grain=band(64,2);g=band(145);dust=rng.normal(size=(N,N))
 vein=(.52*band(6,7)+.33*band(14,9)+.25*band(19,5))
 pits=np.maximum(0,(g+.6*dust+.3*grain)-1.48)
 if name=='Kleinpflaster':
  sy=yy*16+.033*cloud+.014*g;sx=xx*10+.5*np.floor(sy)+.016*cloud+.013*grain
  joint=np.minimum(np.minimum(sy%1,1-sy%1),np.minimum(sx%1,1-sx%1)*1.6)
  grip=np.clip((joint-.016)*11,0,1)
  swatch=rng.normal(size=(16,10))[np.floor(sy).astype(int)%16,np.floor(sx).astype(int)%10]
  h=4.2*grip+1.35*swatch+.8*cloud+.34*grain+.26*g+.24*dust-.41*pits
  v=-38*(1-grip)+14*swatch+5*cloud+5*grain+6*g+7*dust-6*pits
 else:
  h=.8*cloud+.81*vein+.5*grain+.21*g+.17*dust-.56*pits
  v=6*cloud+7*vein+4*grain+4*g+7*dust-14*pits-9*stain
 color=A(base)+v[:,:,None]+(band(8)*3-stain*2.7)[:,:,None]*A([1,.3,-1.2])
 rough=np.clip(203+v*.45+10*grain+13*stain,151,248)
 q=gaussian_filter(h,.56,mode='wrap')
 du=(np.roll(q,-1,1)-np.roll(q,1,1))*.31
 dv=(np.roll(q,-1,0)-np.roll(q,1,0))*.31
 normals=np.stack([-du,-dv,np.ones_like(du)],-1);normals/=np.linalg.norm(normals,axis=-1,keepdims=True)
 for role,img in [('farbe',color),('normal',127.5+127.5*normals),('rauheit',rough)]:
  path=D/'texturen'/('K06_'+name+'_'+role+'.jpg')
  Image.fromarray(np.uint8(np.clip(img,0,255))).save(path,quality=89 if role!='normal' else 91,subsampling=0,optimize=True)
def maps():
 tex('Kalkstein',768,435,(196,187,172))
 tex('Kleinpflaster',512,228,(136,132,126))
# metres per repeat, stone type, linear baseColorFactor
MATS={'Bruchstein':(1.05,'Kalkstein',(.85,.84,.83)),'Haustein':(1.38,'Kalkstein',(.94,.92,.89)),'Fuge':(1.33,'Kalkstein',(.37,.37,.35)),
'Platten':(1.6,'Kalkstein',(.69,.7,.73)),'Basalt':(1.13,'Kalkstein',(.38,.41,.45)),'Eisen':(.5,'Kalkstein',(.063,.067,.067)),'Kopfstein':(1.76,'Kleinpflaster',(1.,1.,1.))}
class Model:
 def __init__(self,name):
  self.name=name;self.groups=defaultdict(lambda:[[],[]])
 def face(self,m,pts,col=1.,wish=None,tex=None):
  p=np.array(pts,float)
  ng=np.cross(p[1]-p[0],p[2]-p[0])
  if np.linalg.norm(ng)<1.e-9:raise ValueError((m,p))
  n=unit(ng)
  if wish is not None and n@wish<0:
   p=p[::-1];n=-n
   if tex is not None:tex=tex[::-1]
   if np.ndim(col)==2:col=col[::-1]
  if tex is None:
   if abs(n[1])>.75:tu,tv=A([1.,0,0]),A([0.,0,1])
   elif abs(n[0])>abs(n[2]):tu,tv=A([0.,0,1]),-Y
   else:tu,tv=A([1.,0,0]),-Y
   uv=np.stack([p@tu,p@tv],1)/MATS[m][0]
  else:uv=A(tex)
  dx=p[1]-p[0];dy=p[2]-p[0];a,b=uv[1]-uv[0];c,d=uv[2]-uv[0]
  t=unit((d*dx-b*dy)*np.sign(a*d-b*c));sign=np.sign(a*d-b*c)
  vs,fs=self.groups[m];k=len(vs)
  co=np.clip(np.broadcast_to(col,(len(p),3)),.004,1.)
  vs.extend(np.hstack((p, np.tile(n,(len(p),1)),uv,np.tile([*t,sign],(len(p),1)),co)))
  for j in range(1,len(p)-1):fs.extend([k,k+j,k+j+1])
 def prism(self,m,xz,lo,hi,col=1,cap=True,bottom=False,sides=True):
  pts=A(xz)
  if np.cross(np.r_[pts[1]-pts[0],0],np.r_[pts[2]-pts[0],0])[2]<0:pts=pts[::-1]
  lower=[r3(x,lo(x) if callable(lo) else lo) for x in pts]
  upper=[r3(x,hi(x) if callable(hi) else hi) for x in pts]
  if cap:self.face(m,upper,col,Y)
  if bottom:self.face(m,lower,np.array(col)*.55,-Y)
  if sides:
   for j in range(len(pts)):
    self.face(m,[lower[j-1],upper[j-1],upper[j],lower[j]],np.array(col)*.86)
 def save(self):
  data=bytearray()
  g={'asset':{'version':'2.0','generator':'Theodorianum 06 | CC0 | Werkstein'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':'TH_'+self.name}],'meshes':[{'name':self.name,'primitives':[]}],'materials':[],'textures':[],'images':[],'buffers':[],'accessors':[],'bufferViews':[]}
  def view(raw,tar=None):
   v={'buffer':0,'byteOffset':len(data),'byteLength':len(raw)}
   if tar:v['target']=tar
   g['bufferViews'].append(v);data.extend(raw);data.extend(bytes(-len(data)%4));return len(g['bufferViews'])-1
  def attr(a,typ,component=5126,pos=False):
   info={'bufferView':view(a.tobytes(),34963 if typ=='SCALAR' else 34962),'componentType':component,'count':len(a),'type':typ}
   if pos:info.update(min=a.min(0).tolist(),max=a.max(0).tolist())
   if component==5121:info['normalized']=True
   g['accessors'].append(info);return len(g['accessors'])-1
  imgs={}
  def image(kind,role):
   name='K06_'+kind+'_'+role
   if name not in imgs:
    k=len(imgs);imgs[name]=k;g['textures'].append({'name':name,'source':k})
    g['images'].append({'name':name,'mimeType':'image/jpeg','bufferView':view((D/'texturen'/(name+'.jpg')).read_bytes())})
   return {'index':imgs[name]}
  tris=0
  for mat,(vs,fs) in self.groups.items():
   _,kind,color=MATS[mat];i=len(g['materials'])
   m={'name':'TH_K06_'+mat,'pbrMetallicRoughness':{'baseColorFactor':[*color,1],'baseColorTexture':image(kind,'farbe'),'metallicFactor':.45 if mat=='Eisen' else 0,'roughnessFactor':1,'metallicRoughnessTexture':image(kind,'rauheit')},'normalTexture':dict(image(kind,'normal'),scale={'Bruchstein':1.39,'Kopfstein':.94,'Haustein':.62}.get(mat,.75))}
   g['materials'].append(m)
   v=A(vs,dtype='<f4');f=A(fs,dtype='<u2' if len(v)<65536 else '<u4')
   assert np.isfinite(v).all() and f.max()<len(v)
   attrs={'POSITION':attr(v[:,:3],'VEC3',pos=True),'NORMAL':attr(v[:,3:6],'VEC3'),'TEXCOORD_0':attr(v[:,6:8],'VEC2'),'TANGENT':attr(v[:,8:12],'VEC4'),'COLOR_0':attr(np.uint8(np.c_[v[:,12:15],np.ones(len(v))]*255+.5),'VEC4',5121)}
   g['meshes'][0]['primitives'].append({'attributes':attrs,'material':i,'indices':attr(f,'SCALAR',5123 if f.dtype.itemsize==2 else 5125)})
   tris+=len(fs)//3
  g['buffers'].append({'byteLength':len(data)})
  h=json.dumps(g,separators=(',',':')).encode();h+=b' '*(-len(h)%4)
  size=28+len(h)+len(data);out=struct.pack('<4sIII4s',b'glTF',2,size,len(h),b'JSON')+h+struct.pack('<I4s',len(data),b'BIN\0')+data
  (D/(self.name+'.glb')).write_bytes(out)
  print(self.name,size,tris,len(self.groups));assert size<5000000 and tris<60000
