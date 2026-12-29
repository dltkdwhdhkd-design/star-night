import * as T from 'three';
import {load,scene,cam,D,nodes,flash,cull} from './world.js';
import {st,setSend,send,apply,fresh} from './state.js';
import {DOC,DOORN,LOCK,TOTAL} from './content.js';
import {$,ui,openDoc,openCode,openBook,openMap,openEnd,close,toast,badge,refresh,map,esc} from './ui.js';
import {Mate,colorOf} from './people.js';
import {Net} from './net.js';
import {Host,store,MAXP} from './host.js';
import * as A from './audio.js';
const Q=new URLSearchParams(location.search),touch=matchMedia('(pointer:coarse)').matches&&!Q.has('mouse')||Q.has('touch'),TEST=Q.has('test');
const cfg=Object.assign({q:'auto',s:1,b:1.0,inv:0},store.get('hb-cfg'));const saveCfg=()=>store.set('hb-cfg',cfg);
const low=cfg.q==='low'||(cfg.q==='auto'&&touch);
const rd=new T.WebGLRenderer({canvas:$('c'),antialias:!low,powerPreference:'high-performance'});rd.toneMapping=T.NoToneMapping;
let W=1,H=1,pr=Math.min(devicePixelRatio||1,low?1.25:1.5);
function size(){W=innerWidth;H=innerHeight;rd.setPixelRatio(pr);rd.setSize(W,H,false);cam.aspect=W/H;cam.fov=W/H>1.2?66:78;cam.updateProjectionMatrix()}addEventListener('resize',size);size();
const fill=new T.PointLight(0xdfe4ff,low?.4:.55,6,1.6);cam.add(fill);
/* ---------- 몸과 벽 ---------- */
const me={x:11,y:-.15,z:19.4,yaw:0,pit:0,fl:1,vy:0,bob:0},RAD=.27;let mode='title',room='out',net=null,host=null,lob=null,seq=-1,mates=new Map,entered=false;
const cols=[];const doorBox={};
function solids(){cols.length=0;for(const c of D.col)cols.push(c);for(const d of D.door){const [x,y,z]=d.p,t=.1;doorBox[d.id]=d.ax==='x'?[x,z-t,x+d.w,z+t,y,y+d.h]:[x-t,z,x+t,z+d.w,y,y+d.h]}}
const shelfBox=()=>{const x=20.95-st.S.shelf*1.72;return[x-.65,.16,x+.65,.62,0,2]};
function each(f){for(const c of cols)f(c);for(const d of D.door)if(!st.S.open[d.id])f(doorBox[d.id]);f(shelfBox())}
function hitFix(p,y){for(let k=0;k<3;k++)each(c=>{if(y+1.6<c[4]||y+.42>c[5])return;let nx,nz,r=RAD;if(c.length===7){const vx=c[2]-c[0],vz=c[3]-c[1],t=Math.max(0,Math.min(1,((p.x-c[0])*vx+(p.z-c[1])*vz)/(vx*vx+vz*vz)));nx=c[0]+vx*t;nz=c[1]+vz*t;r+=c[6]}else{nx=Math.max(c[0],Math.min(c[2],p.x));nz=Math.max(c[1],Math.min(c[3],p.z))}
 let dx=p.x-nx,dz=p.z-nz,d=Math.hypot(dx,dz);if(d>=r)return;if(d<1e-5){const a=[p.x-c[0],c[2]-p.x,p.z-c[1],c[3]-p.z],i=a.indexOf(Math.min(...a));if(i===0)p.x=c[0]-r;else if(i===1)p.x=c[2]+r;else if(i===2)p.z=c[1]-r;else p.z=c[3]+r;return}p.x=nx+dx/d*r;p.z=nz+dz/d*r})}
function ground(x,z,y){let g=-99;for(const f of D.floor){const h=f[4];if(h>y+.55||h<=g||h===-.15&&x>16.9&&x<24.1&&(z<-16.9&&z>-25.1||x>20.05&&x<21.85&&z>-3.4&&z<.1))continue;if(f[3]===null?Math.hypot(x-f[0],z-f[1])<f[2]:x>=f[0]&&x<=f[2]&&z>=f[1]&&z<=f[3])g=h}for(const r of D.ramp)if(x>=r[0]&&x<=r[2]&&z>=r[1]&&z<=r[3]){const t=r[6]==='x'?(x-r[0])/(r[2]-r[0]):(z-r[1])/(r[3]-r[1]),h=r[4]+(r[5]-r[4])*t;if(h<=y+.55&&h>g)g=h}return g}
/* 두 점 사이를 벽이 막는가 */
function blocked(a,b){let hit=false;each(c=>{if(hit||c[5]-c[4]<1.7)return;const lo=Math.min(a.y,b.y),hi=Math.max(a.y,b.y);if(hi<c[4]||lo>c[5])return;if(c.length===7){const s=(p,q,r)=>(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]),A1=[a.x,a.z],B1=[b.x,b.z],C1=[c[0],c[1]],D1=[c[2],c[3]];if(s(A1,B1,C1)*s(A1,B1,D1)<0&&s(C1,D1,A1)*s(C1,D1,B1)<0)hit=true;return}
 let t0=0,t1=1;for(const [p,q,l,h] of [[a.x,b.x,c[0]+.03,c[2]-.03],[a.z,b.z,c[1]+.03,c[3]-.03]]){const d=q-p;if(Math.abs(d)<1e-6){if(p<l||p>h)return}else{let u=(l-p)/d,v=(h-p)/d;if(u>v)[u,v]=[v,u];t0=Math.max(t0,u);t1=Math.min(t1,v);if(t0>t1)return}}if(t1>.02&&t0<.97)hit=true});return hit}
const roomAt=(x,y,z)=>{let b=null,ba=1e9;for(const r of D.room){if(x<r.r[0]||x>r.r[2]||z<r.r[1]||z>r.r[3]||y<r.y-.6||y>r.y+r.h-.4)continue;const a=(r.r[2]-r.r[0])*(r.r[3]-r.r[1]);if(a<ba){ba=a;b=r}}return b||D.room[D.room.length-1]};
/* ---------- 입력 ---------- */
const key={};let locked=false,useLock=!touch,mx=0,my=0;
const playing=()=>mode==='play'&&!ui.open&&!lob?.h;
addEventListener('keydown',e=>{if(e.target.matches?.('input,select'))return;if(mode!=='play')return;const k=e.code;if(ui.open){if(k==='Escape'||k==='KeyE'||(ui.open==='book'&&(k==='Tab'||k==='KeyN'))||(ui.open==='map'&&k==='KeyM')){e.preventDefault();if(!e.repeat)$('dx').onclick()}return}
 key[k]=1;if(k==='Tab'||k==='KeyN'){e.preventDefault();openBook()}if(k==='KeyM')openMap();if(k==='KeyF'&&!e.repeat)torch();if(k==='KeyE'&&!e.repeat){e.preventDefault();act(1)}if(/Arrow|Space/.test(k))e.preventDefault()});
addEventListener('keyup',e=>{key[e.code]=0;if(e.code==='KeyE')act(0)});addEventListener('blur',()=>{for(const k in key)key[k]=0;act(0)});
const cv=$('c');function look(dx,dy,k){me.yaw-=dx*k;me.pit=Math.max(-1.35,Math.min(1.35,me.pit-dy*k*(cfg.inv?-1:1)))}
function lock(){if(!useLock||!playing())return;try{const r=cv.requestPointerLock();r?.catch?.(()=>{})}catch{}}
document.addEventListener('pointerlockchange',()=>{locked=document.pointerLockElement===cv});
let drag=null,movedP=0;
cv.addEventListener('mousedown',e=>{if(touch||!playing())return;A.wake();if(locked){if(e.button===0)act(1);return}lock();drag=[e.clientX,e.clientY];movedP=0});
addEventListener('mouseup',()=>{drag=null;act(0)});
addEventListener('mousemove',e=>{if(!playing()||touch)return;if(locked)look(Math.max(-250,Math.min(250,e.movementX)),Math.max(-250,Math.min(250,e.movementY)),.0021*cfg.s);else if(drag){look(e.clientX-drag[0],e.clientY-drag[1],.004*cfg.s);drag=[e.clientX,e.clientY]}});
/* 손가락: 왼쪽은 이동, 오른쪽은 시점 */
let S1=null,S2=null;const stick=$('stick');
cv.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&!touch||!playing())return;A.wake();cv.setPointerCapture?.(e.pointerId);if(e.clientX<W*.42&&!S1){S1={id:e.pointerId,x:e.clientX,y:e.clientY,dx:0,dy:0};stick.hidden=false;stick.style.left=e.clientX-65+'px';stick.style.top=e.clientY-65+'px';stick.firstChild.style.transform=''}else if(!S2)S2={id:e.pointerId,x:e.clientX,y:e.clientY}});
cv.addEventListener('pointermove',e=>{if(S1?.id===e.pointerId){let x=e.clientX-S1.x,y=e.clientY-S1.y,d=Math.hypot(x,y),k=d>55?55/d:1;S1.dx=x*k/55;S1.dy=y*k/55;stick.firstChild.style.transform=`translate(${x*k}px,${y*k}px)`}else if(S2?.id===e.pointerId){look(e.clientX-S2.x,e.clientY-S2.y,.0052*cfg.s);S2.x=e.clientX;S2.y=e.clientY}});
const up=e=>{if(S1?.id===e.pointerId){S1=null;stick.hidden=true}if(S2?.id===e.pointerId)S2=null};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('contextmenu',e=>e.preventDefault());document.addEventListener('gesturestart',e=>e.preventDefault());
$('act').addEventListener('pointerdown',e=>{e.preventDefault();$('act').setPointerCapture?.(e.pointerId);act(1)});for(const k of['pointerup','pointercancel'])$('act').addEventListener(k,()=>act(0));$('act').onclick=e=>{if(e.detail===0&&e.isTrusted)act(1),act(0)};
function torch(){me.fl^=1;A.play('light');moved=true}
$('bBook').onclick=()=>openBook();$('bMap').onclick=()=>openMap();$('bFl').onclick=torch;$('bRad').onclick=()=>radio();$('bSet').onclick=()=>settings();
ui.onopen=()=>{document.exitPointerLock?.();for(const k in key)key[k]=0;act(0);S1=S2=null;stick.hidden=true;$('hud').style.visibility='hidden';$('names').style.visibility='hidden'};ui.onclose=()=>{$('hud').style.visibility='';$('names').style.visibility='';if(!touch&&mode==='play')lock()};
/* ---------- 살펴보기 ---------- */
const ALIAS={key_dark:'책상 서랍',filmcan:'필름통',vanity:'화장대 서랍',keybox:'번호 자물쇠가 달린 열쇠 보관함',safe:'금고',toolbox:'공구함',receipt:'옷걸이의 외투',coat:'의자에 걸린 작업복',niche:'벽의 움푹한 자리',glove:'바닥에 떨어진 장갑',casefile:'사건 기록',watch:'증거 상자 속 손목시계'};
let tgt=null,pushing=false,pushT=0;const e3=new T.Vector3,d3=new T.Vector3,p3=new T.Vector3;
function targets(){const L=[];for(const id in D.item){if(id==='shelf'&&(st.S.shelf>=1))continue;L.push({k:id==='shelf'?'shelf':'item',id,p:D.item[id].p,r:D.item[id].r})}for(const d of D.door){if(d.id==='tunnel'&&st.S.shelf<1)continue;const o=st.S.open[d.id];let x=d.p[0],z=d.p[2];if(o){const n=nodes['door:'+d.id],a=n.rotation.y;if(d.ax==='x'){x+=Math.cos(a)*d.w*.6;z-=Math.sin(a)*d.w*.6}else{x+=Math.sin(a)*d.w*.6;z+=Math.cos(a)*d.w*.6}}else if(d.ax==='x')x+=d.w/2;else z+=d.w/2;L.push({k:'door',id:d.id,p:[x,d.p[1]+1.1,z],r:.45,door:1})}return L}
function aim(){e3.copy(cam.position);cam.getWorldDirection(d3);let b=null,bs=1;for(const t of targets()){p3.fromArray(t.p).sub(e3);const l=p3.length();if(p3.y>1.7||p3.y<-1.95||l>(t.door?2.3:2.6))continue;const a=Math.acos(Math.max(-1,Math.min(1,p3.dot(d3)/l))),lim=Math.atan2(t.r*1.05,l)+(touch?.11:.05);if(a>lim)continue;const s=a/lim+(t.door?.25:0)+l*.04;if(s>=bs+(t.door?.25:.12))continue;if(b&&s>=b.s)continue;const q={x:t.p[0],y:t.p[1],z:t.p[2]};if(t.door?blockedDoor(e3,q,t.id):blocked(e3,q))continue;b={...t,s}}
 const same=b&&tgt&&b.id===tgt.id&&b.k===tgt.k;tgt=b;const x=$('act');$('dot').classList.toggle('on',!!b);if(!b){x.hidden=true;return}const lb=label(b);if(!same||x.dataset.l!==lb){x.dataset.l=lb;x.innerHTML=(touch?'':'<kbd>E</kbd>')+esc(lb)}x.hidden=false}
const blockedDoor=(a,q,id)=>{const o=st.S.open[id];st.S.open[id]=1;const r=blocked(a,q);if(o===undefined)delete st.S.open[id];else st.S.open[id]=o;return r};
const shut=i=>i==='gate'?!('tunnel'in st.S.open):LOCK[i]&&!st.S.keys[i];
function label(t){if(t.k==='shelf')return'꾹 눌러 철제 선반 밀기';if(t.k==='door')return st.S.open[t.id]?`${DOORN[t.id]} 문 닫기`:shut(t.id)?`${DOORN[t.id]} (잠김)`:`${DOORN[t.id]} 문 열기`;return st.S.found[t.id]?DOC[t.id].t:ALIAS[t.id]||DOC[t.id].t}
function act(on){if(!on){pushing=false;return}if(!playing()||!tgt)return;A.wake();const t=tgt;if(t.k==='shelf'){pushing=true;return}
 if(t.k==='door'){if(!st.S.open[t.id]&&shut(t.id)){A.play('locked');toast(t.id==='gate'?'통로 쪽에서 빗장을 질러 놓았다. 여기서는 열 수 없다.':`${DOORN[t.id]} 문이 잠겨 있다.`);return}if(LOCK[t.id]&&!(t.id in st.S.open))A.play('unlock');send(['door',t.id,st.S.open[t.id]?0:1]);return}
 if(t.id==='keybox'&&!st.S.found.keybox)return openCode('keybox','열쇠 보관함','<p>네 자리 번호 자물쇠가 달려 있다. 뚜껑에 쪽지가 붙어 있다.</p><p class="q">번호: 천문대 문 연 해. 배</p>');
 if(t.id==='safe'&&!st.S.found.safe)return openCode('safe','서재 금고','네 자리 번호를 맞추는 금고다. 문틈에 관장의 글씨로 ‘월일’이라고 적혀 있다.');
 openDoc(t.id);if(!st.S.found[t.id])send(['find',t.id])}
/* ---------- 문과 선반 ---------- */
const SW={kitchen:-1,office:-1,radio:1,boiler:1,back:1,front:1,moon:1,dark:1,kang:1,bed:-1,study:-1,son:-1,stair:-1,roof:-1,tunnel:1,dome:1,gate:-1};
function doors(dt,snap){for(const d of D.door){const n=nodes['door:'+d.id],t=st.S.open[d.id]?SW[d.id]*1.72:0;n.rotation.y=snap?t:n.rotation.y+(t-n.rotation.y)*(1-Math.exp(-dt*5))}const s=nodes.shelf,t=20.95-st.S.shelf*1.72;s.position.x=snap?t:s.position.x+(t-s.position.x)*(1-Math.exp(-dt*8))}
/* ---------- 상태 받기 ---------- */
function setState(S,q){const f=S.t<4&&!Object.keys(S.found).length;st.S=Object.assign(fresh(),S);seq=q;st.on=true;ui.seen=new Set(store.get(seenKey())||[]);badge();if(mode!=='play')enter(f);else if(st.S.res&&ui.open!=='end')openEnd();refresh('all')}
const seenKey=()=>`hb-seen-${host?.kind||''}${lob?.code||''}-${st.group}`;
let logN=0;
function onOp([,o,who,live,t,q]){if(q!==seq+1){if(q>seq)tell(['full']);return}seq=q;st.S.t=t;const had=st.S.log.length?st.S.log[st.S.log.length-1]:null,res=!!st.S.res;apply(st.S,o,who,live);const l=st.S.log[st.S.log.length-1],mine=who[0]===st.me?.[0];
 if(l&&l!==had){const [,n,k,x]=l;if(k==='f'){if(mine){ui.seen.add(x);A.play('find')}else{toast(`${n}: ${DOC[x].r}에서 ‘${DOC[x].t}’`);A.play('note')}const ks=[].concat(DOC[x].key||[]);if(ks.length)toast(`열쇠를 얻었습니다: ${ks.map(k=>DOORN[k]).join(', ')}`,1);if(x==='protractor')toast('이제 별 사진에 각도기를 댈 수 있습니다.',1)}
  if(k==='d'){toast(`${n}: ${DOORN[x]} 문을 열었다.`);if(x==='tunnel')toast('문을 열자 지하에서 찬 공기가 쏟아져 나온다.',1,8000)}if(k==='s'){A.play('thud');toast('선반이 밀려나고 뒤에 숨은 문이 드러났다.',1)}if(k==='h'){A.play('radio');toast('본부: '+st.S.hint,1,16000)}if(k==='g'&&!st.S.res){A.play('bad');toast(`보고서에서 ${x}칸이 맞았습니다. 남은 기회 ${3-st.S.tries}번.`,1,12000)}if(k==='r'&&mine)A.play('pencil')}
 if(o[0]==='door'){const d=D.door.find(d=>d.id===o[1]);if(Math.hypot(d.p[0]-me.x,d.p[2]-me.z)<11)A.play('door')}if(o[0]==='push'&&Math.hypot(20.9-me.x,.8-me.z)<9&&performance.now()-pushT>240){pushT=performance.now();A.play('scrape')}
 refresh({find:'find',code:'find',rep:'rep',ok:'rep',submit:'rep',cell:'cell',memo:'memo',memox:'memo'}[o[0]]);badge();store.set(seenKey(),[...ui.seen]);if(st.S.res&&!res)setTimeout(openEnd,500);if(o[0]==='submit'&&ui.open==='book'&&!st.S.res)close()}
function lobby(L){lob=L;const mine=L.m.find(p=>p[0]===st.me?.[0]);if(mine){st.me=[mine[0],mine[1]];if(st.group!==mine[2]){st.group=mine[2];if(mode==='play'&&L.on){mode='wait';clearMates()}}}
 const ok=new Set;for(const [i,n,g,on] of L.m)if(on&&g===st.group&&g&&i!==st.me?.[0]){ok.add(i);if(mode==='play'&&!mates.has(i)){mates.set(i,new Mate(scene,i,n));if(entered)toast(`${n} 수사관이 들어왔습니다.`)}}for(const [i,m] of mates)if(!ok.has(i)){toast(`${m.nm.textContent} 수사관의 연결이 끊겼습니다.`);m.gone();mates.delete(i)}
 $('hold').hidden=!(L.h&&mode==='play');if(L.h)document.exitPointerLock?.();if(mode==='lobby'||mode==='wait')drawLobby();teamList();refresh('rep');if(ui.open==='end'&&L.tr&&!ui.tr){ui.tr=1;openEnd()}ui.tr=L.tr}
const clearMates=()=>{for(const m of mates.values())m.gone();mates.clear()};
ui.truth=()=>!lob?.c||!!lob?.tr;st.live=()=>lob?lob.m.filter(p=>p[3]&&p[2]===st.group).map(p=>p[0]):[];
ui.pos=()=>[me.x,me.y,me.z,me.yaw,st.me?.[0]||1,st.me?.[1]||''];ui.mates=()=>[...mates.values()].filter(m=>m.t).map(m=>[m.p.x,m.p.y,m.p.z,m.yaw,m.id,m.nm.textContent]);
function rx(m){const k=m[0];if(k==='hi'){st.me=[m[1].i,''];lobby(m[1])}else if(k==='lb')lobby(m[1]);else if(k==='S'){st.group=m[3];setState(m[1],m[2]);if(lob)lobby(lob)}else if(k==='o')onOp(m);else if(k==='ps'){for(const [i,...p] of m[1])mates.get(i)?.net(p)}else if(k==='no')toast(m[1],1);else if(k==='home'){close();clearMates();mode='lobby';$('hud').hidden=true;st.S=fresh();document.exitPointerLock?.();drawLobby()}else if(k==='kick')quit('방에서 나왔습니다. 다시 들어오려면 번호를 넣으세요.')}
let tell=()=>{};setSend(o=>tell(['o',o]));
/* ---------- 들어가기 ---------- */
const sid=(()=>{let s=TEST&&Q.get('sid')||store.get('hb-sid');if(!s){s=Math.random().toString(36).slice(2,12);store.set('hb-sid',s)}return s})();
const name=()=>{const v=$('name').value.trim();store.set('hb-name',v);return v};const err=t=>$('err').textContent=t||'';
function busy(b){for(const x of document.querySelectorAll('#ent button'))x.disabled=b}
async function join(code){if(!/^\d{4}$/.test(code))return err('방 번호 네 자리를 넣어 주세요.');if(!name())return err('별명을 먼저 적어 주세요.');err();busy(1);$('load').hidden=false;$('load').textContent='방을 찾는 중입니다.';A.wake();try{await link(code);store.set('hb-join',{code,ts:Date.now()});const u=new URL(location.href);u.searchParams.set('r',code);history.replaceState(0,'',u)}catch(e){err(e.message)}busy(0);$('load').hidden=true}
async function link(code){const n=new Net;n.on={msg:(_,m)=>rx(m),lost:()=>relink(code),join(){},leave(){},note(){}};const m=await n.join(code,{sid,n:$('name').value.trim()});net=n;tell=x=>net?.tell(x);if(mode==='title'){mode='lobby';$('title').hidden=true}rx(m)}
let rl=0;async function relink(code){if(rl)return;rl=1;net=null;tell=()=>{};$('lost').hidden=false;document.exitPointerLock?.();while(rl){try{await link(code);break}catch{await new Promise(r=>setTimeout(r,2000))}}rl=0;$('lost').hidden=true}
$('lx').onclick=()=>location.reload();
function quit(t){mode='title';close();net?.close();net=null;clearMates();$('lobby').hidden=true;$('hud').hidden=true;$('title').hidden=false;err(t)}
async function hostGame(kind,resume){if(kind!=='class'&&!name())return err('별명을 먼저 적어 주세요.');err();busy(1);A.wake();$('load').hidden=false;$('load').textContent=kind==='solo'?'':'방을 여는 중입니다.';host=new Host(kind);const s=resume&&Host.saved(kind);if(s)host.load(s);try{await host.start()}catch(e){clearInterval(host.tick);host=null;busy(0);$('load').hidden=true;return err(e.message)}busy(0);$('load').hidden=true;$('title').hidden=true;
 if(kind==='class'){mode='watch';$('names').style.visibility='';teacher.start();return}mode='lobby';let p=null;tell=m=>p&&host.req(p,JSON.parse(JSON.stringify(m)));p=host.enter(sid,{n:$('name').value.trim()},null,rx)}
$('join').onclick=()=>join($('code').value.trim());$('code').onkeydown=e=>{if(e.key==='Enter')$('join').click()};$('name').onkeydown=e=>{if(e.key==='Enter')($('code').value?$('join'):$('solo')).focus()};
const again=(k,t)=>{const s=Host.saved(k);if(!s)return hostGame(k);err();const e=$('err');e.textContent=t+' ';const a=document.createElement('button'),b=document.createElement('button');a.textContent='이어서 하기';b.textContent='처음부터';a.className='main';a.onclick=()=>hostGame(k,1);b.onclick=()=>{store.del('hb-host-'+k);hostGame(k)};e.append(a,' ',b)};
$('solo').onclick=()=>again('solo','하던 수사가 있습니다.');$('make').onclick=()=>again('team','하던 수사가 있습니다.');$('tmake').onclick=()=>again('class','지난 수업 방이 남아 있습니다.');
function drawLobby(){const L=lob;$('hud').hidden=true;$('lobby').hidden=false;$('lc').textContent=L.code||'';const g=st.group;$('ls').textContent=L.on?(g?'모둠에 들어가는 중입니다.':'이미 시작했습니다. 들어갈 모둠을 고르세요.'):g?`${g}모둠입니다. 선생님이 시작하면 함께 들어갑니다.`:'함께 수사할 모둠을 고르세요.';const b=$('lg');b.replaceChildren();for(let i=1;i<=L.N;i++){const x=document.createElement('button'),M=L.m.filter(p=>p[2]===i);x.className=i===g?'on':'';x.innerHTML=`<b>${i}모둠 <small>${M.length}/${MAXP}</small></b>${M.map(p=>esc(p[1])).join('<br>')}`;x.disabled=M.length>=MAXP&&i!==g;x.onclick=()=>tell(['g',i]);b.append(x)}}
function enter(first){mode='play';$('lobby').hidden=true;$('title').hidden=true;$('hud').hidden=false;$('fade').classList.add('on');const k=(st.me?.[0]||1)%6,sv=(()=>{try{return JSON.parse(sessionStorage.getItem('hb-pos'))}catch{return null}})();if(first){Object.assign(me,{x:9.6+k*.6,y:-.15,z:19.6+k%2*.7,yaw:0,pit:.04})}else if(sv&&sv.c===(lob?.code||'solo')&&sv.g===st.group)Object.assign(me,sv.m);else Object.assign(me,{x:10+k*.5,y:0,z:10.8,yaw:0,pit:0});doors(0,1);entered=false;for(const m of mates.values())m.t=null;setTimeout(()=>{$('fade').classList.remove('on');entered=true;moved=true},700);teamList();badge();if(st.S.res)openEnd();else if(first){toast('1998년 2월 26일 밤, 이곳에서 관장이 숨졌다. 십오 년째 잠겨 있던 문이 오늘 열린다.',1,9000);setTimeout(()=>toast(touch?'왼쪽을 밀어 걷고, 오른쪽을 끌어 둘러보세요.':'WASD로 걷고 마우스로 둘러보세요. E로 살펴봅니다.',0,12000),2500)}$('clk').hidden=touch}
function radio(){if(st.S.res)return openEnd();if(st.S.hint&&st.S.t-st.S.ht<120){toast('본부: '+st.S.hint,1,14000);return}back2('본부에 무전을 보낼까요?','지금 막힌 곳에 대한 실마리를 하나 받습니다. 무전 횟수는 결과에 남습니다. 두 분에 한 번 쓸 수 있습니다.','실마리 받기',()=>send(['hint']))}
function back2(t,x,b,f){const n=document.createElement('div');n.className='doc obj';n.innerHTML=`<h2>${t}</h2><p>${x}</p>`;const q=document.createElement('button');q.textContent=b;q.onclick=()=>{close();f()};n.append(q);ui.open='ask';$('db').replaceChildren(n);$('dlg').hidden=false;ui.onopen()}
function settings(){const n=document.createElement('div');n.className='book';n.innerHTML=`<h2 style="margin:0;font:700 21px var(--ser)">설정</h2><div class="set"><label for="s1">소리</label><input id="s1" type="range" min="0" max="1" step=".05"><label for="s2">시점 빠르기</label><input id="s2" type="range" min=".3" max="2.5" step=".1"><label for="s3">손전등 밝기</label><input id="s3" type="range" min=".5" max="1.8" step=".1"><label for="s4">위아래 뒤집기</label><input id="s4" type="checkbox" style="width:24px"><label for="s5">화질</label><select id="s5"><option value="auto">자동</option><option value="high">높음</option><option value="low">낮음</option></select></div><p class="s" id="s6"></p><div class="row" style="margin-top:1rem"><button id="s7">길이 막혔을 때 라운지로</button><button id="s8">처음 화면으로</button></div>`;ui.open='set';$('db').replaceChildren(n);$('dlg').hidden=false;ui.onopen();
 $('s1').value=A.vol;$('s1').oninput=e=>{A.wake();A.setVol(+e.target.value)};$('s2').value=cfg.s;$('s2').oninput=e=>{cfg.s=+e.target.value;saveCfg()};$('s3').value=cfg.b;$('s3').oninput=e=>{cfg.b=+e.target.value;saveCfg()};$('s4').checked=!!cfg.inv;$('s4').onchange=e=>{cfg.inv=e.target.checked?1:0;saveCfg()};$('s5').value=cfg.q;$('s5').onchange=e=>{cfg.q=e.target.value;saveCfg();$('s6').textContent='새로고침하면 바뀝니다. 수사는 이어집니다.'};$('s7').onclick=()=>{Object.assign(me,{x:11,y:0,z:10.6,yaw:0,pit:0});close()};$('s8').onclick=()=>location.reload();if(host&&host.kind!=='solo')$('s6').textContent=`방 번호 ${host.code}. 이 창을 닫으면 방이 멈춥니다. 다시 열면 이어집니다.`}
function teamList(){if(mode!=='play')return;const b=$('team');b.replaceChildren();if(lob?.code&&!lob.c){const d=document.createElement('div');d.textContent=`방 번호 ${lob.code}`;b.append(d)}for(const m of mates.values()){const d=document.createElement('div'),i=document.createElement('i');i.style.background=m.c;const r=m.t?roomAt(m.t[0],m.t[1],m.t[2]).n:'';d.append(i,`${m.nm.textContent}  ${r}`);b.append(d)}}
/* ---------- 매 장면 ---------- */
let last=performance.now(),sent=0,moved=true,ls='',aimT=0,teamT=0,stepD=0,slow=0,fps=60;
function frame(n){requestAnimationFrame(frame);const dt=Math.min(.05,(n-last)/1000);last=n;if(!D||!D.ready)return;
 if(mode==='play'){play(n,dt)}else if(mode==='watch')teacher.frame(n,dt);else{const t=n/1000;cam.position.set(4.5+Math.sin(t*.05)*1.2,3.0,-5.2);cam.rotation.set(.05,-.40+Math.sin(t*.04)*.05,0);flash.intensity=0;fill.intensity=0}
 cull(cam.position);if(!(TEST&&window.NR))rd.render(scene,cam);
 if(!document.hidden&&dt<.05||dt>=.05){fps+=(1/Math.max(dt,.001)-fps)*.03;if(n-slow>4000){slow=n;if(fps<27&&pr>.62&&!TEST){pr=Math.max(.6,pr*.82);size()}}}}
function play(n,dt){let f=0,s=0;if(playing()){f=(key.KeyW||key.ArrowUp?1:0)-(key.KeyS||key.ArrowDown?1:0);s=(key.KeyD||key.ArrowRight?1:0)-(key.KeyA||key.ArrowLeft?1:0);if(S1){f=-S1.dy;s=S1.dx}}
 let l=Math.hypot(f,s);const run=(key.ShiftLeft||key.ShiftRight||l>1.01&&S1||S1&&l>.93);if(l>1){f/=l;s/=l;l=1}const v=(run?4.3:2.6)*Math.min(1,l*1.15),sy=Math.sin(me.yaw),cy=Math.cos(me.yaw),ox=me.x,oz=me.z;if(l>.05&&!pushing){const k=Math.max(1,Math.ceil(v*dt/.12));for(let i=0;i<k;i++){me.x+=(-sy*f+cy*s)*v*dt/k/Math.max(l,.001)*l;me.z+=(-cy*f-sy*s)*v*dt/k/Math.max(l,.001)*l;hitFix(me,me.y)}}else hitFix(me,me.y);
 const g=ground(me.x,me.z,me.y);if(g<-50){me.x=ox;me.z=oz}else if(me.y>g+.02){me.vy-=14*dt;me.y=Math.max(g,me.y+Math.max(me.vy,me.y-g<.3?-3:me.vy)*dt)}else{me.y+=(g-me.y)*(1-Math.exp(-dt*16));me.vy=0}
 const mv=Math.hypot(me.x-ox,me.z-oz);me.bob+=mv*4.4;stepD+=mv;const rm=roomAt(me.x,me.y,me.z);if(stepD>.78){stepD=0;A.play('step',rm.s,run?1.15:.8)}
 if(rm.id!==room||$('rm').textContent!==rm.n){room=rm.id;$('rm').textContent=rm.n;A.place(rm.id)}
 cam.position.set(me.x,me.y+1.6+Math.sin(me.bob)*.018*Math.min(1,mv/dt/2),me.z);cam.rotation.set(me.pit,me.yaw,0);const day=rm.id==='out'||rm.id==='roof';flash.intensity=me.fl?(day?0:11*cfg.b):0;fill.intensity=day?0:rm.id==='tunnel'||rm.id==='dark'?.9:.35;
 if(pushing&&tgt?.k==='shelf'&&n-(play.p||0)>160){play.p=n;send(['push',.042])}doors(dt);st.S.res||(st.S.t+=lob?.h?0:dt);
 if(n-aimT>70){aimT=n;if(playing())aim()}if(n-teamT>1000){teamT=n;teamList();if(ui.open==='map')map();try{sessionStorage.setItem('hb-pos',JSON.stringify({c:lob?.code||'solo',g:st.group,m:{x:me.x,y:me.y,z:me.z,yaw:me.yaw,pit:me.pit}}))}catch{}}
 for(const m of mates.values()){m.step(dt,cam,W,H,p=>!blocked(cam.position,{x:p.x,y:p.y+1.5,z:p.z}));if(m.v>.6&&n-(m.st||0)>430){m.st=n;const d=Math.hypot(m.p.x-me.x,m.p.z-me.z);if(d<9){const a=Math.atan2(m.p.x-me.x,-(m.p.z-me.z))+me.yaw;A.play('step',roomAt(m.p.x,m.p.y,m.p.z).s,.7*(1-d/9),Math.sin(a)*.8)}}}
 if(n-sent>160){const a=[+me.x.toFixed(2),+me.y.toFixed(2),+me.z.toFixed(2),+me.yaw.toFixed(2),+me.pit.toFixed(2),me.fl&&!day?1:0],k=a.join();if(k!==ls||moved||n-sent>2500){if(mates.size||lob?.c){ls=k;tell(['p',a])}sent=n;moved=false}}$('clk').hidden=touch||locked||!!ui.open||!entered}
/* ---------- 시작 ---------- */
$('how').innerHTML=(touch?[['화면 왼쪽','밀면 걷기, 끝까지 밀면 달리기'],['화면 오른쪽','끌면 둘러보기'],['가운데 단추','살펴보기, 문 열기'],['위쪽 단추','수첩, 지도, 무전, 손전등']]:[['W A S D','걷기 (Shift 달리기)'],['마우스','둘러보기'],['E 또는 클릭','살펴보기, 문 열기'],['Tab 또는 N','수첩'],['M','지도'],['F','손전등'],['Esc','창 닫기, 마우스 풀기']]).map(([a,b])=>`<b>${a}</b><span>${b}</span>`).join('');
$('name').value=store.get('hb-name')||'';if(Q.get('r'))$('code').value=Q.get('r').slice(0,4);
import {teacher} from './teacher.js';teacher.bind({get host(){return host},me,cam,flash,fill,doors,scene,roomAt,colorOf,size:()=>[W,H],blocked,setMode:m=>mode=m,Mate,touch});
load(low,p=>$('load').textContent=`현장을 준비하는 중입니다. ${Math.round(p*100)}%`).then(()=>{solids();ui.D=D;D.ready=1;$('ent').hidden=false;$('load').hidden=true;const j=store.get('hb-join');if(j&&Date.now()-j.ts<108e5&&!Q.get('r')){$('back').hidden=false;$('back').textContent=`${j.code}번 방으로 돌아가기`;$('back').onclick=()=>join(j.code)}if(TEST)window.G={me,st,ui,get tgt(){return tgt},get lob(){return lob},get host(){return host},get net(){return net},mates,D,nodes,send:o=>send(o),act,aim,key,blocked,ground,hitFix,openDoc,openBook,openMap,openEnd,close,cam,rd,scene,get mode(){return mode},join,relayVia:()=>net?.via}}).catch(e=>$('load').textContent='현장을 불러오지 못했습니다. 새로고침해 주세요. '+e.message);
requestAnimationFrame(frame);
