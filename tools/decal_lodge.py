matp('paint1','paint_day',400,1.46);matp('paint2','paint_night',400,1.46);put('rug',art('rug',640,437))
for n,t in dict(s_kitchen='주방',s_owner='주인',s_son='백승우',s_club='손님 1',s_doc='손님 2').items():sign(n,t)
sign('s_shed','창고 · 발전기',w=230)
im=Image.new('RGB',(460,300),(86,58,34));d=ImageDraw.Draw(im);px=np.asarray(im).astype(float)+rng.normal(0,5,(300,460,1))+np.sin(np.arange(300)/5+np.sin(np.arange(300)/23)*3)[:,None,None]*5;im=Image.fromarray(np.clip(px,0,255).astype('u1'));d=ImageDraw.Draw(im);C=(240,222,178)
txt(d,230,46,'곰골산장',F(SER,46),C);txt(d,230,92,'해발 1,140 m · 1971년 지음',F(SER,20),C);d.line((40,116,420,116),fill=C,width=2)
for i,t in enumerate(('거실 난로는 산장지기만 만질 것','방 난로는 약하게. 기름이 귀합니다','촛불은 방에 들이지 마십시오','눈이 1 m를 넘으면 내려가지 마십시오')):txt(d,44,142+i*36,t,F(SAN,19),C,'lm')
put('board',im)
cal('calendar','1994  1월',6,31,(15,16))
face('eclock',8,26);face('wclock',8,30,(90,60,30),(238,230,206))
# 화투 점수표
im=paper(300,390,(238,234,220));d=ImageDraw.Draw(im);txt(d,150,32,'1/15 밤  점수',F(SER,26),(40,50,90));X=(76,128,180,232)
for i,t in enumerate(('승우','순례','경태','달수')):txt(d,X[i]+10,72,t,F(SAN,16),(40,50,90))
for i in range(8):
    y=100+i*34;d.line((14,y+17,286,y+17),fill=(150,150,140))
    for x in X:txt(d,x+10,y,str(rnd.randint(-9,15)),F(SAN,17),(50,50,70))
put('score',im)
# 적설 야장
im=paper(300,400,(236,238,224));d=ImageDraw.Draw(im);txt(d,150,30,'적설 관측 야장',F(SER,24))
for i in range(13):
    y=58+i*25;d.line((12,y,288,y),fill=(130,140,120));txt(d,20,y+13,f'{(18*60+i*60)//60%24:02d}:00',F(SAN,14),(40,50,90),'lm');txt(d,110,y+13,str(31+i*2),F(SAN,14),(40,50,90),'lm');scrib(d,160,y+13,110,1,10,(40,50,90),2)
put('snowlog',im)
im=paper(300,200,(222,226,206));d=ImageDraw.Draw(im);txt(d,150,26,'발전기 운전 일지',F(SER,22))
for i in range(6):d.line((12,50+i*24,288,50+i*24),fill=(120,130,110));
scrib(d,30,62,240,5,24,(40,50,90),2);put('genlog',im)
# 자기 기록 장치 종이
im=paper(420,150,(240,236,218));d=ImageDraw.Draw(im);[d.line((i,0,i,150),fill=(206,180,170)) for i in range(0,420,14)];[d.line((0,i,420,i),fill=(206,180,170)) for i in range(0,150,14)];d.line([(x,120-x*.17-(6*math.sin(x*.05))) for x in range(0,420,4)],fill=(36,40,120),width=3);put('chart',im)
# 최고최저 온도계
im=Image.new('RGB',(150,360),(232,226,208));d=ImageDraw.Draw(im);d.rectangle((3,3,146,356),outline=(90,60,36),width=6);txt(d,75,26,'최고  최저',F(SAN,17))
for sx,lab in((48,1),(102,-1)):
    d.line((sx,54,sx,318),fill=(180,180,176),width=9)
    for k in range(-10,51,5):
        y=306-(k+10)*4.1 if lab>0 else 60+(k+10)*4.1;d.line((sx-16,y,sx-6,y),fill=(50,50,50),width=2)
d.arc((48,300,102,344),0,180,fill=(180,180,176),width=9);d.line((48,240,48,318),fill=(150,30,24),width=7);d.line((102,238,102,318),fill=(150,30,24),width=7);d.rectangle((42,104,54,114),fill=(20,40,120));d.rectangle((96,140,108,150),fill=(20,40,120));put('maxmin',im)
im=Image.new('RGB',(420,290),(210,228,240));d=ImageDraw.Draw(im);d.polygon([(0,290),(0,150),(110,60),(200,130),(300,40),(420,140),(420,290)],fill=(246,248,252))
for a,b in(((120,80),(60,280)),((290,60),(210,284)),((310,60),(360,284))):d.line((*a,*b),fill=(210,60,50),width=5)
d.rectangle((0,238,420,290),fill=(30,60,110));txt(d,210,264,'설봉 스키장 조감도 1995 개장 예정',F(SAN,19),(255,255,255));put('ski',im)
im=paper(300,210,(226,216,186));d=ImageDraw.Draw(im);q=np.random.default_rng(3)
for k in range(9):d.line([(150+(30+k*17)*math.cos(a)*(1+.12*math.sin(3*a+k*.3)),105+(18+k*12)*math.sin(a)*(1+.1*math.sin(2*a))) for a in np.linspace(0,6.3,60)],fill=(150,110,70),width=1)
d.line([(20,190),(80,150),(120,120),(150,104),(210,80),(280,30)],fill=(170,40,30),width=4);txt(d,224,190,'곰골 등산 지도',F(SER,18));put('map',im)
snow=Image.new('RGB',(300,200),(196,206,222));d=ImageDraw.Draw(snow);d.polygon([(40,120),(150,46),(260,120)],fill=(240,244,250));d.rectangle((60,120,240,176),fill=(98,68,44));d.rectangle((0,168,300,200),fill=(236,240,246))
g('group','g1_1994',480,1.5,snow,((70,84,(70,60,50)),(118,96,(150,60,50)),(164,98,(60,84,70)),(208,92,(60,66,96)),(250,80,(130,120,100)),(294,88,(84,70,60)),(336,90,(50,60,70)),(380,84,(120,60,60))))
# 물이 마른 자국, 보리차가 마른 자국: 가장자리가 진하다
def ring(w,h,c,seed,al=150):
    yy,xx=np.mgrid[0:h,0:w];r=np.random.default_rng(seed);n=np.asarray(Image.fromarray(r.integers(0,255,(7,8),dtype='u1')).resize((w,h),3))/255-.5;v=.44-np.hypot((xx/w-.5),(yy/h-.5))+n*.13;a=np.clip(v*40,0,1)*(.28+.72*np.clip(1-np.abs(v-.018)*34,0,1));return Image.fromarray(np.dstack([np.full((h,w),c[0]),np.full((h,w),c[1]),np.full((h,w),c[2]),a*al]).astype('u1'))
put('stain_w',ring(240,190,(214,206,190),4,165));put('stain_t',ring(420,300,(92,52,22),9,200));put('melt',ring(260,180,(62,34,20),12,235))
im=paper(230,330,(228,222,204));d=ImageDraw.Draw(im);txt(d,115,34,'등유 난로',F(SER,26));txt(d,115,64,'사용 설명서',F(SER,19));d.rounded_rectangle((60,96,170,226),10,outline=INK,width=4);d.rectangle((74,120,156,176),outline=INK,width=3);d.ellipse((104,188,126,210),outline=INK,width=3);scrib(d,24,256,180,4,18,INK,2);put('manual',im)
im=Image.new('RGB',(300,220),(176,38,30));d=ImageDraw.Draw(im);txt(d,150,54,'산악 구조대',F(SAN,30),(250,240,220));txt(d,150,104,'조난 신고 무전',F(SAN,24),(250,240,220));txt(d,150,158,'채널 9',F(SAN,40),(255,232,120));put('sos',im)

# 손님 방 2에 꽂힌 즉석 사진 세 장
for n,f,t in(('snap1','o1_shed',"'94 1 15 21:55"),('snap2','o1_ice1',"'94 1 15 16:40"),('snap3','o1_ice2',"'94 1 16 09:10")):
    m=Image.open(f'../img/{f}.webp').convert('RGB').resize((200,133),Image.LANCZOS);d=ImageDraw.Draw(m);txt(d,146,122,t,F(SAN,13),(255,150,60));im=Image.new('RGB',(216,176),(240,238,230));im.paste(m,(8,8));put(n,im)
