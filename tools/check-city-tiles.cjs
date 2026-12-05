// Parse generated GLBs with the game's actual Three.js loader. Image decoding is
// deliberately outside this geometry check; embedded textures are unchanged.
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert');
const base=path.resolve(__dirname,'../daemmerungsrand');global.THREE=require(base+'/three.min.js');global.self=global;
THREE.TextureLoader.prototype.load=function(url,done){const t=new THREE.Texture({width:1,height:1});queueMicrotask(()=>done(t));return t};
vm.runInThisContext(fs.readFileSync(base+'/GLTFLoader.js','utf8'));
const info=JSON.parse(fs.readFileSync(base+'/w/natur/innenstadt-boden.json'));
(async()=>{for(const file of ['t000.glb','t001.glb']){
 const raw=fs.readFileSync(base+'/w/t/'+file);const data=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength);
 const gltf=await new Promise((ok,no)=>new THREE.GLTFLoader().parse(data,'',ok,no));let meshes=0,tris=0,materials={};
 gltf.scene.traverse(o=>{if(!o.isMesh)return;meshes++;const p=o.geometry.attributes.position,ix=o.geometry.index;assert(p&&p.count>0);assert(Array.from(p.array).every(Number.isFinite));if(ix)assert(Array.from(ix.array).every(i=>i>=0&&i<p.count));const count=(ix?ix.count:p.count)/3;assert(Number.isInteger(count));tris+=count;materials[o.material.name]=count;o.geometry.dispose()});
 if(file==='t000.glb')for(const [key,n] of Object.entries(info.triangles))assert.equal(materials[key],n);
 console.log(JSON.stringify({file,meshes,triangles:tris,bytes:raw.length,actualGLTFLoader:'OK'}));
}})().catch(e=>{console.error(e);process.exit(1)});
