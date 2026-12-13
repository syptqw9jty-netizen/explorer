/* Decode one model at a time on phones. The slot includes material preparation;
   yielding before the next decode lets WebGL upload/release the previous buffers.
   v2: Vorrang statt reiner Warteschlange. v3: auch am Rechner, mit wechselnder Grenze (siehe unten). Was den Spielstart trägt (Spielfigur, Fahrer, Körper und Bewegungen der Figuren),
   kommt vor Bahnhof und Stadtkacheln, und die erst vor Autos, Passanten und Ausstattung. Innerhalb einer Stufe bleibt die
   Reihenfolge, in der angefragt wurde. Vorher stand die Spielfigur hinter rund 70 anderen Modellen an (am Handy Minuten). */
(function(root){
  'use strict';
  var RANG=[
    /\/?v\/(fotograf|fahrer)[^/]*\.glb/i,          /* 0: Spielfigur und Fahrer der Anfangsszene */
    /\/?v\/(p_[a-z]+\d*|a_[mf]_[a-z_]+)\.glb/i,     /* 1: Körper und Bewegungen aller Figuren (ohne sie kein Spielstart) */
    /\/?(v\/m\/|w\/t\/|w\/gk\/)/i                   /* 2: Bahnhof, Stadtkacheln, Fernbild */
  ];
  function rangVon(url){url=String(url||'');for(var i=0;i<RANG.length;i++)if(RANG[i].test(url))return i;return RANG.length}
  function queue(load,limit,schedule,rang){
    var pending=[],active=0,peak=0,seq=0,lim=typeof limit==='function'?limit:function(){return limit};rang=rang||rangVon;
    function pump(){
      while(active<lim()&&pending.length){
        var job=pending.shift();active++;peak=Math.max(peak,active);
        (function(job){
          var settled=false;
          function finish(){if(settled)return;settled=true;active--;schedule(pump)}
          try{load.call(job.owner,job.url,function(value){try{if(job.ok)job.ok(value)}finally{finish()}},job.progress,function(error){try{if(job.error)job.error(error)}finally{finish()}})}
          catch(error){finish();throw error}
        })(job)
      }
    }
    function enqueue(url,ok,progress,error){
      var job={owner:this,url:url,ok:ok,progress:progress,error:error,r:rang(url),n:seq++},i=pending.length;
      while(i>0&&pending[i-1].r>job.r)i--;   /* vor alle mit niedrigerem Vorrang, hinter alle gleichrangigen */
      pending.splice(i,0,job);pump()}
    enqueue.inspect=function(){var r={};pending.forEach(function(j){r[j.r]=(r[j.r]||0)+1});return{active:active,pending:pending.length,peak:peak,limit:lim(),rang:r}};
    return enqueue
  }
  queue.rangVon=rangVon;
  if(typeof module==='object'&&module.exports)module.exports=queue;
  if(!root.THREE||!root.THREE.GLTFLoader)return;
  var mobile=/iPhone|iPad|iPod|Android|Mobile/.test(navigator.userAgent)||(navigator.maxTouchPoints>1&&Math.min(screen.width,screen.height)<900);
  var proto=root.THREE.GLTFLoader.prototype;
  if(!mobile){
    /* Rechner (v3): beim Vorladen viele gleichzeitig und ohne Pause (schnell fertig); im Spiel höchstens zwei, mit einer
       kurzen Pause dazwischen – dann stockt das Bild nicht mehr am Stück, wenn mehrere Modelle zugleich eintreffen.
       Das Spiel meldet die Phase über window.__ladeStufe() als [Grenze, Pause in ms]. */
    var stufe=function(){try{return root.__ladeStufe?root.__ladeStufe():null}catch(e){return null}};
    proto.load=queue(proto.load,function(){var s=stufe();return s?s[0]:8},function(next){var s=stufe(),g=s?s[1]:0;if(g)setTimeout(next,g);else next()});
    root.__modellLadebudget=proto.load.inspect;return}
  proto.load=queue(proto.load,1,function(next){setTimeout(next,32)});
  root.__modellLadebudget=proto.load.inspect;
})(typeof window==='object'?window:globalThis);
