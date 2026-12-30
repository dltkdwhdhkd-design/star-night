from kit import *
import sys
W=(1,1,1)
def c(*a):return tuple(a)
OAK=c(.78,.66,.52);DK=c(.42,.30,.22);BLK=c(.13,.13,.14);IRON=c(.34,.35,.37);CRM=c(.93,.89,.80);BRASS=c(.85,.66,.32);GRN=c(.36,.44,.38)
BR=('brick',c(.92,.90,.88));WHITE=('plaster',c(.95,.94,.92))
H1,H2=0,3.2
WALLS=[]
@struct
def wall(ax,k,a0,a1,y0,y1,neg,pos,op=(),t=.16,chunk=None,cap=0,yy=()):
    """ax='x': x방향으로 뻗고 z=k. neg는 z가 작은 쪽 마감, pos는 큰 쪽 마감. 한쪽 면은 구멍 뚫린 한 장으로 만들어 이음매가 없다"""
    op=sorted(op);WALLS.append((ax,k,a0,a1,y0,y1,neg,pos,t,chunk));us=sorted({a0,a1,*[v for o in op for v in o[:2]]});ys=sorted({y0,y1,*yy,*[min(max(v,y0),y1) for o in op for v in o[2:]]})
    def P3(a,y,o):return (a,y,k+o) if ax=='x' else (k+o,y,a)
    with at(chunk=chunk):
        for sd,(m,tt) in((-1,neg),(1,pos)):
            uu=us if (ax=='x')==(sd>0) else us[::-1];L=a1-a0;Hh=y1-y0
            G=np.array([[P3(a,y,sd*t/2) for a in uu] for y in ys]);dr=np.array([[any(o[0]<(uu[i]+uu[i+1])/2<o[1] and o[2]<(ys[j]+ys[j+1])/2<o[3] for o in op) for i in range(len(uu)-1)] for j in range(len(ys)-1)])
            patch(G,L,Hh,m,tt,su=[abs(a-uu[0])/L for a in uu],sv=[(y-y0)/Hh for y in ys],drop=dr)
        def q(a,b_,c_,d,mt=WHITE):quad(a,b_,c_,d,*mt)
        h=t/2
        for a,b_,ya,yb in op:
            if ax=='x':
                q((a,ya,k+h),(a,ya,k-h),(a,yb,k-h),(a,yb,k+h));q((b_,ya,k-h),(b_,ya,k+h),(b_,yb,k+h),(b_,yb,k-h));q((a,yb,k-h),(b_,yb,k-h),(b_,yb,k+h),(a,yb,k+h))
                if ya>y0+.01:q((a,ya,k+h),(b_,ya,k+h),(b_,ya,k-h),(a,ya,k-h))
            else:
                q((k-h,ya,a),(k+h,ya,a),(k+h,yb,a),(k-h,yb,a));q((k+h,ya,b_),(k-h,ya,b_),(k-h,yb,b_),(k+h,yb,b_));q((k-h,yb,a),(k+h,yb,a),(k+h,yb,b_),(k-h,yb,b_))
                if ya>y0+.01:q((k-h,ya,b_),(k+h,ya,b_),(k+h,ya,a),(k-h,ya,a))
        if cap:
            if ax=='x':quad((a0,y1,k+h),(a1,y1,k+h),(a1,y1,k-h),(a0,y1,k-h),*pos)
            else:quad((k-h,y1,a1),(k+h,y1,a1),(k+h,y1,a0),(k-h,y1,a0),*pos)
    cuts=[a0]+[v for o in op if o[2]<=y0+.01 or min(abs(o[2]),abs(o[2]-globals().get('F2',0)))<.02 for v in o[:2]]+[a1]
    for i in range(0,len(cuts),2):
        if cuts[i+1]-cuts[i]>.01:
            if ax=='x':solid(cuts[i],k-t/2,cuts[i+1],k+t/2,y0,y1)
            else:solid(k-t/2,cuts[i],k+t/2,cuts[i+1],y0,y1)
@struct
def corners():
    """ㄱ자로 만나는 벽의 바깥 모서리를 메운다"""
    pts={(round(w[2 if e else 3] if w[0]=='x' else w[1],3),round(w[1] if w[0]=='x' else w[2 if e else 3],3)) for w in WALLS for e in(0,1)};n=0
    for x,z in sorted(pts):
        for lo in(-.2,3.2,6.3):
            hi={-.2:3.2,3.2:6.3,6.3:9}[lo];D={}
            for w in WALLS:
                ax,k,a0,a1,y0,y1=w[:6]
                if y1<=lo+.35 or y0>=hi-.35:continue
                u,v=(x,z) if ax=='x' else (z,x)
                if abs(v-k)>.02 or u<a0-.02 or u>a1+.02:continue
                if a1>u+.02:D['E' if ax=='x' else 'S']=w
                if a0<u-.02:D['W' if ax=='x' else 'N']=w
            if len(D)!=2 or set(D) in({'E','W'},{'N','S'}):continue
            wx=D.get('E') or D.get('W');wz=D.get('N') or D.get('S');sx=-1 if 'E' in D else 1;sz=-1 if 'S' in D else 1 # 비어 있는 쪽
            y0=min(wx[4],wz[4]);y1=max(wx[5],wz[5]);X=wz[1]+sx*wz[8]/2;Z=wx[1]+sz*wx[8]/2;mx=wz[7] if sx>0 else wz[6];mz=wx[7] if sz>0 else wx[6]
            with at(chunk=wx[9]):
                a,b_=(z,Z) if sx<0 else (Z,z)
                if a>b_ and sx<0:a,b_=b_,a
                if sx>0 and a<b_:a,b_=b_,a
                quad((X,y0,a),(X,y0,b_),(X,y1,b_),(X,y1,a),*mx)
                a,b_=(min(x,X),max(x,X)) if sz>0 else (max(x,X),min(x,X));quad((a,y0,Z),(b_,y0,Z),(b_,y1,Z),(a,y1,Z),*mz);n+=1
    print('모서리',n)
@struct
def door(id,ax,k,a,b,y,t=.16,tint=DK,h=2.1,steel=0,chunk='doors'):
    m='metal' if steel else 'wood';w=b-a
    with at(chunk=chunk):
        for s in(-1,1):
            o=s*(t/2+.012);f=.07
            for q in((a-f,y,a,y+h+f),(b,y,b+f,y+h+f),(a,y+h,b,y+h+f)):
                if ax=='x':box(q[0],q[1],k+o-.012,q[2],q[3],k+o+.012,'wood',tint,skip='')
                else:box(k+o-.012,q[1],q[0],k+o+.012,q[3],q[2],'wood',tint,skip='')
        g=.02;q=t/2+.004 # 문틀 안쪽
        for u0,u1,v0,v1 in((a,a+g,y,y+h),(b-g,b,y,y+h),(a+g,b-g,y+h-g,y+h)):
            if ax=='x':box(u0,v0,k-q,u1,v1,k+q,'wood',tint,skip='')
            else:box(k-q,v0,u0,k+q,v1,u1,'wood',tint,skip='')
    piv=(a,y,k) if ax=='x' else (k,y,a);ry=0 if ax=='x' else -90
    with at(*piv,ry,chunk=chunk,node='door:'+id):
        e=.023;d=.022;box(e,.004,-d,w-e,h-e,d,m,tint,skip='')
        for sg in(-1,1):
            z=sg*(d+.006)
            if not steel:
                for (px0,py0,px1,py1) in((.12,.2,w-.12,.95),(.12,1.1,w-.12,1.95)):
                    for q in((px0,py0,px1,py0+.03),(px0,py1-.03,px1,py1),(px0,py0,px0+.03,py1),(px1-.03,py0,px1,py1)):box(q[0],q[1],min(z,sg*d),q[2],q[3],max(z,sg*d),'wood',tuple(v*.8 for v in tint),skip='ns'.replace('s' if sg>0 else 'n',''))
            with at(w-.09,1.02,sg*(d+.01)):rod((0,0,0),(0,0,sg*.05),.012,'metal',BRASS);rod((0,0,sg*.05),(-.11,0,sg*.05),.011,'metal',BRASS)
    DOOR.append(dict(id=id,p=[piv[0],y,piv[2]],ax=ax,w=round(w,3),h=h))
CURZ=.10 # 커튼이 벽에서 떨어진 거리
@struct
def window(ax,k,a,b,ya,yb,t=.25,nx=2,ny=2,cur=None,side=1,chunk=None):
    """창틀과 유리. side: 방 안쪽 방향(+1이면 좌표가 큰 쪽)"""
    with at(0,0,0,chunk=chunk):
        M=at(k,0,0,90) if ax=='z' else at(0,0,k)
        with M: # ax=z면 지역 x축이 -z 방향
            if ax=='z':a,b=-b,-a
            f=.05;F=c(.86,.84,.79)
            for q in((a,ya,b,ya+f),(a,yb-f,b,yb),(a,ya+f,a+f,yb-f),(b-f,ya+f,b,yb-f)):box(q[0],q[1],-.03,q[2],q[3],.03,'wood',F)
            for i in range(1,nx):x=a+(b-a)*i/nx;box(x-.018,ya+f,-.018,x+.018,yb-f,.018,'wood',F,skip='tb')
            for i in range(1,ny):y=ya+(yb-ya)*i/ny;box(a+f,y-.018,-.017,b-f,y+.018,.017,'wood',F,skip='we')
            s=side;box(a-.04,ya-.034,s*.03 if s>0 else -t/2-.06,b+.04,ya+.006,t/2+.06 if s>0 else -.03,'wood',F)
            quad((a,ya,0),(b,ya,0),(b,yb,0),(a,yb,0),'glass',nob=1,uv=(0,0,1,1));WIN.append([S.chunk,*[round(float(v),3) for q in tp([(a,ya,0),(b,ya,0),(b,yb,0),(a,yb,0)]) for v in q]])
            if cur:
                z=s*(t/2+CURZ);rod((a-.2,yb+.12,z),(b+.2,yb+.12,z),.012,'metal',BRASS)
                for lo,hi in((a-.17,a+.2),(b-.2,b+.17)):
                    X=np.linspace(lo,hi,15);G=np.array([[(x,y,z+.028*math.sin(i*1.35)*(1 if y>ya else 1.25)) for i,x in enumerate(X)] for y in(max(ya-.55,.06+(H2 if ya>3 else 0)),yb+.12)])
                    patch(G,.6,yb-ya+.6,'fabric',cur,smooth=True);patch(G[:,::-1],.6,yb-ya+.6,'fabric',cur,smooth=True)
@struct
def floor(x0,z0,x1,z1,y,m,t=W,holes=(),chunk=None,walk=1,ceil=None):
    xs=sorted({x0,x1,*[v for h in holes for v in(h[0],h[2])]});zs=sorted({z0,z1,*[v for h in holes for v in(h[1],h[3])]})
    with at(chunk=chunk):
        for i in range(len(xs)-1):
            for j in range(len(zs)-1):
                a,b,p,q=xs[i],xs[i+1],zs[j],zs[j+1]
                if any(h[0]<=a and b<=h[2] and h[1]<=p and q<=h[3] for h in holes):continue
                if ceil:quad((a,y,p),(b,y,p),(b,y,q),(a,y,q),ceil[0],ceil[1])
                else:
                    quad((a,y,q),(b,y,q),(b,y,p),(a,y,p),m,t)
                    if walk:FLOOR.append([a,p,b,q,y])
def skirt(x0,z0,x1,z1,y,gaps=(),h=.12,t=DK,d=.018): # 걸레받이. gaps: (변, a, b)
    def run(sd,a,b):
        g=sorted([(q[1],q[2]) for q in gaps if q[0]==sd]);e=a
        for u,v in g+[(b,b)]:
            if u!=v:u+=.03
            if u-e>.02:
                if sd=='n':box(e,y,z0,u,y+h,z0+d,'wood',t,skip='bnwe',dens=.5)
                if sd=='s':box(e,y,z1-d,u,y+h,z1,'wood',t,skip='bswe',dens=.5)
                if sd=='w':box(x0,y,e,x0+d,y+h,u,'wood',t,skip='bwns',dens=.5)
                if sd=='e':box(x1-d,y,e,x1,y+h,u,'wood',t,skip='bens',dens=.5)
            e=v-.03
    run('n',x0,x1);run('s',x0,x1);run('w',z0,z1);run('e',z0,z1)
def room(id,name,x0,z0,x1,z1,y,h=3,surf='wood'):ROOM.append(dict(id=id,n=name,r=[x0,z0,x1,z1],y=y,h=h,s=surf))
# ---------- 가구. 뒤가 z=0, 앞이 +z ----------
def legs(w,d,h,r=.03,m='wood',t=OAK,ins=.05,z0=0):
    for x in(-w/2+ins,w/2-ins):
        for z in(z0+ins,z0+d-ins):box(x-r,0,z-r,x+r,h,z+r,m,t,skip='tb')
def table(w,d,h=.74,t=OAK,m='wood'):box(-w/2,h-.04,0,w/2,h,d,m,t);box(-w/2+.05,h-.12,.05,w/2-.05,h-.04,d-.05,m,t,skip='tb');legs(w,d,h-.04,t=t);solid(-w/2,0,w/2,d,0,h)
def chair(t=OAK,cush=None):
    legs(.42,.42,.44,.018,t=t,ins=.03);box(-.21,.42,0,.21,.46,.42,'wood',t)
    for x in(-.19,.19):box(x-.018,.46,0,x+.018,.95,.03,'wood',t)
    for y in(.6,.74,.88):box(-.17,y,.006,.17,y+.06,.022,'wood',t)
    if cush:box(-.19,.46,.03,.19,.5,.4,'fabric',cush,skip='b')
    solid(-.2,.02,.2,.4,0,.9)
def shelf(w,h,d=.3,n=5,t=DK,books=1,fill=None):
    box(-w/2,0,0,-w/2+.03,h,d,'wood',t);box(w/2-.03,0,0,w/2,h,d,'wood',t);box(-w/2+.03,0,0,w/2-.03,h,.015,'wood',t,skip='ntb');box(-w/2+.03,h-.03,0,w/2-.03,h,d,'wood',t,skip='n')
    for i in range(n):
        y=.06+i*(h-.1)/n;box(-w/2+.03,y-.025,.015,w/2-.03,y,d-.005,'wood',t,skip='n');g=(h-.1)/n-.03
        if books and (fill is None or i in fill):
            a=-w/2+.04;e=w/2-.04-rng.uniform(0,.5)*(rng.random()<.6);o=rng.uniform(0,3);r=int(rng.integers(0,2));H=min(g,.34);u=(e-a)/.72
            quad((a,y,d-.06),(e,y,d-.06),(e,y+H,d-.06),(a,y+H,d-.06),'books',uv=(o,r*.5+.005,o+u,r*.5+.5));box(a,y,.02,e,y+H*.86,d-.062,'plain',c(.72,.66,.54),skip='nsb')
    solid(-w/2,0,w/2,d,0,h)
DKR=(.05,.04,.04)
def desk(w=1.4,d=.7,t=DK,h=.75,id=None,put={}):
    box(-w/2,h-.04,0,w/2,h,d,'wood',t);n=0
    for s in(-1,1):
        a,b=(-w/2+.03,-w/2+.43) if s<0 else(w/2-.43,w/2-.03);box(a,0,.03,b,h-.04,d-.04,'wood',t,skip='tb',mats=dict(s=('plain',DKR)))
        for i in range(3):
            y=.1+i*.2;q=(a+.02,b-.02,y,y+.18);tt=tuple(v*1.12 for v in t)
            if id:pull(f'{id}{n}',*q,d-.04,d,tt,put.get(n))
            else:box(q[0],q[2],d-.04,q[1],q[3],d-.022,'wood',tt,skip='n')
            n+=1
    box(-w/2+.43,h-.3,.03,w/2-.43,h-.04,.05,'wood',t);solid(-w/2,0,w/2,d,0,h)
def bed(w=1.1,l=2,t=DK,q=c(.62,.36,.32),pil=None,put=None):
    box(-w/2,0,0,w/2,.95,.05,'wood',t);box(-w/2,0,l-.05,w/2,.5,l,'wood',t);box(-w/2+.02,.14,.05,w/2-.02,.32,l-.05,'wood',t,skip='ns');box(-w/2+.03,.32,.05,w/2-.03,.48,l-.06,'fabric',CRM,skip='b')
    n=14;X=np.linspace(-w/2-.02,w/2+.02,n);Z=np.linspace(l-.07,.62,12);hh=lambda x,z:.525+.012*math.sin(x*9+z*4)+.010*math.sin(z*11-x*3)-(.0 if abs(x)<w/2-.06 else (abs(x)-(w/2-.06))*1.6)
    patch(np.array([[(x,hh(x,z),z) for x in X] for z in Z]),w,l-.7,'fabric',q,smooth=True)
    for s in(-1,1):x=s*(w/2+.02);yy=hh(x,1);G=[(x,.24,.62),(x,.24,l-.07),(x,yy,l-.07),(x,yy,.62)];quad(*( [G[1],G[0],G[3],G[2]] if s>0 else G),'fabric',q)
    with (part(pil) if pil else at()):
        with at(0,.555,.33):
            U=np.linspace(-1,1,13);V=np.linspace(-1,1,9);H=lambda u,v:.075*max(0,(1-u**6)*(1-v**6))**.5
            for sg in(1,-1):G=np.array([[(u*.30,sg*H(u,v),-v*.19) for u in U] for v in V]);patch(G if sg>0 else G[:,::-1],.6,.38,'fabric',CRM,smooth=True)
    if pil:
        cont(pil,(0,.55,.33),(.0,.045,.46),(0,.6,.33),.26,0)
        if put:flat(put[1],.02,.487,.36,.17,8);item(put[0],.02,.5,.36,.15,pil)
    solid(-w/2,0,w/2,l,0,.55)
def soft(x0,y0,z0,x1,y1,z1,r,m,t=W,skip=''): # 모서리가 둥근 상자
    lo=np.array((x0,y0,z0),float);hi=np.array((x1,y1,z1),float);mid=(lo+hi)/2;hf=(hi-lo)/2;r=min(r,*(hf*.98))
    f=dict(s=((x0,y0,z1),(x1,y0,z1),(x0,y1,z1)),n=((x1,y0,z0),(x0,y0,z0),(x1,y1,z0)),e=((x1,y0,z1),(x1,y0,z0),(x1,y1,z1)),w=((x0,y0,z0),(x0,y0,z1),(x0,y1,z0)),t=((x0,y1,z1),(x1,y1,z1),(x0,y1,z0)),b=((x0,y0,z0),(x1,y0,z0),(x0,y0,z1)))
    for k,(a,b,d) in f.items():
        if k in skip:continue
        a,b,d=[np.array(q,float) for q in(a,b,d)];lu,lv=np.linalg.norm(b-a),np.linalg.norm(d-a);S=lambda l:np.array([0,.35*r,r,l-r,l-.35*r,l])/l;su,sv=S(lu),S(lv);G=[]
        for v in sv:
            row=[]
            for u in su:q=a+(b-a)*u+(d-a)*v-mid;i=np.clip(q,-(hf-r),hf-r);e=q-i;row.append(mid+i+e/np.linalg.norm(e)*r)
            G.append(row)
        patch(np.array(G),lu,lv,m,t,smooth=True,su=su,sv=sv)
def sofa(w=1.9,t=c(.30,.36,.32)):
    box(-w/2+.03,.09,.03,w/2-.03,.36,.82,'fabric',t,skip='b');soft(-w/2+.05,.30,.0,w/2-.05,.84,.24,.09,'fabric',t,skip='b')
    for s in(-1,1):soft(*( (-w/2,.10,.02,-w/2+.2,.62,.88) if s<0 else (w/2-.2,.10,.02,w/2,.62,.88)),.08,'fabric',t,skip='b')
    for x in(-w/2+.1,w/2-.1):
        for z in(.1,.78):box(x-.025,0,z-.025,x+.025,.10,z+.025,'wood',DK,skip='tb')
    n=2;q=(w-.36)/n
    for i in range(n):x=-w/2+.18+i*q;soft(x+.006,.33,.18,x+q-.006,.50,.87,.05,'fabric',tuple(v*1.12 for v in t),skip='b');soft(x+.015,.46,.16,x+q-.015,.90,.36,.075,'fabric',tuple(v*1.12 for v in t))
    solid(-w/2,0,w/2,.85,0,.8)
def wardrobe(w=1.1,h=2,d=.55,t=DK):
    box(-w/2,0,0,w/2,h,d,'wood',t,skip='b');box(-w/2-.03,h,-.0,w/2+.03,h+.06,d+.03,'wood',t)
    for s in(-1,1):a,b=(-w/2+.02,-.008) if s<0 else(.008,w/2-.02);box(a,.12,d,b,h-.04,d+.02,'wood',tuple(v*1.1 for v in t),skip='n');rod((s*.05,.95,d+.03),(s*.05,1.1,d+.03),.009,'metal',BRASS,n=6)
    solid(-w/2,0,w/2,d,0,h)
def drawers(w=.9,h=.85,d=.45,n=3,t=OAK,id=None,put={}):
    box(-w/2,0,0,w/2,h,d,'wood',t,skip='b',mats=dict(s=('plain',DKR)));box(-w/2-.01,h-.02,0,w/2+.01,h+.002,d+.03,'wood',t);box(-w/2,0,d-.01,w/2,.05,d+.012,'wood',t)
    for i in range(n):
        q=(h-.1)/n;y=.05+i*q;pull(f'{id}{i}',-w/2+.02,w/2-.02,y+.008,y+q-.012,d,d,tuple(v*1.1 for v in t),put.get(i))
    solid(-w/2,0,w/2,d,0,h)
def lamp(t=c(.80,.72,.52)):
    for a in(0,1.571):rod((-.128*math.cos(a),.335,-.128*math.sin(a)),(.128*math.cos(a),.335,.128*math.sin(a)),.004,'metal',BRASS,n=5)
    cyl(.09,0,.02,'metal',BRASS);rod((0,.02,0),(0,.34,0),.012,'metal',BRASS);lathe([(.15,.27),(.09,.45)],'fabric',t,16);lathe([(.09,.449),(.149,.271)],'fabric',t,16)
def mug(t=CRM):cyl(.04,0,.09,'plain',t,12)
def stack(n=4,w=.2,d=.27):
    y=0
    for i in range(n):
        h=rng.uniform(.02,.045);t=[c(.4,.15,.13),c(.16,.25,.35),c(.2,.3,.2),c(.6,.5,.3),c(.3,.25,.2)][int(rng.integers(5))]
        with at(rng.uniform(-.02,.02),y,rng.uniform(-.02,.02),rng.uniform(-14,14)):box(-w/2,0,-d/2,w/2,h,d/2,'plain',t,skip='b')
        y+=h
def rack(t=IRON,w=1.2,h=1.9,d=.4,n=4): # 철제 선반
    for x in(-w/2,w/2-.03):
        for z in(0,d-.03):box(x,0,z,x+.03,h,z+.03,'metal',t)
    for i in range(n):y=.12+i*(h-.16)/(n-1);box(-w/2,y,0,w/2,y+.02,d,'metal',t)
def crate(w=.4,h=.28,d=.3,t=c(.72,.60,.42)):box(-w/2,0,0,w/2,h,d,'wood',t,skip='b')
def drum(t=c(.24,.34,.44)):
    lathe([(.28,0),(.29,.02),(.28,.05),(.28,.28),(.295,.3),(.28,.32),(.28,.58),(.295,.6),(.28,.62),(.28,.85),(.29,.87),(.27,.88)],'metal',t,18);cyl(.27,.86,.865,'metal',t,18);solid(-.25,-.25,.25,.25,0,.9)
import os
MAP=os.environ.get('MAP','obs')
exec(open('rooms.py' if MAP=='obs' else f'map_{MAP}.py').read())
