# 문과 창을 닫은 채 방 안 곳곳에서 사방을 보아 바깥이나 면의 뒤쪽이 보이는 틈을 찾는다: MAP=lodge python3 leak_test.py
import sys;sys.argv=['x','2560','none'];exec(open('export.py').read())
import bpy;from mathutils.bvhtree import BVHTree;from mathutils import Vector;from collections import Counter
V=[];Fc=[];own=[]
Q=[p for p in P if p['m']!='decal']
for k,p in enumerate(Q):
    G=np.asarray(p['G']);h,w=G.shape[:2];b=len(V);V+=[tuple(map(float,x)) for x in G.reshape(-1,3)];dr=p.get('drop')
    for i in range(h-1):
        for j in range(w-1):
            if dr is not None and dr[i,j]:continue
            a=b+i*w+j;Fc+=[(a,a+1,a+w+1),(a,a+w+1,a+w)];own+=[k,k]
for d in DOOR: # 닫힌 문
    x,y,z=d['p'];w,h=d['w'],d['h'];b=len(V);V+=[(x,y-.02,z),(x+w,y-.02,z),(x+w,y+h,z),(x,y+h,z)] if d['ax']=='x' else [(x,y-.02,z),(x,y-.02,z+w),(x,y+h,z+w),(x,y+h,z)];Fc+=[(b,b+1,b+2),(b,b+2,b+3)];own+=[-1,-1]
for w in WIN:
    q=np.array(w[1:]).reshape(4,3);b=len(V);V+=[tuple(map(float,x)) for x in q];Fc+=[(b,b+1,b+2),(b,b+2,b+3)];own+=[-1,-1]
B=BVHTree.FromPolygons(V,Fc);r=np.random.default_rng(0);tot=0;bad={}
def inside(R,x,z):
    return not any(q is not R and q['id']!='out' and abs(q['y']-R['y'])<.6 and (q['r'][2]-q['r'][0])*(q['r'][3]-q['r'][1])<(R['r'][2]-R['r'][0])*(R['r'][3]-R['r'][1]) and q['r'][0]-.1<x<q['r'][2]+.1 and q['r'][1]-.1<z<q['r'][3]+.1 for q in ROOM)
for R in ROOM:
    if R['id']=='out':continue
    x0,z0,x1,z1=R['r']
    for k in range(260):
        o=Vector((r.uniform(x0+.35,x1-.35),R['y']+r.uniform(1.0,1.9),r.uniform(z0+.35,z1-.35)))
        if not inside(R,o.x,o.z):continue
        g=B.ray_cast(o,Vector((0,-1,0)));
        if g[0] is None:continue
        for _ in range(900):
            d=Vector(r.normal(size=3)).normalized();p,n,i,l=B.ray_cast(o,d);tot+=1
            if p is None:kind='하늘'
            elif own[i]<0:continue
            elif Q[own[i]]['c'] in('out','roof') and Q[own[i]].get('st') is None and R['id']!='out':kind='바깥'
            elif Q[own[i]].get('st') and n.dot(d)>1e-3:kind='뒷면'
            else:continue
            q=p or o+d*4;bad.setdefault((R['id'],kind),Counter())[(round(q.x*4)/4,round(q.y*4)/4,round(q.z*4)/4)]+=1
print('본 방향',tot)
for k,c_ in sorted(bad.items()):print(k,sum(c_.values()),c_.most_common(5))
