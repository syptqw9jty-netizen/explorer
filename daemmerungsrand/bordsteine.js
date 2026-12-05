/* Near-field detailing along existing curb boundaries. One draw call, shared geometry,
   bounded instance buffer; original sidewalks remain the collision/far-distance mesh. */
(function () {
  'use strict';
  function hash(x) { var n=Math.sin(x*12.9898+78.233)*43758.5453;return n-Math.floor(n); }
  function geometry() {
    // Profile: road-facing arris is chamfered; both ends have a small bevel.
    var profile=[[-.006,-.104],[.18,-.104],[.18,-.006],[.172,.003],[.005,.003],[-.006,-.008]];
    var vertices=[],indices=[],uv=[];
    [-.5,-.491,.491,.5].forEach(function(z,ring){
      profile.forEach(function(p){var end=ring===0||ring===3;
        vertices.push(p[0]+(end?(p[0]<.087?.004:-.004):0),p[1]+(end?(p[1]<-.05?.004:-.004):0),z);
        uv.push(z+.5,p[1]);
      });
    });
    for(var r=0;r<3;r++)for(var i=0;i<6;i++){
      var a=r*6+i,b=r*6+(i+1)%6,c=b+6,d=a+6;indices.push(a,b,d,b,c,d);
    }
    for(var k=1;k<5;k++){indices.push(0,k+1,k);indices.push(18,18+k,19+k)}
    var g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(vertices,3));
    g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(indices);
    g=g.toNonIndexed();g.computeVertexNormals();return g;
  }
  function material(env) {
    var m=new THREE.MeshStandardMaterial({color:0xa6a198,roughness:.88,metalness:0});
    m.envMapIntensity=.45;m.extensions={derivatives:true};
    m.customProgramCacheKey=function(){return 'bordstein-1'};
    m.onBeforeCompile=function(sh){
      sh.uniforms.uBordNoise={value:env.noise};sh.uniforms.uBordWeather={value:env.weather};
      sh.vertexShader='varying vec3 vBordWorld;varying float vBordHeight;\n'+sh.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
vec4 curbPosition=vec4(transformed,1.);
#ifdef USE_INSTANCING
curbPosition=instanceMatrix*curbPosition;
#endif
vBordWorld=(modelMatrix*curbPosition).xyz;vBordHeight=position.y;
`);
      sh.fragmentShader='varying vec3 vBordWorld;varying float vBordHeight;uniform sampler2D uBordNoise;uniform vec4 uBordWeather;\n'+sh.fragmentShader;
      sh.fragmentShader=sh.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
float curbNear=1.-smoothstep(8.,30.,length(vViewPosition));
float curbPatch=texture2D(uBordNoise,vBordWorld.xz*.19).r;
float curbGrain=texture2D(uBordNoise,(vBordWorld.xz+vBordWorld.y*.71)*1.87).r;
float curbBase=1.-smoothstep(-.097,-.041,vBordHeight);
float curbDirt=curbBase*(.25+.75*smoothstep(.22,.74,curbPatch));
float curbMoist=clamp(uBordWeather.y*(1.-uBordWeather.x),0.,1.);
float curbMoss=curbBase*smoothstep(.71,.84,curbPatch)*.32;
diffuseColor.rgb*=mix(.88,1.09,curbPatch)*(1.+(curbGrain-.5)*.24*curbNear);
diffuseColor.rgb*=mix(vec3(1.),vec3(.69,.64,.54),curbDirt);
diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.67,.79,.51),curbMoss);
diffuseColor.rgb*=1.-curbMoist*(.12+.09*curbBase);
float curbWear=smoothstep(-.015,.002,vBordHeight);
float curbRelief=(curbGrain-.5)*.0009*curbNear;
`)
      .replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
roughnessFactor=clamp(.91-curbWear*.15+(curbGrain-.5)*.10-curbMoist*.22,.43,1.);
`)
      .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
vec3 curbDx=dFdx(-vViewPosition),curbDy=dFdy(-vViewPosition);
vec3 curbA=cross(curbDy,normal),curbB=cross(normal,curbDx);
float curbDet=dot(curbDx,curbA);
vec3 curbGrad=sign(curbDet)*(dFdx(curbRelief)*curbA+dFdy(curbRelief)*curbB)/max(abs(curbDet),.0000001);
normal=normalize(normal-curbGrad/max(1.,length(curbGrad)/.18));
`);
    };
    return m;
  }
  function stones(data) {
    var out=[];
    data.segments.forEach(function(s,index){
      var dx=s[2]-s[0],dz=s[3]-s[1],length=Math.hypot(dx,dz),count=Math.max(1,Math.round(length/(.77+.19*hash(index))));
      // Unequal stone lengths; endpoints stay on the existing segment.
      var weights=[],sum=0;for(var i=0;i<count;i++){var w=.78+.44*hash(index*997+i);weights.push(w);sum+=w}
      var at=0;
      for(var j=0;j<count;j++){
        var span=length*weights[j]/sum,t=(at+span*.5)/length,seed=hash(index*701+j*7.31);
        out.push({x:s[0]+dx*t,z:s[1]+dz*t,y:s[6],nx:s[4],nz:s[5],length:Math.max(.055,span-.008),tone:seed});at+=span;
      }
    });return out;
  }
  window.BordsteinDetails=function(env){
    var all=null,mesh=null,pending=false,dead=false,lastX=Infinity,lastZ=Infinity,elapsed=0,retryAt=0,clock=0;
    var max=env.mobile?384:768,matrix=new THREE.Matrix4(),color=new THREE.Color();
    function load(){pending=true;fetch('w/natur/bordsteine.json?v=2').then(function(r){if(!r.ok)throw Error('HTTP '+r.status);return r.json()}).then(function(data){
      if(dead)return;var prepared=stones(data);mesh=new THREE.InstancedMesh(geometry(),material(env),max);mesh.name='Bordsteine · Nahdetails';mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);mesh.count=0;mesh.frustumCulled=false;mesh.receiveShadow=true;mesh.castShadow=false;env.scene.add(mesh);all=prepared;
    }).catch(function(e){retryAt=clock+30;console.warn('Bordsteine:',e.message)}).finally(function(){pending=false})}
    return {
      update:function(dt,enabled){
        if(dead)return;clock+=dt;elapsed+=dt;
        if(!enabled){if(mesh)mesh.visible=false;return}
        var p=env.position(),light=env.light();
        if(!all){if(!pending&&clock>=retryAt)load();return}
        mesh.visible=true;if(elapsed<.4)return;
        // Refresh even when standing still, as collision tiles/cut-outs can finish loading.
        if(elapsed<2&&Math.hypot(p.x-lastX,p.z-lastZ)<1.5)return;
        elapsed=0;lastX=p.x;lastZ=p.z;
        var radius=light?27:env.mobile?48:68,limit=light?160:max,r2=radius*radius;
        var nearby=all.map(function(s){return{s:s,d:(s.x-p.x)*(s.x-p.x)+(s.z-p.z)*(s.z-p.z)}}).filter(function(q){return q.d<r2&&env.valid(q.s.x,q.s.z)}).sort(function(a,b){return a.d-b.d}).slice(0,limit);
        nearby.forEach(function(q,i){var s=q.s,nx=s.nx,nz=s.nz,L=s.length;
          // Columns: inward width, up, longitudinal axis; determinant is positive.
          matrix.set(nx,0,-nz*L,s.x,0,1,0,s.y,nz,0,nx*L,s.z,0,0,0,1);mesh.setMatrixAt(i,matrix);
          var shade=.84+.26*s.tone;color.setRGB(shade*(1.+s.tone*.035),shade,shade*(1.-s.tone*.045));mesh.setColorAt(i,color);
        });
        mesh.count=nearby.length;mesh.instanceMatrix.needsUpdate=true;if(mesh.instanceColor)mesh.instanceColor.needsUpdate=true;
      },
      inspect:function(){return{total:all?all.length:0,visible:mesh?mesh.count:0,limit:max,drawCalls:mesh&&mesh.visible&&mesh.count?1:0}},
      dispose:function(){dead=true;if(mesh){env.scene.remove(mesh);mesh.geometry.dispose();mesh.material.dispose();mesh=null}all=null}
    };
  };
  window.BordsteinDetails.geometry=geometry;window.BordsteinDetails.material=material;window.BordsteinDetails.stones=stones;
})();
