# 조각을 모아 빛 지도 자리를 나누고, 블렌더로 빛을 굽고, 게임용 파일로 저장
import sys;from build import *
import json,struct,time
SZ=int(sys.argv[1]) if len(sys.argv)>1 else 2048;MODE=sys.argv[2] if len(sys.argv)>2 else 'geo'
IN=dict(out=.40,domeout=.45,roof=.45,tunnel=.7);bake=[p for p in P if not p['nob']]
def pack(k):
    R=[]
    for p in bake:
        s=k*p['d']*IN.get(p['c'],1);w=min(SZ//2,max(2,round(p['w']*s)));h=min(SZ//2,max(2,round(p['h']*s)));R.append((w+4,h+4))
    o=sorted(range(len(R)),key=lambda i:(-R[i][1],-R[i][0]));x=y=rh=0;pos=[None]*len(R)
    # 높이순 선반 채우기: 남은 폭에 맞는 것부터
    for i in o:
        w,h=R[i]
        if x+w>SZ:x=0;y+=rh;rh=0
        if y+h>SZ:return None
        pos[i]=(x,y,w,h);x+=w;rh=max(rh,h)
    return pos
lo,hi=2,60
while hi-lo>.4:
    m=(lo+hi)/2
    if pack(m):lo=m
    else:hi=m
pos=pack(lo);print('patches',len(P),'texel/m',round(lo,1))
for p,(x,y,w,h) in zip(bake,pos):
    fu=np.linspace(0,1,p['G'].shape[1]) if p.get('su') is None else np.array(p['su']);fv=np.linspace(0,1,p['G'].shape[0]) if p.get('sv') is None else np.array(p['sv']);u=(x+2.5+fu*(w-5))/SZ;v=(y+2.5+fv*(h-5))/SZ;p['L']=np.stack(np.meshgrid(u,v),-1);p['px']=(x,y,w,h)
def mesh(ps):
    V,N,U,L,T,F=[],[],[],[],[],[];b=0
    for p in ps:
        G=p['G'];a,c_=G.shape[:2];idx=np.arange(a*c_).reshape(a,c_);q=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4)
        if p.get('drop') is not None:q=q[~p['drop'].ravel()]
        n=p['N']
        if n is None:
            if a==2 and c_==2:
                x=np.cross(G[0,1]-G[0,0],G[1,0]-G[0,0]);
                if np.linalg.norm(x)<1e-9:x=np.cross(G[0,1]-G[0,0],G[1,1]-G[0,0])
                n=np.broadcast_to(x/max(np.linalg.norm(x),1e-9),G.shape)
            else:
                x=np.cross(np.gradient(G,axis=1),np.gradient(G,axis=0));l=np.linalg.norm(x,axis=-1,keepdims=True);n=x/np.maximum(l,1e-9);n=np.where(l<1e-9,n[0,0],n)
        for t in(q[:,[0,1,2]],q[:,[0,2,3]]):F.append(t+b)
        V.append(G.reshape(-1,3));N.append(np.asarray(n).reshape(-1,3));U.append(p['U'].reshape(-1,2));L.append(p.get('L',np.zeros(G.shape[:2]+(2,))).reshape(-1,2));T.append(np.tile(p['t'],(a*c_,1))*(1 if p.get('tv') is None else np.repeat(np.asarray(p['tv'],float),c_)[:,None]));b+=a*c_
    V,N,U,L,T,F=map(np.concatenate,(V,N,U,L,T,F));e=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)>1e-9;return V,N,U,L,T,F[e]
# 보이는 방만 그리려고, 벽의 면을 그 면이 향한 방으로 나눈다. 바깥 면은 ext:건물
def rm_at(q,skip=()):
    # 먼저 그 층의 바닥과 천장 사이에 있는 방을 찾고, 없을 때만 넉넉하게 본다 (아래층 벽의 윗부분이 위층 방으로 넘어가지 않게)
    for lo,hi in((.12,.2),(.7,.3)):
        b=None;ba=1e9
        for r in ROOM:
            a,z,x,w=r['r']
            if r['id'] in skip or q[1]>VTOP.get(r['id'],99) or not(a-.01<=q[0]<=x+.01 and z-.01<=q[2]<=w+.01 and r['y']-lo<=q[1]<=r['y']+r['h']+hi):continue
            s=(x-a)*(w-z)
            if s<ba:ba=s;b=r['id']
        if b:return b
def vis(p):
    c=p['c'];G=p['G'];a,b=G.shape[:2]
    if p['n'] or not p.get('st') or c in('doors','out') or c in VTOP:return [(c,None)]
    C=(G[:-1,:-1]+G[:-1,1:]+G[1:,1:]+G[1:,:-1])/4;n=np.cross(G[0,-1]-G[0,0],G[-1,0]-G[0,0]);l=np.linalg.norm(n)
    if l<1e-9 or a*b>6000:return [(c,None)]
    n=n/l;out={}
    for i in range(a-1):
        for j in range(b-1):
            q=C[i,j];k=c
            if min(p['w'],p['h'])<=.27: # 문이 뚫린 자리의 옆면은 문과 함께 늘 그린다
                for d in DOOR:
                    x,y,z=d['p'];u,v,t=(q[0]-x,q[1]-y,q[2]-z) if d['ax']=='x' else (q[2]-z,q[1]-y,q[0]-x)
                    if abs(t)<.16 and -.12<u<d['w']+.12 and -.1<v<d['h']+.12:k='doors'
            if k!='doors' and abs(n[1])<.5:
                r=rm_at(q+n*.22)
                k=('ext:'+BLD.get(c,'a')) if r in(None,'out') else r
            out.setdefault(k,np.ones((a-1,b-1),bool))[i,j]=False
    return list(out.items())
grp={}
for p in P:
    for k,dr in vis(p):
        q=p
        if dr is not None:q=dict(p,drop=dr if p.get('drop') is None else dr|p['drop'])
        if q.get('drop') is not None and q['drop'].all():continue
        grp.setdefault((k,p['n'] or '',p['m']),[]).append(q)
SIDE=lambda d:[rm_at((d['p'][0]+(d['w']/2 if d['ax']=='x' else s),d['p'][1]+1,d['p'][2]+(s if d['ax']=='x' else d['w']/2))) or 'out' for s in(-.35,.35)]
VIS=dict(door={d['id']:SIDE(d) for d in DOOR},win=WIN,link=LINKS,bld=BLD);print('문이 잇는 방',VIS['door'])
piv={'door:'+d['id']:d['p'] for d in DOOR};piv['shelf']=[20.95,0,.42];piv.update({'c:'+q['id']:q['o'] for q in CONT})
if MODE=='geo' or MODE=='all':
    out=bytearray();meta=[];tri=0
    for (ch,nd,m),ps in grp.items():
        V,N,U,L,T,F=mesh(ps)
        if nd:V=V-np.array(piv[nd])
        o=len(out);n=len(V);tri+=len(F);U=U-np.floor(U.min(0)) if m not in('decal','glass') else U
        parts=[V.astype('<f4').tobytes(),U.astype('<f4').tobytes(),(np.clip(L,0,1)*65535).round().astype('<u2').tobytes(),np.pad((np.clip(N,-1,1)*127).round().astype('i1'),((0,0),(0,1))).tobytes(),np.pad((np.clip(T,0,1.3)/1.3*255).round().astype('u1'),((0,0),(0,1)),constant_values=255).tobytes(),F.astype('<u4' if n>65535 else '<u2').tobytes()]
        for q in parts:out+=q
        while len(out)%4:out+=b'\0'
        meta.append(dict(c=ch,n=nd,m=m,o=o,v=n,i=len(F)*3,w=int(n>65535)))
    F_='world' if MAP=='obs' else MAP
    open(f'../data/{F_}.bin','wb').write(out)
    json.dump(dict(mesh=meta,col=COL,floor=FLOOR,ramp=RAMP,item=ITEM,door=DOOR,room=ROOM,piv=piv,box=CONT,vis=VIS,**(dict(eye=[float(v) for v in EYE]) if MAP=='obs' else {}),big=1),open(f'../data/{F_}.json','w'),ensure_ascii=False,separators=(',',':'));print('tris',tri,'bytes',len(out),'meshes',len(meta),'items',len(ITEM))
if MODE in('bake','all'):
    import bpy
    SPP=int(sys.argv[3]) if len(sys.argv)>3 else 64;t0=time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SPP;sc.cycles.use_denoising=False;sc.cycles.max_bounces=10;sc.cycles.diffuse_bounces=8;sc.cycles.sample_clamp_indirect=6;sc.cycles.use_adaptive_sampling=False
    V,N,U,L,T,F=mesh(bake);TX=dict(plank=(.44,.28,.17),wood=(.58,.40,.25),plaster=(.83,.82,.80),paper=(.76,.73,.64),concrete=(.55,.55,.55),tile=(.76,.76,.76),fabric=(.72,.72,.72),metal=(.62,.62,.62),snow=(.92,.94,.97),brick=(.5,.3,.23),books=(.32,.26,.2),plain=(.88,.88,.88),decal=(.6,.58,.52))
    lin=lambda q:np.where(q<.04,q/12.9,((q+.055)/1.055)**2.4)
    TRV=np.concatenate([np.full(p['G'].shape[0]*p['G'].shape[1],1. if p.get('tr') else 0.) for p in bake]);alb=np.concatenate([np.clip(lin(np.array(TX[p['m']])*np.clip(np.tile(p['t'],(p['G'].shape[0]*p['G'].shape[1],1))*(1 if p.get('tv') is None else np.repeat(np.asarray(p['tv'],float),p['G'].shape[1])[:,None]),0,1)),.01,.9) for p in bake])
    img=bpy.data.images.new('LM',SZ,SZ,float_buffer=True,alpha=False);img.colorspace_settings.name='Non-Color'
    me=bpy.data.meshes.new('W');me.from_pydata(np.stack([V[:,0],-V[:,2],V[:,1]],-1).tolist(),[],F.tolist());uv=me.uv_layers.new(name='L');vi=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);uv.data.foreach_set('uv',L[vi].astype('f4').ravel());at_=me.attributes.new('alb','FLOAT_COLOR','POINT');at_.data.foreach_set('color',np.c_[alb,TRV].astype('f4').ravel())
    # 부드러운 면은 부드러운 법선으로
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool));me.normals_split_custom_set_from_vertices(np.stack([N[:,0],-N[:,2],N[:,1]],-1).tolist())
    ob=bpy.data.objects.new('W',me);sc.collection.objects.link(ob);m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');b=nt.nodes.new('ShaderNodeBsdfDiffuse');a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='alb';im=nt.nodes.new('ShaderNodeTexImage');im.image=img;nt.links.new(a.outputs['Color'],b.inputs['Color']);lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMath');mx.operation='MAXIMUM';mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';tr=nt.nodes.new('ShaderNodeBsdfTransparent');ms=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]);nt.links.new(lp.outputs['Is Diffuse Ray'],mx.inputs[1]);nt.links.new(mx.outputs[0],mu.inputs[0]);nt.links.new(a.outputs['Alpha'],mu.inputs[1]);nt.links.new(mu.outputs[0],ms.inputs[0]);nt.links.new(b.outputs[0],ms.inputs[1]);nt.links.new(tr.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],o.inputs[0]);nt.nodes.active=im;im.select=True;me.materials.append(m)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputWorld');b=nt.nodes.new('ShaderNodeBackground');g=nt.nodes.new('ShaderNodeTexGradient');tc=nt.nodes.new('ShaderNodeTexCoord');b.inputs[0].default_value=(*SUN['sky'],1);b.inputs[1].default_value=SUN['s'];nt.links.new(b.outputs[0],o.inputs[0])
    s=bpy.data.lights.new('s','SUN');s.energy=SUN['e'];s.color=SUN['c'];s.angle=math.radians(1.2);so=bpy.data.objects.new('s',s);sc.collection.objects.link(so)
    from mathutils import Vector
    el=math.radians(SUN['el']);az=math.radians(SUN['az']);d=Vector((math.cos(el)*math.sin(az),math.cos(el)*math.cos(az),math.sin(el)));so.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    for x,y,z,e,col,r in LAMPS:
        q=bpy.data.lights.new('l','POINT');q.energy=e;q.color=col;q.shadow_soft_size=r;qo=bpy.data.objects.new('l',q);qo.location=(x,-z,y);sc.collection.objects.link(qo)
    # 유난히 어두운 곳을 위한 옅은 빛은 넣지 않는다: 손전등이 필요하다
    bpy.context.view_layer.objects.active=ob;ob.select_set(True);sc.render.bake.use_pass_direct=True;sc.render.bake.use_pass_indirect=True;sc.render.bake.use_pass_color=False;sc.render.bake.margin=2
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'});print('bake',round(time.time()-t0),'s')
    px=np.empty(SZ*SZ*4,'f4');img.pixels.foreach_get(px);np.save(f'/tmp/lm_{MAP}.npy',px.reshape(SZ,SZ,4)[...,:3])
    json.dump([p['px'] for p in bake],open(f'/tmp/lm_{MAP}.json','w'))
