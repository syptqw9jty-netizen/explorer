// CPU geometry/lifecycle regression check; optional shader export for driver compilation.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const base=path.resolve(__dirname,'../daemmerungsrand');global.THREE=require(base+'/three.min.js');global.window={THREE};
vm.runInThisContext(fs.readFileSync(base+'/bordsteine.js','utf8'));
const data=JSON.parse(fs.readFileSync(base+'/w/natur/bordsteine.json','utf8')),C=window.BordsteinDetails;
const stones=C.stones(data);assert(stones.length>data.metres*.5&&stones.length<data.metres*2,'stone count scales with covered street length');
for(const s of stones){assert(Object.values(s).every(Number.isFinite));assert(Math.abs(Math.hypot(s.nx,s.nz)-1)<1e-5);assert(s.length>.05&&s.length<1.6);assert(s.y===.12)}
assert.deepEqual(stones,C.stones(data),'repeat visits keep the same stones');
const g=C.geometry(),p=g.attributes.position,n=g.attributes.normal;assert(p.count<180);let minY=Infinity,maxY=-Infinity;
for(let i=0;i<p.count;i++){minY=Math.min(minY,p.getY(i));maxY=Math.max(maxY,p.getY(i));assert(Math.abs(Math.hypot(n.getX(i),n.getY(i),n.getZ(i))-1)<1e-5)}
for(let i=0;i<p.count;i+=3){const a=new THREE.Vector3().fromBufferAttribute(p,i),b=new THREE.Vector3().fromBufferAttribute(p,i+1),c=new THREE.Vector3().fromBufferAttribute(p,i+2);assert(b.sub(a).cross(c.sub(a)).length()>1e-8,'non-degenerate triangle')}
assert(minY>=-.105&&maxY<.004);g.dispose();
let calls=0;global.fetch=async()=>{calls++;return{ok:true,json:async()=>data}};
(async()=>{for(const mobile of [false,true]){
 const scene=new THREE.Scene(),point={x:0,z:0};let light=false,valid=true;
 const c=C({scene,mobile,noise:null,weather:new Float32Array(4),position:()=>point,light:()=>light,valid:()=>valid});
 c.update(.5,false);assert.equal(scene.children.length,0);c.update(.5,true);for(let i=0;i<8;i++)await Promise.resolve();
 for(const [x,z] of [[0,0],[196,-95],[-190,120],[500,500],[0,0]]){point.x=x;point.z=z;c.update(2.1,true);const s=c.inspect();assert(s.visible<=(mobile?384:768));assert(s.drawCalls<=1);const mesh=scene.children[0];for(let j=0;j<mesh.count;j++){const m=new THREE.Matrix4();mesh.getMatrixAt(j,m);assert(m.determinant()>0,'no mirrored stone normals')}}
 light=true;c.update(2.1,true);assert(c.inspect().visible<=160);valid=false;c.update(2.1,true);assert.equal(c.inspect().visible,0);c.dispose();assert.equal(scene.children.length,0);
 }
 console.log('Curbs:',data.metres,'m,',stones.length,'stable stones;',p.count/3,'triangles per visible stone; bounded buffers, light mode, cut-outs, disposal OK');
 if(process.argv[2]){
  const sh={uniforms:{},vertexShader:THREE.ShaderLib.standard.vertexShader,fragmentShader:THREE.ShaderLib.standard.fragmentShader};C.material({noise:null,weather:new Float32Array(4)}).onBeforeCompile(sh);
  function expand(s){return s.replace(/#include <(\w+)>/g,(_,k)=>expand(THREE.ShaderChunk[k])).replace(/NUM_(?:DIR|POINT|SPOT|HEMI|RECT_AREA)_LIGHTS|NUM_(?:DIR|POINT|SPOT)_LIGHT_SHADOWS|NUM_CLIPPING_PLANES|UNION_CLIPPING_PLANES/g,'0')}
  const vertex='#version 330\n#define attribute in\n#define varying out\n#define texture2D texture\n#define USE_INSTANCING\n#define USE_INSTANCING_COLOR\n#define HIGH_PRECISION\nuniform mat4 modelMatrix,modelViewMatrix,projectionMatrix,viewMatrix;uniform mat3 normalMatrix;uniform vec3 cameraPosition;uniform bool isOrthographic;in vec3 position,normal,instanceColor;in vec2 uv;in mat4 instanceMatrix;\n'+expand(sh.vertexShader);
  const fragment='#version 330\n#define varying in\n#define texture2D texture\n#define gl_FragColor outColor\n#define HIGH_PRECISION\n#define USE_COLOR\nout vec4 outColor;uniform mat4 viewMatrix;uniform vec3 cameraPosition;uniform bool isOrthographic;vec4 linearToOutputTexel(vec4 x){return x;}\n'+expand(sh.fragmentShader);
  fs.writeFileSync(process.argv[2],JSON.stringify({vertex,fragment}));
 }
})().catch(e=>{console.error(e);process.exit(1)});
