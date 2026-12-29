from kit import *
import sys
W=(1,1,1)
def c(*a):return tuple(a)
OAK=c(.78,.66,.52);DK=c(.42,.30,.22);BLK=c(.13,.13,.14);IRON=c(.34,.35,.37);CRM=c(.93,.89,.80);BRASS=c(.85,.66,.32);GRN=c(.36,.44,.38)
BR=('brick',c(.92,.90,.88));WHITE=('plaster',c(.95,.94,.92))
H1,H2=0,3.2
def wall(ax,k,a0,a1,y0,y1,neg,pos,op=(),t=.16,chunk=None,cap=0):
    """ax='x': x방향으로 뻗고 z=k. neg는 z가 작은 쪽 마감, pos는 큰 쪽 마감"""
    op=sorted(op);cuts=[a0]+[v for o in op for v in o[:2]]+[a1]
    def bx(a,b,ya,yb,sk=''):
        if b-a<1e-4 or yb-ya<1e-4:return
        if ax=='x':box(a,ya,k-t/2,b,yb,k+t/2,'plaster',skip=sk,mats=dict(n=neg,s=pos,t=WHITE,b=WHITE,e=WHITE,w=WHITE))
        else:box(k-t/2,ya,a,k+t/2,yb,b,'plaster',skip=sk,mats=dict(w=neg,e=pos,t=WHITE,b=WHITE,n=WHITE,s=WHITE))
    en='we' if ax=='x' else 'ns'
    with at(chunk=chunk):
        for i in range(0,len(cuts),2):
            sk='b'+('' if cap else 't')+(en[0] if i==0 else '')+(en[1] if i==len(cuts)-2 else '');bx(cuts[i],cuts[i+1],y0,y1,sk)
            if cuts[i+1]-cuts[i]>.01:
                if ax=='x':solid(cuts[i],k-t/2,cuts[i+1],k+t/2,y0,y1)
                else:solid(k-t/2,cuts[i],k+t/2,cuts[i+1],y0,y1)
        for a,b,ya,yb in op:
            bx(a,b,yb,y1,en+('' if cap else 't'))
            if ya>y0+.01:
                bx(a,b,y0,ya,en+'b')
                if ax=='x':solid(a,k-t/2,b,k+t/2,y0,y1)
                else:solid(k-t/2,a,k+t/2,b,y0,y1)
def door(id,ax,k,a,b,y,t=.16,tint=DK,h=2.1,steel=0,chunk='doors'):
    m='metal' if steel else 'wood';w=b-a
    with at(chunk=chunk):
        for s in(-1,1):
            o=s*(t/2+.012);f=.07
            for q in((a-f,y,a,y+h+f),(b,y,b+f,y+h+f),(a,y+h,b,y+h+f)):
                if ax=='x':box(q[0],q[1],k+o-.012,q[2],q[3],k+o+.012,'wood',tint,skip='b')
                else:box(k+o-.012,q[1],q[0],k+o+.012,q[3],q[2],'wood',tint,skip='b')
    piv=(a,y,k) if ax=='x' else (k,y,a);ry=0 if ax=='x' else -90
    with at(*piv,ry,chunk=chunk,node='door:'+id):
        e=.012;d=.022;box(e,.01,-d,w-e,h-e,d,m,tint,skip='b')
        for sg in(-1,1):
            z=sg*(d+.006)
            if not steel:
                for (px0,py0,px1,py1) in((.12,.2,w-.12,.95),(.12,1.1,w-.12,1.95)):
                    for q in((px0,py0,px1,py0+.03),(px0,py1-.03,px1,py1),(px0,py0,px0+.03,py1),(px1-.03,py0,px1,py1)):box(q[0],q[1],min(z,sg*d),q[2],q[3],max(z,sg*d),'wood',tuple(v*.8 for v in tint),skip='ns'.replace('s' if sg>0 else 'n',''))
            with at(w-.09,1.02,sg*(d+.01)):rod((0,0,0),(0,0,sg*.05),.012,'metal',BRASS);rod((0,0,sg*.05),(-.11,0,sg*.05),.011,'metal',BRASS)
    DOOR.append(dict(id=id,p=[piv[0],y,piv[2]],ax=ax,w=round(w,3),h=h))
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
            s=side;box(a-.04,ya-.04,s*.03 if s>0 else -t/2-.06,b+.04,ya,t/2+.06 if s>0 else -.03,'wood',F)
            quad((a,ya,0),(b,ya,0),(b,yb,0),(a,yb,0),'glass',nob=1,uv=(0,0,1,1))
            if cur:
                z=s*(t/2+.07);rod((a-.2,yb+.12,z),(b+.2,yb+.12,z),.012,'metal',BRASS)
                for lo,hi in((a-.17,a+.2),(b-.2,b+.17)):
                    X=np.linspace(lo,hi,15);G=np.array([[(x,y,z+.028*math.sin(i*1.35)*(1 if y>ya else 1.25)) for i,x in enumerate(X)] for y in(max(ya-.55,.06+(H2 if ya>3 else 0)),yb+.12)])
                    patch(G,.6,yb-ya+.6,'fabric',cur,smooth=True);patch(G[:,::-1],.6,yb-ya+.6,'fabric',cur,smooth=True)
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
            if u-e>.02:
                if sd=='n':box(e,y,z0,u,y+h,z0+d,'wood',t,skip='bnwe',dens=.5)
                if sd=='s':box(e,y,z1-d,u,y+h,z1,'wood',t,skip='bswe',dens=.5)
                if sd=='w':box(x0,y,e,x0+d,y+h,u,'wood',t,skip='bwns',dens=.5)
                if sd=='e':box(x1-d,y,e,x1,y+h,u,'wood',t,skip='bens',dens=.5)
            e=v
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
def desk(w=1.4,d=.7,t=DK,h=.75):
    box(-w/2,h-.04,0,w/2,h,d,'wood',t)
    for s in(-1,1):
        a,b=(-w/2+.03,-w/2+.43) if s<0 else(w/2-.43,w/2-.03);box(a,.06,.03,b,h-.04,d-.04,'wood',t,skip='t')
        for i in range(3):y=.1+i*.2;box(a+.02,y,d-.04,b-.02,y+.18,d-.022,'wood',tuple(v*1.12 for v in t),skip='n');rod(((a+b)/2-.05,y+.09,d-.01),((a+b)/2+.05,y+.09,d-.01),.008,'metal',BRASS,n=6)
    box(-w/2+.43,h-.3,.03,w/2-.43,h-.04,.05,'wood',t);solid(-w/2,0,w/2,d,0,h)
def bed(w=1.1,l=2,t=DK,q=c(.62,.36,.32)):
    box(-w/2,0,0,w/2,.95,.05,'wood',t);box(-w/2,0,l-.05,w/2,.5,l,'wood',t);box(-w/2+.02,.14,.05,w/2-.02,.32,l-.05,'wood',t,skip='ns');box(-w/2+.03,.32,.05,w/2-.03,.48,l-.06,'fabric',CRM,skip='b')
    n=14;X=np.linspace(-w/2-.02,w/2+.02,n);Z=np.linspace(l-.07,.62,12);hh=lambda x,z:.525+.012*math.sin(x*9+z*4)+.010*math.sin(z*11-x*3)-(.0 if abs(x)<w/2-.06 else (abs(x)-(w/2-.06))*1.6)
    patch(np.array([[(x,hh(x,z),z) for x in X] for z in Z]),w,l-.7,'fabric',q,smooth=True)
    for s in(-1,1):x=s*(w/2+.02);yy=hh(x,1);G=[(x,.24,.62),(x,.24,l-.07),(x,yy,l-.07),(x,yy,.62)];quad(*( [G[1],G[0],G[3],G[2]] if s>0 else G),'fabric',q)
    with at(0,.55,.33):lathe([(.0001,-.07),(.16,-.055),(.2,0),(.16,.055),(.0001,.07)],'fabric',CRM,14);
    solid(-w/2,0,w/2,l,0,.55)
def sofa(w=1.9,t=c(.30,.36,.32)):
    box(-w/2,.08,0,w/2,.42,.85,'fabric',t,skip='b');box(-w/2,.42,0,w/2,.86,.22,'fabric',t,skip='b')
    for s in(-1,1):box(*( (-w/2,.42,.22,-w/2+.18,.62,.85) if s<0 else (w/2-.18,.42,.22,w/2,.62,.85)),'fabric',t,skip='b')
    n=2;q=(w-.36)/n
    for i in range(n):x=-w/2+.18+i*q;box(x+.008,.42,.22,x+q-.008,.53,.83,'fabric',tuple(v*1.12 for v in t),skip='b');box(x+.02,.53,.2,x+q-.02,.9,.33,'fabric',tuple(v*1.12 for v in t),skip='b')
    solid(-w/2,0,w/2,.85,0,.8)
def wardrobe(w=1.1,h=2,d=.55,t=DK):
    box(-w/2,0,0,w/2,h,d,'wood',t,skip='b');box(-w/2-.03,h,-.0,w/2+.03,h+.06,d+.03,'wood',t)
    for s in(-1,1):a,b=(-w/2+.02,-.008) if s<0 else(.008,w/2-.02);box(a,.12,d,b,h-.04,d+.02,'wood',tuple(v*1.1 for v in t),skip='n');rod((s*.05,.95,d+.03),(s*.05,1.1,d+.03),.009,'metal',BRASS,n=6)
    solid(-w/2,0,w/2,d,0,h)
def drawers(w=.9,h=.85,d=.45,n=3,t=OAK):
    box(-w/2,0,0,w/2,h,d,'wood',t,skip='b')
    for i in range(n):
        q=(h-.1)/n;y=.05+i*q;box(-w/2+.02,y,d,w/2-.02,y+q-.02,d+.018,'wood',tuple(v*1.1 for v in t),skip='n')
        for x in(-w/4,w/4):rod((x-.04,y+q/2,d+.03),(x+.04,y+q/2,d+.03),.008,'metal',BRASS,n=6)
    solid(-w/2,0,w/2,d,0,h)
def lamp(t=c(.80,.72,.52)):cyl(.09,0,.02,'metal',BRASS);rod((0,.02,0),(0,.34,0),.012,'metal',BRASS);lathe([(.15,.27),(.09,.45)],'fabric',t,16);lathe([(.09,.449),(.149,.271)],'fabric',t,16)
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
exec(open('rooms.py').read())
