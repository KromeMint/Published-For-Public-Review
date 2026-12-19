#!/usr/bin/env python3
"""M047: three-prime exact rank/valence control by two native endpoints."""
import json,random
from collections import Counter
from itertools import product
from math import gcd,lcm
import numpy as np
import sympy as sp
from m041_audit import SL25,golden_icosians
from m042_audit import rank_mod,golden_label_isomorphism
from m045_audit import word,period,coordinates,transfer,pivots,schur,dtype_for
from m046_audit import (pfree,crt,symmetry,lift_digits,residue,guard_prefix,
                        direct_check,recover,ambiguity,COMMON)
PS=(11,13,29)
A,B=77,97
# Mode -> final comparator, base, target defects, first lifting digits.
MODES={
 (0,0,0):(107,1,(0,0,0),{}),
 (0,0,1):(116,65,(0,0,4),{29:14}),
 (0,1,0):(107,72,(0,4,0),{13:2}),
 (0,1,1):(116,20,(0,4,6),{13:11,29:10}),
 (1,0,0):(107,37,(4,0,0),{11:6}),
 (1,0,1):(107,410,(4,0,4),{11:3,29:26}),
 (1,1,0):(107,99,(4,4,0),{11:1,13:8}),
 (1,1,1):(107,10,(4,6,4),{11:10,13:9,29:11}),
}

def obstructions(P,periods,counts):
    # Exact first-level obstruction for endpoint 116.
    abc=(A,B,116);co=coordinates(P,abc)
    defects={}
    for p in PS:
        d=periods[p]
        defects[p]=[80-rank_mod(transfer(P,abc,r,p,co),p) for r in range(1,d+1)]
        counts["old_word_period_rank_checks"]+=d
    C=Counter()
    for r in range(1,lcm(*(periods[p] for p in PS))+1):
        st=tuple(int(defects[p][(r-1)%periods[p]]>0) for p in PS)
        C[st]+=1
    assert C[(1,1,0)]==0
    assert dict(C)=={(0,0,0):832,(0,0,1):88,(0,1,0):188,(0,1,1):68,
                     (1,0,0):336,(1,0,1):92,(1,1,1):76}
    # Endpoint 107: obstruction at the second 29-adic layer.
    # 11-clear and all nonunit factors at 29 divisible by 29^2 implies 59-active.
    abc=(A,B,107);co=coordinates(P,abc);p=29;d=periods[p];m=p*p
    assert (d*p)%periods[59]==0 and d%periods[11]==0
    scan=[];cancelled=[]
    for r in range(1,d+1):
        h11=80-rank_mod(transfer(P,abc,r,11,co),11);counts["second_word_11_rank_checks"]+=1
        if h11:continue
        T=transfer(P,abc,r,p,co);rs,cs=pivots(T,p);h=80-len(cs)
        counts["second_word_29_rank_checks"]+=1
        if not h:continue
        cert={"rs":rs,"cs":cs,"rr":[i for i in range(80) if i not in rs],
              "cc":[i for i in range(80) if i not in cs]}
        S0=schur(transfer(P,abc,r,m,co),cert,m)
        S1=schur(transfer(P,abc,r+d,m,co),cert,m)
        assert np.all(S0%p==0) and np.all(S1%p==0)
        beta=S0//p;J=(S1//p-beta)%p
        ts=[t for t in range(p) if np.all((beta+t*J)%p==0)]
        counts["second_layer_digit_checks"]+=p
        scan.append({"base":r,"defect":h,"cancelling_digits":ts})
        for t in ts:
            rr=r+d*t
            assert np.all(schur(transfer(P,abc,rr,m,co),cert,m)==0)
            h59=80-rank_mod(transfer(P,abc,rr,59,co),59)
            assert h59==4
            counts["second_layer_forced_59_checks"]+=1
            cancelled.append({"base":r,"digit":t,"depth":rr,"defect_59":h59})
    assert len(cancelled)==20
    return {"old_word_defect_profiles_in_1_through_period":defects,
            "old_word_modes_over_1680":{str(st):C[st] for st in MODES},
            "new_word_second_layer_scan":scan,"new_word_forced_59_cases":cancelled,
            "second_layer_period_bound":d*p}

def run():
    G,P,O,J,I=SL25();rng=random.Random(470121);counts=Counter()
    primes=list(map(int,sp.primerange(7,80)));periods={p:period(p) for p in primes}
    counts["period_certificates"]+=len(primes)
    guards=[q for q in primes if q not in PS]
    L=lcm(*(periods[p] for p in PS),*(pfree(periods[q],PS) for q in guards))
    assert L==16624319040 and gcd(L,11*13*29)==1
    assert all(L*11*13*29%periods[q]==0 for q in guards)
    assert periods[31] and L%periods[31]==0
    data={};profiles={};certs={}
    for st,(c,r,ds,first) in MODES.items():
        abc=(A,B,c);co=coordinates(P,abc)
        profiles[st]={};certs[st]={};rec={}
        for p,h in zip(PS,ds):
            assert rank_mod(transfer(P,abc,r,p,co),p)==80-h
            counts["base_target_rank_checks"]+=1
            if h:
                cert,Jp,record=symmetry(P,abc,co,r,p,L);assert record["defect"]==h
                counts["symmetry_derivative_shared_anchor_certificates"]+=1
                digits=lift_digits(P,abc,co,r,p,L,cert,Jp,12);assert digits[0]==first[p]
                profiles[st][p]=digits;certs[st][p]=cert;record["digits"]=digits;rec[p]=record
                counts["exact_lift_steps"]+=len(digits)
        gp=guard_prefix(P,abc,r,L,PS,profiles[st],guards,periods)
        counts["guard_prefix_certificates"]+=len(gp)
        data[str(st)]={"word":abc,"base":r,"defects":ds,
                       "active_certificates":rec,"guard_prefix_tests":gp}
    def schedule(es):
        st=tuple(int(e>0) for e in es);c,r0,ds,_=MODES[st]
        s,mod=crt([residue(p,e,profiles[st].get(p,[])) for p,e in zip(PS,es)])
        r=r0+L*s;abc=(A,B,c)
        for p,e,h in zip(PS,es,ds):
            direct_check(P,abc,r,p,e,h);counts["direct_target_smith_or_rank_checks"]+=1
        for q in guards:
            assert rank_mod(word(P,abc,r,q),q)==80;counts["direct_guard_ranks"]+=1
        return {"valuation":es,"word":abc,"depth":r,"selector":s,"selector_modulus":mod}
    cases=list(product(range(3),repeat=3))
    cases+=list(tuple(12*x for x in st) for st in MODES if any(st))
    cases+=( (3,7,12),(12,3,7),(7,12,3),(1,2,12),(12,1,2),(2,12,1) )
    examples=[schedule(es) for es in cases]
    # Exact golden label transport for both orientations and all eight modes.
    Q,QO,QJ=golden_icosians();f=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1))
    gold_examples=[]
    for st,(c,r0,ds,_) in MODES.items():
        es=tuple(2*x for x in st);ex=next(x for x in examples if x["valuation"]==es)
        abc=(A,B,c);gold=tuple(f[i] for i in abc);co=coordinates(P,abc)
        cg={k:[f[i] for i in co[k]] for k in ("roots","ins","outs")}
        cg["roota"]={f[i]:f[j] for i,j in co["roota"].items()}
        cg["rootc"]={f[i]:f[j] for i,j in co["rootc"].items()}
        for p,e,d in zip(PS,es,ds):
            direct_check(Q,gold,ex["depth"],p,e,d);counts["golden_direct_checks"]+=1
            q=p**3;x=np.array([rng.randrange(q) for i in range(120)],dtype=dtype_for(q))
            recover(Q,gold,cg,ex["depth"],q,p,x,bool(e));counts["golden_native_recoveries"]+=1
        gold_examples.append({"mode":st,"word":gold,"depth":ex["depth"]})
    # A CRT composite of three simultaneous active components and one guard.
    es=(2,3,4);ex=schedule(es);abc=tuple(ex["word"]);co=coordinates(P,abc)
    ps=(11,13,29,59);ks=(4,4,5,2);mods=[p**k for p,k in zip(ps,ks)]
    m=int(sp.prod(mods));depth=ex["depth"];c=abc[2]
    for trial in range(6):
        state=[rng.randrange(m) for j in range(120)];locals_=[];deltas=[]
        for p,k,q,e in zip(ps,ks,mods,es+(0,)):
            x=np.array([v%q for v in state],dtype=dtype_for(q))
            M,y,ans=recover(P,abc,co,depth,q,p,x,bool(e));locals_.append(ans)
            counts["composite_component_recoveries"]+=1
            if e:
                v=ambiguity(P,abc,co,depth,p,e,k,certs[(1,1,1)][p],rng)
                assert np.array_equal(M@((x+v)%q)%q,y)
                counts["active_component_kernel_injections"]+=1
            else:v=np.zeros(120,dtype=dtype_for(q))
            deltas.append(v)
        recovered=[crt([(int(v[i]),q) for v,q in zip(locals_,mods)])[0] for i in range(120)]
        assert recovered==state
        delta=[crt([(int(v[i]),q) for v,q in zip(deltas,mods)])[0] for i in range(120)]
        assert any(delta) and all(delta[j]==0 for j in co["roots"])
        for q in mods:
            assert np.all(word(P,abc,depth,q)@np.array([v%q for v in delta],dtype=dtype_for(q))%q==0)
        counts["composite_roundtrips_and_kernel_writes"]+=1
    obs=obstructions(P,periods,counts)
    c0=coordinates(P,(A,B,107));c1=coordinates(P,(A,B,116))
    assert c0["roots"]==c1["roots"] and c0["ins"]==c1["ins"]
    nodes=[c0["ins"][i] for i in COMMON]
    return {"scope":"All nonnegative valuation triples at 11/13/29, two selectable order-three endpoints, 16 guard primes; shared 46 input readouts; exact obstructions for each individual endpoint.",
           "counts":dict(counts),"periods":periods,"target_primes":PS,"guards":guards,"step":L,
           "modes":data,"examples":examples,"golden_examples":gold_examples,
           "generators":{str(i):{"SL25":G[i],"golden_label":f[i],"order":O[i]} for i in (A,B,107,116)},
           "shared_additional_nodes":nodes,"golden_shared_additional_nodes":[f[i] for i in nodes],
           "composite":{"valuations":es,"depth":depth,"modulus":m,"local_moduli":mods,
                        "root_anchored_ambiguity_count":str(11**(4*2)*13**(6*3)*29**(4*4))},
           "obstructions":obs}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))

