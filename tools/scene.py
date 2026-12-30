# 새 현장들이 함께 쓰는 것: 통나무 벽, 눈밭, 나무, 울타리, 눈 덮인 지붕
def bumpy(ax,k,a0,a1,y0,y1,mt_n,mt_p,op=(),t=.2,chunk=None,lg=(1,1),D=.26,A=.075):
    """통나무 벽. wall()로 세운 뒤 면만 통나무처럼 불룩하게 바꾼다. 문과 창 둘레는 평평하게 둔다"""
    n0=len(P);wall(ax,k,a0,a1,y0,y1,mt_n,mt_p,op,t,chunk)
    for idx,sd in((n0,-1),(n0+1,1)):
        if not lg[0 if sd<0 else 1]:continue
        p=P[idx];us=sorted({a0,a1,*[min(max(v+e,a0),a1) for o in op for v,e in((o[0],0),(o[0],-.1),(o[1],0),(o[1],.1))]});n=max(1,round((y1-y0)/D));ys=sorted({round(v,4) for v in np.linspace(y0,y1,n*4+1)}|{y0,y1})
        for o in op:
            for v in o[2:]:
                v=min(max(v,y0),y1);j=min(range(len(ys)),key=lambda i:abs(ys[i]-v));ys[j]=v
        ys=sorted(set(ys));H=(y1-y0)/n
        def off(u,y):
            f=1.
            for o in op:f=min(f,max(max(o[0]-u,u-o[1],o[2]-y,y-o[3])/.1,0))
            return sd*(t/2+A*f*abs(math.sin(math.pi*(y-y0)/H))**.6)
        uu=us if (ax=='x')==(sd>0) else us[::-1];G=np.array([[((u,y,k+off(u,y)) if ax=='x' else (k+off(u,y),y,u)) for u in uu] for y in ys]);L=a1-a0
        dr=np.array([[any(o[0]<(uu[i]+uu[i+1])/2<o[1] and o[2]<(ys[j]+ys[j+1])/2<o[3] for o in op) for i in range(len(uu)-1)] for j in range(len(ys)-1)]);m,tt=mt_n if sd<0 else mt_p
        with at(chunk=chunk):patch(G,L,y1-y0,m,tt,su=[abs(a-uu[0])/L for a in uu],sv=[(y-y0)/(y1-y0) for y in ys],drop=dr,swap=1)
        q=P.pop();q['st']=1;r_=np.random.default_rng(int(abs(k)*100+a0*10));sh=r_.uniform(.88,1.08,n+1);q['tv']=[(.34+.66*abs(math.sin(math.pi*(y-y0)/H))**.55)*sh[min(n,int((y-y0)/H+1e-6))] for y in ys];P[idx]=q
def gable(ax,k,pts,sd,m,t,chunk): # 박공의 세모난 벽. pts: (가로, 아래 y, 위 y)
    G=[[((a,y0,k) if ax=='x' else (k,y0,a)) for a,y0,y1 in pts],[((a,y1,k) if ax=='x' else (k,y1,a)) for a,y0,y1 in pts]];G=np.array(G,float)
    if (ax=='x')!=(sd>0):G=G[:,::-1]
    with at(chunk=chunk):patch(G,pts[-1][0]-pts[0][0],max(p[2]-p[1] for p in pts),m,t,swap=1);P[-1]['st']=1
def terrain(cx,cz,rx,rz,x0,z0,x1,z1,holes,GY,amp=1,far=1.,mt=('snow',W)):
    def hill(x,z):
        d=max(0,math.hypot((x-cx)/rx,(z-cz)/rz)-1);h=d*d*11 if d<1.2 else 15.8+(d-1.2)*13
        n=math.sin(x*.13+1)*math.cos(z*.11)*.5+math.sin(x*.31)*math.sin(z*.27+2)*.18;k=min(1,max(0,(math.hypot((x-cx)/(rx*.75),(z-cz)/(rz*.75))-.9)*2));m=min(1,d*1.6)
        return GY+h*far*(.8+.35*math.sin(x*.045+z*.03))+amp*n*k*(.7+m)+.012*math.sin(x*3)*math.sin(z*2.6)
    H=lambda x,z:any(a<=x<=c1 and b<=z<=d for a,b,c1,d in holes)
    for ix in range(x0,x1,4):
        for iz in range(z0,z1,4):
            for j in range(4):
                i=0
                while i<4:
                    if H(ix+i+.5,iz+j+.5):i+=1;continue
                    k=i
                    while k<4 and not H(ix+k+.5,iz+j+.5):k+=1
                    X=np.arange(ix+i,ix+k+.01,1);Z=(iz+j+1,iz+j);patch(np.array([[(x,hill(x,z),z) for x in X] for z in Z]),k-i,1,*mt,smooth=False,uv=((ix+i)/5,-(iz+j+1)/5,(ix+k)/5,-(iz+j)/5),dens=.42);i=k
    q=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)];cen=np.array(((x0+x1)/2,(z0+z1)/2));R=np.array([0,6,14,26,44,70])
    for k in range(4):
        G=[]
        for r in R:
            row=[]
            for t in np.linspace(0,1,15):a,b=np.array(q[k],float),np.array(q[(k+1)%4],float);p=a+(b-a)*t;d=p-cen;p=p+d/np.linalg.norm(d)*r*1.2;row.append((p[0],hill(*p),p[1]))
            G.append(row)
        G=np.array(G);patch(G,60,84,*mt,smooth=True,dens=.06);P[-1]['U']=G[...,[0,2]]*np.array([1,-1])/17
    FLOOR.append([x0,z0,x1,z1,GY])
    for a,b,c1,d in((x0-.3,z0,x0,z1),(x1,z0,x1+.3,z1),(x0,z0-.3,x1,z0),(x0,z1,x1,z1+.3)):solid(a,b,c1,d,-1,3)
    return hill
def pine(hill,x,z,h,sd,near=1,snowy=1):
    yy=hill(x,z)-.1;r=np.random.default_rng(sd)
    with at(x,yy,z,r.uniform(0,360),dens=.28):
        rod((0,0,0),(0,h*.9,0),.13*h/6,'wood',c(.34,.26,.2),n=7,r2=.03);T_,n=(7,16) if near else (5,8)
        for i in range(T_):
            f=i/T_;y0=h*(.13+f*.76);R_=h*.24*(1-f*.86);A=np.linspace(0,2*math.pi,n+1);jag=[1+(.12 if j%2 else -.08)+r.uniform(-.08,.08) for j in range(n)];jag.append(jag[0])
            G=np.array([[(R_*g*math.sin(a),y0-R_*(.28+.10*(j%2))*g,R_*g*math.cos(a)) for j,(a,g) in enumerate(zip(A,jag))],[(R_*.45*math.sin(a),y0+h*.10,R_*.45*math.cos(a)) for a in A],[(.01*math.sin(a),y0+h*.24,.01*math.cos(a)) for a in A]]);patch(G,R_*5,h*.3,'fabric',c(.17,.27,.22),smooth=True)
            if snowy:G2=G.copy();G2[0]=G[0]*.55+G[1]*.45;G2[...,1]+=.05;patch(G2,R_*4,h*.2,'snow',c(.96,.98,1),smooth=True)
            if near:patch(G[:2,::-1],R_*5,.3,'fabric',c(.10,.16,.14),smooth=True)
    if near:solid(x-.2,z-.2,x+.2,z+.2,-1,3)
def fence(hill,x0,z0,x1,z1,n):
    for i in range(n+1):x=x0+(x1-x0)*i/n;z=z0+(z1-z0)*i/n;yy=hill(x,z);box(x-.06,yy-.2,z-.06,x+.06,yy+1.1,z+.06,'wood',c(.45,.38,.32),skip='b',dens=.6);box(x-.08,yy+1.1,z-.08,x+.08,yy+1.17,z+.08,'snow',W,skip='b',dens=.5)
    for h in(.45,.9):rod((x0,hill(x0,z0)+h,z0),(x1,hill(x1,z1)+h,z1),.035,'wood',c(.45,.38,.32),n=6,dens=.4)
    solid(min(x0,x1)-.1,min(z0,z1)-.1,max(x0,x1)+.1,max(z0,z1)+.1,-1,3)
def snowroof(x0,x1,za,zr,zb,ya,yr,yb,th=.22,sn=.16,wood=DK): # 용마루가 x방향인 맞배지붕. 눈은 군데군데 두껍다
    for z0,y0,z1,y1,s in((za,ya,zr,yr,-1),(zb,yb,zr,yr,1)):
        n=max(4,int((x1-x0)/1.2));X=np.linspace(x0,x1,n+1);V=np.linspace(0,1,7);G=np.array([[(x,y0+(y1-y0)*v+th+sn*(1+.35*math.sin(x*1.3+v*4)*math.cos(v*5+x*.4))*min(1,(v+.02)*9),z0+(z1-z0)*v+(s*.10*(1-v)**6)) for x in X] for v in V]);G=G if s>0 else G[:,::-1];patch(G,x1-x0,math.hypot(z1-z0,y1-y0),'snow',W,smooth=True,dens=.7)
        a=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)];quad(*(a if s<0 else [a[1],a[0],a[3],a[2]]),'wood',tuple(v*.9 for v in wood),dens=.7) # 처마 밑
        e=[(x0,y0,z0),(x1,y0,z0),(x1,y0+th+sn*.25,z0+s*.1),(x0,y0+th+sn*.25,z0+s*.1)];quad(*(e if s>0 else [e[1],e[0],e[3],e[2]]),'snow',W,dens=.6)
        for x,sd in((x0,-1),(x1,1)):
            q=[(x,y0,z0),(x,y1,z1),(x,y1+th+sn,z1),(x,y0+th+sn*.3,z0)];f=(sd>0)==(s>0);quad(*(q if f else [q[1],q[0],q[3],q[2]]),'wood',wood,dens=.6)
def icicles(x0,x1,z,y,n,sd,mx=.55): # 처마 고드름
    r=np.random.default_rng(sd)
    for i in range(n):x=x0+(x1-x0)*(i+.5)/n+r.uniform(-.05,.05);l=r.uniform(.15,mx);rod((x,y,z),(x+r.uniform(-.01,.01),y-l,z),.022+l*.02,'plain',c(.80,.90,1.0),n=6,r2=.002,dens=.8)
def logpile(w,h,l=.45,sd=0):
    r=np.random.default_rng(sd);k=0;y=.07
    while y<h:
        x=-w/2+.07+(k%2)*.07
        while x<w/2-.05:q=r.uniform(.055,.075);v=r.uniform(.75,1.1);rod((x,y,r.uniform(0,.04)),(x,y,l+r.uniform(-.04,.02)),q,'wood',c(.62*v,.46*v,.32*v),n=8);x+=.14
        y+=.125;k+=1
    solid(-w/2,0,w/2,l,0,h)

def stones(ax,k,a0,a1,y0,y1,sd,d=.12,sz=.34,seed=0,op=None,tt=c(.62,.62,.63)): # 막돌로 쌓은 면. op: (a0,a1,y0,y1) 비워 둘 자리
    r=np.random.default_rng(seed);y=y0;i=0
    while y<y1-.02:
        h=min(r.uniform(.17,.29),y1-y);h=y1-y if y1-y-h<.1 else h;a=a0
        while a<a1-.01:
            w=min(r.uniform(.6,1.4)*sz,a1-a);w=a1-a if a1-a-w<.12 else w
            if not(op and a+w>op[0]+.02 and a<op[1]-.02 and y<op[3]-.02):
                e=r.uniform(.0,.05);v=r.uniform(.72,1.12);g=.012;q=(a+g,y+g,k-(0 if sd>0 else d+e),a+w-g,y+h-g,k+(d+e if sd>0 else 0)) if ax=='x' else (k-(0 if sd>0 else d+e),y+g,a+g,k+(d+e if sd>0 else 0),y+h-g,a+w-g)
                stone(ax,sd,k,a+g,a+w-g,y+g,y+h-g,d+e,tuple(x*v for x in tt))
            a+=w
        y+=h;i+=1
    if ax=='x':box(a0,y0,k-(0 if sd>0 else d*.55),a1,y1,k+(d*.55 if sd>0 else 0),'concrete',c(.26,.25,.25),skip='tb') if not op else None

def stone(ax,sd,k,a0,a1,y0,y1,d,tt,b=.035): # 가장자리를 깎은 돌 하나. 면 아홉 개
    A=[a0,a0+b,a1-b,a1];Y=[y0,y0+b,y1-b,y1];A=A if (ax=='x')==(sd>0) else A[::-1];G=[[(lambda o:(a,y,k+sd*o) if ax=='x' else (k+sd*o,y,a))(d if 0<i<3 and 0<j<3 else d*.45) for j,a in enumerate(A)] for i,y in enumerate(Y)]
    patch(np.array(G),a1-a0,y1-y0,'concrete',tt,dens=.8)
