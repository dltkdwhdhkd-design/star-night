# 처음부터 끝까지 걸어서 풀 수 있는지: 닿는 곳을 채워 보고, 얻은 열쇠로 문을 열어 가며 되풀이한다
import asyncio,sys
from playwright.async_api import async_playwright
JS='''()=>{const {st,D,ground,hitFix,blocked,me}=G,log=[];const free=(x,z,y)=>{const p={x,z};hitFix(p,y);return Math.hypot(p.x-x,p.z-z)<.03};
let Q=[[Math.round(me.x*4)/4,me.y,Math.round(me.z*4)/4]],seen=new Map;const K=(x,y,z)=>x.toFixed(2)+','+z.toFixed(2)+','+Math.round(y/1.2);
const codes={keybox:'1983',safe:'1114'};let left=Object.keys(D.item);const got=[];
for(let round=0;round<14;round++){Q=[[Math.round(me.x*4)/4,me.y,Math.round(me.z*4)/4]];seen=new Map;let n=0;while(Q.length&&n<90000){const [x,y,z]=Q.pop(),k=K(x,y,z);if(seen.has(k))continue;const g=ground(x,z,y+.02);if(g<-50||g<y-.8)continue;if(!free(x,z,g))continue;seen.set(k,[x,g,z]);n++;for(const [a,b] of [[.25,0],[-.25,0],[0,.25],[0,-.25]])Q.push([x+a,g,z+b])}
 const pts=[...seen.values()];let ch=0;const near=(p,l)=>pts.find(q=>{const e={x:q[0],y:q[1]+1.6,z:q[2]},d=Math.hypot(e.x-p[0],e.y-p[1],e.z-p[2]);return d<l&&p[1]-e.y<1.7&&p[1]-e.y>-1.95&&!blocked(e,{x:p[0],y:p[1],z:p[2]})});
 for(const d of D.door){if(st.S.open[d.id])continue;const c=[d.p[0]+(d.ax==='x'?d.w/2:0),d.p[1]+1.1,d.p[2]+(d.ax==='z'?d.w/2:0)];st.S.open[d.id]=1;const q=near(c,2.0);delete st.S.open[d.id];if(!q)continue;const L={office:1,boiler:1,kang:1,dark:1,study:1,tunnel:1,dome:1};if(L[d.id]&&!st.S.keys[d.id])continue;if(d.id==='tunnel'&&st.S.shelf<1||d.id==='gate'&&!('tunnel'in st.S.open))continue;st.S.open[d.id]=1;ch=1;log.push(round+' 문 '+d.id)}
 for(const b of D.box)if(!st.S.box[b.id]&&near(b.p,2.3)){st.S.box[b.id]=1;ch=1}
 for(const id of [...left]){if(D.item[id].b&&!st.S.box[D.item[id].b])continue;const q=near(D.item[id].p,2.4);if(!q)continue;left=left.filter(a=>a!==id);ch=1;got.push(id);log.push(round+' '+id);if(id==='shelf')st.S.shelf=1;else st.S.found[id]=['t',0];for(const k of [].concat(G.DOC[id]?.key||[]))st.S.keys[k]=1}
 log.push(round+' 칸 '+n);if(!ch)break}log.push('못 연 서랍 '+D.box.filter(b=>!st.S.box[b.id]).map(b=>b.id));return{left,log,got:got.length}}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport=dict(width=480,height=300))
        pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:m.type=='error' and print('C',m.text[:200]))
        await pg.goto('http://localhost:8123/index.html?test');await pg.wait_for_selector('#solo:visible',timeout=120000);await pg.fill('#name','시험');await pg.click('#solo');await pg.wait_for_function("window.G&&G.mode==='play'",timeout=60000)
        await pg.evaluate("import('/js/content.js').then(m=>{G.DOC=m.DOC})");r=await pg.evaluate(JS);print('\n'.join(r['log']));print('못 간 곳',r['left'],'찾은 수',r['got'])
        docs=await pg.evaluate("Object.keys(G.DOC).filter(k=>!G.D.item[k])");print('현장에 없는 글',docs)
asyncio.run(main())
