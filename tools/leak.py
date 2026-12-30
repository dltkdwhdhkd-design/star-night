# 새는 틈 찾기: 방 안 곳곳에서 사방으로 광선을 쏘아, 면의 뒤쪽을 맞히거나 방 밖으로 빠지면 틈이다
import sys;sys.argv=['x','3072','none'];exec(open('export.py').read())
import bpy;from mathutils.bvhtree import BVHTree;from mathutils import Vector;from collections import Counter
V,N,U,L,T,F=mesh([p for p in P if p['m'] not in('glass','decal') and (p.get('st') and p['N'] is None or p['c'] in('dome','tunnel','domeout'))]);b=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(int(q) for q in f) for f in F]);G=BVHTree.FromPolygons([tuple(q) for p in P if p['m']=='glass' for q in p['G'].reshape(-1,3)[[0,1,3,2]]],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(sum(p['m']=='glass' for p in P))])
r=np.random.default_rng(0);bad={};tot=0
for R in ROOM:
    x0,z0,x1,z1=R['r'];y=R['y'];h=R['h']
    if R['id'] in('out','roof'):continue
    for k in range(90):
        if R['id']=='dome':a,q=r.uniform(0,6.28),r.uniform(1,4.2);o=(12+q*math.sin(a),r.uniform(.4,2.6),-21+q*math.cos(a))
        elif R['id']=='tunnel':o=(r.uniform(20.45,21.45),r.uniform(-2.5,-1),r.uniform(-17,-5))
        elif R['id']=='land':o=(r.uniform(.4,23.6),y+r.uniform(.3,2.5),r.uniform(4.6,5.6)) if k%2 else (r.uniform(7.3,8.6),y+r.uniform(.3,2.5),r.uniform(.4,4))
        else:o=(r.uniform(x0+.35,x1-.35),y+r.uniform(.25,2.6),r.uniform(z0+.35,z1-.35))
        if R['id']=='hall' and o[2]<1.9 and o[0]>8.6 or R['id']=='stair' and o[0]>22.4:continue
        o=Vector(o)
        for _ in range(700):
            d=Vector(r.normal(size=3)).normalized();p,n,i,l=b.ray_cast(o,d);tot+=1
            if p is None:kind='빠짐';p=o+d*3;q=G.ray_cast(o,d)[0];
            elif n.dot(d)>1e-4:kind='뒷면';q=G.ray_cast(o,d,l)[0]
            else:
                q=G.ray_cast(o,d,l)[0];kind=None
                if not q and R['id'] not in('dome','stair','land','hall','tunnel','prep') and not(x0-.3<p.x<x1+.3 and z0-.3<p.z<z1+.3):kind='딴 방'
            if kind and q is None:
                if R['id']=='dome' and (p.y>3.0 or d.y>.12):continue # 돔의 열린 틈
                bad.setdefault((R['id'],kind),Counter())[(round(p.x*2)/2,round(p.y*2)/2,round(p.z*2)/2)]+=1
print('광선',tot)
for k,c_ in sorted(bad.items()):print(k,sum(c_.values()),c_.most_common(4))
