#!/usr/bin/env python3
"""M044: exact selective-depth scheduler and native coordinate recovery.
Requires NumPy/SymPy and the published M040--M043 auditors.
"""
from collections import Counter
from math import gcd,lcm
import json,random
import numpy as np
import sympy as sp
from m040_audit import perm_power, local_smith
from m041_audit import SL25,golden_icosians
from m042_audit import cycles,golden_label_isomorphism
from m043_audit import native_action5,transfer,mat,word_mod,fibpair,factors,vp

def period_profile(p):
    """Exact order of Fibonacci matrix, and bad residues for either branch."""
    a,b=0,1;bad=[];zbad=[];hbad=[];r=None;n=0
    while True:
        if n%2==0:z=a*(2*a+b);h=7+3*(3*a-b)**2
        else:z=(2*b-a)*b;h=7+15*(b-a)**2
        if z%p==0:zbad.append(n)
        if h%p==0:hbad.append(n)
        if z*h%p==0:bad.append(n)
        a,b=b,(a+b)%p;n+=1
        if a==0 and r is None:r=n
        if (a,b)==(0,1):break
    assert n%2==0
    return {"p":p,"period":n,"rank":r,"bad":bad,"zbad":zbad,"hbad":hbad}

def forced(prof_p,prof_q):
    d=gcd(prof_p["period"],prof_q["period"])
    target={x%d for x in prof_p["bad"]}
    bad=set(prof_q["bad"])
    good={x%d for x in range(prof_q["period"]) if x not in bad}
    return target.isdisjoint(good)

def crt_pair(a,m,b,n):
    d=gcd(m,n)
    if (b-a)%d:return None
    k=n//d
    t=0 if k==1 else (b-a)//d*pow(m//d,-1,k)%k
    return (a+m*t)%lcm(m,n),lcm(m,n)

def schedule_classes(constraints):
    """Finite exact CRT residue intersection; can grow exponentially."""
    R={0};m=1
    for n,res in constraints:
        new=set()
        for a in R:
            for b in res:
                c=crt_pair(a,m,b,n)
                if c is not None:new.add(c[0])
        m=lcm(m,n);R=new
        if not R:break
    return m,R

def target_step(p,e,fixed=False):
    r=period_profile(p)["rank"];a=vp(fibpair(r)[0],p)
    if e<a:return None
    return lcm(10 if fixed else 2,r*p**(e-a)),a

def schedule(p,e,guards,fixed=False,limit=100000):
    x=target_step(p,e,fixed)
    if x is None:return None
    step,a=x
    profiles=[period_profile(q) for q in guards]
    if any(step%f["rank"]==0 for f in profiles):return None
    for s in range(1,limit+1):
        if s%p and all((step*s)%f["period"] not in f["bad"] for f in profiles):
            n=step*s;z,h=factors(n,p**(e+1))
            assert z and vp(z,p)==e and h%p
            return n,s,step
    return None # bounded search, not a proof of impossibility

def certificate(P,abc):
    a,b,c=abc;X,Y,_,_=transfer(*(P[i] for i in abc))
    cs=cycles(P[a]);roots=[cy[0] for cy in cs]
    nonroots=[i for cy in cs for i in cy[1:]]
    root_of={i:cy[0] for cy in cs for i in cy}
    out=[i for cy in cycles(P[c]) for i in cy[1:]]
    U=sp.Matrix((mat(P[a])-np.eye(120,dtype=np.int64))[np.ix_(nonroots,nonroots)].tolist())
    assert abs(int(U.det()))==1
    YU=Y*U
    piv=YU.rref()[1]
    free=[j for j in range(80) if j not in piv]
    rows=list(YU.T.rref()[1])
    C=YU[rows,:].col_join(sp.eye(80)[free,:])
    det=abs(int(C.det(method='domain-ge')))
    assert det==3**10*5**65
    V=C.inv()[:,76:]
    assert YU*V==sp.zeros(80,4) and V[free,:]==sp.eye(4)
    assert all(v in (-1,0,1) for v in V)
    return {"roots":roots,"nonroots":nonroots,"root_of":root_of,"out":out,
            "rows":rows,"free":free,"nodes":[nonroots[j] for j in free],
            "V":np.array(V.tolist(),dtype=np.int64),"det":det}

def solve_unit(A,b,q):
    A=np.column_stack((A,b)).astype(np.int64)%q;n=len(A)
    assert A.shape==(n,n+1) and q<2**30
    for i in range(n):
        j=next(j for j in range(i,n) if gcd(int(A[j,i]),q)==1)
        A[[i,j]]=A[[j,i]]
        A[i,i:]=A[i,i:]*pow(int(A[i,i]),-1,q)%q
        a=A[:,i].copy();a[i]=0
        A[:,i:]=(A[:,i:]-a[:,None]*A[i,i:])%q
    assert np.array_equal(A[:,:-1],np.eye(n,dtype=np.int64))
    return A[:,-1]

def recover(P,abc,cert,n,p,k,x):
    q=p**k;a,b,c=abc;assert q<2**30
    M=word_mod(P,*abc,n,q)
    y=M@x%q
    reg=M[np.array(perm_power(P[b],n%5))]
    A=reg[np.ix_(cert["out"],cert["nonroots"])]
    target=fibpair(n,p)[0]==0 and n%2==0
    z,h=factors(n,p)
    if target:
        assert z==0 and h!=0
        E=np.eye(80,dtype=np.int64)[cert["free"],:]
        A=np.concatenate((A[cert["rows"]],E))
        d=np.array([int(x[j]-x[cert["root_of"][j]])%q for j in cert["nodes"]])
        rhs=np.concatenate((y[np.array(perm_power(P[b],n%5))][np.array(cert["out"])][cert["rows"]],d))
    else:
        assert z*h%p!=0
        rhs=y[np.array(perm_power(P[b],n%5))][np.array(cert["out"])]
    sol=solve_unit(A,rhs,q)
    ans=np.array([x[cert["root_of"][i]] for i in range(120)],dtype=np.int64)
    ans[cert["nonroots"]]=(ans[cert["nonroots"]]+sol)%q
    assert np.array_equal(ans,x)
    return M,y,ans

def run():
    counts=Counter();rng=random.Random(440121)
    primes=[int(p) for p in sp.primerange(7,200)]
    PF={p:period_profile(p) for p in primes}
    edges=[]
    for p in primes:
        f=PF[p];T=f["period"]
        # Independent exact modular Fibonacci check of every residue.
        for n in range(T):
            z,h=factors(n or T,p)
            assert (n in f["bad"])==(z*h%p==0)
            counts["period_residue_checks"]+=1
        for q in primes:
            if q==p:continue
            ff=PF[q];isforced=forced(f,ff)
            # Independent generalized CRT on the good/bad residue sets.
            _,R=schedule_classes([(T,f["bad"]),(ff["period"],set(range(ff["period"]))-set(ff["bad"]))])
            assert isforced==(not R)
            counts["directional_pair_crt_checks"]+=1
            if isforced:edges.append([p,q])
    assert [13,29] in edges and [17,19] in edges and [29,13] not in edges
    assert all(n%5!=0 or factors(n or 10,11)[0]%11==0 for n in range(10))
    guards=[p for p in primes if p<80 and p not in (13,29)]
    n,s,step=schedule(13,3,guards);assert (n,s,step)==(4732,2,2366)
    assert schedule(13,3,[29]) is None
    assert schedule(13,3,[11],fixed=True) is None
    n2,s2,step2=schedule(13,1,guards);assert n2==322
    n3,s3,step3=schedule(7,1,[p for p in primes if p<80 and p!=7]);assert n3==472
    counts["selective_schedule_examples"]+=3
    G,P,O,J,I=SL25();act,hgens,H,abc=native_action5(P,O,I);cert=certificate(P,abc)
    counts["exact_anchor_certificate_checks"]+=1
    Q,QO,QJ=golden_icosians();iso=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1))
    gold=[iso[i] for i in abc]
    # All primes up to 1499: same four coordinate anchors at a target depth.
    for p in sp.primerange(7,1500):
        p=int(p);d=lcm(2,period_profile(p)["rank"])
        q=p
        M=word_mod(P,*abc,d,q);reg=M[np.array(perm_power(P[abc[1]],d%5))]
        A=reg[np.ix_(cert["out"],cert["nonroots"])]
        B=np.concatenate((A[cert["rows"]],np.eye(80,dtype=np.int64)[cert["free"]]))
        solve_unit(B,np.zeros(80,dtype=np.int64),q)
        counts["universal_coordinate_anchor_prime_checks"]+=1
    # Direct recoveries and explicit four-dimensional ambiguity writes.
    for p,e,d in [(13,3,n),(13,1,n2),(7,1,n3),(11,2,110),(31,2,930),(29,1,14)]:
        v=vp(factors(d)[0],p);assert v>=e
        for k in (1,e+1,e+2):
            q=p**k
            for _ in range(3):
                x=np.array([rng.randrange(q) for i in range(120)],dtype=np.int64)
                M,y,_=recover(P,abc,cert,d,p,k,x)
                counts["targeted_direct_coordinate_recoveries"]+=1
                alpha=np.array([rng.randrange(p**min(k,v)) for _ in range(4)],dtype=np.int64)
                delta=np.zeros(120,dtype=np.int64)
                delta[cert["nonroots"]]=(p**max(0,k-v)*(cert["V"]@alpha))%q
                assert np.array_equal(M@((x+delta)%q)%q,y)
                assert np.array_equal(delta[cert["nodes"]],p**max(0,k-v)*alpha)
                counts["explicit_native_ambiguity_writes"]+=1
    # Exact p^k word Smith checks for the schedule, including its forced companion.
    for p in [13,29]+guards:
        z,h=factors(n,p**5)
        assert z and h
        vz,vh=vp(z,p),vp(h,p);K=max(vz,vh)+1
        pred=sorted([0]*72+[vz]*4+[vh]*4)+[None]*40
        assert local_smith(word_mod(P,*abc,n,p**K).tolist(),p,K)==pred
        counts["schedule_direct_local_smith_checks"]+=1
    # Composite register: recover a known input through target and clean guards.
    moduli=[13**5,7**2,11**2,17**2];ps=[13,7,11,17];ks=[5,2,2,2]
    mod=lcm(*moduli)
    for _ in range(6):
        state=[rng.randrange(mod) for _ in range(120)];locals_=[]
        for p,k,q in zip(ps,ks,moduli):
            x=np.array([v%q for v in state],dtype=np.int64)
            _,_,ans=recover(P,abc,cert,n,p,k,x);locals_.append(ans)
            counts["composite_component_coordinate_recoveries"]+=1
        joined=[]
        for i in range(120):
            a,m=0,1
            for q,vec in zip(moduli,locals_):a,m=crt_pair(a,m,int(vec[i]),q)
            joined.append(a)
        assert joined==state
        counts["composite_crt_roundtrips"]+=1
    # Transport input/output coordinates into exact golden quaternion labels.
    cg=dict(cert)
    for key in ("roots","nonroots","out","nodes"):cg[key]=[iso[i] for i in cert[key]]
    cg["root_of"]={iso[i]:iso[j] for i,j in cert["root_of"].items()}
    for p,k in [(13,4),(29,2),(7,2),(11,2)]:
        q=p**k
        for _ in range(3):
            x=np.array([rng.randrange(q) for i in range(120)],dtype=np.int64)
            recover(Q,gold,cg,n,p,k,x);counts["golden_coordinate_recoveries"]+=1
    return {"counts":dict(counts),"profile_primes":primes,"directional_forced_edges":edges,
            "example_profiles":{str(p):PF[p] for p in (7,11,13,17,19,29)},
            "schedule":{"target":13,"valuation":3,"n":n,"middle_depth":2*n,
                        "protected":guards,"forced_companion":29,
                        "other_examples":{"13^1":n2,"7^1":n3},
                        "composite_modulus":mod,"local_moduli":moduli},
            "anchor_certificate":{"det_factorization":{"3":10,"5":65},"roots":cert["roots"],
                "additional_nodes":cert["nodes"],"golden_additional_nodes":cg["nodes"],
                "selected_output_row_indices":cert["rows"],"nonroot_order":cert["nonroots"],
                "signed_null_basis":cert["V"].tolist()},
            "scope":"Finite guards, exact schedule criteria; uniform anchors on even Fibonacci branch. No all-prime isolation or factorization/runtime claim."}
if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
