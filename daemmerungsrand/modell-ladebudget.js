/* Decode one model at a time on phones. The slot includes material preparation;
   yielding before the next decode lets WebGL upload/release the previous buffers. */
(function(root){
  'use strict';
  function queue(load,limit,schedule){
    var pending=[],active=0,peak=0;
    function pump(){
      while(active<limit&&pending.length){
        var job=pending.shift();active++;peak=Math.max(peak,active);
        (function(job){
          var settled=false;
          function finish(){if(settled)return;settled=true;active--;schedule(pump)}
          try{load.call(job.owner,job.url,function(value){try{if(job.ok)job.ok(value)}finally{finish()}},job.progress,function(error){try{if(job.error)job.error(error)}finally{finish()}})}
          catch(error){finish();throw error}
        })(job)
      }
    }
    function enqueue(url,ok,progress,error){pending.push({owner:this,url:url,ok:ok,progress:progress,error:error});pump()}
    enqueue.inspect=function(){return{active:active,pending:pending.length,peak:peak,limit:limit}};
    return enqueue
  }
  if(typeof module==='object'&&module.exports)module.exports=queue;
  if(!root.THREE||!root.THREE.GLTFLoader)return;
  var mobile=/iPhone|iPad|iPod|Android|Mobile/.test(navigator.userAgent)||(navigator.maxTouchPoints>1&&Math.min(screen.width,screen.height)<900);
  if(!mobile)return;
  var proto=root.THREE.GLTFLoader.prototype;
  proto.load=queue(proto.load,1,function(next){setTimeout(next,32)});
  root.__modellLadebudget=proto.load.inspect;
})(typeof window==='object'?window:globalThis);
