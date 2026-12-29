# 종이, 액자, 문패, 핏자국 같은 붙임 그림을 한 장에 모은다
import numpy as np,json,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W=2048;A=Image.new('RGBA',(W,W),(0,0,0,0));R={};cx=cy=rh=0
SER='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc';SAN='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F=lambda p,s:ImageFont.truetype(p,s,index=1)
rnd=random.Random(3);rng=np.random.default_rng(3)
def put(n,im,pad=3):
    global cx,cy,rh
    im=im.convert('RGBA');w,h=im.size
    if cx+w+2*pad>W:cx=0;cy+=rh;rh=0
    assert cy+h+2*pad<=W,(n,cy)
    A.paste(im,(cx+pad,cy+pad));R[n]=[(cx+pad+.5)/W,1-(cy+pad+h-.5)/W,(cx+pad+w-.5)/W,1-(cy+pad+.5)/W];cx+=w+2*pad;rh=max(rh,h+2*pad)
def paper(w,h,c=(232,222,196)):
    n=rng.normal(0,3,(h,w,1))+np.asarray(Image.fromarray(rng.integers(0,255,(6,6),dtype='u1')).resize((w,h),3))[...,None]*.09-12
    return Image.fromarray(np.clip(np.array(c)+n,0,255).astype('u1'))
def scrib(d,x,y,w,n,gap,col=(40,44,70),lw=2):
    for i in range(n):
        xx=x;yy=y+i*gap;end=x+w*(rnd.uniform(.35,.7) if i==n-1 else rnd.uniform(.86,1))
        while xx<end:
            l=rnd.uniform(8,30);p=[(xx+t*l/6,yy+rnd.uniform(-gap*.22,gap*.22)) for t in range(7)];d.line(p,fill=col,width=lw);xx+=l+rnd.uniform(4,8)
def txt(d,x,y,s,f,c=(30,28,26),a='mm'):d.text((x,y),s,font=f,fill=c,anchor=a)
def form(title,n=9,w=200,h=280,c=(230,224,206)):
    im=paper(w,h,c);d=ImageDraw.Draw(im);txt(d,w/2,26,title,F(SER,19))
    for i in range(n):
        y=54+i*(h-70)/n;d.line((14,y,w-14,y),fill=(120,115,105));
    d.line((62,54,62,h-20),fill=(120,115,105));scrib(d,72,54+(h-70)/n/2,w-96,n,(h-70)/n);return im
put('form1',form('보고서'));put('form2',form('점검 일지',11));put('ledger',form('열쇠 대장',10,250,190,(214,218,196)))
def hand(w=200,h=270,n=10,c=(236,228,206),lined=1):
    im=paper(w,h,c);d=ImageDraw.Draw(im);g=(h-40)/n
    if lined:
        for i in range(n):d.line((10,24+i*g+g*.35,w-10,24+i*g+g*.35),fill=(170,180,190))
    scrib(d,18,24,w-36,n,g);return im
put('letter',hand());put('memo',paper(150,150,(238,230,170)));put('note',hand(150,130,5,(240,236,220),0))
b=Image.new('RGB',(400,270));b.paste(hand(200,270,11),(0,0));b.paste(hand(200,270,11),(200,0));d=ImageDraw.Draw(b);d.rectangle((197,0,203,270),fill=(150,140,118));put('openbook',b)
im=paper(110,250,(238,236,230));d=ImageDraw.Draw(im);txt(d,55,22,'영수증',F(SAN,18));[d.line((10,44+i*17,rnd.randint(60,100),44+i*17),fill=(70,70,70),width=2) for i in range(11)];put('receipt',im)
im=paper(260,120,(222,205,170));d=ImageDraw.Draw(im);d.line((0,0,130,66,260,0),fill=(150,130,100),width=2);d.rectangle((222,8,250,40),fill=(150,60,50));put('envelope',im)
# 달력
im=paper(300,340,(240,236,226));d=ImageDraw.Draw(im);txt(d,150,34,'1998  2월',F(SER,30));f=F(SAN,17)
for i,t in enumerate('일월화수목금토'):txt(d,24+i*42,78,t,f,(170,40,30) if i==0 else (40,40,60))
for k in range(1,29):
    c=(k-1)%7;r=(k-1)//7;x=24+c*42;y=112+r*54;txt(d,x,y,str(k),f,(170,40,30) if c==0 else (50,50,50))
    if c==4:d.line((x-13,y+18,x+14,y+16),fill=(30,60,140),width=3)
    if k==26:d.ellipse((x-17,y-17,x+17,y+17),outline=(190,40,30),width=3)
    if k==27:d.line((x-14,y+18,x+14,y+18),fill=(190,40,30),width=3)
put('calendar',im)
# 별 궤적 액자, 강의 그림판
def trails(w,h,deg,seed,cx_,cy_,n=150):
    im=Image.new('RGB',(w*2,h*2),(9,13,28));d=ImageDraw.Draw(im);q=random.Random(seed)
    for i in range(n):
        r=q.uniform(8,1.1*math.hypot(w,h)*1.4);a=q.uniform(0,360);v=int(q.uniform(70,235));c=(v,v,int(min(255,v*1.08)));x,y=cx_*w*2,cy_*h*2;d.arc((x-r,y-r,x+r,y+r),a,a+deg,fill=c,width=q.choice((1,2,2,3)))
    d.ellipse((cx_*w*2-3,cy_*h*2-3,cx_*w*2+3,cy_*h*2+3),fill=(255,255,240))
    d.polygon([(0,h*2),(0,h*1.72),(w*.5,h*1.66),(w,h*1.75),(w*1.5,h*1.62),(w*2,h*1.7),(w*2,h*2)],fill=(3,4,8));return im.resize((w,h),1)
def frame(im,cap=None,m=22,c=(238,232,218)):
    w,h=im.size;o=paper(w+m*2,h+m*2+(24 if cap else 0),c);o.paste(im,(m,m));
    if cap:txt(ImageDraw.Draw(o),(w+2*m)/2,h+m+20,cap,F(SER,15))
    return o
put('trail86',frame(trails(300,220,30,4,.5,.45),'북쪽 하늘 · 두 시간 노출 · 1986. 10. 임재학'))
im=Image.new('RGB',(330,230),(20,34,62));d=ImageDraw.Draw(im);txt(d,165,24,'북쪽 하늘의 별은 어떻게 움직일까?',F(SAN,18),(240,236,220))
for r in (30,55,80):
    d.ellipse((165-r,130-r,165+r,130+r),outline=(70,90,130));
    for a in (20,140,250):
        d.arc((165-r,130-r,165+r,130+r),a,a+45,fill=(250,230,150),width=3)
d.ellipse((161,126,169,134),fill=(255,255,255));txt(d,165,217,'어린이 천문교실',F(SAN,13),(180,190,210));put('poster',im)
im=paper(300,210,(240,232,205));d=ImageDraw.Draw(im);d.rectangle((9,9,290,200),outline=(150,120,50),width=3);txt(d,150,42,'발견 인증서',F(SER,28));txt(d,150,84,'소행성 1987 WH',F(SER,19));txt(d,150,114,'발견자  강도현',F(SER,21));txt(d,150,146,'1987년 11월 16일',F(SER,16));d.ellipse((225,150,262,187),outline=(180,40,30),width=4);put('cert',im)
# 단체 사진: 얼굴은 흐릿하게
im=Image.new('RGB',(300,200),(150,140,116));d=ImageDraw.Draw(im);d.rectangle((0,130,300,200),fill=(110,102,78));d.pieslice((60,10,240,190),180,360,fill=(196,188,166));d.rectangle((60,98,240,140),fill=(172,162,140))
for x,h,c in ((95,66,(60,56,52)),(150,72,(84,76,64)),(205,68,(50,54,60))):
    d.rounded_rectangle((x-16,190-h,x+16,196),8,fill=c);d.ellipse((x-9,172-h,x+9,192-h),fill=(200,176,146))
d.rounded_rectangle((228,140,250,196),7,fill=(46,54,78));d.ellipse((230,122,248,142),fill=(206,182,152));put('group',frame(im.filter(ImageFilter.GaussianBlur(1.2)),None,16))
im=Image.new('RGB',(420,280),(44,54,60));d=ImageDraw.Draw(im);txt(d,210,40,'한별천문대',F(SER,38),(236,226,196));txt(d,210,84,'1983년 문을 열다',F(SER,20),(210,200,170));d.line((40,108,380,108),fill=(210,200,170));
for i,t in enumerate(('1층  라운지 · 식당 · 관리실 · 자료실 · 기계실','2층  안방 · 서재 · 암실 · 직원 방','옥상  촬영대','마당 건너  관측동','읍내까지 28 km · 눈길에는 45분')):txt(d,40,134+i*28,t,F(SAN,15),(226,220,200),'lm')
put('board',im)
im=Image.new('RGB',(330,240),(36,66,120));d=ImageDraw.Draw(im);L=(190,210,240);d.rectangle((20,130,190,215),outline=L,width=2);d.rectangle((140,130,190,165),outline=L,width=2);d.ellipse((60,24,130,94),outline=L,width=2);d.rectangle((134,30,190,84),outline=L,width=2)
for y in range(84,130,8):d.line((165,y,165,y+4),fill=(255,220,120),width=3)
txt(d,262,40,'한별천문대',F(SER,20),L);txt(d,262,66,'배치도 1983',F(SER,16),L);put('blueprint',im)
im=paper(300,150,(236,232,214));d=ImageDraw.Draw(im)
for i in range(0,300,12):d.line((i,0,i,150),fill=(200,170,160))
for i in range(0,150,12):d.line((0,i,300,i),fill=(200,170,160))
d.line([(x,60+(34 if 150<x<163 else 26 if 176<x<192 else 0)+rng.normal(0,1.2)) for x in range(0,300,3)],fill=(40,40,120),width=2);put('thermo',im)
im=paper(600,110,(240,238,226));d=ImageDraw.Draw(im);[d.line((i,0,i,110),fill=(206,214,200)) for i in range(0,600,10)];d.line([(x,40+(x%60)*.5+rng.normal(0,3)-(40 if 520<x<526 else 0)) for x in range(0,600,2)],fill=(30,30,40),width=2);put('radio',im)
im=paper(240,170,(214,208,192));d=ImageDraw.Draw(im);txt(d,120,24,'천문대 연구원 추락사',F(SER,20));[scrib(d,12+k*76,50,64,9,12,(90,90,90),1) for k in range(3)];put('news',im)
for n,t in dict(s_kitchen='식당',s_office='관리실',s_radio='자료실',s_boiler='기계실',s_bed='안방',s_study='서재',s_son='윤태오',s_dark='암실',s_kang='강도현',s_moon='문수진',s_roof='옥상',s_dome='관측동').items():
    im=Image.new('RGB',(150,48),(70,48,30));d=ImageDraw.Draw(im);d.rectangle((3,3,146,44),outline=(190,160,100),width=2);txt(d,75,23,t,F(SER,25),(232,212,160));put(n,im)
im=Image.new('RGB',(230,150),(206,170,40));d=ImageDraw.Draw(im);d.rectangle((6,6,223,143),outline=(30,26,20),width=4);txt(d,115,50,'지하 통로',F(SAN,34));txt(d,115,104,'관계자 외 출입 금지',F(SAN,18));put('warn',im)
im=Image.new('RGB',(260,150),(120,96,52));d=ImageDraw.Draw(im);d.rectangle((6,6,253,143),outline=(210,184,120),width=2);txt(d,130,44,'임재학을 기억하며',F(SER,24),(238,220,170));txt(d,130,84,'1946 – 1987. 11. 16.',F(SER,18),(238,220,170));txt(d,130,116,'이 자리에서 별을 찍다',F(SER,16),(238,220,170));put('plaque',im)
# 시계판
im=Image.new('RGBA',(200,200),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((2,2,198,198),fill=(236,228,206),outline=(90,66,34),width=5)
for i in range(12):
    a=i*math.pi/6;txt(d,100+76*math.sin(a),100-76*math.cos(a),str(i or 12),F(SER,18))
d.line((100,100,100-38,100-26),fill=(20,20,20),width=6);d.line((100,100,100+40,100-56),fill=(20,20,20),width=4);put('clock',im)
im=Image.new('RGBA',(200,200),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((2,2,198,198),fill=(200,170,96),outline=(70,50,20),width=5)
for i in range(72):
    a=i*math.pi/36;r=82 if i%6 else 72;d.line((100+r*math.sin(a),100-r*math.cos(a),100+92*math.sin(a),100-92*math.cos(a)),fill=(40,28,10),width=2 if i%6 else 4)
d.line((100,100,152,60),fill=(120,20,10),width=5);d.ellipse((90,90,110,110),fill=(50,36,14));put('dial',im)
# 풍경 그림
def land(seed,sky,hill):
    q=np.random.default_rng(seed);w,h=220,150;im=Image.new('RGB',(w,h));px=np.zeros((h,w,3))
    for y in range(h):px[y]=np.array(sky[0])*(1-y/h)+np.array(sky[1])*y/h
    for k in range(4):
        b=h*(.45+.14*k);l=b+sum(q.uniform(3,12)/(j+1)*np.sin(np.arange(w)/w*6.28*(j+1)+q.uniform(0,6)) for j in range(5));c=np.array(hill)*(1.35-.28*k)
        for x in range(w):px[int(max(0,l[x])):,x]=c
    return frame(Image.fromarray(np.clip(px+q.normal(0,5,px.shape),0,255).astype('u1')).filter(ImageFilter.ModeFilter(5)),None,14,(224,216,196))
put('paint1',land(5,((90,120,160),(240,200,150)),(70,84,80)));put('paint2',land(9,((40,50,90),(170,130,140)),(50,50,66)))
# 양탄자
im=Image.new('RGB',(380,260),(104,34,30));d=ImageDraw.Draw(im)
for k,c in ((8,(196,160,96)),(14,(40,46,70)),(34,(196,160,96)),(38,(120,44,36))):d.rectangle((k,k,379-k,259-k),outline=c,width=5 if k!=14 else 18)
for i in range(5):
    x=80+i*55;d.polygon([(x,90),(x+22,130),(x,170),(x-22,130)],outline=(196,160,96),fill=(44,50,76))
n=rng.normal(0,9,(260,380,1));put('rug',Image.fromarray(np.clip(np.asarray(im)*.88+n,0,255).astype('u1')))
# 핏자국: 말라붙은 갈색
def blob(w,h,fn,c=(74,12,8),th=.0,soft=.25):
    yy,xx=np.mgrid[0:h,0:w];n=np.asarray(Image.fromarray(rng.integers(0,255,(h//9+2,w//9+2),dtype='u1')).resize((w,h),3))/255-.5;n+=.5*(np.asarray(Image.fromarray(rng.integers(0,255,(h//3+2,w//3+2),dtype='u1')).resize((w,h),3))/255-.5)
    v=fn(xx/w,yy/h)+n*.42;a=np.clip((v-th)/soft,0,1);e=np.clip(1-np.abs(v-th-.12)*7,0,1);rgb=np.array(c)[None,None]*(1.15-.55*e)[...,None]+n[...,None]*10
    return Image.fromarray(np.dstack([np.clip(rgb,0,255),a*225]).astype('u1'))
put('blood_pool',blob(300,260,lambda x,y:.62-np.hypot((x-.5)*1.7,(y-.5)*1.7)))
put('blood_smear',blob(420,130,lambda x,y:.34-np.abs(y-.5-.10*np.sin(x*7))*2.6-np.clip(x-.80,0,1)*3-np.clip(.06-x,0,1)*8-.18*x,soft=.5))
im=np.zeros((180,220,4));o=Image.new('RGBA',(220,180),(0,0,0,0));d=ImageDraw.Draw(o)
for i in range(46):
    r=abs(rnd.gauss(0,1))*3+1.4;x=rnd.gauss(110,46);y=rnd.gauss(90,36);d.ellipse((x-r,y-r*.8,x+r,y+r*.8),fill=(70,11,8,225))
put('blood_drop',o)
o=Image.new('RGBA',(150,170),(0,0,0,0));d=ImageDraw.Draw(o);c=(84,14,10,215);d.ellipse((44,80,108,150),fill=c)
for x0,y0,x1,y1 in ((52,92,26,46),(66,84,54,22),(80,82,82,14),(94,88,108,30),(48,118,14,96)):d.line((x0,y0,x1,y1),fill=c,width=15);d.ellipse((x1-8,y1-8,x1+8,y1+8),fill=c)
o=o.filter(ImageFilter.GaussianBlur(1.4));px=np.asarray(o).astype(float);px[...,3]*=np.clip(.75+.5*(np.asarray(Image.fromarray(rng.integers(0,255,(40,36),dtype='u1')).resize((150,170),3))/255-.4),0,1);put('blood_hand',Image.fromarray(px.astype('u1')))
# 시신이 있던 자리: 흰 테이프
o=Image.new('RGBA',(250,430),(0,0,0,0));d=ImageDraw.Draw(o)
P=[(125,22),(152,34),(158,64),(146,92),(182,106),(214,70),(236,34),(246,46),(224,96),(196,142),(180,160),(176,232),(196,310),(204,400),(180,410),(160,320),(136,250),(116,320),(84,372),(62,404),(44,388),(76,330),(90,240),(80,170),(52,196),(24,244),(8,234),(34,176),(70,112),(104,92),(92,64),(98,34),(125,22)]
d.line(P,fill=(226,224,212,235),width=9,joint='curve');put('outline',o)
o=Image.new('RGBA',(300,160),(0,0,0,0));d=ImageDraw.Draw(o)
for r in (250,257,264,150,156):d.arc((-r,-r+20,r,r+20),8,80,fill=(225,222,214,rnd.randint(70,130)),width=2)
put('scrape',o)
A.save('../tex/decal.webp',quality=88,method=6);json.dump(R,open('decal.json','w'));print(cy+rh,len(R))
