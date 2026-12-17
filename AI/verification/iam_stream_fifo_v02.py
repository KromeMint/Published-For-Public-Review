"""FIFO-only causal join; output delivered via callback, not retained by fabric.
The input/output FIFOs are transport buffers, not associative context memory.
"""
from collections import deque
from heapq import heappush, heappop
from iam_stream_v01 import E, NEG, V, token, delays, qmul

def stream(n, emit, window=8, profile=0, seed=E, fixed=False, tie=0):
    assert n>0 and window>0
    inputs=[deque(),deque()]; ready=[deque(),deque()]; active=[None,None]
    state=[E,E]; heap=[]; admitted=emitted=0; last_input=1; first=None
    peak=peak_ready=blocked=0; latest=[0,0]; overlap=0; last_output=1
    def schedule(t,kind,s=-1):
        priority=(0 if kind=='done' else 1) if tie==0 else (1 if kind=='done' else 0)
        heappush(heap,(t,priority,s if tie==0 else -s,kind,s))
    def launch(t,s):
        if inputs[s] and active[s] is None:
            i,g=inputs[s].popleft(); active[s]=(i,g)
            schedule(t+delays(i,profile)[s],'done',s)
    schedule(2,'input')  # origin at 1, first input enabled afterward
    while heap:
        t,_,_,kind,s=heappop(heap)
        if kind=='input':
            if admitted-emitted>=window:
                blocked+=1;schedule(t+1,'input');continue
            i=admitted; admitted+=1;last_input=t
            for s,g in enumerate(token(i,fixed)):
                inputs[s].append((i,g));launch(t,s)
            peak=max(peak,admitted-emitted)
            if admitted<n:schedule(t+1,'input')
        else:
            i,g=active[s];assert i==latest[s];latest[s]+=1
            state[s]=qmul(g,state[s]) if s==0 else qmul(state[s],g)
            ready[s].append(state[s]);active[s]=None;launch(t,s)
            while ready[0] and ready[1]:
                l,r=ready[0].popleft(),ready[1].popleft()
                emit(emitted,t,qmul(qmul(l,seed),r));emitted+=1;last_output=t
                if first is None:first=t
                if admitted<n:overlap+=1
            peak_ready=max(peak_ready,len(ready[0])+len(ready[1]))
        assert all(len(inputs[s])+int(active[s] is not None)+len(ready[s])==admitted-emitted for s in (0,1))
    assert admitted==emitted==n and not any(ready) and not any(inputs)
    return dict(elapsed=last_output-1,first=first-1,peak=peak,peak_ready=peak_ready,blocked=blocked,overlap=overlap)

def test(n=10000):
    for p in range(3):
        for w in (1,2,8,32):
            expected=E; count=0
            def check(i,t,q):
                nonlocal expected,count
                assert i==count
                a,b=token(i);expected=qmul(qmul(a,expected),b)
                assert q==expected;count+=1
            s=stream(n,check,w,p);assert count==n
            print(p,w,s)
    for seed in (E,V[17]):
        for tie in (0,1):
            def check(i,t,q):
                if i in (14,44):assert q==qmul(NEG,seed)
                if i in (29,59):assert q==seed
            stream(60,check,8,1,seed,True,tie)
    print('FIFO-only exact streaming checks passed')
if __name__=='__main__':test()
