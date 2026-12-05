"""Optional EGL shader validation / isolated road-detail preview (not a game screenshot).
Run node tools/check-road-edges.cjs /tmp/road-render.json first.
Requires moderngl, numpy, Pillow; uses the existing glbread.py.
"""
from pathlib import Path
import sys
import json, moderngl, numpy as np
from PIL import Image
ctx=moderngl.create_standalone_context(backend='egl');data=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/road-render.json'));programs={}
for s in data['shaders']:
 try:programs[s['type']]=ctx.program(vertex_shader=s['vertex'],fragment_shader=s['fragment']);print(s['type'],'shader OK')
 except Exception as e:print(s['type'],e);raise
for s in data['shaders']:
 for mode in ['desktop','weather-off']:
  fragment=s['fragment'].replace('#define WXL\n','')
  if mode=='weather-off':fragment=fragment.replace('#define WX\n','')
  ctx.program(vertex_shader=s['vertex'],fragment_shader=fragment).release()
print('Desktop and weather-off shaders OK')
print('Driver:',ctx.info['GL_RENDERER'])
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent));from glbread import load
R=str(Path(__file__).resolve().parents[1]/'daemmerungsrand')+'/'
site=json.load(open(R+'w/natur/strassenraender.json'))['inlets'][0]
x,z,y,nx,nz=site[:5]
center=np.array([x,y,z]);eye=center+np.array([-nx*1.7-nz*1.6,1.3,-nz*1.7+nx*1.6]);target=center+np.array([nx*.1,0,nz*.1]);forward=(target-eye);forward/=np.linalg.norm(forward);right=np.cross(forward,[0,1,0]);right/=np.linalg.norm(right);up=np.cross(right,forward)
view=np.eye(4,dtype='f4');view[:3,:3]=np.array([right,up,-forward]);view[:3,3]=-view[:3,:3]@eye
f=1/math.tan(math.radians(53)/2);proj=np.zeros((4,4),dtype='f4');proj[0,0]=f/1.5;proj[1,1]=f;proj[2,2]=-(80+.03)/(80-.03);proj[2,3]=-2*80*.03/(80-.03);proj[3,2]=-1
fb=ctx.simple_framebuffer((1200,800));fb.use();fb.clear(.42,.49,.53,1);ctx.enable(moderngl.DEPTH_TEST|moderngl.CULL_FACE)
rng=np.random.default_rng(16);noise=ctx.texture((64,64),4,rng.integers(0,255,(64,64,4),dtype='u1').tobytes());noise.filter=(moderngl.LINEAR,moderngl.LINEAR);noise.repeat_x=noise.repeat_y=True;noise.use(0)
def setup(pr,color,metal,rough):
 def val(n,v):
  if n in pr:pr[n].value=v
 def mat(n,v):
  if n in pr:pr[n].write(np.asarray(v,'f4').T.tobytes())
 mat('modelMatrix',np.eye(4));mat('modelViewMatrix',view);mat('viewMatrix',view);mat('projectionMatrix',proj);mat('normalMatrix',view[:3,:3]);val('diffuse',tuple(color));val('emissive',(0,0,0));val('metalness',metal);val('roughness',rough);val('opacity',1);val('toneMappingExposure',.68);val('uWx',(0,0,0,0));val('uAoC',(0,0,0,0));val('uWT',0);val('uPN',0);val('uEdgeNoise',0);val('uEdgeWeather',(0,0,0,0));val('uEdgeRadius',62);val('isOrthographic',False);val('ambientLightColor',(.48,.50,.53));val('cameraPosition',tuple(eye))
 if 'lightProbe' in pr:pr['lightProbe'].write(np.zeros((9,3),'f4').tobytes())
 direct=np.array([.908,.259,.330]);direct/=np.linalg.norm(direct);val('directionalLights[0].direction',tuple(view[:3,:3]@direct));val('directionalLights[0].color',(2.4,2.24,2.04))
def render_obj(o):
 pr=programs[o['type']];setup(pr,o['color'],o['metal'],o['rough']);p=np.array(o['positions'],'f4').reshape(-1,3);n=np.array(o['normals'],'f4').reshape(-1,3);vbo=ctx.buffer(np.c_[p,n].astype('f4').tobytes());inst=ctx.buffer(np.array(o['matrices'],'f4').tobytes());cols=ctx.buffer(np.array(o['colors'],'f4').tobytes());buf=[(vbo,'3f 3f','position','normal'),(inst,'16f /i','instanceMatrix')];
 if 'instanceColor' in pr:buf.append((cols,'3f /i','instanceColor'))
 ix=ctx.buffer(np.array(o['indices'],'u4').tobytes()) if o.get('indices') else None
 vao=ctx.vertex_array(pr,buf,index_buffer=ix);vao.render(instances=o['count']);vao.release();vbo.release();inst.release();cols.release()
# Base surface is the real source geometry, with neutral material for isolated detail review.
for name,p,ix in load(R+'w/t/t000.glb'):
 if name not in ['Fahrweg','Gehwegplatten','Boden','Höfe'] and not name.startswith('Fahrbahn'):continue
 tri=p[ix];mid=tri.mean(axis=1);keep=(np.abs(mid[:,0]-x)<80)&(np.abs(mid[:,2]-z)<80)
 tri=tri[keep];
 if not len(tri):continue
 normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1)[:,None],1e-10)
 render_obj({'type':'chip','count':1,'positions':tri.flatten().tolist(),'normals':np.repeat(normal[:,None,:],3,1).flatten().tolist(),'matrices':np.eye(4).T.flatten().tolist(),'colors':[1,1,1],'color':[.20,.18,.14] if name=='Boden' else [.36,.34,.29] if name=='Gehwegplatten' else [.26,.25,.23],'metal':0,'rough':.9})
for o in data['objects']:render_obj(o)
Image.frombytes('RGB',fb.size,fb.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(sys.argv[2] if len(sys.argv)>2 else '/tmp/road-shader-review.png')
