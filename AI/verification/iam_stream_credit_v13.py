"""Local exploration credits; causal replay, not native IAM RTL."""
from collections import deque
from iam_stream_trigger_v12 import stimuli, run as frame_run
from iam_stream_operator_v10 import Expert, NAMES, COST
from iam_stream_sparse_v11 import evaluate

def run(data, lag, period, mode, capacity=4):
    es=[Expert(256) for _ in NAMES]; pending=deque(); paired=deque(); scores=[0]*8
    err=deque(maxlen=12); credit=0; last=-period; correct=mults=ops=probes=lost=burst=0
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
        credit+=1
        if credit>capacity*period:credit-=1;lost+=1
        choice=max(range(8),key=lambda k:(scores[k],-COST[k],-k))
        urgent=mode=='error' and len(err)==12 and sum(err)>=6 and t-last>=max(1,period//2)
        heartbeat=t-last>=2*period
        probe=credit>=period and (urgent or heartbeat or (mode=='periodic' and t-last>=period) or credit==capacity*period)
        if probe:
            credit-=period;probes+=1;burst+=int(urgent and not heartbeat);last=t
        assert 0<=credit<=capacity*period and period*probes+credit+lost==t+1
        keys,c=evaluate(i,j,range(8) if probe else (choice,)); mults+=c;ops+=len(keys)
        entries=tuple((k,key,es[k].predict(key)) for k,key in keys.items())
        correct+=next(p for k,key,p in entries if k==choice)==y
        pending.append((t+lag,entries,y,probe,choice));assert len(pending)<=lag
    return correct,mults,ops,probes,credit,lost,burst

def main():
    seeds=(101,103,107)
    for irregular in (False,True):
        data=[list(stimuli(s,irregular)) for s in seeds]
        for lag,p in ((8,4),(8,8),(32,8)):
            for mode in ('periodic','blind','error','frame'):
                r=[frame_run(d,lag,p,True) if mode=='frame' else run(d,lag,p,mode) for d in data]
                agg=tuple(sum(x[k] for x in r) for k in range(4))
                print(int(irregular),lag,p,mode,agg,'seeds',[x[0] for x in r], 'extras', [x[4:] for x in r],flush=True)
if __name__=='__main__':main()
