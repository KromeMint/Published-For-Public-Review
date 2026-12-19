#!/usr/bin/env python3
"""M049: one forward depth, phase-locked inverse comparator, fixed endpoint recovery."""
from collections import Counter
from itertools import product
from math import gcd,lcm
import json,random
import numpy as np
import sympy as sp
from m040_audit import perm_inv,perm_power,compose,identity,local_smith
from m041_audit import SL25,golden_icosians
from m042_audit import rank_mod,golden_label_isomorphism
from m045_audit import word,power,coordinates,transfer,pivots,solve,dtype_for
from m046_audit import (pfree,crt,symmetry,lift_digits,residue,guard_prefix,
                        ambiguity,COMMON)
from m048_audit import periods as period_certificates
PS=(11,13,29)
FIXED=(77,97,9)
# Mode: reverse depth, total depth base, effective endpoint, defects, first digits.
MODES={
 (0,0,0):(1,2,107,(0,0,0),{}),
 (0,0,1):(2,122,81,(0,0,4),{29:5}),
 (0,1,0):(1,72,107,(0,4,0),{13:4}),
 (0,1,1):(2,52,81,(0,6,4),{13:10,29:12}),
 (1,0,0):(1,37,107,(4,0,0),{11:1}),
 (1,0,1):(1,410,107,(4,0,4),{11:6,29:23}),
 (1,1,0):(1,99,107,(4,4,0),{11:2,13:3}),
 (1,1,1):(1,10,107,(4,6,4),{11:9,13:5,29:22}),
}
def reverse_depth(r):
    assert r>=1
    return 1+int(r%5==0)

def native_word(P,abc,r,m):
    """Compute actual four-comparator word, independently of the conjugated endpoint."""
    a,b,c=abc;N=len(P[0]);M=np.eye(N,dtype=dtype_for(m))
    M=M[np.array(perm_inv(P[a]))]-M
    U=np.zeros_like(M);bi=perm_inv(P[b]);idx=identity(N)
    for coef in power(r,m):
        U=(U+coef*M[np.array(idx)])%m;idx=compose(bi,idx)
    for _ in range(reverse_depth(r)):
        U=(U[np.array(P[b])]-U)%m
    return (U[np.array(perm_inv(P[c]))]-U)%m

def effective(P,abc,r):
    a,b,c=abc;s=reverse_depth(r);pb=perm_power(P[b],s);pbi=perm_inv(pb)
    ce=compose(pb,compose(P[c],pbi))
    return s,(a,b,next(i for i,g in enumerate(P) if g==ce)),pb

def normal_form(P,abc,r,m):
    s,eff,pb=effective(P,abc,r)
    return ((-1)**s*word(P,eff,r+s,m)[np.array(pb)])%m

def literal_integer(P,abc,r):
    a,b,c=abc;s,eff,pb=effective(P,abc,r)
    def D(M,g):return M[np.array(perm_inv(g))]-M
    M=D(np.eye(120,dtype=object),P[a]);U=M.copy()
    for _ in range(r):M=D(M,P[b])
    for _ in range(s):M=D(M,perm_inv(P[b]))
    M=D(M,P[c])
    for _ in range(r+s):U=D(U,P[b])
    U=D(U,P[eff[2]])
    assert np.array_equal(M,(-1)**s*U[np.array(pb)])

def direct_native(P,abc,r,p,e,d,counts):
    m=p**(e+1)
    M=native_word(P,abc,r,m)
    assert np.array_equal(M,normal_form(P,abc,r,m))
    counts["native_normal_form_modular_checks"]+=1
    if e:
        assert local_smith(M.tolist(),p,e+1)==[0]*(80-d)+[e]*d+[None]*40
    else:
        assert d==0 and rank_mod(M,p)==80

def native_recovery(P,abc,co,r,p,k,x,active):
    m=p**k;M=native_word(P,abc,r,m);y=M@x%m
    ins,outs=co["ins"],co["outs"];T=M[np.ix_(outs,ins)]
    if active:
        E=np.eye(80,dtype=dtype_for(m))[COMMON,:]
        A=np.concatenate((T,E))
        anchor=np.array([(x[ins[j]]-x[co["roota"][ins[j]]])%m for j in COMMON],dtype=dtype_for(m))
        rhs=np.concatenate((y[outs],anchor))
        rs,cs=pivots(A,p);assert len(rs)==len(cs)==80
        A=A[rs,:];rhs=rhs[rs]
    else:A=T;rhs=y[outs]
    sol=solve(A,rhs[:,None],m)[:,0]
    ans=np.array([x[co["roota"][j]] for j in range(120)],dtype=dtype_for(m))
    ans[ins]=(ans[ins]+sol)%m
    assert np.array_equal(ans,x)
    return M,y,ans

def run():
    counts=Counter();rng=random.Random(490121)
    G,P,O,Z,I=SL25();a,b,c=FIXED;bi=perm_inv(P[b])[I]
    assert [O[i] for i in (a,b,bi,c)]==[3,10,10,3]
    assert perm_power(P[b],5)==Z
    assert effective(P,FIXED,1)[1][2]==107 and effective(P,FIXED,5)[1][2]==81
    for r in range(1,31):
        literal_integer(P,FIXED,r);counts["literal_integer_normal_form_checks"]+=1
    pd=period_certificates(counts);rhos={q:v["central_projective"] for q,v in pd.items()}
    guards=[q for q in rhos if q not in PS]
    L=lcm(*(pd[p]["ordinary"] for p in PS),*(pfree(rhos[q],PS) for q in guards))
    assert L==8312159520 and L%5==0 and gcd(L,11*13*29)==1
    fixed_co=coordinates(P,FIXED);data={};profiles={};certs={}
    for st,(s,n0,ce,ds,first) in MODES.items():
        r0=n0-s;assert reverse_depth(r0)==s
        assert effective(P,FIXED,r0)[1]==(a,b,ce)
        eff=(a,b,ce);co=coordinates(P,eff)
        assert co["roots"]==fixed_co["roots"] and co["ins"]==fixed_co["ins"]
        profiles[st]={};certs[st]={};record={}
        for p,h in zip(PS,ds):
            T=native_word(P,FIXED,r0,p)[np.ix_(fixed_co["outs"],fixed_co["ins"])]
            assert rank_mod(T,p)==80-h
            counts["native_base_target_rank_checks"]+=1
            if h:
                cert,J,rec=symmetry(P,eff,co,n0,p,L);assert rec["defect"]==h
                digits=lift_digits(P,eff,co,n0,p,L,cert,J,12)
                assert digits[0]==first[p]
                profiles[st][p]=digits;certs[st][p]=cert;rec["digits"]=digits;record[p]=rec
                counts["active_lift_steps"]+=len(digits)
                counts["equivariant_derivative_certificates"]+=1
                # Fix the output orientation too: direct rank of anchored native transfer.
                E=np.eye(80,dtype=np.int64)[COMMON,:]
                assert rank_mod(np.concatenate((T,E)),p)==80
                counts["fixed_output_common_input_anchor_checks"]+=1
        gp=guard_prefix(P,eff,n0,L,PS,profiles[st],guards,rhos)
        for t in gp:
            q=t["guard"];v,_=crt(list((int(x),int(p)) for p,x in t["s_residues"].items()))
            rr=r0+L*v
            assert reverse_depth(rr)==s
            M=native_word(P,FIXED,rr,q)
            assert np.array_equal(M,normal_form(P,FIXED,rr,q))
            assert rank_mod(M,q)==80
            counts["native_guard_prefix_checks"]+=1
        data[str(st)]={"forward_base":r0,"reverse_depth":s,"total_base":n0,
                       "effective_endpoint":ce,"defects":ds,"active_certificates":record,
                       "guard_prefixes":gp}
    def schedule(es):
        st=tuple(int(e>0) for e in es);s,n0,ce,ds,first=MODES[st]
        t,m=crt([residue(p,e,profiles[st].get(p,[])) for p,e in zip(PS,es)])
        r=n0-s+L*t
        assert r>=1 and reverse_depth(r)==s
        for p,e,h in zip(PS,es,ds):
            direct_native(P,FIXED,r,p,e,h,counts);counts["native_direct_target_smith_or_rank_checks"]+=1
        for q in guards:
            M=native_word(P,FIXED,r,q)
            assert np.array_equal(M,normal_form(P,FIXED,r,q)) and rank_mod(M,q)==80
            counts["native_direct_guard_ranks"]+=1
        return {"valuations":es,"forward_depth":r,"reverse_depth":s,
                "total_depth":r+s,"effective_endpoint":ce,"selector":t,"selector_modulus":m}
    cases=list(product(range(3),repeat=3))
    cases += [tuple(12*x for x in st) for st in MODES if any(st)]
    cases += [(3,7,12),(12,3,7),(7,12,3),(0,5,12),(0,12,5)]
    examples=[schedule(es) for es in cases]
    # Every mode, original golden quaternion carrier, same FIXED output comparator.
    Q,QO,QJ=golden_icosians();f=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1))
    gold=tuple(f[i] for i in FIXED);cg={k:[f[i] for i in fixed_co[k]] for k in ("roots","ins","outs")}
    cg["roota"]={f[i]:f[j] for i,j in fixed_co["roota"].items()}
    cg["rootc"]={f[i]:f[j] for i,j in fixed_co["rootc"].items()}
    for st,(s,n0,ce,ds,_) in MODES.items():
        es=tuple(2*x for x in st);ex=next(x for x in examples if x["valuations"]==es)
        r=ex["forward_depth"]
        for p,e,h in zip(PS,es,ds):
            direct_native(Q,gold,r,p,e,h,counts);counts["golden_direct_native_checks"]+=1
            k=3;q=p**k;x=np.array([rng.randrange(q) for i in range(120)],dtype=dtype_for(q))
            native_recovery(Q,gold,cg,r,p,k,x,bool(e));counts["golden_fixed_output_recoveries"]+=1
    # Independent primary ambiguities and full composite CRT recovery in both reverse phases.
    composite=[]
    for es in ((2,3,4),(0,3,4)):
        ex=schedule(es);r=ex["forward_depth"];s,eff,_=effective(P,FIXED,r)
        st=tuple(int(e>0) for e in es);ec=coordinates(P,eff)
        ps=PS+(59,);ks=(4,4,5,2);mods=[p**k for p,k in zip(ps,ks)];m=int(sp.prod(mods))
        for trial in range(4):
            x0=[rng.randrange(m) for _ in range(120)];loc=[];deltas=[]
            for p,k,q,e in zip(ps,ks,mods,es+(0,)):
                x=np.array([v%q for v in x0],dtype=dtype_for(q))
                M,y,ans=native_recovery(P,FIXED,fixed_co,r,p,k,x,bool(e));loc.append(ans)
                counts["composite_fixed_output_component_recoveries"]+=1
                if e:
                    v=ambiguity(P,eff,ec,r+s,p,e,k,certs[st][p],rng)
                    assert any(v) and np.all(M@v%q==0)
                    counts["independent_native_kernel_injections"]+=1
                else:v=np.zeros(120,dtype=dtype_for(q))
                deltas.append(v)
            recovered=[crt([(int(v[i]),q) for v,q in zip(loc,mods)])[0] for i in range(120)]
            assert recovered==x0
            delta=[crt([(int(v[i]),q) for v,q in zip(deltas,mods)])[0] for i in range(120)]
            assert any(delta) and all(delta[j]==0 for j in fixed_co["roots"])
            for q in mods:
                assert np.all(native_word(P,FIXED,r,q)@np.array([v%q for v in delta],dtype=dtype_for(q))%q==0)
            counts["composite_roundtrips_and_kernel_writes"]+=1
        composite.append({"schedule":ex,"modulus":m,"component_moduli":mods})
    return {"scope":"Single forward depth r, reverse depth 1+[5 divides r], all comparators fixed (3,10,10,3); arbitrary uniform nonnegative 11/13/29 valuations with 16 guards; same input and output geometry.",
            "counts":dict(counts),"periods":pd,"step":L,"guards":guards,"modes":data,"examples":examples,
            "generators":{str(i):{"SL25":G[i],"golden":f[i],"order":O[i]} for i in (a,b,bi,c,107,81)},
            "fixed_additional_nodes":[fixed_co["ins"][i] for i in COMMON],
            "golden_fixed_additional_nodes":[f[fixed_co["ins"][i]] for i in COMMON],
            "composite":composite}

if __name__=="__main__":
    print(json.dumps(run(),separators=(",",":"),sort_keys=True))

