import numpy as np,json,sys,pyoidn
from PIL import Image
L=np.nan_to_num(np.load('/tmp/lm.npy')).astype('f4');px=json.load(open('/tmp/lm.json'));S=L.shape[0]
from scipy.ndimage import distance_transform_edt
for x,y,w,h in px: # 문과 창이 뚫린 자리는 빛 값이 없으니 가까운 값으로 메운다
    c=L[y+2:y+h-2,x+2:x+w-2];z=c.sum(-1)<=0
    if z.any() and not z.all() and min(z.shape)>6:i=distance_transform_edt(z,return_distances=False,return_indices=True);L[y+2:y+h-2,x+2:x+w-2]=c[tuple(i)]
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
# 어두운 방은 빛 표본이 모자라 얼룩이 남는다. 어두울수록 같은 면 안에서 넓게 고른다
from scipy.ndimage import gaussian_filter as gf
YW=np.array([.25,.6,.15],'f4');o=np.maximum(o,0)
for x,y,w,h in px:
    sl=(slice(y+2,y+h-2),slice(x+2,x+w-2));c=o[sl]
    if min(c.shape[:2])<1:continue
    b1=gf(c,(6,6,0),mode='nearest');b2=gf(c,(18,18,0),mode='nearest');l=b2@YW
    if l.min()>.9:continue
    k1=np.clip((.90-l)/.45,0,1)[...,None];k2=np.clip((.32-l)/.22,0,1)[...,None];q=c*(1-k1)+b1*k1;q=q*(1-k2)+b2*k2
    g=(q@YW)[...,None];t=np.array([.80,1.02,1.22],'f4')*g;k3=.55*k2+.45*np.clip((.05-l)/.035,0,1)[...,None];o[sl]=q*(1-k3)+t*k3 # 어두운 곳의 붉고 푸른 얼룩은 옅은 하늘빛으로
O=pad(o,L);lum=O@np.array([.25,.6,.15],'f4')+1e-6
A,M=260.,9.;n=np.log1p(A*lum)/np.log1p(A*M);C=O/lum[...,None];C=1+(C-1)*.85;R=np.clip(C*n[...,None]+np.array([.010,.011,.015]),0,1)
s=np.where(R<.0031308,R*12.92,1.055*R**(1/2.4)-.055);s=s+np.random.default_rng(0).uniform(-.5,.5,s.shape[:2]+(1,))/255
im=Image.fromarray((np.clip(s,0,1)*255+.5).astype('u1')[::-1]);im.save('../tex/light.webp',quality=90,method=6)
if S>2048:im.resize((2048,2048),Image.LANCZOS).save('../tex/light_s.webp',quality=88,method=6)

d=json.load(open('../data/world.json'));d['big']=1;json.dump(d,open('../data/world.json','w'),ensure_ascii=False,separators=(',',':'))
