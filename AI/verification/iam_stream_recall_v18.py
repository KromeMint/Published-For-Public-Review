"""Latent conjugation recall with delayed feedback; exact replay, not RTL."""
from collections import deque
from random import Random
import numpy as np
from iam_stream_v01 import V,qmul
from iam_stream_context_v03 import EDGE,inv,transport,L,R
from iam_stream_interaction_v09 import conjugate,EDGE_ID
G=[q for q in V if q<tuple((-a,-b) for a,b in q)]
assert len(G)==60
X=np.array(EDGE,dtype=np.int64).reshape(12,8)
ALL=list(range(60))
def matrix(g):
    rows=[]
    for j in range(8):
        v=[0]*8;v[j]=2
        rows.append(np.array(conjugate(g,tuple(zip(v[::2],v[1::2])))).reshape(8))
    return np.stack(rows)
M=np.stack([matrix(g) for g in G])
def apply(ids,x):
    v=X[x]@M[ids];assert np.all(v%2==0)
    return v//2
def verify():
    masks=[];count=0
    for x in range(12):
        p=apply(ALL,x)
        for k,g in enumerate(G):assert tuple(map(tuple,p[k].reshape(4,2)))==conjugate(g,EDGE[x])
        for y in range(12):
            m=np.all(p==X[y],axis=1);assert sum(m)==5;masks.append(m)
    pairs=0
    for k,g in enumerate(G):
        for x in range(12):
            y=EDGE_ID[conjugate(g,EDGE[x])]
            for z in range(x+1,12):
                if EDGE[z][1:]==tuple((-a,-b) for a,b in EDGE[x][1:]):continue
                w=EDGE_ID[conjugate(g,EDGE[z])]
                assert sum(masks[12*x+y]&masks[12*z+w])==1;pairs+=1
            for p in (0,1,7,15,29):
                a,b=L[p%5],R[p%6]
                left=conjugate(a,g);right=conjugate(inv(b),inv(g))
                assert qmul(qmul(left,transport(EDGE[x],p)),right)==transport(EDGE[y],p)
                count+=1
    print('verify masks',len(masks),'nonparallel pairs',pairs,'moving phase',count,flush=True)
def data(seed,nrules,irregular):
    r=Random(seed);sched=Random(seed+93);rules=r.sample(ALL,nrules)
    for block in range(9 if nrules==3 else 8):
        duration=sched.randrange(128,385) if irregular else 256
        for t in range(duration):
            x=r.randrange(12);y=EDGE_ID[conjugate(G[rules[block%nrules]],EDGE[x])]
            if r.randrange(10)==0:y=r.randrange(12)
            yield block,t,x,y
def run(rows,lag,mode):
    recent=deque(maxlen=16);pending=deque();banks=[];last_used={};choice=None
    searches=checks=correct=early=early_n=0;clock=-100;replacements=0
    full_hist=deque();full_score=np.zeros(60,dtype=int)
    def match(ids,x,y):
        nonlocal checks
        checks+=len(ids);return np.all(apply(ids,x)==X[y],axis=1)
    def score(ids,history):
        nonlocal checks
        if not history:return np.zeros(len(ids),dtype=int)
        x,y=zip(*history);checks+=len(ids)*len(x)
        v=X[list(x)]@M[ids];assert np.all(v%2==0)
        return np.all(v//2==X[list(y)][None,:,:],axis=2).sum(axis=1)
    for t,(block,offset,x,y) in enumerate(rows):
        while pending and pending[0][0]<=t:
            due,h,z=pending.popleft();assert due==t;recent.append((h,z))
            if mode=='full':
                v=match(ALL,h,z);full_hist.append(v);full_score+=v
                if len(full_hist)>16:full_score-=full_hist.popleft()
        # Block, offset and present label are not used by selection.
        if mode=='full':choice=int(np.argmax(full_score))
        else:
            h=list(recent)[-8:];s=score(banks,h) if banks else []
            if banks:choice=max(banks,key=lambda j:(s[banks.index(j)],j==choice,-j))
            if len(recent)>=16 and t-clock>=8 and (not banks or max(s)<=4):
                clock=t;searches+=1;z=score(ALL,recent)
                top=int(np.argmax(z));second=int(np.partition(z,-2)[-2])
                if z[top]>=12 and z[top]-second>=2:
                    if top not in banks:
                        if len(banks)==2:
                            old=min(banks,key=lambda j:last_used.get(j,-1));banks.remove(old);replacements+=1
                        banks.append(top)
                    choice=top
            if choice is not None:last_used[choice]=t
        pred=0 if choice is None else EDGE_ID[tuple(map(tuple,apply([choice],x)[0].reshape(4,2)))]
        checks+=int(choice is not None);correct+=pred==y
        if offset<32 and block>=2:early+=pred==y;early_n+=1
        pending.append((t+lag,x,y));assert len(pending)<=lag
    return len(rows),correct,early,early_n,checks,searches,replacements
if __name__=='__main__':
    verify()
    for nrules,irregular in ((2,False),(2,True),(3,True)):
        datasets=[list(data(seed,nrules,irregular)) for seed in (109,113,127)]
        for lag in (8,32):
            for mode in ('full','recall'):
                r=[run(d,lag,mode) for d in datasets]
                print(nrules,irregular,lag,mode,tuple(map(sum,zip(*r))),r,flush=True)
