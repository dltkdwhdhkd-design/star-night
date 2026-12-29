import asyncio
from playwright.async_api import async_playwright
JS='''()=>{const {st,D,ground,hitFix,blocked,me,cam}=G;for(const k of ['office','boiler','kang','dark','study','tunnel','dome'])st.S.keys[k]=1;for(const d of D.door)st.S.open[d.id]=1;const bad=[];
for(const id in D.item){st.S.shelf=id==='shelf'?0:1;const p=D.item[id].p;let ok=0,n=0,got={};for(let a=0;a<24;a++)for(const r of [.8,1.2,1.6,2]){const x=p[0]+Math.cos(a*Math.PI/12)*r,z=p[2]+Math.sin(a*Math.PI/12)*r;for(const y0 of [p[1]-1.2,p[1]+.1,p[1]-1.7]){const g=ground(x,z,y0);if(g<-50||Math.abs(p[1]-g-1.6)>1.68)continue;const q={x,z};hitFix(q,g);if(Math.hypot(q.x-x,q.z-z)>.02)continue;const e={x,y:g+1.6,z};if(blocked(e,{x:p[0],y:p[1],z:p[2]}))continue;const dx=p[0]-x,dy=p[1]-e.y,dz=p[2]-z,l=Math.hypot(dx,dz);if(Math.hypot(l,dy)>2.4)continue;cam.position.set(x,e.y,z);cam.rotation.set(Math.atan2(dy,l),Math.atan2(-dx,-dz),0);cam.updateMatrixWorld();G.aim();n++;const t=G.tgt;if(t?.id===id)ok++;else got[t?.id]=(got[t?.id]||0)+1;break}}if(ok<n*.8||n<3)bad.push([id,ok,n,JSON.stringify(got)])}return bad}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport=dict(width=420,height=260));pg.on('pageerror',lambda e:print('ERR',e))
        await pg.goto('http://localhost:8123/index.html?test&mouse');await pg.wait_for_selector('#solo:visible',timeout=200000);await pg.fill('#name','시험');await pg.click('#solo');await pg.wait_for_function("window.G&&G.mode==='play'",timeout=60000);await pg.evaluate('window.NR=1');await pg.wait_for_timeout(1500)
        # 걸어서 현관까지, 문 열고 들어가기
        await pg.evaluate("G.me.x=11;G.me.yaw=0;G.me.pit=0");await pg.keyboard.down('w');await pg.wait_for_function("G.me.z<13",timeout=60000);await pg.keyboard.up('w');print('현관 앞',await pg.evaluate("[G.me.x,G.me.y,G.me.z].map(v=>+v.toFixed(2)).join()"),await pg.evaluate("document.getElementById('act').textContent"))
        await pg.keyboard.press('e');await pg.wait_for_function("G.st.S.open.front",timeout=9000);await pg.keyboard.down('w');await pg.wait_for_function("G.me.z<10.9",timeout=60000);await pg.keyboard.up('w');print('안으로 들어감')
        # 계단 오르기
        await pg.evaluate("Object.assign(G.me,{x:14.5,y:0,z:1,yaw:Math.PI/2})");await pg.keyboard.down('w');await pg.wait_for_function("G.me.x<8",timeout=90000);await pg.keyboard.up('w');print('2층 높이',await pg.evaluate("G.me.y.toFixed(2)"))
        await pg.evaluate("G.st.S.open.stair=1;Object.assign(G.me,{x:23.2,y:3.2,z:6.8,yaw:Math.PI})");await pg.keyboard.down('w');await pg.wait_for_function("G.me.z>11.3",timeout=90000);await pg.keyboard.up('w');print('옥상 높이',await pg.evaluate("G.me.y.toFixed(2)"))
        # 선반 밀기
        await pg.evaluate("Object.assign(G.me,{x:20.95,y:0,z:1.9,yaw:0,pit:-.2})");await pg.wait_for_timeout(1200);print(await pg.evaluate("document.getElementById('act').textContent"));await pg.keyboard.down('e');await pg.wait_for_function("G.host.G[1].S.shelf>=1",timeout=60000);await pg.keyboard.up('e');print('선반 밀림',await pg.evaluate("G.host.G[1].S.t.toFixed(0)"))
        for r in await pg.evaluate(JS):print('겨냥',r)
asyncio.run(main())
