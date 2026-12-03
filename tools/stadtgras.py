"""Wo in der Stadt wirklich Wiese sichtbar ist: Grund-Wiese (t000) minus alles, was darueber liegt (Wege, Pflaster,
Hoefe aus allen Kacheln), minus Gebaeude/Mauern (Belegungsraster w/occ), minus Wasser. Ausgabe w/natur/stadtgras.png
(1 m je Pixel, weiss = Gras) + stadtgras.json"""
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(__file__));from glbread import load
from PIL import Image,ImageDraw
R=os.path.join(os.path.dirname(__file__),'..','daemmerungsrand')
X0,Z0,X1,Z1,RS=-420.0,-370.0,420.0,370.0,1.0;W,H=int((X1-X0)/RS),int((Z1-Z0)/RS);SS=2
wi=Image.new('L',(W*SS,H*SS),0);co=Image.new('L',(W*SS,H*SS),0);dw=ImageDraw.Draw(wi);dc=ImageDraw.Draw(co)
f=lambda p:((p[0]-X0)/RS*SS,(p[2]-Z0)/RS*SS)
for fn in sorted(glob.glob(R+'/w/t/*.glb')):
  try:M=load(fn)
  except Exception as e:continue
  for nm,P,I in M:
    T=P[I];mn=T.min(1);mx=T.max(1);sel=(mx[:,0]>X0)&(mn[:,0]<X1)&(mx[:,2]>Z0)&(mn[:,2]<Z1)
    if not sel.any():continue
    if nm in('Wiese · scanbasiert','Ufergrün'):
      for t in T[sel]:dw.polygon([f(p) for p in t],fill=255)
      continue
    if nm.startswith('Boden') or nm.startswith('Wasser'):continue
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ny=np.abs(n[:,1])/(np.linalg.norm(n,axis=1)+1e-9)
    sel&=(ny>0.6)&(mx[:,1]<3.0)
    for t in T[sel]:dc.polygon([f(p) for p in t],fill=255)
wi=np.array(wi.resize((W,H),Image.BOX))>128;co=np.array(co.resize((W,H),Image.BOX))>40
# Belegung
oc=np.zeros((H,W),bool)
for j in range(H):
  z=Z0+(j+0.5)*RS;gz=int((z+1350)*2)
  for i in range(W):
    x=X0+(i+0.5)*RS;gx=int((x+1250)*2);ti,tj=gx//500,gz//500
    p=R+'/w/occ/%d_%d.png'%(ti,tj)
    if p not in load.__dict__.setdefault('c',{}):
      load.c[p]=np.array(Image.open(p).convert('L'))>127 if os.path.exists(p) else None
    a=load.c[p]
    if a is not None and a[gz%500,gx%500]:oc[j,i]=True
J=json.load(open(R+'/w/pader/pader.json'));Mk=J['maske'];pm=np.array(Image.open(R+'/w/pader/maske.png'))
wa=np.zeros((H,W),bool)
for j in range(H):
  for i in range(W):
    x=X0+(i+0.5)*RS;z=Z0+(j+0.5)*RS;a=int((x-Mk['x0'])/Mk['r']);b=int((z-Mk['z0'])/Mk['r'])
    if 0<=a<Mk['w'] and 0<=b<Mk['h'] and pm[b,a]>60:wa[j,i]=True
g=wi&~co&~oc&~wa
Image.fromarray((g*255).astype(np.uint8)).save(R+'/w/natur/stadtgras.png',optimize=True)
json.dump({'x0':X0,'z0':Z0,'r':RS,'w':W,'h':H},open(R+'/w/natur/stadtgras.json','w'))
print('Wiese',wi.sum(),'bedeckt',(wi&co).sum(),'belegt',(wi&oc).sum(),'Gras',g.sum())
