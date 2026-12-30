# 보이는 방만 그린 화면과 다 그린 화면을 견준다: python3 hole_test.py 횟수 '&stage=lodge'
import asyncio,random,sys
from playwright.async_api import async_playwright
JS='''async([N,seed])=>{const {D,me,cam,rd,scene,st,nodes,ground,hitFix,cull}=G;window.NR=1;let s=seed;const R=()=>(s=(s*1103515245+12345)&0x7fffffff)/0x7fffffff,g=rd.getContext(),W=rd.domElement.width,H=rd.domElement.height,a=new Uint8Array(W*H*4),b=new Uint8Array(W*H*4),bad=[];let n=0,ca=0,cb=0,ta=0,tb=0;const all=()=>{for(const o of scene.children)if(o.isGroup&&!o.userData.keep)o.visible=true;for(const k in nodes)nodes[k].visible=true};
const vis=[];scene.children.forEach(o=>{});
for(let t=0;t<N*30&&n<N;t++){const r=D.room[R()*D.room.length|0];const x=r.r[0]+R()*(r.r[2]-r.r[0]),z=r.r[1]+R()*(r.r[3]-r.r[1]),y=ground(x,z,r.y+.3);if(y<-50||Math.abs(y-r.y)>1.2)continue;const p={x,z};hitFix(p,y);if(Math.hypot(p.x-x,p.z-z)>.02)continue;if(r.id==='out'&&(Math.abs(x-12)>21||Math.abs(z+4)>25))continue;
 for(const d of D.door){const o=R()<.45;nodes['door:'+d.id].rotation.y=o?1.5:0}
 const rm=G.roomAt(x,y,z).id;cam.position.set(x,y+1.6,z);cam.rotation.set((R()-.5)*1.5,R()*6.283,0);cam.updateMatrixWorld();
 cull(cam.position,rm);rd.render(scene,cam);ca+=rd.info.render.calls;ta+=rd.info.render.triangles;g.readPixels(0,0,W,H,g.RGBA,g.UNSIGNED_BYTE,a);all();rd.render(scene,cam);cb+=rd.info.render.calls;tb+=rd.info.render.triangles;g.readPixels(0,0,W,H,g.RGBA,g.UNSIGNED_BYTE,b);
 let d=0;for(let i=0;i<a.length;i+=4)if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])>24)d++;n++;if(d>W*H*.0008)bad.push([rm,+x.toFixed(2),+y.toFixed(2),+z.toFixed(2),+cam.rotation.x.toFixed(2),+cam.rotation.y.toFixed(2),(d/W/H*100).toFixed(2)+'%',D.door.filter(d=>nodes['door:'+d.id].rotation.y).map(d=>d.id).join()]);if(n%40===0)await new Promise(r=>setTimeout(r))}
return{n,bad:bad.length,L:bad.slice(0,14),'그리는 삼각형 평균':[tb/n|0,ta/n|0],'호출 평균':[cb/n|0,ca/n|0]}}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport=dict(width=320,height=200));pg.on('pageerror',lambda e:print('ERR',e))
        await pg.goto(f'http://localhost:8300/index.html?test&mouse'+(sys.argv[2] if len(sys.argv)>2 else ''));await pg.wait_for_selector('#solo:visible',timeout=200000);await pg.fill('#name','시험');await pg.click('#solo');await pg.wait_for_function("G.mode==='play'",timeout=90000);await pg.wait_for_timeout(2500);r=await pg.evaluate(JS,[int(sys.argv[1]),7])
        L=r.pop('L');print(r);[print('  ',x) for x in L];await b.close()
asyncio.run(main())
