// 방을 연 기기가 맡는 일: 모둠마다 수사 상태를 갖고, 들어온 요청을 확인해 모두에게 알린다
import {Net,every} from './net.js?v=14';
import {fresh,apply,sig} from './state.js?v=14';
const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch{return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch{}},del(k){try{localStorage.removeItem(k)}catch{}}};
export {store};
export const MAXG=10,MAXP=6;
const clean=t=>String(t||'').replace(/[<>&"]/g,'').replace(/\s+/g,' ').trim().slice(0,8)||'이름 없음';
export class Host{
 constructor(kind,stage){this.kind=kind;this.stage=stage;this.key='hb-host3-'+kind+(stage==='obs'?'':'-'+stage);this.cls=kind==='class';this.on=!this.cls;this.hold=false;this.N=this.cls?6:1;this.P=new Map;this.G=Array.from({length:MAXG+1},()=>({S:fresh(),seq:0,lf:0}));this.ids=0;this.code='';this.net=null;this.local=null;this.view=()=>{};this.open=false;this.dirty=false;this.last=performance.now();this.lv=1;this.stop=every(500,()=>this.step());addEventListener('pagehide',()=>this.save())}
 static saved(kind,stage){const s=store.get('hb-host3-'+kind+(stage==='obs'?'':'-'+stage));return s&&Date.now()-s.ts<12096e5&&s.G?.some(g=>g.t>20||Object.keys(g.found).length)?s:null}
 load(s){this.on=s.on;this.N=s.N;this.ids=s.ids;this.code=s.code;this.ep=s.ep?s.ep+1:0;s.G.forEach((g,i)=>this.G[i].S=Object.assign(fresh(),g));for(const p of s.P)this.P.set(p.sid,{...p,on:false,link:null,pos:null})}
 save(){if(!this.on&&!this.P.size)return;store.set(this.key,{ts:Date.now(),code:this.code,ep:this.ep,on:this.on,N:this.N,ids:this.ids,G:this.G.map(g=>g.S),P:[...this.P.values()].map(p=>({sid:p.sid,id:p.id,n:p.n,g:p.g}))});this.dirty=false}
 async start(){if(this.kind==='solo')return'';const n=this.net=new Net;n.on={...n.on,msg:(l,m)=>this.msg(l,m),leave:l=>this.leave(l),moved:()=>this.moved?.()};this.code=await n.open(this.code,this.ep);this.ep=n.ep;this.open=true;return this.code}
 step(){const n=performance.now(),dt=Math.min(65,(n-this.last)/1000);this.last=n;if(this.on&&!this.hold)for(let g=1;g<=this.N;g++)if(this.live(g).length&&!this.G[g].S.res)this.G[g].S.t+=dt;if(this.dirty&&n-(this.sv||0)>2500){this.sv=n;this.save()}for(let g=1;g<=this.N;g++)this.flush(g);const H=[];for(const p of this.P.values())if(p.on&&(p.hq||n-(p.hb||0)>(p.link?.via==='중계'?2900:1400))){p.hb=n;p.hq=Math.max(0,(p.hq||0)-1);const g=this.on?p.g:0,q=g&&(H[g]??=[this.G[g].seq,sig(this.G[g].S)]);this.tell(p,q?['hb',this.lv,...q]:['hb',this.lv])}}
 list(g){return[...this.P.values()].filter(p=>p.g===g)}
 live(g){return this.list(g).filter(p=>p.on)}
 tell(p,m){if(!p.on)return;if(p.local)queueMicrotask(()=>p.local(JSON.parse(JSON.stringify(m))));else p.link?.send(JSON.stringify(m),m[0]==='ps')}
 lobby(){return{sg:this.stage,lv:this.lv,ep:this.ep,c:this.cls?1:0,on:this.on?1:0,h:this.hold?1:0,N:this.N,code:this.code,m:[...this.P.values()].map(p=>[p.id,p.n,p.g,p.on?1:0])}}
 push(){this.dirty=true;this.lv++;const m=['lb',this.lobby()];for(const p of this.P.values())this.tell(p,m);this.view()}
 full(p){if(this.on&&p.g)this.tell(p,['S',this.G[p.g].S,this.G[p.g].seq,p.g])}
 find(sid,name){let p=this.P.get(sid);if(p)return p;const n=clean(name);p=[...this.P.values()].find(q=>!q.on&&!q.local&&q.n===n);if(p){this.P.delete(p.sid);p.sid=sid;this.P.set(sid,p);return p}return null}
 enter(sid,a,link,local){if(link&&this.P.get(sid)?.local)sid+='-2';let p=this.find(sid,a.n);if(!p){const g=this.cls?0:1;if(this.P.size>=60||(!this.cls&&this.live(1).length>=MAXP)){link?.send(JSON.stringify(['full',this.cls?'class':'']));return null}if(!this.cls&&this.list(1).length>=MAXP){const x=this.list(1).find(q=>!q.on);if(x)this.P.delete(x.sid)}p={sid,id:++this.ids,g,pos:null};this.P.set(sid,p)}if(p.link&&p.link!==link){const o=p.link;o.pid=null;if(p.i&&a.i&&p.i!==a.i)o.send('["dup"]')}p.i=a.i;p.done??=[];p.n=clean(a.n);p.link=link||null;p.local=local||null;p.on=true;if(link)link.pid=sid;this.tell(p,['hi',{i:p.id,...this.lobby()}]);this.push();this.full(p);return p}
 msg(l,m){const [k,a]=m;if(k==='hello')return void this.enter(String(a?.sid||l.id).slice(0,20),a||{},l);const p=this.P.get(l.pid);if(p&&p.link===l)this.req(p,m);else l.send('["who"]')}
 req(p,m){const [k,a,id]=m;if(k==='o'){/* 다시 온 것은 한 번만 처리한다 */if(id){this.tell(p,['ak',id]);if(p.done.includes(id))return;p.done.push(id);if(p.done.length>300)p.done.splice(0,100)}return this.op(p.g,a,p)}if(k==='lb')return this.tell(p,['lb',this.lobby()]);if(k==='p'){p.pos=a;for(const q of this.live(p.g))q.pd=1;this.flush(p.g);return}if(k==='g')return this.move(p,a|0,true);if(k==='full')this.full(p)}
 /* 위치는 직접 연결이면 초당 7번, 중계로 가면 3번만 보내 중계 서버에 막히지 않게 한다 */
 flush(g){const L=this.live(g),n=performance.now();if(L.length<2)return;let m;for(const p of L)if(p.pd&&n-(p.pl||0)>(p.link?.via==='중계'?320:140)){p.pd=0;p.pl=n;m??=['ps',L.filter(p=>p.pos).map(p=>[p.id,...p.pos])];this.tell(p,m)}}
 op(g,o,p){if(!this.on||!g||!Array.isArray(o))return;const q=this.G[g],who=p?[p.id,p.n]:[0,'본부'],live=this.live(g).map(x=>x.id);if((o[0]==='end'||(o[0]==='hint'&&o[1]))&&p)return;if(!apply(q.S,o,who,live)){if(p&&o[0]==='door')this.full(p);return}q.seq++;/* 중계로 이어진 사람이 있으면 바로 뒤에 지문을 두 번 더 보내 빠진 것을 빨리 찾는다 */if(o[0]!=='push')for(const x of this.live(g))if(x.link?.via==='중계')x.hq=2;const m=['o',o,who,live,q.S.t,q.seq];for(const x of this.live(g))this.tell(x,m);this.dirty=true;this.view()}
 move(p,g,self){if(!this.cls||g<0||g>this.N||g===p.g||(self&&this.on&&p.g))return;if(g&&this.list(g).length>=MAXP){const x=this.list(g).find(q=>!q.on);if(!x)return this.tell(p,['no','그 모둠은 여섯 명이 찼습니다.']);x.g=0}p.g=g;p.pos=null;this.push();this.full(p)}
 leave(l){const p=this.P.get(l.pid);if(!p||p.link!==l)return;p.on=false;p.pos=null;p.cut=(p.cut||0)+1;if(!this.on)setTimeout(()=>{if(!p.on&&!this.on){this.P.delete(p.sid);this.push()}},20000);this.push()}
 spread(){for(const p of this.P.values())if(!p.g&&p.on){let b=0,n=99;for(let g=1;g<=this.N;g++){const c=this.list(g).length;if(c<n&&c<MAXP){n=c;b=g}}if(b)p.g=b}this.push();for(const p of this.P.values())this.full(p)}
 begin(){this.on=true;this.push();for(const p of this.P.values())this.full(p)}
 /* 사건을 바꾼다. 모둠과 방 번호는 그대로 두고 수사만 새로 시작한다 */
 setStage(id){this.stage=id;this.key='hb-host3-'+this.kind+(id==='obs'?'':'-'+id);this.on=false;this.hold=false;this.G.forEach(g=>{g.S=fresh();g.seq=0});this.push()}
 setHold(v){this.hold=v;this.push()}
 end(){for(let g=1;g<=this.N;g++)if(this.live(g).length&&!this.G[g].S.res)this.op(g,['end'],null)}
 reset(){this.on=false;this.hold=false;this.G.forEach(g=>{g.S=fresh();g.seq=0});for(const p of [...this.P.values()])if(!p.on)this.P.delete(p.sid);store.del(this.key);for(const p of this.P.values())this.tell(p,['home']);this.push()}
 kick(p){this.tell(p,['kick']);this.P.delete(p.sid);if(p.link)p.link.pid=null;this.push()}
 close(){this.stop();this.save();this.net?.close()}
}
