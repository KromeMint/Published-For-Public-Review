"""Exact phase-invariant relevance experiment. Not an LLM or hardware benchmark."""
from itertools import product
from collections import Counter
from functools import cmp_to_key
from iam_stream_v01 import E, Z, add, mul, scale, qmul
from iam_stream_context_v03 import EDGE, inv, transport, R
from iam_stream_association_v04 import PATTERNS, suffixes, input_at

def dot(a,b):
    z=Z
    for x,y in zip(a,b):z=add(z,mul(x,y))
    return z # numerator over 4

def sign(x):
    a,b=x; u=2*a+b; v=b
    if not u:return (v>0)-(v<0)
    if not v or (u>0)==(v>0):return (u>0)-(u<0)
    return ((u>0)-(u<0))*((u*u>5*v*v)-(u*u<5*v*v))
def cmp(a,b):return sign(add(a,scale(b,-1)))
def total(xs):
    z=Z
    for x in xs:z=add(z,x)
    return z
def winners(scores):
    top=max(scores,key=cmp_to_key(cmp))
    return {i for i,s in enumerate(scores) if s==top}
Q=[tuple(EDGE[i] for i in w) for w in PATTERNS]
T=[suffixes(w) for w in Q]

def main():
    stat=Counter(); n=0
    for ids in product(range(12),repeat=4):
        w=tuple(EDGE[i] for i in ids); s=suffixes(w); n+=1
        h=[sum(a==b for a,b in zip(ids,p)) for p in PATTERNS]
        hw={i for i,v in enumerate(h) if v==max(h)}
        ew=winners([dot(s[-1],t[-1]) for t in T])
        sw=winners([total(dot(a,b) for a,b in zip(s,t)) for t in T])
        rw=winners([total(dot(a,b) for a,b in zip(w,q)) for q in Q])
        for label,v in [('endpoint',ew),('suffix',sw),('residual',rw)]:
            stat[label,'overlap']+=bool(v&hw)
            stat[label,'subset']+=v<=hw
            stat[label,'exact_set']+=v==hw
            if len(hw)==1 and max(h)==3:stat[label,'unique_one_edit']+=v==hw
        if len(hw)==1 and max(h)==3:stat['one_edit_cases']+=1
        if ids in PATTERNS:assert sw==rw=={PATTERNS.index(ids)}
    print('exhaustive contexts',n,'query comparisons',n*len(Q),'unique one-edit cases',stat['one_edit_cases'],flush=True)
    for label in ('endpoint','suffix','residual'):
        print(label,{k:stat[label,k] for k in ('overlap','subset','exact_set','unique_one_edit')},flush=True)
    checks=0; raw=[]
    for i in range(384):
        raw=(raw+[input_at(i)])[-4:]
        if len(raw)<4:continue
        s=suffixes(raw)
        for query,t in zip(Q,T):
            prev=E
            for j,(a,b) in enumerate(zip(s,t)):
                p=(i*(j+2)+7*j)%30
                moved=qmul(inv(transport(a,p)),transport(b,p))
                d=qmul(qmul(R[p%6],moved),R[(-p)%6])
                assert d==qmul(inv(a),b)
                assert dot(d,prev)==dot(raw[-1-j],query[-1-j])
                prev=d;checks+=1
    print('moving phase residual and local score comparisons',checks, 'all passed',flush=True)
if __name__=='__main__':main()
