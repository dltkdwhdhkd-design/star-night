// 스테이지 고르기. 고른 사건의 글과 규칙이 여기 이름으로 들어온다
export const STAGES=[
 {id:'lodge',t:'눈에 갇힌 산장',lv:1,min:'40분쯤',y:'1994년 1월, 강원도',sci:'열의 이동, 상태 변화',d:'눈보라로 길이 끊긴 밤, 산장 주인이 안에서 잠긴 방에서 죽었다. 구조대는 술에 취해 넘어진 사고라고 했다.'},
 {id:'theater',soon:1,t:'막이 내린 극장',lv:2,min:'50분쯤',y:'1991년 10월, 바닷가 도시',sci:'소리의 속력, 전기 회로, 열팽창',d:'불이 꺼진 27초 사이에 극단 대표가 총에 맞았다. 소품 권총을 쏜 배우가 벌을 받았다. 그는 빈 총이었다고 한다.'},
 {id:'obs',t:'별이 멈춘 밤',lv:3,min:'90분쯤',y:'1998년 2월, 한별천문대',sci:'별의 일주 운동, 달의 위상, 남중',d:'천문대 관장이 사다리에서 떨어져 죽었다. 경찰은 사고라고 했다. 공소시효는 이틀 남았다.'}];
const MOD={lodge:()=>import('./case_lodge.js?v=12'),theater:()=>import('./case_theater.js?v=12'),obs:()=>import('./case_obs.js?v=12')};
export let stage='',CFG,PEOPLE,DOC,GIST,BOX,DOORN,LOCK,DED,goal,PART,REP,HINT,TRUTH,EPI,SCI,ALIAS,VIEWS,replay,TOTAL=0;
export async function use(id){if(id===stage)return;let m,k=0;for(;;)try{m=await MOD[id]();break}catch(e){if(++k>4)throw e;await new Promise(r=>setTimeout(r,500*k))}({CFG,PEOPLE,DOC,GIST,BOX,DOORN,LOCK,DED,goal,PART,REP,HINT,TRUTH,EPI,SCI,ALIAS,VIEWS,replay}=m);TOTAL=Object.keys(DOC).length;stage=id}
/* 추리: 2 맞음, 1 거의, 0 아님 */
export function judge(d,ev){const a=[...new Set(ev.filter(Boolean))],hit=a.filter(x=>d.ok.includes(x));if(a.length===d.n&&hit.length===d.n&&(!d.must||[].concat(d.must).every(x=>a.includes(x)))&&(!d.any||a.some(x=>d.any.includes(x))))return 2;return hit.length||a.some(x=>d.near?.includes(x))?1:0}
export const asks=s=>DED.filter(d=>!s.ded[d.id]&&d.open(s));
export const isOpen=(q,s)=>!q.open||!!s.res||s.rep[q.id]!=null||!!q.open(s);
export function grade(r){let n=0;const by={},part=PART.map(()=>1);for(const q of REP){const v=r[q.id];let ok=false;if(q.ty==='time')ok=v>=q.lo&&v<=q.hi;else if(q.ty==='ev'){const a=(Array.isArray(v)?v:[]).filter(Boolean);ok=a.length===q.n&&new Set(a).size===q.n&&a.every(x=>q.ok.includes(x))&&(!q.must||a.includes(q.must))&&(!q.any||a.some(x=>q.any.includes(x)))}else ok=v===q.a;by[q.id]=ok;if(ok)n++;else part[q.g]=0}return{n,by,part,solved:CFG.solve.must.every(k=>by[k])&&n>=CFG.solve.n}}
/* 앞에서부터 아직 못 한 것 하나를 알려 준다 */
export const hintFor=s=>HINT.find(h=>!h[0](s))[1];
