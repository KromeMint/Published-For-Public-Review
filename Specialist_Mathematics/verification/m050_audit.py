#!/usr/bin/env python3
"""M050: fixed noncommuting two-axis four-prime gate and p-adic root graphs."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd,lcm
import json,random,time
import numpy as np
import sympy as sp
from m040_audit import perm_inv,perm_power,compose,identity,local_smith
from m041_audit import SL25,golden_icosians
from m042_audit import rank_mod,golden_label_isomorphism
from m043_audit import mat
from m045_audit import power,coordinates,pivots,blocks,solve,schur,dtype_for
from m046_audit import pfree,crt,COMMON
from m048_audit import periods,nonroots
G,P,O,Z,I=SL25()
PS=(11,13,19,29)
PERIOD_COUNTS=Counter();PD=periods(PERIOD_COUNTS);RHO={q:pd['central_projective'] for q,pd in PD.items()}
GUARDS=[q for q in PD if q not in PS]
L=lcm(*(PD[p]['ordinary'] for p in PS),*(pfree(RHO[q],PS) for q in GUARDS))
assert L==437482080 and gcd(L,int(sp.prod(PS)))==1
GG={p:[q for q in GUARDS if RHO[q]//gcd(RHO[q],L)==p] for p in (1,*PS)}
assert sum(map(len,GG.values()))==len(GUARDS)
def indices(P,g,n=10):
    x=identity(len(P[0]));inv=perm_inv(P[g]);out=[np.array(x)]
    for _ in range(n-1):
        x=compose(inv,x);out.append(np.array(x))
    return out

def two_word(P,abcd,r,s,m):
    a,b,d,c=abcd;N=len(P[0]);M=np.eye(N,dtype=dtype_for(m));M=M[np.array(perm_inv(P[a]))]-M
    for g,k in ((b,r),(d,s)):
        U=np.zeros_like(M)
        for coef,ix in zip(power(k,m),indices(P,g)):
            U=(U+coef*M[ix])%m
        M=U
    return (M[np.array(perm_inv(P[c]))]-M)%m

def T(P,abcd,co,r,s,m):
    return two_word(P,abcd,r,s,m)[np.ix_(co['outs'],co['ins'])]
class Fast:
    def __init__(self,abcd):
        self.abcd=abcd;a,b,d,c=abcd
        ins,zin=nonroots(a);out,zout=nonroots(c)
        A=np.eye(120,dtype=np.int64)[:,ins];AZ=np.eye(120,dtype=np.int64)[:,zin]
        D=A[np.array(perm_inv(P[a]))]-A;DZ=AZ[np.array(perm_inv(P[a]))]-AZ
        self.A=(D+DZ,D-DZ);self.ib=indices(P,b);ic=np.array(perm_inv(P[c]))[out]
        self.rows=[(ix[ic],ix[out]) for ix in indices(P,d)]
    @lru_cache(maxsize=1024)
    def middle(self,p,r):
        rr=r or RHO[p]
        coef=power(rr,p)
        return tuple(sum(k*D[ix] for k,ix in zip(coef,self.ib))%p for D in self.A)
    @lru_cache(maxsize=100000)
    def defect0(self,p,r,s):
        coeff=power(s or RHO[p],p);U=self.middle(p,r)
        return tuple(40-rank_mod(sum(k*(D[ix]-D[jx]) for k,(ix,jx) in zip(coeff,self.rows)),p) for D in U)
    def defect(self,p,r,s):return sum(self.defect0(p,r%RHO[p],s%RHO[p]))
    def clear(self,qs,r,s):return all(self.defect(q,r,s)==0 for q in qs)

def symmetry2(abcd,r,s,p):
    a,b,d,c=abcd;co=coordinates(P,(a,b,c))
    M=T(P,abcd,co,r,s,p);rs,cs=pivots(M,p)
    rr=[j for j in range(80) if j not in rs];cc=[j for j in range(80) if j not in cs];h=len(cc)
    cert={'rs':rs,'cs':cs,'rr':rr,'cc':cc};assert h
    A,B,C,D=blocks(M,cert)
    K=np.zeros((80,h),dtype=np.int64);K[cc,:]=np.eye(h,dtype=np.int64);K[cs,:]=-solve(A,B,p)%p
    Q=np.zeros((h,80),dtype=np.int64);Q[:,rr]=np.eye(h,dtype=np.int64);Q[:,rs]=-solve(A.T,C.T,p).T%p
    assert np.all(M@K%p==0) and np.all(Q@M%p==0)
    ins,outs=co['ins'],co['outs'];I0=np.eye(120,dtype=np.int64)
    Bout=I0[:,outs]-I0[:,[co['rootc'][j] for j in outs]]
    eq=[];acts=[]
    for g in (a,b,d,c):
        R=mat(tuple(P[i][g] for i in range(120)))
        dom=(R[ins,:]-R[[co['roota'][i] for i in ins],:])[:,ins]
        cod=(R@Bout)[outs,:];hk=(dom@K)[cc,:]%p;hc=(Q@cod)[:,rr]%p
        assert np.array_equal(dom@K%p,K@hk%p)
        assert np.array_equal(Q@cod%p,hc@Q%p)
        assert np.array_equal(cod@M%p,M@dom%p)
        E=[]
        for i in range(h*h):
            V=np.zeros((h,h),dtype=np.int64);V.flat[i]=1
            E.append((V@hk-hc@V).reshape(-1)%p)
        eq.extend(np.array(E).T.tolist());acts.append((hk,hc))
    hom=rank_mod(eq,p);assert hom==h*h-1
    assert rank_mod(K[COMMON,:],p)==h
    S0=schur(T(P,abcd,co,r,s,p*p),cert,p*p)
    S1=schur(T(P,abcd,co,r+L,s,p*p),cert,p*p)
    S2=schur(T(P,abcd,co,r,s+L,p*p),cert,p*p)
    assert all(np.all(S%p==0) for S in (S0,S1,S2))
    beta=S0//p;Js=[(S//p-beta)%p for S in (S1,S2)]
    ranks=[rank_mod(J,p) for J in Js]
    assert max(ranks)==h and all(k in (0,h) for k in ranks)
    for J in Js:
        for hk,hc in acts:assert np.all((J@hk-hc@J)%p==0)
    i=ranks.index(h);U=Js[i]
    assert all(any(np.all((W-t*U)%p==0) for t in range(p)) for W in [beta,*Js])
    scalars=[next(t for t in range(p) if np.all((W-t*U)%p==0)) for W in [beta,*Js]]
    return cert,beta,Js,i,scalars,{'defect':h,'hom_rank':hom,'pivot_rows':rs,'pivot_columns':cs,'free_cols':cc,
        'right_kernel_actions':[hk.tolist() for hk,hc in acts],'right_cokernel_actions':[hc.tolist() for hk,hc in acts],
        'beta':beta.tolist(),'derivatives':[J.tolist() for J in Js],'pivot_axis':i,'scalars':scalars}


FIXED=(77,97,58,9)
# (r0,s0), target defects. Prefix coordinates listed in (stop,lift) order,
# in the (11,13,19,29) target order, inactive entries have no lift.
MODES={
 (0,0,0,0):((674,1237),(0,0,0,0),(((0,2),None),((0,0),None),((0,1),None),((0,0),None))),
 (0,0,0,1):((1978,1750),(0,0,0,4),(((0,0),None),((0,0),None),((0,0),None),((0,1),(0,0)))),
 (0,0,1,0):((1060,1670),(0,0,4,0),(((0,0),None),((0,0),None),((0,2),(11,0)),((0,0),None))),
 (0,0,1,1):((878,1820),(0,0,4,4),(((0,0),None),((0,0),None),((0,0),(0,1)),((0,1),(13,0)))),
 (0,1,0,0):((1553,1059),(0,4,0,0),(((0,0),None),((0,0),(1,0)),((0,0),None),((0,0),None))),
 (0,1,0,1):((1207,55),(0,6,0,6),(((0,0),None),((0,0),(8,0)),((0,0),None),((0,0),(4,0)))),
 (0,1,1,0):((828,885),(0,6,4,0),(((0,0),None),((0,0),(9,0)),((0,0),(14,0)),((0,0),None))),
 (0,1,1,1):((39,329),(0,6,4,4),(((0,0),None),((0,0),(3,0)),((0,0),(4,0)),((0,0),(27,0)))),
 (1,0,0,0):((217,412),(4,0,0,0),(((0,1),(0,0)),((0,0),None),((0,0),None),((0,0),None))),
 (1,0,0,1):((1115,1469),(6,0,0,4),(((0,0),(10,0)),((0,0),None),((0,0),None),((0,0),(20,0)))),
 (1,0,1,0):((1025,109),(6,0,4,0),(((1,0),(0,0)),((0,0),None),((0,1),(10,0)),((0,0),None))),
 (1,0,1,1):((971,594),(4,0,4,4),(((0,0),(4,0)),((0,0),None),((0,0),(14,0)),((0,0),(19,0)))),
 (1,1,0,0):((649,1752),(4,4,0,0),(((0,0),(4,0)),((0,1),(6,0)),((0,0),None),((0,0),None))),
 (1,1,0,1):((1147,140),(4,4,0,4),(((0,0),(5,0)),((0,0),(10,0)),((0,0),None),((0,0),(12,0)))),
 (1,1,1,0):((1109,1000),(4,6,4,0),(((0,0),(0,1)),((0,0),(6,0)),((0,1),(0,0)),((0,0),None))),
 (1,1,1,1):((27286,12768),(4,6,6,4),(((0,0),(3,0)),((0,0),(9,0)),((0,0),(1,0)),((0,0),(5,0)))),
}
def check_stop(co,r0,s0,p,k,h,cert,xy):
    m=p**(k+1);x,y=xy
    R=schur(T(P,FIXED,co,r0+L*x,s0+L*y,m),cert,m)
    assert np.all(R%p**k==0) and rank_mod(R//p**k,p)==h

def lift_path(co,r0,s0,p,cert,Js,i,stop,root,levels,free_func,counts):
    h=len(cert['cc']);check_stop(co,r0,s0,p,1,h,cert,stop)
    x,y=root;S=schur(T(P,FIXED,co,r0+L*x,s0+L*y,p*p),cert,p*p)
    assert np.all(S==0)
    stops={1:stop};steps=[{'k':1,'root_digit':root,'stop_digit':stop}]
    counts['exact_biaxial_lift_steps']+=1
    for k in range(2,levels+1):
        m=p**(k+1);z=[x,y];w=free_func(p,k)%p
        S=schur(T(P,FIXED,co,r0+L*x,s0+L*y,m),cert,m)
        assert np.all(S%p**k==0)
        B=S//p**k;J=Js[i];V=Js[1-i]
        bs=[d for d in range(p) if np.all((B+w*V+d*J)%p==0)]
        assert len(bs)==1
        t=bs[0];u=0 if t else 1
        rd=[0,0];sd=[0,0];rd[i]=t;rd[1-i]=w;sd[i]=u;sd[1-i]=w
        exact=tuple(z[j]+p**(k-1)*sd[j] for j in (0,1))
        check_stop(co,r0,s0,p,k,h,cert,exact)
        x,y=(z[j]+p**(k-1)*rd[j] for j in (0,1))
        S=schur(T(P,FIXED,co,r0+L*x,s0+L*y,m),cert,m)
        assert np.all(S==0)
        stops[k]=exact;steps.append({'k':k,'root_digit':rd,'stop_digit':sd})
        counts['exact_biaxial_lift_steps']+=1
    return stops,steps

def check_full(P,abcd,r,s,p,e,h):
    M=two_word(P,abcd,r,s,p**(e+1))
    if e:
        assert local_smith(M.tolist(),p,e+1)==[0]*(80-h)+[e]*h+[None]*40
    else:
        assert h==0 and rank_mod(M,p)==80

def recover(P,abcd,co,r,s,p,k,x,active):
    m=p**k;M=two_word(P,abcd,r,s,m);y=M@x%m
    ins,outs=co['ins'],co['outs'];A=M[np.ix_(outs,ins)];rhs=y[outs]
    if active:
        E=np.eye(80,dtype=dtype_for(m))[COMMON,:]
        anchor=np.array([(x[ins[j]]-x[co['roota'][ins[j]]])%m for j in COMMON],dtype=dtype_for(m))
        A=np.concatenate((A,E));rhs=np.concatenate((rhs,anchor));rs,cs=pivots(A,p)
        assert len(rs)==len(cs)==80;A=A[rs,:];rhs=rhs[rs]
    sol=solve(A,rhs[:,None],m)[:,0];ans=np.array([x[co['roota'][j]] for j in range(120)],dtype=dtype_for(m))
    ans[ins]=(ans[ins]+sol)%m;assert np.array_equal(ans,x)
    return M,y,ans

def ambiguity(co,r,s,p,e,k,cert,rng):
    m=p**k;Tm=T(P,FIXED,co,r,s,m);A,B,C,D=blocks(Tm,cert);h=len(cert['cc'])
    V=np.zeros((80,h),dtype=dtype_for(m));V[cert['cc'],:]=np.eye(h,dtype=dtype_for(m));V[cert['cs'],:]=-solve(A,B,m)%m
    alpha=np.array([rng.randrange(p**min(e,k)) for _ in range(h)],dtype=dtype_for(m))
    if not np.any(alpha):alpha[0]=1
    delta=np.zeros(120,dtype=dtype_for(m));delta[co['ins']]=p**max(0,k-e)*(V@alpha)%m
    assert np.any(delta) and np.all(two_word(P,FIXED,r,s,m)@delta%m==0)
    return delta

def literal_integer(r,s):
    a,b,d,c=FIXED;M=np.eye(120,dtype=object)
    for g,k in ((a,1),(b,r),(d,s),(c,1)):
        idx=np.array(perm_inv(P[g]))
        for _ in range(k):M=M[idx]-M
    q=1000000007
    assert np.array_equal(M%q,two_word(P,FIXED,r,s,q))

def run():
    counts=PERIOD_COUNTS.copy();rng=random.Random(500121)
    a,b,d,c=FIXED;assert [O[g] for g in FIXED]==[3,10,10,3]
    assert P[b][d]!=P[d][b]
    assert perm_power(P[b],5)==Z and perm_power(P[d],5)==Z
    # Distinct cyclic subgroups (not merely an inverse or power of the first comparator).
    bs={I};x=I
    for _ in range(10):x=P[b][x];bs.add(x)
    assert d not in bs
    for r,s in product(range(1,6),repeat=2):
        literal_integer(r,s);counts['literal_sequential_word_checks']+=1
    F=Fast(FIXED);co=coordinates(P,(a,b,c));records={};paths={};alt_paths={};certs={}
    fixed_groups=GG[1];assert 31 in fixed_groups
    for st,((r0,s0),ds,pp) in MODES.items():
        paths[st]={};alt_paths[st]={};certs[st]={};rec={};gt=[]
        for q in fixed_groups:
            assert rank_mod(two_word(P,FIXED,r0,s0,q),q)==80
            counts['guard_prefix_rank_checks']+=1;gt.append({'guard':q,'kind':'base','digits':[0,0]})
        for p,h,(stop,root) in zip(PS,ds,pp):
            assert rank_mod(T(P,FIXED,co,r0,s0,p),p)==80-h
            assert F.defect(p,r0,s0)==h
            counts['base_full_and_parity_rank_checks']+=1
            if h:
                cert,B,Js,i,sc,sym=symmetry2(FIXED,r0,s0,p)
                assert sym['defect']==h;certs[st][p]=cert
                assert (sc[0]+sc[1]*stop[0]+sc[2]*stop[1])%p
                assert (sc[0]+sc[1]*root[0]+sc[2]*root[1])%p==0
                paths[st][p],steps=lift_path(co,r0,s0,p,cert,Js,i,stop,root,12,lambda p,k:0,counts)
                # Test a second path, varying the free-axis digits instead of setting them to zero.
                alt_path,alt_steps=lift_path(co,r0,s0,p,cert,Js,i,stop,root,12 if all(st) else 5,lambda p,k:k+1,counts)
                alt_paths[st][p]=alt_path
                assert alt_path[5]!=paths[st][p][5]
                check_full(P,FIXED,r0+L*alt_path[5][0],s0+L*alt_path[5][1],p,5,h)
                counts['free_axis_alternative_direct_smith_checks']+=1
                sym['canonical_steps']=steps;sym['alternative_steps']=alt_steps
                sym['stop_prefix']=stop;sym['lift_prefix']=root;rec[p]=sym
                counts['symmetry_two_derivative_anchor_certificates']+=1
                if all(sc[1:]):counts['both_derivatives_invertible_certificates']+=1
            else:assert root is None
            for q in GG[p]:
                for kind,xy in [('stop',stop)]+([('lift',root)] if h else []):
                    assert rank_mod(two_word(P,FIXED,r0+L*xy[0],s0+L*xy[1],q),q)==80
                    gt.append({'guard':q,'kind':kind,'digits':xy,'target':p});counts['guard_prefix_rank_checks']+=1
        records[str(st)]={'base':[r0,s0],'defects':ds,'prefixes':dict(zip(PS,pp)),
                          'active_certificates':rec,'guard_tests':gt}
    def schedule(es,alternative=False):
        st=tuple(int(e>0) for e in es);(r0,s0),ds,pp=MODES[st]
        res=[(alt_paths if alternative else paths)[st][p][e] if e else stop for p,e,(stop,_) in zip(PS,es,pp)]
        ms=[p**max(1,e) for p,e in zip(PS,es)]
        x,m=crt([(xy[0],n) for xy,n in zip(res,ms)])
        y,m2=crt([(xy[1],n) for xy,n in zip(res,ms)]);assert m==m2
        r,s=r0+L*x,s0+L*y
        for p,e,h in zip(PS,es,ds):
            check_full(P,FIXED,r,s,p,e,h);counts['direct_target_smith_or_rank_checks']+=1
        for q in GUARDS:
            assert rank_mod(two_word(P,FIXED,r,s,q),q)==80
            counts['direct_guard_rank_checks']+=1
        return {'valuations':es,'depths':[r,s],'selector':[x,y],'selector_modulus':m,'alternative_free_axis_path':alternative}
    cases=list(product(range(3),repeat=4))+[tuple(12*i for i in st) for st in MODES if any(st)]
    cases += [(3,6,9,12),(12,9,6,3),(12,3,9,6),(6,12,3,9)]
    examples=[schedule(es) for es in cases]
    alternate=schedule((12,12,12,12),True)
    assert all(alternate["selector"]) and alternate["depths"]!=next(x for x in examples if x["valuations"]==(12,12,12,12))["depths"]
    # Exact golden quaternion relabeling, recovery from the actual fixed output coordinates.
    Q,QO,QJ=golden_icosians();f=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1));gold=tuple(f[g] for g in FIXED)
    cg={k:[f[i] for i in co[k]] for k in ('roots','ins','outs')}
    cg['roota']={f[i]:f[j] for i,j in co['roota'].items()};cg['rootc']={f[i]:f[j] for i,j in co['rootc'].items()}
    for st,(_,ds,_) in MODES.items():
        es=tuple(2*x for x in st);r,s=next(x for x in examples if x['valuations']==es)['depths']
        for p,e,h in zip(PS,es,ds):
            check_full(Q,gold,r,s,p,e,h);counts['golden_direct_smith_or_rank_checks']+=1
            q=p**3;x=np.array([rng.randrange(q) for _ in range(120)],dtype=dtype_for(q))
            recover(Q,gold,cg,r,s,p,3,x,bool(e));counts['golden_fixed_output_recoveries']+=1
    composite=[]
    for es in ((2,3,4,5),(0,3,4,2)):
        record=schedule(es,all(es));r,s=record['depths'];st=tuple(int(e>0) for e in es)
        ps=PS+(59,);ks=(4,4,5,6,2);mods=[p**k for p,k in zip(ps,ks)];m=int(sp.prod(mods))
        for trial in range(4):
            x0=[rng.randrange(m) for _ in range(120)];loc=[];delta=[]
            for p,k,q,e in zip(ps,ks,mods,es+(0,)):
                x=np.array([v%q for v in x0],dtype=dtype_for(q))
                M,y,ans=recover(P,FIXED,co,r,s,p,k,x,bool(e));loc.append(ans)
                counts['composite_component_recoveries']+=1
                if e:
                    v=ambiguity(co,r,s,p,e,k,certs[st][p],rng)
                    assert np.array_equal(M@((x+v)%q)%q,y)
                    counts['independent_kernel_injections']+=1
                else:v=np.zeros(120,dtype=dtype_for(q))
                delta.append(v)
            out=[crt([(int(v[j]),q) for v,q in zip(loc,mods)])[0] for j in range(120)];assert out==x0
            V=[crt([(int(v[j]),q) for v,q in zip(delta,mods)])[0] for j in range(120)]
            assert any(V) and all(V[j]==0 for j in co['roots'])
            for q in mods:assert np.all(two_word(P,FIXED,r,s,q)@np.array([v%q for v in V],dtype=dtype_for(q))%q==0)
            counts['composite_full_roundtrips_and_kernel_writes']+=1
        composite.append({'schedule':record,'modulus':m,'component_moduli':mods})
    assert all(all(v['scalars'][1:]) for v in records[str((1,1,1,1))]['active_certificates'].values())
    return {'scope':'Fixed noncommuting two-axis (3,10,10,3) word; all 16 activation modes and arbitrary uniform nonnegative valuations at 11,13,19,29; 15 guards; local implicit root graphs and shared 46-coordinate recovery.',
            'counts':dict(counts),'periods':PD,'targets':PS,'guards':GUARDS,'guard_groups':GG,'step':L,
            'fixed_generators':{str(g):{'SL25':G[g],'golden':f[g],'order':O[g]} for g in FIXED},
            'noncommuting_products':[P[b][d],P[d][b]],
            'modes':records,'examples':examples,'alternate_all_active_12':alternate,'composites':composite,
            'additional_nodes':[co['ins'][j] for j in COMMON],
            'golden_additional_nodes':[f[co['ins'][j]] for j in COMMON]}

if __name__=='__main__':
    print(json.dumps(run(),separators=(',',':'),sort_keys=True))

