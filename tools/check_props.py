# 떠 있는 물건, 벽을 뚫은 물건, 서로 겹친 가구를 찾는다
import sys;sys.argv=['x','3072','none'];exec(open('export.py').read())
import bpy;from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
def tri(p):
    G=p['G'];v=G.reshape(-1,3);n=G.shape[1];f=[]
    for i in range(G.shape[0]-1):
        for j in range(n-1):a=i*n+j;f+=[(a,a+1,a+n+1),(a,a+n+1,a+n)]
    return v,f
def samp(p,s=.02):
    G=p['G'];o=[]
    for i in range(G.shape[0]-1):
        for j in range(G.shape[1]-1):
            a,b,c_,d=G[i,j],G[i,j+1],G[i+1,j+1],G[i+1,j];nu=min(60,int(max(np.linalg.norm(b-a),np.linalg.norm(c_-d))/s)+2);nv=min(60,int(max(np.linalg.norm(d-a),np.linalg.norm(c_-b))/s)+2)
            u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv));u=u[...,None];v=v[...,None];o.append((a*(1-u)*(1-v)+b*u*(1-v)+c_*u*v+d*(1-u)*v).reshape(-1,3))
    return np.concatenate(o)
Q=[p for p in P if p['m']!='glass' and p['c'] not in('out','domeout')];St=[p for p in Q if p.get('st')];Pr=[p for p in Q if not p.get('st')]
V=[];Fc=[]
for p in St:v,f=tri(p);n=len(V);V+=[tuple(x) for x in v];Fc+=[tuple(a+n for a in t) for t in f]
B=BVHTree.FromPolygons(V,Fc);print('구조',len(St),'물건 면',len(Pr))
S=[samp(p) for p in Pr];par=list(range(len(Pr)+1));R0=len(Pr)
def fd(i):
    while par[i]!=i:par[i]=par[par[i]];i=par[i]
    return i
def un(a,b):par[fd(a)]=fd(b)
for i,s in enumerate(S):
    if any((r:=B.find_nearest(tuple(q),.03)) and r[3] is not None and r[3]<.016 for q in s[::max(1,len(s)//400)]):un(i,R0)
bb=np.array([(s.min(0)-.016,s.max(0)+.016) for s in S])
tr=[None]*len(S)
order=np.argsort(bb[:,0,0])
for a_ in range(len(order)):
    i=order[a_]
    for b_ in range(a_+1,len(order)):
        j=order[b_]
        if bb[j,0,0]>bb[i,1,0]:break
        if fd(i)==fd(j) or (bb[j,0]>bb[i,1]).any() or (bb[i,0]>bb[j,1]).any():continue
        if tr[i] is None:tr[i]=cKDTree(S[i])
        if tr[i].query(S[j],distance_upper_bound=.016)[0].min()<.016:un(i,j)
g={}
for i in range(len(Pr)):
    if fd(i)!=fd(R0):g.setdefault(fd(i),[]).append(i)
print('바닥이나 벽에 닿지 않은 덩어리',len(g))
for k,l in sorted(g.items(),key=lambda t:-len(t[1])):
    lo=np.min([bb[i,0] for i in l],0);hi=np.max([bb[i,1] for i in l],0);d=min((B.find_nearest(tuple(q))[3] or 9) for i in l for q in S[i][::5]);print(Pr[l[0]]['c'],Pr[l[0]]['n'],Pr[l[0]]['m'],len(l),np.round((lo+hi)/2,2),np.round(hi-lo-.03,2),'간격',round(d,3))
# 벽 뚫기
IN=[(r['id'],r['r'],r['y'],r['h']) for r in ROOM if r['id'] not in('out','roof','dome','tunnel','land','stair','hall')]
print('벽을 넘은 면')
for i,p in enumerate(Pr):
    c_=S[i].mean(0)
    for id_,(x0,z0,x1,z1),y,h in IN:
        if x0<c_[0]<x1 and z0<c_[2]<z1 and y-.1<c_[1]<y+h:
            lo,hi=S[i].min(0),S[i].max(0);o=max(x0+.06-lo[0],hi[0]-x1+.06,z0+.06-lo[2],hi[2]-z1+.06,y-.012-lo[1],hi[1]-y-h)
            if o>.012 and p['m']!='decal' and p['c']!='doors':print(' ',id_,p['m'],np.round((lo+hi)/2,2),np.round(hi-lo,2),round(o,3))
