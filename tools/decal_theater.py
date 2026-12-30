matp('paint1','paint_day',340,1.46);put('rug',art('rug',560,382))
for n,t in dict(s_box='특별석',s_booth='조명실',s_film='영사실',s_dress='분장실',s_prop='소품실',s_office='대표실',s_hall='객석',s_ticket='매표소').items():sign(n,t,(92,20,22),(206,170,96),(240,216,160))
sign('s_exit','비상구',(24,96,60),(230,240,230),(240,250,240))
def poster(n,title,sub,lines,bg,fg,seed,pic):
    im=Image.new('RGB',(300,430),bg);d=ImageDraw.Draw(im);pic(d);txt(d,150,300,title,F(SER,42),fg);txt(d,150,342,sub,F(SER,18),fg)
    for i,t in enumerate(lines):txt(d,150,372+i*22,t,F(SAN,14),fg)
    px=np.asarray(im).astype(float)+np.random.default_rng(seed).normal(0,5,(430,300,1));px*=np.linspace(1.03,.93,430)[:,None,None];put(n,Image.fromarray(np.clip(px,0,255).astype('u1')))
def bell(d):
    d.ellipse((70,40,230,200),fill=(226,196,120));d.polygon([(110,205),(122,110),(150,84),(178,110),(190,205)],fill=(40,20,26));d.ellipse((138,196,162,222),fill=(40,20,26));d.rectangle((96,200,204,212),fill=(40,20,26))
def masks(d):
    for x,s in((95,1),(190,-1)):d.ellipse((x-48,70,x+48,190),fill=(236,228,210));d.ellipse((x-28,104,x-10,118),fill=(40,36,60));d.ellipse((x+10,104,x+28,118),fill=(40,36,60));d.arc((x-24,130,x+24,166),0 if s>0 else 180,180 if s>0 else 360,fill=(40,36,60),width=6)
def sea(d):
    for i in range(9):d.line([(x,120+i*14+8*math.sin(x/22+i)) for x in range(0,301,10)],fill=(200,220,232),width=3)
    d.ellipse((190,36,250,96),fill=(240,226,190))
poster('post1','마지막 종','극단 은하 고별 공연',('1991. 10. 24. ~ 10. 26. 저녁 7시 30분','종이 세 번 울리면 불이 꺼진다','은하극장'),(96,22,28),(246,226,180),1,bell)
poster('post2','어릿광대의 봄','극단 은하 제11회 공연',('1990. 4. 7. ~ 4. 15.','은하극장'),(48,44,78),(240,232,214),2,masks);poster('post3','바다로 간 아이','극단 은하 어린이극',('1988. 8. 5. ~ 8. 21.','은하극장'),(34,84,110),(244,240,226),3,sea)
im=Image.new('RGB',(420,280),(150,122,66));px=np.asarray(im).astype(float)+rng.normal(0,6,(280,420,1));im=Image.fromarray(np.clip(px,0,255).astype('u1'));d=ImageDraw.Draw(im);d.rectangle((10,10,409,269),outline=(230,206,140),width=3);C=(46,30,10)
txt(d,210,52,'은하극장',F(SER,42),C);txt(d,210,98,'1987년 9월 15일 문을 열다',F(SER,21),C)
for i,t in enumerate(('1층  로비 · 객석 · 무대 · 분장실 · 대표실','2층  조명실 · 영사실 · 특별석','객석 400석')):txt(d,210,148+i*32,t,F(SAN,18),C)
put('plaque',im)
im=Image.new('RGB',(460,300),(236,234,220));d=ImageDraw.Draw(im);d.rectangle((6,6,453,293),outline=(60,70,110),width=2);I=(44,60,120) # 단면도
d.line([(30,120),(110,120),(110,200),(30,200),(30,60),(110,60),(110,120)],fill=I,width=3);d.line([(110,200),(330,232),(330,200),(430,200),(430,40),(30,40),(30,60)],fill=I,width=3);d.line((330,40,330,90),fill=I,width=3);txt(d,70,160,'로비',F(SAN,18),I);txt(d,70,92,'특별석',F(SAN,18),I);txt(d,215,150,'객석',F(SAN,18),I);txt(d,380,150,'무대',F(SAN,18),I);txt(d,230,272,'은하극장 단면도',F(SER,20),I);put('plan',im)
im=paper(300,400,(238,234,218));d=ImageDraw.Draw(im);txt(d,150,30,'진행표  마지막 종',F(SER,23))
for i in range(12):
    y=60+i*27;d.line((12,y,288,y),fill=(140,136,124));txt(d,20,y+14,f'{i+21}',F(SAN,15),(40,50,90),'lm');scrib(d,64,y+14,210,1,10,(40,50,90),2)
put('cue',im)
im=paper(300,400,(230,226,206));d=ImageDraw.Draw(im);txt(d,150,30,'소품 대장',F(SER,24));d.line((60,52,60,390),fill=(130,124,110))
for i in range(12):y=60+i*27;d.line((12,y,288,y),fill=(140,136,124));scrib(d,72,y+14,200,1,10,(40,50,90),2)
put('propbook',im)
im=Image.new('RGB',(330,210),(250,240,200));d=ImageDraw.Draw(im);d.rectangle((6,6,323,203),outline=(170,40,30),width=5);txt(d,165,46,'음향 주의',F(SAN,30),(170,40,30));txt(d,165,96,'소리는 1초에 340 m',F(SAN,26),(30,30,30));txt(d,165,136,'뒷자리 스피커는 그만큼',F(SAN,19),(30,30,30));txt(d,165,166,'늦게 울리게 맞출 것',F(SAN,19),(30,30,30));put('delay',im)
im=Image.new('RGB',(150,200),(214,204,180));d=ImageDraw.Draw(im);im.paste(paper(130,150,(180,170,150)),(10,10));d.ellipse((52,44,98,96),fill=(214,180,150));d.pieslice((46,34,104,92),180,360,fill=(40,32,30));d.rounded_rectangle((38,98,112,158),14,fill=(200,120,120));im=im.filter(ImageFilter.GaussianBlur(1));put('girl',im)
im=Image.new('RGB',(360,250),(44,44,48));d=ImageDraw.Draw(im) # 조작반 이름표
for i in range(8):txt(d,24+i*44,20,str(i+1),F(SAN,18),(230,220,190));d.line((24+i*44,40,24+i*44,230),fill=(16,16,18),width=8)
put('faders',im)
im=Image.new('RGB',(520,300));px=np.zeros((300,520,3));yy=np.linspace(0,1,300)[:,None]
px[:]=(np.array((26,34,70))*(1-yy)+np.array((150,96,96))*yy)[:,None,:].reshape(300,1,3);im=Image.fromarray(px.astype('u1'));d=ImageDraw.Draw(im);d.ellipse((360,30,420,90),fill=(240,226,180))
for x,w,h in((0,70,90),(60,60,140),(120,80,80),(300,90,110),(380,70,150),(450,80,100)):
    d.rectangle((x,300-h,x+w,300),fill=(20,20,34))
    for k in range(3):d.rectangle((x+12+k*18,300-h+18,x+20+k*18,300-h+32),fill=(232,190,110))
d.polygon([(205,300),(205,120),(250,60),(295,120),(295,300)],fill=(14,14,26));d.polygon([(228,170),(234,134),(250,120),(266,134),(272,170)],fill=(196,160,84));put('backdrop',im)
g('group','g2_1991',400,1.5,Image.new('RGB',(300,200),(70,24,28)),((80,84,(60,60,70)),(126,98,(120,40,40)),(172,92,(40,60,60)),(216,100,(60,50,80)),(260,86,(140,120,90)),(304,90,(50,50,60))))
im=Image.new('RGB',(200,120),(236,230,212));d=ImageDraw.Draw(im);txt(d,100,34,'금연',F(SAN,36),(180,30,26));txt(d,100,84,'NO SMOKING',F(SAN,18),(60,60,60));put('nosmoke',im)
face('eclock',9,30)
