/* Road edges, March 1933 reconstruction. Shared meshes and fixed near-field budgets.
   Static city heights come from source triangles; country shoulders follow loaded
   road triangles, including lateral slope and LOD changes. No collision mutation. */
(function () {
  'use strict';
  var T=THREE;
  function hash(x){var n=Math.sin(x*12.9898+78.233)*43758.5453;return n-Math.floor(n)}
  function seed(x,z){return hash(Math.round(x*100)*.137+Math.round(z*100)*.719)}
  function merge(parts){
    var p=[],n=[],uv=[];
    parts.forEach(function(g){var b=g.index?g.toNonIndexed():g,pa=b.attributes.position,na=b.attributes.normal,ua=b.attributes.uv;
      for(var i=0;i<pa.count;i++){p.push(pa.getX(i),pa.getY(i),pa.getZ(i));n.push(na.getX(i),na.getY(i),na.getZ(i));uv.push(ua?ua.getX(i):0,ua?ua.getY(i):0)}
      if(b!==g)b.dispose();g.dispose();
    });var o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(p,3));o.setAttribute('normal',new T.Float32BufferAttribute(n,3));o.setAttribute('uv',new T.Float32BufferAttribute(uv,2));return o;
  }
  function prism(profile,z0,z1){
    var p=[],ix=[],uv=[],N=profile.length;
    [z0,z1].forEach(function(z){profile.forEach(function(a){p.push(a[0],a[1],z);uv.push(a[0],z)})});
    for(var i=0;i<N;i++){var j=(i+1)%N;ix.push(i,j,N+i,j,N+j,N+i)}
    for(i=1;i<N-1;i++){ix.push(0,i+1,i,N,N+i,N+i+1)}
    var g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g=g.toNonIndexed();g.computeVertexNormals();return g;
  }
  function bevelBox(w,h,l,x,y,z,b){
    var g=prism([[-w/2,-h],[w/2,-h],[w/2,-b],[w/2-b,0],[-w/2+b,0],[-w/2,-b]],-l/2,l/2);g.translate(x,y,z);return g;
  }
  function geometries(){
    var curb=prism([[-.006,-1],[.18,-1],[.18,-.07],[.169,.012],[.007,.012],[-.006,-.09]],-.5,.5);
    var p=curb.attributes.position;
    // Small end wear; never change the placement line or create cracks in road geometry.
    for(var i=0;i<p.count;i++)if(Math.abs(p.getZ(i))>.49){p.setX(i,p.getX(i)+(p.getX(i)<.09?.003:-.003));if(p.getY(i)>-.1)p.setY(i,p.getY(i)-.025)}curb.computeVertexNormals();
    var blocks=[];
    for(var row=0;row<2;row++)for(var j=0;j<4;j++)blocks.push(bevelBox(.174,.025,.239,-.30+row*.186,-.001+(row?-.001:0),-.375+j*.25,.008));
    var gutter=merge(blocks);
    var rim=[];
    [-1,1].forEach(function(s){rim.push(bevelBox(.045,.018,.50,s*.228,0,0,.003));rim.push(bevelBox(.41,.018,.045,0,0,s*.228,.003))});
    for(j=0;j<8;j++)rim.push(bevelBox(.025,.025,.412,-.168+j*.048,-.002,0,.003));
    rim.push(bevelBox(.41,.024,.022,0,-.006,0,.002));var grate=merge(rim);
    // A shallow black bed gives genuine gaps between bars without cutting source road meshes.
    var well=new T.PlaneGeometry(.408,.408);well.rotateX(-Math.PI/2);well.translate(0,-.004,0);
    var coverParts=[],disk=new T.CylinderGeometry(.304,.304,.008,48);disk.translate(0,-.005,0);coverParts.push(disk);
    function ring(r,t,y){var g=new T.TorusGeometry(r,t,4,48);g.rotateX(Math.PI/2);g.translate(0,y,0);coverParts.push(g)}
    ring(.326,.012,-.004);ring(.289,.004,0);ring(.220,.003,0);ring(.100,.003,0);
    // Period-type radial ribs, no invented municipal crest, modern class stamp or foreign lettering.
    for(j=0;j<20;j++){var a=j*Math.PI/10,g=bevelBox(.012,.006,.178,0,.001,.192,.002);g.rotateY(a);coverParts.push(g)}
    // Sixteen individual repair setts around the frame; no floating disk on paving.
    for(j=0;j<16;j++){
      var a0=j*Math.PI/8+.012,a1=(j+1)*Math.PI/8-.012,pp=[],ii=[];
      [-.018,.001].forEach(function(y){[.347,.447].forEach(function(r){[a0,a1].forEach(function(a){pp.push(Math.cos(a)*r,y,Math.sin(a)*r)})})});
      ii=[4,5,6,5,7,6,0,2,1,1,2,3,0,1,4,1,5,4,2,6,3,3,6,7,0,4,2,2,4,6,1,3,5,3,7,5];
      var cg=new T.BufferGeometry();cg.setAttribute('position',new T.Float32BufferAttribute(pp,3));cg.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(16),2));cg.setIndex(ii);cg=cg.toNonIndexed();cg.computeVertexNormals();coverParts.push(cg);
    }
    var cover=merge(coverParts);
    var apron=new T.BufferGeometry();
    apron.setAttribute('position',new T.Float32BufferAttribute([-.025,0,-.5,.16,-.16,-.5,.65,-1,-.5,-.025,0,.5,.16,-.16,.5,.65,-1,.5],3));
    apron.setAttribute('uv',new T.Float32BufferAttribute([0,0,.28,0,1,0,0,1,.28,1,1,1],2));apron.setIndex([0,3,1,1,3,4,1,4,2,2,4,5]);apron.computeVertexNormals();
    var chip=new T.IcosahedronGeometry(1,0);chip.scale(1,.38,1);
    return {curb:curb,gutter:gutter,grate:grate,well:well,cover:cover,apron:apron,chip:chip};
  }
  function material(env,type){
    var metal=type==='grate'||type==='cover',soil=type==='apron';
    var m=new T.MeshStandardMaterial({color:metal?0x77716a:soil?0x756b56:0xb1aaa0,roughness:metal?.75:.93,metalness:metal?.65:0});
    if(type==='well'){m.color.setHex(0x17140f);m.metalness=0;return m}
    m.envMapIntensity=metal?.55:.35;m.extensions={derivatives:true};m.polygonOffset=soil;m.polygonOffsetFactor=soil?-1:0;m.polygonOffsetUnits=soil?-1:0;
    m.customProgramCacheKey=function(){return 'street-edge-3-'+type};
    m.onBeforeCompile=function(sh){
      sh.uniforms.uEdgeNoise={value:env.noise};sh.uniforms.uEdgeWeather={value:env.weather};sh.uniforms.uEdgeRadius=env.radius;
      sh.vertexShader='varying vec3 vEdgeWorld;varying vec3 vEdgeLocal;\n'+sh.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
vec4 edgeP=vec4(transformed,1.);
#ifdef USE_INSTANCING
edgeP=instanceMatrix*edgeP;
#endif
vEdgeWorld=(modelMatrix*edgeP).xyz;vEdgeLocal=position;
`);
      sh.fragmentShader='varying vec3 vEdgeWorld;varying vec3 vEdgeLocal;uniform sampler2D uEdgeNoise;uniform vec4 uEdgeWeather;uniform float uEdgeRadius;\n'+sh.fragmentShader;
      sh.fragmentShader=sh.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
float eDist=length(vViewPosition);
float eNear=1.-smoothstep(6.,26.,eDist);
float ePatch=texture2D(uEdgeNoise,vEdgeWorld.xz*.019).r;
float eGrain=texture2D(uEdgeNoise,(vEdgeWorld.xz+vEdgeWorld.y*.71)*3.1).r;
float eFine=texture2D(uEdgeNoise,(vEdgeWorld.xz+vEdgeWorld.y*.53)*19.7).r;
float eMoist=clamp(uEdgeWeather.y*(1.-uEdgeWeather.x),0.,1.);
float eRelief=0.;
float eDither=fract(dot(floor(gl_FragCoord.xy),vec2(.754877666,.569840296)));
float eFade=1.-smoothstep(uEdgeRadius-7.,uEdgeRadius,eDist);
if(eDither>eFade)discard;
`+(metal?`
float eRust=smoothstep(.43,.79,ePatch*.7+eGrain*.3);
${type==='cover'?'float eStone=step(.342,length(vEdgeLocal.xz));':''}
float eWear=smoothstep(-.006,.002,vEdgeLocal.y)*(1.-eRust*.60);
diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.143,.079,.039),eRust*.73);
diffuseColor.rgb*=mix(.70,1.16,eGrain)*(1.+(eFine-.5)*.24*eNear)*(1.-eMoist*.20);
eRelief=(eFine-.5)*.00035*eNear;
${type==='cover'?'diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.29,.275,.245)*mix(.72,1.08,eGrain)*(1.-eMoist*.22),eStone);':''}
`:soil?`
float eEdge=smoothstep(.35,.65,vEdgeLocal.x);
float eSoil=texture2D(uEdgeNoise,vEdgeWorld.xz*.83).r;
if(eDither>1.-eEdge*(.70+.30*eSoil))discard;
diffuseColor.rgb*=mix(.62,1.34,eSoil)*(1.+(eGrain-.5)*.45*eNear);
diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.70,.79,.55),eEdge*smoothstep(.5,.8,ePatch)*.45);
diffuseColor.rgb*=1.-eMoist*(.18+.16*(1.-eEdge));
eRelief=(eGrain-.5)*.002*eNear;
`:`
float eFoot=${type==='curb'?'1.-smoothstep(-.95,-.22,vEdgeLocal.y)':'smoothstep(.42,.73,ePatch)'};
float eDirt=eFoot*(.22+.78*smoothstep(.24,.76,ePatch));
${type==='gutter'?'float eBlock=fract(sin(dot(floor(vec2(vEdgeLocal.x*5.38,vEdgeLocal.z*4.)),vec2(17.17,91.3)))*43758.5);diffuseColor.rgb*=.72+.25*eBlock;':''}
diffuseColor.rgb*=mix(.82,1.10,ePatch)*(1.+(eGrain-.5)*.27*eNear+(eFine-.5)*.11*eNear);
diffuseColor.rgb*=mix(vec3(1.),vec3(.65,.60,.48),eDirt*.73);
diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.68,.77,.53),eFoot*smoothstep(.72,.86,ePatch)*.24);
diffuseColor.rgb*=1.-eMoist*(.14+.09*eFoot);
eRelief=(eGrain-.5)*.0008*eNear;
`));
      if(type==='cover')sh.fragmentShader=sh.fragmentShader.replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\nmetalnessFactor=mix(metalnessFactor,0.,eStone);');
      sh.fragmentShader=sh.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
roughnessFactor=clamp(${metal?'.78-eWear*.28+eRust*.19':'.92'}+(eGrain-.5)*.08-eMoist*.20,.35,1.);
${type==='cover'?'roughnessFactor=mix(roughnessFactor,.91,eStone);':''}
`).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
vec3 eDx=dFdx(-vViewPosition),eDy=dFdy(-vViewPosition);
vec3 eA=cross(eDy,normal),eB=cross(normal,eDx);
float eDet=dot(eDx,eA);
vec3 eGrad=sign(eDet)*(dFdx(eRelief)*eA+dFdy(eRelief)*eB)/max(abs(eDet),.0000001);
normal=normalize(normal-eGrad/max(1.,length(eGrad)/.16));
`);
    };return m;
  }
  function index(items){var cells=Object.create(null);items.forEach(function(s){var k=Math.floor(s.x/32)+'_'+Math.floor(s.z/32);(cells[k]||(cells[k]=[])).push(s)});return cells}
  function query(cells,p,r){var out=[],rr=r*r;
    for(var x=Math.floor((p.x-r)/32);x<=Math.floor((p.x+r)/32);x++)for(var z=Math.floor((p.z-r)/32);z<=Math.floor((p.z+r)/32);z++){
      var a=cells[x+'_'+z];if(!a)continue;for(var i=0;i<a.length;i++){var s=a[i],d=(s.x-p.x)*(s.x-p.x)+(s.z-p.z)*(s.z-p.z);if(d<rr)out.push({s:s,d:d})}
    }return out;
  }
  function samples(data){
    var items=[];
    data.segments.forEach(function(s,id){id=data.ids?data.ids[id]:id;var dx=s[2]-s[0],dz=s[3]-s[1],l=Math.hypot(dx,dz),nx=s[4],nz=s[5],sign=(-nz*dx+nx*dz)>0?1:-1;
      if(l<.05)return;var count=Math.max(1,Math.round(l/(.79+.15*seed(s[0],s[1])))),weights=[],sum=0;
      for(var i=0;i<count;i++){var w=.8+.4*hash(id*27+i*9);weights.push(w);sum+=w}
      var at=0;
      for(i=0;i<count;i++){var span=l*weights[i]/sum,t=(at+span*.5)/l;at+=span;
        items.push({x:s[0]+dx*t,z:s[1]+dz*t,y:s[6]+(s[7]-s[6])*t,road:s[8]+(s[9]-s[8])*t,outer:s[11]+(s[12]-s[11])*t,
          nx:nx,nz:nz,slope:(s[7]-s[6])/l*sign,roadSlope:(s[9]-s[8])/l*sign,outerSlope:(s[12]-s[11])/l*sign,
          length:Math.max(.05,span-.009),kind:s[10],tone:seed(s[0]+dx*t,s[1]+dz*t),id:id});
      }
    });return items;
  }
  // Read only longitudinal outer edges from UVs: never the end-cap between road sides.
  // Triangle endpoints already contain every terrain-grid split and cambers.
  function meshEdges(mesh){
    var g=mesh.geometry,p=g&&g.attributes.position,u=g&&g.attributes.uv,ix=g&&g.index;if(!p||!u)return [];
    var edges=new Map(),cnt=ix?ix.count:p.count;
    function key(a,b){var x=[p.getX(a),p.getY(a),p.getZ(a)].map(function(v){return v.toFixed(4)}).join(',');var y=[p.getX(b),p.getY(b),p.getZ(b)].map(function(v){return v.toFixed(4)}).join(',');return x<y?x+'|'+y:y+'|'+x}
    for(var i=0;i<cnt;i+=3){var a=[ix?ix.getX(i):i,ix?ix.getX(i+1):i+1,ix?ix.getX(i+2):i+2];
      for(var j=0;j<3;j++){var b=a[j],c=a[(j+1)%3],d=a[(j+2)%3],ub=u.getX(b),uc=u.getX(c);
        if(Math.abs(ub-uc)>1e-5||!(ub<1e-5||ub>1-1e-5))continue;
        var k=key(b,c);if(edges.has(k)){edges.delete(k);continue}
        var dx=p.getX(c)-p.getX(b),dz=p.getZ(c)-p.getZ(b),len=Math.hypot(dx,dz);if(len<.02)continue;
        var nx=dz/len,nz=-dx/len,mx=(p.getX(b)+p.getX(c))*.5,mz=(p.getZ(b)+p.getZ(c))*.5;
        if(nx*(p.getX(d)-mx)+nz*(p.getZ(d)-mz)>0){nx=-nx;nz=-nz}
        // Equation y=ax*x+az*z+c through the actual road triangle.
        var ex=p.getX(d)-p.getX(b),ez=p.getZ(d)-p.getZ(b),dy=p.getY(c)-p.getY(b),ey=p.getY(d)-p.getY(b),det=dx*ez-ex*dz;
        if(Math.abs(det)<1e-8)continue;var ax=(dy*ez-ey*dz)/det,az=(dx*ey-ex*dy)/det;
        edges.set(k,{x0:p.getX(b),z0:p.getZ(b),x1:p.getX(c),z1:p.getZ(c),y0:p.getY(b),y1:p.getY(c),nx:nx,nz:nz,ax:ax,az:az});
      }
    }return Array.from(edges.values());
  }
  window.Strassenraender=function(env){
    var dead=false,pending=false,ready=false,clock=0,retry=0,timer=0,lastX=Infinity,lastZ=Infinity,lastLight=null,data=null,cells=null,drains=null,covers=null;
    var meshes={},all=null,rural=new Map(),matrix=new T.Matrix4(),color=new T.Color(),rad={value:env.mobile?32:46};
    var caps=env.mobile?{curb:384,gutter:240,grate:8,well:8,cover:5,apron:190,chip:100}:{curb:704,gutter:360,grate:14,well:14,cover:9,apron:320,chip:160};
    var stats={citySamples:0,ruralSegments:0,metres:0,loadError:null,visited:0};
    var fallback=null;
    if(!env.noise){fallback=new T.DataTexture(new Uint8Array([128,128,128,255]),1,1,T.RGBAFormat);fallback.needsUpdate=true}
    var matEnv={noise:env.noise||fallback,weather:env.weather||new Float32Array(4),radius:rad};
    function build(){var g=geometries();Object.keys(caps).forEach(function(k){var m=new T.InstancedMesh(g[k],material(matEnv,k),caps[k]);m.name='Straßenrand · '+k;m.instanceMatrix.setUsage(T.DynamicDrawUsage);m.instanceColor=new T.InstancedBufferAttribute(new Float32Array(caps[k]*3).fill(1),3);m.instanceColor.setUsage(T.DynamicDrawUsage);m.count=0;m.frustumCulled=false;m.receiveShadow=k!=='well';m.castShadow=false;if(env.decorate)env.decorate(m,k);env.scene.add(m);meshes[k]=m})}
    function load(){pending=true;fetch('w/natur/strassenraender.json?v=6').then(function(r){if(!r.ok)throw Error('HTTP '+r.status);return r.json()}).then(function(d){
      if(dead)return;if(d.version!==2||!Array.isArray(d.segments))throw Error('Unsupported road data');data=d;all=d.segments.map(function(s,id){return{x:(s[0]+s[2])*.5,z:(s[1]+s[3])*.5,segment:s,id:id}});cells=index(all);
      function objects(a){return index(a.map(function(v){return{x:v[0],z:v[1],y:v[2],nx:v[3],nz:v[4],id:v[5],roadSlope:v[6]||0,cross:v[7]||0}}))}
      drains=objects(d.inlets);covers=objects(d.covers);build();stats.citySegments=all.length;stats.citySamples=0;stats.metres=d.metres;ready=true;stats.loadError=null;
    }).catch(function(e){if(!dead){retry=clock+30;stats.loadError=e.message;console.warn('Straßenränder:',e.message)}}).finally(function(){pending=false})}
    function put(type,x,y,z,nx,nz,L,H,slope,cross,tone){
      var m=meshes[type];if(m.count>=caps[type])return;
      matrix.set(nx,0,-nz*L,x,cross||0,H||1,(slope||0)*L,y,nz,0,nx*L,z,0,0,0,1);
      m.setMatrixAt(m.count,matrix);var shade=.83+.27*(tone===undefined?.5:tone);color.setRGB(shade*1.025,shade,shade*.96);m.setColorAt(m.count,color);m.count++;
    }
    function valid(s){return !env.valid||env.valid(s.x,s.z,s)}
    function refreshRural(p,r){
      var list=env.roads?env.roads(p,r):[],keep=new Set(),out=[];
      list.forEach(function(m){if(!m||!m.geometry||m.visible===false)return;keep.add(m.uuid);var old=rural.get(m.uuid);
        if(!old||old.geometry!==m.geometry){old={geometry:m.geometry,edges:meshEdges(m)};rural.set(m.uuid,old)}
        old.edges.forEach(function(e){var mx=(e.x0+e.x1)*.5,mz=(e.z0+e.z1)*.5,len=Math.hypot(e.x1-e.x0,e.z1-e.z0);
          if(Math.hypot(mx-p.x,mz-p.z)>r+len*.5)return;
          var n=Math.max(1,Math.ceil(len/1.1));
          for(var j=0;j<n;j++){var t=(j+.5)/n,x=e.x0+(e.x1-e.x0)*t,z=e.z0+(e.z1-e.z0)*t;if((x-p.x)**2+(z-p.z)**2>r*r)continue;
            if(env.ruralValid&&!env.ruralValid(x,z))continue;
            var y=e.y0+(e.y1-e.y0)*t;out.push({s:{x:x,z:z,road:y,y:y+.018,outer:y-.025,nx:e.nx,nz:e.nz,
              roadSlope:-e.nz*e.ax+e.nx*e.az,slope:-e.nz*e.ax+e.nx*e.az,cross:e.nx*e.ax+e.nz*e.az,
              length:Math.max(.05,len/n-.008),kind:3,tone:seed(x,z)},d:(x-p.x)**2+(z-p.z)**2})}
        });
      });rural.forEach(function(v,k){if(!keep.has(k))rural.delete(k)});stats.ruralSegments=0;rural.forEach(function(v){stats.ruralSegments+=v.edges.length});return out;
    }
    function update(dt,enabled){
      if(dead)return;clock+=dt;timer+=dt;if(!enabled){Object.keys(meshes).forEach(function(k){meshes[k].visible=false});return}
      if(!ready){if(!pending&&clock>=retry)load();return}
      Object.keys(meshes).forEach(function(k){meshes[k].visible=true});
      if(timer<.35)return;var p=env.position(),light=!!env.light(),moved=Math.hypot(p.x-lastX,p.z-lastZ);
      if(timer<1.6&&moved<1.25&&light===lastLight)return;timer=0;lastX=p.x;lastZ=p.z;lastLight=light;
      var radius=light?27:env.mobile?32:46;rad.value=radius;
      Object.keys(meshes).forEach(function(k){meshes[k].count=0});
      var selected=query(cells,p,radius+2),local=samples({segments:selected.map(function(q){return q.s.segment}),ids:selected.map(function(q){return q.s.id})});
      var nearby=local.map(function(s){return{s:s,d:(s.x-p.x)**2+(s.z-p.z)**2}}).filter(function(q){return q.d<radius*radius});
      var ruralItems=refreshRural(p,radius);stats.citySamples=local.length;stats.visited=nearby.length+ruralItems.length;
      nearby=nearby.filter(function(q){return valid(q.s)}).concat(ruralItems).sort(function(a,b){return a.d-b.d});
      var inlets=query(drains,p,radius-3).filter(function(q){return valid(q.s)}).sort(function(a,b){return a.d-b.d});
      inlets.slice(0,light?3:caps.grate).forEach(function(q){var s=q.s;put('grate',s.x,s.y,s.z,s.nx,s.nz,1,1,s.roadSlope,s.cross,seed(s.x,s.z));put('well',s.x,s.y,s.z,s.nx,s.nz,1,1,s.roadSlope,s.cross,.1)});
      query(covers,p,radius-4).filter(function(q){return valid(q.s)}).sort(function(a,b){return a.d-b.d}).slice(0,light?2:caps.cover).forEach(function(q){var s=q.s;put('cover',s.x,s.y,s.z,s.nx,s.nz,1,1,s.roadSlope,s.cross,seed(s.x,s.z))});
      nearby.forEach(function(q){var s=q.s,L=s.length,near=q.d<(light?24:env.mobile?32:46)**2;
        if(s.kind<2&&meshes.curb.count<(light?150:caps.curb))put('curb',s.x,s.y,s.z,s.nx,s.nz,L,Math.max(.012,s.y-s.road),s.slope,0,s.tone);
        if(s.kind<2&&near&&meshes.gutter.count<(light?64:caps.gutter)){
          var gx=s.x-s.nx*.21,gz=s.z-s.nz*.21;
          var spans=[[-L*.5,L*.5]];
          inlets.slice(0,light?3:caps.grate).forEach(function(d){
            var dx=d.s.x-s.x,dz=d.s.z-s.z,along=-s.nz*dx+s.nx*dz,across=s.nx*dx+s.nz*dz;
            if(Math.abs(across+.21)>.46||Math.abs(along)>L*.5+.30)return;
            var lo=along-.274,hi=along+.274,next=[];
            spans.forEach(function(a){if(hi<=a[0]||lo>=a[1])next.push(a);else{if(lo>a[0])next.push([a[0],lo]);if(hi<a[1])next.push([hi,a[1]])}});spans=next;
          });
          spans.forEach(function(a){var len=a[1]-a[0],offset=(a[0]+a[1])*.5;if(len>.07)put('gutter',s.x-s.nz*offset,s.road+.004+s.roadSlope*offset,s.z+s.nx*offset,s.nx,s.nz,len,1,s.roadSlope,0,s.tone*.85)});
        }
        if(s.kind>0&&meshes.apron.count<(light?72:caps.apron)){
          if(s.kind===3){
            // Sit on the actual road face, not on the coarser terrain height function.
            // Country apron is shifted inward; no hanging skirt across deep ditches.
            put('apron',s.x-s.nx*.62,s.road+.012-s.cross*.62,s.z-s.nz*.62,s.nx,s.nz,L,0.008,s.roadSlope,s.cross,s.tone);
          }else put('apron',s.x,s.road+.003,s.z,s.nx,s.nz,L,Math.max(.008,s.road-s.outer),s.roadSlope,0,s.tone);
        }
        if(near&&s.tone>.38&&meshes.chip.count<(light?22:caps.chip)){
          var off=s.kind===0?-.32:s.kind===3?-.20:.20+.25*s.tone,xx=s.x+s.nx*off,zz=s.z+s.nz*off;
          var yy=s.kind===3?s.road+s.cross*off:s.kind===0?s.road:s.road-(s.road-s.outer)*Math.max(0,off/.65);
          var size=.012+.029*hash(s.tone*73),a=s.tone*6.283,nx=Math.cos(a),nz=Math.sin(a);
          var mesh=meshes.chip,i=mesh.count;
          matrix.set(nx*size,0,-nz*size*1.4,xx,0,size,0,yy+.005,nz*size,0,nx*size*1.4,zz,0,0,0,1);
          mesh.setMatrixAt(i,matrix);color.setRGB(.63+s.tone*.3,.60+s.tone*.3,.53+s.tone*.3);mesh.setColorAt(i,color);mesh.count++;
        }
      });
      Object.keys(meshes).forEach(function(k){var m=meshes[k];m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true});
    }
    return {update:update,inspect:function(){var counts={},draw=0,tri=0,bytes=0;
      Object.keys(meshes).forEach(function(k){var m=meshes[k];counts[k]=m.count;if(m.count&&m.visible){draw++;tri+=m.count*(m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count)/3}bytes+=m.instanceMatrix.array.byteLength+(m.instanceColor?m.instanceColor.array.byteLength:0)});
      return Object.assign({},stats,{ready:ready,counts:counts,limits:caps,drawCalls:draw,triangles:tri,instanceBytes:bytes,ruralMeshes:rural.size});
    },dispose:function(){dead=true;Object.keys(meshes).forEach(function(k){var m=meshes[k];env.scene.remove(m);m.geometry.dispose();m.material.dispose()});meshes={};rural.clear();all=cells=data=drains=covers=null;if(fallback)fallback.dispose()}};
  };
  window.Strassenraender.geometry=geometries;window.Strassenraender.material=material;window.Strassenraender.samples=samples;window.Strassenraender.index=index;window.Strassenraender.query=query;window.Strassenraender.meshEdges=meshEdges;
})();
