/* One independently owned character at a time; no large assets in the boot/precache path. */
window.HistorischeFiguren = function (env) {
  'use strict';
  var sites=window.HistorischeFigurenDaten, active=null, desired=null, pending=false, parsing=false, abort=null, serial=0, clock=0, retryAt=0, preferred=null;
  var loader=new THREE.GLTFLoader(), Controller=window.HistorischeFigurenController;
  var box=document.createElement('section');box.id='historische-figur';box.hidden=true;box.setAttribute('aria-label','Historische Figur testen');
  box.innerHTML='<strong id="hf-name"></strong><p id="hf-status" role="status"></p><div class="hf-buttons"><button class="g" id="hf-wissen">Wissen</button><button class="g" id="hf-gehen">Gehen testen</button><button class="g" id="hf-sprechen">Sprechmimik testen</button></div><div id="hf-text" hidden></div>';
  document.body.appendChild(box);
  var title=box.querySelector('#hf-name'),status=box.querySelector('#hf-status'),text=box.querySelector('#hf-text'),walk=box.querySelector('#hf-gehen'),speech=box.querySelector('#hf-sprechen');
  ['pointerdown','pointermove','pointerup','click','touchstart','touchmove','touchend'].forEach(function(n){box.addEventListener(n,function(e){e.stopPropagation()})});
  box.querySelector('#hf-wissen').onclick=function(){text.hidden=!text.hidden};
  walk.onclick=function(){if(!active)return;active.walk=!active.walk;active.c.setWalking(active.walk);walk.setAttribute('aria-pressed',String(active.walk));walk.textContent=active.walk?'Stehen':'Gehen testen'};
  speech.onclick=function(){if(!active)return;active.speak=!active.speak;speech.setAttribute('aria-pressed',String(active.speak));speech.textContent=active.speak?'Mimik stoppen':'Sprechmimik testen'};
  function dispose(){if(active){active.c.dispose();active=null}walk.disabled=speech.disabled=true;walk.setAttribute('aria-pressed','false');speech.setAttribute('aria-pressed','false');walk.textContent='Gehen testen';speech.textContent='Sprechmimik testen';text.hidden=true}
  function setSite(s){title.textContent=s.name;status.textContent='Figur wird geladen …';text.replaceChildren();var p=document.createElement('p');p.textContent=s.knowledge;text.appendChild(p);p=document.createElement('p');p.className='hf-note';p.textContent=s.note;text.appendChild(p);p=document.createElement('p');p.className='hf-note';p.textContent='Kleidung, Körpermaße und Gestik sind rekonstruiert. Gehen läuft für die Prüfung auf der Stelle; Sprechmimik ohne Ton.';text.appendChild(p)}
  function release(g){new Controller(g).dispose()}
  function startLoad(s){
    pending=true;desired=s;var token=++serial;abort=new AbortController();setSite(s);dispose();
    fetch('w/historische-figuren/'+(s.model||s.file+'_Mobil.glb'),{signal:abort.signal}).then(function(r){if(!r.ok)throw Error('HTTP '+r.status);return r.arrayBuffer()}).then(function(bytes){
      if(token!==serial)return null;
      parsing=true;return new Promise(function(resolve,reject){loader.parse(bytes,s.model?'w/historische-figuren/'+s.model.slice(0,s.model.lastIndexOf('/')+1):'',resolve,reject)}).finally(function(){parsing=false})
    }).then(function(g){
      if(!g)return;if(token!==serial){release(g);return}
      var c=new Controller(g),root=g.scene;root.name='HistorischeFigur:'+s.key;
      root.traverse(function(o){if(o.isMesh){o.frustumCulled=false;(Array.isArray(o.material)?o.material:[o.material]).forEach(function(m){m.envMapIntensity=.65})}});
      active={site:s,c:c,root:root,x:s.x,z:s.z,walk:false,speak:false};env.scene.add(root);ground();root.rotation.y=Math.atan2(s.sx-active.x,s.sz-active.z);
      walk.disabled=speech.disabled=false;
      status.textContent=s.key==='fritz'?'Testaufstellung · Anwesenheit 1933 ungeklärt':'Ganzkörperfigur · Modellprüfung';
    }).catch(function(e){if(token!==serial||e.name==='AbortError')return;status.textContent='Laden fehlgeschlagen. Erneuter Versuch in 15 Sekunden.';retryAt=clock+15;console.warn('Historische Figur:',s.key,e.message)}).finally(function(){if(token===serial){pending=false;abort=null}})
  }
  function ground(){if(!active)return;var a=active,s=a.site;
    if(!env.canWalk(a.x,a.z)){for(var i=0;i<36;i++){var r=.5+i*.13,ang=i*2.4,x=s.x+Math.cos(ang)*r,z=s.z+Math.sin(ang)*r;if(env.canWalk(x,z)){a.x=x;a.z=z;break}}}
    a.root.position.set(a.x,env.height(a.x,a.z),a.z)
  }
  function cancel(){serial++;if(abort)abort.abort();abort=null;pending=false;desired=null;dispose()}
  function distance(s){return Math.hypot(env.me.x-s.x,env.me.z-s.z)}
  /* Gesamtschau: weitere Figuren in Sichtweite stehen gleichzeitig (Leerlauf-Animation, ohne
     Bedienfeld). Geladen wird erst, wenn die Hauptfigur steht, und immer nur eine zur Zeit. */
  var neben={},nebenLaedt=false,NEBEN_MAX=(env.nebenMax||2);
  function nebenFrei(k){var n=neben[k];if(!n)return;if(n.abort)n.abort.abort();n.tot=true;if(n.c){n.c.dispose()}delete neben[k]}
  function nebenStellen(n){var s=n.site,x=s.x,z=s.z;if(!env.canWalk(x,z)){for(var i=0;i<36;i++){var r=.5+i*.13,ang=i*2.4,xx=s.x+Math.cos(ang)*r,zz=s.z+Math.sin(ang)*r;if(env.canWalk(xx,zz)){x=xx;z=zz;break}}}
    n.root.position.set(x,env.height(x,z),z);n.root.rotation.y=Math.atan2(s.sx-x,s.sz-z);n.x=x;n.z=z}
  function nebenLaden(s){
    var n=neben[s.key]={site:s,abort:new AbortController()};nebenLaedt=true;
    fetch('w/historische-figuren/'+(s.model||s.file+'_Mobil.glb'),{signal:n.abort.signal}).then(function(r){if(!r.ok)throw Error('HTTP '+r.status);return r.arrayBuffer()}).then(function(bytes){
      if(n.tot)return null;parsing=true;
      return new Promise(function(resolve,reject){loader.parse(bytes,s.model?'w/historische-figuren/'+s.model.slice(0,s.model.lastIndexOf('/')+1):'',resolve,reject)}).finally(function(){parsing=false})
    }).then(function(g){
      if(!g)return;if(n.tot||neben[s.key]!==n){release(g);return}
      n.c=new Controller(g);n.root=g.scene;n.root.name='HistorischeFigur:'+s.key;
      n.root.traverse(function(o){if(o.isMesh){o.frustumCulled=false;(Array.isArray(o.material)?o.material:[o.material]).forEach(function(m){m.envMapIntensity=.65})}});
      env.scene.add(n.root);nebenStellen(n);
    }).catch(function(e){if(e.name!=='AbortError'){console.warn('Historische Figur (Gesamtschau):',s.key,e.message);n.fehler=clock+20}}).finally(function(){nebenLaedt=false;n.abort=null})
  }
  function nebenTick(dt,an){
    var k;
    if(!an){for(k in neben)nebenFrei(k);return}
    var haupt=active?active.site.key:desired?desired.key:'',nah=sites.filter(function(s){return s.key!==haupt&&distance(s)<40}).sort(function(a,b){return distance(a)-distance(b)}).slice(0,NEBEN_MAX);
    for(k in neben){var n=neben[k];if(k===haupt||distance(n.site)>52||n.fehler&&clock>n.fehler)nebenFrei(k)}
    if(active&&!nebenLaedt&&!pending&&!parsing)for(var i=0;i<nah.length;i++)if(!neben[nah[i].key]){nebenLaden(nah[i]);break}
    for(k in neben){var m=neben[k];if(m.c){m.c.setSpeech(0,0,0);m.c.update(dt)}}
  }
  return {
    select:function(key){preferred=sites.find(function(s){return s.key===key})||null;retryAt=0},
    update:function(dt,enabled){
      clock+=dt;
      if(!enabled){box.hidden=true;nebenTick(dt,false);return}
      if(preferred&&distance(preferred)>55)preferred=null;
      var alle=!!(env.gesamtschau&&env.gesamtschau()),nearest=preferred||sites.filter(function(s){return alle||!s.testOnly}).reduce(function(a,b){return !a||distance(b)<distance(a)?b:a},null);
      if(active&&!preferred&&distance(active.site)<22&&distance(nearest)>distance(active.site)-6)nearest=active.site;
      if(!nearest||distance(nearest)>35){if(active||pending)cancel();box.hidden=true;nebenTick(dt,false);return}
      if(desired!==nearest&&(active||pending))cancel();
      box.hidden=distance(nearest)>9;
      if(!active&&!pending&&!parsing&&clock>=retryAt)startLoad(nearest);
      if(active){if(Math.floor(clock*2)!==Math.floor((clock-dt)*2))ground();active.c.setSpeech(active.speak?Math.max(0,Math.sin(clock*10))*.75:0,active.speak?.12:0,active.speak?.08:0);active.c.update(dt)}
      nebenTick(dt,alle);
    },
    collides:function(x,z){if(active&&Math.hypot(x-active.x,z-active.z)<.43)return true;for(var k in neben){var n=neben[k];if(n.root&&Math.hypot(x-n.x,z-n.z)<.43)return true}return false},
    inspect:function(){return{neben:Object.keys(neben).filter(function(k){return !!neben[k].root}),active:active&&active.site.key,position:active&&active.root.position.toArray(),loading:pending,desired:desired&&desired.key,walking:active&&active.walk,speaking:active&&active.speak}},
    dispose:function(){for(var k in neben)nebenFrei(k);cancel();box.remove()}
  }
};
