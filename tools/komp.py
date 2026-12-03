import pygltflib,numpy as np,sys
def acc(g,i):
  a=g.accessors[i];bv=g.bufferViews[a.bufferView];b=g.binary_blob()
  dt={5126:np.float32,5125:np.uint32,5123:np.uint16}[a.componentType];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a.type]
  o=(bv.byteOffset or 0)+(a.byteOffset or 0);return np.frombuffer(b,dt,a.count*n,o).reshape(a.count,n) if n>1 else np.frombuffer(b,dt,a.count,o)
def comps(I,nv):
  p=np.arange(nv)
  def f(x):
    while p[x]!=x:p[x]=p[p[x]];x=p[x]
    return x
  T=I.reshape(-1,3)
  for a,b,c in T:
    ra,rb,rc=f(a),f(b),f(c);p[rb]=ra;p[f(rc)]=ra
  return np.array([f(t[0]) for t in T])
if __name__=='__main__':
  g=pygltflib.GLTF2().load(sys.argv[1])
  for m in g.meshes:
    for pr in m.primitives:
      I=acc(g,pr.indices);P=acc(g,pr.attributes.POSITION);c=comps(I,len(P));u,cnt=np.unique(c,return_counts=True)
      print(g.materials[pr.material].name,len(I)//3,'komp',len(u),'tris/komp median',np.median(cnt),'max',cnt.max())
