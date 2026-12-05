"""EGL technical views: actual street geometry + actual city material callbacks.
Not a browser/game screenshot. Buildings are neutral context, no gameplay lighting.
First: node tools/check-street-materials.cjs /tmp/street-materials.json
"""
from pathlib import Path
import sys,json,math,struct
import numpy as np
import moderngl
from PIL import Image,ImageDraw
from glbread import load
ROOT=Path(__file__).resolve().parents[1]/'daemmerungsrand'
ctx=moderngl.create_standalone_context(backend='egl')
shaders=json.load(open('/tmp/street-materials.json'));programs={}
for s in shaders:
    p=ctx.program(vertex_shader=s['vertex'],fragment_shader=s['fragment'])
    if s['mode']=='desktop':programs[s['kind']]=p
    else:p.release()
print('All 16 ground material variants compile:',ctx.info['GL_RENDERER'],flush=True)
neutral=ctx.program(vertex_shader='''#version 330
in vec3 position,normal;uniform mat4 vp;out vec3 n;out float d;
void main(){gl_Position=vp*vec4(position,1.);n=normal;d=gl_Position.w;}''',fragment_shader='''#version 330
in vec3 n;in float d;uniform vec3 color;out vec4 outColor;
void main(){float lit=.45+.65*max(dot(normalize(n),normalize(vec3(-.6,.9,-.3))),0.);vec3 c=pow(color*lit,vec3(1./2.2));outColor=vec4(mix(c,vec3(.62,.67,.68),smoothstep(70.,230.,d)*.5),1.);}''')
textures={}
def texture(path):
    key=str(path)
    if key not in textures:
        im=Image.open(ROOT/path).convert('RGBA');t=ctx.texture(im.size,4,im.tobytes());t.build_mipmaps();t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);t.repeat_x=t.repeat_y=True;textures[key]=t
    return textures[key]
noise=ctx.texture((128,128),4,np.random.default_rng(16).integers(0,255,(128,128,4),dtype='u1').tobytes());noise.build_mipmaps();noise.repeat_x=noise.repeat_y=True
zero=ctx.texture((1,1),4,b'\0\0\0\xff');zero.use(0)
# The encoded SDF has a header row; its data origin is top-down, as in DataTexture.
rim=np.array(Image.open(ROOT/'w/natur/stadtfahrbahn-abstand.png').convert('RGB'));x0=int(rim[0,1,0])+256*int(rim[0,1,1]);z0=int(rim[0,2,0])+256*int(rim[0,2,1]);x0=x0-65536 if x0>32767 else x0;z0=z0-65536 if z0>32767 else z0;step=int(rim[0,3,0]);rim=rim[1:];rand=ctx.texture((rim.shape[1],rim.shape[0]),2,rim[:,:,:2].copy().tobytes());rand.filter=(moderngl.LINEAR,moderngl.LINEAR);rand.repeat_x=rand.repeat_y=False
raster=(x0,z0,1/(rim.shape[1]*step),1/(rim.shape[0]*step))
parts=load(ROOT/'w/t/t000.glb');tiles=json.loads((ROOT/'w/t/index.json').read_text());tilecache={}
def camera(eye,target):
    forward=np.array(target,dtype='f8')-eye;forward/=np.linalg.norm(forward);right=np.cross(forward,[0,1,0]);right/=np.linalg.norm(right);up=np.cross(right,forward)
    view=np.eye(4,dtype='f4');view[:3,:3]=np.array([right,up,-forward]);view[:3,3]=-view[:3,:3]@eye
    f=1/math.tan(math.radians(61)/2);proj=np.zeros((4,4),dtype='f4');proj[0,0]=f/1.6;proj[1,1]=f;proj[2,2]=-(350+.03)/(350-.03);proj[2,3]=-2*350*.03/(350-.03);proj[3,2]=-1
    return view,proj

def render(name,eye,target,wet=0):
    view,proj=camera(np.array(eye),target);fb=ctx.simple_framebuffer((1440,900));fb.use();fb.clear(.62,.67,.68,1);ctx.enable(moderngl.DEPTH_TEST|moderngl.CULL_FACE)
    cx,cz=eye[0],eye[2]
    def val(pr,n,v):
        if n in pr:pr[n].value=v
    def mat(pr,n,v):
        if n in pr:pr[n].write(np.asarray(v,'f4').T.tobytes())
    def setup(pr,kind):
        for n,v in [('modelMatrix',np.eye(4)),('modelViewMatrix',view),('viewMatrix',view),('projectionMatrix',proj),('normalMatrix',view[:3,:3]),('uvTransform',np.eye(3))]:mat(pr,n,v)
        val(pr,'diffuse',(0.79,.746,.672) if kind=='road' else (.7,.67,.60) if kind=='walk' else (.46,.46,.32) if kind=='grass' else (.38,.35,.30));val(pr,'emissive',(0,0,0));val(pr,'metalness',0);val(pr,'roughness',.9);val(pr,'normalScale',(1,1));val(pr,'opacity',1);val(pr,'toneMappingExposure',.8);val(pr,'uWx',(0,0,0,0));val(pr,'uAoC',(0,0,0,0));val(pr,'uStadtWx',(0,wet,0,0));val(pr,'uWT',0);val(pr,'uBodenDa',0);val(pr,'uSteinDa',1);val(pr,'uDreckDa',1);val(pr,'uRandDa',1);val(pr,'uStadtRaster',raster);val(pr,'uPB',(0,0,0,0));val(pr,'isOrthographic',False);val(pr,'ambientLightColor',(.53,.56,.58));val(pr,'cameraPosition',tuple(eye))
        if 'lightProbe' in pr:pr['lightProbe'].write(np.zeros((9,3),'f4').tobytes())
        direct=np.array([-.6,.9,-.3]);direct/=np.linalg.norm(direct);val(pr,'directionalLights[0].direction',tuple(view[:3,:3]@direct));val(pr,'directionalLights[0].color',(2.1,2.0,1.85))
        slot=0
        for n,t in [('map',texture('v/cobble_d.jpg' if kind=='road' else 'v/platten_d.jpg' if kind=='walk' else 'w/natur/stadtwiese-512.webp' if kind=='grass' else 'v/platten_d.jpg')),('normalMap',texture('v/cobble_n.jpg')),('uPN',noise),('uPM',zero),('tStadtStein',texture('w/natur/stadtstein-relief.webp')),('tStrassenrand',rand),('tStadtDreck',texture('w/natur/strassenschmutz-512.webp')),('uT2',texture('v/erde.jpg')),('uBodenBild',zero)]:
            if n in pr:t.use(slot);pr[n]=slot;slot+=1
    def draw(n,p,ix,ground=True):
        tri=p[ix];minx=tri[:,:,0].min(1);maxx=tri[:,:,0].max(1);minz=tri[:,:,2].min(1);maxz=tri[:,:,2].max(1);keep=(minx<cx+150)&(maxx>cx-150)&(minz<cz+150)&(maxz>cz-150);tri=tri[keep]
        if not len(tri):return
        norm=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);size=np.linalg.norm(norm,axis=1);good=size>1e-8;tri=tri[good];norm=norm[good]/size[good,None];p=tri.reshape(-1,3);norm=np.repeat(norm[:,None,:],3,1).reshape(-1,3)
        kind='road' if n=='Fahrweg' else 'walk' if n=='Gehwegplatten' else 'grass' if n=='Boden' or n.startswith(('Wiese','Ufergrün')) else 'curb' if ground and n=='Kalkstein' else None
        if kind:
            pr=programs[kind];setup(pr,kind);uv=p[:,[0,2]]*[.5,-.5];vbo=ctx.buffer(np.c_[p,norm,uv].astype('f4').tobytes());vao=ctx.vertex_array(pr,[(vbo,'3f 3f 2f','position','normal','uv')],skip_errors=True)
        else:
            pr=neutral;mat(pr,'vp',proj@view);color=(.42,.37,.31)
            if any(k in n.lower() for k in ['dach','schiefer','ziegel']):color=(.18,.16,.15)
            elif any(k in n.lower() for k in ['glas','fenster','scheibe']):color=(.07,.09,.10)
            elif 'wasser' in n.lower():color=(.10,.24,.31)
            val(pr,'color',color);vbo=ctx.buffer(np.c_[p,norm].astype('f4').tobytes());vao=ctx.vertex_array(pr,[(vbo,'3f 3f','position','normal')])
        vao.render();vao.release();vbo.release()
    for n,p,ix in parts:
        if 'laub' not in n.lower():draw(n,p,ix)
    for t in tiles:
        if t['f']=='t000.glb' or t['n'].startswith('T01') or math.hypot(t['x']-cx,t['z']-cz)>150+t['r']:continue
        if t['f'] not in tilecache:tilecache[t['f']]=load(ROOT/'w/t'/t['f'])
        for n,p,ix in tilecache[t['f']]:
            if 'laub' not in n.lower():draw(n,p,ix,False)
    image=Image.frombytes('RGB',fb.size,fb.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM);d=ImageDraw.Draw(image);d.rectangle((0,0,1440,27),fill=(30,30,30));d.text((12,8),name+' | Technical EGL view: actual street geometry/material; neutral buildings, no gameplay lighting',fill='white');out=Path('/tmp')/(name+'.png');image.save(out);fb.release();print(out,flush=True)
render('western-east-dry',[195,1.8,-91],[225,1.3,-103])
render('western-east-wet',[195,1.8,-91],[225,1.3,-103],.8)
render('western-overview',[195,26,-76],[218,0,-103])
render('rathaus-ground',[518,1.8,-183],[544,.3,-194])
