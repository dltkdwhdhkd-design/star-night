# 만든 물건 사진을 다듬어 img/ 에 넣는다: python3 props_post.py 폴더
import sys,os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
A=sys.argv[1];O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../img');r=np.random.default_rng(5)
SKIP={'o1_flask','o1_rope','o1_stove','o2_lamp','o2_proj','o2_reel'} # 이것은 받은 그림을 쓴다
def grain(a,s,k=1):
    h,w=a.shape[:2];n=np.asarray(Image.fromarray(r.normal(128,40,(h//k+1,w//k+1)).clip(0,255).astype('uint8')).resize((w,h),3),float)-128;return a+n[...,None]*s
for f in sorted(os.listdir(A)):
    n=f[:-5]
    if not f.endswith('.webp') or n in SKIP:continue
    m=Image.open(f'{A}/{f}').convert('RGB');w,h=m.size
    if n.startswith('film'):
        m=m.filter(ImageFilter.GaussianBlur(.9));a=np.asarray(m,float);g=(a@[.36,.5,.14])[...,None];g=255*(g/255)**(.62 if n!='film1' else .85);y,x=np.mgrid[0:h,0:w];v=1-.55*(((x/w-.5)**2+(y/h-.5)**2)*2)[...,None];g=grain(g*v,.24)
        a=g*np.array([1.03,1.0,.93]);m=Image.fromarray(a.clip(0,255).astype('uint8'));d=ImageDraw.Draw(m)
        for i in range(9):
            q=int(r.integers(0,w));y0=int(r.integers(0,h));d.line((q,y0,q+int(r.integers(-3,3)),y0+int(r.integers(30,200))),fill=(120,118,110),width=1)
        S=Image.new('RGB',(w+96,h+22),(14,12,11));S.paste(m,(48,11));d=ImageDraw.Draw(S)
        for k in range(4):
            for X in(12,w+60):d.rounded_rectangle((X,18+k*(h+22)//4+40,X+24,18+k*(h+22)//4+72),5,fill=(226,222,210))
        m=S;n='f2_'+n[-1]
    elif n in('o1_shed','o1_ice1','o1_ice2'):
        m=m.filter(ImageFilter.GaussianBlur(1.1 if n=='o1_shed' else .5));a=np.asarray(m,float);a=grain(a,.22 if n=='o1_shed' else .10)*[1.03,1,.95]+(6 if n=='o1_shed' else 0);m=Image.fromarray(a.clip(0,255).astype('uint8'))
    m.save(f'{O}/{n}.webp',quality=82);print(n,m.size,os.path.getsize(f'{O}/{n}.webp')//1024,'KB')
