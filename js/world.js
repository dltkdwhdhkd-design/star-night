// 구운 빛 지도를 입힌 천문대를 불러온다
import * as T from 'three';
export const scene=new T.Scene(),cam=new T.PerspectiveCamera(68,1,.05,260);cam.rotation.order='YXZ';
export let D=null;export const nodes={},pick=[],M={};let chunks={};
const V='?v='+(self.VER||1),TL=new T.TextureLoader;
const tex=(n,srgb,rep=1)=>new Promise((ok,no)=>TL.load('tex/'+n+V,t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;if(rep)t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;ok(t)},0,()=>no(new Error('그림을 불러오지 못했습니다: '+n))));
export const flash=new T.SpotLight(0xffe9c4,0,17,.50,.55,1.25);
const ROUGH={plank:.52,wood:.6,plaster:.95,paper:.95,concrete:.93,tile:.38,fabric:1,metal:.42,snow:.9,brick:.95,books:.8,plain:.7,decal:.8};
export async function load(low,prog=()=>{}){
 D=await fetch('data/world.json'+V).then(r=>r.json());prog(.1);const bin=await fetch('data/world.bin'+V).then(r=>r.arrayBuffer());prog(.35);
 const names=Object.keys(ROUGH),lm=await tex(low&&D.big?'light_s.webp':'light.webp',1,0);lm.channel=1;lm.anisotropy=1;prog(.6);
 await Promise.all(names.map(async n=>{const o={map:await tex(n+(n==='decal'?'.webp':'.jpg'),1,n!=='decal'),lightMap:lm,lightMapIntensity:low?1:Math.PI,vertexColors:true};if(n==='decal')Object.assign(o,{transparent:true,alphaTest:.02,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2});
  if(low){o.lightMapIntensity=Math.PI;M[n]=new T.MeshLambertMaterial(o)}else{o.roughness=ROUGH[n];o.metalness=0;if(n!=='decal'){o.normalMap=await tex(n+'_n.jpg',0);o.normalScale=new T.Vector2(.8,.8)}M[n]=new T.MeshStandardMaterial(o)}
  M[n].color.setScalar(1.3)}));prog(.9);
 M.glass=new T.MeshBasicMaterial({color:0xbfd4e6,transparent:true,opacity:.13,depthWrite:false,side:T.DoubleSide});
 for(const m of D.mesh){let o=m.o;const n=m.v,take=(C,k,b)=>{const a=new C(bin,o,n*k);o+=n*k*b;return a},g=new T.BufferGeometry;
  g.setAttribute('position',new T.BufferAttribute(take(Float32Array,3,4),3));g.setAttribute('uv',new T.BufferAttribute(take(Float32Array,2,4),2));g.setAttribute('uv1',new T.BufferAttribute(take(Uint16Array,2,2),2,true));g.setAttribute('normal',new T.BufferAttribute(take(Int8Array,4,1),4,true));g.setAttribute('color',new T.BufferAttribute(take(Uint8Array,4,1),4,true));g.setIndex(new T.BufferAttribute(m.w?new Uint32Array(bin,o,m.i):new Uint16Array(bin,o,m.i),1));
  const k=new T.Mesh(g,M[m.m]);k.userData.c=m.c;let par=chunks[m.c]??=scene.add(new T.Group)&&scene.children[scene.children.length-1];if(m.n){if(!nodes[m.n]){const q=nodes[m.n]=new T.Group;q.position.fromArray(D.piv[m.n]);par.add(q)}nodes[m.n].add(k);k.userData.n=m.n}else{par.add(k);k.matrixAutoUpdate=false}if(m.m==='decal')k.renderOrder=1;if(m.m!=='glass')pick.push(k)}
 // 하늘: 해가 낮게 걸린 겨울 저녁
 const sky=new T.Mesh(new T.SphereGeometry(230,32,20),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{s:{value:new T.Vector3(-.819,.2588,.512).normalize()}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;uniform vec3 s;void main(){vec3 n=normalize(d);float h=max(n.y,0.),k=max(dot(n,s),0.);vec3 c=mix(vec3(.93,.72,.52),vec3(.50,.62,.80),smoothstep(0.,.32,h));c=mix(c,vec3(.25,.38,.62),smoothstep(.25,.95,h));float w=sin(n.x*9.+n.y*26.)*.5+sin(n.z*13.-n.y*31.+2.)*.5;c+=vec3(.16,.09,.05)*smoothstep(.2,1.1,w)*(1.-smoothstep(.05,.45,h));c+=vec3(1.,.55,.22)*pow(k,6.)*.55+vec3(1.,.85,.6)*pow(k,90.)*.7+vec3(1.)*smoothstep(.9992,.9996,k);gl_FragColor=vec4(pow(c,vec3(1.)),1.);}`}));sky.renderOrder=-5;scene.add(sky);scene.sky=sky;
 scene.fog=new T.Fog(0xd9c4b0,28,170);flash.position.set(.18,-.14,.05);flash.target.position.set(0,-.05,-5);cam.add(flash,flash.target);scene.add(cam);
 for(const m of Object.values(M))m.needsUpdate=true;prog(1)}
/* 보이지 않는 구역은 그리지 않는다 */
export function cull(p){const u=p.y<-.9,near=Math.hypot(p.x-21,p.z+4)<13||Math.hypot(p.x-21,p.z+20)<14;for(const k in chunks)chunks[k].visible=u?/^(tunnel|boiler|prep|doors|domeout)$/.test(k):k==='tunnel'?near:true;scene.sky.position.set(p.x,0,p.z)}
