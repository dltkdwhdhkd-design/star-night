// 소리. 녹음은 snd/ 에 있고 tools/sound.py 가 만든다. 여기서는 자리와 거리, 벽, 방의 울림만 더한다
const V='?v=6',num=(k,d)=>{try{const v=localStorage.getItem(k);return v===null||isNaN(v)?d:+v}catch{return d}},put=(k,v)=>{try{localStorage.setItem(k,v)}catch{}};
export let vol=num('hb-vol',.8),mus=num('hb-mus',.7);
let C=null,master,sfx,bedB,musB,raw=null,low=false,room='',cur=null,want='',titleOn=false;
const bank={},last={},beds={},conv={},L={x:0,y:0,z:0};let walls=()=>false;export const heard=[];
/* 방마다 울림의 종류와 양, 바탕 소리의 양 */
const RV={small:[.45,5200,.10],hall:[.95,4200,.15],hard:[1.25,6200,.20],tunnel:[2.3,3000,.34],dome:[3.3,3600,.34]};
const RM={hall:'hall',study:'hall',land:'hall',kitchen:'hard',dark:'hard',boiler:'hard',stair:'hard',tunnel:'tunnel',dome:'dome',out:'',roof:''},revOf=r=>(XR[r]??RM[r])??'small';let XR={},XB={};export const rooms=(r={},b={})=>{XR=r;XB=b};
const BED={out:{out:.9},roof:{out:1.15},dome:{dome:.95},prep:{dome:.2,house:.6},tunnel:{tunnel:.75},stair:{house:.75,out:.14},title:{out:.32}};
const LEN=40.5;
export const setLow=v=>{if(low===!!v)return;low=!!v;for(const k in conv){try{conv[k].disconnect()}catch{}delete conv[k]}};
export function init(o){low=o.low;walls=o.walls;fetch('snd/sfx.bin'+V).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>{raw=b;unpack()}).catch(()=>{});
 const g=()=>wake();for(const k of['pointerdown','keydown','touchend'])addEventListener(k,g,{capture:true,passive:true});document.addEventListener('visibilitychange',()=>{if(C)document.hidden?C.suspend().catch(()=>{}):C.resume().catch(()=>{})})}
export function wake(){if(!C){try{C=new(self.AudioContext||self.webkitAudioContext)({latencyHint:'interactive'})}catch{return}
  master=C.createGain();master.gain.value=vol;const lim=C.createDynamicsCompressor();lim.threshold.value=-9;lim.knee.value=6;lim.ratio.value=8;lim.attack.value=.004;lim.release.value=.16;master.connect(lim).connect(C.destination);
  sfx=C.createGain();bedB=C.createGain();musB=C.createGain();musB.gain.value=mus*1.7;sfx.gain.value=1.75;bedB.gain.value=.62;for(const n of[sfx,bedB,musB])n.connect(master);unpack();if(want)setBeds();if(titleOn)music('title',1.5)}
 if(C.state!=='running'&&!document.hidden)C.resume().catch(()=>{})}
const dec=b=>new Promise((y,n)=>{const p=C.decodeAudioData(b,y,n);p?.catch?.(n)});
async function unpack(){if(!C||!raw)return;const b=raw;raw=null;const n=new DataView(b).getUint32(0,true),ix=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n)));
 for(const k in ix){bank[k]=[];ix[k].forEach(([o,l,d],i)=>dec(b.slice(4+n+o,4+n+o+l)).then(a=>{/* mp3 앞의 빈 틈은 브라우저마다 달라서 첫 소리를 찾아 맞춘다 */const x=a.getChannelData(0);let m=0,s=0;for(let i=0;i<x.length;i+=3)m=Math.max(m,Math.abs(x[i]));while(s<x.length&&Math.abs(x[s])<m*.004)s++;bank[k][i]={a,o:Math.max(0,s/a.sampleRate-.002),d}}).catch(()=>{}))}}
export function setVol(v){vol=v;put('hb-vol',v);if(master)master.gain.setTargetAtTime(v,C.currentTime,.03)}
export function setMus(v){mus=v;put('hb-mus',v);if(musB)musB.gain.setTargetAtTime(v*1.7,C.currentTime,.03)}
/* 벽 재질에 따라 높은 소리부터 사라지는 울림 */
function reverb(k){if(conv[k])return conv[k];const [t,f]=RV[k],T=low?Math.min(t,1.3):t,R=C.sampleRate,n=(T+.05)*R|0,b=C.createBuffer(2,n,R),pre={small:.004,hall:.012,hard:.007,tunnel:.01,dome:.022}[k]*R;
 for(let c=0;c<2;c++){const x=b.getChannelData(c);let y=0,h=0;for(let i=pre|0;i<n;i++){const s=(i-pre)/R,a=1-Math.exp(-6.283*(f*Math.pow(.18,s/T)+250)/R);y+=a*(Math.random()*2-1-y);h+=.012*(y-h);x[i]=(y-h)*Math.pow(10,-3*s/T)*(1-Math.exp(-s/.012))}for(let e=0;e<7;e++){const i=pre+Math.pow(Math.random(),.7)*({small:.02,hall:.05,hard:.03,tunnel:.05,dome:.07}[k])*R|0;if(i<n)x[i]+=(Math.random()<.5?-1:1)*.35*Math.pow(.8,e)}}
 const v=C.createConvolver();v.buffer=b;v.connect(sfx);return conv[k]=v}
/* p: 소리가 난 곳. 없으면 내 몸에서 난 소리 */
export function play(n,o={}){if(!C||C.state!=='running'||!vol)return null;const B=bank[n]?.filter(Boolean);if(!B?.length)return null;heard.push(n);if(heard.length>400)heard.shift();
 let i=o.i??Math.random()*B.length|0;if(o.i==null&&B.length>1&&i===last[n])i=(i+1)%B.length;last[n]=i;const {a,o:off,d}=B[Math.min(i,B.length-1)],t=C.currentTime+(o.at||0),s=C.createBufferSource(),g=C.createGain();s.buffer=a;s.playbackRate.value=(o.rate||1)*(1+(Math.random()*2-1)*(o.vary??.03));g.gain.value=o.g??1;s.connect(g);let e=g,far=0,dry=null,att=1;if(o.lp){const f=C.createBiquadFilter();f.type='lowpass';f.Q.value=.4;f.frequency.value=o.lp;e.connect(f);e=f}
 if(o.p){const [x,y,z]=o.p,D=Math.hypot(x-L.x,(y-L.y)*1.4,z-L.z);if(D>26)return null;far=Math.min(1,D/9);const wall=o.clear?0:Math.abs(y-L.y)>2.1||walls(o.p);if(wall||far>.35){const f=C.createBiquadFilter();f.type='lowpass';f.Q.value=.3;f.frequency.value=wall?850:14000-9000*far;e.connect(f);e=f;if(wall)g.gain.value*=.5}
  const ref=o.ref||1.6;att=ref/(ref+1.15*(Math.max(D,ref)-ref));dry=e;const q=C.createPanner();/* 머리를 돌아 반대쪽 귀에도 닿게 */q.panningModel=low?'equalpower':'HRTF';q.distanceModel='inverse';q.refDistance=ref;q.rolloffFactor=1.15;q.maxDistance=60;if(q.positionX){q.positionX.value=x;q.positionY.value=y;q.positionZ.value=z}else q.setPosition(x,y,z);if(low){const c=C.createGain();c.gain.value=att*.22;e.connect(c).connect(sfx)}e.connect(q);e=q}
 else if(o.pan&&C.createStereoPanner){const q=C.createStereoPanner();q.pan.value=o.pan;e.connect(q);e=q}
 e.connect(sfx);const r=o.dry?'':revOf(room);if(r){const w=C.createGain();w.gain.value=RV[r][2]*Math.sqrt(att)*(o.wet??1)*3;(dry||e).connect(w).connect(reverb(r))}
 s.start(t,off,d+.03);return{g,s,d}}
export function step(k,run,p,g=1){/* 양탄자는 마룻소리에서 높은 소리를 걷어 낸다 */if(k==='carpet'){lr=-lr;const o={vary:.08,lp:run?620:470,ref:1.3};play(run?'woodR':'wood',p?{...o,p,g:g*.8}:{...o,g:g*(.72+Math.random()*.22),pan:lr*.09});if(Math.random()<.35)play('cloth',p?{p,g:g*.3}:{g:g*.3,vary:.1});return}const n=(bank[k]?k:'con')+(run?'R':'');lr=-lr;if(p)return play(n,{p,g,vary:.05,ref:1.3});play(n,{g:g*(.84+Math.random()*.3),pan:lr*.09,vary:.05});if(k==='wood'&&Math.random()<.075)play('creak',{at:.05,g:.8,pan:-lr*.15,vary:.1});if(run&&Math.random()<.4)play('cloth',{at:.12,g:.7,vary:.08})}
let lr=1;
/* ---------- 바탕 소리 ---------- */
function bed(k){if(beds[k])return beds[k];const g=C.createGain();g.gain.value=0;g.connect(bedB);const b=beds[k]={g,v:0};fetch(`snd/bed_${k}.mp3${V}`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(dec).then(a=>{const s=C.createBufferSource();s.buffer=a;s.loop=true;s.loopStart=.12;s.loopEnd=Math.min(a.duration,.12+LEN);s.connect(g);s.start(0,.12+Math.random()*(LEN-1));b.s=s}).catch(()=>{delete beds[k]});return b}
let leak=0;
function setBeds(){if(!C)return;const m={...(XB[want]||BED[want]||(want?{house:.85}:{}))};if(leak>.02&&!['out','roof','title'].includes(want))m.out=Math.max(m.out||0,leak);for(const k in m)bed(k);for(const k in beds){const v=m[k]||0,b=beds[k];if(Math.abs(b.v-v)>.004){b.v=v;/* 기억 공간이 작은 기기에서는 안 들리는 바탕 소리를 내려놓는다 */clearTimeout(b.t);if(low&&!v)b.t=setTimeout(()=>{try{b.s?.stop()}catch{}b.g.disconnect();if(beds[k]===b)delete beds[k]},9000);b.g.gain.setTargetAtTime(v,C.currentTime,v?.7:.55)}}}
export function place(r){if(r!==room){const n=performance.now();nextA=Math.max(n+1500,Math.min(nextA,n+(r==='tunnel'?1500:9e3)))}room=want=r;setBeds()}
/* ---------- 음악: 처음 화면, 보고서 결과, 끝, 그리고 조사 중 드물게 한 토막 ---------- */
let ms=null,mid=0;
export function hush(t=1.2){mid++;if(ms&&C){const m=ms;ms=null;m.g.gain.setTargetAtTime(0,C.currentTime,t/3);setTimeout(()=>{try{m.s.stop()}catch{}},t*1800)}}
export function music(n,wait=0){if(!C)return;hush(.8);const id=mid;fetch(`snd/mus_${n}.mp3${V}`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(dec).then(a=>{if(id!==mid)return;const s=C.createBufferSource(),g=C.createGain();s.buffer=a;g.gain.value=/^(good|bad|end|fail)$/.test(n)?.7:1;s.connect(g).connect(musB);s.start(C.currentTime+wait);const m=ms={s,g,n};heard.push('♪'+n);s.onended=()=>{if(ms!==m)return;ms=null;if(n==='title'&&titleOn)music('title',7)}}).catch(()=>{})}
export function title(on){if(on===titleOn)return;titleOn=on;if(on){place('title');music('title',1.2)}else{hush(2.5);if(want==='title')place('')}}
let nextM=0,nextA=0,nM=Math.random()*3|0,dragT=0,dr=null;
export function enter(){titleOn=false;hush(2);nextM=performance.now()+7e4;nextA=performance.now()+9e3}
export function drag(p){dragT=performance.now()+330;L.shelf=p}
/* 매 장면: 귀의 자리와 방향, 가끔 나는 소리 */
export function tick(n,me,doors,quiet){if(!C)return;L.x=me.x;L.y=me.y+1.6;L.z=me.z;const e=C.listener,s=-Math.sin(me.yaw),c=-Math.cos(me.yaw);if(e.positionX){e.positionX.value=L.x;e.positionY.value=L.y;e.positionZ.value=L.z;e.forwardX.value=s;e.forwardY.value=0;e.forwardZ.value=c;e.upX.value=0;e.upY.value=1;e.upZ.value=0}else{e.setPosition(L.x,L.y,L.z);e.setOrientation(s,0,c,0,1,0)}
 if(n-(tick.b||0)>400){tick.b=n;let v=0;for(const p of doors()){const d=Math.hypot(p[0]-L.x,(p[1]+1-L.y)*1.6,p[2]-L.z);v=Math.max(v,.5/(1+Math.pow(d/2.6,1.6))*(d>1.5&&walls([p[0],p[1]+1.2,p[2]])?.35:1))}if(Math.abs(v-leak)>.015){leak=v<.03?0:v;setBeds()}}
 if(n<dragT){if(!dr||C.currentTime>dr.t+1.75){const x=play('drag',{p:L.shelf,g:0,vary:.05,ref:2,clear:1});if(x){x.g.gain.setTargetAtTime(1,C.currentTime,dr?.12:.03);dr={...x,t:C.currentTime}}}}else if(dr){dr.g.gain.setTargetAtTime(0,C.currentTime,.05);dr=null}
 if(quiet)return;
 if(n>nextA){const r=Math.random,a=r()*6.283,far=(k,h=1.5)=>[L.x+Math.cos(a)*k,L.y+h,L.z+Math.sin(a)*k];if(room==='tunnel'){play('drip',{p:[20.4+r()*1.2,-2.7,-2-r()*19],g:.9,vary:.12,wet:2.2,clear:1,ref:2.4});nextA=n+1300+r()*5200}else if(room==='dome'||room==='prep'){play('hull',{p:far(5,3),g:1.1,vary:.1,wet:1.8,clear:1,ref:4});nextA=n+11e3+r()*21e3}else if(room==='out'||room==='roof'){play('slump',{p:far(8,1),g:1,vary:.12,clear:1,ref:4});nextA=n+28e3+r()*4e4}else{play(r()<.26&&room!=='boiler'?'window':'house',{p:far(5.5,1.8),g:1,vary:.12,wet:1.6,clear:1,ref:3.5});nextA=n+14e3+r()*26e3}}
 if(n>nextM){if(!ms)music(['m1','m2','m3'][nM++%3]);nextM=n+15e4+Math.random()*13e4}}
export const dbg=()=>({C,master,bank,beds,get ms(){return ms?.n},get leak(){return leak},room,skip(){nextM=nextA=0}});
