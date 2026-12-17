"""Bounded two-embedding online learning, local moving frames. Not IAM RTL."""
from collections import deque
import numpy as np
from iam_stream_context_v03 import transport
from iam_stream_sparse_v11 import evaluate
from iam_stream_trigger_v12 import stimuli
from iam_stream_interaction_v09 import sign,predict

# four operators: raw pair, two products, forward and reverse conjugation
OPS=(7,4,5,6)
# raw pair key is integer IDs, translate back to edge quaternions
from iam_stream_context_v03 import EDGE
RADIUS=8; LAG=8; N=2048

def mat(p):
    rows=[]
    for i in range(8):
        a=[0]*8;a[i]=2
        rows.append(np.array(transport(tuple(zip(a[::2],a[1::2])),p)).reshape(8))
    return np.stack(rows)
MATS=[mat(p) for p in range(30)]
def move(x,p):
    sh=x.shape; v=x.reshape(-1,8)@MATS[p%30]
    assert np.all(v%2==0)
    return (v//2).reshape(sh)
def bounded(x):
    a=x[...,0];b=x[...,1]
    u=int(np.sum(a*a+b*b))-4*RADIUS**2;v=int(np.sum(2*a*b+b*b))
    return sign(u,v)<=0 and sign(u+v,-v)<=0

def feature(k,key):
    if k==7:key=tuple(EDGE[i] for i in key)
    elif k!=4:key=(key,)
    return np.array(key,dtype=np.int64).reshape(-1,4,2)

class Learner:
    def __init__(self,k):
        self.w=np.zeros((12,2 if k in (4,7) else 1,4,2),dtype=np.int64)
        self.p=0;self.accept=0;self.reject=0;self.maxcoef=0
    def advance(self,p):
        self.w=move(self.w,p-self.p);self.p=p
        self.maxcoef=max(self.maxcoef,int(np.max(np.abs(self.w))))
        assert self.maxcoef<=2*RADIUS
    def predict(self,x):
        return predict(self.w.reshape(12,-1,2),move(x,self.p).reshape(-1,2))
    def learn(self,x,y,z):
        if y==z:return
        x=move(x,self.p);a=self.w[y]+x;b=self.w[z]-x
        # Both golden embeddings must satisfy the same radius per quaternion.
        if all(bounded(v) for v in (*a,*b)):
            self.w[y]=a;self.w[z]=b;self.accept+=1
            self.maxcoef=max(self.maxcoef,int(np.max(np.abs(self.w))))
            assert self.maxcoef<=2*RADIUS
        else:self.reject+=1

def run(data,period,policy,moving=True):
    es=[Learner(k) for k in OPS];pending=deque();paired=deque();errs=deque(maxlen=12);score=[0]*4
    credit=probes=discard=correct=ops=mults=0;last=-period;preds=[];choices=[];tallies=[0]*4
    for t,(i,j,y) in enumerate(data):
        def advance(k):es[k].advance(max(0,(t-k)//(1+k%3)) if moving else 0)
        while pending and pending[0][0]<=t:
            due,items,label,chosen,probe=pending.popleft();assert due==t
            errs.append(int(next(z for k,x,z in items if k==chosen)!=label))
            for k,x,z in items:advance(k);es[k].learn(x,label,z)
            if probe:
                v=tuple(int(z==label) for k,x,z in items);paired.append(v)
                for k,h in enumerate(v):score[k]+=h
                if len(paired)>max(4,64//period):
                    for k,h in enumerate(paired.popleft()):score[k]-=h
        credit+=1
        if credit>4*period:credit-=1;discard+=1
        chosen=max(range(4),key=lambda k:(score[k],-es[k].w.size,-k))
        urgent=policy=='error' and len(errs)==12 and sum(errs)>=6 and t-last>=max(1,period//2)
        probe=credit>=period and (urgent or t-last>=2*period or (policy=='periodic' and t-last>=period) or credit==4*period)
        if probe:credit-=period;probes+=1;last=t
        assert probes*period+credit+discard==t+1
        active=range(4) if probe else (chosen,)
        keys,c=evaluate(i,j,[OPS[k] for k in active]);mults+=c;ops+=len(keys)
        items=[]
        for k in active:
            advance(k);x=feature(OPS[k],keys[OPS[k]]);z=es[k].predict(x);items.append((k,x,z))
            tallies[k]+=1
        z=next(z for k,x,z in items if k==chosen);preds.append(z);choices.append(chosen);correct+=z==y
        pending.append((t+LAG,items,y,chosen,probe));assert len(pending)<=LAG
    logical=[move(e.w,-e.p).tolist() for e in es]
    stats=(correct,probes,ops,mults,sum(e.accept for e in es),sum(e.reject for e in es),max(e.maxcoef for e in es),credit,discard)
    return stats,(preds,choices,logical),tallies

if __name__=='__main__':
    from itertools import islice
    for seed in (101,103,107):
        data=list(islice(stimuli(seed,True),N))
        for p,policy in ((1,'periodic'),(4,'periodic'),(4,'error'),(8,'error')):
            s,signature,activity=run(data,p,policy)
            ref,signature0,_=run(data,p,policy,False)
            assert signature==signature0 and s[:6]==ref[:6] and s[7:]==ref[7:]
            print(seed,p,policy,s,'active',activity,'exact phase confluence PASS',flush=True)
