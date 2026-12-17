"""Delayed causal operator selection, bounded statistics; controlled replay, not RTL."""
from collections import Counter, defaultdict, deque
from random import Random
from itertools import product
from iam_stream_context_v03 import EDGE, inv
from iam_stream_v01 import qmul

NAMES=('a','b','ab','ba','ab,ba','aba^-1','bab^-1','pair')
M=12; IDS={q:i for i,q in enumerate(EDGE)}

def signatures(i,j):
    a,b=EDGE[i],EDGE[j]; f,r=qmul(a,b),qmul(b,a)
    return a,b,f,r,(f,r),qmul(f,inv(a)),qmul(r,inv(b)),(i,j)

def stream(seed,n,block):
    rng=Random(seed); x=[rng.randrange(M) for _ in range(n+2)]
    for t in range(n):
        i,j=x[t+2],x[t]; regime=(t//block)%3
        s=signatures(i,j)
        y=(IDS[s[5]] if regime==0 else IDS[s[6]] if regime==1 else (i+j)%M)
        if rng.randrange(10)==0:y=rng.randrange(M)
        yield s,y,regime

class Expert:
    def __init__(self,capacity):
        self.capacity=capacity;self.history=deque();self.count=defaultdict(Counter)
    def predict(self,key):
        c=self.count.get(key);return min(c,key=lambda y:(-c[y],y)) if c else 0
    def update(self,key,y):
        self.history.append((key,y));self.count[key][y]+=1
        if len(self.history)>self.capacity:
            k,z=self.history.popleft();c=self.count[k];c[z]-=1
            if not c[z]:del c[z]
            if not c:del self.count[k]

def run(seed,lag=8,cap=256,gate=64,block=1200,blocks=6):
    experts=[Expert(cap) for _ in NAMES]; pending=deque(); performance=deque(); scores=[0]*len(NAMES)
    tally=[0]*len(NAMES); adaptive=0; byblock=[]; select=Counter(); choices=Counter(); good=Counter(); learned=0
    for t,(keys,y,regime) in enumerate(stream(seed,block*blocks,block)):
        if t%block==0:good=Counter();choices=Counter()
        while pending and pending[0][0]<=t:
            _,ks,label,p=pending.popleft(); correctness=tuple(int(v==label) for v in p)
            performance.append(correctness)
            for j,v in enumerate(correctness):scores[j]+=v;experts[j].update(ks[j],label)
            if len(performance)>gate:
                for j,v in enumerate(performance.popleft()):scores[j]-=v
            learned+=1
        assert learned==max(0,t-lag+1)
        p=tuple(e.predict(k) for e,k in zip(experts,keys))
        # Gate selects only from prior feedback, ties resolved by fewer signature states.
        choice=max(range(len(NAMES)),key=lambda j:(scores[j],-COST[j],-j))
        adaptive+=p[choice]==y;good['adaptive']+=p[choice]==y;select[choice]+=1;choices[choice]+=1
        for j,v in enumerate(p):tally[j]+=v==y;good[j]+=v==y
        pending.append((t+lag,keys,y,p));assert len(pending)<=lag
        if (t+1)%block==0:byblock.append((regime,good['adaptive'],good[7],choices.most_common(2)))
    return adaptive,tally,byblock,select,learned
COST=[len({signatures(i,j)[k] for i,j in product(range(M),repeat=2)}) for k in range(len(NAMES))]
if __name__=='__main__':
    print('signature cardinalities',dict(zip(NAMES,COST)))
    for lag in (1,8,32):
        for seed in (81,29,47):
            a,b,c,d,e=run(seed,lag);print('seed',seed,'lag',lag,'adaptive',a,'fixed',b,'blocks',c,'selected',dict(d),'feedback',e,flush=True)

def pair_gate(seed,lag,block=1200,blocks=6):
    caps=(16,32,64,128,192,256,512,848);assert sum(caps)==8*256
    experts=[Expert(c) for c in caps];pending=deque();perf=deque();scores=[0]*8
    tally=[0]*8;adaptive=0
    for t,(keys,y,_) in enumerate(stream(seed,block*blocks,block)):
        key=keys[-1]
        while pending and pending[0][0]<=t:
            _,k,z,p=pending.popleft();v=tuple(int(o==z) for o in p);perf.append(v)
            for j,e in enumerate(experts):scores[j]+=v[j];e.update(k,z)
            if len(perf)>64:
                for j,vv in enumerate(perf.popleft()):scores[j]-=vv
        p=tuple(e.predict(key) for e in experts);choice=max(range(8),key=lambda j:(scores[j],-caps[j]))
        adaptive+=p[choice]==y
        for j,v in enumerate(p):tally[j]+=v==y
        pending.append((t+lag,key,y,p))
    return adaptive,tally
if __name__=='__main__':
    for lag in (1,8,32):
        for seed in (81,29,47):print('pair_gate',seed,lag,pair_gate(seed,lag),flush=True)
