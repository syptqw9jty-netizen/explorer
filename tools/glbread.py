import json,struct,numpy as np
def load(path):
  b=open(path,'rb').read();l=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+l]);l1=struct.unpack('<I',b[20+l:24+l])[0];bn=b[28+l:28+l+l1]
  def acc(k):
    a=j['accessors'][k];bv=j['bufferViews'][a['bufferView']];ct={5126:'f4',5123:'u2',5125:'u4',5121:'u1',5122:'i2',5120:'i1'}[a['componentType']];nc={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
    o=bv.get('byteOffset',0)+a.get('byteOffset',0);st=bv.get('byteStride',0);sz=np.dtype(ct).itemsize*nc
    if not st or st==sz: r=np.frombuffer(bn,dtype='<'+ct,count=a['count']*nc,offset=o).reshape(-1,nc)
    else: r=np.array([np.frombuffer(bn,dtype='<'+ct,count=nc,offset=o+i*st) for i in range(a['count'])])
    if a.get('normalized'): r=r.astype('f8')/{'i2':32767.,'i1':127.,'u2':65535.,'u1':255.}[ct]
    return r
  out=[]
  def walk(ni,M):
    n=j['nodes'][ni];L=np.eye(4)
    if 'matrix' in n: L=np.array(n['matrix']).reshape(4,4).T
    else:
      t=n.get('translation',[0,0,0]);s=n.get('scale',[1,1,1]);q=n.get('rotation',[0,0,0,1])
      x,y,z,w=q;R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
      L[:3,:3]=R*np.array(s);L[:3,3]=t
    W=M@L
    if 'mesh' in n:
      for p in j['meshes'][n['mesh']]['primitives']:
        P=acc(p['attributes']['POSITION']).astype('f8');P=(np.c_[P,np.ones(len(P))]@W.T)[:,:3]
        I=acc(p['indices']).reshape(-1,3) if 'indices' in p else np.arange(len(P)).reshape(-1,3)
        out.append((j['materials'][p['material']]['name'] if 'material' in p else '',P,I))
    for c in n.get('children',[]): walk(c,W)
  for r in j['scenes'][j.get('scene',0)]['nodes']: walk(r,np.eye(4))
  return out
