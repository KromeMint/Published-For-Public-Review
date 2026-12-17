"""Event-driven context + versioned delayed learning. Synthetic, not IAM RTL."""
from collections import deque
from heapq import heappush, heappop
from random import Random
from iam_stream_v01 import E, qmul
from iam_stream_context_v03 import EDGE, Cell, inv, delay, transport
from iam_stream_learning_v06 import Model, TRAIN, label, K


def run(seed=11,n=1000,window=8,profile=0,lag=4,reverse=False,mode='version'):
    rng=Random(seed); ids=[rng.choice(TRAIN) for _ in range(n+K-1)]
    cells=[Cell(j) for j in range(K)]; queues=[deque() for _ in cells]
    active=[None]*K; done=[0]*K; heap=[]; feedback=deque(); model=Model()
    admitted=emitted=peak=peak_feedback=correct=catcorrect=checks=0
    last=1; first=None; predictions=[]; maxcoeff=0; updates_at_output=[]
    def push(t,j):heappush(heap,(t,-j if reverse else j,j))
    def launch(t,j):
        if active[j] is None and queues[j]:
            active[j]=queues[j].popleft();i=active[j][0]
            push(max(t,cells[j].activation)+delay(j,i,profile),j)
    def apply(t):
        nonlocal maxcoeff
        _,ii,x,y,g=feedback.popleft();model.update(ii,x,y,g,t)
        maxcoeff=max(maxcoeff,max(abs(c) for w in model.w for v in w for c in v))
    push(2,-1) # center at virtual time 1
    while heap:
        t,_,j=heappop(heap)
        if j==-2: # wall-time feedback event
            assert feedback and feedback[0][0]==t;apply(t);continue
        if j==-1:
            if admitted-emitted>=window:push(t+1,-1);continue
            i=admitted;admitted+=1;queues[0].append((i,EDGE[ids[i]],E,E,()))
            launch(t,0);peak=max(peak,admitted-emitted)
            if admitted<len(ids):push(t+1,-1)
            continue
        i,g,up_old,up_new,features=active[j];assert i==done[j]
        old=cells[j].read(t);new=qmul(up_old,g);cells[j].write(new)
        x=qmul(new,inv(up_new));features=features+(x,)
        assert x==(EDGE[ids[i-j]] if i>=j else E);checks+=1
        done[j]+=1;active[j]=None;launch(t,j)
        if j+1<K:queues[j+1].append((i,g,old,new,features));launch(t,j+1);continue
        assert i==emitted;emitted+=1
        if i<K-1:continue
        # Label provider and categorical control only use raw symbols.
        ii=tuple(ids[i-j] for j in range(K));y=label(ii)
        if mode=='version':
            while feedback and feedback[0][0]<=i:apply(t)
        g=model.predict(ii,features,t);predictions.append(g[0]);updates_at_output.append(model.updates[0])
        correct+=g[0]==y;catcorrect+=g[1]==y
        due=i+lag if mode=='version' else t+lag
        feedback.append((due,ii,features,y,g));peak_feedback=max(peak_feedback,len(feedback))
        if mode=='wall':push(due,-2)
        if first is None:first=t
        last=t
    while feedback:apply(last)
    assert emitted==admitted==len(ids) and done==[len(ids)]*K
    final=tuple(model.ref)
    return dict(correct=correct,categorical=catcorrect,checks=checks,elapsed=last-1,first=first-1,peak=peak,feedback_peak=peak_feedback,updates=model.updates[0],maxcoeff=maxcoeff,predictions=tuple(predictions),final=final,versions=tuple(updates_at_output))

if __name__=='__main__':
    from hashlib import sha256
    for mode in ('version','wall'):
        ref=None
        for profile,window,reverse in ((0,1,False),(0,8,False),(1,8,False),(1,8,True),(2,8,False)):
            r=run(profile=profile,window=window,reverse=reverse,mode=mode)
            sig=(r.pop('predictions'),r.pop('final'),r.pop('versions'))
            if ref is None:ref=sig
            same=sum(a==b for a,b in zip(sig[0],ref[0]))
            print(mode,profile,window,reverse,r,'same_predictions',same,'same_weights',sig[1]==ref[1],'same_versions',sig[2]==ref[2], 'digest',sha256(repr(sig).encode()).hexdigest()[:16],flush=True)
            if mode=='version':assert sig==ref
