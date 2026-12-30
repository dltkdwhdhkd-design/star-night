T=.25;PL='plaster';WP='paper'
hallw=(PL,c(.92,.86,.74));kit=(PL,c(.86,.90,.86));off=(PL,c(.80,.84,.76));rad=(PL,c(.84,.86,.90));boi=('concrete',c(.86,.86,.86));cor=hallw
bedw=(WP,c(1,.93,.86));stu=(WP,c(.62,.74,.62));sonw=(WP,c(.98,.92,.76));dkw=('plain',c(.32,.30,.32));kaw=(WP,c(.76,.84,.96));mow=(WP,c(1,.88,.86));stw=boi;EX=BR
# ===== 1층 바깥벽 =====
D=2.1
wall('x',0,0,7,0,3.2,EX,off,[(2.2,3.6,1,2.3)],T,'office',0);window('x',0,2.2,3.6,1,2.3,chunk='office',cur=None)
wall('x',0,7,15,0,3.2,EX,hallw,[(7.35,8.25,0,D)],T,'hall')
wall('x',0,15,24,0,3.2,EX,boi,[(16.6,17.6,1.9,2.5),(20.5,21.4,0,D)],T,'boiler');window('x',0,16.6,17.6,1.9,2.5,ny=1,chunk='boiler')
wall('x',12,0,7,0,3.2,kit,EX,[(1.4,2.9,.95,2.35),(4.2,5.7,.95,2.35)],T,'kitchen')
wall('x',12,7,15,0,3.2,hallw,EX,[(7.7,9.3,.8,2.45),(10.3,11.7,0,2.3),(12.7,14.3,.8,2.45)],T,'hall')
wall('x',12,15,24,0,3.2,rad,EX,[(16.2,17.8,.9,2.4),(19,20.6,.9,2.4),(21.6,23,.9,2.4)],T,'radio')
for a,b,ya,yb,ch,cu in((1.4,2.9,.95,2.35,'kitchen',c(.86,.74,.42)),(4.2,5.7,.95,2.35,'kitchen',c(.86,.74,.42)),(7.7,9.3,.8,2.45,'hall',c(.55,.20,.17)),(12.7,14.3,.8,2.45,'hall',c(.55,.20,.17)),(16.2,17.8,.9,2.4,'radio',None),(19,20.6,.9,2.4,'radio',None),(21.6,23,.9,2.4,'radio',None)):window('x',12,a,b,ya,yb,side=-1,cur=cu,chunk=ch)
wall('z',0,0,5,0,3.2,EX,off,[],T,'office');wall('z',0,5,12,0,3.2,EX,kit,[(7.2,8.8,.95,2.35)],T,'kitchen');window('z',0,7.2,8.8,.95,2.35,side=1,cur=c(.86,.74,.42),chunk='kitchen')
wall('z',24,0,5,0,3.2,boi,EX,[],T,'boiler');wall('z',24,5,12,0,3.2,rad,EX,[(7,8.6,.9,2.4)],T,'radio');window('z',24,7,8.6,.9,2.4,side=-1,chunk='radio')
# 1층 칸막이
wall('z',7,0,5,0,3,off,hallw,[(2.6,3.5,0,D)],chunk='office');wall('z',7,5,12,0,3,kit,hallw,[(8,8.9,0,D)],chunk='kitchen')
wall('z',15,0,5,0,3,hallw,boi,[(2.6,3.5,0,D)],chunk='boiler');wall('z',15,5,12,0,3,hallw,rad,[(8,8.9,0,D)],chunk='radio')
wall('x',5,0,7,0,3,off,kit,[],chunk='office');wall('x',5,15,24,0,3,boi,rad,[],chunk='boiler')
door('kitchen','z',7,8,8.9,0);door('office','z',7,2.6,3.5,0);door('radio','z',15,8,8.9,0);door('boiler','z',15,2.6,3.5,0,tint=GRN,steel=1);door('back','x',0,7.35,8.25,0,T,tint=GRN)
door('front','x',12,10.3,11.7,0,T,h=2.3)
# 바닥과 천장
STH=(8.8,.15,14.2,1.75)
floor(0,0,7,5,0,'plank',c(.80,.74,.68),chunk='office');floor(0,5,7,12,0,'tile',c(.90,.84,.72),chunk='kitchen');floor(7,0,15,12,0,'plank',c(1,.94,.86),chunk='hall');floor(15,0,24,5,0,'concrete',c(.74,.74,.72),chunk='boiler');floor(15,5,24,12,0,'plank',c(.90,.86,.80),chunk='radio')
for r,ch in(((0,0,7,5),'office'),((0,5,7,12),'kitchen'),((15,5,24,12),'radio')):floor(*r,3,'plaster',ceil=WHITE,chunk=ch)
floor(15,0,24,5,3,'concrete',ceil=boi,chunk='boiler');floor(7,0,15,12,3,'plaster',ceil=WHITE,holes=[STH],chunk='hall')
for x in(9,11,13):
    with at(chunk='hall'):box(x-.09,2.82,1.80,x+.09,3,11.87,'wood',DK,skip='ts')
with at(chunk='hall'):
    skirt(7.08,.125,14.92,11.875,0,[('w',2.5,3.6),('w',7.9,9),('e',2.5,3.6),('e',7.9,9),('n',7.2,14.9),('s',10.2,11.8)],h=.9,t=c(.60,.44,.32));
    for s,x in(('w',7.08),('e',14.92)):
        for a,b in((.13,2.53),(3.57,7.93),(8.97,11.87)):box(min(x,x+(.04 if s=='w' else -.04)),.9,a,max(x,x+(.04 if s=='w' else -.04)),.95,b,'wood',DK)
with at(chunk='kitchen'):skirt(.125,5.08,6.92,11.875,0,[('e',7.9,9)])
with at(chunk='office'):skirt(.125,.125,6.92,4.92,0,[('e',2.5,3.6)])
with at(chunk='radio'):skirt(15.08,5.08,23.875,11.875,0,[('w',7.9,9)])
# 계단 (라운지 북쪽 벽을 따라 서쪽으로 오른다)
n0=len(P)
with at(chunk='hall'):
    n=17;x1=14.2;x0=8.8;dx=(x1-x0)/n;dy=3.2/n
    for i in range(n):
        x=x1-i*dx;y=(i+1)*dy;box(x-dx-.02,y-.035,.15,x,y,1.72,'wood',c(.66,.46,.32),skip='n');quad((x,y-dy,1.7),(x,y-dy,.15),(x,y-.035,.15),(x,y-.035,1.7),'wood',DK);quad((x-dx,0,1.7),(x,0,1.7),(x,y-.03,1.7),(x-dx,y-.03,1.7),'wood',c(.60,.44,.32))
        rod((x-dx/2,y,1.66),(x-dx/2,y+.86,1.66),.014,'wood',DK,n=6)
    rod((x1,dy+.80,1.66),(x0-.02,3.2+.86,1.66),.03,'wood',DK);box(x1-.03,0,1.6,x1+.07,1.12,1.72,'wood',DK);RAMP.append([x0,.12,x1,1.72,3.2,0,'x']);solid(x0+1.0,1.70,x1-.0,1.76,0,2.6);solid(x0,.15,x0+1.0,1.76,0,2.55)
with at(chunk='hall'):
    quad((8.79,0,.12),(8.79,0,1.72),(8.79,3.2,1.72),(8.79,3.2,.12),'wood',c(.60,.44,.32))
    quad((8.8,2.98,1.75),(8.8,2.98,.12),(8.8,3.2,.12),(8.8,3.2,1.75),'wood',DK);box(8.8,2.98,.12,14.2,3.2,.152,'wood',DK,skip='n')
for p in P[n0:]:p['st']=1
# ===== 2층 =====
wall('x',0,0,7,3.2,6.3,EX,mow,[(2.6,4.2,4.1,5.5)],T,'moon');wall('x',0,7,15,3.2,6.3,EX,cor,[(10.4,12.4,4.3,5.6)],T,'land');wall('x',0,15,18.8,3.2,6.3,EX,dkw,[],T,'dark');wall('x',0,18.8,24,3.2,6.3,EX,kaw,[(20.6,22.2,4.1,5.5)],T,'kang')
wall('x',12,0,7,3.2,6.3,bedw,EX,[(2.6,4.4,4.1,5.55)],T,'bed');wall('x',12,7,15,3.2,6.3,stu,EX,[(8.4,10,4,5.6),(12,13.6,4,5.6)],T,'study');wall('x',12,15,20.4,3.2,6.3,sonw,EX,[(16.8,18.5,4.1,5.55)],T,'son');wall('x',12,20.4,24,3.2,6.3,stw,EX,[],T,'stair')
wall('z',0,0,4.2,3.2,6.3,EX,mow,[],T,'moon');wall('z',0,4.2,6,3.2,6.3,EX,cor,[(4.7,5.5,4.2,5.5)],T,'land');wall('z',0,6,12,3.2,6.3,EX,bedw,[(8,9.6,4.1,5.55)],T,'bed')
wall('z',24,0,4.2,3.2,6.3,kaw,EX,[],T,'kang');wall('z',24,4.2,6,3.2,6.3,cor,EX,[(4.7,5.5,4.2,5.5)],T,'land');wall('z',24,6,12,3.2,6.3,stw,EX,[],T,'stair')
for ax,k,a,b,ya,yb,ch,sd,cu in(('x',0,2.6,4.2,4.1,5.5,'moon',1,c(.86,.72,.70)),('x',0,10.4,12.4,4.3,5.6,'land',1,None),('x',0,20.6,22.2,4.1,5.5,'kang',1,c(.30,.38,.50)),('x',12,2.6,4.4,4.1,5.55,'bed',-1,c(.74,.60,.46)),('x',12,8.4,10,4,5.6,'study',-1,c(.26,.36,.27)),('x',12,12,13.6,4,5.6,'study',-1,c(.26,.36,.27)),('x',12,16.8,18.5,4.1,5.55,'son',-1,c(.50,.44,.34)),('z',0,4.7,5.5,4.2,5.5,'land',1,None),('z',0,8,9.6,4.1,5.55,'bed',1,c(.74,.60,.46)),('z',24,4.7,5.5,4.2,5.5,'land',-1,None)):window(ax,k,a,b,ya,yb,side=sd,cur=cu,chunk=ch)
y=3.2
wall('x',4.2,0,7,y,6,mow,cor,[(5.4,6.3,y,y+D)],chunk='moon');wall('x',4.2,15,18.8,y,6,dkw,cor,[(16.5,17.4,y,y+D)],chunk='dark');wall('x',4.2,18.8,24,y,6,kaw,cor,[(20,20.9,y,y+D)],chunk='kang')
wall('z',7,0,4.2,y,6,mow,cor,[],chunk='moon');wall('z',15,0,4.2,y,6,cor,dkw,[],chunk='dark');wall('z',18.8,0,4.2,y,6,dkw,kaw,[],chunk='dark')
wall('x',6,0,7,y,6,cor,bedw,[(5,5.9,y,y+D)],chunk='bed');wall('x',6,7,15,y,6,cor,stu,[(10.5,11.4,y,y+D)],chunk='study');wall('x',6,15,20.4,y,6,cor,sonw,[(17,17.9,y,y+D)],chunk='son');wall('x',6,20.4,24,y,6.3,cor,stw,[(21.8,22.7,y,y+D)],chunk='stair')
wall('z',7,6,12,y,6,bedw,stu,[],chunk='bed');wall('z',15,6,12,y,6,stu,sonw,[],chunk='son');wall('z',20.4,6,12,y,6.45,sonw,stw,[],chunk='son')
for i,k,a in(('moon',4.2,5.4),('dark',4.2,16.5),('kang',4.2,20),('bed',6,5),('study',6,10.5),('son',6,17),('stair',6,21.8)):door(i,'x',k,a,a+.9,y,steel=i=='stair',tint=GRN if i=='stair' else c(.16,.13,.13) if i=='dark' else DK)
fl=c(.94,.86,.78)
floor(0,0,7,4.2,y,'plank',fl,chunk='moon');floor(15,0,18.8,4.2,y,'tile',c(.42,.42,.44),chunk='dark');floor(18.8,0,24,4.2,y,'plank',c(.76,.72,.70),chunk='kang');floor(0,6,7,12,y,'plank',fl,chunk='bed');floor(7,6,15,12,y,'plank',c(.78,.66,.56),chunk='study');floor(15,6,20.4,12,y,'plank',fl,chunk='son');floor(20.4,6,24,12,y,'concrete',c(.8,.8,.8),chunk='stair')
floor(7,0,15,4.2,y,'plank',W,holes=[STH],chunk='land');floor(0,4.2,24,6,y,'plank',W,chunk='land')
for r,ch,ce in(((0,0,7,4.2),'moon',WHITE),((15,0,18.8,4.2),'dark',dkw),((18.8,0,24,4.2),'kang',WHITE),((0,6,7,12),'bed',WHITE),((7,6,15,12),'study',WHITE),((15,6,20.4,12),'son',WHITE),((7,0,15,4.2),'land',WHITE),((0,4.2,24,6),'land',WHITE)):floor(*r,6,'plaster',ceil=ce,chunk=ch)
with at(chunk='land'):
    box(8.72,2.80,1.75,14.28,3.2,1.83,'wood',DK);box(14.2,2.98,.12,14.28,3.2,1.75,'wood',DK)
    for x in np.arange(8.9,14.25,.2):rod((x,3.2,1.79),(x,4.1,1.79),.012,'wood',DK,n=6)
    for z in np.arange(.3,1.7,.2):rod((14.24,3.2,z),(14.24,4.1,z),.012,'wood',DK,n=6)
    box(8.76,4.1,1.75,14.29,4.15,1.83,'wood',DK);box(14.2,4.1,.12,14.29,4.15,1.75,'wood',DK);solid(8.8,1.75,14.28,1.83,3,4.2);solid(14.2,.1,14.28,1.8,3,4.2)
    skirt(.125,4.28,23.875,5.92,y,[('n',5.3,16.5+.97),('n',19.9,21),('s',4.9,6),('s',10.4,11.5),('s',16.9,18),('s',21.7,22.8)]);skirt(7.08,.125,14.92,4.2,y,[('s',7,15)])
for ch,r,g in(('moon',(.125,.125,6.92,4.12),[('s',5.3,6.4)]),('kang',(18.88,.125,23.875,4.12),[('s',19.9,21)]),('bed',(.125,6.08,6.92,11.875),[('n',4.9,6)]),('study',(7.08,6.08,14.92,11.875),[('n',10.4,11.5)]),('son',(15.08,6.08,20.32,11.875),[('n',16.9,18)])):
    with at(chunk=ch):skirt(*r,y,g)
# 옥상 계단
n0=len(P)
RF=6.45
with at(chunk='stair'):
    n=17;z0=7.3;z1=11;dz=(z1-z0)/n;dy=(RF-3.2)/n
    for i in range(n):
        z=z0+i*dz;yy=3.2+(i+1)*dy;box(22.6,yy-.04,z,23.87,yy,z+dz+.02,'concrete',c(.8,.8,.8),skip='e');quad((23.87,yy-dy,z),(22.6,yy-dy,z),(22.6,yy-.04,z),(23.87,yy-.04,z),'concrete',c(.7,.7,.7));quad((22.6,3.2,z),(22.6,3.2,z+dz),(22.6,yy-.04,z+dz),(22.6,yy-.04,z),'concrete',c(.72,.72,.72))
        if i%2==0:rod((22.65,yy,z+.1),(22.65,yy+.9,z+.1),.014,'metal',IRON,n=6)
    rod((22.65,3.2+dy+.85,z0),(22.65,RF+.9,z1),.022,'metal',IRON);RAMP.append([22.6,z0,23.87,z1,3.2,RF,'z']);solid(22.58,z0+.9,22.64,z1,3.2,7.3)
    box(20.53,RF-.12,11,23.87,RF,11.87,'concrete',c(.8,.8,.8));FLOOR.append([20.4,11,24,12,RF]);rod((20.55,RF+.9,11.02),(22.65,RF+.9,11.02),.022,'metal',IRON);solid(20.4,10.98,22.6,11.03,RF-.2,RF+1)
    for x in np.arange(20.6,22.7,.2):rod((x,RF,11.02),(x,RF+.9,11.02),.012,'metal',IRON,n=6)
with at(chunk='stair'):
    box(20.44,RF-.06,6,20.53,RF+.01,12,'concrete',c(.7,.7,.7));box(20.4,6.24,6.03,24,6.31,6.13,'concrete',c(.7,.7,.7))
    quad((22.6,3.2,11.0),(23.875,3.2,11.0),(23.875,RF-.04,11.0),(22.6,RF-.04,11.0),'concrete',c(.72,.72,.72));solid(22.6,10.9,23.87,11.0,3.2,RF-.5)
for p in P[n0:]:p['st']=1
gr=('concrete',c(.80,.80,.78));RT=8.75
wall('z',20.4,6,12,RF,RT,gr,stw,[(11.02,11.84,RF,RF+2)],T,'roof',1);wall('z',24,6,12,6.3,RT,stw,EX,[(8,9,7.4,8.2)],T,'roof',1);wall('x',6,20.4,24,6.3,RT,gr,stw,[],T,'roof',1);wall('x',12,20.4,24,6.3,RT,stw,EX,[],T,'roof',1)
floor(20.4,6,24,12,RT-.1,'concrete',ceil=stw,chunk='stair');
with at(chunk='roof'):
    box(20.15,RT,5.75,24.25,RT+.12,12.25,'snow',W,skip='b');window('z',24,8,9,7.4,8.2,side=-1,nx=1,ny=1)
door('roof','z',20.4,11.02,11.84,RF,T,tint=GRN,h=2,steel=1)
floor(0,0,20.4,12,RF,'snow',W,chunk='roof');floor(20.4,0,24,6,RF,'snow',W,chunk='roof')
with at(chunk='roof'):
    for q in((-.15,-.15,24.15,.15),(-.15,11.85,20.3,12.15),(-.15,.15,.15,11.85),(23.85,.15,24.15,5.8)):box(q[0],6.2,q[1],q[2],7.3,q[3],'brick',BR[1],skip='bt');box(q[0]-.04,7.3,q[1]-.04,q[2]+.04,7.38,q[3]+.04,'snow',W);solid(q[0],q[1],q[2],q[3],6.2,7.4)
# ===== 1층 가구 =====
with at(chunk='hall'):
    flat('rug',11,.012,7.6,4.2,h=2.9);
    with at(8.0,0,7.2,90):sofa(2.1)
    with at(13.9,0,6.3,270):sofa(1.9)
    with at(11,0,6.95):table(1.5,1.0,.62,DK)
    # 증거 상자와 별 사진 원본
    with at(10.65,.62,7.4,8):
        for q in((-.17,0,-.12,.17,.02,.12),(-.17,.02,-.12,.17,.13,-.105),(-.17,.02,.105,.17,.13,.12),(-.17,.02,-.105,-.155,.13,.105),(.155,.02,-.105,.17,.13,.105)):box(*q,'plain',c(.70,.56,.38))
        with at(0,.035,0):cyl(.024,0,.012,'metal',BRASS,16);box(-.012,0,-.1,.012,.006,-.024,'fabric',c(.25,.15,.1));box(-.012,0,.024,.012,.006,.1,'fabric',c(.25,.15,.1))
    item('watch',10.65,.68,7.4,.2);flat('trail86',11.32,.624,7.42,.34,-9);item('trail',11.32,.64,7.42,.2);flat('form1',11.0,.623,7.72,.2,5);item('casefile',11,.64,7.72,.15)
    # 괘종시계, 난로, 신발장
    with at(7.09,0,5.6,90):box(-.24,0,0,.24,.4,.28,'wood',DK,skip='b');box(-.19,.4,0,.19,1.5,.24,'wood',DK,skip='tb');box(-.24,1.5,0,.24,2.05,.28,'wood',DK);box(-.27,2.05,0,.27,2.12,.31,'wood',DK);quad((-.12,.5,.243),(.12,.5,.243),(.12,1.4,.243),(-.12,1.4,.243),'plain',c(.08,.07,.07));solid(-.24,0,.24,.28);cyl(.0,0,0,'metal') if 0 else None
    with at(7.38,1.78,5.6,90):dec('clock',.36)
    with at(7.36,1.0,5.6,90):lathe([(.0001,-.055),(.055,0),(.0001,.055)],'metal',BRASS,12);rod((0,.05,-.02),(0,.4,-.02),.006,'metal',BRASS,n=5)
    with at(9.5,0,11.86,180):drawers(1.0,.8,.32,2,DK,id='hall')
    with at(9.3,.8,11.6):lamp()
    with at(9.75,.8,11.68):stack(3)
    with at(14.0,0,9.9,270):pass
    with at(12.0,0,9.6):cyl(.27,.12,.16,'metal',IRON);lathe([(.2,.16),(.25,.22),(.25,.62),(.2,.7),(.07,.74),(.07,.8)],'metal',c(.22,.22,.23),18);rod((0,.78,0),(0,3,0),.06,'metal',IRON,n=10);[rod((.2*math.cos(a),0,.2*math.sin(a)),(.2*math.cos(a),.14,.2*math.sin(a)),.018,'metal',IRON) for a in(.7,2.3,3.9,5.5)];solid(-.27,-.27,.27,.27)
    wallpic('trail86',14.9,1.62,10.4,270,.95);item('trail86',14.8,1.62,10.4,.45);wallpic('cert',14.9,1.6,7.0,270,.62);item('cert',14.8,1.6,7,.33);wallpic('group',14.9,1.62,5.7,270,.62);item('group',14.8,1.62,5.7,.33);wallpic('paint1',7.1,1.65,10.4,90,.9);wallpic('paint2',7.1,1.7,7.2,90,.8);wallpic('board',9.85,1.55,1.722,0,1.2);item('board',9.85,1.55,1.8,.6)
for n,ax,x,z,yy,ry in(('s_kitchen',0,7.085,9.35,1.75,90),('s_office',0,7.085,3.95,1.75,90),('s_radio',0,14.915,9.35,1.75,270),('s_boiler',0,14.915,3.95,1.75,270),('s_moon',0,4.9,4.285,4.95,0),('s_dark',0,16.05,4.285,4.95,0),('s_kang',0,21.35,4.285,4.95,0),('s_bed',0,6.35,5.915,4.95,180),('s_study',0,11.85,5.915,4.95,180),('s_son',0,18.35,5.915,4.95,180),('s_roof',0,23.15,5.915,4.95,180)):
    with at(x,yy,z,ry,chunk='land' if yy>3 else 'hall'):box(-.2,-.065,0,.2,.065,.012,'wood',DK,skip='n');
    with at(x,yy,z,ry,chunk='land' if yy>3 else 'hall'):
        with at(z=.014):dec(n,.38)
with at(chunk='kitchen'):
    with at(3.2,0,7.6):table(1.9,1.0,.74)
    for x,z,r in((2.7,7.5,180),(3.7,7.5,180),(2.7,8.75,0),(3.75,8.8,-12)):
        with at(x,0,z,r):chair(cush=c(.66,.28,.24))
    # 의자 등받이에 걸친 작업복
    with at(3.75,0,8.8,-12):
        G=np.array([[(x*(.27 if v<4 else .30),.52+.46*(v/3) if v<4 else .98-.44*((v-3)/3),(-.035 if v<4 else .06)+.012*math.sin(x*9)) for x in np.linspace(-1,1,9)] for v in range(7)][::1])
        patch(G[:4][:,::-1],.55,.5,'fabric',c(.22,.30,.36),smooth=True);patch(G[3:][:, ::1][::-1],.55,.45,'fabric',c(.22,.30,.36),smooth=True);box(-.27,.96,-.035,.27,.985,.06,'fabric',c(.22,.30,.36))
    item('coat',3.75,.8,8.8,.33)
    # 조리대
    with at(3.4,0,5.09):
        box(-2.8,0,0,.6,.84,.58,'wood',c(.80,.82,.76),skip='bn');box(-2.82,.84,0,.62,.88,.62,'metal',c(.86,.87,.88),skip='n');solid(-2.8,0,.6,.6,0,.9)
        for i in range(6):x=-2.78+i*.565;box(x,.08,.58,x+.545,.8,.6,'wood',c(.86,.86,.78),skip='n');rod((x+.42,.72,.61),(x+.5,.72,.61),.008,'metal',IRON,n=6)
        box(-1.9,.882,.1,-1.2,.89,.5,'metal',c(.5,.52,.54));tube([(-1.55,.88,.06),(-1.55,1.12,.06),(-1.55,1.17,.12),(-1.55,1.15,.24),(-1.55,1.1,.26)],.012,'metal',c(.9,.9,.92))
        box(.62,0,0,1.22,.86,.6,'metal',c(.9,.9,.88),skip='b');solid(.62,0,1.22,.6,0,.9)
        for x in(.77,1.07):
            for z in(.17,.42):
                with at(x,.86,z):cyl(.085,0,.02,'metal',BLK,12)
        with at(.77,.88,.42):lathe([(.09,0),(.12,.03),(.12,.1),(.05,.15),(.02,.17)],'metal',c(.75,.72,.55),16)
        box(-2.8,1.45,0,.6,2.15,.32,'wood',c(.80,.82,.76),skip='n')
        for i in range(6):x=-2.78+i*.565;box(x,1.48,.32,x+.545,2.12,.338,'wood',c(.86,.86,.78),skip='n')
    with at(6.0,0,5.1):box(-.35,0,0,.35,1.7,.65,'plain',c(.90,.90,.84),skip='bn');box(-.345,.05,.65,.345,1.1,.69,'plain',c(.94,.94,.88),skip='n');box(-.345,1.13,.65,.345,1.67,.69,'plain',c(.94,.94,.88),skip='n');rod((.28,.8,.71),(.28,1.05,.71),.012,'metal',IRON);solid(-.35,0,.35,.66,0,1.7)
    with at(5.95,1.38,5.802):dec('note',.16)
    item('note_mi',5.95,1.38,5.85,.16);wallpic('calendar',6.93,1.5,10.2,270,.42,fr=None);item('calendar',6.85,1.5,10.2,.27)
    # 인터폰과 전화
    with at(6.92,1.4,6.6,270):box(-.1,-.14,0,.1,.14,.06,'plain',c(.86,.84,.76),skip='n');box(-.075,-.11,.06,-.025,.11,.1,'plain',c(.25,.24,.22));tube([(-.05,-.1,.08),(-.04,-.2,.07),(.02,-.24,.05),(.05,-.13,.03)],.006,'plain',BLK)
    item('kitphone',6.83,1.4,6.6,.2)
    with at(6.0,0,11.85,180):drawers(1.1,.9,.42,3,OAK,id='kit')
    with at(6.0,.9,11.6):mug();
    with at(5.8,.9,11.65):mug(c(.4,.55,.6))
    with at(3.0,.74,8.1):mug()
    with at(3.35,.74,8.2):cyl(.13,0,.015,'plain',CRM,18)
with at(chunk='office'):
    with at(3.2,0,.75):desk(1.5,.7,OAK,id='off',put={5:('firing','form1')})
    with at(3.2,0,1.55,180):pass
    with at(3.1,0,2.0,188):chair(DK)
    flat('ledger',3.0,.755,1.1,.36,4);item('keylog',3,.77,1.1,.2);flat('form2',3.62,.755,1.12,.2,-12)
    with at(2.62,.75,.95):lamp(c(.3,.45,.36))
    # 열쇠 보관함
    with at(6.915,1.45,1.5,270):box(-.28,-.22,0,.28,.22,.11,'metal',c(.46,.52,.50),skip='n');box(-.265,-.205,.11,.265,.205,.122,'metal',c(.54,.60,.57),skip='n');[box(-.075+i*.04,-.02,.122,-.045+i*.04,.025,.135,'metal',BRASS,skip='n') for i in range(4)]
    item('keybox',6.78,1.45,1.5,.3)
    with at(.14,0,2.4,90):shelf(1.6,1.9,.3,5,OAK)
    with at(.14,0,4.1,90):wardrobe(.9,1.85,.5,c(.52,.56,.52))
    with at(5,0,4.9,180):rack(w=1.6)
    for x,yy in((4.6,.14),(5.3,.14),(4.5,.72),(5.1,.72),(4.8,1.29)):
        with at(x,yy,4.86,180):crate(.38,.24,.3)
    with at(5.45,1.29,4.7):stack(4)
    wallpic('paint2',2,1.7,4.91,180,.6)
with at(chunk='radio'):
    # 전파 수신기 책상
    with at(23.86,0,9.9,270):desk(2.4,.8,DK,id='rad')
    with at(23.8,.75,9.9,270):
        box(-1.0,0,.08,-.35,.42,.42,'metal',c(.30,.34,.33));box(-.3,0,.08,.3,.3,.45,'metal',c(.52,.54,.50));box(.36,0,.1,.95,.36,.42,'metal',c(.28,.30,.32))
        for i in range(5):
            with at(-.93+i*.13,.1,.42,rx=90):cyl(.026,0,.025,'plain',BLK,12)
        with at(-.68,.27,.425):dec('dial',.2)
        for i in range(4):
            with at(.45+i*.13,.1,.42,rx=90):cyl(.024,0,.022,'plain',BLK,12)
        box(-.27,.03,.45,.27,.2,.46,'plain',c(.1,.1,.1));
    flat('radio',23.17,.765,9.95,.85,-90);item('radio_chart',23.17,.78,9.95,.4)
    with at(22.8,0,9.9,270):
        with at(ry=0,z=0):chair(DK)
    with at(23.4,.75,8.9):lamp()
    with at(17.2,0,5.09):shelf(2.2,2.2)
    with at(19.6,0,5.09):shelf(2.2,2.2)
    with at(22,0,5.09):shelf(2.0,2.2)
    with at(19,0,7.9):table(2.0,1.1)
    for x,z,r in((18.4,7.8,180),(19.6,7.8,180),(18.5,9.1,0),(19.5,9.15,10)):
        with at(x,0,z,r):chair(DK)
    flat('form2',18.6,.755,8.4,.21,6);item('almanac',18.6,.77,8.4,.17);flat('radio',19.4,.755,8.45,.6,-8)
    with at(19.75,.74,8.25):stack(4)
    wallpic('poster',15.1,1.62,6.6,90,1.05);item('poster',15.2,1.62,6.6,.5)
    with at(15.09,0,10.7,90):drawers(1.4,.95,.45,4,OAK,id='arc',put={1:('news','news'),3:('protractor','prot')})
    with at(15.3,.95,10.5):stack(5)
    with at(15.35,.95,11.0): # 지구의
        cyl(.09,0,.02,'wood',DK);rod((0,.02,0),(0,.07,0),.012,'metal',BRASS)
        with at(y=.2):lathe([(.13*math.sin(math.radians(t)),-.13*math.cos(math.radians(t))) for t in(1,30,60,90,120,150,179)],'plain',c(.30,.46,.56),18)
with at(chunk='boiler'):
    # 보일러
    with at(23.0,0,1.5):
        cyl(.62,.15,1.95,'metal',c(.42,.46,.44),20);lathe([(.62,1.95),(.45,2.12),(.12,2.18)],'metal',c(.42,.46,.44),20);cyl(.68,0,.15,'concrete',W,20);rod((0,2.1,0),(0,3,0),.11,'metal',IRON,n=12);solid(-.62,-.62,.62,.62)
        with at(-.60,.7,0,270):box(-.2,-.2,0,.2,.2,.07,'metal',BLK)
        with at(-.60,1.45,0,270):cyl_=box(-.05,-.05,0,.05,.05,.03,'metal',BRASS);
        with at(-.632,1.45,0,270):dec('dial',.16)
        tube([(-.3,1.85,.25),(-.3,2.35,.45),(-.3,2.6,.7),(-.3,2.75,1.2),(-.3,2.75,3.2)],.05,'metal',c(.6,.45,.35),8)
    tube([(15.1,2.7,.35),(18,2.7,.35),(22,2.7,.35)],.045,'metal',c(.6,.45,.35),8);tube([(15.1,2.55,.3),(18,2.55,.3),(22,2.55,.3)],.03,'metal',IRON,8)
    for x_ in(16.2,18.4,19.95,21.8):box(x_-.02,2.49,.11,x_+.02,2.52,.36,'metal',IRON);box(x_-.02,2.52,.11,x_+.02,2.78,.135,'metal',IRON);box(x_-.02,2.63,.13,x_+.02,2.655,.40,'metal',IRON)
    with at(17.2,0,4.9,180):table(1.7,.7,.85,c(.5,.45,.38))
    flat('form2',17.6,.865,4.5,.2,175);item('boiler_log',17.6,.88,4.5,.17);
    with at(16.75,.85,4.55,190):box(-.22,0,-.11,.22,.18,.11,'metal',c(.60,.18,.14),skip='b');box(-.23,.18,-.12,.23,.2,.12,'metal',c(.60,.18,.14));tube([(-.1,.2,0),(-.1,.27,0),(.1,.27,0),(.1,.2,0)],.01,'metal',IRON)
    item('toolbox',16.75,.97,4.55,.24)
    # 자기 온도계: 벽 선반 위
    with at(15.075,1.2,1.7,90):
        box(-.3,-.03,0,.3,0,.3,'wood',DK);box(-.2,0,.03,.2,.02,.26,'metal',IRON);box(-.2,.02,.03,-.13,.2,.26,'metal',BRASS)
        with at(.06,.02,.145):lathe([(.09,0),(.09,.17)],'decal',W,20,uv=DEC['thermo']);cyl(.09,.165,.17,'metal',BRASS,20)
        rod((-.13,.13,.24),(.05,.12,.24),.004,'metal',BLK,n=5)
    item('thermo',15.25,1.3,1.64,.26)
    for x,z in((22.2,4.4),(22.85,4.45),(23.5,4.4)):
        with at(x,0,z):drum()
    with at(19.2,0,4.6):drum(c(.55,.22,.16))
    with at(17.6,0,.3):crate(.5,.4,.4)
    flat('scrape',20.35,.006,1.15,1.5,0,dens=.6)
    wallpic('warn',19.75,1.6,.117,0,.55,fr=None)
# 바퀴 달린 철제 선반: 지하 통로 문을 가린다
with at(20.95,0,.42,0,chunk='boiler',node='shelf'):
    with at(z=-.24):rack(w=1.3,h=1.95,d=.42);box(-.63,.13,0,.63,1.9,.012,'metal',c(.38,.40,.40))
    for x,yy in((-.35,.14),(.3,.14),(-.3,.73),(.32,.73),(0,1.31)):
        with at(x,yy,-.2):crate(.42,.3,.34,c(.62,.52,.38))
item('shelf',20.95,1.1,.6,.7)
door('tunnel','x',0,20.5,21.4,0,T,tint=c(.40,.44,.46),steel=1)
# ===== 2층 가구 =====
with at(0,3.2,0,chunk='bed'):
    with at(2.1,0,6.1):bed(1.7,2.1,DK,c(.52,.42,.56))
    with at(.62,0,6.15):drawers(.5,.55,.4,2,DK,id='nia')
    with at(.62,.55,6.35):lamp()
    with at(3.6,0,6.15):drawers(.5,.55,.4,2,DK,id='nib',put={1:('phonebill','receipt')})
    with at(3.6,.55,6.38): # 안방 전화기
        box(-.1,0,-.09,.1,.06,.09,'plain',c(.62,.14,.12),skip='b');box(-.12,.065,-.075,.12,.1,-.02,'plain',c(.66,.16,.14))
        with at(0,.061,.035):cyl(.045,0,.006,'plain',CRM,14)
    flat('form1',3.63,.0,.0,.1) if 0 else None
    with at(6.9,0,9.4,270): # 화장대
        table(1.1,.45,.72,DK);box(-.5,.49,.05,.5,.68,.40,'wood',DK,mats=dict(s=('plain',DKR)));pull('vana',-.49,-.02,.5,.665,.40,.34,DK);pull('vanb',.02,.49,.5,.665,.40,.34,DK,('vanity','key'));box(-.36,.718,-.025,.36,1.6,.06,'wood',DK);quad((-.31,.85,.062),(.31,.85,.062),(.31,1.55,.062),(-.31,1.55,.062),'plain',c(.52,.58,.60))
        with at(.3,.72,.2):cyl(.03,0,.12,'plain',c(.8,.6,.7),10);
        with at(.2,.72,.25):cyl(.022,0,.08,'plain',c(.5,.7,.8),10)
        with at(-.25,.72,.2):box(-.12,0,-.08,.12,.1,.08,'wood',c(.7,.35,.28),skip='b')
    
    with at(6.3,0,10,270):chair(DK,c(.6,.3,.35))
    with at(.14,0,11.0,90):wardrobe(1.3,2)
    with at(5.7,0,11.85,180):drawers(1.0,.8,.42,3,DK,id='bdr',put={1:('policy','form1')})
    pass
    with at(6.0,.8,11.65):stack(2)
    wallpic('paint1',2.1,1.7,6.1,0,.9)
    with at(1.0,0,9.6):pass
    flat('rug',3.4,.012,9.6,2.3)
with at(0,3.2,0,chunk='study'):
    for z in(7.5,9.3):
        with at(14.9,0,z,270):shelf(1.7,2.4,.32,6)
    with at(7.1,0,7.3,90):shelf(1.7,2.4,.32,6)
    flat('rug',10.6,.012,9.4,3.4)
    with at(10.7,0,8.7):desk(1.8,.85,DK,id='stu',put={2:('diary','openbook')})
    with at(10.7,0,10.6,180):chair(DK,c(.36,.14,.12))
    flat('memo',10.35,.755,9.2,.15,8);item('memo',10.35,.77,9.2,.13);rod((10.5,.757,9.12),(10.53,.757,9.30),.0045,'wood',c(.9,.6,.2),n=6);flat('form1',10.95,.756,9.18,.2,-6)
    with at(11.4,.75,8.95):lamp(c(.24,.42,.32))
    with at(9.95,.75,8.95):stack(5)
    # 도면 탁자, 금고
    with at(7.12,0,10.2,90):table(1.5,.8,.8,OAK)
    flat('blueprint',7.55,.81,10.2,.66,90);item('blueprint',7.55,.83,10.2,.35)
    with at(13.2,0,6.12):box(-.35,0,0,.35,.85,.55,'metal',c(.24,.30,.28),skip='bn');box(-.31,.05,.55,.31,.8,.575,'metal',c(.28,.35,.32),skip='n');solid(-.35,0,.35,.57,0,.9)
    with at(13.2,.48,6.70):dec('dial',.15)
    with at(13.0,.3,6.72):rod((0,0,0),(.12,.0,0),.014,'metal',BRASS)
    item('safe',13.2,.45,6.75,.36)
    with at(13.2,.85,6.4):stack(3)
    wallpic('paint2',9,1.7,6.1,0,1.0)
    with at(12.75,0,10.95): # 창가의 작은 망원경
        T0=np.array((0,1.22,0));dv=np.array((.18,.34,.92));dv/=np.linalg.norm(dv)
        for a in(.4,2.5,4.6):f_=np.array((.36*math.cos(a),0,.36*math.sin(a)));rod(f_,(.05*math.cos(a),1.10,.05*math.sin(a)),.02,'wood',OAK,r2=.016);rod(f_,f_+np.array((0,.05,0)),.026,'metal',BRASS)
        for a,b_ in((.4,2.5),(2.5,4.6),(4.6,6.683)):rod((.2*math.cos(a),.52,.2*math.sin(a)),(.2*math.cos(b_),.52,.2*math.sin(b_)),.008,'metal',BRASS,n=6)
        cyl(.075,1.08,1.12,'metal',BRASS,14,bot=1);cyl(.03,1.12,1.19,'metal',BRASS,12);rod(T0-dv*.10-np.array((0,.045,0)),T0+dv*.10-np.array((0,.045,0)),.03,'metal',BRASS,n=12)
        rod(T0-dv*.42,T0+dv*.46,.04,'metal',c(.88,.86,.78),n=16);rod(T0+dv*.46,T0+dv*.58,.05,'metal',BRASS,n=16);rod(T0-dv*.50,T0-dv*.42,.028,'metal',BRASS,n=12);rod(T0-dv*.56,T0-dv*.50,.018,'metal',BLK,n=10);solid(-.3,-.3,.3,.3,0,1.2)
with at(0,3.2,0,chunk='son'):
    with at(16.0,0,11.7,180):bed(1.1,2.05,OAK,c(.30,.38,.46),pil='pilson')
    with at(20.25,0,9.2,270):desk(1.3,.65,OAK,id='son',put={3:('debt','envelope')})
    with at(19.2,0,9.2,270):chair(OAK)
    pass
    with at(20.0,.75,8.8):lamp()
    with at(20.25,0,7.2,270):wardrobe(1.1,2,.55,OAK)
    # 옷걸이에 걸린 외투
    with at(15.5,0,6.6):
        cyl(.2,0,.03,'wood',DK);rod((0,.03,0),(0,1.8,0),.022,'wood',DK);solid(-.15,-.15,.15,.15)
        for a in(0,2.1,4.2):rod((0,1.68,0),(.14*math.cos(a),1.78,.14*math.sin(a)),.012,'wood',DK)
        with at(.10,0,.10,45):lathe([(.16,.72),(.17,.95),(.14,1.3),(.15,1.5),(.06,1.62)],'fabric',c(.30,.25,.20),12);rod((-.15,1.48,0),(-.2,.98,.03),.05,'fabric',c(.30,.25,.20));rod((.15,1.48,0),(.2,.98,.03),.05,'fabric',c(.30,.25,.20))
    item('receipt',15.65,1.15,6.75,.33);wallpic('paint1',17.4,1.6,11.9,180,.0001) if 0 else None
    with at(18.9,0,11.82,180):drawers(.8,.8,.4,3,OAK,id='sdr')
with at(0,3.2,0,chunk='moon'):
    with at(.7,0,.2):bed(1.05,2.05,OAK,c(.72,.52,.48),pil='pilmoon',put=('mother_letter','letter'))
    with at(3.4,0,.2):desk(1.3,.62,OAK,id='moo',put={0:('father_note','openbook'),5:('key_dark','key')})
    with at(3.4,0,1.55,180):chair(OAK,c(.7,.5,.5))
    flat('form2',3.35,.756,.55,.2,3);item('transcript',3.35,.77,.55,.17)
    with at(3.9,.75,.4):lamp()
    with at(6.86,0,2.2,270):drawers(1,.85,.42,3,OAK,id='mdr')
    with at(6.6,.85,1.9):stack(3)
    with at(2.0,0,4.1,180):shelf(1.6,1.8,.28,4,OAK)
    flat('rug',3.4,.012,2.6,2)
with at(0,3.2,0,chunk='dark'):
    with at(17,0,.14):table(3.2,.75,.88,c(.3,.28,.28))
    for x,t in((16.0,c(.62,.20,.16)),(16.6,c(.80,.80,.74)),(17.2,c(.30,.42,.52))):
        box(x-.21,.88,.29,x+.21,.892,.67,'plain',tuple(v*.6 for v in t),skip='b');[box(*q_,'plain',t,skip='b') for q_ in((x-.22,.88,.28,x+.22,.945,.292),(x-.22,.88,.668,x+.22,.945,.68),(x-.22,.88,.292,x-.208,.945,.668),(x+.208,.88,.292,x+.22,.945,.668))]
    with at(18.1,.88,.45): # 확대기
        box(-.2,0,-.2,.2,.03,.22,'wood',OAK);rod((0,.03,-.14),(0,.75,-.14),.02,'metal',IRON);box(-.08,.5,-.12,.08,.72,.1,'metal',BLK);rod((0,.5,0),(0,.38,0),.05,'metal',BLK,r2=.03,n=12)
    flat('memo',17.68,.885,.5,.13,-6);item('calc',17.68,.9,.5,.14);rod((17.77,.889,.43),(17.80,.889,.57),.0045,'wood',c(.8,.2,.15),n=6)
    with at(15.1,0,2.4,90):rack(w=1.4,h=1.9,n=4)
    for i in range(7):
        with at(15.28,.72,1.85+i*.14):cyl(.045,0,.16,'plain',[c(.42,.25,.12),c(.75,.72,.62),c(.2,.24,.26)][i%3],10)
    for i in range(6):
        with at(15.3,1.31,1.9+i*.12):cyl(.02,0,.055,'metal',c(.75,.75,.72),10)
    item('filmcan',15.3,1.36,2.2,.4)
    with at(18.7,0,3.0,270):table(1.0,.55,.8,DK)
    with at(18.42,.8,2.85,250): # 사진기
        box(-.075,.0,-.03,.075,.095,.03,'plain',BLK);box(-.03,.095,-.025,.03,.13,.025,'metal',c(.7,.7,.7));
        with at(0,.048,.03,rx=90):lathe([(.036,0),(.036,.05),(.03,.055)],'metal',BLK,16);cyl(.028,.05,.052,'plain',c(.1,.14,.2),16)
        tube([(.05,.1,0),(.08,.16,.02),(.16,.14,.08),(.2,.04,.1),(.26,.006,.05)],.0035,'plain',c(.2,.2,.2),5);rod((.26,.006,.05),(.31,.006,.05),.008,'metal',c(.8,.8,.8))
    item('camera',18.42,.86,2.85,.2);flat('form1',18.42,.81,3.25,.19,-88);item('repair',18.42,.83,3.25,.15)
    for i_ in range(3):rod((15.13,1.95+.012*i_,1.0+i_*.12),(18.7,1.95+.012*i_,1.0+i_*.12),.003,'metal',c(.2,.2,.21),n=5)
    for i_ in range(3):rod((18.72,1.95+.012*i_,1.0+i_*.12),(18.66,1.95+.012*i_,1.0+i_*.12),.006,'metal',c(.7,.7,.7),n=6)
    # 인터폰을 떼어 낸 자리: 단자함과 잘린 벨 선
    with at(18.72,1.38,1.75,270):
        box(-.07,-.09,0,.07,.09,.035,'plain',c(.74,.71,.62),skip='n');box(-.045,-.05,.035,.045,.0,.037,'plain',c(.22,.21,.2))
        for x_ in(-.02,.02):cyl(.0001,0,0,'metal') if 0 else rod((x_,.05,.035),(x_,.05,.041),.007,'metal',BRASS,n=8)
        tube([(0,.09,.012),(0,.16,.012),(.01,.21,.02),(.035,.23,.045)],.0045,'plain',c(.10,.10,.11),6)
        for e_ in(-.004,.004):rod((.035+e_,.23,.045),(.047+e_*2,.232,.06),.0016,'metal',c(.95,.55,.30),n=5)
        for y_ in(.42,.62,.82,1.02,1.22,1.42):box(-.008,y_,0,.008,y_+.02,.008,'metal',c(.6,.6,.6),skip='n')
    item('cutwire',18.66,1.5,1.75,.27)
    for x in(15.8,16.15,16.9,17.8):box(x-.012,1.90,.99,x+.012,1.965,1.012,'wood',OAK);place_=at(x,1.79,1.002);place_.__enter__();dec('trail86' if x<16.5 else 'group',.30 if x<16.5 else .28);place_.__exit__(None,None,None);quad((x+.15,1.68,.999),(x-.15,1.68,.999),(x-.15,1.90,.999),(x+.15,1.90,.999),'plain',c(.85,.85,.82))
with at(0,3.2,0,chunk='kang'):
    with at(23.1,0,.2):bed(1.1,2.05,DK,c(.26,.30,.36),pil='pilkan')
    with at(20.4,0,.2):desk(1.4,.65,DK,id='kan',put={1:('unsent','letter')})
    with at(20.4,0,1.5,180):chair(DK)
    flat('envelope',20.7,.755,.55,.24,-10);item('appoint',20.7,.77,.55,.16)
    with at(20.95,.75,.35):lamp(c(.3,.34,.42))
    with at(23.86,0,3.2,270):shelf(1.4,2.1,.3,5)
    with at(19.0,0,2.9,90):wardrobe(1.1,2)
with at(0,3.2,0,chunk='land'):
    wallpic('paint1',7.09,1.65,2.2,90,.8);wallpic('paint2',14.91,1.65,2.8,270,.8)
    with at(12.8,0,2.0,0):pass
    with at(14.9,0,3.4,270):drawers(.8,.8,.35,3,DK,id='cor')
    with at(14.75,.8,3.3):cyl(.07,0,.02,'plain',c(.35,.45,.5));lathe([(.05,0),(.09,.1),(.05,.2),(.035,.24),(.05,.27)],'plain',c(.35,.45,.5),14)
# 옥상
with at(0,RF,0,chunk='roof'):
    with at(12,0,1.6):
        for a in(.5,2.6,4.7):rod((.42*math.cos(a),0,.42*math.sin(a)),(0,1.15,0),.02,'metal',BLK,n=7)
        cyl(.05,1.13,1.2,'metal',BLK,10);solid(-.2,-.2,.2,.2,0,1.2)
    item('tripod',12,1.1,1.6,.4)
    with at(14.2,.36,.12,0):box(-.4,-.0,0,.4,.48,.10,'metal',BRASS,skip='n');
    with at(14.2,.60,.223,0):dec('plaque',.74)
    item('plaque',14.2,.60,.25,.45)
    for x,z in((3,8),(17.2,4)):
        with at(x,0,z):box(-.5,0,-.5,.5,.9,.5,'concrete',c(.8,.8,.8),skip='b');box(-.54,.9,-.54,.54,1.0,.54,'snow',W,skip='b');solid(-.5,-.5,.5,.5,0,1)
# ===== 관측동 =====
CX,CZ,RI,RO=12,-21,4.6,4.85;HW=3.2;N=24;dw=(PL,c(.80,.82,.84))
def pol(r,a,y):return(CX+r*math.sin(a),y,CZ+r*math.cos(a)) # a=0이면 남쪽(+z)
def seg(i):return math.radians((i-.5)*360/N),math.radians((i+.5)*360/N)
OPEN={0:(0,2.15),6:(0,2.15)} # 남쪽 입구, 동쪽(준비실)
with at(chunk='dome'):
    for i in range(N):
        a,b=seg(i);lo=OPEN[i][1] if i in OPEN else -.15
        if i in OPEN:quad(pol(RI,b,lo),pol(RI,a,lo),pol(RI,a,HW),pol(RI,b,HW),*dw)
        with at(chunk='domeout'):quad(pol(RO,a,lo),pol(RO,b,lo),pol(RO,b,HW),pol(RO,a,HW),'brick',BR[1])
        if i in OPEN:
            quad(pol(RI,a,lo),pol(RI,b,lo),pol(RO,b,lo),pol(RO,a,lo),PL);quad(pol(RO,a,0),pol(RI,a,0),pol(RI,a,lo),pol(RO,a,lo),PL);quad(pol(RI,b,0),pol(RO,b,0),pol(RO,b,lo),pol(RI,b,lo),PL)
        else:COL.append([*[round(v,3) for v in(pol((RI+RO)/2,a,0)[0],pol((RI+RO)/2,a,0)[2],pol((RI+RO)/2,b,0)[0],pol((RI+RO)/2,b,0)[2])],-.2,HW,.13])
    for i0,i1 in((1,5),(7,23)):
        A=np.linspace(seg(i1)[1],seg(i0)[0],(i1-i0+1)+1);G=np.array([[pol(RI,a,y_) for a in A] for y_ in(0,HW)]);patch(G,RI*abs(A[0]-A[-1]),HW,*dw,smooth=True)
    # 바닥
    A=np.linspace(0,2*math.pi,N*2+1);G=np.array([[(CX+r*math.sin(a),0,CZ+r*math.cos(a)) for a in A] for r in(4.86,3,1.5,.01)]);patch(G,16,4.86,'concrete',c(.62,.60,.58));P[-1]['U']=G[...,[0,2]]*np.array([1,-1])/2.4;FLOOR.append([CX,CZ,4.9,None,0])
    # 돔 지붕: 남서쪽으로 열린 틈
    SA=math.radians(-39.5) # 남에서 서쪽으로 39.5도 = 방위각 219.5도. 21시 35분에 마지막으로 돌린 자리
    SL=math.radians(13)
    for lohi,mm,flip,ch in((4.8,('plain',c(.66,.68,.69)),1,'dome'),(4.95,('plain',c(.80,.83,.86)),0,'domeout')):
        with at(chunk=ch):
            n=30;aa=SA+SL+np.linspace(0,2*math.pi-2*SL,n*2+1)
            for e0,e1 in((0,30),(30,60),(60,86)):
                E=np.radians(np.linspace(e0,e1,6));G=np.array([[(CX+lohi*math.cos(e)*math.sin(a),HW+lohi*math.sin(e),CZ+lohi*math.cos(e)*math.cos(a)) for a in aa] for e in E])
                if flip:G=G[:,::-1]
                patch(G,lohi*5.6*math.cos(math.radians(e0)),lohi*(math.radians(e1-e0)),*mm,smooth=True)
            E=np.radians(np.linspace(0,14,3));sl=np.linspace(SA-SL,SA+SL,5);G=np.array([[(CX+lohi*math.cos(e)*math.sin(a),HW+lohi*math.sin(e),CZ+lohi*math.cos(e)*math.cos(a)) for a in sl] for e in E]);patch(G[:,::-1] if flip else G,2.1,1.2,*mm,smooth=True)
            E=np.radians(np.linspace(86,90,3));al=np.linspace(0,2*math.pi,25);G=np.array([[(CX+lohi*math.cos(e)*math.sin(a),HW+lohi*math.sin(e),CZ+lohi*math.cos(e)*math.cos(a)) for a in al] for e in E]);patch(G[:,::-1] if flip else G,2.1,.4,*mm,smooth=True)
    for s in(-1,1): # 틈 둘레 뼈대
        a=SA+s*SL;tube([(CX+4.87*math.cos(e)*math.sin(a),HW+4.87*math.sin(e),CZ+4.87*math.cos(e)*math.cos(a)) for e in np.radians(np.linspace(0,86,14))],.09,'metal',IRON,6)
    tube([(CX+4.7*math.sin(a),HW,CZ+4.7*math.cos(a)) for a in np.linspace(0,2*math.pi,49)],.1,'metal',IRON,6)
    for k_ in range(12): # 안쪽 뼈대
        a=SA+math.radians(20+k_*320/11);tube([(CX+4.76*math.cos(e)*math.sin(a),HW+4.76*math.sin(e),CZ+4.76*math.cos(e)*math.cos(a)) for e in np.radians(np.linspace(0,84,9))],.035,'metal',c(.60,.61,.62),4)
    # 돔 방위 눈금: 도는 테에 눈금, 벽에 바늘
    with at(*pol(4.5,math.radians(196),3.02),180+196):
        box(-.46,-.10,-.10,.46,.10,-.012,'metal',c(.5,.42,.24),skip='n');dec('azring',.88)
        box(-.012,-.235,-.02,.012,-.075,.004,'plain',c(.70,.12,.08));box(-.05,-.27,-.10,.05,-.225,.004,'plain',c(.70,.12,.08))
    item('domeaz',*pol(4.45,math.radians(196),2.98),.42)
    # 기둥과 망원경. 전원이 빠진 0시 41분의 오리온 대성운: 방위각 257.4도, 고도 7.3도
    with at(CX,0,CZ):
        lathe([(.62,0),(.62,.25),(.42,.3),(.34,3.6),(.42,3.66),(.42,3.8)],'concrete',c(.82,.82,.80),20);cyl(.42,3.79,3.8,'metal',IRON,20);solid(-.5,-.5,.5,.5,0,2.6)
        # 적도의: 극축은 북쪽 하늘 37.6도
        ph=math.radians(37.6);pa=np.array((0,math.sin(ph),-math.cos(ph)));o=np.array((0,4.05,0));rod(o-pa*.45,o+pa*.5,.13,'metal',c(.72,.74,.72),n=16);box(-.16,3.8,-.2,.16,4.05,.2,'metal',c(.55,.57,.56))
        al,az=math.radians(7.3),math.radians(257.4);d=np.array((math.cos(al)*math.sin(az),math.sin(al),-math.cos(al)*math.cos(az)));sd=np.cross(d,pa);sd/=np.linalg.norm(sd)
        top=o+pa*.42;rod(top-sd*.55,top+sd*.42,.08,'metal',c(.72,.74,.72),n=14);ct=top+sd*.5;rod(top-sd*.5,top-sd*.8,.17,'metal',IRON,n=16)
        rod(ct-d*1.75,ct+d*1.55,.145,'metal',c(.88,.86,.78),n=22);rod(ct+d*1.55,ct+d*1.95,.175,'metal',c(.88,.86,.78),n=22);[rod(ct-d*k_+sd*.10,ct-d*k_+sd*.21,.016,'metal',BLK,n=8) for k_ in(1.4,.25)];rod(ct-d*1.75,ct-d*1.98,.06,'metal',BRASS,n=14);EY=ct-d*2.02;rod(ct-d*1.98,EY,.035,'metal',BLK,n=12);rod(ct-d*1.6+sd*.2,ct+d*.0+sd*.2,.028,'metal',BLK,n=10)
        # 시간 눈금 고리와 추적 전동기
        rod(o-pa*.62,o-pa*.45,.09,'metal',IRON,n=14)
        with at(0,1.42,.40):box(-.2,-.24,-.13,.2,.22,.06,'metal',c(.34,.40,.38),skip='n')
        with at(0,1.45,.465):dec('dial',.32)
        item('dial',0,1.45,.5,.26)
        with at(.0,1.0,.42):box(-.2,-.11,-.14,.2,.11,.0,'metal',BRASS,skip='n');
        flat_=1
        with at(.0,1.0,.425):dec('plaque',.0001) if 0 else None
        item('dialplate',0,1.0,.46,.2)
        with at(0,.9,-.36,180):box(-.14,-.16,0,.14,.16,.18,'metal',IRON,skip='n')
        tube([(0,.8,-.5),(-.02,.3,-.62),(-.05,.03,-.85),(-.1,.013,-1.5),(-.16,.013,-2.3),(-.12,.013,-3.1),(-.2,.013,-3.72)],.012,'plain',BLK,6)
    EYE=(CX+EY[0],EY[1],CZ+EY[2])
    print('eyepiece',EYE)
    # 쓰러진 사다리: 전선 위에 누워 있다
    with at(CX+.95,.03,CZ-2.2,51):
        L=2.9
        for x in(-.24,.24):rod((x,.03,-L/2),(x*.8,.03,L/2),.028,'wood',OAK,n=8);rod((x,.16,-L/2+.1),(x*.8,.05,L/2),.022,'wood',OAK,n=8)
        for i in range(8):z=-L/2+.18+i*.36;box(-.23,.02,z-.045,.23,.05,z+.045,'wood',OAK)
        solid(-.25,-L/2,.25,L/2,0,.3)
    item('ladder',CX+.75,.15,CZ-2.4,.7)
    with at(CX-.22,.013,CZ-3.80,200):box(-.025,0,-.02,.025,.035,.03,'plain',CRM);rod((-.01,.017,.03),(-.01,.017,.055),.004,'metal',BRASS,n=5);rod((.01,.017,.03),(.01,.017,.055),.004,'metal',BRASS,n=5)
    a=math.radians(180);p=pol(RI-.05,a,.35)
    with at(*p,0):box(-.06,-.05,0,.06,.05,.03,'plain',CRM,skip='n');[box(x-.006,-.006,.03,x+.006,.006,.031,'plain',BLK) for x in(-.015,.015)]
    # 핏자국과 자리 표시
    flat('blood_pool',CX+2.0,.008,CZ-1.35,.95,20);flat('blood_drop',CX+1.55,.007,CZ-1.75,.7,50)
    with at(CX+2.75,.0085,CZ-.05,-64):
        with at(rx=-90):dec('blood_smear',2.7,.5)
    flat('blood_drop',CX+3.3,.009,CZ+1.0,.5,120);flat('outline',CX+3.0,.007,CZ+1.25,1.05,-52)
    item('blood',CX+2.3,.1,CZ-.8,.75)
    # 인터폰
    IA=62;a=math.radians(IA);p=pol(RI-.05,a,1.05)
    with at(*p,180+IA):
        box(-.1,-.14,0,.1,.14,.06,'plain',c(.80,.78,.70),skip='n');box(-.075,-.11,.06,-.025,.11,.1,'plain',c(.25,.24,.22));tube([(.05,-.13,.03),(.06,-.35,.03),(.1,-.6,.05),(.2,-.92,.09),(.32,-1.02,.16)],.006,'plain',BLK)
        rod((.045,.03,.06),(.045,.03,.075),.022,'plain',c(.62,.10,.08),n=14);box(.0,-.115,.06,.085,-.045,.064,'metal',c(.62,.62,.60),skip='n')
        for x_ in(.012,.073):rod((x_,-.08,.064),(x_,-.08,.068),.006,'metal',BRASS,n=8)
        with at(.05,.02,.0785):dec('blood_hand',.05)
        with at(.03,-.42,.012):dec('blood_hand',.2)
        with at(-.03,-.78,.011,rz=35):dec('blood_hand',.19)
        box(.44,-.92,0,.54,-.82,.025,'plain',CRM,skip='n')
    item('interphone',*pol(RI-.15,a,.9),.4)
    # 관측 책상과 일지
    a=math.radians(212);p=pol(RI-.12,a,0)
    with at(*p,180+212):table(1.1,.55,.76,DK)
    p2=pol(RI-.42,a,.775);flat('openbook',*p2,.4,180+212);item('logbook',*p2,.26);p3=pol(RI-.40,a-.1,.76)
    with at(*p3):lamp(c(.7,.16,.12))
    with at(*pol(RI-.38,a+.085,.76),180+212-8): # 카세트 녹음기
        box(-.13,0,-.045,.13,.075,.045,'plain',c(.16,.16,.17),skip='b');box(-.115,.075,-.03,.02,.079,.035,'plain',c(.30,.31,.33),skip='b');rod((.07,.04,.045),(.07,.04,.05),.03,'plain',c(.09,.09,.10),n=16)
        for x_ in(-.10,-.07,-.04,-.01):box(x_-.011,.018,.045,x_+.011,.034,.053,'plain',c(.62,.60,.56),skip='n')
        tube([(-.125,.07,-.03),(-.125,.105,-.03),(.125,.105,-.03),(.125,.07,-.03)],.006,'plain',c(.12,.12,.12),6)
    item('recorder',*pol(RI-.42,a+.085,.82),.17)
    p=pol(RI-.12,math.radians(140),0)
    with at(*p,180+140):rack(w=1.2,h=1.6,n=4)
    for i in range(3):
        with at(*pol(RI-.3,math.radians(135+i*5),.14)):stack(4)
    ys_=.12+(1.6-.16)/3+.02 # 보조 추 세 개
    for i,t_ in enumerate((c(.52,.50,.46),c(.20,.20,.21),c(.53,.51,.47))):
        with at(*pol(RI-.30,math.radians(136.8+i*3.2),ys_)):cyl(.03,0,.09,'metal',t_,18);cyl(.009,.09,.0905,'plain',BLK,10)
    item('weight',*pol(RI-.32,math.radians(140),ys_+.06),.26)
    with at(*pol(RI-.03,math.radians(-100),1.55),80):pass
# 관측동 앞 계단, 문
with at(chunk='domeout'):
    door('dome','x',CZ+4.80,CX-.59,CX+.59,0,.2,tint=GRN,h=2.13,chunk='domeout')
    with at(CX+.95,1.75,CZ+4.80,12):dec('s_dome',.4)
# 준비실
pr=(PL,c(.86,.84,.78));y=0
wall('z',17,-25,-17,-.15,3.1,pr,pr,[(-21.6,-20.4,-.15,2.15)],T,'prep');wall('z',24,-25,-17,-.15,3.1,pr,EX,[(-22.4,-21,1,2.3)],T,'prep');wall('x',-25,17,24,-.15,3.1,EX,pr,[(18,19.4,1,2.3)],T,'prep');wall('x',-17,17,24,-.15,3.1,pr,EX,[(18,19.4,1,2.3)],T,'prep')
window('z',24,-22.4,-21,1,2.3,side=-1,chunk='prep');window('x',-25,18,19.4,1,2.3,side=1,chunk='prep');window('x',-17,18,19.4,1,2.3,side=-1,chunk='prep')
PIT=(20.2,-22.2,21.7,-17.13)
floor(17,-25,24,-17,0,'plank',c(.76,.70,.64),holes=[PIT],chunk='prep');floor(17,-25,24,-17,3,'plaster',ceil=WHITE,chunk='prep')
with at(chunk='domeout'):
    box(16.8,3.1,-25.2,24.2,3.25,-16.8,'snow',W,skip='b')
    for a,b,ya in((-25.1,-21.6,-.2),(-20.4,-16.9,-.2),(-21.6,-20.4,2.15)):quad((16.865,ya,a),(16.865,ya,b),(16.865,3.12,b),(16.865,3.12,a),'brick',BR[1])
with at(chunk='prep'):skirt(17.125,-24.875,23.875,-17.125,0,[('w',-21.7,-20.3)])
with at(chunk='prep'): # 돔과 준비실 사이 짧은 통로
    n0=len(P);u0,u1=16.555,17.13;za,zb=-21.6,-20.4
    quad((u0,2.15,za),(u1,2.15,za),(u1,2.15,zb),(u0,2.15,zb),'plaster');quad((u0,0,za),(u1,0,za),(u1,2.15,za),(u0,2.15,za),'plaster');quad((u1,0,zb),(u0,0,zb),(u0,2.15,zb),(u1,2.15,zb),'plaster');quad((u0,.004,zb),(u1,.004,zb),(u1,.004,za),(u0,.004,za),'concrete',c(.62,.6,.58));FLOOR.append([16,-21.6,17.2,-20.4,0])
    for p in P[n0:]:p['st']=1
    with at(17.14,0,-23.8,90):desk(1.5,.7,OAK,id='pre',put={2:('bell','form2'),4:('tapelist','form1')})
    # 건판 비교기
    with at(17.5,.75,-23.8,90):
        box(-.4,0,-.2,.4,.06,.22,'metal',c(.26,.32,.30));
        for x in(-.22,.22):box(x-.12,.06,-.14,x+.12,.09,.1,'metal',IRON);quad((x-.09,.092,.07),(x+.09,.092,.07),(x+.09,.092,-.11),(x-.09,.092,-.11),'plain',c(.7,.76,.8))
        rod((0,.06,-.1),(0,.4,-.1),.03,'metal',IRON);rod((0,.38,-.1),(0,.48,.14),.035,'metal',BRASS,n=12)
    item('blink',17.55,.95,-23.8,.34)
    with at(17.6,0,-22.75,200):chair(OAK)
    with at(21.6,0,-24.87):drawers(1.5,1.15,.5,6,OAK,id='pla',put={4:('platecab','none')})
    with at(21.2,1.15,-24.6):stack(3)
    with at(23.86,0,-19,270):shelf(2,2.1,.3,5,OAK)
    # 계단 구덩이 난간
    for x in(20.12,21.78):
        for z in np.arange(-22,-17.2,.45):rod((x,0,z),(x,.95,z),.014,'metal',IRON,n=6)
        rod((x,.95,-22.2),(x,.95,-17.15),.022,'metal',IRON);solid(x-.03,-22.2,x+.03,-17.1,-.3,1)
# ===== 지하 통로 =====
TB=-2.8;con=('concrete',c(.70,.70,.68));X0,X1=20.2,21.7
with at(chunk='tunnel'):
    # 내려가는 계단과 덮개
    def st(za,zb,ya,yb,n):
        dz=(zb-za)/n;dy=(yb-ya)/n
        for i in range(n):
            z0=za+i*dz;z1=z0+dz
            if dy<0:yt=ya+(i+1)*dy;box(X0,yt-.3,min(z0,z1),X1,yt,max(z0,z1),*con,skip='wesb')
            else:yt=ya+(i+1)*dy;box(X0,yt-.3,min(z0,z1),X1,yt,max(z0,z1),*con,skip='wenb')
        RAMP.append([X0,min(za,zb),X1,max(za,zb),yb if zb<za else ya,ya if zb<za else yb,'z'])
    floor(X0,-.35,X1,.13,0,'concrete',c(.7,.7,.68));st(-.35,-4.5,0,TB,14)
    floor(X0,-18,X1,-4.5,TB,'concrete',c(.62,.60,.58));st(-18,-22.2,TB,0,14)
    for x,sd in((X0,1),(X1,-1)):
        def side(z0,z1,yl0,yl1,yh0,yh1):
            q=[(x,yl0,z0),(x,yl1,z1),(x,yh1,z1),(x,yh0,z0)] # z0>z1
            if sd<0:q=[q[1],q[0],q[3],q[2]]
            q=q if sd<0 else q
            a,b,c_,d=q
            quad(a,b,c_,d,*con) if sd>0 else quad(a,b,c_,d,*con)
        side(-.125,-4.5,-.5,TB-.5,2.25,-.6);
        if sd>0: # 서쪽 벽의 움푹한 자리
            side(-4.5,-10,TB,TB,-.6,-.6);side(-10.7,-18,TB,TB,-.6,-.6);quad((x,TB,-10),(x,TB,-10.7),(x,TB+.95,-10.7),(x,TB+.95,-10),*con);quad((x,TB+1.45,-10),(x,TB+1.45,-10.7),(x,-.6,-10.7),(x,-.6,-10),*con)
            box(x-.32,TB+.95,-10.7,x,TB+1.45,-10,'concrete',c(.5,.5,.48),skip='e');P[-5:]=[dict(p,G=p['G'][:,::-1]) for p in P[-5:]]
        else:side(-4.5,-18,TB,TB,-.6,-.6)
        side(-18,-22.2,TB-.1,-.1,-.05,0) if 0 else None
        q=[(x,TB,-18),(x,0,-22.2),(x,0,-22.2),(x,0,-18)]
        quad(*(q if sd>0 else [q[1],q[0],q[3],q[2]]),*con);P[-1]['U']=P[-1]['G'][...,[2,1]]*np.array([-sd,1])/2.2
        q=[(x,TB,-17.13),(x,TB,-18),(x,0,-18),(x,0,-17.13)];quad(*(q if sd>0 else [q[1],q[0],q[3],q[2]]),*con)
        solid(x-.12 if sd>0 else x,-22.2,x if sd>0 else x+.12,-.13,-3.2,-.35);solid(x-.12 if sd>0 else x,-3.3,x if sd>0 else x+.12,-.13,-.35,2)
    quad((X0,-.6,-17.13),(X1,-.6,-17.13),(X1,-.6,-4.5),(X0,-.6,-4.5),*con)if 0 else quad((X0,-.6,-17.13),(X1,-.6,-17.13),(X1,-.6,-4.5),(X0,-.6,-4.5),*con)
    quad((X0,-.6,-4.5),(X1,-.6,-4.5),(X1,2.25,-.125),(X0,2.25,-.125),*con);quad((X1,-.6,-17.13),(X0,-.6,-17.13),(X0,0,-17.13),(X1,0,-17.13),*con)
    P[-1]['G']=P[-1]['G'][:,::-1] if 0 else P[-1]['G']
    solid(X0,-4.6,X1,-4.5,1.6,2)
    tube([(X1-.12,-.85,-4.6),(X1-.12,-.85,-11),(X1-.12,-.85,-17)],.06,'metal',c(.55,.42,.34),8);tube([(X1-.14,-1.05,-4.6),(X1-.14,-1.05,-17)],.035,'metal',IRON,8)
    for z in(-6,-9,-12,-15):box(X1-.22,-1.12,z-.03,X1,-1.08,z+.03,'metal',IRON)
    with at(X0-.16,TB+.95,-10.35):
        with at(rz=62,x=.0,y=.02):box(-.0,0,-.13,.012,.2,.13,'plain',c(.16,.18,.2))
        box(-.1,0,-.24,.1,.02,.2,'fabric',c(.5,.46,.38),skip='b')
    item('niche',X0,TB+1.15,-10.35,.36)
    with at(20.75,TB+.01,-13.2,30): # 피 묻은 장갑
        gl=c(.60,.56,.47);soft(-.052,0,-.055,.052,.034,.055,.016,'fabric',gl,skip='b');soft(-.045,0,.05,.045,.030,.135,.014,'fabric',c(.50,.20,.17),skip='b')
        for k_,(x_,l_,dx) in enumerate(((-.039,.066,-.012),(-.013,.078,-.003),(.013,.074,.006),(.038,.058,.016))):
            tube([(x_,.016,-.045),(x_+dx*.4,.018,-.055-l_*.45),(x_+dx,.012,-.055-l_*.85),(x_+dx*1.1,.009,-.055-l_)],.0125,'fabric',gl,8);e_=np.array((x_+dx*1.1,.009,-.055-l_));rod(e_,e_+np.array((dx*.1,-.001,-.009)),.0125,'fabric',gl,n=8,r2=.006)
        tube([(.044,.016,.02),(.066,.017,-.004),(.080,.013,-.032)],.0135,'fabric',gl,8);rod((.080,.013,-.032),(.084,.012,-.042),.0135,'fabric',gl,n=8,r2=.006)
        flat('blood_pool',-.004,.0355,-.004,.078);flat('blood_drop',.0,.0362,.01,.09,40)
    item('glove',20.75,TB+.05,-13.2,.35)
    with at(X1-.16,TB+.012,-15.3): # 관 밑에 밀어 넣은 철선 뭉치
        for q_ in range(4):tube([(.085*(1+.12*math.sin(q_*2+a*3))*math.cos(a),.008+.007*q_+.006*math.sin(a*2+q_),.085*(1+.1*math.cos(q_))*math.sin(a)) for a in np.linspace(.2*q_,6.28+.2*q_,19)],.0034,'plain',c(.12,.12,.13),5)
        tube([(.08,.02,0),(.02,.05,.10),(-.06,.02,.17),(-.12,.01,.20)],.0034,'plain',c(.12,.12,.13),5)
        rod((-.12,.01,.20),(-.15,.012,.215),.005,'metal',c(.75,.45,.28),n=6);box(-.20,.004,.2145,-.145,.0065,.2195,'metal',c(.95,.55,.30));box(-.182,.0066,.203,-.160,.0085,.231,'plain',c(.05,.05,.05))
    with at(X1-.36,TB,-15.18,24):box(-.05,.001,-.032,.05,.013,.032,'plain',c(.13,.13,.14),skip='b');box(-.04,.013,-.026,.04,.0135,.004,'plain',c(.86,.83,.72),skip='b')
    item('wire',X1-.22,TB+.05,-15.27,.33)
door('gate','x',-16.9,20.23,21.67,TB,.1,tint=c(.40,.44,.46),steel=1,h=2.0,chunk='tunnel')
with at(chunk='tunnel'):box(X0,TB+2.0,-16.95,X1,-.6,-16.85,'concrete',c(.7,.7,.68),skip='we');box(X0,TB,-16.95,20.24,TB+2.0,-16.85,'concrete',c(.7,.7,.68),skip='w');box(21.66,TB,-16.95,X1,TB+2.0,-16.85,'concrete',c(.7,.7,.68),skip='e')
with at(chunk='out'): # 덮개 바깥
    z1=-3.4
    for x,s in((X0-.15,-1),(X1+.15,1)):
        q=[(x,-.2,z1),(x,-.2,-.1),(x,2.4,-.1),(x,.12,z1)];quad(*(q if s<0 else [q[1],q[0],q[3],q[2]]),'concrete',c(.85,.85,.84))
    quad((X1+.15,-.2,z1),(X0-.15,-.2,z1),(X0-.15,.12,z1),(X1+.15,.12,z1),'concrete',c(.85,.85,.84));quad((X1+.25,.14,z1-.1),(X0-.25,.14,z1-.1),(X0-.25,2.45,-.1),(X1+.25,2.45,-.1),'snow');solid(X0-.15,z1-.05,X1+.15,z1+.05,-.2,1.5)
# ===== 바깥 =====
GY=-.15
def hill(x,z):
    d=max(0,math.hypot((x-12)/30,(z+4)/34)-1);h=d*d*11 if d<1.2 else 15.8+ (d-1.2)*13
    n=math.sin(x*.13+1)*math.cos(z*.11)*.5+math.sin(x*.31)*math.sin(z*.27+2)*.18;k=min(1,max(0,(math.hypot((x-12)/22,(z+6)/26)-.9)*2));m=min(1,d*1.6)
    return GY+h*(.8+.35*math.sin(x*.045+z*.03))+n*k*(.7+m)+.012*math.sin(x*3)*math.sin(z*2.6)
with at(chunk='out'):
    B=[(-.1,-.1,24.1,12.1),(16.9,-25.1,24.1,-16.9),(20,-4,22,0)]
    for a_,b_,c_1,d_ in((19.98,-4.02,20.06,0),(21.84,-4.02,22.02,0),(19.98,-4.02,22.02,-3.38)):quad((a_,GY+.01,d_),(c_1,GY+.01,d_),(c_1,GY+.01,b_),(a_,GY+.01,b_),'snow')
    def holed(x,z):return any(a<=x<=c1 and b<=z<=d for a,b,c1,d in B) or math.hypot(x-CX,z-CZ)<3.7
    # 가까운 마당은 촘촘히, 먼 산은 성기게
    st_=1.0
    for ix in range(-14,42,4):
        for iz in range(-34,26,4):
            cells=[[holed(ix+i+.5,iz+j+.5) for i in range(4)] for j in range(4)]
            for j in range(4):
                i=0
                while i<4:
                    if cells[j][i]:i+=1;continue
                    k=i
                    while k<4 and not cells[j][k]:k+=1
                    X=np.arange(ix+i,ix+k+.01,1);Z=(iz+j+1,iz+j);patch(np.array([[(x,hill(x,z),z) for x in X] for z in Z]),k-i,1,'snow',smooth=False,uv=((ix+i)/5,-(iz+j+1)/5,(ix+k)/5,-(iz+j)/5),dens=.42);i=k
    R=np.array([0,6,14,26,44,70]);
    q=[(-14,-34),(42,-34),(42,26),(-14,26)]
    def ring(k,t): # 네모 둘레를 바깥으로
        a,b=np.array(q[k],float),np.array(q[(k+1)%4],float);return a+(b-a)*t
    cen=np.array((14,-4.))
    for k in range(4):
        G=[]
        for r in R:
            row=[]
            for t in np.linspace(0,1,15):
                p=ring(k,t);d=(p-cen);p=p+d/np.linalg.norm(d)*r*1.2;row.append((p[0],hill(*p),p[1]))
            G.append(row)
        G=np.array(G);patch(G,60,84,'snow',smooth=True,dens=.06);P[-1]['U']=G[...,[0,2]]*np.array([1,-1])/17
    FLOOR.append([-14,-34,42,26,GY]);
    for a,b,c1,d in((-14.3,-34,-14,26),(42,-34,42.3,26),(-14,-34.3,42,-34),(-14,26,42,26.3)):solid(a,b,c1,d,-1,3)
    # 울타리, 나무
    def fence(x0,z0,x1,z1,n):
        for i in range(n+1):x=x0+(x1-x0)*i/n;z=z0+(z1-z0)*i/n;yy=hill(x,z);box(x-.06,yy-.2,z-.06,x+.06,yy+1.1,z+.06,'wood',c(.45,.38,.32),skip='b',dens=.6)
        for h in(.45,.9):rod((x0,hill(x0,z0)+h,z0),(x1,hill(x1,z1)+h,z1),.035,'wood',c(.45,.38,.32),n=6,dens=.4)
    for q_ in((-10,-30,34,-30,16),(-10,-30,-10,22,18),(34,-30,34,22,18),(-10,22,9,22,7),(14,22,34,22,7)):
        fence(*q_);a,b,c1,d=q_[:4];solid(min(a,c1)-.1,min(b,d)-.1,max(a,c1)+.1,max(b,d)+.1,-1,3)
    solid(9,21.9,14,22.1,-1,3)
    def pine(x,z,h,sd):
        yy=hill(x,z)-.1;r=np.random.default_rng(sd)
        with at(x,yy,z,r.uniform(0,360),dens=.28):
            rod((0,0,0),(0,h*.9,0),.13*h/6,'wood',c(.34,.26,.2),n=7,r2=.03)
            T_,n=(7,18) if sd<100 else (5,9)
            for i in range(T_):
                f=i/T_;y0=h*(.13+f*.76);R_=h*.24*(1-f*.86);A=np.linspace(0,2*math.pi,n+1);jag=[1+(.10 if j%2 else -.07)+r.uniform(-.07,.07) for j in range(n)];jag.append(jag[0])
                G=np.array([[(R_*g*math.sin(a),y0-R_*.28*g,R_*g*math.cos(a)) for a,g in zip(A,jag)],[(R_*.45*math.sin(a),y0+h*.10,R_*.45*math.cos(a)) for a in A],[(.01*math.sin(a),y0+h*.24,.01*math.cos(a)) for a in A]]);patch(G,R_*5,h*.3,'fabric',c(.17,.27,.22),smooth=True)
                G2=G.copy();G2[0]=G[0]*.55+G[1]*.45;G2[...,1]+=.05;patch(G2,R_*4,h*.2,'snow',c(.96,.98,1),smooth=True);patch(G[:2,::-1],R_*5,.3,'fabric',c(.10,.16,.14),smooth=True)
    r=np.random.default_rng(4);k=0
    spots=[(-7,16),(-6,6),(-8,-6),(-5.5,-14),(-7,-24),(0,-27.5),(6,-28),(28,-27),(31,-18),(30.5,-9),(31,2),(29,10),(31,17),(22,19.5),(4,19),(-3,20)]
    for x,z in spots:pine(x,z,r.uniform(5,8.5),k);k+=1;solid(x-.2,z-.2,x+.2,z+.2,-1,3)
    for i in range(46):
        a=r.uniform(0,6.28);R_=r.uniform(1.28,1.9);x=12+30*R_*math.sin(a);z=-4+34*R_*math.cos(a)
        if -10<x<34 and -30<z<22:continue
        pine(x,z,r.uniform(6,11),100+i)
    # 현관 계단, 처마, 뒷마당 기름통, 우편함
    box(10,GY-.1,12.12,12,0,13.1,'concrete',c(.85,.85,.84),skip='bn');FLOOR.append([10,12,12,13.1,0]);box(9.7,2.6,12.12,12.3,2.72,13.4,'wood',DK);box(9.65,2.72,12.1,12.35,2.86,13.45,'snow',W,skip='n');
    for x in(9.85,12.15):box(x-.06,GY,13.2,x+.06,2.6,13.32,'wood',DK,skip='tb')
    box(7.2,GY-.1,-1,8.4,0,-.12,'concrete',c(.85,.85,.84),skip='bs');FLOOR.append([7.2,-1,8.4,0,0]);p=(CZ+4.8);box(CX-.7,GY-.1,p,CX+.7,0,p+.9,'concrete',c(.85,.85,.84),skip='bn');FLOOR.append([CX-.7,CZ+4,CX+.7,p+.9,0])
    for x,z in((-1.2,1),(-1.25,1.7),(-1.9,1.3)):
        with at(x,GY,z):drum(c(.30,.40,.50))
    with at(9.0,GY,21.2):box(-.05,0,-.05,.05,1.0,.05,'wood',DK);box(-.2,1.0,-.15,.2,1.3,.15,'metal',c(.55,.2,.16));box(-.22,1.3,-.17,.22,1.36,.17,'snow')
    with at(7.4,1.9,21.9):box(-1.1,-.4,-.05,1.1,.45,.0,'wood',DK);
    with at(7.4,1.92,21.91,0):pass
    for x in(6.6,8.2):box(x-.05,GY-.2,21.82,x+.05,1.6,21.92,'wood',DK)
    with at(7.4,1.92,21.835,180):dec('board',1.5,.8)
for r_ in(('hall','라운지',7,0,15,12,0),('kitchen','식당',0,5,7,12,0,3,'tile'),('office','관리실',0,0,7,5,0),('radio','자료실',15,5,24,12,0),('boiler','기계실',15,0,24,5,0,3,'con'),('moon','문수진의 방',0,0,7,4.2,3.2),('dark','암실',15,0,18.8,4.2,3.2,3,'tile'),('kang','강도현의 방',18.8,0,24,4.2,3.2),('bed','안방',0,6,7,12,3.2),('study','서재',7,6,15,12,3.2),('son','윤태오의 방',15,6,20.4,12,3.2),('stair','옥상 계단',20.4,6,24,12,3.2,5.4,'con'),('land','2층 복도',0,0,24,6,3.2),('dome','관측 돔',7.1,-25.9,16.9,-16.1,0,8,'con'),('prep','준비실',17,-25,24,-17,0),('tunnel','지하 통로',20,-22.3,22,0,-2.8,5,'con'),('roof','옥상',0,0,24,12,6.45,9,'snow'),('out','마당',-14,-34,42,26,-.2,30,'snow')):room(*r_)

VTOP['tunnel']=-.05
BLD.update(dome='b',domeout='b',prep='b',tunnel='b');LINKS+=[['hall','land'],['dome','prep'],['prep','tunnel']]
corners()
