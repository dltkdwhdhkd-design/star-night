# 산장과 극장의 붙임 그림 한 장. MAP=lodge python3 decal_map.py
import os
MAP=os.environ['MAP'];src=open('decal.py').read();exec(src[:src.index('# 달력')].replace("GEO=json.load(open('decal_geo.json'))","GEO={}").replace("assert abs(w/h/ratio(n)-1)<.03","assert 1"))
E.clear();W=2048
def ratio(n):
    a,b=E[n].size;return a/b
exec(src[src.index('def frame(im'):src.index("put('trail86'")]);exec(src[src.index('def blob('):src.index("put('blood_pool'")])
SZ_=lambda w,r:(w,round(w/r))
def page(n,ar,w,r,lines,x0,y0,gap,title=None,box=None,col=(38,51,82),lw=3):
    W_,H_=SZ_(w,r);im=art(ar,W_,H_,box).convert('RGB');d=ImageDraw.Draw(im)
    if title:txt(d,W_/2,H_*.09,title,F(SER,int(W_*.095)))
    scrib(d,W_*x0,H_*y0,W_*(1-2*x0),lines,H_*gap,col,lw);put(n,im)
INK=(60,58,54)
page('letter','paper_letter',300,.74,13,.1,.10,.0625);page('form1','paper_form',300,.71,10,.14,.20,.072,'보고서',col=INK,lw=2);page('form2','paper_form',300,.71,11,.14,.20,.066,'점검표',col=INK,lw=2)
W_,H_=480,324;im=Image.new('RGB',(W_,H_));p=art('paper_note',W_//2,H_).convert('RGB');im.paste(p.transpose(0),(0,0));im.paste(p,(W_//2,0));d=ImageDraw.Draw(im)
for x in(24,W_//2+34):scrib(d,x,34,W_//2-66,11,31,(38,51,82),3)
put('openbook',im);m=art('paper_memo',200,200).convert('RGB');d=ImageDraw.Draw(m);scrib(d,24,40,150,5,28);put('memo',m)
im=paper(260,120,(222,205,170));d=ImageDraw.Draw(im);d.line((0,0,130,66,260,0),fill=(150,130,100),width=2);d.rectangle((222,8,250,40),fill=(150,60,50));put('envelope',im)
im=art('paper_receipt',160,364).convert('RGB');d=ImageDraw.Draw(im);txt(d,80,40,'영수증',F(SAN,24));[d.line((18,78+i*24,rnd.randint(80,140),78+i*24),fill=(80,80,84),width=3) for i in range(10)];put('receipt',im)
def matp(n,srcn,w,r,m=20,c=(224,216,196)):
    W_,H_=SZ_(w,r);im=paper(W_,H_,c);im.paste(art(srcn,W_-2*m,H_-2*m).convert('RGB'),(m,m));put(n,im)
def sign(n,t,c=(70,48,30),l=(190,160,100),f=(232,212,160),w=150):
    im=Image.new('RGB',(w,48),c);d=ImageDraw.Draw(im);d.rectangle((3,3,w-4,44),outline=l,width=2);txt(d,w/2,23,t,F(SER,25),f);put(n,im)
def people(w,h,back,P): # 받은 단체 사진이 오기 전까지 쓰는 흐린 사진
    im=back.resize((w,h));d=ImageDraw.Draw(im)
    for x,k,c in P:d.rounded_rectangle((x-15,h-8-k,x+15,h-4),8,fill=c);d.ellipse((x-9,h-26-k,x+9,h-6-k),fill=(204,178,148))
    return im.filter(ImageFilter.GaussianBlur(1.3))
def cal(n,title,first,days,marks=()):
    im=paper(300,340,(240,236,226));d=ImageDraw.Draw(im);txt(d,150,34,title,F(SER,28));f=F(SAN,17)
    for i,t in enumerate('일월화수목금토'):txt(d,24+i*42,78,t,f,(170,40,30) if i==0 else (40,40,60))
    for k in range(1,days+1):
        c=(k-1+first)%7;r=(k-1+first)//7;x=24+c*42;y=108+r*44;txt(d,x,y,str(k),f,(170,40,30) if c==0 else (50,50,50))
        if k in marks:d.ellipse((x-16,y-16,x+16,y+16),outline=(190,40,30),width=3)
    put(n,im)
def face(n,h,m,rim=(40,40,44),bg=(240,240,234),w=220):
    im=Image.new('RGBA',(w,w),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((2,2,w-2,w-2),fill=bg,outline=rim,width=9);C=w/2
    for i in range(60):
        a=i*math.pi/30;l=12 if i%5==0 else 6;q=.43*w;d.line((C+q*math.sin(a),C-q*math.cos(a),C+(q-l)*math.sin(a),C-(q-l)*math.cos(a)),fill=(30,30,30),width=3 if i%5==0 else 1)
    for i in range(12):a=i*math.pi/6;txt(d,C+.31*w*math.sin(a),C-.31*w*math.cos(a),str(i or 12),F(SAN,20))
    for a,l,t in(((h%12+m/60)*30,.20,8),(m*6,.31,5)):a=math.radians(a);d.line((C,C,C+l*w*math.sin(a),C-l*w*math.cos(a)),fill=(20,20,20),width=t)
    d.ellipse((C-6,C-6,C+6,C+6),fill=(20,20,20));put(n,im)
def g(n,name,w,r,back,P):
    if os.path.exists('art/'+name+'.webp'):matp(n,name,w,r,14,(236,230,216))
    else:im=people(w-40,round(w/r)-40,back,P);o=paper(w,round(w/r),(236,230,216));o.paste(im,(20,20));put(n,o)
for n,w_,s_ in(('blood_pool',360,1),('blood_smear',480,1),('blood_drop',260,0)):
    m=Image.open('art/'+n+'.webp').convert('RGBA');m=m.crop(m.getchannel('A').point(lambda v:255*(v>30)).getbbox());h=round(w_*m.size[1]/m.size[0]);m=m.resize((w_,h),Image.LANCZOS);p=np.asarray(m).astype(float).copy();a=p[...,3:]/255;c=(p[...,:3]*a).sum((0,1))/a.sum();p[...,:3]=np.where(a>.05,p[...,:3],c);put(n,Image.fromarray(p.astype('u1')))
i=src.index("o=Image.new('RGBA',(250,430)");exec(src[i:src.index("o=Image.new('RGBA',(300,160)")])
exec(open(f'decal_{MAP}.py').read())
geo={n:[0,0,E[n].size[0],E[n].size[1]] for n in E}
_s=[n for n in E];pack();A=A.crop((0,0,W,W));A.save(f'../tex/{MAP}_decal.webp',quality=88,method=6);json.dump(R,open(f'decal_{MAP}.json','w'));json.dump(geo,open(f'decal_geo_{MAP}.json','w'));print(MAP,len(E),'장')
