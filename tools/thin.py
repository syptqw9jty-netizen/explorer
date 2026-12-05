# Laub ausduennen: Blaetter (Zusammenhangskomponenten) zufaellig behalten und vergroessern, duenne Zweige weglassen
import pygltflib,numpy as np,sys,struct
sys.path.insert(0,'/home/claude/tools2');from komp import acc,comps
src,dst,lbud,bk=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
g=pygltflib.GLTF2().load(src);rng=np.random.default_rng(7)
blob=bytearray();newacc=[];newbv=[]
def add(arr,typ,ct,target=None):
  global blob
  while len(blob)%4:blob+=b'\0'
  o=len(blob);by=arr.tobytes();blob+=by
  newbv.append(pygltflib.BufferView(buffer=0,byteOffset=o,byteLength=len(by),target=target))
  a=pygltflib.Accessor(bufferView=len(newbv)-1,componentType=ct,count=len(arr),type=typ)
  if typ=='VEC3':a.min=arr.min(0).tolist();a.max=arr.max(0).tolist()
  newacc.append(a);return len(newacc)-1
leaf=[(m,p) for m in g.meshes for p in m.primitives if g.materials[p.material].name.startswith('leaf')]
LT=sum(g.accessors[p.indices].count//3 for m,p in leaf);keep=min(1.0,lbud/max(LT,1))
tot=0
for m in g.meshes:
  for p in m.primitives:
    I=acc(g,p.indices).astype(np.int64);T=I.reshape(-1,3);atts={k:acc(g,v) for k,v in p.attributes.__dict__.items() if v is not None}
    P=atts['POSITION'].copy();c=comps(I,len(P));u,inv=np.unique(c,return_inverse=True)
    isleaf=g.materials[p.material].name.startswith('leaf')
    if isleaf:
      kk=rng.random(len(u))<keep;sel=kk[inv];s=1/np.sqrt(keep)**1.15
      for ci in np.nonzero(kk)[0]:
        vs=np.unique(T[inv==ci]);cen=P[vs].mean(0);P[vs]=cen+(P[vs]-cen)*s
    else:
      ext=np.array([np.ptp(P[np.unique(T[inv==ci])],0).min() for ci in range(len(u))])
      sel=(ext>=np.quantile(ext,bk))[inv] if bk>0 else np.ones(len(T),bool)
    T2=T[sel];vs,ni=np.unique(T2,return_inverse=True);tot+=len(T2)
    atts['POSITION']=P
    na={}
    for k,v in atts.items():
      arr=np.ascontiguousarray(v[vs]).astype(np.float32);typ={1:'SCALAR',2:'VEC2',3:'VEC3',4:'VEC4'}[arr.shape[1] if arr.ndim>1 else 1]
      na[k]=add(arr,typ,5126,34962)
    p.indices=add(ni.reshape(-1).astype(np.uint32),'SCALAR',5125,34963)
    for k in na:setattr(p.attributes,k,na[k])
# Bilder mitnehmen
for im in g.images:
  if im.bufferView is not None:
    bv=g.bufferViews[im.bufferView];b=g.binary_blob()[(bv.byteOffset or 0):(bv.byteOffset or 0)+bv.byteLength]
    while len(blob)%4:blob+=b'\0'
    newbv.append(pygltflib.BufferView(buffer=0,byteOffset=len(blob),byteLength=len(b)));blob+=b;im.bufferView=len(newbv)-1
g.accessors=newacc;g.bufferViews=newbv;g.buffers=[pygltflib.Buffer(byteLength=len(blob))];g.set_binary_blob(bytes(blob));g.save_binary(dst)
print(dst,'tris',tot,'keep',round(keep,2))
