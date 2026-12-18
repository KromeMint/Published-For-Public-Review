#!/usr/bin/env python3
"""M041: antipodal two-sector weighted signed contraction and parity gluing.
Uses the public M040 audit helpers; run beside m040_audit.py.
Standard library by default; --sympy for independent integer Smith checks.
"""
from collections import Counter
from itertools import product, combinations, permutations
import argparse, random, json
from m040_audit import (identity, compose, perm_inv, perm_power, ord_perm,
                       DSU, stack, local_smith, integer_smith, forecast)

def xor_rank(rows):
    piv={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j in piv:x^=piv[j]
            else:piv[j]=x;break
    return len(piv)

def masked_kernel(rows, mask):
    """Rank of projection and spanning rows of its kernel inside W."""
    piv={};ker=[]
    for x in rows:
        while x&mask:
            j=(x&mask).bit_length()-1
            if j in piv:x^=piv[j]
            else:
                piv[j]=x
                break
        else:
            if x:ker.append(x)
    return len(piv),ker

def bits(x):
    while x:
        a=x&-x;yield a.bit_length()-1;x^=a

def parity_of(x, parities):
    s=0
    for j in bits(x):s^=parities[j]
    return s

def split2(g):
    o=ord_perm(g);a=o&-o;m=o//a
    u=identity(len(g)) if a==1 else perm_power(g,m*pow(m,-1,a))
    h=identity(len(g)) if m==1 else perm_power(g,a*pow(a,-1,m))
    assert compose(u,h)==g
    return h,u

def pairs(J):
    reps=[];lab={};sign={}
    assert compose(J,J)==identity(len(J))
    for i,j in enumerate(J):
        assert i!=j
        if i not in lab:
            k=len(reps);reps.append(i);lab[i]=lab[j]=k
            sign[i]=1;sign[j]=-1
    return reps,lab,sign

def signed_diff(i,j,s):
    d={i:-1};d[j]=d.get(j,0)+s
    return {j:c for j,c in d.items() if c}

def normalize(q,d):
    d={j:c for j,c in d.items() if c}
    if not d:return None
    assert len(d)<=2
    if len(d)==1:
        j,c=next(iter(d.items()))
        assert abs(c) in (1,2)
        return q+(abs(c)==2),{j:1}
    assert all(abs(x)==1 for x in d.values())
    return q,d

def packet_stream(channels,J):
    reps,lab,sign=pairs(J);m=len(reps);n=2*m
    for g,r in channels:
        assert r>=1 and compose(g,J)==compose(J,g)
        h,u=split2(g)
        # M040 local equality: replace each channel by odd first order and
        # its 2-part at the prescribed depth.
        for a,depth,kind in ((h,1,"odd"),(u,r,"dyadic")):
            if a==identity(n):continue
            o=ord_perm(a)
            if kind=="dyadic":
                assert a==J or (o==4 and compose(a,a)==J)
            ai=perm_inv(a)
            for i,v in enumerate(reps):
                j=lab[ai[v]];s=sign[ai[v]]
                if kind=="odd":
                    yield [(0,signed_diff(i,j,1)),(0,signed_diff(i+m,j+m,s))]
                elif a==J:
                    yield [(depth,{i+m:1})]
                else:
                    q,b=divmod(depth,2)
                    # P_-^q (P_--I)^b, ignoring the independent overall unit
                    v2=perm_power(ai,q%4)[v]
                    k=lab[v2];s2=sign[v2]
                    if b:
                        # Difference of two signed basis images.
                        z={k+m:-s2}
                        l=lab[ai[v2]]+m
                        z[l]=z.get(l,0)+sign[ai[v2]]
                        z={j:c for j,c in z.items() if c}
                    else:z={k+m:s2}
                    yield [(depth-1,signed_diff(i,j,1)),(q,z)]

def signed_contract(packets):
    """Diagonalize F using weighted signed edges/pins; no powers of 2 formed."""
    gens=[x for pack in packets for q,z in pack if (x:=normalize(q,z)) is not None]
    piv=[]
    while gens:
        p=min(range(len(gens)),key=lambda i:gens[i][0])
        w,a=gens.pop(p);j=min(a);s=a[j]
        piv.append((w,j,a))
        new=[]
        for q,z in gens:
            d=z.copy();c=d.get(j,0)*s
            if c:
                for i,t in a.items():d[i]=d.get(i,0)-c*t
            normalized=normalize(q,d)
            if normalized is not None:new.append(normalized)
        gens=new
    assert all(piv[i][0]<=piv[i+1][0] for i in range(len(piv)-1))
    return piv

def packet_residue(pack,piv):
    row=0
    for q,z in pack:
        d=z.copy()
        for i,(w,j,a) in enumerate(piv):
            c=d.get(j,0)*a[j]
            if not c:continue
            for k,t in a.items():d[k]=d.get(k,0)-c*t
            if q==w:
                if c&1:row^=1<<i
            elif q<w:
                # Divisibility follows from the row's membership in F.
                shift=w-q
                assert shift <= (abs(c)&-abs(c)).bit_length()-1
                if (c>>shift)&1:row^=1<<i
        assert not any(d.values())
    return row

def predict(channels,J,details=False):
    n=len(J);m=n//2
    packets=list(packet_stream(channels,J))
    piv=signed_contract(packets);weights=[w for w,j,a in piv];r=len(weights);c=n-r
    rows=[packet_residue(pack,piv) for pack in packets]
    parities=[sum(1<<i for i in {j%m for j in a}) for w,j,a in piv]
    # Every basis row stays in one sector, so no duplicate mod-m coordinates.
    def length(k):
        if k==0:return 0
        low=sum(1<<i for i,w in enumerate(weights) if w<k)
        eq=sum(1<<i for i,w in enumerate(weights) if w==k)
        rho,ker=masked_kernel(rows,low)
        corr=xor_rank([parities[i] for i in bits(low)]+[parity_of(x&eq,parities) for x in ker])
        return k*c+sum(min(k,w) for w in weights)+low.bit_count()-rho-corr
    candidates=sorted({v for w in weights for v in (w-1,w,w+1) if v>0})
    pos=[]
    for v in candidates:
        mult=2*length(v)-length(v-1)-length(v+1)
        assert mult>=0,(v,mult,weights)
        pos.extend([v]*mult)
    assert len(pos)<=r
    out=[0]*(r-len(pos))+pos+[None]*c
    # Independent rational rank from all joint orbits.
    d=DSU(n)
    for g,depth in channels:
        for i,j in enumerate(g):d.union(i,j)
    assert len(set(d.labels()))==c
    if details:
        return out,{"rank":r,"free":c,"split_weights":dict(Counter(weights)),
                    "residue_rank":xor_rank(rows),"positive_exponents":dict(Counter(pos)),
                    "length_evaluations":len(candidates)*3}
    return out

def SL25():
    G=[g for g in product(range(5),repeat=4) if (g[0]*g[3]-g[1]*g[2])%5==1]
    ix={g:i for i,g in enumerate(G)}
    def mul(x,y):
        a,b,c,d=x;e,f,g,h=y
        return ((a*e+b*g)%5,(a*f+b*h)%5,(c*e+d*g)%5,(c*f+d*h)%5)
    I=ix[(1,0,0,1)];z=ix[(4,0,0,4)]
    P=[tuple(ix[mul(g,h)] for h in G) for g in G]
    O=[ord_perm(x) for x in P]
    assert Counter(O)=={1:1,2:1,3:20,4:30,5:24,6:20,10:24}
    assert all(compose(P[i],P[i])==P[z] for i in range(120) if O[i]==4)
    return G,P,O,P[z],I

def golden_icosians():
    """Independent exact 600-cell quaternion action in Z[phi]/2 coordinates."""
    zero=(0,0)
    def neg(x):return (-x[0],-x[1])
    def mul(x,y):
        a,b=x;c,d=y
        return (a*c+b*d,a*d+b*c+b*d)
    def add(*terms):return tuple(sum(t[k] for t in terms) for k in (0,1))
    def qmul(x,y):
        a,b,c,d=x;e,f,g,h=y
        R=(add(mul(a,e),neg(mul(b,f)),neg(mul(c,g)),neg(mul(d,h))),
           add(mul(a,f),mul(b,e),mul(c,h),neg(mul(d,g))),
           add(mul(a,g),neg(mul(b,h)),mul(c,e),mul(d,f)),
           add(mul(a,h),mul(b,g),neg(mul(c,f)),mul(d,e)))
        assert all(a%2==b%2==0 for a,b in R)
        return tuple((a//2,b//2) for a,b in R)
    Q=set()
    for i in range(4):
        for s in (-2,2):Q.add(tuple((s,0) if j==i else zero for j in range(4)))
    Q.update(tuple((s,0) for s in signs) for signs in product((-1,1),repeat=4))
    for perm in permutations(range(4)):
        if sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))%2:continue
        for s,t,u in product((-1,1),repeat=3):
            row=(zero,(s,0),(0,t),(-u,u))
            Q.add(tuple(row[i] for i in perm))
    Q=sorted(Q);assert len(Q)==120
    ix={q:i for i,q in enumerate(Q)}
    P=[tuple(ix[qmul(x,y)] for y in Q) for x in Q]
    O=[ord_perm(a) for a in P]
    assert Counter(O)=={1:1,2:1,3:20,4:30,5:24,6:20,10:24}
    z=ix[((-2,0),zero,zero,zero)]
    J=P[z]
    assert all(J[i]==ix[tuple(neg(t) for t in q)] for i,q in enumerate(Q))
    assert all(compose(P[i],P[i])==J for i in range(120) if O[i]==4)
    return P,O,J

def check(channels,J):
    pred=predict(channels,J)
    K=max((x for x in pred if x is not None),default=0)+2
    direct=local_smith(stack(channels),2,K)
    assert direct==pred,(pred,direct)
    return pred

def random_action(m,rng):
    # Build a random signed permutation commuting with the paired involution
    # with square J by pairing the m pair indices and opposite signs.
    assert m%2==0
    inds=list(range(m));rng.shuffle(inds);p=[None]*(2*m)
    for i,j in zip(inds[::2],inds[1::2]):
        flip=rng.randrange(2)
        p[i]=j+flip*m;p[i+m]=j+(1-flip)*m
        p[j]=i+(1-flip)*m;p[j+m]=i+flip*m
    return tuple(p)

def random_odd(m,rng):
    # Conjugate odd unsigned permutation by an arbitrary choice of signs.
    while True:
        a=list(range(m));rng.shuffle(a)
        if ord_perm(tuple(a))%2:break
    flips=[rng.randrange(2) for i in range(m)]
    return tuple(a[i%m]+((i//m)^flips[i%m]^flips[a[i%m]])*m for i in range(2*m))

def run(sympy):
    rng=random.Random(410121);counts=Counter();G,P,O,J,I=SL25()
    U=[i for i,o in enumerate(O) if o==4];V=[i for i,o in enumerate(O) if o in (3,5,6,10)]
    # Exhaustive all 30 order-four elements, depths 1..12 on all 120 states.
    for i in U:
        for r in range(1,13):
            check([(P[i],r)],J);counts["native_order4_single_channel_depths"]+=1
    # Every unordered pair of order-four subgroup representatives (u, u^-1).
    classes=[]
    for i in U:
        if not any(P[i]==perm_inv(P[j]) for j in classes):classes.append(i)
    assert len(classes)==15
    for i,j in combinations(classes,2):
        check([(P[i],rng.randint(1,14)),(P[j],rng.randint(1,14))],J)
        counts["native_order4_subgroup_pairs"]+=1
    # Mix odd, dyadic and composite-order channels on the native carrier.
    for _ in range(75):
        ch=[(P[rng.choice(U)],rng.randint(1,22)),
            (P[rng.choice(V)],rng.randint(1,22)),
            (J,rng.randint(1,22))]
        if rng.randrange(2):ch.append((P[rng.randrange(120)],rng.randint(1,22)))
        check(ch,J);counts["native_mixed_channel_stacks"]+=1
    for _ in range(180):
        m=rng.choice((2,4,6,8,10));j=tuple((i+m)%(2*m) for i in range(2*m))
        ch=[(random_action(m,rng),rng.randint(1,30)) for i in range(rng.randint(1,4))]
        if rng.randrange(2):ch.append((random_odd(m,rng),rng.randint(1,30)))
        if rng.randrange(2):ch.append((j,rng.randint(1,30)))
        check(ch,j);counts["general_signed_action_stacks"]+=1
        if sympy and counts["general_signed_action_stacks"]<=90:
            direct=integer_smith(stack(ch))
            exps=[None if d==0 else (d&-d).bit_length()-1 for d in direct]
            assert exps==predict(ch,j)
            counts["independent_integer_smith_checks"]+=1
    # Check full integral SNF by combining M041 (p=2) and M040 (p=3,5).
    # Smaller native coset actions: quotient by an odd cyclic subgroup.
    for ordH in (3,5):
        h=next(i for i,o in enumerate(O) if o==ordH)
        H=[perm_power(P[h],i)[I] for i in range(ordH)]
        lab={};reps=[]
        for i in range(120):
            if i in lab:continue
            k=len(reps);reps.append(i)
            for j in H:lab[P[i][j]]=k
        A=[tuple(lab[p[i]] for i in reps) for p in P];j=A[O.index(2)]
        for _ in range(8):
            ch=[(A[rng.choice(U)],rng.randint(1,7)),(A[rng.choice(V)],rng.randint(1,7))]
            e2=check(ch,j);counts["native_coset_stack_dyadic_checks"]+=1
            if sympy:
                e3=forecast(ch,3);e5=forecast(ch,5)
                out=[0 if a is None else 2**a*3**b*5**c for a,b,c in zip(e2,e3,e5)]
                assert integer_smith(stack(ch))==out
                counts["independent_full_integral_coset_checks"]+=1
    # Exercise the original golden-coordinate quaternion carrier independently
    # of the SL(2,5) labels used for the preceding exhaustive action checks.
    gp,go,gj=golden_icosians()
    grng=random.Random(410909)
    gu=[i for i,o in enumerate(go) if o==4]
    gv=[i for i,o in enumerate(go) if o in (3,5,6,10)]
    for i in gu:
        ch=[(gp[i],grng.randint(2,20)),
            (gp[grng.choice(gu)],grng.randint(2,20)),
            (gp[grng.choice(gv)],grng.randint(2,20))]
        check(ch,gj);counts["golden_quaternion_120_state_stacks"]+=1
    # Select native noncommuting order-four generators with joint orbit 120
    # if possible (two such elements may generate a proper subgroup).
    x=U[0];y=next(i for i in U if compose(P[x],P[i])!=compose(P[i],P[x]))
    z=next(i for i in V if predict([(P[x],1),(P[y],1),(P[i],1)],J).count(None)==1)
    examples={}
    for ds in ((7,12,5),(10**9+1,10**9+2,10**9+3)):
        ch=[(P[x],ds[0]),(P[y],ds[1]),(P[z],ds[2])]
        e,detail=predict(ch,J,True)
        if max(ds)<100:assert e==check(ch,J);counts["reported_native_example_direct_checks"]+=1
        examples[str(ds)]={"elements":[G[i] for i in (x,y,z)],"orders":[O[i] for i in (x,y,z)],
                           "depths":ds,"detail":detail,"histogram":{str(k):v for k,v in Counter(e).items()},
                           "direct_checked":max(ds)<100}
    return {"counts":dict(counts),"element_order_census":dict(Counter(O)),"examples":examples,
            "scope":"Exact finite comparisons; billion-depth example is a theorem-based prediction, not a direct power expansion."}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sympy",action="store_true")
    print(json.dumps(run(p.parse_args().sympy),indent=2,sort_keys=True))
