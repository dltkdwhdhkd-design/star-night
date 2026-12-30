// 모둠 접속. 방장 기기가 수사 상태를 갖고, 나머지는 방장과 직접 연결한다(WebRTC).
// 직접 연결이 막히거나 끊기면 공개 중계(MQTT)로 옮겨 탄다. 옮기는 동안에도 게임은 멈추지 않고, 못 보낸 것은 이어지면 다시 보낸다.
const params=new URLSearchParams(location.search);
export const PRE='hanbyeol-v2-',TOP='hanbyeol/v2/',ND=params.has('nodirect');
export const BR=params.get('mq')?params.get('mq').split(','):['wss://broker.emqx.io:8084/mqtt','wss://broker.hivemq.com:8884/mqtt','wss://mqtt.eclipseprojects.io:443/mqtt']; // 마지막 것은 학교 방화벽이 잘 막지 않는 443 포트
const load=(u,k=0)=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=u;s.onload=ok;s.onerror=()=>{s.remove();k<4?setTimeout(()=>load(u,k+1).then(ok,no),500<<k):no(new Error(u))};document.head.append(s)});
let pjs,mqs;const peerLib=()=>pjs??=load('lib/peerjs.min.js'),mqttLib=()=>mqs??=load('lib/mqtt.min.js');
const opts=()=>{const p=params.get('ps');if(p){const [host,port]=p.split(':');return{host,port:+port,path:'/',secure:false,debug:0,config:{iceServers:[]}}}return{debug:0,config:{iceServers:[{urls:['stun:stun.l.google.com:19302','stun:stun.cloudflare.com:3478']}]}}};
const rid=()=>Math.random().toString(36).slice(2,10),now=()=>performance.now();
/* 창이 뒤로 가도 느려지지 않는 시계 */
let wk,wn=0;const wf=new Map;
export function every(ms,f){try{if(wk===undefined){wk=new Worker(URL.createObjectURL(new Blob(['const T={};onmessage=e=>{const[i,m]=e.data;if(m)T[i]=setInterval(()=>postMessage(i),m);else{clearInterval(T[i]);delete T[i]}}'],{type:'text/javascript'})));wk.onmessage=e=>wf.get(e.data)?.()}}catch{wk=null}
 if(!wk){const t=setInterval(f,ms);return()=>clearInterval(t)}const i=++wn;wf.set(i,f);wk.postMessage([i,ms]);return()=>{wf.delete(i);wk.postMessage([i,0])}}
/* 중계 하나. 끊기면 스스로 다시 붙고, 붙을 때마다 받을 곳을 다시 신청한다. 서버가 거절했거나 먹통이 돼서 오래 안 붙으면 연결을 통째로 새로 만든다 */
export async function broker(url,topics,on){await mqttLib();let c=null,t0=0,wait=9000,end=false;const w={url,ready:false,get connected(){return!!c?.connected},say(t,s){if(!w.ready)return false;try{c.publish(t,s);return true}catch{return false}},end(){end=true;w.ready=false;stop();try{c.end(true)}catch{}},kick(){try{c.stream.destroy()}catch{}}};
 const off=()=>{if(w.ready){w.ready=false;t0=now();if(!end)on.down?.()}},make=()=>{t0=now();const q=c=mqtt.connect(url,{connectTimeout:7000,reconnectPeriod:2500,keepalive:30,clean:true,resubscribe:false,queueQoSZero:false}),me=()=>q===c&&!end;
  q.on('connect',()=>{const k=setTimeout(()=>{if(me()&&!w.ready)w.kick()},6000);q.subscribe(topics,e=>{clearTimeout(k);if(!e&&me()){w.ready=true;wait=9000;on.up?.()}})});q.on('close',()=>{if(me())off()});q.on('error',()=>{});q.on('message',(t,b)=>{if(me())on.msg(t,String(b))})};
 make();const stop=every(1500,()=>{if(end||w.ready||now()-t0<wait||navigator.onLine===false)return;wait=Math.min(30000,wait*1.5);const o=c;make();try{o.end(true)}catch{}});return w}
export class Net{
 constructor(){this.nd=ND;this.host=false;this.code='';this.links=new Map;this.up=null;this.id=rid();this.on={msg(){},leave(){},state(){},moved(){},dup(){}};this.ping=0;this.dead=false;this.mq=[];this.paths=[];this.pend=new Map;this.k=0;this.linked=false}
 get via(){return this.up?.via||''}
 /* ---------- 방장 ---------- */
 async open(fixed='',ep=0){this.host=true;this.ep=ep||Date.now();const want=fixed||params.get('code');this.code=want||String(1000+Math.random()*9000|0);
  for(let k=0;;k++){const r=await this.mkPeer(5000);if(r!=='taken'||want||k>7)break;this.code=String(1000+Math.random()*9000|0)}
  const T=TOP+this.code,rel=BR.map(u=>new Promise(ok=>{broker(u,[T+'/h',T+'/e'],{up:()=>ok(1),msg:(t,b)=>t.endsWith('/e')?this.rival(b):this.mrx(u,b)}).then(c=>{if(this.dead)c.end(true);else this.mq.push(c)}).catch(()=>{})}));
  if(!this.peer?.open&&!await Promise.race([Promise.any(rel),new Promise(r=>setTimeout(()=>r(0),12000))])){this.close();throw new Error('인터넷 연결을 확인해 주세요. 직접 연결과 중계가 모두 막혀 있습니다.')}
  let n=0;this.stop=every(2000,()=>{const t=now();for(const l of [...this.links.values()])if(t-l.last>(l.via==='직접'?25000:16000))this.drop(l.id);
   if(!(++n%2)){const p=this.peer;if(!p||p.destroyed)this.mkPeer();else if(p.disconnected&&p.id)try{p.reconnect()}catch{}}if(!(n%3))for(const c of this.mq)c.say(T+'/e',JSON.stringify([this.ep,this.id]))});return this.code}
 /* 안내 서버에 방 번호를 올린다. 방장이 새로고침한 직후에는 옛 번호가 잠깐 남아 있어서 될 때까지 다시 한다 */
 mkPeer(ms=0){return peerLib().then(()=>new Promise(ok=>{if(this.dead)return ok();const p=this.peer=new Peer(PRE+this.code,opts());if(ms)setTimeout(()=>ok('늦음'),ms);p.on('open',()=>ok('됨'));p.on('error',e=>{if(e.type==='unavailable-id')ok('taken')});
   p.on('connection',c=>{const l={id:c.peer,via:'직접',last:now(),send:s=>{if(c.open)c.send(s)},close:()=>{try{c.close()}catch{}}};c.on('open',()=>this.links.set(l.id,l));c.on('data',d=>this.rx(l,d));c.on('close',()=>this.drop(l.id));c.on('error',()=>this.drop(l.id))})})).catch(()=>'막힘')}
 mrx(u,b){let m;try{m=JSON.parse(b)}catch{return}if(!m||!m.f)return;const c=this.mq.find(c=>c.url===u);if(!c)return;let l=this.links.get(m.f);if(!l){l={id:m.f,via:'중계',last:now(),cs:new Map,send:(s,one)=>{const n=now(),t=TOP+this.code+'/c/'+m.f;for(const [c,at] of l.cs)if(n-at<9000&&c.say(t,s)&&one)return},close(){}};this.links.set(m.f,l)}l.cs.set(c,now());this.rx(l,m.d)}
 rx(l,d){let m;try{m=JSON.parse(d)}catch{return}if(!Array.isArray(m))return;l.last=now();if(m[0]==='pi')return l.send(JSON.stringify(l.pid==null?['who']:['po',m[1]]));if(m[0]==='bye')return this.drop(l.id);this.on.msg(l,m)}
 drop(id){const l=this.links.get(id);if(!l)return;this.links.delete(id);l.close();if(l.pid!=null)this.on.leave(l)}
 /* 같은 번호의 방을 다른 기기가 나중에 이어받았으면 물러난다 */
 rival(b){try{const [e,i]=JSON.parse(b);if(i===this.id||this.dead)return;if(e>this.ep)this.on.moved();else if(e<this.ep&&now()-(this.rt||0)>1000){this.rt=now();for(const c of this.mq)c.say(TOP+this.code+'/e',JSON.stringify([this.ep,this.id]))}}catch{}}
 /* ---------- 참가자 ---------- */
 async join(code,hello){this.code=code;this.hello=JSON.stringify(['hello',{...hello,i:this.id}]);this.t0=this.tk=this.dt=now();this.tries=0;
  const got=new Promise((ok,no)=>{this.first=ok;this.fail1=no});if(!this.nd)this.direct();setTimeout(()=>{if(!this.dead)this.relay()},this.nd?0:1200);this.stop=every(500,()=>this.tick());
  const t=setTimeout(()=>this.fail1(new Error('방을 찾지 못했습니다. 번호를 확인하고, 방장 화면이 켜져 있는지 봐 주세요.')),18000);try{return await got}catch(e){this.close();throw e}finally{clearTimeout(t)}}
 direct(){const a={via:'직접',ok:false,gone:false,bad:0,send(){},close(){}};this.paths.push(a);this.dt=now();const end=()=>{if(a.gone)return;a.ok=false;a.gone=true;setTimeout(()=>a.close(),0);this.paths=this.paths.filter(x=>x!==a);if(this.up===a)this.lose()};
  peerLib().then(()=>{if(this.dead)return;const p=new Peer(PRE+'p-'+rid(),opts());a.close=()=>{try{p.destroy()}catch{}};p.on('error',()=>{if(!a.ok)end()});p.on('open',()=>{const c=p.connect(PRE+this.code,{serialization:'raw',reliable:true});c.on('open',()=>{a.send=s=>{if(!c.open)return false;c.send(s);return true};a.ok=true;this.pick()});c.on('data',d=>this.crx(a,d));c.on('close',end);c.on('error',end)});setTimeout(()=>{if(!a.ok)end()},12000)},end)}
 /* 중계 여러 곳을 한 길처럼 쓴다. 중요한 말은 두 곳으로 같이 보내서 한 곳이 놓치거나 꺼져도 이어진다. 위치만 한 곳으로 보낸다. 답이 없으면 다음 두 곳으로 돌아가며 써 본다 */
 relay(){let r=0;const L=[],a={via:'중계',ok:false,bad:0,turn(){r++},send:(s,one)=>{let n=0;const d=JSON.stringify({f:this.id,d:s});for(let i=0;i<L.length;i++)if(L[(i+r)%L.length].say(T+'/h',d)&&(++n>1||one))break;return n>0},close:()=>L.forEach(c=>c.end(true)),cut:()=>L.forEach(c=>c.kick())},T=TOP+this.code;this.paths.push(a);const chk=()=>{const w=a.ok;a.ok=L.some(c=>c.ready);if(a.ok&&!w)this.pick();if(!a.ok&&w&&this.up===a)this.lose()};
  for(const u of BR)broker(u,T+'/c/'+this.id,{up:()=>setTimeout(chk,0),down:chk,msg:(_,b)=>this.crx(a,b)}).then(c=>{if(this.dead)return c.end(true);L.push(c);chk()}).catch(()=>{})}
 pick(){if(this.dead||this.up)return;const n=now(),L=this.paths.filter(a=>a.ok&&n>a.bad);let a=L.find(a=>a.via==='직접');if(!a){if(this.first&&n-this.t0<4500&&this.paths.some(a=>a.via==='직접'))return;a=L[0]}if(!a)return;this.up=a;this.hi()}
 hi(){this.linked=false;this.ht=this.last=now();this.up.send(this.hello)}
 lose(bad){const a=this.up;this.up=null;if(this.linked)this.off=now();this.linked=false;if(a&&bad){a.bad=now()+(a.turn?400:3000);a.turn?.();if(a.via==='직접'){a.gone=true;a.ok=false;this.paths=this.paths.filter(x=>x!==a);a.close()}}this.pick()}
 tick(){if(this.dead)return;const n=now();if(n-this.tk>4000&&this.up)this.last=Math.max(this.last,n-2500);this.tk=n; // 화면이 꺼졌다 켜졌으면 바로 끊긴 것으로 보지 않고 한 번 물어본다
  if(!this.up)this.pick();else if(!this.linked){if(n-this.ht>3500)this.lose(1)}else{if(n-(this.pt||0)>1400){this.pt=n;this.up.send(JSON.stringify(['pi',n|0]))}if(n-this.last>6000)this.lose(1)}
  /* 직접 연결은 가끔 다시 시도한다. 학교망처럼 늘 막힌 곳에서는 몇 번 해 보고 그만둔다 */
  if(!this.nd&&!this.paths.some(a=>a.via==='직접')&&n-this.dt>(this.linked?20000<<Math.min(this.tries,4):3000)&&this.tries<(this.linked?6:1e9)){this.tries++;this.direct()}
  if(this.linked){const d=this.paths.find(a=>a.via==='직접'&&a.ok);if(d&&this.up!==d){this.up=d;this.hi();this.linked=true}for(const [k,q] of this.pend)if(n-q.t0>60000)this.pend.delete(k);else if(n-q.t>(this.up.via==='중계'?900:2200)){q.t=n;this.up.send(q.s)}}
  if(!this.first)this.on.state(this.linked?0:n-(this.off||n))}
 crx(a,d){if(a!==this.up)return;let m;try{m=JSON.parse(d)}catch{return}const n=now(),k=m[0];this.last=n;
  if(k==='po'){const p=n-m[1];this.ping=this.ping?this.ping*.6+p*.4:p;return}if(k==='who'){if(n-this.ht>900)this.hi();return}if(k==='ak'){for(const [q,v] of this.pend)if(v.k===m[1])this.pend.delete(q);return}if(k==='dup'){this.close(1);return this.on.dup()}
  if(k==='full'){if(this.first)this.fail1(new Error(m[1]==='class'?'수업 방이 가득 찼습니다.':'방이 가득 찼습니다. 한 모둠은 여섯 명까지입니다.'));return}
  if(k==='hi'){this.linked=true;this.off=0;this.on.msg(m);if(this.first){this.first(m);this.first=null}for(const q of this.pend.values()){q.t=n;this.up.send(q.s)}return}
  if(this.first)return;this.on.msg(m)}
 /* 수사에 남는 일은 방장이 받았다고 할 때까지 다시 보낸다. 같은 문이나 같은 칸을 두 번 건드리면 나중 것만 남긴다 */
 tell(m){if(m[0]!=='o'){if(this.linked)this.up?.send(JSON.stringify(m),m[0]==='p');return}const o=m[1],one=['door','box','rep','ok'].includes(o[0])?o[0]+(o[0]==='ok'?'':o[1]):o[0]==='cell'?'c'+o[1]+o[2]:'',k=this.id+(++this.k),s=JSON.stringify([...m,k]),q={k,s,t:now(),t0:now()},key=one||k;if(o[0]!=='push'){this.pend.delete(key);this.pend.set(key,q)}if(this.linked)this.up?.send(s)}
 close(quiet){if(this.dead)return;this.dead=true;this.stop?.();if(!quiet&&!this.host)try{this.up?.send('["bye"]')}catch{}setTimeout(()=>{this.paths.forEach(a=>a.close());this.peer?.destroy();this.mq.forEach(c=>c.end(true))},150)}
}
