const assert=require('node:assert/strict');
const queue=require('../daemmerungsrand/modell-ladebudget.js');
let jobs=[],turns=[],done=[];
const load=queue(function(url,ok,progress,error){jobs.push({url,ok,error,owner:this})},1,fn=>turns.push(fn));
const a={load},b={load};
a.load('rathaus',()=>{done.push('rathaus');b.load('figur',()=>done.push('figur'))});
b.load('kaufhaus',()=>done.push('kaufhaus'));
assert.equal(jobs.length,1);assert.equal(jobs[0].owner,a);
jobs[0].ok({});assert.equal(jobs.length,1,'must yield after preparation');turns.shift()();
assert.equal(jobs[1].url,'kaufhaus');assert.equal(load.inspect().peak,1);
jobs[1].error(Error('network'));turns.shift()();assert.equal(jobs[2].url,'figur');
jobs[2].ok({});turns.shift()();assert.deepEqual(done,['rathaus','figur']);assert.equal(load.inspect().pending,0);assert.equal(load.inspect().active,0);
let callbackJob;const callbackQueue=queue((u,ok)=>{callbackJob=ok},1,fn=>turns.push(fn));
callbackQueue('throws',()=>{throw Error('callback')});assert.throws(()=>callbackJob({}),/callback/);assert.equal(callbackQueue.inspect().active,0);
console.log('load budget: shared loaders, recursive enqueue, error and callback cleanup passed');
/* v2: Vorrang – Spielfigur und Figurenbewegungen überholen Autos und Kacheln, gleiche Stufe bleibt in Anfragereihenfolge */
{let js=[],ts=[];const q=queue((u,ok)=>js.push({u,ok}),1,fn=>ts.push(fn));
 q('l/dixi.glb?v=25',()=>{});q('w/t/t080.glb',()=>{});q('v/r/001.glb?v=1',()=>{});q('v/a_m_idle_neutral.glb',()=>{});q('w/t/t001.glb',()=>{});q('v/fotograf_m.glb?v=25',()=>{});q('v/p_m1.glb',()=>{});
 const order=[js[0].u];while(js.length<7){js[js.length-1].ok({});ts.shift()();order.push(js[js.length-1].u)}
 assert.deepEqual(order,['l/dixi.glb?v=25','v/fotograf_m.glb?v=25','v/a_m_idle_neutral.glb','v/p_m1.glb','w/t/t080.glb','w/t/t001.glb','v/r/001.glb?v=1']);
 assert.equal(queue.rangVon('daemmerungsrand/v/fahrer_m.glb?v=25'),0);assert.equal(queue.rangVon('v/m/hbf.glb?v=2'),2);assert.equal(queue.rangVon('l/p01.glb'),3);
 console.log('load budget: priority order passed')}
