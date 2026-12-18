#!/usr/bin/env python3
"""M046: independently programmable two-prime native gate; third-prime pilot."""
from collections import Counter
from itertools import product
from math import gcd,lcm
import json,random
import numpy as np
import sympy as sp
from m040_audit import local_smith
from m041_audit import SL25,golden_icosians
from m042_audit import rank_mod,golden_label_isomorphism
from m043_audit import mat
from m045_audit import word,period,coordinates,transfer,pivots,blocks,solve,schur,dtype_for

PSET=(13,29)
BASE={(0,0):2,(1,0):1,(0,1):65,(1,1):20}
DIMS={(0,0):(0,0),(1,0):(6,0),(0,1):(0,4),(1,1):(4,6)}
COMMON=list(range(74,80))

def pfree(d,ps):
    for p in ps:
        while d%p==0:d//=p
    return d

def crt(res):
    a,m=0,1
    for b,n in res:
        assert gcd(m,n)==1
        a=a+m*((b-a)*pow(m,-1,n)%n);m*=n
    return a,m

def symmetry(P,abc,co,r,p,L):
    T=transfer(P,abc,r,p,co);rs,cs=pivots(T,p)
    rr=[j for j in range(80) if j not in rs];cc=[j for j in range(80) if j not in cs]
    d=len(cc);assert d>0 and len(rr)==d
    cert={"rs":rs,"cs":cs,"rr":rr,"cc":cc}
    A,B,C,D=blocks(T,cert)
    K=np.zeros((80,d),dtype=np.int64);K[cc,:]=np.eye(d,dtype=np.int64);K[cs,:]=-solve(A,B,p)%p
    Q=np.zeros((d,80),dtype=np.int64);Q[:,rr]=np.eye(d,dtype=np.int64);Q[:,rs]=-solve(A.T,C.T,p).T%p
    assert np.all(T@K%p==0) and np.all(Q@T%p==0)
    ins,outs=co["ins"],co["outs"];I0=np.eye(120,dtype=np.int64)
    Bout=I0[:,outs]-I0[:,[co["rootc"][j] for j in outs]]
    equations=[];actions=[]
    for h in abc:
        right=tuple(P[i][h] for i in range(120));R=mat(right)
        dom=(R[ins,:]-R[[co["roota"][i] for i in ins],:])[:,ins]
        cod=(R@Bout)[outs,:]
        hk=(dom@K)[cc,:]%p;hc=(Q@cod)[:,rr]%p
        assert np.array_equal(dom@K%p,K@hk%p)
        assert np.array_equal(Q@cod%p,hc@Q%p)
        assert np.array_equal(cod@T%p,T@dom%p)
        E=[]
        for i in range(d*d):
            V=np.zeros((d,d),dtype=np.int64);V.flat[i]=1
            E.append((V@hk-hc@V).reshape(-1)%p)
        equations.extend(np.array(E).T.tolist());actions.append((hk,hc))
    hom_rank=rank_mod(equations,p);assert hom_rank==d*d-1
    S0=schur(transfer(P,abc,r,p*p,co),cert,p*p);S1=schur(transfer(P,abc,r+L,p*p,co),cert,p*p)
    assert np.all(S0%p==0) and np.all(S1%p==0)
    derivative=(S1//p-S0//p)%p
    assert rank_mod(derivative,p)==d
    for hk,hc in actions:assert np.all((derivative@hk-hc@derivative)%p==0)
    assert rank_mod(K[COMMON,:],p)==d
    return cert,derivative,{"p":p,"base":r,"defect":d,"hom_equation_rank":hom_rank,
          "derivative":derivative.tolist(),"base_obstruction":(S0//p).tolist(),
          "free_columns":cc,"pivot_rows":rs,"pivot_columns":cs,
          "right_kernel_actions":[x.tolist() for x,y in actions],
          "right_cokernel_actions":[y.tolist() for x,y in actions]}

def lift_digits(P,abc,co,r0,p,L,cert,J,levels):
    r=r0;digits=[]
    for k in range(1,levels+1):
        m=p**(k+1)
        E=schur(transfer(P,abc,r,m,co),cert,m);assert np.all(E%p**k==0)
        beta=E//p**k
        ts=[t for t in range(p) if np.all((beta+t*J)%p==0)]
        assert len(ts)==1;t=ts[0];digits.append(t)
        stop=0 if t else 1
        exact=r+L*p**(k-1)*stop
        R=schur(transfer(P,abc,exact,m,co),cert,m)
        assert np.all(R%p**k==0) and rank_mod(R//p**k,p)==len(cert["cc"])
        r+=L*p**(k-1)*t
        assert np.all(schur(transfer(P,abc,r,m,co),cert,m)==0)
    assert digits[0]!=0
    return digits

def residue(p,e,digits):
    if not e:return (0,p)
    s=sum(d*p**i for i,d in enumerate(digits[:e-1]))
    s+=(0 if digits[e-1] else 1)*p**(e-1)
    return s,p**e

def direct_check(P,abc,r,p,e,d):
    if not e:
        assert d==0 and rank_mod(word(P,abc,r,p),p)==80
    else:
        assert local_smith(word(P,abc,r,p**(e+1)).tolist(),p,e+1)==[0]*(80-d)+[e]*d+[None]*40

def guard_prefix(P,abc,r0,L,ps,profiles,guards,periods):
    tests=[]
    for q in guards:
        rem=periods[q]//gcd(periods[q],L)
        sub=[p for p in ps if rem%p==0]
        assert rem==int(sp.prod(sub))
        for vals in product(*[(0,profiles[p][0]) if p in profiles else (0,) for p in sub]):
            s,_=crt(list(zip(vals,sub)))
            assert rank_mod(word(P,abc,r0+L*s,q),q)==80
            tests.append({"guard":q,"residual_period":rem,"s_residues":dict(zip(sub,vals))})
    return tests

def recover(P,abc,co,r,q,p,x,use_extra):
    M=word(P,abc,r,q);y=M@x%q;ins,outs=co["ins"],co["outs"]
    T=M[np.ix_(outs,ins)]
    if use_extra:
        E=np.eye(80,dtype=dtype_for(q))[COMMON,:]
        A=np.concatenate((T,E))
        anchor=np.array([(x[ins[j]]-x[co["roota"][ins[j]]])%q for j in COMMON],dtype=dtype_for(q))
        rhs=np.concatenate((y[outs],anchor))
        rs,cs=pivots(A,p);assert len(rs)==len(cs)==80
        A=A[rs,:];rhs=rhs[rs]
    else:A=T;rhs=y[outs]
    sol=solve(A,rhs[:,None],q)[:,0]
    ans=np.array([x[co["roota"][i]] for i in range(120)],dtype=dtype_for(q))
    ans[ins]=(ans[ins]+sol)%q
    assert np.array_equal(ans,x)
    return M,y,ans

def ambiguity(P,abc,co,r,p,e,k,cert,rng):
    q=p**k;T=transfer(P,abc,r,q,co);A,B,C,D=blocks(T,cert);d=len(cert["cc"])
    V=np.zeros((80,d),dtype=dtype_for(q));V[cert["cc"],:]=np.eye(d,dtype=dtype_for(q));V[cert["cs"],:]=-solve(A,B,q)%q
    alpha=np.array([rng.randrange(p**min(e,k)) for _ in range(d)],dtype=dtype_for(q))
    if not np.any(alpha):alpha[0]=1
    delta=np.zeros(120,dtype=dtype_for(q));delta[co["ins"]]=p**max(0,k-e)*(V@alpha)%q
    assert np.all(word(P,abc,r,q)@delta%q==0)
    assert np.any(delta)
    return delta

def run():
    rng=random.Random(460121);counts=Counter()
    G,P,O,J,I=SL25();abc=(77,97,116);co=coordinates(P,abc)
    primes=[int(q) for q in sp.primerange(7,80)]
    periods={p:period(p) for p in primes};counts["exact_period_certificates"]+=len(primes)
    guards=[q for q in primes if q not in PSET]
    L=lcm(*(periods[p] for p in PSET),*(pfree(periods[q],PSET) for q in guards))
    assert L==182867509440 and gcd(L,13*29)==1
    assert all(L*13*29%periods[q]==0 for q in guards)
    data={};profiles={};certs={}
    for st,r in BASE.items():
        dims=DIMS[st];profiles[st]={};certs[st]={};dd={}
        for p,d in zip(PSET,dims):
            assert rank_mod(word(P,abc,r,p),p)==80-d
            counts["base_target_rank_checks"]+=1
            if d:
                cert,J,rec=symmetry(P,abc,co,r,p,L);assert rec["defect"]==d
                counts["symmetry_derivative_and_common_anchor_certificates"]+=1
                digits=lift_digits(P,abc,co,r,p,L,cert,J,12)
                counts["exact_p_adic_lift_steps"]+=12
                profiles[st][p]=digits;certs[st][p]=cert;rec["digits"]=digits;dd[str(p)]=rec
        gp=guard_prefix(P,abc,r,L,PSET,profiles[st],guards,periods)
        counts["guard_prefix_rank_certificates"]+=len(gp)
        data[str(st)]={"base":r,"defects":dims,"active_certificates":dd,"guard_prefix_tests":gp}
    examples=[]
    # Full independent exponent grid, plus high and unequal exponent cases.
    for e13,e29 in list(product(range(5),repeat=2))+[(12,12),(12,1),(1,12),(0,12),(12,0),(6,10),(10,6)]:
        st=(int(e13>0),int(e29>0));r0=BASE[st];es=(e13,e29)
        s,mod=crt([residue(p,e,profiles[st].get(p,[])) for p,e in zip(PSET,es)])
        r=r0+L*s
        for p,e,d in zip(PSET,es,DIMS[st]):
            direct_check(P,abc,r,p,e,d);counts["independent_target_direct_smith_or_rank_checks"]+=1
        for q in guards:
            assert rank_mod(word(P,abc,r,q),q)==80
            counts["scheduled_guard_direct_rank_checks"]+=1
        examples.append({"valuations":es,"base":r0,"depth":r,"selector_residue":s,"selector_modulus":mod})
    # Known composite register, both independent ambiguity components.
    ex=next(a for a in examples if a["valuations"]==(2,3));r=ex["depth"]
    ps=(13,29,11);ks=(4,5,2);mods=[p**k for p,k in zip(ps,ks)];m=int(sp.prod(mods))
    for _ in range(6):
        state=[rng.randrange(m) for i in range(120)];locals_=[];deltas=[]
        for p,k,q,e in zip(ps,ks,mods,(2,3,0)):
            x=np.array([v%q for v in state],dtype=dtype_for(q))
            M,y,ans=recover(P,abc,co,r,q,p,x,bool(e));locals_.append(ans)
            counts["composite_component_coordinate_recoveries"]+=1
            if e:
                d=ambiguity(P,abc,co,r,p,e,k,certs[(1,1)][p],rng)
                assert np.array_equal(M@((x+d)%q)%q,y)
                counts["independent_native_ambiguity_injections"]+=1
            else:d=np.zeros(120,dtype=dtype_for(q))
            deltas.append(d)
        recovered=[crt([(int(v[i]),q) for v,q in zip(locals_,mods)])[0] for i in range(120)]
        assert recovered==state
        delta=[crt([(int(v[i]),q) for v,q in zip(deltas,mods)])[0] for i in range(120)]
        assert any(delta) and all(delta[j]==0 for j in co["roots"])
        for q in mods:
            assert np.all(word(P,abc,r,q)@np.array([v%q for v in delta],dtype=dtype_for(q))%q==0)
        counts["composite_full_roundtrips_and_kernel_writes"]+=1
    # Golden quaternion action: transported common anchors, exact large-depth checks.
    Q,QO,QJ=golden_icosians();f=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1));gold=tuple(f[i] for i in abc)
    cg={k:[f[i] for i in co[k]] for k in ("roots","ins","outs")}
    cg["roota"]={f[i]:f[j] for i,j in co["roota"].items()}
    cg["rootc"]={f[i]:f[j] for i,j in co["rootc"].items()}
    for e13,e29 in [(0,0),(12,0),(0,12),(12,12),(2,3)]:
        ex0=next(a for a in examples if a["valuations"]==(e13,e29));depth=ex0["depth"]
        st=(int(e13>0),int(e29>0))
        for p,e,d in zip(PSET,(e13,e29),DIMS[st]):
            direct_check(Q,gold,depth,p,e,d);counts["golden_direct_smith_or_rank_checks"]+=1
    for p,k in zip(ps,ks):
        q=p**k
        for _ in range(3):
            x=np.array([rng.randrange(q) for i in range(120)],dtype=dtype_for(q))
            recover(Q,gold,cg,r,q,p,x,p!=11);counts["golden_coordinate_recoveries"]+=1
    # Third-prime pilot: 11 only, other primes through 79 guarded.
    pilot_ps=(11,13,29);pilot_r0=66;pilot_guards=[q for q in primes if q!=11]
    Lp=lcm(*(periods[p] for p in pilot_ps),*(pfree(periods[q],pilot_ps) for q in pilot_guards if q not in pilot_ps))
    assert Lp==16624319040 and gcd(Lp,11*13*29)==1
    pc,J,prec=symmetry(P,abc,co,pilot_r0,11,Lp);assert prec["defect"]==4
    counts["symmetry_derivative_and_common_anchor_certificates"]+=1
    pd=lift_digits(P,abc,co,pilot_r0,11,Lp,pc,J,12)
    counts["exact_p_adic_lift_steps"]+=12
    pg=guard_prefix(P,abc,pilot_r0,Lp,pilot_ps,{11:pd},[q for q in pilot_guards if q not in pilot_ps],periods)
    counts["guard_prefix_rank_certificates"]+=len(pg)
    assert all(rank_mod(word(P,abc,pilot_r0,q),q)==80 for q in (13,29))
    pe=[]
    for e in (1,2,3,6,12):
        s,_=crt([residue(11,e,pd),(0,13),(0,29)]);r=pilot_r0+Lp*s
        direct_check(P,abc,r,11,e,4);counts["pilot_direct_local_smith_checks"]+=1
        for q in pilot_guards:
            assert rank_mod(word(P,abc,r,q),q)==80;counts["pilot_direct_guard_ranks"]+=1
        pe.append({"e":e,"depth":r})
    prec["digits"]=pd
    return {"counts":dict(counts),"word":{"orders":[3,10,3],"SL25_elements":[G[i] for i in abc],"golden_indices":gold},
       "periods":periods,"target_primes":PSET,"guard_primes":guards,"step":L,"modes":data,
       "examples":examples,"common_anchor_indices":COMMON,"common_additional_state_nodes":[co["ins"][i] for i in COMMON],
       "golden_common_additional_state_nodes":[cg["ins"][i] for i in COMMON],
       "composite_test":{"modulus":m,"components":mods,"valuations":[2,3],"depth":ex["depth"]},
       "pilot":{"p":11,"base":pilot_r0,"step":Lp,"guards":pilot_guards,"certificate":prec,
       "guard_prefix_tests":pg,"examples":pe},
       "scope":"All nonnegative 13/29 exponent pairs in four certified phases; 17 finite guards; 11 single-active pilot only."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
