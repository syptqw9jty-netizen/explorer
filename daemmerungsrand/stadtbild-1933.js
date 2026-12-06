/* Dated, source-backed street traces. Existing building geometry owns each anchor.
   Assemblies live outside building roots: streamed GLBs must never dispose our
   shared materials. No network request, new building or unverified fallback. */
(function(root){
  'use strict';
  var T=root.THREE,D=root.Stadtbild1933Daten;
  // Registered before the world's capture listeners. Native dialog controls keep
  // their default keyboard behavior, while shortcuts cannot move the player.
  if(root.addEventListener)['keydown','keyup'].forEach(function(type){root.addEventListener(type,function(e){var controller=root.__stadtbild1933;if(!controller||!controller.isOpen())return;if(type==='keydown'&&e.key==='Escape'){e.preventDefault();controller.close()}e.stopImmediatePropagation()},true)});
  function makeMaterials(){
    var materials={},textures=[],geometries=[],cloth=[];
    function geometry(g){geometries.push(g);return g}
    function material(key,options){if(!materials[key])materials[key]=new T.MeshStandardMaterial(options);return materials[key]}
    function canvasTexture(design){
      var c=document.createElement('canvas');c.width=512;c.height=design==='ns'||design==='reich'?768:512;
      var q=c.getContext('2d'),w=c.width,h=c.height,flag=design==='ns'||design==='reich';
      q.fillStyle=flag?'#a02724':design==='boycott'?'#ddd3b7':'#dddcd0';q.fillRect(0,0,w,h);
      if(design==='reich'){
        ['#242322','#e5dfcd','#a02724'].forEach(function(color,i){q.fillStyle=color;q.fillRect(0,i*h/3,w,h/3)});
      }else if(design==='ns'){
        q.fillStyle='#e7e0cc';q.beginPath();q.arc(w/2,h/2,179,0,Math.PI*2);q.fill();
        q.save();q.translate(w/2,h/2);q.rotate(Math.PI/4);q.strokeStyle='#191919';q.lineWidth=44;q.lineCap='butt';q.lineJoin='miter';
        for(var a=0;a<4;a++){q.save();q.rotate(a*Math.PI/2);q.beginPath();q.moveTo(0,0);q.lineTo(0,-105);q.lineTo(105,-105);q.stroke();q.restore()}q.restore();
      }else{
        q.fillStyle='#292720';q.textAlign='center';q.textBaseline='middle';
        if(design==='boycott'){
          q.strokeStyle='#494237';q.lineWidth=2;q.strokeRect(21,23,470,466);
          q.font='bold 54px Georgia,serif';['Wer hier kauft','wird','photografiert'].forEach(function(s,i){q.fillText(s,256,166+i*88,455)});
        }else{
          q.strokeStyle='#55574e';q.lineWidth=5;q.strokeRect(13,13,486,486);
          q.font='bold 81px Georgia,serif';q.fillText(design==='ss-office'?'S. S.':'N. S. B. O.',256,195,451);
          q.font='48px Georgia,serif';q.fillText('Geschäftsstelle',256,321,445);
        }
      }
      // Deterministic fibres, dirt and abrasion for the drawn designs; delivered originals use imageTexture.
      var seed=1933;
      function random(){seed=(Math.imul(seed,1664525)+1013904223)|0;return(seed>>>0)/4294967296}
      q.globalAlpha=flag ? .065 : .08;
      for(var i=0;i<3300;i++){q.fillStyle=i%3?'#24221c':'#fff8df';var x=random()*w,y=random()*h;q.fillRect(x,y,flag?1:1+random()*2,flag?2:1)}
      if(flag){q.globalAlpha=.13;q.strokeStyle='#e3ccaf';q.lineWidth=1;for(i=9;i<w;i+=4){q.beginPath();q.moveTo(i,0);q.lineTo(i,h);q.stroke()}q.globalAlpha=.3;q.strokeStyle='#53432f';q.strokeRect(6,6,w-12,h-12)}
      else if(design==='boycott'){q.globalAlpha=.13;q.strokeStyle='#705c40';q.lineWidth=2;q.beginPath();q.moveTo(0,h*.53);q.lineTo(w,h*.52);q.stroke()}
      q.globalAlpha=1;
      var tx=new T.CanvasTexture(c);tx.encoding=T.sRGBEncoding;tx.anisotropy=2;textures.push(tx);return tx;
    }
    function printed(design){return material(design,{map:canvasTextureOnce(design),color:design.indexOf('bild:')===0?0xe2d8c2:0xffffff,roughness:design.indexOf('office')>=0?.71:1,metalness:design.indexOf('office')>=0?.12:0,side:design==='ns'||design==='reich'?T.DoubleSide:T.FrontSide})}
    // Gelieferte Originalvorlagen (w/plakate/…): als Bild geladen, Herkunft in quellen.html und ASSETS.md.
    function imageTexture(design){var tx=new T.TextureLoader().load(design.slice(5));tx.encoding=T.sRGBEncoding;tx.anisotropy=2;textures.push(tx);return tx}
    var maps={};function canvasTextureOnce(k){return maps[k]||(maps[k]=k.indexOf('bild:')===0?imageTexture(k):canvasTexture(k))}
    var metal=material('metal',{color:0x45473c,roughness:.83,metalness:.65});
    function mesh(g,m,parent,x,y,z){var o=new T.Mesh(g,m);if(x!==undefined)o.position.set(x,y,z);o.receiveShadow=true;parent.add(o);return o}
    function rod(parent,a,b,radius){var av=new T.Vector3().fromArray(a),bv=new T.Vector3().fromArray(b),v=bv.clone().sub(av);
      var o=mesh(geometry(new T.CylinderGeometry(radius,radius,v.length(),8)),metal,parent);
      o.position.copy(av.add(bv).multiplyScalar(.5));o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),v.normalize());return o}
    function visual(record){
      var group=new T.Group();group.name='Stadtbild1933:'+record.id;
      (record.props||[]).forEach(function(p,index){
        var mount=new T.Group();mount.position.fromArray(p.position);mount.rotation.y=p.yaw||0;group.add(mount);
        if(p.type==='flag'){
          mesh(geometry(new T.BoxGeometry(.11,.24,.035)),metal,mount,0,0,.012);
          rod(mount,[0,-.06,.02],[0,.24,.76],.018);rod(mount,[-.53,.24,.76],[.53,.24,.76],.012);
          var geo=geometry(new T.PlaneGeometry(.96,1.44,10,16)),o=mesh(geo,printed(p.design),mount,0,.24-.72,.76),at=geo.attributes.position;
          for(var j=0;j<at.count;j++)at.setZ(j,.012*Math.cos(at.getX(j)*24)+.008);geo.computeVertexNormals();
          cloth.push({geometry:geo,mesh:o,phase:index*2.7});
        }else{
          if(p.type==='enamel'){
            mesh(geometry(new T.BoxGeometry(p.width+.018,p.height+.018,.014)),metal,mount,0,0,.008);
          }
          var plane=geometry(new T.PlaneGeometry(p.width,p.height,p.type==='paper'?8:1,p.type==='paper'?10:1));
          if(p.type==='paper'){
            var pos=plane.attributes.position;
            for(var k=0;k<pos.count;k++){var xx=pos.getX(k),yy=pos.getY(k);pos.setZ(k,.0015*Math.sin(xx*40+yy*13)+.002*Math.pow(yy/(p.height/2),8))}plane.computeVertexNormals();
          }
          mesh(plane,printed(p.design),mount,0,0,p.type==='paper'?.008:.017);
          if(p.type==='enamel'){
            var screws=new T.InstancedMesh(geometry(new T.CylinderGeometry(.007,.007,.006,8)),metal,4),matrix=new T.Matrix4(),rotation=new T.Quaternion().setFromAxisAngle(new T.Vector3(1,0,0),Math.PI/2),k0=0;
            [-1,1].forEach(function(x){[-1,1].forEach(function(y){matrix.compose(new T.Vector3(x*(p.width/2-.022),y*(p.height/2-.022),.021),rotation,new T.Vector3(1,1,1));screws.setMatrixAt(k0++,matrix)})});mount.add(screws);
          }
        }
      });return group;
    }
    return {visual:visual,animate:function(time){cloth.forEach(function(c){if(!c.mesh.parent||!c.mesh.parent.parent||!c.mesh.parent.parent.visible)return;var at=c.geometry.attributes.position;
      for(var i=0;i<at.count;i++){var x=at.getX(i),y=at.getY(i),drop=(.72-y)/1.44;at.setZ(i,.008+.012*Math.cos(x*24)+drop*.035*Math.sin(time*1.6+x*11+c.phase)+drop*.012*Math.sin(time*2.4-y*6))}at.needsUpdate=true;c.geometry.computeVertexNormals()})},
      dispose:function(){geometries.forEach(function(g){g.dispose()});textures.forEach(function(t){t.dispose()});Object.keys(materials).forEach(function(k){materials[k].dispose()});cloth.length=0},
      inspect:function(){return{textures:textures.length,materials:Object.keys(materials).length,geometries:geometries.length}}};
  }
  function Stadtbild1933(options){
    var scene=options.scene,manual='auto',date='',pool=null,entries={},elapsed=0,animationElapsed=0,time=0,dead=false,lastUI='',panel=null,button=null,badge=null,menuButton=null,previousFocus=null;
    var manualQuery=new URLSearchParams(root.location?root.location.search:'').get('zeitbild');
    if(D.periods.some(function(p){return p.key===manualQuery}))manual=manualQuery;
    function context(){return options.context?options.context():{}}
    function currentDate(){return D.resolveDate(context(),manual)}
    function periodLabel(key){var p=D.periods.find(function(p){return p.key===key});return p?p.label:key==='nach-1933-03-11'?'Nach dem 11. März 1933':key==='nach-1933-04-20'?'Nach dem 20. April 1933':key==='datum-offen'?'Datum nicht gesichert':key.split('-').reverse().join('.')}
    function refresh(){
      if(!panel)return;
      panel.querySelector('#sb-zeit').value=manual;
      var p=D.periods.find(function(p){return p.key===manual});panel.querySelector('#sb-erklaerung').textContent=p.note;
      panel.querySelector('#sb-datum').textContent=periodLabel(currentDate());
      badge.textContent=(manual==='auto'?'Zeitspuren · ':'Ansicht · ')+periodLabel(currentDate());
      panel.querySelectorAll('[data-sb-card]').forEach(function(c){var r=D.records.find(function(r){return r.id===c.dataset.sbCard});c.classList.toggle('sb-aktuell',r.period===currentDate());var tag=c.querySelector('.sb-zustand');tag.textContent=r.visit?(r.period===currentDate()?'In dieser Ansicht':'Eigene Zeitansicht'):'Quellennachweis · noch ohne Platzierung'})
    }
    function setPeriod(key){
      if(!D.periods.some(function(p){return p.key===key}))return false;
      manual=key;elapsed=1;lastUI='';if(options.changed)options.changed(manual);refresh();return true;
    }
    function close(){if(panel&&panel.open){panel.close();if(options.lock)options.lock(false);if(previousFocus&&previousFocus.isConnected)previousFocus.focus()}}
    function open(){
      if(!panel)return;previousFocus=document.activeElement;
      if(document.pointerLockElement&&document.exitPointerLock)document.exitPointerLock();
      if(options.lock)options.lock(true);refresh();if(!panel.open)panel.showModal();panel.querySelector('#sb-schliessen').focus();
    }
    function visit(id){var r=D.records.find(function(r){return r.id===id});if(!r||!r.visit)return false;
      if(options.canVisit&&!options.canVisit()){if(panel){var status=panel.querySelector('#sb-status');status.textContent='Bitte zuerst aussteigen oder die laufende Szene beenden.';status.scrollIntoView({block:'nearest'})}return false}
      setPeriod(r.period);close();if(options.visit)options.visit(Object.assign({},r.visit,{stadtbild:r.id}));return true;
    }
    function element(tag,text,parent){var e=document.createElement(tag);if(text)e.textContent=text;if(parent)parent.appendChild(e);return e}
    function createUI(){
      panel=element('dialog',null,document.body);panel.id='stadtbild-panel';panel.setAttribute('aria-labelledby','sb-title');
      var head=element('header',null,panel),eyebrow=element('p','DER BESUCHER · HISTORISCHE SPUREN',head);eyebrow.className='sb-eyebrow';
      element('h2','Stadtbild 1933',head).id='sb-title';button=element('button','Schließen',head);button.id='sb-schliessen';button.type='button';button.onclick=close;
      var intro=element('p','Wie die nationalsozialistische Herrschaft im öffentlichen Raum sichtbar wurde: Geschäftsstellen, Beflaggung und antisemitische Einschüchterung.',panel);intro.className='sb-intro';
      var controls=element('div',null,panel);controls.className='sb-controls';var label=element('label','Zeitansicht',controls);label.htmlFor='sb-zeit';
      var select=element('select',null,controls);select.id='sb-zeit';D.periods.forEach(function(p){var o=element('option',p.label,select);o.value=p.key});select.onchange=function(){setPeriod(this.value)};
      element('strong','',controls).id='sb-datum';element('p','',controls).id='sb-erklaerung';var status=element('p','',controls);status.id='sb-status';status.setAttribute('role','status');
      var cards=element('div',null,panel);cards.className='sb-cards';
      D.records.forEach(function(r){
        var card=element('article',null,cards);card.dataset.sbCard=r.id;
        element('span','',card).className='sb-zustand';element('h3',r.title,card);element('p',r.address,card).className='sb-adresse';
        element('p',r.fact,card);
        var disclosure=element('details',null,card);element('summary','Beleg und Rekonstruktion',disclosure);element('p',r.interpretation,disclosure);
        r.sources.forEach(function(k){var s=D.sources[k],a=element('a',s.title,disclosure);a.href=s.url;a.target='_blank';a.rel='noopener noreferrer'});
        if(r.visit){var jump=element('button','Ort ansehen',card);jump.type='button';jump.dataset.sbVisit=r.id;jump.onclick=function(){visit(r.id)}}
      });
      var note=element('p','Die Zeitansichten verändern nur diese datierten Ergänzungen. Der übrige Spielstand enthält auch zeitlich nicht zugeordnete Kulissen. Eine gewählte Ansicht pausiert den Fortgang der Erzählung; „Der Erzählung folgen“ setzt ihn fort.',panel);note.className='sb-footer';
      panel.addEventListener('cancel',function(e){e.preventDefault();close()});
      panel.addEventListener('click',function(e){if(e.target===panel){var b=panel.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)close()}});
      badge=element('button','Zeitspuren',document.body);badge.type='button';badge.id='stadtbild-badge';badge.hidden=true;badge.onclick=open;
      var menu=document.getElementById('setp');if(menu){menuButton=element('button','Stadtbild 1933 · Orte und Zeiten');menuButton.className='g';menuButton.type='button';menuButton.id='stadtbild-menu';menuButton.onclick=function(){menu.classList.remove('an');open()};menu.insertBefore(menuButton,menu.firstChild)}
      refresh();
    }
    function input(e){if(!panel||!panel.open)return;
      // Let native select, link, Tab and button behavior run; prevent world keys.
      if(e.type==='keydown'&&e.key==='Escape'){e.preventDefault();close()}
      e.stopPropagation();
    }
    if(options.ui!==false){createUI();['keydown','keyup','pointerdown','pointermove','pointerup','wheel','touchstart','touchmove','touchend'].forEach(function(type){panel.addEventListener(type,input)})}
    function update(dt,started){
      if(dead)return;time+=dt;elapsed+=dt;animationElapsed+=dt;var now=currentDate();
      if(pool&&animationElapsed>=.10){pool.animate(time);animationElapsed=0}
      if(now!==date)elapsed=1;
      if(elapsed<.3)return;elapsed=0;date=now;
      var pos=options.position(),near=false;
      D.records.forEach(function(r){if(!r.building)return;
        var distance=Math.hypot(pos.x-r.visit.zo,pos.z+r.visit.zn),active=started&&date===r.period&&distance<95;
        var building=active?options.building(r.building):null;
        if(building&&building.parent&&building.visible){
          var entry=entries[r.id];if(!entry){if(!pool)pool=makeMaterials();var obj=pool.visual(r);scene.add(obj);entry=entries[r.id]={object:obj,root:null};obj.matrixAutoUpdate=false}
          building.updateMatrixWorld(true);entry.object.matrix.copy(building.matrixWorld);entry.object.matrixWorldNeedsUpdate=true;entry.object.visible=true;entry.root=building;near=true;
        }else if(entries[r.id]){entries[r.id].object.visible=false;entries[r.id].root=null}
      });
      if(badge){badge.hidden=!started||(!near&&manual==='auto');var signature=manual+'|'+date;if(signature!==lastUI){lastUI=signature;refresh()}}
    }
    function dispose(){if(dead)return;dead=true;close();Object.keys(entries).forEach(function(k){scene.remove(entries[k].object)});entries={};if(pool)pool.dispose();if(panel)panel.remove();if(badge)badge.remove();if(menuButton)menuButton.remove()}
    if(manual!=='auto'&&options.changed)options.changed(manual);
    return {update:update,dispose:dispose,open:open,close:close,visit:visit,setPeriod:setPeriod,
      isPreview:function(){return manual!=='auto'},isOpen:function(){return!!(panel&&panel.open)},date:currentDate,
      inspect:function(){return{manual:manual,date:currentDate(),active:Object.keys(entries).filter(function(k){return entries[k].object.visible}),resources:pool?pool.inspect():{textures:0,materials:0,geometries:0}}}
    };
  }
  root.Stadtbild1933=Stadtbild1933;
  // Shared scene builder used by the geometry/render checks as well as gameplay.
  root.Stadtbild1933Materialien=makeMaterials;
})(typeof window!=='undefined'?window:globalThis);
