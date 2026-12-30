# 모든 면을 네모 격자 조각(patch)으로 만든다. 조각마다 빛 지도 자리를 하나씩 받는다.
import numpy as np,math,json,os
MAP=os.environ.get('MAP','obs');_s='' if MAP=='obs' else '_'+MAP
DEC=json.load(open(f'decal{_s}.json'));GEO=json.load(open(f'decal_geo{_s}.json'))
SUN=dict(el=15,az=238,e=6.5,c=(1,.66,.36),sky=(.42,.58,.95),s=1.0);LAMPS=[] # 빛: 해와 하늘, 켜져 있는 등 (x,y,z,세기,색,크기)
CONT=[];WIN=[];LINKS=[];BLD={};VTOP={};P=[];COL=[];FLOOR=[];RAMP=[];ITEM={};DOOR=[];ROOM=[];NODE={};LIGHT=[]
class S:chunk='base';M=np.eye(4);dens=1.0;node=None
def mat(x=0,y=0,z=0,ry=0,rx=0,rz=0):
    a,b,c=[math.radians(q) for q in(rx,ry,rz)];ca,sa,cb,sb,cc,sc=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(c),math.sin(c)
    X=np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]]);Y=np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]]);Z=np.array([[cc,-sc,0],[sc,cc,0],[0,0,1]])
    m=np.eye(4);m[:3,:3]=Y@X@Z;m[:3,3]=(x,y,z);return m
class at:
    def __init__(s,x=0,y=0,z=0,ry=0,rx=0,rz=0,chunk=None,node=None,dens=None):s.m=mat(x,y,z,ry,rx,rz);s.c=chunk;s.n=node;s.d=dens
    def __enter__(s):
        s.o=(S.M,S.chunk,S.node,S.dens);S.M=S.M@s.m
        if s.c:S.chunk=s.c
        if s.n:S.node=s.n
        if s.d:S.dens=s.d
    def __exit__(s,*a):S.M,S.chunk,S.node,S.dens=s.o
def tp(p):p=np.asarray(p,float);return p@S.M[:3,:3].T+S.M[:3,3]
SC=dict(plank=1.5,wood=1.1,plaster=2.6,paper=1.5,concrete=2.4,tile=1.2,fabric=.7,metal=1.6,snow=5,brick=1.45,books=.72,plain=1.5)
rng=np.random.default_rng(1)
def patch(G,w,h,m,t=(1,1,1),smooth=False,uv=None,dens=1.0,emit=0,nob=0,swap=0,su=None,sv=None,drop=None):
    """G[i,j]: i는 v방향, j는 u방향 (바깥에서 볼 때 u 오른쪽, v 위)"""
    G=tp(np.asarray(G,float));nv,nu=G.shape[0]-1,G.shape[1]-1
    if uv is None:
        s=SC[m];o=rng.uniform(0,1,2) if m not in('books','brick','tile') else np.zeros(2);u=(np.linspace(0,1,nu+1) if su is None else np.asarray(su))*w/s+o[0];v=(np.linspace(0,1,nv+1) if sv is None else np.asarray(sv))*h/s+o[1];U=np.stack(np.meshgrid(u,v),-1)
        if swap:U=U[...,::-1]
    else:
        a,b,c,d=uv;U=np.stack(np.meshgrid(np.linspace(a,c,nu+1),np.linspace(b,d,nv+1)),-1)
    if smooth:
        du=np.gradient(G,axis=1);dv=np.gradient(G,axis=0);
        if np.allclose(G[:,0],G[:,-1],atol=1e-5):
            e=(G[:,1]-G[:,-2])/2;du[:,0]=e;du[:,-1]=e
        N=np.cross(du,dv);l=np.linalg.norm(N,axis=-1,keepdims=True);bad=(l[...,0]<1e-9);N/=np.maximum(l,1e-9)
        for i in(0,-1):
            if bad[i].any():N[i]=N[1 if i==0 else -2].mean(0);N[i]/=np.maximum(np.linalg.norm(N[i],axis=-1,keepdims=True),1e-9)
    else:N=None
    P.append(dict(G=G,U=U,N=N,w=max(w,.02),h=max(h,.02),m=m,t=t,c=S.chunk,n=S.node,d=dens*S.dens,e=emit,nob=nob,su=su,sv=sv,drop=drop))
def quad(a,b,c,d,m,t=(1,1,1),**k): # 왼아래, 오른아래, 오른위, 왼위
    a,b,c,d=[np.array(q,float) for q in(a,b,c,d)];patch([[a,b],[d,c]],np.linalg.norm(b-a),np.linalg.norm(d-a),m,t,**k)
def box(x0,y0,z0,x1,y1,z1,m,t=(1,1,1),skip='',mats=None,**k):
    f=dict(s=((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)),n=((x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0)),e=((x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1)),w=((x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)),t=((x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)),b=((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)))
    for q,v in f.items():
        if q in skip:continue
        mm,tt=(mats or {}).get(q,(m,t));kk=dict(k)
        if mm=='wood' and np.linalg.norm(np.array(v[1])-v[0])>np.linalg.norm(np.array(v[3])-v[0]):kk['swap']=1
        quad(*v,mm,tt,**kk)
def lathe(prof,m,t=(1,1,1),n=16,a0=0,a1=360,**k): # prof: 아래에서 위로 (r,y)
    prof=np.array(prof,float);A=np.radians(np.linspace(a0,a1,n+1));G=np.array([[(r*math.sin(a),y,r*math.cos(a)) for a in A] for r,y in prof])
    L=np.linalg.norm(np.diff(prof,axis=0),axis=1).sum();patch(G,max(prof[:,0])*math.radians(a1-a0),L,m,t,smooth=True,**k)
def cyl(r,y0,y1,m,t=(1,1,1),n=14,top=1,bot=0,r2=None,**k):
    r2=r if r2 is None else r2;lathe([(r,y0),(r2,y1)],m,t,n,**k)
    A=np.linspace(0,2*math.pi,n+1)
    if top:patch(np.array([[(r2*q*math.sin(a),y1,r2*q*math.cos(a)) for a in A] for q in(1,.0001)]),r2*3,r2,m,t,**k)
    if bot:patch(np.array([[(r*q*math.sin(-a),y0,r*q*math.cos(-a)) for a in A] for q in(1,.0001)]),r*3,r,m,t,**k)
def rod(a,b,r,m,t=(1,1,1),n=8,r2=None,**k): # a에서 b로 가는 막대
    a=np.array(a,float);b=np.array(b,float);d=b-a;L=np.linalg.norm(d);d/=L;u=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u)
    r2=r if r2 is None else r2;A=np.linspace(0,2*math.pi,n+1);ring=lambda c,q:[c+q*(u*math.cos(x)+v*math.sin(x)) for x in A]
    patch(np.array([ring(a,r),ring(b,r2)]),2*math.pi*max(r,r2),L,m,t,smooth=True,**k)
    patch(np.array([ring(b,r2),ring(b,.0001)]),r2*3,r2,m,t,**k);patch(np.array([ring(a,.0001),ring(a,r)]),r*3,r,m,t,**k)
def tube(pts,r,m,t=(1,1,1),n=6,**k):
    pts=np.array(pts,float);T=np.gradient(pts,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);u=np.cross(T[0],(0,1,0) if abs(T[0][1])<.9 else(1,0,0));u/=np.linalg.norm(u);R=[]
    for p,d in zip(pts,T):
        u=u-d*u.dot(d);u/=np.linalg.norm(u);v=np.cross(d,u);R.append([p+r*(u*math.cos(a)+v*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)])
    patch(np.array(R),2*math.pi*r,np.linalg.norm(np.diff(pts,axis=0),axis=1).sum(),m,t,smooth=True,**k)
TRANS={'blood_pool','blood_smear','blood_drop','blood_hand','outline','scrape','clock','dial'}
def dec(name,w,h=None,**k): # 지금 자리의 +z를 보는 그림 한 장
    a,b,c,d=DEC[name];g=GEO[name]
    if h is None:h=w*(g[3]-g[1])/(g[2]-g[0])
    patch([[(-w/2,-h/2,0),(w/2,-h/2,0)],[(-w/2,h/2,0),(w/2,h/2,0)]],w,h,'decal',uv=(a,b,c,d),dens=k.pop('dens',1.6),**k);P[-1]['tr']=name in TRANS
def flat(name,x,y,z,w,ry=0,h=None,**k): # 바닥이나 책상에 눕힌 그림
    with at(x,y,z,ry):
        with at(rx=-90):dec(name,w,h,**k)
def wallpic(name,x,y,z,ry,w,fr=(.2,.12,.07),h=None,d=.035):
    a,b,c,e=GEO[name];h=h or w*(e-b)/(c-a)
    with at(x,y,z,ry):
        if fr:
            f=.035
            for q in((-w/2-f,-h/2-f,w/2+f,-h/2),(-w/2-f,h/2,w/2+f,h/2+f),(-w/2-f,-h/2,-w/2,h/2),(w/2,-h/2,w/2+f,h/2)):box(q[0],q[1],-.025,q[2],q[3],d,'wood',fr,skip='n')
        with at(z=d*.5 if fr else .012):dec(name,w,h)
def struct(f): # 벽, 바닥, 문처럼 건물을 이루는 면에 표시
    def g(*a,**k):
        n=len(P);f(*a,**k)
        for p in P[n:]:p['st']=1
    return g
def solid(x0,z0,x1,z1,y0=0,y1=2): # 지금 자리 기준의 부딪히는 상자
    q=tp([(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)]);a=q.min(0);b=q.max(0);COL.append([round(float(v),3) for v in(a[0],a[2],b[0],b[2],a[1],b[1])])
def item(id,x,y,z,r=.25,box=None):
    p=tp([(x,y,z)])[0];ITEM[id]=dict(p=[round(float(v),3) for v in p],r=r)
    if box:ITEM[id]['b']=box
def cont(id,o,s,c,r,baked=1): # 여닫는 것. o 기준점, s 열릴 때 움직이는 길이, c 손이 닿는 곳. baked=1이면 열린 모습으로 빛을 굽는다
    o,c=tp([o,c]);s=tp([s])[0]-tp([(0,0,0)])[0];CONT.append(dict(id=id,o=[round(float(v),4) for v in o],s=[round(float(v),4) for v in s],p=[round(float(v),3) for v in c],r=r,b=baked))
class part: # 여닫는 조각 안에서 그린다
    def __init__(s,id):s.a=at(node='c:'+id)
    def __enter__(s):s.a.__enter__()
    def __exit__(s,*a):s.a.__exit__(*a)
PAPERS=dict(letter=.17,note=.14,receipt=.09,form1=.17,form2=.17,envelope=.2,news=.22,openbook=.28,memo=.12)
def pull(id,x0,x1,y0,y1,z,d,t,put=None,knob=1,sl=.27): # 앞판이 z에 오는 서랍. put=(단서, 그림)
    cont(id,((x0+x1)/2,y0,z),(0,0,sl),((x0+x1)/2,(y0+y1)/2,z+sl),max(.1,min(x1-x0,.5)*.42))
    with part(id):
        a,b=z+sl-min(d,.36),z+sl;box(x0,y0,b,x1,y1,b+.02,'wood',t);u,v=x0+.012,x1-.012;T=tuple(q*.8 for q in t);h=y0+max(.05,(y1-y0)*.72)
        box(u,y0+.008,a,v,y0+.018,b,'wood',T,skip='swe');box(u,y0+.018,a,u+.01,h,b,'wood',T,skip='sb');box(v-.01,y0+.018,a,v,h,b,'wood',T,skip='sb');box(u+.01,y0+.018,a,v-.01,h,a+.01,'wood',T,skip='bwe')
        xs=((x0+x1)/2,) if x1-x0<.6 else (x0+(x1-x0)*.25,x0+(x1-x0)*.75)
        for x in xs:rod((x-.04,(y0+y1)/2,b+.032),(x+.04,(y0+y1)/2,b+.032),.008,'metal',(.85,.66,.32),n=6)
        if put:
            i,pic=put;cx,cz=(x0+x1)/2,(a+b)/2+.03
            if pic=='key':
                with at(cx,y0+.022,cz,25):
                    tube([(.02*math.cos(q),.003,.02*math.sin(q)) for q in np.linspace(0,6.28,13)],.004,'metal',(.85,.66,.32),5);rod((.02,.003,0),(.075,.003,0),.004,'metal',(.85,.66,.32),n=5);box(-.075,0,-.014,-.025,.004,.014,'plain',(.86,.80,.62))
            elif pic=='prot':
                with at(cx+.02,y0+.02,cz+.05):
                    a_=np.radians(np.linspace(-90,90,25));G=np.array([[(.105*q*math.sin(t_),.004,-.105*q*math.cos(t_)) for t_ in a_] for q in(1,.001)]);patch(G,.33,.1,'plain',(.95,.80,.35));box(-.105,0,0,.105,.004,.016,'plain',(.95,.80,.35))
            elif pic!='none':flat(pic,cx,y0+.022,cz,min(PAPERS[pic],x1-x0-.06),6,dens=1.2)
            item(i,cx,y0+.05,cz,.13,id)
