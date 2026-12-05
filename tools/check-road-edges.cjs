// CPU/load/streaming/slope checks with the game's actual Three r128.
// Optional argument exports real injected shaders and a review scene for EGL validation.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const base=path.resolve(__dirname,'../daemmerungsrand');global.THREE=require(base+'/three.min.js');global.window={THREE};
vm.runInThisContext(fs.readFileSync(base+'/strassenraender.js','utf8'));
const C=window.Strassenraender,data=JSON.parse(fs.readFileSync(base+'/w/natur/strassenraender.json','utf8'));
assert(data.metres>45000&&data.metres<70000);assert(data.inlets.length>100&&data.covers.length>30);
for(const s of data.segments){assert.equal(s.length,13);assert(s.every(Number.isFinite));assert(Math.abs(Math.hypot(s[4],s[5])-1)<2e-6);assert(s[6]>=s[8]);assert(s[7]>=s[9]);assert(Math.hypot(s[2]-s[0],s[3]-s[1])<3.01)}
const all=C.samples(data);for(const s of all){assert(Object.values(s).every(Number.isFinite));assert(s.length>.04&&s.length<1.6);assert(s.y>=s.road)}
const selected=[37,987,1576];assert.deepEqual(C.samples({segments:selected.map(i=>data.segments[i]),ids:selected}),all.filter(s=>selected.includes(s.id)),'local construction must preserve global stone positions');
const g=C.geometry(),triangles={};for(const [k,v] of Object.entries(g)){const p=v.attributes.position,n=v.attributes.normal;triangles[k]=(v.index?v.index.count:p.count)/3;assert(Array.from(p.array).every(Number.isFinite));assert(Array.from(n.array).every(Number.isFinite));for(let i=0;i<n.count;i++)assert(Math.abs(Math.hypot(n.getX(i),n.getY(i),n.getZ(i))-1)<1e-5);v.dispose()}
function road(slope=.12,cross=.04,x=0,z=0){const p=[],uv=[],ix=[];for(let i=0;i<5;i++){for(const side of [-1,1]){p.push(x+side*3,80+i*2*slope+side*3*cross,z+i*2);uv.push((side+1)/2,i)}}for(let i=0;i<4;i++){let b=i*2;ix.push(b,b+2,b+1,b+1,b+2,b+3)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return new THREE.Mesh(g,new THREE.MeshStandardMaterial())}
const incline=road();const e=C.meshEdges(incline);assert.equal(e.length,8,'only the two longitudinal sides, no transverse caps');for(const r of e){assert(Math.abs(r.az-.12)<1e-5);assert(Math.abs(r.ax-.04)<1e-5);assert(Math.sign(r.nx)===Math.sign(r.x0));assert(Math.abs(r.nz)<1e-6)}
let calls=0;global.fetch=async()=>{calls++;return{ok:true,json:async()=>data}};
async function flush(){for(let i=0;i<12;i++)await Promise.resolve()}
function exportScene(scene,file){
const html=fs.readFileSync(base+'/westerntor.html','utf8');
for(const line of html.split('\n'))if(line.startsWith('THREE.ShaderChunk.'))vm.runInThisContext(line);
global.UWT={value:0};global.NT=null;
vm.runInThisContext(html.slice(html.indexOf('var WOLKE_GLSL='),html.indexOf('function graMat(){')));
const result={objects:[],shaders:[]};for(const m of scene.children){if(!m.isInstancedMesh||!m.count)continue;const geom=m.geometry;result.objects.push({type:m.name.split(' · ')[1],count:m.count,positions:Array.from(geom.attributes.position.array),normals:Array.from(geom.attributes.normal.array),uv:Array.from(geom.attributes.uv.array),indices:geom.index?Array.from(geom.index.array):null,matrices:Array.from(m.instanceMatrix.array.slice(0,m.count*16)),colors:Array.from(m.instanceColor.array.slice(0,m.count*3)),color:m.material.color.toArray(),metal:m.material.metalness,rough:m.material.roughness});}
for(const type of Object.keys(triangles)){
 const sh={uniforms:{},vertexShader:THREE.ShaderLib.standard.vertexShader,fragmentShader:THREE.ShaderLib.standard.fragmentShader};const mat=C.material({noise:null,weather:new Float32Array(4),radius:{value:62}},type);wolkenMat(mat,'check-'+type).onBeforeCompile(sh);
 function expand(s){return s.replace(/#include <(\w+)>/g,(_,k)=>expand(THREE.ShaderChunk[k])).replace(/NUM_(?:DIR|POINT|SPOT|HEMI|RECT_AREA)_LIGHT_SHADOWS|NUM_(?:POINT|SPOT|HEMI|RECT_AREA)_LIGHTS|NUM_CLIPPING_PLANES|UNION_CLIPPING_PLANES/g,'0').replace(/NUM_DIR_LIGHTS/g,'1')}
 const vertex='#version 330\n#define attribute in\n#define varying out\n#define texture2D texture\n#define USE_INSTANCING\n#define USE_INSTANCING_COLOR\n#define HIGH_PRECISION\nuniform mat4 modelMatrix,modelViewMatrix,projectionMatrix,viewMatrix;uniform mat3 normalMatrix;uniform vec3 cameraPosition;uniform bool isOrthographic;in vec3 position,normal,instanceColor;in vec2 uv;in mat4 instanceMatrix;\n'+expand(sh.vertexShader);
 const tone=expand(THREE.ShaderChunk.tonemapping_pars_fragment)+'\nvec3 toneMapping(vec3 color){return CustomToneMapping(color); }\n';
 const fragment='#version 330\n#define TONE_MAPPING\n#define WX\n#define WXL\n#define varying in\n#define texture2D texture\n#define gl_FragColor outColor\n#define HIGH_PRECISION\n#define USE_COLOR\nout vec4 outColor;uniform mat4 viewMatrix;uniform vec3 cameraPosition;uniform bool isOrthographic;vec4 linearToOutputTexel(vec4 x){return vec4(pow(x.rgb,vec3(1./2.2)),x.a);}\n'+tone+expand(sh.fragmentShader);
 result.shaders.push({type,vertex,fragment});
}fs.writeFileSync(file,JSON.stringify(result));}
(async()=>{
 let maxTriangles=0,maxMs=0;
 for(const mobile of [true,false]){
  const scene=new THREE.Scene(),point={x:0,z:0};let light=false,valid=true,rural=[];
  const c=C({scene,mobile,noise:null,weather:new Float32Array(4),position:()=>point,light:()=>light,valid:()=>valid,roads:()=>rural});
  c.update(.5,false);assert.equal(scene.children.length,0);c.update(.5,true);await flush();assert(c.inspect().ready);
  let baseline;
  for(const [x,z] of [[0,0],[196,-95],[513,-186],[354,-394],[-400,215],[800,-600],[-700,-750],[0,0]]){
   point.x=x;point.z=z;const t=performance.now();c.update(2,true);maxMs=Math.max(maxMs,performance.now()-t);const s=c.inspect();assert(s.drawCalls<=7);for(const [k,v] of Object.entries(s.counts))assert(v<=s.limits[k]);assert(s.instanceBytes<160000);maxTriangles=Math.max(maxTriangles,s.triangles);
   for(const m of scene.children){assert(m.instanceColor.array.length>=m.count*3,'color buffer covers every visible instance');assert(Array.from(m.instanceColor.array.slice(0,m.count*3)).every(v=>v>0),'visible instance colours are initialized');for(let j=0;j<m.count;j++){const mat=new THREE.Matrix4();m.getMatrixAt(j,mat);assert(mat.elements.every(Number.isFinite));assert(mat.determinant()>0)}}
   if(x===0&&z===0){const now=scene.children.map(m=>Array.from(m.instanceMatrix.array.slice(0,m.count*16)));if(baseline)assert.deepEqual(now,baseline,'repeat visits must be identical');else baseline=now}
  }
  point.x=data.inlets[0][0];point.z=data.inlets[0][1];c.update(2,true);assert(c.inspect().counts.grate>0);
  if(process.argv[2]&&!mobile)exportScene(scene,process.argv[2]);
  light=true;c.update(.5,true);assert(c.inspect().counts.curb<=150);assert(c.inspect().counts.gutter<=64);assert(c.inspect().counts.chip<=22);
  valid=false;c.update(2,true);assert.equal(c.inspect().drawCalls,0);
  // 12% longitudinal slope + 4% crossfall. Compare transformed road-contact points.
  point.x=3000;point.z=3000;rural=[road(.12,.04,3000,3000)];c.update(2,true);assert(c.inspect().counts.apron>0);
  const m=scene.children.find(o=>o.name==='Straßenrand · apron');for(let i=0;i<m.count;i++){const mat=new THREE.Matrix4();m.getMatrixAt(i,mat);for(const x of [0,.16,.65]){const v=new THREE.Vector3(x,x===.65?-1:x===.16?-.16:0,0).applyMatrix4(mat);const surface=80+(v.z-3000)*.12+(v.x-3000)*.04;assert(v.y-surface>=.002&&v.y-surface<.014,'apron stays within 2–14 mm of actual sloping road')}}
  // Replacement LOD geometry at same mesh identity must invalidate the cache.
  const old=rural[0].geometry;rural[0].geometry=road(.08,.02,3000,3000).geometry;old.dispose();c.update(2,true);assert.equal(c.inspect().ruralMeshes,1);
  rural=[];c.update(2,true);assert.equal(c.inspect().ruralMeshes,0);assert.equal(c.inspect().drawCalls,0);
  c.update(1,false);assert(scene.children.every(o=>!o.visible));c.dispose();assert.equal(scene.children.length,0);
 }
 // Failed request retries only after 30 seconds; late resolve after disposal creates no objects.
 let resolve;global.fetch=()=>new Promise(r=>resolve=r);const scene=new THREE.Scene();const c=C({scene,mobile:true,position:()=>({x:0,z:0}),light:()=>false});c.update(1,true);c.dispose();resolve({ok:true,json:async()=>data});await flush();assert.equal(scene.children.length,0);
 let attempts=0;global.fetch=async()=>{attempts++;return attempts===1?{ok:false,status:503}:{ok:true,json:async()=>data}};const retryScene=new THREE.Scene(),r=C({scene:retryScene,mobile:true,position:()=>({x:0,z:0}),light:()=>false});r.update(1,true);await flush();assert.equal(r.inspect().loadError,'HTTP 503');assert.equal(retryScene.children.length,0);r.update(29,true);await flush();assert.equal(attempts,1);r.update(1,true);await flush();assert.equal(attempts,2);assert(r.inspect().ready);r.dispose();assert.equal(retryScene.children.length,0);
 console.log(JSON.stringify({ok:true,segments:data.segments.length,metres:data.metres,inlets:data.inlets.length,covers:data.covers.length,trianglesPerInstance:triangles,maxObservedTriangles:maxTriangles,maxCpuRefreshMs:+maxMs.toFixed(2),checks:'finite geometry; stable local placement; seven draw calls; bounded buffers; no boot load; light mode; slope/crossfall; LOD replacement; unload; failed and late loads'},null,2));
})().catch(e=>{console.error(e);process.exit(1)});
