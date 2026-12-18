#!/usr/bin/env python3
"""M042 cycle-interface presentation for arbitrary ordered comparative words.

Uses the published M040/M041 exact permutation/group and Smith helpers.
Requires NumPy (exact small-modulus integer arithmetic) and SymPy.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations_with_replacement, product
import argparse,json,random
import numpy as np
from m040_audit import identity, perm_inv, perm_power, integer_smith, local_smith
from m041_audit import SL25, golden_icosians

def cycles(g):
    seen=set();out=[]
    for i in range(len(g)):
        if i in seen:continue
        c=[];j=i
        while j not in seen:
            seen.add(j);c.append(j);j=g[j]
        out.append(c)
    return out

def sum_cycles(cs,Z):
    return [[sum(Z[i][j] for i in c) for j in range(len(Z[0]))] for c in cs]

def constants(cs,n):
    k=len(cs);out=[[0]*k for _ in range(n)]
    for a,c in enumerate(cs):
        for i in c:out[i][a]=1
    return out

def integrate(cs,Z):
    """Root-zero R on column vectors. D R = I-E Q, R D = I-K A."""
    n=len(Z);k=len(Z[0]);Y=[[0]*k for _ in range(n)]
    for c in cs:
        for a,b in zip(c,c[1:]):
            Y[b]=[Y[a][j]-Z[b][j] for j in range(k)]
    return Y

def interface(word,cs=None):
    """Return reduced B (delete zero first columns and last rows), cycle data."""
    if cs is None:cs=[cycles(g) for g in word]
    c=[len(x) for x in cs];N=len(word[0]);off=[0]
    for x in c:off.append(off[-1]+x)
    B=[[0]*(off[-1]-c[0]) for _ in range(off[-1]-c[-1])]
    for j in range(1,len(word)):
        Z=constants(cs[j],N)
        for i in range(j-1,-1,-1):
            a=sum_cycles(cs[i],Z)
            for t,row in enumerate(a):B[off[i]+t][off[j]-c[0]:off[j+1]-c[0]]=row
            Z=integrate(cs[i],Z)
    return B,cs,c

def product_matrix(word):
    """Independent actual difference product, no cycle integration."""
    n=len(word[0]);A=np.eye(n,dtype=np.int64)
    for g in word:A=A[np.array(perm_inv(g))]-A
    return A

def full_invariants(word,cs=None):
    B,_,c=interface(word,cs)
    d=integer_smith(B) if B else []
    torsion=[x for x in d if x>1]
    free=sum(c)-sum(x!=0 for x in d)
    n=len(word[0])
    assert free+len(torsion)<=n
    return [1]*(n-free-len(torsion))+torsion+[0]*free

def rank_mod(A,p):
    A=np.array(A,dtype=np.int64,copy=True)%p
    if A.size==0:return 0
    r=0
    for j in range(A.shape[1]):
        ix=np.flatnonzero(A[r:,j])
        if not len(ix):continue
        i=r+ix[0];A[[r,i]]=A[[i,r]]
        A[r,j:]=A[r,j:]*pow(int(A[r,j]),-1,p)%p
        A[r+1:,j:]=(A[r+1:,j:]-A[r+1:,j,None]*A[r,j:])%p
        r+=1
        if r==A.shape[0]:break
    return r

def mod_length(A,p,k,rows=None):
    if len(A)==0:return (rows or 0)*k
    v=local_smith(A,p,k)
    return (len(A)-len(v))*k+sum(k if x is None else x for x in v)

def check_rank(word,primes=(2,3,5,7,13,1009)):
    B,_,c=interface(word);A=product_matrix(word)
    for p in primes:assert rank_mod(A,p)==len(word[0])-sum(c)+rank_mod(B,p)
    return len(primes)

def check_local(word,p,k):
    B,_,c=interface(word);A=product_matrix(word).tolist()
    assert mod_length(A,p,k)==mod_length(B,p,k)+(c[-1]*k)
    return 1

def check_integer(word,cs=None):
    d=full_invariants(word,cs);e=integer_smith(product_matrix(word).tolist())
    assert d==e,(d,e)
    return d

def primes_of(n):
    ps=[];p=2
    while p*p<=n:
        if n%p==0:
            ps.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:ps.append(n)
    return ps

def pair_census(P,O,I):
    # Ordered pairs of generators reduce to unordered cyclic-subgroup pairs:
    # overlap matrices depend only on subgroups, reversal transposes them.
    subs={}
    for i in range(len(P)):
        H=frozenset(perm_power(P[i],j)[I] for j in range(O[i]))
        subs.setdefault(H,i)
    assert len(subs)==49
    subs={H:i for H,i in subs.items() if O[i]>1}
    Hs=list(subs);gen=list(subs.values());ix={h:i for i,h in enumerate(Hs)}
    inv=[perm_inv(p)[I] for p in P]
    transports=[]
    for g in range(len(P)):
        transports.append([ix[frozenset(P[g][P[h][inv[g]]] for h in H)] for H in Hs])
    pending=set(combinations_with_replacement(range(len(Hs)),2))
    support=Counter();representatives=[];order_support=defaultdict(Counter);count=0
    while pending:
        a,b=min(pending)
        orb={tuple(sorted((T[a],T[b]))) for T in transports}
        assert orb<=pending
        pending-=orb
        i,j=gen[a],gen[b];word=[P[i],P[j]]
        B,_,c=interface(word);d=integer_smith(B)
        ps=tuple(sorted({p for x in d if x>1 for p in primes_of(x)}))
        assert set(ps)<={2,3,5}
        key=",".join(map(str,ps)) or "none"
        support[key]+=len(orb);count+=len(orb)
        orders=tuple(sorted((O[i],O[j])))
        order_support[str(orders)][key]+=len(orb)
        # Direct modular ranks on the original regular matrix for every orbit.
        checks=check_rank(word)
        representatives.append({"elements":[i,j],"orders":orders,"orbit_size":len(orb),
                                "overlap_smith_histogram":dict(Counter(d)),"rank_checks":checks})
    assert count==1176
    assert support=={"2":572,"3":275,"2,3":115,"none":76,"3,5":60,"5":57,"2,5":21}
    return {"subgroups":len(Hs),"classified_pairs":count,"conjugacy_representatives":len(representatives),
            "prime_support_pair_census":dict(support),"by_order_pair":{k:dict(v) for k,v in order_support.items()},
            "representatives":representatives}

def vecR(cs,x):
    return [a[0] for a in integrate(cs,[[x] for x in x])]

def forward(g,x):
    return [x[i]-x[j] for j,i in enumerate(perm_inv(g))]

def cycle_sums(cs,x):return [sum(x[i] for i in c) for c in cs]

def output_defects(cs,y):
    z=y[:];out=[]
    for s in reversed(cs):
        out.append(cycle_sums(s,z));z=vecR(s,z)
    return list(reversed(out))

def recover_check(word,rng):
    B,cs,c=interface(word);n=len(word[0])
    # Arbitrary input and arbitrary additive defects, plus backward reconstruction.
    x0=[rng.randint(-20,20) for _ in range(n)]
    defects=[[rng.randint(-10,10) for _ in s] for s in cs]
    for inject in (False,True):
        x=x0[:];anchors=[];states=[x[:]];actual=[]
        for g,s,d in zip(word,cs,defects):
            anchors.append([x[t[0]] for t in s]);x=forward(g,x)
            if inject:
                for cyc,v in zip(s,d):x[cyc[0]]+=v
                actual.append(d)
            else:actual.append([0]*len(s))
            states.append(x[:])
        f=output_defects(cs,x)
        a=[z for block in anchors[1:] for z in block]
        b=[sum(z*t for z,t in zip(row,a)) for row in B]+[0]*c[-1]
        assert [z for row in actual for z in row]==[v+w for v,w in zip([z for row in f for z in row],b)]
        for i in reversed(range(len(word))):
            z=vecR(cs[i],x)
            for cyc,v in zip(cs[i],anchors[i]):
                for j in cyc:z[j]+=v
            assert z==states[i]
            x=z
        assert x==x0
    return 2

def golden_label_isomorphism(P,O,I,Q,QO,QI):
    """Verify a Cayley-label bijection between SL(2,5) and golden quaternions."""
    n=len(P)
    a=next(i for i in range(n) if O[i]==4)
    def bfs(b):
        seen={I};todo=[I]
        for v in todo:
            for j in (a,b):
                w=P[j][v]
                if w not in seen:seen.add(w);todo.append(w)
        return todo
    b=next(i for i in range(n) if O[i]==6 and len(bfs(i))==n)
    order=bfs(b)
    for aa in (i for i,o in enumerate(QO) if o==4):
        for bb in (i for i,o in enumerate(QO) if o==6):
            f={I:QI};ok=True
            for v in order:
                for j,jj in ((a,aa),(b,bb)):
                    w=P[j][v];ww=Q[jj][f[v]]
                    if w in f and f[w]!=ww:ok=False;break
                    f[w]=ww
                if not ok:break
            if ok and len(set(f.values()))==n:
                assert all(f[P[i][j]]==Q[f[i]][f[j]] for i in range(n) for j in range(n))
                return f
    raise AssertionError("no golden isomorphism")

def hist(d):return {str(x):k for x,k in sorted(Counter(d).items())}

def run():
    rng=random.Random(420121);counts=Counter();G,P,O,J,I=SL25()
    census=pair_census(P,O,I)
    counts["native_two_channel_conjugacy_smith_cases"]=census["conjugacy_representatives"]
    counts["native_two_channel_direct_modular_rank_checks"]=sum(x["rank_checks"] for x in census["representatives"])
    # General words: exact direct integer Smith, root-gauge independence,
    # zero/identity factors, repeated factors, arbitrary noncommutation.
    for _ in range(150):
        n=rng.randint(2,11);word=[]
        for j in range(rng.randint(1,7)):
            g=list(range(n));rng.shuffle(g);word.append(tuple(g))
        d=check_integer(word);counts["general_word_integer_smith_checks"]+=1
        cs=[cycles(g) for g in word]
        for s in cs:
            for j,cyc in enumerate(s):
                k=rng.randrange(len(cyc));s[j]=cyc[k:]+cyc[:k]
        assert full_invariants(word,cs)==d;counts["root_gauge_checks"]+=1
        counts["constructive_forward_backward_checks"]+=recover_check(word,rng)
    for _ in range(70):
        word=[P[rng.randrange(120)] for i in range(rng.randint(2,7))]
        counts["native_word_direct_modular_rank_checks"]+=check_rank(word)
        for p in (2,3,5,13):
            counts["native_word_modular_length_checks"]+=check_local(word,p,4)
        counts["constructive_forward_backward_checks"]+=recover_check(word,rng)
    # Prime 13: exact Smith on both the original stack product and interface.
    i13=[77,97,116]
    e13=[P[i] for i in i13];d13=check_integer(e13)
    assert hist(d13)=={"0":40,"1":66,"3":8,"39":2,"936":4}
    counts["exhibited_native_word_exact_smith_checks"]+=1
    B,_,c=interface(e13)
    assert c==[40,12,40]
    assert rank_mod(B,13)==46 and len(B)==len(B[0])==52
    adj=[]
    for i in range(2):
        A,_,_=interface(e13[i:i+2])
        d=integer_smith(A);assert d==[1]*11+[3]
        assert rank_mod(A,13)==12
        adj.append(hist(d))
    # Two triples with identical adjacent overlap Smith forms but distinct full rank.
    ex2=[]
    for ii in ([106,87,90],[92,30,80]):
        word=[P[i] for i in ii];d=check_integer(word);counts["exhibited_native_word_exact_smith_checks"]+=1
        adj2=[hist(integer_smith(interface(word[i:i+2])[0])) for i in range(2)]
        ex2.append({"elements":[G[i] for i in ii],"orders":[O[i] for i in ii],
                    "smith":hist(d),"adjacent_overlap_smith":adj2,"rank":120-d.count(0)})
    assert ex2[0]["adjacent_overlap_smith"]==ex2[1]["adjacent_overlap_smith"]
    assert [x["rank"] for x in ex2]==[72,68]
    # Transport the exceptional word to native golden quaternion coordinates.
    Q,QO,QJ=golden_icosians();iso=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1))
    golden_indices=[iso[i] for i in i13];gw=[Q[i] for i in golden_indices]
    assert full_invariants(gw)==d13
    counts["golden_exceptional_interface_smith_checks"]+=1
    counts["golden_word_direct_modular_rank_checks"]+=check_rank(gw)
    for p in (2,3,5,13):
        counts["golden_word_modular_length_checks"]+=check_local(gw,p,4)
    for _ in range(24):
        word=[Q[rng.randrange(120)] for j in range(rng.randint(2,6))]
        counts["golden_word_direct_modular_rank_checks"]+=check_rank(word)
    return {"counts":dict(counts),"pair_census":census,
            "prime_13_word":{"elements":[G[i] for i in i13],"orders":[O[i] for i in i13],
                  "cycle_counts":c,"smith":hist(d13),"adjacent_overlap_smith":adj,
                  "interface_rank_Q":52,"interface_rank_F13":46,
                  "original_rank_Q":80,"original_rank_F13":74,
                  "transported_coupling_rank_Q":28,"transported_coupling_rank_F13":22,
                  "golden_sorted_vertex_indices":golden_indices,
                  "golden_label_multiplication_checks":14400},
            "same_adjacent_different_triples":ex2,
            "scope":"Arbitrary word theorem; finite native pair census. No claim all prime obstructions of longer words are bounded."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
