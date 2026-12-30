// 구운 빛 지도를 입힌 천문대를 불러온다
import * as T from 'three';
export const scene=new T.Scene(),cam=new T.PerspectiveCamera(68,1,.05,260);cam.rotation.order='YXZ';
export let D=null;export const nodes={},M={};let chunks={};
const V='?v='+(self.VER||9),TL=new T.TextureLoader;
/* 파일이 한 번에 안 오면 잠깐 쉬었다 다시 받는다 */
const again=async(f,k=0)=>{try{return await f()}catch(e){if(k>5)throw e;await new Promise(r=>setTimeout(r,400*1.8**k));return again(f,k+1)}},get=(u,t)=>again(async()=>{const r=await fetch(u);if(!r.ok)throw new Error('파일을 받지 못했습니다: '+u);return r[t]()});
const tex=(...a)=>again(()=>tex1(...a)),tex1=(n,srgb,rep=1)=>new Promise((ok,no)=>TL.load('tex/'+n+V,t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;if(rep)t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;ok(t)},0,()=>no(new Error('그림을 불러오지 못했습니다: '+n))));
export const flash=new T.SpotLight(0xffe9c4,0,17,.50,.55,1.25);
const ROUGH={plank:.5,wood:.55,plaster:.95,paper:.95,concrete:.93,tile:.34,fabric:1,metal:.4,snow:.9,brick:.95,books:.8,plain:.66,decal:.8},names=Object.keys(ROUGH);
/* 화질. 2 요철과 광택까지, 1 같은 빛에 무늬만, 0 가장 가볍게. 하는 도중에도 바꿀 수 있다 */
export let tier=1;const maps={},norm={};let lm=null;
/* 색 다듬기. 화면 전체를 다시 훑지 않고 물체를 칠할 때 같이 한다 */
const GR="gl_FragColor.rgb=max(gl_FragColor.rgb,0.);{vec3 c=gl_FragColor.rgb;float m=max(c.r,max(c.g,c.b));if(m>.72)c*=(.72+.28*(1.-exp(-(m-.72)*1.8)))/m;float l=dot(c,vec3(.25,.62,.13));c=mix(vec3(l),c,1.10);c=mix(c,c*c*(3.-2.*c),.16);c*=mix(vec3(.96,.99,1.05),vec3(1.03,1.,.96),smoothstep(.05,.5,l));gl_FragColor.rgb=c;}\n#include <colorspace_fragment>";
export const grade=m=>{m.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <colorspace_fragment>',GR)};m.customProgramCacheKey=()=>'gr4';return m};
function mats(){for(const n of names){const o={map:maps[n],lightMap:lm,lightMapIntensity:Math.PI,vertexColors:true};if(n==='decal')Object.assign(o,{transparent:true,alphaTest:.02,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2});let m;if(tier>1&&norm[n]!==undefined){o.roughness=ROUGH[n];o.metalness=0;if(norm[n]){o.normalMap=norm[n];o.normalScale=new T.Vector2(.9,.9)}m=new T.MeshStandardMaterial(o)}else m=new T.MeshLambertMaterial(o);m.color.setScalar(1.3);M[n]?.dispose();M[n]=grade(m)}
 M.glass??=new T.MeshBasicMaterial({color:0xbfd4e6,transparent:true,opacity:.13,depthWrite:false,side:T.DoubleSide});for(const c of Object.values(chunks))c.traverse(k=>{if(k.userData.m)k.material=M[k.userData.m]})}
export async function setTier(t){tier=t;if(t>1)await Promise.all(names.map(async n=>{if(norm[n]===undefined)norm[n]=n==='decal'?null:await tex(n+'_n.jpg',0)}));if(tier!==t)return;if(lm)mats();}
/* 이름이 map인 현장을 연다. 다른 현장이 열려 있으면 치우고 바꾼다 */
let sky=null,dk='';export let map='';
export async function load(name,look,prog=()=>{}){
 const F=name==='obs'?'world':name,L=name==='obs'?'light':name;const [d,bin,l]=await Promise.all([get(`data/${F}.json${V}`,'json'),get(`data/${F}.bin${V}`,'arrayBuffer').then(b=>(prog(.45),b)),tex(`${L}${tier<2?'_s':''}.webp`,1,0),...names.map(async n=>{if(n==='decal'){const k=name==='obs'?'decal':name+'_decal';if(dk!==k){const t=await tex(k+'.webp',1,0);maps.decal?.dispose();maps.decal=t;dk=k}}else maps[n]??=await tex(n+'.jpg',1,1)}),tier>1?setTier(2):0]);prog(.85);
 for(const k in chunks){chunks[k].traverse(o=>o.geometry?.dispose());chunks[k].removeFromParent()}chunks={};for(const k in nodes)delete nodes[k];lm?.dispose();D=d;map=name;lm=l;lm.channel=1;lm.anisotropy=1;
 mats();
 for(const m of D.mesh){let o=m.o;const n=m.v,take=(C,k,b)=>{const a=new C(bin,o,n*k);o+=n*k*b;return a},g=new T.BufferGeometry;
  g.setAttribute('position',new T.BufferAttribute(take(Float32Array,3,4),3));g.setAttribute('uv',new T.BufferAttribute(take(Float32Array,2,4),2));g.setAttribute('uv1',new T.BufferAttribute(take(Uint16Array,2,2),2,true));g.setAttribute('normal',new T.BufferAttribute(take(Int8Array,4,1),4,true));g.setAttribute('color',new T.BufferAttribute(take(Uint8Array,4,1),4,true));g.setIndex(new T.BufferAttribute(m.w?new Uint32Array(bin,o,m.i):new Uint16Array(bin,o,m.i),1));
  const k=new T.Mesh(g,M[m.m]);k.userData.m=m.m;let par=chunks[m.c];if(!par){scene.add(par=chunks[m.c]=new T.Group);par.name=m.c}if(m.n){if(!nodes[m.n]){const q=nodes[m.n]=new T.Group;q.position.fromArray(D.piv[m.n]);par.add(q)}nodes[m.n].add(k)}else{par.add(k);k.matrixAutoUpdate=false}if(m.m==='decal')k.renderOrder=1}
 dress(look);portals();if(name==='obs')doorNote();prog(1)}
/* 하늘과 안개, 창으로 드는 햇살 */
const SKY={dusk:{t:[.25,.38,.62],m:[.50,.62,.80],b:[.93,.72,.52],g:[1,.55,.22],c:1,s:0},day:{t:[.24,.47,.80],m:[.52,.72,.93],b:[.86,.92,.96],g:[.42,.40,.34],c:.45,s:0},night:{t:[.012,.018,.045],m:[.03,.045,.09],b:[.075,.10,.16],g:[.30,.36,.50],c:0,s:1}};
function dress(look={}){const k=SKY[look.sky||'dusk'],v=a=>new T.Vector3(...a),sun=v(look.sun||[-.819,.2588,.512]).normalize();
 if(!sky){sky=new T.Mesh(new T.SphereGeometry(230,32,20),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{s:{value:v([0,1,0])},t:{value:v([0,0,0])},m:{value:v([0,0,0])},b:{value:v([0,0,0])},g:{value:v([0,0,0])},c:{value:1},n:{value:0}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;uniform vec3 s,t,m,b,g;uniform float c,n;float hs(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}void main(){vec3 q=normalize(d);float h=max(q.y,0.),k=max(dot(q,s),0.);vec3 o=mix(b,m,smoothstep(0.,.32,h));o=mix(o,t,smoothstep(.25,.95,h));float w=sin(q.x*9.+q.y*26.)*.5+sin(q.z*13.-q.y*31.+2.)*.5;o+=vec3(.16,.09,.05)*c*smoothstep(.2,1.1,w)*(1.-smoothstep(.05,.45,h));o+=g*pow(k,6.)*.55*mix(1.,.25,n)+mix(vec3(1.,.85,.6),vec3(.8,.86,1.),n)*pow(k,90.)*mix(.7,.12,n)+vec3(1.)*smoothstep(.9992,.9996,k);if(n>.5){vec3 i=floor(q*150.);float r=hs(i);o+=vec3(.85,.9,1.)*step(.9965,r)*smoothstep(.32,.05,length(fract(q*150.)-.5))*smoothstep(.04,.3,h);}gl_FragColor=vec4(o,1.);}`}));sky.renderOrder=-5;scene.add(sky);
  flash.position.set(.18,-.14,.05);flash.target.position.set(0,-.05,-5);cam.add(flash,flash.target);scene.add(cam)}
 const u=sky.material.uniforms;u.s.value.copy(sun);for(const q of'tmbg')u[q].value.set(...k[q]);u.c.value=k.c;u.n.value=k.s;const f=look.fog||[0xd9c4b0,28,170];scene.fog=new T.Fog(...f);for(const m of Object.values(M))m.needsUpdate=true;
}
/* ---------- 보이는 방만 그린다 ---------- 문이나 창으로 이어져 보이는 방만 따라간다. 닫힌 문 너머는 그리지 않는다 */
const PT={},R4=[-1,-1,1,1],pv=new T.Vector4,VP=new T.Matrix4;
function portals(){for(const k in PT)delete PT[k];const add=(a,b,q,door)=>{(PT[a]??=[]).push({to:b,q,door});(PT[b]??=[]).push({to:a,q,door})},W=D.vis;for(const d of D.door){const [a,b]=W.door[d.id],[x,y,z]=d.p,w=d.w,h=d.h;add(a,b,d.ax==='x'?[[x,y,z],[x+w,y,z],[x+w,y+h,z],[x,y+h,z]]:[[x,y,z],[x,y,z+w],[x,y+h,z+w],[x,y+h,z]],d.id)}for(const [a,b,q] of W.link)add(a,b,q?[0,3,6,9].map(i=>q.slice(i,i+3)):null);for(const [c,...q] of W.win){const r=c==='roof'?'stair':c;(PT[r]??=[]).push({to:'out',q:[0,3,6,9].map(i=>q.slice(i,i+3)),win:1})}}
function clip(q,r){let a=9,b=9,c=-9,d=-9;for(const p of q){pv.set(p[0],p[1],p[2],1).applyMatrix4(VP);if(pv.w<.08)return Math.hypot(p[0]-cam.position.x,p[1]-cam.position.y,p[2]-cam.position.z)<4||q.some(z=>(pv.set(z[0],z[1],z[2],1).applyMatrix4(VP),pv.w>.08))?r:null;const x=pv.x/pv.w,y=pv.y/pv.w;a=Math.min(a,x);c=Math.max(c,x);b=Math.min(b,y);d=Math.max(d,y)}a=Math.max(a-.01,r[0]);b=Math.max(b-.01,r[1]);c=Math.min(c+.01,r[2]);d=Math.min(d+.01,r[3]);return a<c&&b<d?[a,b,c,d]:null}
let seen={};let days=['out','roof'];export const setDays=d=>days=d;const isOut=r=>days.includes(r);
function walk(r,rc,path){seen[r]=1;if(path.length>7)return;for(const p of PT[r]||[]){if(path.includes(p.to))continue;if(p.door&&Math.abs(nodes['door:'+p.door]?.rotation.y||0)<.004)continue;const q=p.q?clip(p.q,rc):rc;if(!q)continue;if(p.to==='out'){seen.out=1;continue}walk(p.to,q,[...path,p.to])}}
export function cull(p,rm){sky.position.set(p.x,0,p.z);cam.updateMatrixWorld();VP.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);seen={};const B=D.vis.bld,bld=k=>k.startsWith('ext:')?k.slice(4):B[k]||'a';
 if(rm==='dome'&&map==='obs'&&Math.hypot(p.x-12,p.z+21)>4.6)rm='out';
 if(!rm||isOut(rm)){for(const k in chunks)chunks[k].visible=k!=='tunnel'||map!=='obs'||Math.hypot(p.x-21,p.z+4)<13;for(const d of D.door)nodes['door:'+d.id].visible=true;return}
 walk(rm,R4,[rm]);const my=B[rm]||'a',V=D.vis.door;for(const k in chunks)chunks[k].visible=k==='doors'||!!seen[k]||k==='domeout'&&!!seen.dome||!!seen.out&&(k==='out'||k==='roof'&&(my!=='a'||!!seen.stair)||k.startsWith('ext:')||bld(k)!==my&&k!=='tunnel');for(const id in V)nodes['door:'+id].visible=!!(seen[V[id][0]]||seen[V[id][1]])}
export const shown=()=>Object.keys(chunks).filter(k=>chunks[k].visible);
/* 관리실 문에 붙은 쪽지. 문을 따라 움직인다 */
function doorNote(){const n=nodes['door:office'],c=document.createElement('canvas');c.width=512;c.height=352;const g=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;
 const draw=()=>{g.textAlign='left';g.fillStyle='#e9dfc0';g.fillRect(0,0,512,352);g.strokeStyle='#b7aa86';g.lineWidth=2;for(let y=96;y<340;y+=74){g.beginPath();g.moveTo(0,y);g.lineTo(512,y);g.stroke()}g.fillStyle='#1b2a4a';const L=['열쇠는 내가 갖고 다님','급하면 식당으로 올 것'];let z=74;const f=()=>g.font=`${z}px "Nanum Pen Script",cursive`;f();while(z>30&&L.some(x=>g.measureText(x).width>450)){z-=2;f()}L.forEach((x,i)=>g.fillText(x,30,86+i*74));g.textAlign='right';g.fillText('배정수',480,86+3*74);g.fillStyle='#c9c1a6';g.fillRect(200,0,112,26);t.needsUpdate=true};draw();
 /* 손글씨 글꼴은 늦게 올 수 있다 */let k=0;const w=()=>document.fonts.load('60px "Nanum Pen Script"','열쇠').then(f=>{if(f.length)draw();else if(++k<20)setTimeout(w,1500)}).catch(()=>{});w();
 const m=new T.Mesh(new T.PlaneGeometry(.32,.22),grade(new T.MeshLambertMaterial({map:t,color:0x7a7a7a,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.14})));m.position.set(.031,1.52,.45);m.rotation.set(0,Math.PI/2,.03,'YXZ');n.add(m)}
