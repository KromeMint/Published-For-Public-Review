"""Delayed online perceptron on geometric context; synthetic task only."""
from collections import deque
from itertools import product
from random import Random
from iam_stream_v01 import E,Z,add,scale,qmul
from iam_stream_context_v03 import EDGE,inv,transport
from iam_stream_relevance_v05 import dot,sign,total
K=4; ZERO=(Z,)*4
TRAIN=(0,1,2,3,8,9,10,11)
HELD=tuple(i for i in range(12) if i not in TRAIN)
def imag(q):return (Z,)+q[1:]
def plus(a,b,s=1):return tuple(add(x,scale(y,s)) for x,y in zip(a,b))
def pred(s):return 1 if sign(s)>=0 else -1
TEACH=tuple(imag(EDGE[i]) for i in (2,5,9,0))
def label(ids):return pred(total(dot(imag(EDGE[i]),w) for i,w in zip(ids,TEACH)))
def features(ids):
    s=E; out=[]
    for i in ids:
        nxt=qmul(EDGE[i],s); out.append(qmul(nxt,inv(s))); s=nxt
    return tuple(out)
class Model:
    def __init__(self):
        self.w=[ZERO]*K;self.p=[0]*K;self.ref=[ZERO]*K
        self.cat=[[0]*12 for _ in range(K)];self.updates=[0,0]
    def advance(self,t):
        for j in range(K):
            p=max(0,(t-1-j)//(1+j%3));assert p>=self.p[j]
            if p!=self.p[j]:self.w[j]=transport(self.w[j],p-self.p[j]);self.p[j]=p
    def predict(self,ids,x,t,moving=True):
        self.advance(t)
        score=total(dot(v,w) for v,w in zip(x,self.ref))
        if moving:assert score==total(dot(transport(v,p),w) for v,p,w in zip(x,self.p,self.w))
        return pred(score), 1 if sum(self.cat[j][i] for j,i in enumerate(ids))>=0 else -1
    def update(self,ids,x,y,guesses,t):
        self.advance(t)
        if guesses[0]!=y:
            for j in range(K):
                self.w[j]=plus(self.w[j],transport(x[j],self.p[j]),y)
                self.ref[j]=plus(self.ref[j],x[j],y)
                assert transport(self.w[j],-self.p[j])==self.ref[j]
            self.updates[0]+=1
        if guesses[1]!=y:
            for j,i in enumerate(ids):self.cat[j][i]+=y
            self.updates[1]+=1

def run(seed,lag,n=2400):
    rng=Random(seed);m=Model();q=deque();history=deque(maxlen=K); scores=[0,0,0];blocks=[]
    for t in range(1,n+K):
        history.appendleft(rng.choice(TRAIN))
        if len(history)<K:continue
        while q and q[0][0]<=t:
            _,ids,x,y,g=q.popleft();m.update(ids,x,y,g,t)
        ids=tuple(history);x=features(ids);y=label(ids);g=m.predict(ids,x,t)
        for j,v in enumerate((*g,1)):scores[j]+=v==y
        q.append((t+lag,ids,x,y,g))
        if (t-K+1)%400==0:blocks.append(tuple(scores))
    while q:
        t,ids,x,y,g=q.popleft();m.update(ids,x,y,g,t)
    test={name:[0,0,0,0] for name in ('seen','mixed','held')}
    t=n+K+lag
    for ids in product(range(12),repeat=K):
        name='seen' if all(i in TRAIN for i in ids) else 'held' if all(i in HELD for i in ids) else 'mixed'
        y=label(ids);g=m.predict(ids,tuple(EDGE[i] for i in ids),t,False);s=test[name];s[0]+=1
        for j,v in enumerate((*g,1),1):s[j]+=v==y
    return scores,blocks,m.updates,test
if __name__=='__main__':
    print('TRAIN',TRAIN,'HELD',HELD,flush=True)
    for seed,lag in ((11,1),(11,4),(29,4),(47,4),(11,16)):
        print(seed,lag,run(seed,lag),flush=True)
