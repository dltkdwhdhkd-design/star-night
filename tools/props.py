# 수첩에서 크게 보는 물건 사진을 블렌더로 만든다: python3 props.py 출력폴더 [이름…]  (1 = 10 cm)
import bpy,bmesh,math,sys,os,random
from mathutils import Vector as V
OUT=sys.argv[1];ONLY=sys.argv[2:];T=os.path.abspath(os.path.join(os.path.dirname(__file__),'../tex'));SPP=int(os.environ.get('SPP',110))
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def reset(bg=(.05,.055,.07),s=1):
    global SC,M;bpy.ops.wm.read_factory_settings(use_empty=True);SC=bpy.context.scene;M={};w=bpy.data.worlds.new('w');SC.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*bg,1);b.inputs[1].default_value=s
def mat(n,col,ro=.5,me=0,bump=0,sc=30,var=.0,vsc=6,tr=0,em=0,coat=0,dark=None):
    if n in M:return M[n]
    m=bpy.data.materials.new(n);M[n]=m;m.use_nodes=True;N=m.node_tree;P=N.nodes['Principled BSDF'];L=N.links
    P.inputs['Base Color'].default_value=(*col,1);P.inputs['Roughness'].default_value=ro;P.inputs['Metallic'].default_value=me;P.inputs['Transmission Weight'].default_value=tr;P.inputs['Coat Weight'].default_value=coat
    if em:P.inputs['Emission Color'].default_value=(*col,1);P.inputs['Emission Strength'].default_value=em
    tc=N.nodes.new('ShaderNodeTexCoord')
    if bump:
        n1=N.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=sc;n1.inputs['Detail'].default_value=6;b=N.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.02;L.new(tc.outputs['Object'],n1.inputs['Vector']);L.new(n1.outputs['Fac'],b.inputs['Height']);L.new(b.outputs[0],P.inputs['Normal'])
    if var:
        n2=N.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=vsc;n2.inputs['Detail'].default_value=8;n2.inputs['Roughness'].default_value=.7;r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.66;d=dark or tuple(c*(1-var) for c in col);r.color_ramp.elements[0].color=(*d,1);r.color_ramp.elements[1].color=(*col,1);L.new(tc.outputs['Object'],n2.inputs['Vector']);L.new(n2.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],P.inputs['Base Color'])
        q=N.nodes.new('ShaderNodeMapRange');q.inputs[3].default_value=min(1,ro+.22);q.inputs[4].default_value=max(.05,ro-.08);L.new(n2.outputs['Fac'],q.inputs[0]);L.new(q.outputs[0],P.inputs['Roughness'])
    return m
def tex(n,file,tint=(1,1,1),sc=1,ro=.6,nstr=.7):
    if n in M:return M[n]
    m=bpy.data.materials.new(n);M[n]=m;m.use_nodes=True;N=m.node_tree;P=N.nodes['Principled BSDF'];L=N.links;tc=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);L.new(tc.outputs['Object'],mp.inputs[0])
    a=N.nodes.new('ShaderNodeTexImage');a.image=bpy.data.images.load(f'{T}/{file}.jpg',check_existing=True);a.projection='BOX';a.projection_blend=.1;L.new(mp.outputs[0],a.inputs[0]);x=N.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(a.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*tint,1);L.new(x.outputs[2],P.inputs['Base Color'])
    b=N.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=nstr*.5;b.inputs['Distance'].default_value=.02;L.new(a.outputs[0],b.inputs['Height']);L.new(b.outputs[0],P.inputs['Normal']);P.inputs['Roughness'].default_value=ro;return m
def add(o,m,bev=0,seg=3,sm=True):
    if o.name not in SC.collection.all_objects:SC.collection.objects.link(o)
    if m:o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(35);b.harden_normals=False
    if sm and hasattr(o.data,'polygons'):
        for p in o.data.polygons:p.use_smooth=True
        e=o.modifiers.new('w','WEIGHTED_NORMAL');e.keep_sharp=True
    return o
def new(n,bm):me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();return bpy.data.objects.new(n,me)
def box(x,y,z,sx,sy,sz,m,bev=.02,rot=(0,0,0)):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts);o=new('b',bm);o.location=(x,y,z);o.rotation_euler=[math.radians(a) for a in rot];return add(o,m,bev)
def cyl(x,y,z,r,h,m,rot=(0,0,0),bev=.01,r2=None,seg=64):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h);o=new('c',bm);o.location=(x,y,z);o.rotation_euler=[math.radians(a) for a in rot];return add(o,m,bev)
def poly(pts,z0,z1,m,bev=.02,holes=()):
    bm=bmesh.new();vs=[bm.verts.new((x,y,z0)) for x,y in pts];f=bm.faces.new(vs);r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(0,0,z1-z0),verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return add(new('p',bm),m,bev)
def lathe(prof,x,y,z,m,rot=(0,0,0),seg=72,bev=0):
    bm=bmesh.new();R=[]
    for r,h in prof:R.append([bm.verts.new((r*math.cos(a),r*math.sin(a),h)) for a in [i*2*math.pi/seg for i in range(seg)]] if r>1e-5 else [bm.verts.new((0,0,h))])
    for a,b in zip(R,R[1:]):
        for i in range(seg):
            j=(i+1)%seg;q=[a[i%len(a)],a[j%len(a)],b[j%len(b)],b[i%len(b)]];u=[]
            for v in q:
                if v not in u:u.append(v)
            if len(u)>2:bm.faces.new(u)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);o=new('l',bm);o.location=(x,y,z);o.rotation_euler=[math.radians(a) for a in rot];add(o,m,bev);o.data.set_sharp_from_angle(angle=math.radians(38));return o
def tube(pts,r,m,cyc=False,res=10,kind='NURBS'):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.resolution_u=res;c.use_fill_caps=True;s=c.splines.new(kind);s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc
    if kind=='NURBS':s.order_u=4;s.use_endpoint_u=not cyc
    o=bpy.data.objects.new('t',c);SC.collection.objects.link(o);c.materials.append(m);return o
def text(s,x,y,z,size,m,rot=(0,0,0),al='CENTER',d=.004):
    c=bpy.data.curves.new('x','FONT');c.body=s;c.font=bpy.data.fonts.load(FONT,check_existing=True);c.size=size;c.align_x=al;c.align_y='CENTER';c.extrude=d;o=bpy.data.objects.new('x',c);o.location=(x,y,z);o.rotation_euler=[math.radians(a) for a in rot];c.materials.append(m);SC.collection.objects.link(o);return o
def group(objs,loc=(0,0,0),rot=(0,0,0)):
    e=bpy.data.objects.new('e',None);SC.collection.objects.link(e)
    for o in objs:o.parent=e
    e.location=loc;e.rotation_euler=[math.radians(a) for a in rot];return e
def since(f):
    a=set(SC.collection.objects);f();return [o for o in SC.collection.objects if o not in a and o.parent is None]
def light(x,y,z,p,size=2,col=(1,.95,.88),to=(0,0,0)):
    l=bpy.data.lights.new('l','AREA');l.energy=p;l.size=size;l.color=col;o=bpy.data.objects.new('l',l);o.location=(x,y,z);o.rotation_euler=(V(to)-V((x,y,z))).to_track_quat('-Z','Y').to_euler();SC.collection.objects.link(o)
def shot(n,cam,to,lens=60,wh=(1000,640),exp=0,dof=0,look='AgX - Medium High Contrast',q=84):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);o.location=cam;o.rotation_euler=(V(to)-V(cam)).to_track_quat('-Z','Y').to_euler();SC.collection.objects.link(o);SC.camera=o
    if dof:c.dof.use_dof=True;c.dof.focus_distance=(V(to)-V(cam)).length;c.dof.aperture_fstop=dof
    SC.render.engine='CYCLES';SC.cycles.samples=SPP;SC.cycles.use_denoising=True;SC.cycles.denoiser='OPENIMAGEDENOISE';SC.cycles.max_bounces=8;SC.render.resolution_x,SC.render.resolution_y=wh;SC.view_settings.view_transform='AgX';SC.view_settings.look=look;SC.view_settings.exposure=exp;SC.render.image_settings.file_format='WEBP';SC.render.image_settings.quality=q;SC.render.filepath=f'{OUT}/{n}.webp';bpy.ops.render.render(write_still=True);print('찍음',n,flush=True)
def floor(m,s=30,z=0):bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=s);o=new('f',bm);o.location=(0,0,z);return add(o,m,0,sm=False)
def studio(p=1):light(-6,-5,9,620*p,3);light(7,4,7,260*p,4,(.75,.85,1));light(0,9,5,180*p,3,(1,.8,.6))
STEEL=lambda:mat('steel',(.34,.35,.37),.34,1,.12,60,.35,5);DARK=lambda:mat('dark',(.045,.047,.053),.36,.85,.10,70,.35,7);BRASS=lambda:mat('brass',(.72,.50,.20),.30,1,.1,50,.45,6);BLACK=lambda:mat('blk',(.012,.012,.013),.6);WHITE=lambda:mat('wht',(.82,.80,.74),.55);RUB=lambda:mat('rub',(.02,.02,.022),.75,0,.4,60)
WOOD=lambda t=(1,1,1):tex('wood','wood',t,.28,.42,.5);PLANK=lambda t=(1,1,1):tex('plank','plank',t,.16,.55,.6)
def gun(n,plug): # 누운 권총. 총구가 -x 쪽
    D=DARK();S=STEEL()
    poly([(-1.0,.02),(-.98,.34),(1.02,.34),(1.06,.30),(1.06,.02)],-.13,.13,D,.03)              # 슬라이드
    poly([(-.86,-.16),(-.86,.03),(1.10,.03),(1.14,-.06),(1.0,-.18),(.42,-.18),(.30,-.16)],-.105,.105,mat('fr',(.075,.078,.085),.42,.8,.1,60,.3,6),.025)
    g=mat('tape',(.02,.02,.022),.38,0,.25,20) if not plug else WOOD((.55,.30,.18))
    poly([(.40,-.14),(1.02,-.14),(1.30,-1.16),(1.24,-1.24),(.72,-1.24),(.66,-1.18)],-.12,.12,mat('fr2',(.075,.078,.085),.42,.8),.04)
    if plug:
        poly([(.50,-.22),(.98,-.22),(1.22,-1.12),(.76,-1.12)],-.155,.155,g,.05)
        for y in(-.32,-1.0):cyl(.76+(-y-.3)*.26,y,.16,.045,.03,S)
    else:
        for i in range(7):
            y=-.24-i*.145;x=.71+(-y-.2)*.275;box(x,y,0,.62,.165,.33,g,.03,(0,0,-10+(i%2)*3))
    tube([(.40,-.16,0),(.40,-.42,0),(.30,-.52,0),(.05,-.52,0),(-.08,-.44,0),(-.08,-.16,0)],.028,D);tube([(.22,-.15,0),(.17,-.28,0),(.20,-.40,0)],.030,S)
    for i in range(7):box(.62+i*.055,.18,0,.018,.24,.268,BLACK(),.004)
    box(.05,.26,.10,.46,.10,.08,mat('port',(.25,.25,.26),.3,1),.01);box(-.90,.36,0,.07,.05,.03,D,.008);box(.92,.37,0,.09,.07,.14,D,.01);cyl(1.08,.22,0,.07,.07,D,(0,0,0),.012)
    text(n,-.45,.19,.131,.22,WHITE(),(0,0,0))
    cyl(-1.005,.16,0,.088,.06,S,(0,90,0),.012);cyl(-1.037,.16,0,.060,.012,BRASS() if plug else BLACK(),(0,90,0),.002)
    if plug:
        for i in range(9):
            a=i*.7;bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=.017);o=new('w',bm);o.location=(-1.04,.16+.034*math.cos(a)*(i%3>0),.034*math.sin(a)*(i%3>0));add(o,mat('weld',(.62,.46,.24),.36,1,.5,120))
        cyl(-.62,.345,0,.035,.02,BLACK(),(90,0,0),.002)
    else:
        for i in range(24):
            random.seed(i);a=random.random()*6.28;r=.06+random.random()*.04;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.006+random.random()*.008);o=new('s',bm);o.location=(-1.038,.16+r*math.cos(a),r*math.sin(a));add(o,BLACK())
def j_gun1():
    reset();floor(mat('felt',(.030,.075,.055),.95,0,.8,90));e=group(since(lambda:gun('1',1)),(0,.35,.155),(0,0,8));studio();shot('o2_gun1',(-.5,-2.6,3.9),(.16,-.10,.1),48,exp=.45)
def j_muz():
    reset((.03,.035,.045));floor(mat('felt',(.030,.075,.055),.95,0,.8,90));group(since(lambda:gun('1',1)),(0,.35,.155),(0,0,8));light(-4,-1.5,2.2,70,1);light(-3,3,3,50,2,(.75,.85,1));shot('o2_muzzle',(-2.35,-.12,.62),(-1.0,.37,.16),78,(640,640),.7)
def reel(x,y,z,R,rot=(0,0,0),film=.8,full=True):
    def f():
        s=mat('alu',(.55,.56,.57),.35,1,.1,50,.25,4)
        for zz in(-.09,.09):
            lathe([(R*.97,zz-.012),(R,zz),(R*.97,zz+.012),(R*.90,zz+.010),(R*.90,zz-.010),(R*.97,zz-.012)],0,0,0,s);cyl(0,0,zz,R*.26,.02,s)
            for i in range(5):a=i*72;box(math.cos(math.radians(a))*R*.58,math.sin(math.radians(a))*R*.58,zz,R*.70,R*.17,.018,s,.004,(0,0,a))
        cyl(0,0,0,R*.16,.24,s);fm=mat('film',(.055,.030,.020),.22,0,.0,1,.4,3,coat=.6)
        for i in range(int(R*film/.035)):r=R*.2+i*.035;lathe([(r,-.075),(r+.022,-.075+.004*(i%3)),(r+.022,.075-.004*(i%2)),(r,.075),(r,-.075)],0,0,0,fm,seg=96)
    return group(since(f),(x,y,z),rot)
def j_can():
    reset();floor(PLANK((.62,.50,.42)));tin=mat('tin',(.50,.51,.49),.38,1,.15,30,.45,3,dark=(.22,.17,.12))
    lathe([(0,0),(1.62,0),(1.66,.04),(1.66,.42),(1.63,.44),(1.61,.42),(1.61,.05),(0,.05)],-.35,0,0,tin);fm=mat('film',(.060,.032,.022),.2,0,0,1,.4,3,coat=.7)
    for i in range(26):r=.50+i*.040;lathe([(r,.07),(r+.026,.07),(r+.026,.24+.012*math.sin(i*1.7)),(r,.24+.012*math.cos(i)),(r,.07)],-.35,0,0,fm,seg=96)
    random.seed(4)
    for k in range(4):a0=k*1.4;tube([(-.35+math.cos(a0+t*.55)*(1.35-t*.05+random.random()*.12),math.sin(a0+t*.55)*(1.3-t*.05),.30+.10*math.sin(t*1.3+k)) for t in range(9)],.030,fm)
    group(since(lambda:gun('2',0)),(-.45,.42,.42),(4,-3,24))
    group(since(lambda:lathe([(0,0),(1.66,0),(1.70,-.03),(1.70,-.24),(1.67,-.24),(1.67,-.04),(0,-.03)],0,0,0,tin)),(2.35,1.25,.26),(0,0,0));box(2.35,1.05,.268,1.3,.62,.006,mat('lab',(.74,.68,.52),.8,0,.3,40,.2,5),0);text('마지막 종 연습',2.35,1.16,.273,.24,BLACK(),d=.001);text('91. 8.',2.35,.88,.273,.20,BLACK(),d=.001);studio(1.1);shot('o2_gun2',(-1.2,-3.9,4.4),(.42,.22,.15),43,exp=.35)
def j_flash():
    reset();floor(mat('tray',(.17,.05,.04),.5,.3,.3,40,.4,5));al=mat('case',(.42,.44,.45),.42,.9,.12,50,.3,5)
    box(-.3,0,.28,2.3,1.55,.52,al,.06);box(-.3,0,.56,2.14,1.40,.05,al,.02);box(-.3,.0,.590,1.8,1.12,.008,mat('lb',(.76,.72,.60),.7,0,.2,40,.18,4),0)
    for x in(-1.27,.67):
        for y in(-.60,.60):cyl(x,y,.60,.055,.04,STEEL());box(x,y,.622,.08,.014,.006,BLACK(),0,(0,0,35))
    bk=mat('ink',(.05,.05,.05),.7);rd=mat('inkr',(.55,.05,.03),.7);text('간판용 점멸기',-.3,.36,.596,.27,bk,d=.001);text('켜짐 40초',-.3,.08,.596,.30,bk,d=.001);text('꺼짐 27초',-.3,-.21,.596,.30,rd,d=.001);text('바이메탈식  220 V  20 A',-.3,-.45,.596,.14,bk,d=.001)
    red=mat('wire',(.48,.03,.02),.42,0,.1,30);cu=mat('burn',(.030,.022,.018),.85,.2,.8,60)
    for s,L in((1,[(.82,.32,.3),(1.2,.36,.28),(1.6,.75,.08),(2.1,.62,.07),(2.45,.92,.07)]),(-1,[(.82,-.32,.3),(1.2,-.36,.3),(1.55,-.62,.08),(2.0,-.30,.07),(2.5,-.45,.07)])):
        cyl(.85,s*.32,.3,.10,.12,RUB(),(0,90,0));tube(L,.060,red);x,y,z=L[-1];d=(V(L[-1])-V(L[-2])).normalized();tube([L[-1],tuple(V(L[-1])+d*.13)],.064,cu,kind='POLY')
        for i in range(7):random.seed(i+s*9);o=(random.uniform(-.05,.05),random.uniform(-.05,.05));tube([tuple(V(L[-1])+d*.1),tuple(V(L[-1])+d*.36+V((o[0],o[1]*2,abs(o[0]))))],.011,cu,kind='POLY')
    studio();shot('o2_flash',(-.2,-3.6,3.7),(.52,.06,.15),43,exp=.3)
def j_term():
    reset((.03,.03,.035));floor(mat('panel',(.10,.11,.12),.45,.7,.2,40,.3,4));m=bpy.data.materials.new('soot');m.use_nodes=True;N=m.node_tree;L=N.links;P=N.nodes['Principled BSDF'];tc=N.nodes.new('ShaderNodeTexCoord');P.inputs['Roughness'].default_value=.7
    ns=N.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=3;ns.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],ns.inputs[0]);mx=None
    for x in(-.62,.62):
        d=N.nodes.new('ShaderNodeVectorMath');d.operation='DISTANCE';d.inputs[1].default_value=(x,0,.13);L.new(tc.outputs['Object'],d.inputs[0])
        if mx is None:mx=d.outputs['Value']
        else:a=N.nodes.new('ShaderNodeMath');a.operation='MINIMUM';L.new(mx,a.inputs[0]);L.new(d.outputs['Value'],a.inputs[1]);mx=a.outputs[0]
    a=N.nodes.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.55;L.new(ns.outputs['Fac'],a.inputs[0]);L.new(mx,a.inputs[2]);r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.62;r.color_ramp.elements[0].color=(.010,.008,.007,1);r.color_ramp.elements[1].position=.98;r.color_ramp.elements[1].color=(.34,.17,.075,1);L.new(a.outputs[0],r.inputs[0]);L.new(r.outputs[0],P.inputs['Base Color'])
    o=box(0,0,.13,2.7,1.2,.26,None,.05);o.data.materials.append(m);br=BRASS()
    for x in(-.62,.62):
        cyl(x,0,.30,.30,.08,br,bev=.02);cyl(x,0,.40,.22,.16,br,bev=.035);box(x,0,.482,.40,.055,.02,BLACK(),.004,(0,0,28 if x<0 else -40))
        random.seed(x)
        for i in range(6):A=random.uniform(-25,25)+(28 if x<0 else -40);box(x+random.uniform(-.07,.07),random.uniform(-.07,.07),.4815,random.uniform(.12,.30),.006,.004,mat('shine',(.95,.80,.46),.15,1),0,(0,0,A))
    text('8  전체',0,.02,.262,.30,WHITE(),d=.001);light(-3,-3,5,160,1.5);light(4,2,4,70,2,(.75,.85,1));shot('o2_term',(-.3,-2.0,2.9),(0,.02,.2),50,(760,520),.4)
def j_cons():
    reset();p=mat('pan',(.115,.125,.135),.42,.7,.15,60,.25,4);floor(p);w=WHITE();box(0,0,.02,7.2,3.4,.04,p,.02)
    for i in range(8):
        x=-2.75+i*.785;h=[.72,.05,.40,-.30,.52,-.05,.18,-.92][i];box(x,0,.03,.085,2.5,.03,BLACK(),.01);box(x,h,.10,.03,.06,.18,STEEL(),0);c=mat('cap8',(.60,.045,.03),.35,0,.05,20) if i==7 else mat('cap',(.74,.71,.62),.4,0,.08,20,.2,5);poly([(-.21,-.17),(.21,-.17),(.21,.17),(-.21,.17)],.17,.32,c,.05).location=(x,h,0);box(x,h,.322,.36,.022,.008,BLACK(),0)
        text('전체' if i==7 else str(i+1),x,1.47,.045,.30,w,d=.001)
        for k in range(11):box(x+.14,-1.15+k*.23,.043,.09 if k%5 else .15,.012,.003,w,0)
    studio(1.4);shot('o2_cons',(-.6,-4.6,5.3),(0,.0,.1),34,(1000,560),.35)
def j_lamp():
    reset();floor(PLANK((.50,.36,.26)));b=mat('hs',(.028,.028,.031),.42,.6,.25,50,.4,5,dark=(.09,.075,.06))
    def f():
        lathe([(0,-1.0),(.62,-1.0),(.72,-.92),(.72,.62),(.80,.66),(.80,.86),(.70,.86),(.70,.70),(.60,.66),(.0,.60)],0,0,0,b)
        for i in range(9):lathe([(.72,-.85+i*.115),(.79,-.83+i*.115),(.72,-.80+i*.115)],0,0,0,b)
        gl=mat('gl',(.90,.96,.95),.04,0,tr=.95)
        random.seed(3)
        for i in range(11):
            a0=i*2*math.pi/11;a1=a0+2*math.pi/11*.96;r=random.choice([.25,.42,.55,.18,.60]);poly([(math.cos(a0)*.69,math.sin(a0)*.69),(math.cos((a0+a1)/2)*.695,math.sin((a0+a1)/2)*.695),(math.cos(a1)*.69,math.sin(a1)*.69),(math.cos(a0+.2)*r,math.sin(a0+.2)*r)],.76,.80,gl,0)
        cyl(0,0,.40,.12,.34,mat('bulb',(.75,.76,.76),.12,0,tr=.7));cyl(0,0,.25,.62,.02,mat('ref',(.7,.7,.68),.14,1))
        tube([(.80,0,-.1),(.98,0,-.1),(1.02,0,-.9),(.98,0,-1.45),(.5,0,-1.62),(0,0,-1.66),(-.5,0,-1.62),(-.98,0,-1.45),(-1.02,0,-.9),(-.98,0,-.1),(-.80,0,-.1)],.05,b);cyl(.92,0,-.1,.16,.12,STEEL(),(0,90,0));cyl(-.92,0,-.1,.16,.12,STEEL(),(0,90,0));box(0,0,-1.80,.30,.24,.26,STEEL(),.03);tube([(-.12,0,-1.9),(-.22,0,-2.25),(0,0,-2.45),(.22,0,-2.25),(.26,0,-2.12)],.055,STEEL())
    group(since(f),(-.2,.55,.84),(78,8,38))
    gl=M['gl'];random.seed(11)
    for i in range(34):
        x,y=random.gauss(.55,.75),random.gauss(-.95,.42);s=random.uniform(.03,.17);n=random.choice([3,4,4,5]);poly([(math.cos(a)*s*random.uniform(.6,1.2),math.sin(a)*s*random.uniform(.6,1.2)) for a in [k*2*math.pi/n for k in range(n)]],0,.028,gl,0).location=(x,y,.004)
    tube([(-1.2,1.6,.05),(-1.9,1.0,.05),(-2.3,.0,.05),(-3.4,-.3,.05)],.05,RUB());studio(1.2);shot('o2_lamp',(-1.0,-4.6,3.0),(-.05,-.05,.52),50)
def j_proj():
    reset((.035,.035,.045));floor(WOOD((.40,.27,.19)));g=mat('pg',(.20,.23,.22),.40,.4,.22,70,.3,4);s=STEEL()
    wl=floor(tex('wl','plaster',(.34,.30,.28),.2,.8));wl.rotation_euler=(math.pi/2,0,0);wl.location=(0,3.4,0)
    box(0,.1,.16,3.1,1.5,.28,g,.06);box(.1,.15,1.35,1.75,1.05,2.1,g,.10);box(-1.15,.2,1.35,.95,1.2,1.7,mat('lh',(.10,.105,.11),.45,.6,.2,60,.3,4),.08)
    for i in range(7):box(-1.15,-.41,.85+i*.16,.6,.02,.05,BLACK(),.01)
    lathe([(0,0),(.30,0),(.33,.05),(.33,.45),(.26,.50),(.26,.95),(.30,1.0),(.30,1.12),(.24,1.12),(.22,.95),(0,.93)],.97,-.05,1.55,s,(0,90,0));cyl(2.03,-.05,1.55,.21,.02,mat('lens',(.05,.07,.13),.05,0,coat=1),(0,90,0))
    box(.1,-.385,1.62,1.15,.03,.9,mat('dr',(.27,.30,.29),.35,.5,.1,60),.04)
    for x,z in((-.30,.62),(.42,.62),(.62,2.10)):cyl(x,-.42,z,.13,.12,RUB(),(90,0,0),.03);cyl(x,-.49,z,.07,.03,s,(90,0,0))
    for x,z in((-.18,2.02),(.20,1.22),(-.18,1.22)):cyl(x,-.44,z,.12,.16,s,(90,0,0),.015)
    box(.12,-.41,1.62,.92,.012,.34,BRASS(),.01);text('영사 속도',.12,-.42,1.71,.105,BLACK(),(90,0,0));text('1초에 24칸',.12,-.42,1.555,.150,BLACK(),(90,0,0))
    box(-.35,.1,2.62,.16,.22,.6,g,.04);reel(-.45,-.18,3.25,.98,(90,0,0),.72);box(.0,.1,.55,.2,.2,.2,g);reel(-.75,-.62,1.02,.80,(90,0,0),.35);fm=M['film']
    tube([(.25,-.35,2.75),(.05,-.45,2.35),(-.08,-.52,2.12),(.0,-.53,1.9),(.36,-.53,1.6),(.3,-.53,1.35),(.1,-.53,1.12),(-.15,-.6,1.05),(-.4,-.62,.95)],.018,fm);light(-5,-6,7,520,2.5,to=(0,0,1.8));light(6,-3,4,200,3,(.7,.82,1),(0,0,1.6));light(1,2.6,5,120,1,(1,.7,.4),(0,0,1));shot('o2_proj',(1.5,-6.7,3.0),(.05,0,1.92),50,(1000,760))
def j_plate():
    reset((.04,.04,.045));floor(mat('pg',(.17,.175,.17),.42,.4,.35,50,.4,3,dark=(.09,.085,.08)));b=mat('br',(.74,.57,.30),.42,1,.05,60,.25,4,dark=(.42,.29,.14));box(0,0,.03,3.1,1.35,.05,b,.02);k=mat('ink',(.004,.003,.002),.9)
    for x in(-1.42,1.42):
        for y in(-.54,.54):cyl(x,y,.07,.055,.04,STEEL());box(x,y,.092,.085,.014,.006,BLACK(),0,(0,0,25*x))
    text('16 mm 유성 영사기',0,.40,.056,.25,k,d=.001);text('1초에 24칸',0,-.02,.056,.50,k,d=.001);text('은하극장',0,-.45,.056,.23,k,d=.001);light(-3,-3,5,190,1.5);light(4,3,4,90,2,(.75,.85,1));shot('o2_plate',(-.3,-2.3,3.6),(0,0,0),46,(760,420),.6)
def j_stove():
    reset((.03,.028,.03));e=mat('en',(.30,.27,.23),.32,.1,.12,30,.3,3,dark=(.18,.14,.10),coat=.4);floor(e);box(0,-2.05,.02,9,.5,.5,e,.24);w=WHITE()
    DK=mat('ks',(.20,.18,.155),.42,.8,.3,40,.5,5,dark=(.07,.045,.03));lathe([(0,.30),(.55,.30),(.62,.26),(.66,.0)],0,0,.02,DK);lathe([(.78,.0),(.78,.05),(.70,.07),(.66,.05)],0,0,.02,STEEL());A=math.radians(42)
    for i in range(36):a=i*10;cyl(math.cos(math.radians(a))*.625,math.sin(math.radians(a))*.625,.15,.035,.26,DK,bev=.01,seg=12)
    box(0,0,.42,1.12,.24,.26,DK,.07,(0,0,42));box(math.cos(A)*.40,math.sin(A)*.40,.556,.28,.05,.02,mat('rd',(.75,.06,.03),.4),.006,(0,0,42))
    for t,a in(('꺼짐',138),('약',90),('강',42)):
        q=math.radians(a);box(math.cos(q)*.93,math.sin(q)*.93,.025,.17,.035,.008,w,0,(0,0,a));text(t,math.cos(q)*1.36,math.sin(q)*(1.34 if a==90 else 1.46),.028,.42,w,d=.001)
    text('화력',0,-1.04,.028,.34,w,d=.001);light(-5,-1,6,330,2);light(1,5,5,150,3,(1,.8,.6));shot('o1_knob',(-.35,-3.3,4.1),(0,.18,.12),50,(900,680),.4)
def j_flask(only=0):
    reset((.05,.055,.07));m=PLANK((.72,.52,.38));f=floor(m);N=m.node_tree;L=N.links;P=N.nodes['Principled BSDF'];src=P.inputs['Base Color'].links[0].from_socket;tc=N.nodes.new('ShaderNodeTexCoord');ns=N.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1.1;ns.inputs['Detail'].default_value=5;d=N.nodes.new('ShaderNodeVectorMath');d.operation='DISTANCE';d.inputs[1].default_value=(1.15,-.10,0);L.new(tc.outputs['Object'],d.inputs[0]);L.new(tc.outputs['Object'],ns.inputs[0]);a=N.nodes.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=1.0;L.new(ns.outputs['Fac'],a.inputs[0]);L.new(d.outputs['Value'],a.inputs[2]);r=N.nodes.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=0;E[0].color=(.80,.72,.62,1);E[1].position=1;E[1].color=(1,1,1,1)
    for p,c in((.80,(.74,.66,.56)),(.875,(.36,.24,.15)),(.905,(.50,.36,.25)),(.93,(1,1,1))):q=E.new(p);q.color=(*c,1)
    s=N.nodes.new('ShaderNodeMath');s.operation='MULTIPLY';s.inputs[1].default_value=.44;L.new(a.outputs[0],s.inputs[0]);L.new(s.outputs[0],r.inputs[0]);x=N.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(src,x.inputs[6]);L.new(r.outputs[0],x.inputs[7]);L.new(x.outputs[2],P.inputs['Base Color'])
    b=mat('fb',(.045,.16,.27),.34,.2,.1,40,.35,4,coat=.4);c=STEEL();gl=mat('gls',(.86,.90,.90),.08,.75);
    def g():
        lathe([(0,-1.35),(.42,-1.35),(.47,-1.30),(.47,.75),(.42,.92),(.33,1.02)],0,0,0,b);lathe([(.335,1.0),(.335,1.20),(.30,1.20),(.30,1.0)],0,0,0,c);lathe([(.485,-1.15),(.49,-1.10),(.485,-1.05)],0,0,0,c);lathe([(.485,.62),(.495,.67),(.485,.72)],0,0,0,c);cyl(0,0,1.05,.29,.10,BLACK())
        for i in range(8):a0=i*.785;h=.10+.16*((i*7)%5)/5;poly([(-.10,0),(.10,0),(.05,h),(-.02,h*1.25)],0,.012,gl,0).matrix_world=__import__('mathutils').Matrix.Translation((math.cos(a0)*.27,math.sin(a0)*.27,1.10))@__import__('mathutils').Matrix.Rotation(a0+math.pi/2,4,'Z')@__import__('mathutils').Matrix.Rotation(math.pi/2,4,'X')
    if not only:group(since(g),(-1.05,.32,.49),(0,90,-18))
    random.seed(8)
    for i in range(46):
        q,z=random.gauss(.95,.55),random.gauss(-.15,.38);s_=random.uniform(.02,.13);n=random.choice([3,4,5]);poly([(math.cos(a)*s_*random.uniform(.5,1.3),math.sin(a)*s_*random.uniform(.5,1.3)) for a in [k*2*math.pi/n for k in range(n)]],0,.014,gl,0).location=(q,z,.004+random.random()*.01)
    if not only:group(since(lambda:lathe([(0,0),(.36,0),(.38,.03),(.44,.62),(.42,.62),(.36,.05),(0,.05)],0,0,0,mat('cup',(.62,.58,.48),.4,0,.05,30))),(2.35,1.15,.42),(90,0,50))
    light(-5,-3,7,480,2.5);light(6,4,5,220,3,(.72,.84,1));shot('o1_stain' if only else 'o1_flask',(-.2,-4.2,3.9),(.95 if only else .45,.05,.05),50,exp=.6 if only else 0)
def j_choc():
    reset();floor(WOOD((.55,.36,.24)));bm=bmesh.new();random.seed(2);n=110
    import mathutils
    pts=[]
    for i in range(n):a=i*2*math.pi/n;r=1+.16*math.sin(a*3+1)+.13*math.sin(a*5+.4)+.07*math.sin(a*9);pts.append((math.cos(a)*r*1.62,math.sin(a)*r*.98))
    bmesh.ops.create_grid(bm,x_segments=150,y_segments=110,size=1);P2=[mathutils.Vector(p) for p in pts]
    for v in bm.verts:
        x,y=v.co.x*2.2,v.co.y*1.5;a=math.atan2(y/.98,x/1.62);r=math.hypot(x/1.62,y/.98);R=1+.16*math.sin(a*3+1)+.13*math.sin(a*5+.4)+.07*math.sin(a*9);k=max(0,1-r/R);h=min(1,(k*7)**.5)*.13;sx=abs(((x+.02)/.44)%1-.5)*2;sy=abs(((y+.05)/.44)%1-.5)*2;in_=1 if abs(x)<1.12 and abs(y)<.62 else 0;h+=in_*.055*(1-max(sx,sy)**5)*min(1,k*5);h+=.012*mathutils.noise.noise((x*2.5,y*2.5,0));v.co=(x,y,h if k>0 else -.05)
    m=mat('choc',(.050,.018,.009),.34,0,.08,20,coat=.25);N=m.node_tree;L=N.links;P=N.nodes['Principled BSDF'];tc=N.nodes.new('ShaderNodeTexCoord');q=N.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=2.4;q.inputs['Detail'].default_value=10;q.inputs['Roughness'].default_value=.75;r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.47;r.color_ramp.elements[0].color=(.050,.018,.009,1);r.color_ramp.elements[1].position=.70;r.color_ramp.elements[1].color=(.36,.27,.21,1);L.new(tc.outputs['Object'],q.inputs[0]);L.new(q.outputs[0],r.inputs[0]);L.new(r.outputs[0],P.inputs['Base Color']);z=N.nodes.new('ShaderNodeMapRange');z.inputs[1].default_value=.45;z.inputs[2].default_value=.65;z.inputs[3].default_value=.26;z.inputs[4].default_value=.85;L.new(q.outputs[0],z.inputs[0]);L.new(z.outputs[0],P.inputs['Roughness']);add(new('ch',bm),m)
    for z,mm,s in((.0,mat('foil',(.62,.62,.62),.28,1,1.0,9),1.0),(.02,mat('wr',(.42,.02,.018),.38,0,.5,9,coat=.3),.94)):
        bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=70,y_segments=44,size=1)
        for v in bm.verts:x,y=v.co.x*.80*s,v.co.y*.62*s;v.co=(x,y,.03*mathutils.noise.noise((x*4,y*4,1))+.10*max(0,x+.45)**2+z+.018*math.sin(x*26+y*5))
        o=add(new('w',bm),mm);o.location=(-.95,.62,.20);o.rotation_euler=(.12,-.10,.24)
    o=text('초콜릿',-.98,.63,.33,.36,WHITE(),(6,-5,14),d=.001);studio();shot('o1_choc',(-.5,-3.2,3.5),(-.02,.16,.05),41,exp=.35)
def j_rope():
    reset();floor(mat('mt',(.055,.058,.066),.9,0,.6,80));P0=[(-3.6,.4,.13),(-2.7,1.05,.13),(-1.9,.55,.13),(-1.5,-.45,.13),(-.7,-.85,.13),(-.1,-.10,.13),(.45,.72,.13),(1.25,.55,.13),(1.85,.02,.13)];c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';s=c.splines.new('NURBS');s.points.add(len(P0)-1)
    for p,q in zip(s.points,P0):p.co=(*q,1)
    s.order_u=4;s.use_endpoint_u=True;c.resolution_u=60;o=bpy.data.objects.new('c',c);SC.collection.objects.link(o);dg=bpy.context.evaluated_depsgraph_get();me=o.evaluated_get(dg).to_mesh();C=[v.co.copy() for v in me.vertices];bpy.data.objects.remove(o)
    D=[0]
    for a,b in zip(C,C[1:]):D.append(D[-1]+(b-a).length)
    def at(d):
        i=0
        while i<len(D)-2 and D[i+1]<d:i+=1
        return C[i].lerp(C[i+1],(d-D[i])/max(1e-6,D[i+1]-D[i])),(C[min(i+2,len(C)-1)]-C[max(0,i-1)]).normalized()
    K=[mat('r1',(.52,.045,.025),.7,0,.5,60),mat('r2',(.52,.045,.025),.7),mat('r3',(.78,.66,.40),.7,0,.5,60)];n=16;st=int(D[-1]/.045)
    for sgn in(1,-1):
        for k in range(n//2): # 겉을 엮은 올
            pts=[]
            for i in range(st+1):
                d=D[-1]*i/st;p,t=at(d);u=V((0,0,1)).cross(t).normalized();w=t.cross(u);a=k*4*math.pi/n+sgn*d*4.6;q=.112+.010*math.sin(a*n/2*sgn+(0 if sgn>0 else math.pi));pts.append(tuple(p+u*math.cos(a)*q+w*math.sin(a)*q))
            tube(pts,.026,K[2] if k==0 else K[0],kind='POLY',res=1)
    p,t=at(D[-1]);e=t.to_track_quat('Z','Y').to_euler();e=[math.degrees(a) for a in e];tube([tuple(C[0]),*[tuple(at(D[-1]*i/60)[0]) for i in range(1,61)]],.10,K[1],kind='POLY');cyl(*(p+t*.004),.132,.012,mat('core',(.80,.77,.68),.8,0,.8,90),e,0);random.seed(1)
    u=V((0,0,1)).cross(t).normalized();w=t.cross(u)
    for i in range(38):a=random.random()*6.28;r=.12*random.random()**.5;cyl(*(p+t*.010+u*math.cos(a)*r+w*math.sin(a)*r),.011,.012,mat('co2',(.62,.58,.48),.9),e,0,seg=10)
    box(-.2,1.75,.012,2.0,.02,.0,None) if 0 else None;group(since(lambda:(box(0,0,.012,1.5,.72,.012,mat('tag',(.72,.62,.44),.85,0,.4,30,.2,3),.004),cyl(-.62,0,.02,.05,.012,STEEL()))),(-.35,-1.55,0),(0,0,-9));tube([(-.97,-1.45,.03),(-1.3,-1.2,.05),(-1.15,-.72,.22),(-.98,-.80,.10)],.012,mat('str',(.7,.66,.55),.9));text('93. 8. 백운봉',-.30,-1.55,.022,.17,mat('ink',(.05,.06,.14),.7),(0,0,-9));studio(1.1);shot('o1_rope',(.9,-3.5,3.3),(.15,-.22,.08),50,(1000,560))
def j_pick():
    reset();floor(PLANK((.60,.44,.34)));S=mat('st2',(.42,.43,.45),.30,1,.15,50,.35,4,dark=(.20,.16,.12));w=WOOD((.86,.58,.34))
    def f():
        poly([(-3.0,-.10),(-2.4,-.13),(1.9,-.11),(2.5,-.07),(2.5,.07),(1.9,.11),(-2.4,.13),(-3.0,.10)],-.075,.075,w,.055);poly([(2.45,-.09),(2.75,-.07),(3.25,0),(2.75,.07),(2.45,.09)],-.05,.05,S,.03)
        L=[];
        for i in range(15):t=i/14;L.append((-3.0-.15*t-1.0*t*t*.55,.18+1.62*t))
        a=[(x+.17*(1-i/14)+.02,y) for i,(x,y) in enumerate(L)];b=[(x-.17*(1-i/14)-.02,y-.10*(i/14)) for i,(x,y) in enumerate(L)];poly(a+b[::-1],-.05,.05,S,.018)
        for i in range(9):y=.75+i*.10;t=(y-.18)/1.62;x=-3.0-.15*t-.55*t*t-.16*(1-t);box(x+.01,y,0,.05,.045,.11,BLACK(),.004,(0,0,20))
        box(-3.0,0,0,.50,.48,.20,S,.05);cyl(-3.0,0,0,.05,.24,BRASS());poly([(-3.11,-.22),(-2.89,-.22),(-2.87,-.72),(-3.13,-.72)],-.10,.10,S,.03);box(-3.0,-.86,0,.30,.30,.30,S,.022)
    group(since(f),(.35,.35,.16),(0,0,6));r=mat('strap',(.42,.025,.022),.85,0,.6,60,.35,2.2,dark=(.050,.014,.010))
    L=[(2.2,.62,.33),(2.45,.55,.34),(2.6,.1,.10),(2.1,-.62,.05),(1.0,-.95,.05),(.0,-.80,.06),(-.35,-.35,.08),(.1,-.12,.12)];o=tube(L,.055,r);o.scale=(1,1,1)
    text('노경태',.35,.35,.236,.24,mat('ink',(.03,.018,.012),.8),(0,0,6),d=.001)
    def rl():
        box(0,0,.03,3.4,.34,.05,mat('rul',(.70,.55,.20),.4,0,.05,30),.01)
        for i in range(33):box(-1.6+i*.1,.12-(0 if i%5 else .025)-(0 if i%10 else .02),.057,.010,.09 if i%5 else (.14 if i%10 else .18),.003,BLACK(),0)
        for i in range(4):text(str(i*10),-1.6+i,-.07,.057,.17,BLACK(),d=.001)
    g=group(since(rl),(-1.1,-1.16,0),(0,0,6));studio(1.15);shot('o1_pick',(-1.1,-4.6,5.2),(-.35,.10,.05),37,(1100,680),.4)
def j_axe():
    reset();floor(PLANK((.60,.44,.34)));S=mat('st2',(.42,.43,.45),.30,1,.15,50,.35,4,dark=(.20,.16,.12));box(0,.5,.16,.22,1.0,.20,S,.03);box(0,0,.16,.30,.30,.30,S,.022)
    def rl():
        box(0,0,.03,1.5,.34,.05,mat('rul',(.70,.55,.20),.4,0,.05,30),.01)
        for i in range(15):box(-.7+i*.1,.10,.057,.008,.12 if i%5 else .19,.003,BLACK(),0)
        for i in range(3):text(str(i*5),-.7+i*.5,-.07,.057,.15,BLACK(),d=.001)
    group(since(rl),(.55,-.37,0),(0,0,0));light(-2,-3,3,60,1);light(3,1,3,30,2,(.75,.85,1));shot('o1_face',(.05,-1.75,1.05),(.16,-.12,.10),62,(640,520),.7)
def hook(up):
    reset((.04,.04,.05));w=tex('dw','wood',(.52,.32,.20),.16,.5);w2=tex('dw2','wood',(.36,.21,.13),.16,.5);b=floor(w2);
    for i in range(5):box(1.95+i*.0,-3+i*1.62,.04,3.6,1.6,.12,w,.03)
    box(-1.65,0,.10,2.9,12,.30,w2,.05);box(-.17,0,-.0,.10,12,.02,BLACK(),0);S=mat('hk',(.36,.36,.37),.36,1,.2,50,.4,5,dark=(.16,.09,.05));box(-.75,0,.27,.44,.70,.05,S,.02)
    for y in(-.24,.24):cyl(-.75,y,.30,.05,.03,BRASS())
    cyl(-.75,0,.36,.085,.16,S);lathe([(.17,-.03),(.20,0),(.17,.03),(.14,0),(.17,-.03)],.62,0,.24,S,(0,90,90));box(.62,0,.11,.36,.36,.03,S,.02);cyl(.62,0,.14,.05,.10,S)
    A=math.radians(80 if up else 0);R=lambda x,y,z:(-.75+x*math.cos(A)-y*math.sin(A),x*math.sin(A)+y*math.cos(A),z);tube([R(-.12,0,.42),R(.3,0,.42),R(.8,0,.42),R(1.30,0,.42),R(1.39,0,.40),R(1.40,0,.30),R(1.40,0,.10 if not up else .14)],.050,S);light(-4,-4,6,560,2);light(4,4,5,260,3,(1,.85,.68));shot('o1_hook1' if up else 'o1_hook2',(.05,-1.5,4.6),(.15,.16,.2),52,(700,560),.45)
def j_hk1():hook(1)
def j_hk2():hook(0)
def snowmat():return tex('snow','snow',(.95,.97,1),.05,.7)
def eave(miss): # 뒷문 처마와 고드름. 1 = 1 m
    reset((.55,.66,.85) if miss else (.40,.46,.58),1.0);floor(snowmat());lg=tex('lg','wood',(.44,.27,.17),.5,.7)
    for i in range(11):o=cyl(0,0,.14+i*.25,.15,9,lg,(0,90,0),0,seg=20)
    d=tex('dd','wood',(.20,.27,.24),.4,.6);box(1.05,-.10,1.0,.92,.16,2.02,d,.02);box(1.05,-.16,1.0,1.10,.06,.06,d,.01)
    for x in(.52,1.58):box(x,-.14,1.05,.12,.16,2.2,lg,.02)
    box(1.05,-.15,2.15,1.34,.19,.14,lg,.02);cyl(.72,-.20,1.0,.03,.10,STEEL(),(90,0,0));box(0,-.48,2.80,9.4,1.0,.07,tex('rf','plank',(.40,.28,.20),.4,.7),.02)
    bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=160,y_segments=16,size=1)
    import mathutils
    for v in bm.verts:x,y=v.co.x*4.7,v.co.y*.62;e=max(0,1-abs(v.co.y)**6);v.co=(x,y-.5,2.84+.30*e**.5+.05*mathutils.noise.noise((x*1.2,y,0)))
    add(new('sn',bm),snowmat());ice=mat('ice',(.86,.94,1),.06,0,.25,9,tr=.9)
    random.seed(21);X=-3.4;k=0
    while X<3.4:
        L=random.uniform(.18,.62);L=.78 if k==13 else L
        if not(miss and k==13):lathe([(0,0),(.010,.01),(.022,L*.4),(.040,L*.8),(.055,L),(0,L)],X,-.93,2.78-L,ice,seg=14)
        elif miss:lathe([(0,0),(.05,.0),(.055,.05),(0,.05)],X,-.93,2.73,ice,seg=14)
        X+=random.uniform(.17,.30);k+=1
    if miss:
        l=bpy.data.lights.new('s','SUN');l.energy=2.6;l.angle=.02;l.color=(1,.88,.7);o=bpy.data.objects.new('s',l);o.rotation_euler=(.9,0,-.7);SC.collection.objects.link(o)
    else:light(-2,-6,6,260,5,(.8,.88,1),(0,0,1.5))
    shot('o1_ice2' if miss else 'o1_ice1',(-.15,-4.3,1.55),(.05,0,1.75),32,(720,480),.2 if miss else -.1)
def j_ice1():eave(0)
def j_ice2():eave(1)
def man(x,y,c,h,bend,ang,hood,up=0,lie=0):
    def f():
        cc=mat('c'+str(c),c,.85,0,.5,12);p=mat('pt',(.03,.032,.04),.9)
        for s,k in((-.10,.10),(.10,-.12)):tube([(s,0,.86*h),(s,k*.6,.46*h),(s,k,.06)],.085,p);box(s,k-.05,.05,.13,.28,.10,BLACK(),.04)
        B=lambda z,y=0:(0,-bend*(z-.8)+y,z*h);tube([B(.74),B(.80),B(1.0),B(1.22),B(1.40),B(1.46)],.205,cc);tube([B(1.42),B(1.56,-.02)],.065,mat('sk',(.42,.24,.16),.6),kind='POLY');box(0,-bend*.2,.98*h,.44,.40,.05,cc,.02)
        for r_,m_,dy,dz in((.105,mat('sk',(.42,.24,.16),.6),0,-.05),(.138,mat('hd'+str(hood),hood,.95,0,1,26),-.01,.02)):
            bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=18,radius=r_)
            for v in bm.verts:v.co.z*=1.16
            o=new('h',bm);o.location=(0,-bend*.80+dy,1.64*h+dz);add(o,m_)
        tube([(-.13,-bend*.62,1.44*h),(0,-bend*.62+.12,1.47*h),(.13,-bend*.62,1.44*h),(0,-bend*.62-.14,1.42*h)],.045,cc,cyc=True)
        for s in(-1,1):
            P=[(s*.19,-bend*.55,1.36*h),(s*.25,-bend*.55-.10,1.62*h),(s*.20,-bend*.5-.20,1.92*h)] if up and s>0 else [(s*.19,-bend*.55,1.36*h),(s*.27,-bend*.62-.12,1.10*h),(s*.18,-bend*.6-.38,.92*h)] if bend else [(s*.19,0,1.36*h),(s*.27,.02,1.10*h),(s*.25,-.06,.84*h)]
            tube(P,.070,cc);bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=10,radius=.062);o=new('g',bm);o.location=P[-1];add(o,p if hood!=(.02,.02,.02) else mat('sk',(.42,.24,.16),.6))
            if up and s>0:q=P[-1];box(q[0],q[1]-.02,q[2]+.13,.035,.05,.20,BLACK(),.008);box(q[0],q[1]+.02,q[2]+.05,.03,.12,.05,BLACK(),.008)
    return group(since(f),(x,y,.16 if lie else 0),(-88,0,ang) if lie else (0,0,ang))
def j_shed(): # 밤, 창고 앞의 두 사람
    reset((.006,.009,.02));floor(snowmat());lg=tex('lg','wood',(.40,.25,.16),.5,.7)
    for i in range(9):
        z=.14+i*.27
        for a,b in((-2.0,-.55),(.65,2.2)):cyl((a+b)/2,0,z,.15,b-a,lg,(0,90,0),0,seg=20)
        cyl(2.2,1.6,z,.15,3.4,lg,(90,0,0),0,seg=20);cyl(-2.0,1.6,z,.15,3.4,lg,(90,0,0),0,seg=20)
    box(0,3.2,1.2,4.2,.1,2.6,lg,0);box(.05,-.02,2.42,1.3,.3,.22,lg,.02);box(.1,1.6,2.62,5.2,4.4,.12,tex('rf','plank',(.3,.22,.16),.4,.7),.02,(3,0,0));box(.1,1.5,2.80,5.3,4.5,.26,snowmat(),.12,(3,0,0));box(-1.05,-.45,1.1,.08,1.1,2.1,lg,.02,(0,0,-25))
    g=mat('gen',(.10,.30,.22),.45,.3,.1,30);box(.35,1.9,.42,.95,.6,.55,g,.05);cyl(-.25,1.9,.45,.24,.35,STEEL(),(0,90,0));box(.35,1.9,.80,.55,.4,.22,mat('tank',(.65,.45,.08),.4),.05);light(.1,1.4,2.3,95,.3,(1,.62,.28),(0,0,.4));light(.1,-.2,2.0,16,.3,(1,.62,.28),(0,-3,0))
    man(-1.25,-1.55,(.13,.14,.075),1.02,.45,70,(.018,.015,.013));man(-2.45,-1.75,(.115,.045,.035),.90,.35,80,(.012,.010,.010));sl=tex('sl','wood',(.5,.34,.2),.5,.7)
    for y in(-1.85,-1.45):tube([(-2.2,y,.35),(-2.02,y,.10),(-1.7,y,.06),(-.9,y,.06)] if 0 else [(-4.4,y-.05,.06),(-3.5,y-.05,.06),(-3.2,y-.05,.12),(-3.05,y-.05,.34)],.03,sl)
    for i in range(6):box(-4.3+i*.22,-1.70,.16,.12,.55,.03,sl,.008)
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=30,v_segments=16,radius=.3)
    for v in bm.verts:v.co.x*=1.7;v.co.y*=.75;v.co.z*=.62
    o=new('sk',bm);o.location=(-3.75,-1.7,.34);add(o,mat('sack',(.20,.17,.12),.95,0,.8,8));light(-1.6,-7.3,1.9,150,.1,(.86,.92,1),(-2.2,-1.5,1));random.seed(5);fl=mat('flk',(.9,.93,1),.6,em=.5)
    for i in range(260):
        y=random.uniform(-6.4,-.4);bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=random.uniform(.007,.016));o=new('q',bm);o.location=(random.uniform(-5,3),y,random.uniform(0,3.4));add(o,fl,sm=False)
    shot('o1_shed',(-1.7,-7.4,1.55),(-1.5,0,1.12),35,(720,480),.6)
def film(k): # 기록 영화의 한 칸. 1 = 1 m, 무대 옆에서 객석 쪽을 함께 본다
    reset((.002,.002,.003) if k==1 else (.02,.02,.022));fl=tex('pl','plank',(.55,.42,.32),.5,.45);o=box(0,0,-.1,9,12,.2,fl,0);H=mat('hall',(.16,.05,.05),.8);W2=mat('wall',(.20,.11,.09),.8);G=mat('gold',(.62,.46,.20),.45,.3);V_=mat('vel',(.22,.012,.016),.85,0,.3,8)
    # 객석: 왼쪽(-x)으로 28 m
    box(-19,0,-1.1,29,16,.1,H,0);box(-33.4,0,4,.2,16,12,W2,0);box(-19,8,4,29,.2,12,W2,0);box(-19,-8,4,29,.2,12,W2,0);box(-19,0,9,29,16,.2,W2,0)
    for i in range(7):box(-32.9,-6.6+i*2.2,4.3,.5,.28,9,W2,.05)
    box(-31.7,0,2.75,3.2,15.8,.35,W2,.05);box(-30.1,0,3.25,.16,15.8,1.0,G if 0 else mat('rail',(.30,.10,.09),.6),.03);box(-30.05,0,3.78,.26,15.8,.10,G,.03);box(-30.02,0,2.92,.12,15.8,.08,G,.02)
    for y in(-3.2,.4,4.0):box(-31.6,y,4.7,3.2,.12,3.7,V_,.02) # 특별석 칸막이
    box(-33.1,-1.4,4.4,.1,3.3,3.2,mat('boxw',(.34,.20,.15),.8),0);random.seed(3);sd=bpy.data.meshes.new('s');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=10,radius=.12);bm.to_mesh(sd);bm.free()
    for p in sd.polygons:p.use_smooth=True
    sd.materials.append(mat('hr',(.05,.04,.035),.8));bd=bpy.data.meshes.new('b');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=10,radius=.26);bm.to_mesh(bd);bm.free();bd.materials.append(mat('cl',(.09,.085,.09),.9))
    st=bpy.data.meshes.new('t');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bm.to_mesh(st);bm.free();st.materials.append(mat('seat',(.26,.02,.025),.8))
    for r in range(16):
        x=-7-r*1.25
        for c in range(22):
            y=-6.6+c*.62+(0 if c<11 else .5);z=-1.05+r*.07;o=bpy.data.objects.new('t',st);o.location=(x-.25,y,z+.55);o.scale=(.10,.52,.9);SC.collection.objects.link(o)
            if random.random()<.8:
                for m_,dz,sc in((bd,.78,(.7,.9,1.1)),(sd,1.18,(1,.9,1.15))):o=bpy.data.objects.new('p',m_);o.location=(x+random.uniform(-.05,.05),y+random.uniform(-.05,.05),z+dz);o.scale=sc;SC.collection.objects.link(o)
    # 막과 무대
    for i in range(16):cyl(-4.3+.10*math.sin(i*2.1),3.6+i*.16,3.2,.14,6.6,V_,bev=0,seg=14)
    for i in range(10):cyl(-4.3+.10*math.sin(i*2.1),-6.4+i*.16,3.2,.14,6.6,V_,bev=0,seg=14)
    ac=(.02,.02,.022);man(-.6,.55,ac,1.02,0,95,(.02,.02,.02),up=k!=2);man(.9,1.15,(.20,.20,.12),.94,0,58,(.02,.02,.02),lie=1);wd=tex('tb','wood',(.8,.55,.36),.8,.5)
    if k==2:
        box(-.6,2.6,.74,1.2,.75,.05,wd,.01);[box(-.6+a*.52,2.6+b*.30,.36,.06,.06,.72,wd,.01) for a in(-1,1) for b in(-1,1)]
        for x,a in((-1.6,-15),(.35,190)):
            def ch():
                box(0,0,.45,.44,.42,.05,wd,.01);[box(q*.19,w*.18,.22,.045,.045,.44,wd,.01) for q in(-1,1) for w in(-1,1)];[box(-.19,w*.18,.72,.045,.045,.55,wd,.01) for w in(-1,1)];[box(-.19,0,z,.03,.36,.07,wd,.01) for z in(.70,.92)]
            group(since(ch),(x,2.6,0),(0,0,a))
    if k==1: # 무대의 불꽃과 특별석 안의 빛
        fx,fy=-.42,.77;light(fx,fy,2.34,26,.12,(1,.8,.5),(fx,fy,0));light(-31.2,-1.9,3.3,420,.3,(1,.8,.5),(-33.2,-1.3,4.6));f=mat('fl',(1,.78,.45),.5,em=60)
        for i in range(9):a=i*.7;tube([(fx,fy,2.17),(fx+.05*math.cos(a),fy+.05*math.sin(a),2.24),(fx+(.07+.03*(i%3))*math.cos(a),fy+(.07+.03*(i%3))*math.sin(a),2.30+.05*(i%4))],.011,f,kind='POLY')
    else:
        light(1.5,-3.5,6.2,620,.8,(1,.93,.82),(-.2,.9,.4));light(-6,-2,6,240,1,(1,.9,.75),(0,1.2,.6));light(-14,0,8.5,500,8,(1,.9,.8),(-18,0,0));light(-28,-1.4,6.5,90,2,(1,.9,.8),(-32,-1.4,3.5))
    shot(f'film{k}',(4.6,-2.5,1.62),(-3.4,1.05,1.42),27,(800,580),.5 if k!=1 else 1.2)
def j_film0():film(0)
def j_film1():film(1)
def j_film2():film(2)
def j_stain():
    j_flask(1)
for k in [k[2:] for k in list(globals()) if k.startswith('j_')]:
    if not ONLY or k in ONLY:globals()['j_'+k]()
