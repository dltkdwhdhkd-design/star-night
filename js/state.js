// 모둠 하나의 수사 상태. 방장과 참가자가 같은 규칙으로 고친다
import {DOC,DOORN,BOX,REP,LOCK,grade,hintFor,DED,judge,CFG,PART} from './content.js?v=12';
export const fresh=()=>({found:{},keys:{},open:{front:0},shelf:0,rub:{},box:{},memo:[],cell:{},rep:{},ded:{},ok:{},lock:(PART||[]).map(()=>0),tries:0,last:null,res:null,hints:0,hint:'',ht:0,log:[],t:0,n:0});
export const st={S:fresh(),me:null,mates:new Map,host:null,on:false,group:0};
export let send=()=>{};export const setSend=f=>send=f;
/* 상태의 지문. 방장과 참가자의 것이 다르면 전체를 다시 받는다 */
export function sig(S){const o=x=>Object.keys(x).sort().map(k=>k+JSON.stringify(x[k])).join(),t=[o(S.open),o(S.keys),Object.keys(S.found).sort().join(),S.shelf,o(S.box),o(S.rub),o(S.cell),o(S.rep),Object.keys(S.ded).sort().join(),o(S.ok),S.memo.map(m=>m[1]).join(),S.lock,S.tries,S.res?1:0,S.hints].join('|');let h=2166136261;for(let i=0;i<t.length;i++)h=Math.imul(h^t.charCodeAt(i),16777619);return h>>>0}
/* 바뀌면 참을 돌려준다. who는 [번호, 이름], live는 지금 접속한 사람들의 번호 */
export function apply(S,o,who,live=[]){const [k,a,b,c]=o,nm=who?.[1]||'',say=(t,d)=>{S.log.push([S.t|0,nm,t,d||'']);if(S.log.length>60)S.log.shift()};
 if(S.res&&!['cell','memo','memox','door','box'].includes(k))return false;
 switch(k){
 case'find':{if(!Object.hasOwn(DOC,a)||S.found[a]||CFG.code[a])return false;S.found[a]=[nm,S.t|0];for(const q of [].concat(DOC[a].key||[]))S.keys[q]=1;say('f',a);return true}
 case'code':{if(!Object.hasOwn(CFG.code,a)||S.found[a]||String(b)!==CFG.code[a])return false;S.found[a]=[nm,S.t|0];for(const q of [].concat(DOC[a].key||[]))S.keys[q]=1;say('f',a);return true}
 case'door':{if(!Object.hasOwn(DOORN,a)||LOCK[a]&&!S.keys[a])return false;if(a==='tunnel'&&S.shelf<1||a==='gate'&&!('tunnel'in S.open))return false;const first=!(a in S.open);S.open[a]=b?1:0;if(first&&LOCK[a])say('d',a);return true}
 case'push':{if(!CFG.shelf||S.shelf>=1)return false;S.shelf=Math.min(1,S.shelf+Math.min(.12,+a||0));if(S.shelf>.995){S.shelf=1;say('s')}return true}
 case'rub':if(!CFG.rub.includes(a)||S.rub[a])return false;S.rub[a]=1;say('r',a);return true;
 case'box':if(!Object.hasOwn(BOX,a))return false;if(b)S.box[a]=1;else delete S.box[a];return true;
 case'ded':{const d=DED.find(d=>d.id===a);if(!d||S.ded[a]||!Array.isArray(b)||!d.open(S)||!b.every(x=>S.found[x])||judge(d,b)!==2)return false;S.ded[a]=[nm,S.t|0,b.slice(0,d.n)];if(d.fill){const q=REP.find(q=>q.id===d.fill);if(!S.lock[q.g]){S.rep[d.fill]=d.put||b.slice(0,d.n);S.ok={}}}say('w',a);return true}
 case'memo':{const t=String(a||'').replace(/\s+/g,' ').trim().slice(0,80);if(!t||S.memo.length>=40)return false;S.memo.push([nm,t]);return true}
 case'memox':if(!S.memo[a]||S.memo[a][1]!==b)return false;S.memo.splice(a,1);return true;
 case'cell':{const q=a+':'+b;if(c)S.cell[q]=c;else delete S.cell[q];return true}
 case'rep':{const q=REP.find(q=>q.id===a);if(!q||S.lock[q.g])return false}S.rep[a]=b??null;S.ok={};return true;
 case'ok':if(a)S.ok[who[0]]=1;else delete S.ok[who[0]];return true;
 case'submit':{if(S.tries>=5||!live.every(i=>S.ok[i]))return false;const g=grade(S.rep);S.tries++;S.ok={};S.last=g.n;g.part.forEach((v,i)=>{if(v)S.lock[i]=1});say('g',g.n);if(g.n===REP.length||S.tries>=5)S.res={n:g.n,by:g.by,solved:g.solved,t:S.t|0};return true}
 case'hint':{if(S.t-S.ht<120&&S.ht&&!b)return false;S.hint=hintFor(S);S.ht=S.t|0;S.hints++;say('h');return true}
 case'end':S.res={n:grade(S.rep).n,by:grade(S.rep).by,solved:grade(S.rep).solved,t:S.t|0,cut:1};return true}
 return false}
