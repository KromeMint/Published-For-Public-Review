"""Event-driven local multiclass next-symbol learning; synthetic test, not RTL."""
from collections import deque, Counter, defaultdict
from heapq import heappush, heappop
from random import Random
from iam_stream_v01 import E,Z,add,qmul
from iam_stream_context_v03 import EDGE,Cell,inv,transport,delay
from iam_stream_relevance_v05 import dot,cmp
from iam_stream_learning_v06 import plus,ZERO
K=4; M=12; WIDTH=12

def corpus(n,seed=81):
    r=Random(seed); a=[r.randrange(M) for _ in range(K)]
    for i in range(K,n+1):
        a.append(r.randrange(M) if r.randrange(10)==0 else (a[-1]+a[-3])%M)
    return a

def argmax(s):
    best=0
    for c in range(1,M):
        if cmp(s[c],s[best])>0:best=c
    return best

def reference(a,lag):
    w=[[ZERO]*M for _ in range(K)]; p=[]
    for i in range(len(a)-1):
        h=i-lag
        if h>=K-1 and p[h]!=a[h+1]:
            for j in range(K):
                x=EDGE[a[h-j]];y=a[h+1];z=p[h]
                w[j][y]=plus(w[j][y],x);w[j][z]=plus(w[j][z],x,-1)
        if i<K-1:p.append(-1);continue
        s=[Z]*M
        for j in range(K):
            for c in range(M):s[c]=add(s[c],dot(EDGE[a[i-j]],w[j][c]))
        p.append(argmax(s))
    return p

def baseline(a,lag):
    tables=[defaultdict(Counter) for _ in range(K+1)]; out=[]
    for i in range(K-1,len(a)-1):
        h=i-lag
        if h>=K-1:
            for j in range(K+1):tables[j][tuple(a[h-j+1:h+1])][a[h+1]]+=1
        for j in range(K,-1,-1):
            c=tables[j].get(tuple(a[i-j+1:i+1]))
            if c:break
        out.append(min(c,key=lambda k:(-c[k],k)) if c else 0)
    return out

def run(a,lag,window,profile,reverse=False):
    assert lag>=1
    n=len(a)-1; cells=[Cell(j) for j in range(K)]; q=[deque() for _ in cells];hist=[deque() for _ in cells]
    weights=[[ZERO]*M for _ in cells]; phases=[0]*K; active=[False]*K; heap=[]; preds=[]
    admitted=0; peak=0; blocked=0; checks=0; maxcoeff=0; updates=0; first=None; last=1; overlap=0; peak_hist=0
    def push(t,j):heappush(heap,(t,-j if reverse else j,j))
    def launch(t,j):
        if active[j] or not q[j]:return
        i=q[j][0][0]; h=i-lag
        if h>=K-1 and h>=len(preds):return
        active[j]=True;push(max(t,cells[j].activation)+delay(j,i,profile)+2,j)
    push(2,-1)
    while heap:
        t,_,j=heappop(heap)
        if j==-1:
            if admitted-len(preds)>=window:blocked+=1;push(t+1,-1);continue
            i=admitted;admitted+=1;q[0].append((i,EDGE[a[i]],E,E,(Z,)*M));launch(t,0)
            peak=max(peak,admitted-len(preds))
            if admitted<n:push(t+1,-1)
            continue
        i,g,up_old,up_new,s=q[j].popleft(); active[j]=False
        cell=cells[j];old=cell.read(t);new=qmul(up_old,g);cell.write(new)
        x=qmul(new,inv(up_new));assert x==(EDGE[a[i-j]] if i>=j else E);checks+=1
        p=cell.phase; weights[j]=[transport(w,p-phases[j]) for w in weights[j]];phases[j]=p
        h=i-lag
        if h>=K-1:
            hi,hx=hist[j].popleft();assert hi==h and admitted>h+1
            y=a[h+1];z=preds[h]
            if y!=z:
                v=transport(hx,p);weights[j][y]=plus(weights[j][y],v);weights[j][z]=plus(weights[j][z],v,-1);updates+=1
        if i>=K-1:
            hist[j].append((i,x));v=transport(x,p)
            s=tuple(add(vs,dot(v,w)) for vs,w in zip(s,weights[j]))
        for w in weights[j]:
            for pair in w:
                for c in pair:
                    assert -(1<<(WIDTH-1))<=c<(1<<(WIDTH-1));maxcoeff=max(maxcoeff,abs(c))
        peak_hist=max(peak_hist,sum(map(len,hist)))
        if j+1<K:q[j+1].append((i,g,old,new,s));launch(t,j+1)
        else:
            assert i==len(preds);preds.append(argmax(s) if i>=K-1 else -1);last=t
            if i>=K-1:
                if first is None:first=t
                overlap+=admitted<n
            for k in range(K):launch(t,k)
        launch(t,j)
    assert admitted==len(preds)==n
    return preds,dict(elapsed=last-1,first=first-1,checks=checks,peak=peak,feedback_records=peak_hist,blocked=blocked,overlap=overlap,local_updates=updates,maxcoeff=maxcoeff)

if __name__=='__main__':
    a=corpus(603);lag=8;ref=reference(a,lag);base=baseline(a,lag);y=a[K:]
    assert len(y)==600
    print('synthetic next-symbol predictions',len(y),'direct geometric',sum(x==z for x,z in zip(ref[K-1:],y)),'ngram backoff',sum(x==z for x,z in zip(base,y)),flush=True)
    for profile,window,reverse in ((0,1,False),(0,8,False),(1,8,False),(1,8,True),(2,8,False)):
        p,s=run(a,lag,window,profile,reverse);assert p==ref
        print(profile,window,reverse,s,flush=True)
