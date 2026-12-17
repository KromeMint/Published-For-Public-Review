"""Causal error-triggered probing at exact matched probe budgets; control only."""
from collections import deque
from random import Random
from iam_stream_operator_v10 import Expert, NAMES, COST, IDS
from iam_stream_sparse_v11 import evaluate
from iam_stream_context_v03 import EDGE, inv
from iam_stream_v01 import qmul

N=4096; FRAME=64

def stimuli(seed, irregular):
    r=Random(seed); schedule=Random(seed+10000)
    x=[r.randrange(12) for _ in range(N+2)]
    end=0; regime=-1
    for t in range(N):
        if t==end:
            regime=(regime+1)%3
            end=t+(schedule.randrange(160,801) if irregular else 512)
        i,j=x[t+2],x[t]; a,b=EDGE[i],EDGE[j]
        y=IDS[qmul(qmul(a,b),inv(a))] if regime==0 else IDS[qmul(qmul(b,a),inv(b))] if regime==1 else (i+j)%12
        if r.randrange(10)==0:y=r.randrange(12)
        yield i,j,y

def run(data, lag, period, adaptive):
    es=[Expert(256) for _ in NAMES]; pending=deque(); paired=deque(); scores=[0]*8
    err=deque(maxlen=12); quota=FRAME//period; used=0; last=-100; probes=correct=mults=ops=0; forced=triggered=0
    horizon=max(4,64//period)
    for t,(i,j,y) in enumerate(data):
        while pending and pending[0][0]<=t:
            due,entries,z,probe,choice=pending.popleft(); assert due==t
            err.append(int(next(p for k,key,p in entries if k==choice)!=z))
            for k,key,p in entries:es[k].update(key,z)
            if probe:
                v=tuple(int(p==z) for k,key,p in entries); paired.append(v)
                for k,h in enumerate(v):scores[k]+=h
                if len(paired)>horizon:
                    for k,h in enumerate(paired.popleft()):scores[k]-=h
        if t%FRAME==0:used=0
        choice=max(range(8),key=lambda k:(scores[k],-COST[k],-k))
        remaining=quota-used; slots=FRAME-t%FRAME
        if adaptive:
            # Only due prediction errors; no label, regime, or future inputs.
            urgent=adaptive != "blind" and len(err)==12 and sum(err)>=6 and t-last>=max(1,period//2)
            heartbeat=t-last>=2*period
            probe=remaining>0 and (remaining==slots or urgent or heartbeat)
            if probe:
                forced+=remaining==slots; triggered+=urgent and remaining!=slots
        else:probe=t%period==0
        if probe:used+=1;last=t;probes+=1
        assert 0<=used<=quota
        if slots==1:assert used==quota
        keys,c=evaluate(i,j,range(8) if probe else (choice,)); mults+=c;ops+=len(keys)
        entries=tuple((k,key,es[k].predict(key)) for k,key in keys.items())
        correct+=next(p for k,key,p in entries if k==choice)==y
        pending.append((t+lag,entries,y,probe,choice));assert len(pending)<=lag
    return correct,mults,ops,probes,triggered,forced

if __name__=='__main__':
    for irregular in (False,True):
        datasets=[list(stimuli(seed,irregular)) for seed in (81,29,47)]
        for lag in (1,8,32):
            for period in (2,4,8):
                p=[run(d,lag,period,False) for d in datasets];a=[run(d,lag,period,True) for d in datasets]
                agg=lambda r:tuple(sum(x[k] for x in r) for k in range(6))
                print('irregular',int(irregular),'lag',lag,'period',period,'periodic',agg(p),'trigger',agg(a),'seed_accuracy_delta',[x[0]-y[0] for x,y in zip(a,p)],flush=True)

    # Blind heartbeat/deadline control with the same exact quota.
    datasets=[list(stimuli(seed,True)) for seed in (81,29,47)]
    for period in (2,4,8):
        b=[run(d,8,period,"blind") for d in datasets]
        print('blind irregular lag 8 period',period,tuple(sum(x[k] for x in b) for k in range(6)),flush=True)
