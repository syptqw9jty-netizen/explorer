/* CPU checks using the game's THREE r128, real GLBs and real integration code.
   Browser rendering and interaction are checked separately in the smoke test. */
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const dir=path.resolve(__dirname,'../daemmerungsrand');
global.THREE=require(dir+'/three.min.js');global.window={THREE,location:{search:''}};global.self=global;
global.createImageBitmap=async()=>({width:1,height:1,close(){}});
global.document={createElement(type){assert.equal(type,'canvas');return{width:0,height:0,getContext(){return new Proxy({},{get:(target,key)=>target[key]||(()=>{}),set:(target,key,value)=>(target[key]=value,true)})}}}};
require(dir+'/GLTFLoader.js');
THREE.FileLoader.prototype.load=function(url,ok,progress,fail){fs.readFile(url,(error,b)=>error?fail(error):ok(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)))};
const nativeFetch=global.fetch;global.fetch=async url=>String(url).startsWith('blob:')?nativeFetch(url):({blob:async()=>new Blob([fs.readFileSync(url)])});
['stadtbild-1933-daten.js','stadtbild-1933.js'].forEach(f=>vm.runInThisContext(fs.readFileSync(dir+'/'+f,'utf8'),{filename:f}));
const D=window.Stadtbild1933Daten;
const html=fs.readFileSync(dir+'/westerntor.html','utf8');
for(const m of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g))if(m[1].trim())new vm.Script(m[1]);
function chronology(){
 assert.equal(D.resolveDate({node:'07b'}),'1933-04-01');
 assert.equal(D.resolveDate({node:'08b'}),'1933-04-20');
 assert.equal(D.resolveDate({node:'07b',workday:1}),'1933-01-02','active workday overrides saved story');
 assert.equal(D.resolveDate({node:'07b',chronicleActive:true}),'datum-offen','an undated chronicle is not assigned the story date');
 assert.equal(D.resolveDate({chronicleActive:true,chronicleDate:'1933-03-21'}),'1933-03-21');
 assert.equal(D.resolveDate({chronicleActive:true,chronicleDate:'1932-12-31'}),'1932-12-31','known earlier chronicle date stays known');
 assert.equal(D.resolveDate({node:'07b'},'adressbuch-1933-34'),'adressbuch-1933-34','book is not an invented calendar day');
 assert.equal(D.resolveDate({node:'07b'},'1933-99-99'),'1933-04-01','reject unsupported preview');
 assert.equal(D.resolveDate({node:'06c'}),'nach-1933-03-11','narrative dates are not rounded to exact days');
 assert.equal(new Set(D.records.map(r=>r.id)).size,D.records.length);
 D.records.forEach(r=>{r.sources.forEach(k=>assert(D.sources[k]));if(r.props)assert(r.visit&&r.building&&r.interpretation)});
 console.log('Chronology: competing modes, undated sources and exact event dates OK');
}
async function load(file){const b=fs.readFileSync(dir+'/'+file);return(await new Promise((ok,no)=>new THREE.GLTFLoader().parse(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),path.dirname(dir+'/'+file)+'/',ok,no))).scene}
async function anchors(){
 const models={rathaus:['v/m/rh_nah.glb'],kaufhaus:['v/m/sg_eg_m.glb','v/m/sg_eg.glb'],'P07/Heiersburg':['w/gk/m/P07/modelle_Heiersburg_LOD0.glb','w/gk/m/P07/modelle_Heiersburg_LOD1.glb'],'P04/HEI32':['w/gk/m/P04/modelle_HEI32_LOD0.glb','w/gk/m/P04/modelle_HEI32_LOD1.glb']};
 const reg=JSON.parse(fs.readFileSync(dir+'/w/gk/reg.json'));
 for(const r of D.records.filter(r=>r.props)){
  if(r.building.startsWith('P'))assert(reg.find(e=>e.k===r.building),'registered building '+r.building);
  for(const file of models[r.building]){
   const root=await load(file);root.traverse(o=>{if(o.isMesh)(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>{m.side=THREE.DoubleSide})});root.updateMatrixWorld(true);
   for(const p of r.props){
    const normal=new THREE.Vector3(Math.sin(p.yaw),0,Math.cos(p.yaw)),tangent=new THREE.Vector3(Math.cos(p.yaw),0,-Math.sin(p.yaw));
    const corners=p.type==='flag'?[[0,0]]:[[0,0],[-.47,-.47],[-.47,.47],[.47,-.47],[.47,.47]];
    for(const [u,v] of corners){
     const base=new THREE.Vector3().fromArray(p.position).addScaledVector(tangent,u*(p.width||0));base.y+=v*(p.height||0);
     const ray=new THREE.Raycaster(base.clone().addScaledVector(normal,.08),normal.clone().negate(),0,.14),hits=ray.intersectObject(root,true);
     assert(hits.length,`${r.id}/${file}: no surface behind ${u},${v}`);
     assert(Math.abs(hits[0].distance-.08)<.018,`${r.id}/${file}: decal floats or clips ${hits[0].distance}`);
     if(p.type==='paper')assert(/Scheibe|Glas/.test(hits[0].object.material.name),'poster must attach to actual glazing');
    }
   }
   console.log(r.id+': actual '+path.basename(file)+' surface contact OK');
  }
 }
}
async function groundAlignment(){
 const records=JSON.parse(fs.readFileSync(dir+'/w/gk/reg.json')),e=records.find(e=>e.k==='P07/Heiersburg'),hid=records.indexOf(e);
 const code=html.match(/function gkBodenKorrektur\(e\)\{[^}]+\}/)[0],context={};vm.createContext(context);vm.runInContext(code,context);
 assert.equal(e.m[7]+context.gkBodenKorrektur(e),0,'Heiersburg doorway aligned with flat city tile');
 records.filter(r=>r!==e).forEach(r=>assert.equal(context.gkBodenKorrektur(r),0,'no unrelated building elevation change'));
 const far=await load('w/gk/fern.glb');let min=Infinity,n=0;
 far.traverse(o=>{if(!o.isMesh)return;const p=o.geometry.attributes.position,id=o.geometry.attributes._hid;if(!id)return;for(let i=0;i<p.count;i++)if(id.getX(i)===hid){min=Math.min(min,p.getY(i)+context.gkBodenKorrektur(e));n++}});
 assert(n>0,'far geometry has Heiersburg ID');assert(Math.abs(min)<.02,'corrected far and near bases agree');
 console.log('Heiersburg: regional offset corrected consistently in near and far geometry; other buildings preserved');
}
async function heiersburgProxies(){
 const records=JSON.parse(fs.readFileSync(dir+'/w/gk/reg.json')),cuts=records.filter(e=>/^P07\/Heiersburg_schnitt_/.test(e.k));
 assert.equal(cuts.length,3);assert(records.slice(-3).every(e=>cuts.includes(e)),'append cuts without changing existing far-building IDs');
 const h=records.find(e=>e.k==='P07/Heiersburg'),b=h.b,m=h.m;
 const house=[[b[0]-.8,b[1]-.8],[b[2]+.8,b[1]-.8],[b[2]+.8,b[3]+.8],[b[0]-.8,b[3]+.8]].map(([x,z])=>[m[0]*x+m[2]*z+m[3],m[8]*x+m[10]*z+m[11]]);
 const grid={};cuts.forEach(e=>{e.fp=e.w;for(let x=Math.floor(e.g[0]/20);x<=Math.floor(e.g[2]/20);x++)for(let z=Math.floor(e.g[1]/20);z<=Math.floor(e.g[3]/20);z++)(grid[x+'_'+z]||(grid[x+'_'+z]=[])).push(e.fp)});
 const tiles={};const context={THREE,Int16Array,Uint16Array,Int8Array,Uint8Array,GK:{an:true,grid,reg:cuts},occT(i,j){return tiles[i+'_'+j]||(tiles[i+'_'+j]={d:new Uint8Array(500*500).fill(1)})}};
 vm.createContext(context);vm.runInContext(html.slice(html.indexOf('function imP('),html.indexOf('\n',html.indexOf('function imP('))),context);
 context.gkIn=(x,z,onlyHouse)=>onlyHouse?context.imP(house,x,z):cuts.some(e=>context.imP(e.fp,x,z));
 vm.runInContext(html.slice(html.indexOf('function gkKachel('),html.indexOf('/* Fernstadt */')),context);
 vm.runInContext(html.slice(html.indexOf('function gkOcc('),html.indexOf('/* aus pump():')),context);
 const root=await load('w/t/t025.glb');root.updateMatrixWorld(true);let removed=0,preserved=0;
 root.traverse(o=>{if(!o.isMesh)return;const g=o.geometry,p=g.attributes.position,ix=g.index,indices=Array.from(ix.array),selected=[],v=new THREE.Vector3();
  const raw=p.isInterleavedBufferAttribute?p.data.array:p.array,scale=p.normalized?1/(raw instanceof Int16Array?32767:raw instanceof Int8Array?127:raw instanceof Uint16Array?65535:255):1;
  for(let i=0;i<indices.length;i+=3){let x=0,z=0,y=-Infinity;for(let k=0;k<3;k++){const n=indices[i+k];v.set(p.getX(n)*scale,p.getY(n)*scale,p.getZ(n)*scale).applyMatrix4(o.matrixWorld);x+=v.x;z+=v.z;y=Math.max(y,v.y)}if(!(y>.5&&context.gkIn(x/3,z/3)))selected.push(...indices.slice(i,i+3))}
  context.gkKachel(o);assert.deepEqual(Array.from(g.index.array),selected,'remove only triangles of the three overlapping proxies');removed+=(indices.length-selected.length)/3;preserved+=selected.length/3;
 });
 assert(removed>=36&&preserved>1000,'whole proxy shells removed while the rest of the city tile survives');
 context.gkOcc();function collision(x,z){const i=Math.floor((x+1250)/250),j=Math.floor((z+1350)/250),u=Math.floor((x+1250)*2-i*500),v=Math.floor((z+1350)*2-j*500);return context.occT(i,j).d[v*500+u]}
 assert.equal(collision(707.3,-832.5),0,'discarded proxy no longer blocks approach');assert.equal(collision(703,-840),1,'Heiersburg remains solid');assert.equal(collision(720,-830),1,'unrelated collision cells are untouched');
 console.log('Heiersburg proxies: '+removed+' actual tile triangles removed, '+preserved+' preserved; entry collision cleared and building kept solid');
}
function lifecycle(){
 const scene=new THREE.Scene(),me={x:501,z:-201},roots={},context={node:'01a'};
 const h=window.Stadtbild1933({scene,ui:false,position:()=>me,context:()=>context,building:key=>roots[key]||null});
 h.update(.4,true);assert.equal(scene.children.length,0);assert.equal(h.inspect().resources.textures,0,'no boot textures');
 h.setPeriod('1933-03-21');h.update(.4,true);assert.equal(h.inspect().active.length,0,'no floating props before a building loads');
 roots.rathaus=new THREE.Group();roots.rathaus.position.set(531.185,.27,-201.965);scene.add(roots.rathaus);h.update(.4,true);
 assert.deepEqual(h.inspect().active,['rathaus']);const prop=scene.getObjectByName('Stadtbild1933:rathaus');assert.equal(prop.matrix.elements[13],.27);
 const resources=h.inspect().resources;
 scene.remove(roots.rathaus);h.update(.4,true);assert(!prop.visible,'detached building removes its traces');
 roots.rathaus=new THREE.Group();roots.rathaus.position.y=-7.4;scene.add(roots.rathaus);h.update(.4,true);assert(prop.visible);assert.equal(prop.matrix.elements[13],-7.4,'replacement root/topography followed');
 for(let i=0;i<100;i++){h.setPeriod('1933-03-17');h.update(.4,true);assert(!prop.visible);h.setPeriod('1933-03-21');h.update(.4,true);assert(prop.visible)}
 assert.deepEqual(h.inspect().resources,resources,'repeated date/LOD changes do not allocate');
 me.x=2000;h.update(.4,true);assert(!prop.visible,'distance culls props');me.x=501;
 h.setPeriod('auto');context.node='08b';h.update(.4,true);assert(!prop.visible,'April 20 does not keep March 21 flags');
 h.setPeriod('alle');h.update(.4,true);assert(prop.visible,'Gesamtschau shows March 21 flags');assert(!h.isPreview(),'Gesamtschau does not pause the story');h.setPeriod('auto');h.update(.4,true);
 h.dispose();h.dispose();assert.equal(scene.children.length,1,'only external building survives disposal');
 console.log('Lifecycle: no boot work, late buildings, removal/reload, topography, distance, 100 date switches and disposal OK');
}
function legacyBoycott(){
 // Execute the integration's actual last-frame guard, including stale NPCs.
 const code=html.slice(html.indexOf('function stadtbildPostenSicht(){'),html.indexOf('\nvar BORD='));
 let date='1933-03-17';const box={STADTBILD:{date:()=>date},SG:{x:542,z:-157,obj:{visible:true}},me:{x:525,z:-156},ST:{F:{sa:{o:{visible:true},x:540,z:-160,p:{x:540,z:-160,neu:{o:{visible:true}},bl:{visible:true}}},kundin_tuer:{o:{visible:true},x:539,z:-158}}}};
 vm.createContext(box);vm.runInContext(code,box);box.stadtbildPostenSicht();assert(!box.SG.obj.visible);assert(!box.ST.F.sa.o.visible);assert(!box.ST.F.sa.p.bl.visible);assert(!box.ST.F.sa.p.neu.o.visible,'separate rendered replacement must also be hidden before this frame');
 date='1933-04-01';box.stadtbildPostenSicht();assert(box.SG.obj.visible);
 date='alle';box.stadtbildPostenSicht();assert(box.SG.obj.visible,'Gesamtschau shows the boycott post');date='1933-04-01';
 box.me.x=900;box.stadtbildPostenSicht();assert(!box.SG.obj.visible,'no distant legacy sign');
 assert(!html.includes("(AT.on&&AT.tag===4&&AT.ph==='stadt')||SCHAU.an"),'undated test crowd cannot force April boycott');
 console.log('Integration: legacy signs, late NPCs and shadows follow the date');
}
(async()=>{chronology();await anchors();await groundAlignment();await heiersburgProxies();lifecycle();legacyBoycott()})().catch(e=>{console.error(e);process.exit(1)});
