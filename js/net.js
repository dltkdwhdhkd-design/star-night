// 네 명 접속. 방장 기기가 젤리와 봉인석을 계산하고, 나머지는 방장과 직접 연결한다.
// 직접 연결(WebRTC)을 먼저 쓰고, 막히면 공개 중계(MQTT)로 넘어간다. 서버와 가입이 필요 없다.
const params=new URLSearchParams(location.search);
const PRE='hanbyeol-v1-',TOP='hanbyeol/v1/';
const BR=params.get('mq')?params.get('mq').split(','):['wss://broker.emqx.io:8084/mqtt','wss://broker.hivemq.com:8884/mqtt'];
const load=u=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=u;s.onload=ok;s.onerror=()=>no(new Error(u));document.head.append(s)});
let pjs,mqs;const peerLib=()=>pjs??=load('lib/peerjs.min.js'),mqttLib=()=>mqs??=load('lib/mqtt.min.js');
const opts=()=>{const p=params.get('ps');if(p){const [host,port]=p.split(':');return{host,port:+port,path:'/',secure:false,debug:0,config:{iceServers:[]}}}return{debug:0,config:{iceServers:[{urls:['stun:stun.l.google.com:19302','stun:stun.cloudflare.com:3478']}]}}};
const rid=()=>Math.random().toString(36).slice(2,10);
const broker=url=>mqttLib().then(()=>new Promise((ok,no)=>{const c=mqtt.connect(url,{connectTimeout:6000,reconnectPeriod:3000,keepalive:20,clean:true});const t=setTimeout(()=>{c.end(true);no(new Error('중계 시간 초과'))},8000);c.once('connect',()=>{clearTimeout(t);ok(c)});c.on('error',()=>{})}));
export class Net{
 constructor(){this.host=false;this.code='';this.links=new Map;this.up=null;this.id=rid();this.on={msg(){},join(){},leave(){},lost(){},note(){}};this.ping=0;this.via='';this.dead=false;this.mq=[]}
 /* 방장 */
 async open(tries=0,fixed=''){this.host=true;this.code=fixed||params.get('code')||String(1000+Math.random()*9000|0);
  const direct=peerLib().then(()=>new Promise((ok,no)=>{const p=this.peer=new Peer(PRE+this.code,opts());const t=setTimeout(()=>no(new Error('시간 초과')),5000);p.on('open',()=>{clearTimeout(t);ok('직접')});p.on('error',e=>{if(e.type==='unavailable-id'){clearTimeout(t);no(Object.assign(new Error('쓰는 번호'),{taken:1}))}});p.on('disconnected',()=>{if(!this.dead)setTimeout(()=>{try{p.reconnect()}catch{}},2000)});
    p.on('connection',c=>{const l={id:c.peer,via:'직접',send:s=>{if(c.open)c.send(s)},close:()=>c.close()};c.on('open',()=>this.links.set(l.id,l));c.on('data',d=>this.rx(l,d));c.on('close',()=>this.drop(l.id));c.on('error',()=>this.drop(l.id))})}));
  let first;try{first=await direct}catch(e){if(e.taken&&fixed)throw e;if(e.taken&&tries<6&&!params.get('code')){this.peer?.destroy();return this.open(tries+1)}}
  const relays=BR.map(u=>broker(u).then(c=>{if(this.dead)return c.end(true);this.mq.push(c);c.subscribe(TOP+this.code+'/h');c.on('message',(_,b)=>{let m;try{m=JSON.parse(b)}catch{return}if(!m||!m.f)return;let l=this.links.get(m.f);if(!l){l={id:m.f,via:'중계',send:s=>c.publish(TOP+this.code+'/c/'+m.f,s),close(){}};this.links.set(m.f,l)}this.rx(l,m.d)});return'중계'}));
  if(!first)first=await Promise.any(relays).catch(()=>null);else Promise.allSettled(relays);
  if(!first)throw new Error('인터넷 연결을 확인해 주세요. 직접 연결과 중계가 모두 막혀 있습니다.');
  this.timer=setInterval(()=>{const n=performance.now();for(const l of this.links.values())if(l.pid!=null&&n-l.last>9000)this.drop(l.id)},2000);return this.code}
 rx(l,d){let m;try{m=JSON.parse(d)}catch{return}l.last=performance.now();if(m[0]==='pi')return l.send(JSON.stringify(l.pid==null?['who']:['po',m[1]]));if(m[0]==='bye')return this.drop(l.id);this.on.msg(l,m)}
 drop(id){const l=this.links.get(id);if(!l)return;this.links.delete(id);l.close();if(l.pid!=null)this.on.leave(l)}
 all(m,no,rel=1){const s=JSON.stringify(m);for(const l of this.links.values())if(l.pid!=null&&l!==no&&(l.via==='직접'||rel))l.send(s)}
 /* 참가자 */
 async join(code,hello,kind='hello'){this.code=code;let done;const got=new Promise(ok=>done=ok);this.first=m=>{if(m[0]==='hi'||m[0]==='full'||m[0]==='class'){done(m);return true}};
  const use=(via,send,close)=>{if(this.up){close();return}this.up={via,send,close};this.via=via};
  const tryDirect=params.has('nodirect')?Promise.resolve():peerLib().then(()=>new Promise((ok,no)=>{const p=this.peer=new Peer(PRE+'p-'+this.id,opts());p.on('error',no);p.on('open',()=>{const c=p.connect(PRE+code,{serialization:'raw',reliable:true});c.on('open',()=>{if(this.up){p.destroy();return ok()}use('직접',s=>c.open&&c.send(s),()=>p.destroy());c.send(JSON.stringify([kind,hello]));ok()});c.on('data',d=>this.crx(d));c.on('close',()=>this.lose())})}));
  const relay=async u=>{await new Promise(r=>setTimeout(r,params.has('nodirect')?0:4500));if(this.up)return;const c=await broker(u);if(this.up||this.dead)return c.end(true);const t=TOP+code+'/h',pub=s=>c.publish(t,JSON.stringify({f:this.id,d:s}));await new Promise(r=>c.subscribe(TOP+code+'/c/'+this.id,r));c.on('message',(_,b)=>{const s=String(b);if(!this.up)use('중계',pub,()=>c.end(true));if(this.up.send===pub)this.crx(s)});for(let i=0;i<3&&!this.up;i++){pub(JSON.stringify([kind,hello]));await new Promise(r=>setTimeout(r,1500))}if(this.up?.send!==pub)c.end(true)};
  const list=[...(params.has('nodirect')?[]:[tryDirect]),...BR.map(relay)];list.forEach(p=>p.catch(()=>{}));
  const m=await Promise.race([got,new Promise((_,no)=>setTimeout(()=>no(new Error('방을 찾지 못했습니다. 번호를 확인하고, 방장 화면이 켜져 있는지 봐 주세요.')),16000))]).catch(e=>{this.close();throw e});
  if(m[0]==='full'){this.close();throw new Error(m[1]==='class'?'수업 방이 가득 찼습니다.':kind==='watch'?'이미 다른 교사용 화면 세 개가 이 방을 보고 있습니다.':'방이 가득 찼습니다. 한 모둠은 여섯 명까지입니다.')}
  this.last=performance.now();this.timer=setInterval(()=>{this.tell(['pi',performance.now()|0]);if(performance.now()-this.last>9000)this.lose()},1500);return m}
 crx(d){let m;try{m=JSON.parse(d)}catch{return}this.last=performance.now();if(m[0]==='who'&&!this.first)return this.lose(); // 방장 화면이 새로 켜져 나를 모른다
  if(m[0]==='po'){const p=performance.now()-m[1];this.ping=this.ping?this.ping*.6+p*.4:p;return}if(this.first&&this.first(m)){this.first=null;return}if(!this.first)this.on.msg(null,m)}
 tell(m){this.up?.send(JSON.stringify(m))}
 lose(){if(this.dead||!this.up)return;this.close();this.on.lost()}
 close(){if(this.dead)return;this.dead=true;clearInterval(this.timer);try{this.host?this.all(['end']):this.tell(['bye'])}catch{}setTimeout(()=>{this.up?.close();this.peer?.destroy();this.mq.forEach(c=>c.end(true))},150)}
}
