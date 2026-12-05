// Compile the actual city ground shader callbacks, not a separately reimplemented material.
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert');
const base=path.resolve(__dirname,'../daemmerungsrand');global.THREE=require(base+'/three.min.js');
const html=fs.readFileSync(base+'/westerntor.html','utf8');
for(const script of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g))new vm.Script(script[1]);
for(const line of html.split('\n'))if(line.startsWith('THREE.ShaderChunk.'))vm.runInThisContext(line);
Object.assign(global,{window:{},SPARM:false,MOB:false,renderer:{capabilities:{maxTextures:16,isWebGL2:true}},WXU:new Float32Array(4),NT:null,PADM:{value:null},PADB:{value:new THREE.Vector4()},KIN:{x:469.87,z:-499.28,c:.80902,s:-.58779},STADTDRECK:{bereit:{value:1}},STADTSTEIN:{bereit:{value:1}},STADTRAND:{bereit:{value:1},karte:{value:new THREE.Vector4()}},UWT:{value:0},ANI:4});
global.gtex=(url)=>{const t=new THREE.Texture();t.userData={url};return t};
global.stadtDreckBild=()=>gtex('w/natur/strassenschmutz-512.webp');global.stadtSteinBild=()=>gtex('w/natur/steinrelief.png');global.stadtRandBild=()=>gtex('w/natur/stadtfahrbahn-abstand.png');
global.umDetailShader=sh=>{sh.fragmentShader='uniform sampler2D uBodenBild;uniform float uBodenDa;\n'+sh.fragmentShader};
global.umGrasnarbe=()=>false;global.wurzelMaterial=()=>{};global.stadtBodenFoto=()=>gtex('v/rasen_d.jpg');
vm.runInThisContext(html.slice(html.indexOf('function stadtFlaechenShader('),html.indexOf('/* Dom: das Gebäude')));
vm.runInThisContext(html.slice(html.indexOf('var WOLKE_GLSL='),html.indexOf('function graMat(){')));
function expand(s){return s.replace(/#include <(\w+)>/g,(_,k)=>expand(THREE.ShaderChunk[k])).replace(/NUM_(?:DIR|POINT|SPOT|HEMI|RECT_AREA)_LIGHT_SHADOWS|NUM_(?:POINT|SPOT|HEMI|RECT_AREA)_LIGHTS|NUM_CLIPPING_PLANES|UNION_CLIPPING_PLANES/g,'0').replace(/NUM_DIR_LIGHTS/g,'1')}
const result=[];
for(const mode of ['desktop','mobile','saver','eight-samplers'])for(const kind of ['road','walk','curb','grass']){
 MOB=mode==='mobile';SPARM=mode==='saver';renderer.capabilities.maxTextures=mode==='eight-samplers'?8:16;
 const m=new THREE.MeshStandardMaterial({map:gtex(kind==='road'?'v/cobble_d.jpg':'v/platten_d.jpg')});
 let o=kind==='road'?{sc:.5,pud:1,art:'kopfstein',stein:1,flip:1,pm:2}:kind==='walk'?{art:'gehweg',stein:3,flip:1}:kind==='grass'?{sc:.498,art:'rasen',t2:gtex('v/erde.jpg'),pm:1}:{art:'kleinpflaster',lokal:1};
 gfx(m,o);const sh={uniforms:{},vertexShader:THREE.ShaderLib.standard.vertexShader,fragmentShader:THREE.ShaderLib.standard.fragmentShader};m.onBeforeCompile(sh);
 const normal=kind==='road'?'#define USE_NORMALMAP\n#define TANGENTSPACE_NORMALMAP\n':'';
 const vs='#version 330\n'+normal+'#define attribute in\n#define varying out\n#define texture2D texture\n#define HIGH_PRECISION\n#define USE_MAP\n#define USE_UV\nuniform mat4 modelMatrix,modelViewMatrix,projectionMatrix,viewMatrix;uniform mat3 normalMatrix;uniform vec3 cameraPosition;uniform bool isOrthographic;in vec3 position,normal;in vec2 uv;\n'+expand(sh.vertexShader);
 const tone=expand(THREE.ShaderChunk.tonemapping_pars_fragment)+'\nvec3 toneMapping(vec3 color){return CustomToneMapping(color); }\n';
 const fsx='#version 330\n'+normal+'#define TONE_MAPPING\n#define WX\n'+(MOB?'#define WXL\n':'')+'#define USE_MAP\n#define USE_UV\n#define varying in\n#define texture2D texture\n#define gl_FragColor outColor\n#define HIGH_PRECISION\nout vec4 outColor;uniform mat4 viewMatrix;uniform vec3 cameraPosition;uniform bool isOrthographic;vec4 linearToOutputTexel(vec4 x){return vec4(pow(x.rgb,vec3(1./2.2)),x.a);}\nvec4 mapTexelToLinear(vec4 x){return vec4(pow(x.rgb,vec3(2.2)),x.a);}\n'+tone+expand(sh.fragmentShader);
 assert.equal(/uniform sampler2D tStadtDreck/.test(fsx),['road','walk','curb'].includes(kind)&&mode!=='saver'&&mode!=='eight-samplers');
 result.push({kind,mode,vertex:vs,fragment:fsx});
}
fs.writeFileSync(process.argv[2]||'/tmp/street-materials.json',JSON.stringify(result));console.log('HTML syntax and 16 ground material variants exported.');
