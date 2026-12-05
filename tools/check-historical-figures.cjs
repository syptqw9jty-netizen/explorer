// Run from repository root: node tools/check-historical-figures.cjs
// Exercises real r128 GLBs and asynchronous streaming lifecycle (not WebGL).
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const dir=path.resolve(__dirname,'../daemmerungsrand');
global.THREE=require(dir+'/three.min.js');global.window={THREE};global.self=global;
// CPU animation tests only; actual image decoding/rendering needs a browser.
global.createImageBitmap=async()=>({width:1,height:1,close(){}});
require(dir+'/GLTFLoader.js');
THREE.FileLoader.prototype.load=function(url,ok,progress,fail){fs.readFile(url,(error,b)=>error?fail(error):ok(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)))};
const nativeFetch=global.fetch;global.fetch=async url=>String(url).startsWith('blob:')?nativeFetch(url):({blob:async()=>new Blob([fs.readFileSync(url)])});
for(const f of ['historische-figuren-controller.js','historische-figuren-daten.js'])vm.runInThisContext(fs.readFileSync(dir+'/'+f,'utf8'));
async function models(){for(const n of ['Jenny','Fritz','Paul']){
 const spec=window.HistorischeFigurenDaten.find(s=>s.file===n),base=dir+'/w/historische-figuren/',file=base+(spec.model||n+'_Mobil.glb');
 const b=fs.readFileSync(file);
 const g=await new Promise((ok,no)=>new THREE.GLTFLoader().parse(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),path.dirname(file)+'/',ok,no));
 const scene=new THREE.Scene();scene.add(g.scene);const c=new window.HistorischeFigurenController(g);
 assert(c.idle&&c.walk,n+' clips');for(const m of ['Blinzeln','Atmen','JawOpen','MouthRound','MouthWide'])assert(c.targets.has(m),n+' '+m);
 for(let i=0;i<180;i++){c.setWalking(i>=60&&i<120);c.setSpeech(.7,.1,.1);c.update(1/30);g.scene.updateMatrixWorld(true);g.scene.traverse(o=>assert(o.matrixWorld.elements.every(Number.isFinite),n+' finite pose'))}
 c.dispose();assert.equal(scene.children.length,0);console.log(n+': r128 load, idle/walk/morphs, disposal OK');
}}
function element(){return{hidden:true,disabled:false,textContent:'',attrs:{},children:[],setAttribute(k,v){this.attrs[k]=v},appendChild(o){this.children.push(o)},replaceChildren(){this.children=[]},addEventListener(){},remove(){},querySelector(id){return this.nodes[id]||(this.nodes[id]=element())},nodes:{}}}
async function streaming(){
 const boxes=[];global.document={createElement(){const e=element();boxes.push(e);return e},body:element()};
 const requests=[],parses=[],disposed=[];global.fetch=(url,options)=>new Promise((resolve,reject)=>{requests.push({url,options,resolve,reject})});
 THREE.GLTFLoader=function(){this.parse=(bytes,base,resolve)=>parses.push(resolve)};
 window.HistorischeFigurenController=class{constructor(g){this.root=g.scene}dispose(){disposed.push(this.root.name);this.root.parent?.remove(this.root)}setWalking(){}setSpeech(){}update(){}};
 vm.runInThisContext(fs.readFileSync(dir+'/historische-figuren.js','utf8'));
 const me={x:0,z:0},scene=new THREE.Scene(),h=window.HistorischeFiguren({scene,me,height:()=>.12,canWalk:()=>true}),panel=boxes[0];
 const tick=()=>h.update(.1,true),flush=async()=>{for(let i=0;i<8;i++)await Promise.resolve()};
 const go=k=>{const s=window.HistorischeFigurenDaten.find(x=>x.key===k);me.x=s.sx;me.z=s.sz;h.select(k);tick()};
 tick();assert.equal(requests.length,0,'no boot prefetch');
 go('jenny');assert.equal(requests.length,1);assert(panel.nodes['#hf-gehen'].disabled);
 requests[0].resolve({ok:true,arrayBuffer:async()=>new ArrayBuffer(8)});await flush();assert.equal(parses.length,1);
 go('paul');assert.equal(requests.length,1,'wait for previous parser before another large load');const stale=new THREE.Group();stale.name='stale-jenny';parses[0]({scene:stale});await flush();assert(disposed.includes('stale-jenny'));assert.equal(scene.children.length,0,'stale parse must not appear');tick();assert.equal(requests.length,2);
 requests[1].resolve({ok:true,arrayBuffer:async()=>new ArrayBuffer(8)});await flush();parses[1]({scene:new THREE.Group()});await flush();assert.equal(h.inspect().active,'paul');assert.equal(scene.children.length,1);assert(!panel.nodes['#hf-gehen'].disabled);
 panel.nodes['#hf-gehen'].onclick();assert(h.inspect().walking);panel.nodes['#hf-sprechen'].onclick();assert(h.inspect().speaking);
 go('fritz');assert.equal(scene.children.length,0,'release prior figure before loading');assert(requests[2].url.toLowerCase().includes('fritz'));
 requests[2].resolve({ok:true,arrayBuffer:async()=>new ArrayBuffer(8)});await flush();parses[2]({scene:new THREE.Group()});await flush();assert.equal(h.inspect().active,'fritz');assert.equal(scene.children.length,1);
 me.x=1000;me.z=1000;tick();assert.equal(scene.children.length,0);assert(panel.hidden);
 const f=window.HistorischeFigurenDaten.find(x=>x.key==='fritz');me.x=f.x;me.z=f.z;tick();assert(!requests.at(-1).url.toLowerCase().includes('fritz'),'Fritz must not spawn in ordinary exploration');
 h.dispose();assert.equal(scene.children.length,0);console.log('Streaming: boot, late completion, switching, controls, unload, explicit Fritz selection OK');
}
(async()=>{await models();await streaming()})().catch(e=>{console.error(e);process.exit(1)});
