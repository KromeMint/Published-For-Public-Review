"""Exact two-sided operator identification; table-assisted verification control."""
from collections import Counter, deque
from itertools import combinations
from random import Random
import numpy as np
from iam_stream_v01 import V,E,qmul
from iam_stream_context_v03 import inv
N=120; ix={q:i for i,q in enumerate(V)}; e=ix[E]
T=np.array([[ix[qmul(a,b)] for b in V] for a in V],dtype=np.int16)
I=np.array([ix[inv(a)] for a in V]); G=np.array([i for i,q in enumerate(V) if q<tuple((-a,-b) for a,b in q)])
C=T[T[G[:,None],np.arange(N)],I[G,None]]
# Unique representatives: left factor modulo sign; right factor fixed by anchor.
A=np.repeat(G,N); B=np.tile(np.arange(N),60)

def identify(obs):
    x0,y0=obs[0]; keep=np.ones(60,dtype=bool)
    for x,y in obs[1:]:
        keep &= C[:,T[x,I[x0]]]==T[y,I[y0]]
    a=G[keep];b=T[T[I[x0],I[a]],y0]
    return a,b

def verify():
    # For each possible relative input, characterize its centralizer modulo center.
    counts=Counter(int(sum(C[:,x]==x)) for x in range(N))
    # All 7021 unordered distinct nonidentity relative pairs (including central -1).
    hist=Counter(int(sum((C[:,x]==x)&(C[:,z]==z))) for x,z in combinations([i for i in range(N) if i!=e],2))
    rng=Random(19); checks=0
    for a,b in zip(A,B):
        x0=rng.randrange(N);x1=rng.randrange(N);x2=rng.randrange(N)
        obs=[(x,int(T[T[a,x],b])) for x in (x0,x1,x2)]
        aa,bb=identify(obs)
        assert np.any((aa==a)&(bb==b))
        brute=(T[T[A,x0],B]==obs[0][1])&(T[T[A,x1],B]==obs[1][1])&(T[T[A,x2],B]==obs[2][1])
        assert set(zip(aa,bb))==set(zip(A[brute],B[brute]));checks+=1
    print('centralizer census',sorted(counts.items()),'pair census',sorted(hist.items()),'all-operator comparisons',checks,flush=True)

def run(seed,noise,lag,n=1536):
    rng=Random(seed);rules=[(int(rng.choice(G)),rng.randrange(N)) for _ in range(3)]
    hist=deque(maxlen=12);pending=deque();bank=[];choice=None;correct=0;full_correct=0;discovery=0;pair_checks=0;full_checks=0;full_hist=deque();scores=np.zeros(len(A),dtype=np.int16);retained_checks=0; sparse_checks=0; sparse_scores=np.zeros(len(A),dtype=np.int16); sparse_hist=deque()
    for t in range(n):
        a,b=rules[(t//256)%3];x=rng.randrange(N);y=int(T[T[a,x],b]);y=rng.randrange(N) if rng.random()<noise else y
        while pending and pending[0][0]<=t:
            _,h,z=pending.popleft();hist.append((h,z));v=T[T[A,h],B]==z;scores+=v;full_hist.append(v);full_checks+=len(A)
            if len(full_hist)>12:scores-=full_hist.popleft()
            aa,bb=identify([(h,z)]);ids=np.arange(60)*N+bb
            assert np.all(A[ids]==aa) and np.all(B[ids]==bb)
            sparse_scores[ids]+=1;sparse_hist.append(ids);sparse_checks+=60
            if len(sparse_hist)>12:sparse_scores[sparse_hist.popleft()]-=1
            assert np.array_equal(scores,sparse_scores)
        k=int(np.argmax(scores));full_correct+=T[T[A[k],x],B[k]]==y;full_checks+=1;sparse_checks+=1
        if bank:
            aa,bb=np.array(bank).T;h,z=np.array(hist).T;ss=(T[T[aa[:,None],h],bb[:,None]]==z).sum(axis=1);retained_checks+=len(bank)*len(hist);choice=bank[int(np.argmax(ss))]
        else:ss=[]
        # search only when retained candidates fail; generate hypotheses from anchor pairs
        if len(hist)==12 and (not bank or max(ss)<8) and t%4==0:
            discovery+=1;h,z=np.array(hist).T; candidates=set()
            # every ordered-by-time pair can be an anchor and a relative constraint
            for i,j in combinations(range(12),2):
                aa,bb=identify([hist[i],hist[j]]);pair_checks+=60;candidates.update(zip(map(int,aa),map(int,bb)))
            if candidates:
                cand=sorted(candidates);aa,bb=np.array(cand).T;ss=(T[T[aa[:,None],h],bb[:,None]]==z).sum(axis=1);retained_checks+=len(cand)*12
                k=int(np.argmax(ss));top=cand[k]
                if ss[k]>=8 and sum(ss==ss[k])==1:
                    if top not in bank:bank.append(top)
                    choice=top
        if choice is not None:correct+=T[T[choice[0],x],choice[1]]==y;retained_checks+=1
        pending.append((t+lag,x,y))
    return correct,full_correct,discovery,pair_checks+retained_checks,full_checks,sparse_checks,len(bank)
if __name__=='__main__':
    verify()
    for noise in (0,.1):
        for lag in (8,32):
            rows=[run(s,noise,lag) for s in (131,137,139)]
            print(noise,lag,[tuple(map(int,r)) for r in rows],'aggregate',tuple(map(int,map(sum,zip(*rows)))),flush=True)
