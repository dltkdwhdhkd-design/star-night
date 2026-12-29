// 읽기 창, 수첩, 보고서, 지도, 결과 화면
import {DOC,PEOPLE,REP,TOTAL,TRUTH,SCI} from './content.js';
import {st,send} from './state.js';
import {draw} from './views.js';
import {play} from './audio.js';
import {colorOf} from './people.js';
export const $=i=>document.getElementById(i);
export const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
export const clock=s=>`${s/60|0}분 ${String((s|0)%60).padStart(2,'0')}초`;
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
export const ui={open:'',onclose(){},onopen(){},seen:new Set,truth:()=>true,D:null,pos:()=>null};
let tab='ev';
function show(kind,node){const was=ui.open;ui.open=kind;$('db').replaceChildren(node);$('dlg').hidden=false;$('dp').scrollTop=0;if(!was)ui.onopen();return node}
export function close(){if(!ui.open)return;ui.open='';$('dlg').hidden=true;$('db').replaceChildren();ui.onclose()}
$('dx').onclick=()=>{if(back){const b=back;back=null;b();return}close()};$('dlg').onpointerdown=e=>{if(e.target.id==='dlg')$('dx').onclick()};
let back=null;
export function toast(t,big,ms=5200){const d=el('div',big?'big':'',t),b=$('toast');b.append(d);while(b.children.length>5)b.firstChild.remove();setTimeout(()=>d.remove(),ms)}
/* 읽을거리 하나 */
export function openDoc(id,from){const d=DOC[id];if(!d)return;back=from||null;ui.seen.add(id);badge();const n=el('article','doc '+d.k),bd=el('div','bd');n.append(el('h2','',d.t),el('p','from',d.r));n.dataset.id=id;
 const fig=()=>{if(!d.v)return;let f=n.querySelector('.fig');if(!f){f=el('div','fig');n.append(f)}f.replaceChildren();draw(d.v,f,fig)};
 if(d.pages){const pg=el('div','pg'),go=i=>{bd.innerHTML=`<h3>${d.pages[i][0]}</h3>`+d.pages[i][1];[...pg.children].forEach((b,j)=>b.classList.toggle('on',i===j));$('dp').scrollTop=0};d.pages.forEach((p,i)=>{const b=el('button','',p[0]);b.onclick=()=>{go(i);play('paper')};pg.append(b)});n.append(pg,bd);go(0)}
 else{fig();bd.innerHTML=d.h;n.append(bd)}
 play('paper');show('doc',n);if(d.v==='radio')n.querySelector('.scr').scrollLeft=0}
/* 번호 자물쇠 */
export function openCode(id,title,hint){back=null;const n=el('div','doc obj');n.append(el('h2','',title));if(hint)n.append(Object.assign(el('p'),{innerHTML:hint}));const r=el('div','num'),I=[];for(let i=0;i<4;i++){const x=el('input');x.inputMode='numeric';x.maxLength=1;x.setAttribute('aria-label',`${i+1}번째 숫자`);x.oninput=()=>{x.value=x.value.replace(/\D/g,'').slice(-1);if(x.value)I[i+1]?.focus()};x.onkeydown=e=>{e.stopPropagation();if(e.key==='Backspace'&&!x.value)I[i-1]?.focus();if(e.key==='Enter')ok.click();if(e.key==='Escape')close()};I.push(x);r.append(x)}const ok=el('button','main','돌려 보기'),m=el('p','s');m.setAttribute('role','status');
 ok.onclick=()=>{const v=I.map(x=>x.value).join('');if(v.length<4){m.textContent='네 자리를 모두 넣으세요.';return}send(['code',id,v]);m.textContent='';setTimeout(()=>{if(ui.open!=='code')return;if(st.S.found[id]){play('unlock');openDoc(id)}else{play('locked');m.textContent=`${v}. 열리지 않는다.`;I.forEach(x=>x.value='');I[0].focus()}},420)};
 n.append(r,ok,m);show('code',n);if(!matchMedia('(pointer:coarse)').matches)I[0].focus()}
/* 수첩 */
export function badge(){const n=Object.keys(st.S.found).filter(k=>!ui.seen.has(k)).length,b=$('nb');b.hidden=!n;b.textContent=n}
export function openBook(t){if(t)tab=t;back=null;const n=el('div','book'),ts=el('div','tabs');for(const [k,x] of [['ev','증거'],['grid','알리바이 표'],['memo','메모'],['rep','수사 보고서']]){const b=el('button',k===tab?'on':'',x);b.onclick=()=>openBook(k);ts.append(b)}const bd=el('div');bd.id='bk';n.append(ts,bd);show('book',n);fill()}
export function refresh(kind){if(ui.open==='book'){if(kind==='rep'&&tab==='rep'||kind==='cell'&&tab==='grid'||kind==='memo'&&tab==='memo'||kind==='find'&&tab==='ev'||kind==='all')fill()}if(ui.open==='map')map()}
function fill(){const b=$('bk');if(!b)return;const a=document.activeElement,keep=a&&b.contains(a)&&a.dataset.k,val=keep&&a.tagName==='INPUT'?a.value:null;b.replaceChildren();({ev:evTab,grid:gridTab,memo:memoTab,rep:repTab})[tab](b);if(keep){const x=b.querySelector(`[data-k="${keep}"]`);if(x){if(val!=null)x.value=val;x.focus({preventScroll:true})}}}
function evTab(b){const S=st.S,ks=Object.keys(DOC).filter(k=>S.found[k]);if(!ks.length){b.append(el('p','s','아직 찾은 증거가 없습니다. 모둠이 살펴본 것은 모두 여기에 모입니다.'));return}const g=el('div','ev');let r='';for(const k of ks){if(DOC[k].r!==r){r=DOC[k].r;g.append(el('h3','',r))}const x=el('button',ui.seen.has(k)?'':'new',DOC[k].t);x.append(el('small','',`${S.found[k][0]}${ui.seen.has(k)?'':' · 안 읽음'}`));x.onclick=()=>openDoc(k,()=>openBook('ev'));g.append(x)}b.append(g)}
function gridTab(b){b.append(el('p','s','칸을 누르면 색이 바뀝니다. 파랑은 그곳에 있었음이 확인된 때, 빨강은 거짓말이 드러난 때, 노랑은 더 알아볼 때로 쓰세요. 모둠이 함께 씁니다.'));const w=el('div','scr'),t=el('table','grid'),h=el('tr');h.append(el('th','','밤'));const T=[];for(let m=1260;m<=1390;m+=10)T.push(m);for(const m of T)h.append(el('th','',`${(m/60|0)-12}:${String(m%60).padStart(2,'0')}`));t.append(h);for(const [k,n] of PEOPLE){const r=el('tr');r.append(el('th','',n));for(const m of T){const d=el('td'),v=st.S.cell[k+':'+m]||0,x=el('button',v?'a'+v:'');x.dataset.k=k+m;x.setAttribute('aria-label',`${n} ${m/60-12|0}시 ${m%60}분: ${['빈칸','확인됨','거짓말','더 알아보기'][v]}`);x.onclick=()=>send(['cell',k,m,((st.S.cell[k+':'+m]||0)+1)%4]);d.append(x);r.append(d)}t.append(r)}w.append(t);b.append(w)}
function memoTab(b){const r=el('div','row'),i=el('input'),x=el('button','main','적기');i.maxLength=80;i.dataset.k='memo';i.placeholder='모둠이 함께 볼 메모';i.style.flex='1';const go=()=>{if(i.value.trim())send(['memo',i.value]);i.value='';i.focus()};i.onkeydown=e=>{e.stopPropagation();if(e.key==='Enter'&&!e.isComposing)go();if(e.key==='Escape')close()};x.onclick=go;r.append(i,x);b.append(r);st.S.memo.forEach(([n,t],k)=>{const d=el('div','memo');d.append(el('b','',n),el('span','',t));const q=el('button','','지우기');q.onclick=()=>send(['memox',k,t]);d.append(q);b.append(d)});if(!st.S.memo.length)b.append(el('p','s','시각이나 앞뒤가 안 맞는 말을 적어 두면 보고서를 쓸 때 도움이 됩니다.'))}
const opt=(s,v,t)=>{const o=el('option','',t);o.value=v;s.append(o)};
function repTab(b){const S=st.S,w=el('div','rep');b.append(el('p','s','모둠이 함께 씁니다. 모두 동의하면 낼 수 있고, 기회는 세 번입니다. 낼 때마다 열두 칸 가운데 몇 칸이 맞았는지만 알려 줍니다.'));if(S.last!=null&&!S.res)b.append(el('p','',`지난번 보고서는 ${S.last}칸이 맞았습니다. 남은 기회 ${3-S.tries}번.`));
 REP.forEach((q,i)=>{const d=el('div'),l=el('label','',`${i+1}. ${q.q}`),v=S.rep[q.id];d.append(l);const set=x=>send(['rep',q.id,x]);
  if(q.ty==='time'){const r=el('div','row'),h=el('select'),m=el('select');h.dataset.k=q.id+'h';m.dataset.k=q.id+'m';opt(h,'','시');for(let k=19;k<24;k++)opt(h,k,`${k<21?'저녁':'밤'} ${k-12}시`);opt(m,'','분');for(let k=0;k<60;k++)opt(m,k,String(k).padStart(2,'0')+'분');const p=part[q.id]||{};if(v>=0){h.value=v/60|0;m.value=v%60}else{h.value=p.h??'';m.value=p.m??''}h.onchange=m.onchange=()=>{part[q.id]={h:h.value,m:m.value};if(h.value!==''&&m.value!=='')set(+h.value*60+ +m.value)};h.setAttribute('aria-label',q.q+' 시');m.setAttribute('aria-label',q.q+' 분');r.append(h,m);d.append(r)}
  else if(q.ty==='ev'){const r=el('div','row');for(let k=0;k<q.n;k++){const s=el('select');s.dataset.k=q.id+k;opt(s,'','증거 고르기');let gr='',og=s;for(const id in DOC)if(S.found[id]){if(DOC[id].r!==gr){gr=DOC[id].r;og=el('optgroup');og.label=gr;s.append(og)}opt(og,id,DOC[id].t)}s.value=v?.[k]||'';s.setAttribute('aria-label',q.q);s.onchange=()=>{const a=[...(st.S.rep[q.id]||[])];a[k]=s.value;for(let j=0;j<q.n;j++)a[j]=a[j]||'';set(a)};r.append(s)}d.append(r)}
  else{const s=el('select');s.dataset.k=q.id;opt(s,'','고르기');if(q.ty==='who'){for(const [k,n,r] of PEOPLE)opt(s,k,`${n} (${r})`);opt(s,'none','범인은 없다. 사고였다')}else q.o.forEach((o,k)=>opt(s,k,o));s.value=v??'';s.setAttribute('aria-label',q.q);s.onchange=()=>set(s.value===''?undefined:q.ty==='who'?s.value:+s.value);d.append(s)}
  if(S.res)d.append(el('p',S.res.by[q.id]?'o':'x',S.res.by[q.id]?'맞았습니다':'맞지 않습니다'));w.append(d)});
 b.append(w);if(S.res)return;const live=st.live(),me=st.me?.[0],n=live.filter(i=>S.ok[i]).length,r=el('div','row'),a=el('button',S.ok[me]?'':'main',S.ok[me]?'동의 취소':'이대로 내는 데 동의'),x=el('button','main',`제출 (${n}/${live.length} 동의)`);a.dataset.k='ok';x.dataset.k='sub';a.onclick=()=>send(['ok',S.ok[me]?0:1]);x.disabled=n<live.length;x.onclick=()=>send(['submit']);r.style.marginTop='1rem';r.append(a,x);b.append(r)}
const part={};
/* 지도 */
export function openMap(){back=null;const n=el('div','book'),c=el('canvas','mapc');n.append(el('h2','','지도'),c);n.firstChild.style.cssText='margin:0 0 .6rem;font:700 21px var(--ser)';show('map',n);map()}
export function map(){const c=$('db').querySelector('canvas');if(!c)return;const P=ui.pos(),D=ui.D,all=[P,...ui.mates()].filter(Boolean),lv=y=>y<-1.2?0:y<2.2?1:y<5.6?2:3,cur=lv(P[1]),s=15.4,F=[['1층과 마당',1,-6,-28,30,22],['2층',2,-1,-2.6,25,13],['옥상',3,-1,-2.6,25,13]],W=1070,H=786;c.width=W;c.height=H;const g=c.getContext('2d');g.fillStyle='#171a21';g.fillRect(0,0,W,H);
 const pan=(f,ox,oy,k)=>{const [t,l,x0,z0,x1,z1]=f,X=x=>ox+(x-x0)*k,Z=z=>oy+(z-z0)*k;g.fillStyle=l===1?'#262b34':'#1f242c';g.fillRect(ox,oy,(x1-x0)*k,(z1-z0)*k);if(l===3){g.fillStyle='#39404b';g.fillRect(X(0),Z(0),24*k,12*k)}
  for(const r of D.room){if(['out','stair','roof'].includes(r.id)&&r.id!=='stair')continue;const rl=r.id==='tunnel'?1:lv(r.y);if(rl!==l)continue;if(r.id==='tunnel'){if(st.S.shelf<1)continue;g.strokeStyle='#8f8a78';g.setLineDash([5,5]);g.strokeRect(X(r.r[0]),Z(r.r[1]),(r.r[2]-r.r[0])*k,(r.r[3]-r.r[1])*k);g.setLineDash([]);continue}
   g.fillStyle='#454d5a';g.strokeStyle='#8b93a1';g.lineWidth=1.5;if(r.id==='dome'){g.beginPath();g.arc(X(12),Z(-21),4.8*k,0,7);g.fill();g.stroke()}else{g.fillRect(X(r.r[0]),Z(r.r[1]),(r.r[2]-r.r[0])*k,(r.r[3]-r.r[1])*k);g.strokeRect(X(r.r[0]),Z(r.r[1]),(r.r[2]-r.r[0])*k,(r.r[3]-r.r[1])*k)}
   if(r.id==='land')continue}
  for(const r of D.room){if(['out','roof','tunnel'].includes(r.id)||lv(r.y)!==l)continue;const cx=X((r.r[0]+r.r[2])/2),cz=r.id==='land'?Z(3):Z((r.r[1]+r.r[3])/2);g.fillStyle='#e9e4d8';g.font=`600 ${l===1?19:18}px "IBM Plex Sans KR",sans-serif`;g.textAlign='center';g.fillText(r.id==='stair'?'계단':r.n.replace('의 방',''),cx,cz+6)}
  if(l===3){g.fillStyle='#e9e4d8';g.font='600 19px "IBM Plex Sans KR",sans-serif';g.textAlign='center';g.fillText('촬영대',X(12),Z(3.4))}
  g.fillStyle=cur===l||(l===1&&cur===0)?'#e8c98a':'#a9a598';g.font='600 20px "IBM Plex Sans KR",sans-serif';g.textAlign='left';g.fillText(t,ox+8,oy+24);
  for(const p of all){const q=lv(p[1])||1;if(q!==l)continue;p[0]=Math.max(x0+.5,Math.min(x1-.5,p[0]));p[2]=Math.max(z0+1.5,Math.min(z1-.5,p[2]));g.fillStyle=colorOf(p[4]);g.beginPath();const x=X(p[0]),y=Z(p[2]);g.save();g.translate(x,y);g.rotate(-p[3]);g.moveTo(0,-11);g.lineTo(7.5,8);g.lineTo(0,4);g.lineTo(-7.5,8);g.fill();g.restore();g.fillStyle='#fff';g.font='600 16px "IBM Plex Sans KR",sans-serif';g.textAlign='center';g.fillText(p[5],x,y-14)}};
 pan(F[0],8,8,s);pan(F[1],574,8,18.7);pan(F[2],574,316,18.7)}
/* 결과 */
export function openEnd(){const S=st.S;if(!S.res)return;back=null;const n=el('div','doc end'),r=S.res,tr=ui.truth();n.append(el('p','from',r.cut?'시간이 끝나 지금까지 쓴 보고서로 채점했습니다.':`보고서 ${S.tries}번째 제출`),el('p','big',r.solved?(r.n===12?'사건을 완전히 밝혔습니다':'범인을 밝혔습니다'):'진실에 닿지 못했습니다'),el('p','',`열두 칸 가운데 ${r.n}칸이 맞았습니다. 걸린 시간 ${clock(r.t)}, 살펴본 곳 ${Object.keys(S.found).length}/${TOTAL}, 무전 ${S.hints}번.`));
 const a=el('button','','보고서 다시 보기');a.onclick=()=>openBook('rep');n.append(a);const t=el('div');if(tr){t.innerHTML=TRUTH;const d=el('div');d.append(el('h3','','이 사건에 쓰인 과학'));for(const [h,x] of SCI){const p=el('p');p.append(el('b','',h+'. '),x);d.append(p)}t.append(d)}else t.append(el('p','','다른 모둠이 아직 수사하고 있습니다. 사건의 전말은 선생님이 공개하면 볼 수 있습니다.'));n.append(t);show('end',n);play('end')}
