"""Exact interaction ablation; offline causal replay, not RTL."""
import numpy as np
from itertools import product
from collections import Counter, defaultdict
from random import Random
from iam_stream_v01 import qmul
from iam_stream_context_v03 import EDGE, inv
from iam_stream_local_v08 import corpus
K=4; M=12; LAG=8
EDGE_ID={q:i for i,q in enumerate(EDGE)}
def conjugate(x,y):return qmul(qmul(x,y),inv(x))
def geometric_stream(n,seed):
    r=Random(seed); a=[r.randrange(M) for _ in range(K)]
    for i in range(K,n+1):
        a.append(r.randrange(M) if r.randrange(10)==0 else EDGE_ID[conjugate(EDGE[a[-1]],EDGE[a[-3]])])
    return a
def features(ids,mode):
    x=[EDGE[i] for i in ids]
    if mode=='additive':return x
    if mode=='conjugation_only':return [conjugate(x[0],x[2])]
    f=x+[qmul(x[0],x[2]),qmul(x[2],x[0])]
    return f if mode=='products' else f+[conjugate(x[0],x[2])]
def sign(a,b):
    u=2*int(a)+int(b);v=int(b)
    if u==0:return (v>0)-(v<0)
    if v==0 or (u>0)==(v>0):return (u>0)-(u<0)
    return ((u>0)-(u<0))*((u*u>5*v*v)-(u*u<5*v*v))
def predict(w,x):
    a=x[:,0];b=x[:,1];c=w[:,:,0];d=w[:,:,1]
    s=c@a+d@b;t=c@b+d@(a+b);best=0
    for j in range(1,M):
        if sign(s[j]-s[best],t[j]-t[best])>0:best=j
    return best
def run(a,mode,split=1200):
    X=[np.array(features(tuple(a[i-j] for j in range(K)),mode),dtype=np.int64).reshape(-1,2) for i in range(K-1,len(a)-1)]
    Y=a[K:];w=np.zeros((M,len(X[0]),2),dtype=np.int64);p=[];mc=0
    for t,x in enumerate(X):
        h=t-LAG
        if t<split and h>=0 and p[h]!=Y[h]:
            w[Y[h]]+=X[h];w[p[h]]-=X[h];mc=max(mc,int(np.max(np.abs(w))))
        p.append(predict(w,x))
    return sum(x==y for x,y in zip(p[:split],Y[:split])),sum(x==y for x,y in zip(p[split:],Y[split:])),mc,w.size
def pair_baseline(a,split=1200):
    X=[(a[i],a[i-2]) for i in range(K-1,len(a)-1)];Y=a[K:];tab=defaultdict(Counter);g=Counter();p=[]
    for t,x in enumerate(X):
        h=t-LAG
        if t<split and h>=0:tab[X[h]][Y[h]]+=1;g[Y[h]]+=1
        c=tab.get(x) or g;p.append(min(c,key=lambda k:(-c[k],k)) if c else 0)
    return sum(x==y for x,y in zip(p[:split],Y[:split])),sum(x==y for x,y in zip(p[split:],Y[split:]))
def collision_census():
    for name,rule in [('modular',lambda i,j:(i+j)%12),('geometric',lambda i,j:EDGE_ID[conjugate(EDGE[i],EDGE[j])])]:
        for kind in ('forward','both','conjugation'):
            groups=defaultdict(Counter)
            for i,j in product(range(M),repeat=2):
                a,b=EDGE[i],EDGE[j];f=qmul(a,b);r=qmul(b,a)
                key=f if kind=='forward' else (f,r) if kind=='both' else conjugate(a,b)
                groups[key][rule(i,j)]+=1
            print('census',name,kind,len(groups),sum(max(c.values()) for c in groups.values()),'/144',flush=True)
if __name__=='__main__':
    collision_census()
    for name,gen in [('modular',corpus),('geometric',geometric_stream)]:
        for seed in (81,29,47):
            a=gen(1803,seed)
            for mode in ('additive','products','conjugation','conjugation_only'):
                print(name,seed,mode,run(a,mode),flush=True)
            print(name,seed,'pair_counts',pair_baseline(a),flush=True)
