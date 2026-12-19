#!/usr/bin/env python3
"""M048: antipodal projective period and all (3,10,3) orientation obstructions."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd,lcm
import json,random
import numpy as np
import sympy as sp
from m040_audit import perm_inv,perm_power,compose,identity,local_smith
from m041_audit import SL25,golden_icosians
from m042_audit import cycles,rank_mod,golden_label_isomorphism
from m045_audit import power,period,coordinates,transfer,word,pivots,schur
from m046_audit import pfree,crt,symmetry,lift_digits,residue,guard_prefix,direct_check
from m047_audit import MODES
PS=(11,13,29)
G,P,O,Z,I=SL25();b=97;inv=[perm_inv(g)[I] for g in P]
C=sorted(i for i,o in enumerate(O) if o==3 and i<inv[i])
assert C==[4,9,14,19,27,31,39,43,53,59]
assert tuple(perm_power(P[b],5))==Z
REPS=(77,9)
primes=list(map(int,sp.primerange(7,80)));guards=[q for q in primes if q not in PS]

def central_power(n,m):
    E=[-pow(10,-1,m)%m]*10;E[0]=(E[0]+1)%m;ZE=E[5:]+E[:5]
    W=power(n,m);u=(W[0]-W[1])%m;v=(W[5]-W[1])%m
    if W==[(u*e+v*z)%m for e,z in zip(E,ZE)] and gcd((u+v)*(u-v),m)==1:
        return u,v
    return None

def periods(counts):
    out={}
    for p in primes:
        d=period(p);rho=d
        for ell in sp.factorint(d):
            while rho%ell==0 and central_power(rho//ell,p) is not None:rho//=ell
        uv=central_power(rho,p);assert uv and all(central_power(rho//ell,p) is None for ell in sp.factorint(rho))
        assert rho%p and central_power(rho,p*p) is None
        for k in (2,3):
            assert central_power(rho*p**(k-1),p**k) is not None
            assert central_power(rho*p**(k-2),p**k) is None
            counts["central_prime_power_period_certificates"]+=1
        out[p]={"ordinary":d,"central_projective":rho,"noncentral_first_lift":True,"u_v":uv,
                "parity_scalars":[(uv[0]+uv[1])%p,(uv[0]-uv[1])%p]}
        counts["exact_central_projective_period_certificates"]+=1
    assert [out[p]["central_projective"] for p in PS]==[10,420,140]
    return out

def orientation_certificate(counts):
    # Conjugation by powers of b fixes b and permutes the cyclic order-three subgroups.
    rep=lambda x:min(x,inv[x]);bs=[I]
    for _ in range(9):bs.append(P[b][bs[-1]])
    orbits=[sorted({rep(P[k][P[a][inv[k]]]) for k in bs}) for a in REPS]
    assert [len(x) for x in orbits]==[5,5] and sorted(orbits[0]+orbits[1])==C
    # GL(2,5) conjugacy normalizes any order-ten middle element to b.
    bmat=np.array(G[b],dtype=np.int64).reshape(2,2)
    labels={g:i for i,g in enumerate(G)};seen={}
    for x,y,z,w in product(range(5),repeat=4):
        det=(x*w-y*z)%5
        if not det:continue
        H=np.array([[x,y],[z,w]],dtype=np.int64)
        Hi=pow(det,-1,5)*np.array([[w,-y],[-z,x]],dtype=np.int64)%5
        j=labels[tuple(int(t) for t in (H@bmat@Hi%5).flat)]
        seen.setdefault(j,[x,y,z,w])
    assert set(seen)=={i for i,o in enumerate(O) if o==10}
    counts["order_ten_normalizations"]+=len(seen)
    return {"cyclic_order3_subgroup_representatives":C,"input_orbit_representatives":REPS,
            "conjugation_orbits":orbits,"middle_normalizing_GL2_witnesses":seen}

def nonroots(c):
    seen=set();non=[]
    for cy in cycles(P[c]):
        if cy[0] in seen:continue
        other=[Z[i] for i in cy];assert not set(cy)&set(other)
        seen.update(cy);seen.update(other);non.extend(cy[1:])
    assert len(non)==40 and len(seen)==120
    return np.array(non),np.array([Z[i] for i in non])

class Parity:
    def __init__(self,a,rhos):
        self.a=a;self.rhos=rhos
        ins,zin=nonroots(a);self.outs={c:nonroots(c)[0] for c in C}
        self.left={c:np.array(perm_inv(P[c]))[self.outs[c]] for c in C}
        A=np.eye(120,dtype=np.int64)[:,ins];AZ=np.eye(120,dtype=np.int64)[:,zin]
        D=A[np.array(perm_inv(P[a]))]-A;DZ=AZ[np.array(perm_inv(P[a]))]-AZ
        self.Dplus=D+DZ;self.Dminus=D-DZ
        bi=perm_inv(P[b]);self.indices=[np.array(identity(120))]
        for _ in range(1,10):self.indices.append(np.array(compose(bi,self.indices[-1])))
    @lru_cache(maxsize=1024)
    def middle(self,r,m):
        U=np.zeros((120,40),dtype=np.int64);V=U.copy()
        for i,k in enumerate(power(r,m)):
            U+=k*self.Dplus[self.indices[i]];V+=k*self.Dminus[self.indices[i]]
        return U%m,V%m
    def blocks(self,c,r,m):
        U,V=self.middle(r,m)
        return (U[self.left[c]]-U[self.outs[c]])%m,(V[self.left[c]]-V[self.outs[c]])%m
    @lru_cache(maxsize=None)
    def prof(self,c,p,r):
        return tuple(40-rank_mod(x,p) for x in self.blocks(c,r or self.rhos[p],p))
    def defect(self,c,p,r):
        return sum(self.prof(c,p,r%self.rhos[p]))
    def pairs(self,c,p,r):
        return self.prof(c,p,r%self.rhos[p])

def census(Pa,c,rhos,counts):
    ps={p:[Pa.pairs(c,p,r) for r in range(1,rhos[p]+1)] for p in PS}
    counts["target_parity_rank_pairs"]+=sum(map(len,ps.values()))
    B=lcm(*(rhos[p] for p in PS));assert B==420
    res={str(st):[] for st in product((0,1),repeat=3)}
    for r in range(1,B+1):
        mode=tuple(int(sum(ps[p][(r-1)%rhos[p]])>0) for p in PS)
        res[str(mode)].append(r)
    counts["joint_mode_residue_classifications"]+=B
    # Direct uncompressed transfer checks, including arbitrary nontrivial depths.
    abc=(Pa.a,b,c);co=coordinates(P,abc)
    for p in PS:
        for r in (1,73,rhos[p],rhos[p]+19):
            h=80-rank_mod(transfer(P,abc,r,p,co),p)
            assert h==Pa.defect(c,p,r)
            counts["full_transfer_parity_crosschecks"]+=1
    return ps,res

def pivot_cert(A,p):
    rs,cs=pivots(A,p);n=len(A)
    return {"rs":rs,"cs":cs,"rr":[i for i in range(n) if i not in rs],
            "cc":[i for i in range(n) if i not in cs]}

def second_layer(Pa,c,rhos,pdata,counts):
    # Central-projective normalized Schur digit, at 29^2.
    p=29;m=p*p;rho=rhos[p];bound=rho*p
    assert rho%rhos[11]==0 and bound%rhos[59]==0
    lambdas=pdata[p]["parity_scalars"];records=[];tot=Counter()
    for r in range(1,rho+1):
        state=int(Pa.defect(c,11,r)>0);hs=Pa.pairs(c,p,r)
        if not sum(hs):continue
        T0=Pa.blocks(c,r,m);T1=Pa.blocks(c,r+rho,m)
        tests=[];certs=[]
        for h,A0,A1,lam in zip(hs,T0,T1,lambdas):
            if not h:
                certs.append(None);continue
            cert=pivot_cert(A0,p);assert len(cert["cc"])==h
            # In the normalized word, multiply each sector by lam^{-t}.
            S0=schur(A0,cert,m);S1=schur(A1*pow(lam,-1,m)%m,cert,m)
            assert np.all(S0%p==0) and np.all(S1%p==0)
            B=S0//p;J=(S1//p-B)%p
            tests.append((B,J));certs.append(cert)
        ts=[t for t in range(p) if all(np.all((B+t*J)%p==0) for B,J in tests)]
        counts["normalized_second_layer_digit_tests"]+=p
        ds=[]
        for t in ts:
            rr=r+rho*t
            for cert,A in zip(certs,Pa.blocks(c,rr,m)):
                if cert:assert np.all(schur(A,cert,m)==0)
                else:assert rank_mod(A,p)==40
            h59=Pa.defect(c,59,rr)
            tot[(state,int(h59>0))]+=1
            ds.append({"digit":t,"depth":rr,"defect_59":h59})
            counts["second_layer_cancellation_and_guard_checks"]+=1
        records.append({"base":r,"active_11":state,"defect_29_sectors":hs,"cancellations":ds})
    return records,{str(x):tot[x] for x in product((0,1),repeat=2)}

def complete_classification(pdata,counts):
    rhos={q:v["central_projective"] for q,v in pdata.items()};rows={};classes=Counter()
    for a in REPS:
        Pa=Parity(a,rhos)
        for c in C:
            prof,res=census(Pa,c,rhos,counts)
            ct={k:len(v) for k,v in res.items()}
            row={"input":a,"output":c,"target_parity_profiles":prof,"mode_counts":ct}
            if not res["(1, 1, 0)"]:
                typ="missing_110_at_first_level"
            else:
                rr,tot=second_layer(Pa,c,rhos,pdata,counts)
                row["second_layer_records"]=rr;row["second_layer_counts"]=tot
                if not tot["(1, 0)"]:
                    typ="11_active_and_29_depth2_forces_59"
                elif not tot["(0, 0)"]:
                    typ="11_clear_and_29_depth2_forces_59"
                else:
                    # Remaining class: 110 can occur only at 121 and 331 mod 420.
                    assert (a,c)==(9,59)
                    obs=[(r,Pa.defect(c,31,r)) for r in res["(1, 1, 0)"]]
                    assert obs==[(121,8),(331,8)] and 420%rhos[31]==0
                    counts["exceptional_guard31_rank_checks"]+=len(obs)
                    row["110_guard31_obstruction"]=obs
                    typ="110_forces_31"
            row["obstruction"]=typ;classes[typ]+=1;rows[f"{a},{c}"]=row
        Pa.middle.cache_clear();Pa.prof.cache_clear()
    assert classes=={"missing_110_at_first_level":8,"11_active_and_29_depth2_forces_59":9,
                     "11_clear_and_29_depth2_forces_59":2,"110_forces_31":1}
    return rows,dict(classes)

def shortened_selector(pdata,counts):
    rhos={q:v["central_projective"] for q,v in pdata.items()}
    L=lcm(*(pdata[p]["ordinary"] for p in PS),*(pfree(rhos[q],PS) for q in guards))
    assert L==8312159520 and gcd(L,11*13*29)==1
    assert all(L%pdata[p]["ordinary"]==0 for p in PS)
    profiles={};records={}
    for st,(c,r,ds,first) in MODES.items():
        abc=(77,b,c);co=coordinates(P,abc);profiles[st]={};certs={}
        for p,h in zip(PS,ds):
            assert rank_mod(transfer(P,abc,r,p,co),p)==80-h
            counts["shortened_base_target_checks"]+=1
            if h:
                cert,J,rec=symmetry(P,abc,co,r,p,L);assert rec["defect"]==h
                digits=lift_digits(P,abc,co,r,p,L,cert,J,12)
                assert digits[0]==2*first[p]%p and digits[0]!=0
                profiles[st][p]=digits;rec["digits"]=digits;certs[p]=rec
                counts["shortened_lift_steps"]+=12
                counts["shortened_symmetry_anchor_certificates"]+=1
        guard=guard_prefix(P,abc,r,L,PS,profiles[st],guards,rhos)
        counts["shortened_guard_prefix_checks"]+=len(guard)
        records[str(st)]={"endpoint":c,"base":r,"defects":ds,"certificates":certs,"guard_prefixes":guard}
    ex=[]
    cases=[tuple(2*j for j in st) for st in MODES]+[tuple(12*j for j in st) for st in MODES if any(st)]+[(2,5,12),(12,2,5),(5,12,2)]
    for es in cases:
        st=tuple(int(e>0) for e in es);c,r0,ds,_=MODES[st]
        s,m=crt([residue(p,e,profiles[st].get(p,[])) for p,e in zip(PS,es)])
        r=r0+L*s;abc=(77,b,c)
        for p,e,h in zip(PS,es,ds):
            direct_check(P,abc,r,p,e,h);counts["shortened_direct_smith_or_rank_checks"]+=1
        for q in guards:
            assert rank_mod(word(P,abc,r,q),q)==80;counts["shortened_direct_guard_checks"]+=1
        ex.append({"valuations":es,"depth":r,"selector_modulus":m,"selector":s,"endpoint":c})
    return {"step":L,"modes":records,"examples":ex}

def run():
    counts=Counter();pd=periods(counts);ori=orientation_certificate(counts)
    rows,classes=complete_classification(pd,counts)
    short=shortened_selector(pd,counts)
    # Independently compare truncated full Smith data across a projective prime-power period.
    for p in PS:
        for a,c in ((77,116),(77,107),(9,59)):
            m=p*p;rho=pd[p]["central_projective"];r=121
            s0=local_smith(word(P,(a,b,c),r,m).tolist(),p,2)
            s1=local_smith(word(P,(a,b,c),r+rho*p,m).tolist(),p,2)
            assert s0==s1
            counts["direct_projective_primepower_smith_checks"]+=1
    return {"scope":"All fixed order-(3,10,3) comparator words in 2I; impossible to achieve every uniform nonnegative 11/13/29 exponent triple with guards 31 and 59. Two orientations suffice by M047, with a halved selector step.",
            "counts":dict(counts),"periods":pd,"orientations":ori,"classification":rows,
            "obstruction_class_counts":classes,"shortened_selector":short}

if __name__=="__main__":
    print(json.dumps(run(),separators=(",",":"),sort_keys=True))

