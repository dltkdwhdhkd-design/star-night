import numpy as np,json,sys,pyoidn
from PIL import Image
L=np.nan_to_num(np.load('/tmp/lm.npy')).astype('f4');px=json.load(open('/tmp/lm.json'));S=L.shape[0]
def pad(I,small=None):
    O=np.zeros_like(I)
    for x,y,w,h in px:
        m=I[y+2:y+h-2,x+2:x+w-2]
        if small is not None and min(m.shape[:2])<5:m=np.broadcast_to(small[y+2:y+h-2,x+2:x+w-2].mean((0,1)),m.shape)*.6+m*.4
        O[y:y+h,x:x+w]=np.pad(m,((2,2),(2,2),(0,0)),'edge')
    return O
a=np.ascontiguousarray(pad(L));o=np.zeros_like(a)
with pyoidn.Device() as d:
    d.commit()
    with pyoidn.Filter(d,pyoidn.OIDN_FILTER_TYPE_RT_LIGHTMAP) as f:
        f.set_image('color',a,pyoidn.OIDN_FORMAT_FLOAT3);f.set_image('output',o,pyoidn.OIDN_FORMAT_FLOAT3);f.commit();f.execute()
    print(d.get_error())
O=pad(np.maximum(o,0),L);lum=O@np.array([.25,.6,.15],'f4')+1e-6
A,M=260.,9.;n=np.log1p(A*lum)/np.log1p(A*M);C=O/lum[...,None];C=1+(C-1)*.85;R=np.clip(C*n[...,None]+np.array([.010,.011,.015]),0,1)
s=np.where(R<.0031308,R*12.92,1.055*R**(1/2.4)-.055);s=s+np.random.default_rng(0).uniform(-.5,.5,s.shape[:2]+(1,))/255
im=Image.fromarray((np.clip(s,0,1)*255+.5).astype('u1')[::-1]);im.save('../tex/light.webp',quality=90,method=6)
if S>2048:im.resize((2048,2048),Image.LANCZOS).save('../tex/light_s.webp',quality=88,method=6)

d=json.load(open('../data/world.json'));d['big']=1;json.dump(d,open('../data/world.json','w'),ensure_ascii=False,separators=(',',':'))
