"""녹음을 잘라 섞고 음량을 맞춰 snd/ 를 만든다.   python3 sound.py <음원 폴더>
음원은 모두 CC0. 출처는 snd/SOURCES.md. 피아노 곡은 이 파일의 악보를 Meta 피아노 음색으로 렌더한 것."""
import subprocess,sys,os,json,struct,glob,numpy as np
from scipy import signal
SR=48000;SRC=sys.argv[1].rstrip('/')+'/';OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','snd','');rng=np.random.default_rng(7)
O=SRC+'Meta-open-sound/corpora/oculus-audio-pack/ogg/';P=SRC+'Meta-open-sound/systems/instruments/meta-piano/ogg/INSPiano_';L=SRC+'CC0-Public-Domain-Sounds/';W=L+'100-CC0-wood-metal-SFX/';H=L+'100-CC0-SFX/';K=L+'kenney_rpgaudio/Audio/';I=L+'kenney_impactsounds/Audio/';F=SRC+'Free-SFX/Owlish/Sound Effects Pack/';JM=glob.glob(SRC+'Free-SFX/Freesound/Nature/557188*')[0];RE=SRC+'free-sfx-library/sounds/redeclipse-ambience/'
C={}
def load(f,ch=1):
    if (f,ch) not in C:
        assert os.path.exists(f),f
        pan=['-af','pan=mono|c0=c0'] if f.endswith('.opus') and ch==1 else ['-ac',str(ch)]   # 위상이 뒤집힌 스테레오가 많아 한쪽만 쓴다
        r=subprocess.run(['ffmpeg','-v','error','-i',f,*pan,'-f','f32le','-ar',str(SR),'-'],capture_output=True).stdout
        x=np.frombuffer(r,np.float32).astype(float);C[f,ch]=x if ch==1 else x.reshape(-1,ch)
    return C[f,ch].copy()
o=lambda n:load(glob.glob(O+n+'*')[0])
def fade(x,a=.003,b=.04):
    x=x.copy();na,nb=min(len(x),int(a*SR)),min(len(x),int(b*SR));r=(slice(None),)+(None,)*(x.ndim-1)
    if na:x[:na]*=np.sin(np.linspace(0,np.pi/2,na))[r]**2
    if nb:x[-nb:]*=np.cos(np.linspace(0,np.pi/2,nb))[r]**2
    return x
def cut(x,a=0,b=None,fa=.003,fb=.05):return fade(x[int(a*SR):None if b is None else int(b*SR)],fa,fb)
def trim(x,db=-46):
    e=np.abs(x);i=np.flatnonzero(e>e.max()*10**(db/20));return x[max(0,i[0]-96):i[-1]+240]
def pitch(x,r):
    n=int(len(x)/r);s=signal.sosfiltfilt(signal.butter(6,min(.98,.95/max(r,1)),output='sos'),x) if r>1 else x;return np.interp(np.arange(n)*r,np.arange(len(s)),s)
def flt(x,f,k,n=2):return signal.sosfilt(signal.butter(n,f,k,fs=SR,output='sos'),x,axis=0)
def lp(x,f,n=2):return flt(x,f,'low',n)
def hp(x,f,n=2):return flt(x,f,'high',n)
def bright(x,f,db):return x+hp(x,f,1)*(10**(db/20)-1)
def mix(*L):
    n=max(int(t*SR)+len(x) for x,t,g in L);y=np.zeros(n)
    for x,t,g in L:i=int(t*SR);y[i:i+len(x)]+=x*10**(g/20)
    return y
def loud(x):   # 귀에 들리는 크기에 가깝게: 저음을 덜어낸 가장 큰 50 ms
    k=bright(hp(x if x.ndim==1 else x.mean(1),90),1500,4);w=int(.05*SR);k=np.pad(k,(0,max(0,w-len(k))));e=np.convolve(k**2,np.ones(w)/w,'valid');return 10*np.log10(e.max()+1e-12)
def lev(x,db):
    x=hp(x,35);x=x*10**((db-loud(x))/20);m=np.abs(x).max();return x if m<.89 else np.tanh(x/m*1.15)/np.tanh(1.15)*.89
S={}
def add(n,xs,db,fb=.04):
    S[n]=[fade(trim(lev(x,db)),.001,fb) for x in xs]
nz=lambda f:lev(trim(load(f)),-20)
# ---------- 발소리 ----------
kf=[nz(K+f'footstep0{i}.ogg') for i in range(10)];ww=[lev(o(f'FEETHmn_ShoeWoodWalk_OS_0{i}'),-20) for i in range(1,6)];wr=[lev(o(f'FEETHmn_ShoeWoodRun_OS_0{i}'),-20) for i in range(1,6)]
add('wood',[mix((pitch(kf[i],.90+.02*(i%4)),0,-2),(ww[i%5],.004,-3)) for i in range(10)],-24)
add('woodR',[mix((pitch(kf[i],.96+.02*(i%4)),0,-3),(wr[i%5],0,0)) for i in range(6)],-21)
cw=[lev(bright(o(f'FEETHmn_ShoeConcreteWalk_OS_0{i}'),900,10),-20) for i in range(1,6)];cr=[lev(bright(o(f'FEETHmn_ShoeConcreteRun_OS_0{i}'),900,10),-20) for i in range(1,6)];gr=[hp(nz(L+f'100-cc0-sfx-2/sfx100v2_footstep_0{i}.ogg'),1200) for i in (1,2)]
add('con',[mix((cw[i%5] if i<5 else pitch(cw[i%5],.93),0,0),(cut(gr[i%2],.05,.3,.02,.1),.01,-14)) for i in range(8)],-24)
add('conR',[mix((cr[i],0,0),(cut(gr[i%2],.05,.25,.02,.1),.005,-15)) for i in range(5)],-21)
kc=[nz(I+f'footstep_concrete_00{i}.ogg') for i in range(5)]
add('tile',[mix((bright(cw[i%5],1500,5),0,-1),(hp(pitch(kc[i%5],1.25),300),.002,-5)) for i in range(7)],-24)
add('tileR',[mix((bright(cr[i],1500,5),0,0),(hp(pitch(kc[i],1.25),300),0,-5)) for i in range(5)],-21)
sw=[cut(lev(o(f'FEETHmn_ShoeSnowWalk_OS_0{i}'),-20),0,.75,.002,.3) for i in range(1,6)];sr=[lev(o(f'FEETHmn_ShoeSnowRun_OS_0{i}'),-20) for i in range(1,6)];ks=[nz(I+f'footstep_snow_00{i}.ogg') for i in range(5)]
add('snow',[mix((hp(sw[i%5],110),0,0),(pitch(ks[i%5],.85),.0,-5)) for i in range(5)]+[mix((hp(pitch(sw[i],.92),110),0,0),(ks[(i+2)%5],.02,-6)) for i in range(4)],-23,.12)
add('snowR',[mix((hp(sr[i],110),0,0),(ks[i],0,-4)) for i in range(5)],-20,.08)
# 낡은 마루가 밟힐 때
c1,c2=o('WOODFric_CreaksCreepy_OS_01'),o('WOODFric_CreaksCreepy_OS_02')
rough=lambda x,s:x*np.interp(np.arange(len(x)),np.linspace(0,len(x),max(4,int(len(x)/SR*26))),np.random.default_rng(s).uniform(.25,1,max(4,int(len(x)/SR*26))))   # 나무가 걸렸다 풀리는 떨림
add('creak',[cut(rough(pitch(lp(c2,3500),r),i),a/r,a/r+.34,.05,.2) for i,(r,a) in enumerate(((.72,2.45),(.6,2.75),(.8,3.0),(.66,.2)))]+[pitch(load(W+f'wood_squeak_0{i}.ogg'),.8) for i in(1,2)],-33,.15)
# ---------- 문 ----------
ko,kq=o('DOORHdwr_OfficeDoorKnob'),o('DOORHdwr_FrontDoorKnob');fo,fc,oc=o('DOORWood_FrontDoorOpen'),o('DOORWood_FrontDoorClose'),o('DOORWood_OfficeDoorClose')
hin=[cut(pitch(lp(c2,5000),.80),.45,1.55,.12,.45),cut(pitch(lp(c1,5000),.66),3.6,4.7,.12,.5),cut(pitch(lp(c2,5000),.68),2.2,3.4,.15,.5)]
add('doorO',[mix((lev(cut(ko,0,.22),-24),0,0),(lev(fo,-20),.10,0),(lev(h,-31),.24,0)) for h in hin],-21,.3)
add('doorC',[mix((lev(cut(hin[i],0,.35,.08,.15),-33),0,0),(lev(x,-18),.16,0),(lev(lp(fc,300),-26),.40+.02*i,0)) for i,x in enumerate((oc,pitch(oc,.92)))],-18,.12)
ho,hc=o('DOORMetl_HatchOpen'),o('DOORMetl_HatchClose');ms=[o('METLFric_ScratchCreepy_OS_01'),o('METLFric_ScratchCreepy_OS_02')]
grn=[cut(pitch(lp(m,4200),r),a,a+1.3,.15,.6) for m,r,a in ((ms[0],.52,.5),(ms[1],.47,.9))]
add('steelO',[mix((lev(cut(ko,0,.2),-25),0,0),(lev(hp(ho,60),-18),.08,0),(lev(g,-29),.22,0)) for g in grn],-19,.4)
add('steelC',[mix((lev(cut(g,0,.4,.1,.15),-32),0,0),(lev(hp(pitch(hc,r),55),-15),.18,0)) for g,r in zip(grn,(1,.93))],-16,.5)
add('rattle',[mix((lev(cut(ko,0,.52,.003,.1),-23),0,0),(lev(lp(fc,500),-27),.10,0),(lev(lp(fc,500),-29),.31,0)),mix((lev(cut(kq,0,.6,.003,.1),-23),0,0),(lev(lp(fc,450),-27),.14,0),(lev(lp(fc,450),-29),.38,0))],-23,.1)
add('rattleM',[mix((lev(cut(ko,0,.5,.003,.1),-24),0,0),(lev(cut(hp(ho,120),0,.5,.002,.3),-24),.12,0),(lev(cut(hp(ho,120),0,.5,.002,.3),-27),.34,0))],-21,.2)
u1,u2,u3=(o(f'MECHLock_DoorUnlockKey_OS_0{i}') for i in (1,2,3));add('unlock',[cut(pitch(u2,1.12),.1,1.5,.01,.2),cut(pitch(u3,1.2),.04,1.45,.01,.2)],-22)
# ---------- 서랍, 옷감 ----------
d1,d2,e1,e2=o('DRWRWood_DrawerOpen_OS_01'),o('DRWRWood_DrawerOpen_OS_02'),o('DRWRWood_DrawerClose_OS_01'),o('DRWRWood_DrawerClose_OS_02')
add('drawO',[cut(d1,.05,1.15,.01,.4),cut(d2,0,1.0,.01,.25),cut(pitch(d1,1.1),.05,1.05,.01,.4)],-24,.2)
add('drawC',[cut(e1,.45,1.6,.03,.2),cut(e2,.65,1.39,.03,.05),cut(pitch(e1,1.08),.42,1.5,.03,.2)],-21,.08)
bl=[load(F+f'Cloth, Rustle/{n}.opus') for n in('320142__owlstorm__blanket-movement-4','320144__owlstorm__blanket-movement-6','320138__owlstorm__blanket-movement-2')]
add('pillow',[cut(hp(trim(b,-30),120),0,.9,.02,.3) for b in bl],-26,.2)
add('cloth',[lev(o(f'CLOTHMvmt_ClothingMovement_OS_0{i}'),-24) for i in range(1,5)],-27,.1)
# ---------- 살펴보기 ----------
pg=load(F+'Paper/paper-sketchbook-page-flips-1.opus');cr0=o('PAPRHndl_PaperCrumple');bt=o('PAPRHndl_BookPageTurns')
add('paper',[hp(load(H+f'paper_0{i}.ogg'),200) for i in(1,2,4)]+[cut(cr0,.25,.85,.02,.25),cut(cr0,1.3,1.85,.03,.25)],-28,.12)
add('page',[load(K+f'bookFlip{i}.ogg') for i in(1,2,3)]+[cut(hp(bt,90),.25,.75,.02,.15),cut(hp(bt,90),1.65,2.2,.02,.2)],-27,.1)
add('bookO',[cut(o('OBJBook_BookOpen_OS_01'),0,1.0,.01,.2)],-25);add('bookC',[o('OBJBook_BookClose')],-25)
add('map',[cut(cr0,.1,1.5,.02,.5)],-28,.3)
add('photo',[mix((lev(o('PLASImpt_PlasticObjDrop'),-30),0,0),(lev(hp(load(H+'paper_03.ogg'),300),-30),.05,0))],-29)
add('case',[o('OBJLug_CaseOpen')],-24);add('ebox',[o('METLHndl_ElectricBoxOpen')],-24);add('safe',[mix((lev(cut(o('MECHLvr_LeverPull_OS_02'),0,1),-24),0,0),(lev(hp(ho,60),-22),.75,0),(lev(cut(grn[0],0,.9,.1,.5),-31),.85,0))],-21,.4)
add('metal',[cut(o('METLImpt_MetalObjDrop_OS_03'),0,.8,.001,.4),cut(o('MECHLvr_LeverPull_OS_04'),0,.7,.001,.2)],-27)
add('plastic',[o('PLASImpt_PlasticObjDrop'),o('MECHSwtch_SwitchSmallOff_OS_01')],-28);add('glass',[cut(pitch(o('CERMImpt_CeramicSmallImpact'),1.15),0,.8,.001,.4)],-29,.2)
add('leather',[cut(o('OBJBag_KnapsackLeatherOpen'),0,1.1,.01,.3)],-28)
add('key',[o('OBJKey_KeyDrop_OS_01'),load(W+'keys_06.ogg'),load(W+'keys_05.ogg')],-25,.15)
pc=load(F+'Paper/pencil-scratch-1.opus');add('pencil',[cut(hp(pc,350),a,a+1.5,.02,.25) for a in(1.5,6.0)],-28,.15);add('write',[cut(hp(pc,350),a,a+.45,.02,.12) for a in(3.2,8.4,12.1,15.3)],-31,.1)
add('dialt',[load(H+'switch_02.ogg'),o('MECHSwtch_SwitchSmallOn_OS_02')],-28)
add('torch',[o('MECHSwtch_SwitchSmallOn_OS_01'),o('MECHSwtch_SwitchSmallOff_OS_02')],-26)
add('stamp',[mix((lev(o('OBJBook_BookClose'),-22),0,0),(lev(hp(load(H+'paper_01.ogg'),300),-31),.16,0))],-21)
# ---------- 무전: 누름단추, 잡음, 끊기는 꼬리 ----------
ptt=lev(o('MECHSwtch_SwitchSmallOff_OS_02'),-30);air=lev(flt(load(H+'noise_02.ogg'),[500,2900],'band',3),-24)
def static(d,s):
    n=int(d*SR);x=flt(np.random.default_rng(s).standard_normal(n+SR),[480,2900],'band',3)[SR:];a=np.interp(np.arange(n),np.linspace(0,n,int(d*45)+2),np.random.default_rng(s+1).uniform(.55,1,int(d*45)+2));x=np.tanh(x*a*2.2);return fade(x,.004,.03)
add('radio',[mix((ptt,0,0),(lev(static(.30,3),-24),.05,0),(lev(static(.95,5)*np.linspace(1,.35,int(.95*SR)),-35),.35,0),(lev(static(.16,8),-23),1.30,0),(ptt,1.46,-3))],-25,.03)
add('ptt',[mix((ptt,0,0),(lev(static(.09,11),-31),.03,0))],-31,.02)
# ---------- 선반 ----------
dr=o('WOODFric_LargeWoodMetalDrag');add('drag',[cut(dr,.1,2.6,.05,.3)],-21,.25)
add('thud',[mix((lev(o('WOODImpt_LargeWoodDrop'),-15),0,0),(lev(hp(hc,70),-19),.02,0),(lev(o('METLImpt_BucketDrop'),-29),.12,0))],-13,.4)
# ---------- 가끔 들리는 소리 ----------
wd=load(RE+'water_drops.ogg');on=[.68,2.15,4.15,5.2,7.05,9.65]
add('drip',[cut(wd,t-.02,t+.5,.002,.25) for t in on],-29,.3)
add('house',[cut(rough(pitch(lp(c2,1800),.42),5),5.3,8.0,.4,1.2),cut(rough(pitch(lp(c2,1700),.36),6),6.6,9.4,.5,1.3)]+[lp(pitch(load(W+f'wood_cracking_0{i}.ogg'),.6),2600) for i in(1,2,4)]+[lp(pitch(load(W+f'wood_squeak_0{i}.ogg'),.6),1600) for i in(1,2)],-34,.3)
add('window',[lp(mix((lev(cut(o('DOORGlas_GlassDoorClose'),0,.6,.002,.2),-24),0,0),(lev(cut(o('DOORGlas_GlassDoorOpen'),0,.5,.002,.2),-29),.28,0),(lev(cut(o('DOORGlas_GlassDoorClose'),0,.5,.002,.2),-31),.47,0)),2600)],-32,.2)
add('hull',[cut(pitch(lp(m,2600),r),a,a+3.2,.6,1.6) for m,r,a in((ms[0],.33,1.2),(ms[1],.30,1.6),(ms[0],.26,3.5))]+[lp(pitch(load(W+f'metal_sheet_0{i}.ogg'),.45),1800) for i in(1,6)],-33,.6)
add('slump',[lp(mix((o('FEETHmn_ShoeSnowLand_OS_02'),0,0),(pitch(o('FEETHmn_ShoeSnowLand_OS_01'),.6),.18,2),(pitch(o('FEETHmn_ShoeSnowLand_OS_02'),.5),.35,0)),1400)],-32,.4)
# ---------- 바탕 소리 ----------
def loop(x,s=3.0):   # 끝을 앞머리와 겹쳐 이음매를 없앤다
    n=int(s*SR);t=np.linspace(0,np.pi/2,n)[:,None];y=x[:-n].copy();y[:n]=x[:n]*np.sin(t)+x[-n:]*np.cos(t);return y
def even(x,w=6):   # 큰 돌풍만 살짝 눌러 다른 소리를 덮지 않게
    e=np.sqrt(signal.fftconvolve((x**2).mean(1),np.hanning(int(w*SR))/np.hanning(int(w*SR)).sum(),'same')+1e-12);return x*((np.median(e)/e)**.6)[:,None]
def rms(x,db):return x*10**((db-10*np.log10((hp(x,70)**2).mean()))/20)
def side(x,k):m=x.mean(1,keepdims=True);return m+(x-m)*k
jm=side(load(JM,2),.55);jm=jm[SR:int(44.5*SR)];tone=load(glob.glob(O+'AMBHome_RoomTone_LOOP_01*')[0],2)[:len(jm)];wv=load(glob.glob(O+'WINDVege_LightWind*')[0]);wv=np.stack([wv[2*SR:2*SR+len(jm)],wv[23*SR:23*SR+len(jm)]],1);wv=side(wv,.7)
BED={'out':rms(even(rms(lp(hp(wv,80),4200),-24)+rms(hp(jm,90),-27),9),-25),
 'house':rms(rms(lp(tone,900),-33)+rms(lp(hp(jm,60),260,3),-31)+rms(flt(jm,[300,900],'band'),-45),-31),
 'dome':rms(even(rms(hp(jm,70),-25)+rms(tone,-38),9),-27),
 'tunnel':rms(rms(lp(np.stack([pitch(tone[:,0],.7)[:len(jm)],pitch(tone[:,1],.7)[:len(jm)]],1),420),-29)+rms(lp(jm[::-1],170,3),-33),-31)}
# ---------- 피아노 ----------
N=['C','Cs','D','Ds','E','F','Fs','G','Gs','A','As','B']
def note(m,v):   # v 1~127, 옆 세기끼리 섞는다
    q=np.clip((v-16)/32,0,2.999);i=int(q);t=q-i;f=lambda k:load(P+f'Vel0{k}_{N[m%12]}{m//12-1}_01.ogg',2);a,b=f(i+1),f(i+2);n=min(len(a),len(b));return a[:n]*np.cos(t*np.pi/2)+b[:n]*np.sin(t*np.pi/2)
_ir=None
def hall(x,wet=.30,t60=4.2):
    global _ir
    if _ir is None:
        n=int(4.5*SR);t=np.arange(n)/SR;r=np.random.default_rng(3).standard_normal((n,2));y=np.zeros((n,2))
        for lo,hi,d in((60,300,t60),(300,1200,t60*.9),(1200,4000,t60*.6),(4000,9000,t60*.3)):y+=flt(r,[lo,hi],'band')*10**(-3*t/d)[:,None]
        y*=(1-np.exp(-t/.03))[:,None];_ir=np.pad(y,((int(.025*SR),0),(0,0)))/np.sqrt((y**2).sum()/2)
    w=np.stack([signal.fftconvolve(x[:,c],_ir[:,c]) for c in(0,1)],1);y=np.pad(x,((0,len(w)-len(x)),(0,0)));return y+w*wet
def play(sc,length,bpm=50,wet=.30):   # sc: [박, 음, 세기, 길이(박)]
    y=np.zeros((int(length*SR),2));b=60/bpm
    for t,m,v,d in sc:
        for q in(m if isinstance(m,(list,tuple)) else [m]):
            x=note(q,v+rng.uniform(-3,3));n=int((d*b+.1)*SR)
            if n<len(x):x=x[:n+int(.7*SR)].copy();k=len(x)-n;x[n:]*=np.exp(-np.linspace(0,5,k))[:,None]
            i=int((t*b+rng.uniform(0,.018)+(.012*(q-m[0])/12 if isinstance(m,(list,tuple)) else 0))*SR);e=min(len(y),i+len(x));y[i:e]+=x[:e-i] if e>i else 0
    return hall(lp(y,7500,1),wet)
def pad(chord,sec,v=60,seed=1):   # 피아노 울림을 길게 늘인 바탕음 (위상을 흩어 늘이기)
    x=sum(note(m,v) for m in chord if True) if len({len(note(m,v)) for m in chord})==1 else None
    if x is None:n=min(len(note(m,v)) for m in chord);x=sum(note(m,v)[:n] for m in chord)
    x=x[int(.25*SR):int(3.2*SR)];w=int(.35*SR)//2*2;win=np.hanning(w)[:,None];hopo=w//4;n=int(sec*SR);y=np.zeros((n+w,2));g=np.random.default_rng(seed)
    for k in range(0,n,hopo):
        p=int((len(x)-w)*(k/n)*.8);s=np.fft.rfft(x[p:p+w]*win,axis=0);ph=np.exp(1j*g.uniform(0,2*np.pi,(len(s),1)));y[k:k+w]+=np.fft.irfft(np.abs(s)*ph*np.exp(1j*g.uniform(-.5,.5,s.shape)),w,axis=0)*win
    return fade(lp(hp(y[:n],70),2600,1),sec*.3,sec*.4)
def lay(n,*L):
    y=np.zeros((int(n*SR),2))
    for x,t,db in L:i=int(t*SR);e=min(len(y),i+len(x));y[i:e]+=rms(x,db)[:e-i]
    return y
D2,A2,D3,F3,G3,A3,Bb3,C4,D4,E4,F4,G4,A4,Bb4,C5,D5,E5,F5=38,45,50,53,55,57,58,60,62,64,65,67,69,70,72,74,76,77;Bb1,G2,C3,F2,Bb2,E3=34,43,48,41,46,52
# 주제: 라-파-미 (별이 지는 세 음). 처음 화면용 약 58초
th=[(0,D2,44,8),(0,A2,34,8),(1,D3,34,7),(2,A4,56,3),(4,F4,46,2),(5.5,E4,50,4),
 (8,Bb1,42,8),(9,F3,34,7),(10,A4,54,2.5),(12,D5,52,2),(13.5,C5,46,1.5),(14.5,A4,44,3),
 (16,G2,42,8),(17,D3,34,7),(17.5,Bb3,32,6),(18,G4,50,3),(20,A4,48,1.5),(21,Bb4,52,2.5),(22.7,A4,42,2),
 (24,A2,44,8),(25,E3,34,7),(26,E4,46,4),(28,G4,42,2),(29.5,F4,38,1),(30.3,E4,40,3),
 (32,D2,42,10),(33,A2,32,9),(34,A4,50,3),(36,F4,42,2),(37.5,D4,46,6)]
b=60/50
title=lay(58,(play(th,50),0,-27),(pad([D3,A3,D4],16,seed=1),0,-38),(pad([Bb2,F3,D4],14,seed=2),8*b,-38),(pad([G2+12,D4,Bb3],14,seed=3),16*b,-38),(pad([A2,E4,A3],14,seed=4),24*b,-39),(pad([D3,A3,F4],18,seed=5),32*b,-38))
title=fade(title,.02,6)
# 조사 중 드물게 나오는 짧은 조각 셋
def bit(sc,ch,s,n=22):return fade(lay(n,(play(sc,16,46,.42),1.5,-32),(pad(ch,n-1,seed=s),0,-37)),1.5,6)
m1=bit([(0,A4,40,4),(2,F4,34,3),(4,E4,36,6),(6,D3,30,6)],[D3,A3,E4],11);m2=bit([(0,D3,34,7),(1.5,D5,34,3),(3,C5,30,2),(4.5,A4,34,6)],[Bb2,F3,A3],12);m3=bit([(0,[A2,E3],32,7),(2,G4,34,3),(4,F4,32,1.5),(5.2,E4,32,6)],[A2,E3,Bb3],13)
# 보고서: 한 묶음이라도 확정 / 아무것도 확정되지 않음 / 해결 / 미해결
good=fade(lay(6.5,(play([(0,[D3,A3],50,4),(.5,F4,50,3.5),(1.5,A4,54,4)],5,66,.32),0,-25)),.005,2);bad=fade(lay(5.5,(play([(0,[D2,A2],52,4),(.6,E4,42,1),(1.4,Bb3,44,3)],4.5,60,.34),0,-26)),.005,2)
en=[(0,D2,48,8),(1,A2,38,7),(1,F3,36,7),(2,A4,58,3),(4,F4,48,2),(5.5,E4,52,3),
 (8,Bb1,46,8),(9,F3,38,7),(9.5,D4,36,6),(10,A4,56,2),(12,D5,58,2),(13.5,C5,52,3),
 (16,G2,46,4),(17,Bb3,38,3),(18,D5,54,2),(20,C3,48,4),(20.5,G3,38,4),(21,E4,40,3),(22,C5,56,2),(23.2,Bb4,48,1.2),
 (24,F2,50,12),(24.6,C3,42,11),(25.2,A3,42,10),(26,A4,56,3),(28,G4,46,2),(29.5,F4,52,8),(31,C5,38,6),(32.5,F5,36,6)]
end=fade(lay(48,(play(en,44,50),0,-24),(pad([D3,A3,F4],14,seed=21),0,-36),(pad([Bb2,F3,D4],13,seed=22),8*b,-36),(pad([G3,Bb3,D4],8,seed=23),16*b,-36),(pad([C3,G3,E4],8,seed=24),20*b,-36),(pad([F3,C4,A4],18,seed=25),24*b,-36)),.01,7)
fail=fade(lay(17,(play([(0,D2,46,8),(1,A2,34,7),(2,A4,48,2),(3.5,F4,40,1.5),(5,E4,44,6)],15,50,.36),0,-27),(pad([D3,A3,E4],15,seed=31),0,-38)),.01,6)
def enc(x,f,br):
    x=np.clip(x,-.98,.98);ch=1 if x.ndim==1 else 2
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac',str(ch),'-ar',str(SR),'-i','-','-c:a','libmp3lame','-b:a',br,*(['-joint_stereo','1'] if ch==2 else []),'-map_metadata','-1',f],input=x.astype(np.float32).tobytes(),check=True)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);tmp='/tmp/_s.mp3';idx={};body=b''
    for n,xs in S.items():
        idx[n]=[]
        for x in xs:enc(np.pad(x,(int(.01*SR),int(.02*SR))),tmp,'64k' if n not in('snow','snowR') else '96k');d=open(tmp,'rb').read();idx[n].append([len(body),len(d),round(len(x)/SR,3)]);body+=d
    h=json.dumps(idx,separators=(',',':')).encode();open(OUT+'sfx.bin','wb').write(struct.pack('<I',len(h))+h+body)
    for n,x in BED.items():y=loop(x);y=np.concatenate([y,y[:int(.4*SR)]]);enc(y,OUT+f'bed_{n}.mp3','80k');print(n,(len(y)-int(.4*SR))/SR)   # 뒤에 앞머리를 덧대 어느 브라우저에서나 끊김 없이 돈다
    for n,x in dict(title=title,m1=m1,m2=m2,m3=m3,good=good,bad=bad,end=end,fail=fail).items():enc(x,OUT+f'mus_{n}.mp3','96k');print(n,round(len(x)/SR,1),'초 최대',round(20*np.log10(np.abs(x).max()),1))
    print(sum(map(len,S.values())),'개');print({f:os.path.getsize(OUT+f)//1024 for f in sorted(os.listdir(OUT))},sum(os.path.getsize(OUT+f) for f in os.listdir(OUT))//1024,'KB')
