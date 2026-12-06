/* Regression for a real full-game WebGL failure: Schulvater/Drucker remained in
   ALLF while the cache collector only checked ppl and freed its shared LODs. */
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const dir=path.resolve(__dirname,'../daemmerungsrand');
global.THREE=require(dir+'/three.min.js');global.self=global;
global.createImageBitmap=async()=>({width:1,height:1,close(){}});
require(dir+'/GLTFLoader.js');
const html=fs.readFileSync(dir+'/westerntor.html','utf8');
const collect=html.slice(html.indexOf('function besRaeum(){'),html.indexOf('function besMimik('));
const release=html.slice(html.indexOf('function cpuFrei('),html.indexOf('function texAlle('));
// Use r128's actual attribute cache with a tiny GL transport, not a second model
// of its upload behavior. Rendering itself is covered by the browser test.
const vendor=fs.readFileSync(dir+'/three.min.js','utf8'),start=vendor.indexOf('function li(t,e)'),body=vendor.indexOf('{',start);
assert(start>=0);let depth=1,end=body+1;
while(depth&&end<vendor.length){if(vendor[end]==='{')depth++;if(vendor[end]==='}')depth--;end++}
const WebGLAttributes=vm.runInThisContext('('+vendor.slice(start,end)+')');
async function model(){const b=fs.readFileSync(dir+'/v/b/Schulvater_t.glb');return new Promise((ok,no)=>new THREE.GLTFLoader().parse(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),dir+'/',ok,no))}
async function fixture(){
 const g=await model(),scene=new THREE.Scene(),clone=g.scene.clone(true);scene.add(clone);
 let uploads=0,disposals=0;const gl={createBuffer:()=>({}),bindBuffer(){},bufferData(target,data){assert(data,'missing CPU buffer on GPU re-upload');uploads++},deleteBuffer(){}};
 const gpu=WebGLAttributes(gl,{isWebGL2:true});
 const owner={bes:'Drucker',neu:{o:clone},o:clone}; // resolved through BES.ERS
 const context={window:{},performance:{now:()=>200000},bsph:g=>g.computeBoundingSphere(),ALLF:[owner],ppl:[],ST:{F:{}},MOB:false,BES:{L:{Schulvater:{g,t:1}},ERS:{Drucker:'Schulvater'}}};
 vm.createContext(context);vm.runInContext(release+collect,context);context.cpuFrei(g.scene);
 let lod;g.scene.traverse(o=>{if(!o.isMesh)return;const geometry=o.geometry;if(o.name==='LOD1')lod=geometry;
  geometry.addEventListener('dispose',()=>{disposals++;Object.values(geometry.attributes).forEach(a=>gpu.remove(a));if(geometry.index)gpu.remove(geometry.index)});
  Object.values(geometry.attributes).forEach(a=>gpu.update(a,34962));if(geometry.index)gpu.update(geometry.index,34963);
 });
 assert(lod&&lod.attributes.position.count===11432,'use the exact failing browser LOD');
 assert.equal(lod.attributes.position.array,null,'CPU copy was released as in the game');
 return{context,lod,gpu,clone,owner,stats:()=>({uploads,disposals})};
}
(async()=>{
 const reproduction=await fixture();reproduction.context.ALLF=[];reproduction.context.besRaeum();
 assert.throws(()=>reproduction.gpu.update(reproduction.lod.attributes.position,34962),/missing CPU buffer/,'omitting the scene actor must reproduce the real bug');
 const f=await fixture(),initial=f.stats();f.clone.visible=false;
 f.context.besRaeum();assert(f.context.BES.L.Schulvater,'hidden scene actor retains cache through alias');
 f.gpu.update(f.lod.attributes.position,34962);assert.deepEqual(f.stats(),initial,'no disposal or repeated upload while borrowed');
 const other={bes:'Schulvater'};f.context.ppl=[other];f.context.ALLF=[];f.context.besRaeum();assert.equal(f.stats().disposals,0,'ordinary passers-by also retain their model');
 f.context.ppl=[];f.context.ST.F={role:{p:f.owner}};f.context.besRaeum();assert.equal(f.stats().disposals,0,'story ownership remains supported');
 f.context.ST.F={};f.context.besRaeum();assert(!f.context.BES.L.Schulvater,'unused, aged model is still evicted');assert(f.stats().disposals>0);
 const disposed=f.stats().disposals;f.context.besRaeum();assert.equal(f.stats().disposals,disposed,'no duplicate eviction');
 console.log('Figure cache: exact failing Schulvater LOD reproduced; ALLF, aliases, hidden LODs, passers-by, story users and final eviction OK');
})().catch(e=>{console.error(e);process.exit(1)});
