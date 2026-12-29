# 타일로 이어지는 질감과 그 요철(노멀) 그림
import numpy as np
from PIL import Image
S=512;OUT='../tex/'
def nz(seed,b,an=(1,1),n=S):
    r=np.random.default_rng(seed).standard_normal((n,n));f=np.fft.fft2(r)
    ky=np.fft.fftfreq(n)*n;kx=np.fft.fftfreq(n)*n;k=np.sqrt((kx[None,:]*an[0])**2+(ky[:,None]*an[1])**2)+1e-6
    a=np.where(k<1,0,k**-b);x=np.fft.ifft2(f*a).real;x-=x.mean();return x/x.std()
Y,X=np.mgrid[0:S,0:S]/S
def save(n,rgb,h=None,s=2.,q=84):
    Image.fromarray((np.clip(rgb,0,1)*255).astype('u1')).save(f'{OUT}{n}.jpg',quality=q)
    if h is not None:
        dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s
        N=np.stack([-dx,dy,np.ones_like(h)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
        Image.fromarray(((N*.5+.5)*255).astype('u1')).save(f'{OUT}{n}_n.jpg',quality=80)
def mix(a,b,t):t=np.clip(t,0,1)[...,None];return np.array(a)*(1-t)+np.array(b)*t
def g(v):return np.repeat(v[...,None],3,-1)
# 마루: 세로 널 6장, 길이 어긋남
def plank():
    n=6;col=np.floor(X*n).astype(int);off=np.array([.1,.55,.3,.8,.0,.62])[col];yy=(Y+off)%1;row=np.floor(yy*2).astype(int);idv=(col*7+row*13)%11/11
    gr=nz(1,1.5,(.06,1))+.5*nz(2,1.1,(.03,1));gr2=np.roll(gr,37,0)
    gg=np.where((col+row)%2,gr,gr2);c=mix((.34,.20,.115),(.55,.36,.21),.5+gg*.17+(idv-.5)*.55)
    ex=np.minimum((X*n)%1,1-(X*n)%1)/n*S;ey=np.minimum((yy*2)%1,1-(yy*2)%1)/2*S;e=np.minimum(ex,ey);k=np.clip(e/2.2,0,1)
    wear=nz(5,1.8);c*=(1+wear*.05)[...,None];c*=(.25+.75*k)[...,None];save('plank',c,k*.9+gg*.05,1.6)
plank()
gr=nz(11,1.6,(.07,1))+.6*nz(12,1.2,(.03,1))+.25*nz(13,.8,(.05,1));save('wood',mix((.42,.27,.16),(.74,.53,.35),.5+gr*.17),gr*.12,1.2)
p=nz(21,1.7);q=nz(22,.7);st=nz(23,2.2);save('plaster',g(.84+p*.018+q*.012)*mix((1,1,1),(.86,.80,.70),(st-1.2)*.22),q*.16+p*.1,1.3)
# 벽지: 옅은 무늬 줄
u=(X*8)%1;v=(Y*8+np.floor(X*8)%2*.5)%1;d=np.hypot((u-.5)*1.5,v-.5);pet=np.cos(np.arctan2(v-.5,(u-.5)*1.5)*4)*.06+.2
m=np.clip((pet-d)*40,0,1)*.6+np.clip(1-np.abs(u-.02)*60,0,1)*.4;save('paper',mix((.80,.77,.68),(.62,.60,.50),m*.8+st*.06+p*.03),q*.05,.8)
c=nz(31,1.6);f=nz(32,.5);cr=np.abs(nz(33,1.9));crack=np.clip(1-cr*28,0,1)*(nz(34,2)>.7);save('concrete',g(.58+c*.055+f*.022)-g(crack*.25),c*.35+f*.2-crack*1.2,1.4)
t=4;ex=np.minimum((X*t)%1,1-(X*t)%1);ey=np.minimum((Y*t)%1,1-(Y*t)%1);e=np.clip(np.minimum(ex,ey)*S/t/3,0,1);idt=(np.floor(X*t)*3+np.floor(Y*t)*5)%7/7
save('tile',(g(.80+p*.02+idt*.05)*(.45+.55*e)[...,None]),e*1.4+p*.05,1.4)
w=np.sin(X*S*np.pi/4)*np.sin(Y*S*np.pi/4);save('fabric',g(.74+w*.09+p*.045+f*.04),w*.25,1)
sc=nz(41,.9,(.02,1));ru=np.clip((nz(42,1.6)-1.1)*1.3,0,1);save('metal',mix((.70,.71,.71),(.45,.27,.15),ru)+g(sc*.022),ru*.8+sc*.05,1)
sn=nz(51,1.9);sp=nz(52,.4);save('snow',mix((.86,.89,.94),(1,1,1),.6+sn*.25+sp*.1),sn*1.6+sp*.12,1.3)
r=12;row=np.floor(Y*r).astype(int);xx=(X*6+(row%2)*.5)%6;ex=np.minimum(xx%1,1-xx%1)/6;fy=(Y*r)%1;ey=np.minimum(fy,1-fy)/r;e=np.clip(np.minimum(ex,ey)*S/3.4-.5,0,1);idb=((np.floor(xx)*17+row*31)%13)/13
save('brick',mix((.66,.62,.57),mix((.40,.20,.15),(.60,.34,.25),idb+p*.12),e)*(1+f*.05)[...,None],e*1.5+f*.12,1.4)
save('plain',g(.90+p*.012+f*.012),f*.04,.6)
# 책장에 꽂힌 책
rng=np.random.default_rng(7);im=np.zeros((S,S,3));hh=np.zeros((S,S))
pal=[(.35,.12,.10),(.13,.22,.31),(.16,.27,.18),(.45,.34,.18),(.62,.56,.45),(.22,.17,.14),(.36,.30,.36),(.50,.42,.30),(.12,.14,.18)]
for rr in range(2):
    x=0;y0=rr*S//2
    while x<S:
        w_=int(rng.integers(12,34));w_=min(w_,S-x) if S-x>12 else S-x;ht=int(rng.integers(int(S*.36),int(S*.47)));c=np.array(pal[rng.integers(len(pal))])*rng.uniform(.8,1.25)
        yb=y0+S//2;sh=np.sin(np.linspace(.25,np.pi-.25,w_))[None,:,None]**.6
        im[yb-ht:yb,x:x+w_]=c*(.45+.6*sh);hh[yb-ht:yb,x:x+w_]=sh[...,0]*2
        if w_>15:
            for ly in (.12,.17,.75):
                a=yb-int(ht*(1-ly));im[a:a+2,x+2:x+w_-2]=(.75,.62,.35)
            a=yb-int(ht*.7);b=yb-int(ht*.42);cx=x+w_//2
            for yy in range(a,b,7):im[yy:yy+4,cx-3:cx+3]=(.78,.70,.5)
        x+=w_
save('books',im*(1+.05*p)[...,None],hh,1)
