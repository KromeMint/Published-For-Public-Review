"""Selective operator evaluation with delayed feedback. Controlled replay, not RTL."""
from collections import deque, Counter
from random import Random
from iam_stream_operator_v10 import Expert, NAMES, COST, IDS
from iam_stream_context_v03 import EDGE, inv
from iam_stream_v01 import qmul

def stimuli(seed,n,block):
    rng=Random(seed); x=[rng.randrange(12) for _ in range(n+2)]
    for t in range(n):
        i,j=x[t+2],x[t]; regime=(t//block)%3
        a,b=EDGE[i],EDGE[j]
        y=IDS[qmul(qmul(a,b),inv(a))] if regime==0 else IDS[qmul(qmul(b,a),inv(b))] if regime==1 else (i+j)%12
        if rng.randrange(10)==0:y=rng.randrange(12)
        yield i,j,y,regime

def evaluate(i,j,active):
    a,b=EDGE[i],EDGE[j]; cache={}; count=0
    def mult(k,x,y):
        nonlocal count
        if k not in cache:cache[k]=qmul(x,y);count+=1
        return cache[k]
    def f():return mult('f',a,b)
    def r():return mult('r',b,a)
    def key(k):
        if k==0:return a
        if k==1:return b
        if k==2:return f()
        if k==3:return r()
        if k==4:return f(),r()
        if k==5:return mult('c',f(),inv(a))
        if k==6:return mult('d',r(),inv(b))
        return i,j
    return {k:key(k) for k in active},count

def run(seed,lag=8,period=4,n=7200,block=1200):
    experts=[Expert(256) for _ in NAMES]; pending=deque(); paired=deque(); scores=[0]*8
    horizon=max(4,64//period); correct=ops=mults=probes=0; chosen=Counter(); blocks=[]; hits=0
    for t,(i,j,y,regime) in enumerate(stimuli(seed,n,block)):
        while pending and pending[0][0]<=t:
            _,entries,z,probe=pending.popleft()
            for k,key,p in entries:experts[k].update(key,z)
            if probe:
                v=tuple(int(p==z) for k,key,p in entries);assert len(v)==8
                paired.append(v)
                for k,h in enumerate(v):scores[k]+=h
                if len(paired)>horizon:
                    for k,h in enumerate(paired.popleft()):scores[k]-=h
        choice=max(range(8),key=lambda k:(scores[k],-COST[k],-k))
        probe=t%period==0; active=range(8) if probe else (choice,)
        keys,c=evaluate(i,j,active);mults+=c;ops+=len(keys);probes+=probe
        entries=tuple((k,key,experts[k].predict(key)) for k,key in keys.items())
        prediction=next(p for k,key,p in entries if k==choice)
        correct+=prediction==y;hits+=prediction==y;chosen[choice]+=1
        pending.append((t+lag,entries,y,probe));assert len(pending)<=lag
        if (t+1)%block==0:blocks.append((regime,hits,chosen.most_common(1)[0]));hits=0;chosen.clear()
    return correct,ops,mults,probes,blocks

if __name__=='__main__':
    for lag in (1,8,32):
        for period in (1,2,4,8,16):
            r=[run(s,lag,period) for s in (81,29,47)]
            print(lag,period,tuple(sum(x[k] for x in r) for k in range(4)),[x[0] for x in r],flush=True)
    for period in (1,4,8):print('blocks',period,run(81,8,period)[4],flush=True)
