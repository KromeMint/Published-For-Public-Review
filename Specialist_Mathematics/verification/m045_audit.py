#!/usr/bin/env python3
"""M045: native guarded 13-adic depth lift. Exact integer / modular audit."""
from collections import Counter
from math import gcd,lcm
import json,random
import numpy as np
import sympy as sp
from m040_audit import identity,compose,perm_inv,local_smith,integer_smith
from m041_audit import SL25,golden_icosians
from m042_audit import cycles,rank_mod,golden_label_isomorphism,product_matrix
from m043_audit import mat

p=13

def dtype_for(m):return object if m>10**8 else np.int64

def mul(a,b,m):
    N=len(a);out=[0]*N
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[(i+j)%N]=(out[(i+j)%N]+x*y)%m
    return out

def power(r,m,N=10):
    a=[1]+[0]*(N-1);b=[m-1,1]+[0]*(N-2)
    while r:
        if r&1:a=mul(a,b,m)
        r//=2;b=mul(b,b,m)
    return a

def period(q,N=10):
    E=[-pow(N,-1,q)%q]*N;E[0]=(E[0]+1)%q
    bound=int(q**int(sp.n_order(q,N))-1)
    assert power(bound,q,N)==E
    d=bound
    for ell in sp.factorint(bound):
        while d%ell==0 and power(d//ell,q,N)==E:d//=ell
    assert power(d,q,N)==E
    assert all(power(d//ell,q,N)!=E for ell in sp.factorint(d))
    return d

def word(P,abc,r,m):
    a,b,c=abc;N=len(P[0]);M=np.eye(N,dtype=dtype_for(m))
    M=M[np.array(perm_inv(P[a]))]-M
    out=np.zeros_like(M);bi=perm_inv(P[b]);i=identity(N)
    for coef in power(r,m):
        out=(out+coef*M[np.array(i)])%m;i=compose(bi,i)
    return (out[np.array(perm_inv(P[c]))]-out)%m

def coordinates(P,abc):
    a,b,c=abc;ca=cycles(P[a]);cy=cycles(P[c])
    ins=[i for cyc in ca for i in cyc[1:]]
    outs=[i for cyc in cy for i in cyc[1:]]
    return {"ins":ins,"outs":outs,"roots":[cyc[0] for cyc in ca],
            "roota":{i:cyc[0] for cyc in ca for i in cyc},
            "rootc":{i:cyc[0] for cyc in cy for i in cyc}}

def transfer(P,abc,r,m,co):
    return word(P,abc,r,m)[np.ix_(co["outs"],co["ins"])]

def pivots(A,q):
    A=np.array(A%q,dtype=np.int64);r=0;piv=[];rows=list(range(A.shape[0]))
    for j in range(A.shape[1]):
        ids=np.flatnonzero(A[r:,j])
        if not len(ids):continue
        i=r+ids[0];A[[r,i]]=A[[i,r]];rows[r],rows[i]=rows[i],rows[r]
        A[r,j:]=A[r,j:]*pow(int(A[r,j]),-1,q)%q
        A[r+1:,j:]=(A[r+1:,j:]-A[r+1:,j,None]*A[r,j:])%q
        piv.append(j);r+=1
        if r==A.shape[0]:break
    return rows[:r],piv

def solve(A,B,m):
    A=np.concatenate((A,B),axis=1).astype(dtype_for(m))%m;n=len(A)
    for j in range(n):
        i=next(i for i in range(j,n) if gcd(int(A[i,j]),m)==1)
        A[[j,i]]=A[[i,j]]
        A[j,j:]=A[j,j:]*pow(int(A[j,j]),-1,m)%m
        x=A[:,j].copy();x[j]=0
        A[:,j:]=(A[:,j:]-x[:,None]*A[j,j:])%m
    return A[:,n:]

def blocks(T,cert):
    rs,cs,rr,cc=(cert[k] for k in ("rs","cs","rr","cc"))
    return (T[np.ix_(rs,cs)],T[np.ix_(rs,cc)],T[np.ix_(rr,cs)],T[np.ix_(rr,cc)])

def schur(T,cert,m):
    A,B,C,D=blocks(T,cert)
    return (D-C@solve(A,B,m))%m

def symmetry_certificate(P,abc,I,co):
    T=transfer(P,abc,1,p,co);rs,cs=pivots(T,p)
    rr=[j for j in range(80) if j not in rs];cc=[j for j in range(80) if j not in cs]
    assert len(rs)==len(cs)==74
    cert={"rs":rs,"cs":cs,"rr":rr,"cc":cc}
    A,B,C,D=blocks(T,cert)
    K=np.zeros((80,6),dtype=np.int64);K[cc,:]=np.eye(6,dtype=np.int64);K[cs,:]=-solve(A,B,p)%p
    Q=np.zeros((6,80),dtype=np.int64);Q[:,rr]=np.eye(6,dtype=np.int64);Q[:,rs]=-solve(A.T,C.T,p).T%p
    assert np.all(T@K%p==0) and np.all(Q@T%p==0)
    ins,outs=co["ins"],co["outs"]
    I0=np.eye(120,dtype=np.int64)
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
        for i in range(36):
            V=np.zeros((6,6),dtype=np.int64);V.flat[i]=1
            E.append((V@hk-hc@V).reshape(-1)%p)
        equations.extend(np.array(E).T.tolist());actions.append((hk,hc))
    rank=rank_mod(equations,p);assert rank==35
    # Verify the chosen right multipliers generate the full native group.
    seen={I};todo=[I]
    for j in todo:
        for h in abc:
            k=P[h][j]
            if k not in seen:seen.add(k);todo.append(k)
    assert len(seen)==120
    return cert,actions,{"hom_equation_rank":rank,"hom_dimension":36-rank,
         "right_kernel_actions":[x.tolist() for x,y in actions],
         "right_cokernel_actions":[y.tolist() for x,y in actions],
         "pivot_rows":rs,"pivot_columns":cs,"additional_nodes":[ins[j] for j in cc]}

def lift(P,abc,co,cert,actions,L,levels):
    assert L%p and L%period(p)==0
    S0=schur(transfer(P,abc,1,p*p,co),cert,p*p)
    S1=schur(transfer(P,abc,1+L,p*p,co),cert,p*p)
    assert np.all(S0%p==0) and np.all(S1%p==0)
    base=S0//p;D=(S1//p-base)%p
    assert rank_mod(D,p)==6
    for hk,hc in actions:assert np.all((D@hk-hc@D)%p==0)
    r=1;digits=[];examples=[]
    for k in range(1,levels+1):
        q=p**(k+1)
        E=schur(transfer(P,abc,r,q,co),cert,q)
        assert np.all(E%p**k==0)
        beta=E//p**k
        assert any(np.all((beta-t*D)%p==0) for t in range(p))
        ts=[t for t in range(p) if np.all((beta+t*D)%p==0)]
        assert len(ts)==1;t=ts[0];digits.append(t)
        # Take first nonlifting digit, so exact e and least depth in this phase.
        stop=0 if t else 1
        rex=r+L*p**(k-1)*stop
        Eex=schur(transfer(P,abc,rex,q,co),cert,q)
        assert np.all(Eex%p**k==0) and rank_mod(Eex//p**k,p)==6
        rn=r+L*p**(k-1)*t
        assert np.all(schur(transfer(P,abc,rn,q,co),cert,q)==0)
        examples.append({"e":k,"least_exact_depth":rex,"least_at_least_depth":r,"lifting_digit":t})
        r=rn
    return {"L":L,"derivative":D.tolist(),"base_obstruction":base.tolist(),"digits":digits,"examples":examples}

def check_local(P,abc,r,e):
    q=p**(e+1)
    actual=local_smith(word(P,abc,r,q).tolist(),p,e+1)
    assert actual==[0]*74+[e]*6+[None]*40

def recover(P,abc,r,co,cert,q,x,active):
    M=word(P,abc,r,q);y=M@x%q;ins,outs=co["ins"],co["outs"]
    T=M[np.ix_(outs,ins)]
    if active:
        cc=cert["cc"];A=np.concatenate((T[cert["rs"],:],np.eye(80,dtype=dtype_for(q))[cc,:]))
        d=np.array([(x[ins[j]]-x[co["roota"][ins[j]]])%q for j in cc],dtype=dtype_for(q))
        rhs=np.concatenate((y[outs][cert["rs"]],d))
    else:A=T;rhs=y[outs]
    sol=solve(A,rhs[:,None],q)[:,0]
    answer=np.array([x[co["roota"][i]] for i in range(120)],dtype=dtype_for(q))
    answer[ins]=(answer[ins]+sol)%q
    assert np.array_equal(answer,x)
    return M,y,answer

def ambiguity(P,abc,r,e,k,co,cert,rng):
    q=p**k;T=transfer(P,abc,r,q,co);A,B,C,D=blocks(T,cert)
    V=np.zeros((80,6),dtype=dtype_for(q));V[cert["cc"],:]=np.eye(6,dtype=dtype_for(q));V[cert["cs"],:]=-solve(A,B,q)%q
    z=np.array([rng.randrange(p**min(e,k)) for _ in range(6)],dtype=dtype_for(q))
    delta=np.zeros(120,dtype=dtype_for(q));delta[co["ins"]]=p**max(0,k-e)*(V@z)%q
    M=word(P,abc,r,q)
    assert np.all(M@delta%q==0)
    assert np.array_equal(delta[np.array(co["ins"])[cert["cc"]]],p**max(0,k-e)*z)
    return delta

def run():
    rng=random.Random(450121);counts=Counter()
    G,P,O,J,I=SL25();abc=(77,97,116);assert [O[i] for i in abc]==[3,10,3]
    baseline=integer_smith(product_matrix([P[i] for i in abc]).tolist())
    assert Counter(baseline)=={0:40,1:66,3:8,39:2,936:4};counts["baseline_independent_integer_smith"]+=1
    co=coordinates(P,abc);cert,actions,hom=symmetry_certificate(P,abc,I,co);counts["symmetry_certificates"]+=1
    primes=[int(q) for q in sp.primerange(7,80)]
    periods={q:period(q) for q in primes};counts["exact_period_certificates"]+=len(primes)
    assert periods[13]==1680 and periods[29]==280
    guards=[q for q in primes if q!=p and periods[q]%p!=0]
    L2=lcm(periods[p],*(periods[q] for q in guards))
    assert L2==1767719257920
    L1=lcm(periods[p],periods[29])
    def pfree(d):
        while d%p==0:d//=p
        return d
    allguards=[q for q in primes if q!=p]
    L3=lcm(periods[p],*(pfree(periods[q]) for q in allguards))
    assert L3==5303157773760 and all(L3*p%periods[q]==0 for q in allguards)
    lifts=[]
    for L,gs in ((L1,[29]),(L2,guards),(L3,allguards)):
        z=lift(P,abc,co,cert,actions,L,12);z["guards"]=gs;counts["p_adic_lift_steps"]+=12
        for ex in z["examples"]:
            r,e=ex["least_exact_depth"],ex["e"]
            check_local(P,abc,r,e);counts["direct_high_depth_local_smith_checks"]+=1
            for q in gs:
                assert rank_mod(word(P,abc,r,q),q)==80
                counts["guard_direct_rank_checks"]+=1
        # Independent arbitrary depth samples on prescribed nonlifting residues.
        for k in range(1,13):
            theta=sum(d*p**i for i,d in enumerate(z["digits"][:k-1]))
            for _ in range(2):
                t=rng.choice([i for i in range(p) if i!=z["digits"][k-1]])
                s=theta+t*p**(k-1)+rng.randrange(0,100)*p**k
                depth=1+L*s
                check_local(P,abc,depth,k)
                counts["arbitrary_phase_direct_local_smith_checks"]+=1
        if L==L3:
            r2=1+L*z["digits"][0]
            assert z["digits"][0]==10
            for q in gs:
                assert rank_mod(word(P,abc,r2,q),q)==80
                counts["full_guard_prefix_certificates"]+=1
            z["full_guard_prefix_depth"]=r2
        lifts.append(z)
    # Direct coordinate roundtrips, exact ambiguity injections and guard recovery.
    r=lifts[0]["examples"][2]["least_exact_depth"];e=3
    for k in (1,3,5):
        q=p**k
        for _ in range(3):
            x=np.array([rng.randrange(q) for i in range(120)],dtype=dtype_for(q))
            M,y,_=recover(P,abc,r,co,cert,q,x,True)
            counts["native_coordinate_recoveries"]+=1
            d=ambiguity(P,abc,r,e,k,co,cert,rng)
            assert np.array_equal(M@((x+d)%q)%q,y)
            counts["native_ambiguity_injections"]+=1
    # Composite known-component register.
    q1,q2=p**5,29**2;mod=q1*q2
    for _ in range(5):
        state=np.array([rng.randrange(mod) for i in range(120)],dtype=np.int64)
        _,_,a=recover(P,abc,r,co,cert,q1,state%q1,True)
        _,_,b=recover(P,abc,r,co,cert,q2,state%q2,False)
        merged=(a+q1*((b-a)*pow(q1,-1,q2)%q2))%mod
        assert np.array_equal(merged,state)
        counts["composite_coordinate_roundtrips"]+=1
    # Independent native golden regular action and transported anchors.
    Q,QO,QJ=golden_icosians();f=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1))
    gold=tuple(f[i] for i in abc)
    cg={k:[f[i] for i in co[k]] for k in ("roots","ins","outs")}
    cg["roota"]={f[i]:f[j] for i,j in co["roota"].items()}
    cg["rootc"]={f[i]:f[j] for i,j in co["rootc"].items()}
    for e0 in (1,3,6,10,12):
        depth=lifts[0]["examples"][e0-1]["least_exact_depth"]
        check_local(Q,gold,depth,e0);assert rank_mod(word(Q,gold,depth,29),29)==80
        counts["golden_high_depth_direct_smith_and_guard_checks"]+=1
    for q,active in ((p**4,True),(29**2,False)):
        for _ in range(3):
            x=np.array([rng.randrange(q) for i in range(120)],dtype=dtype_for(q))
            recover(Q,gold,r,cg,cert,q,x,active)
            counts["golden_coordinate_recoveries"]+=1
    return {"counts":dict(counts),"word":{"orders":[3,10,3],"SL25_elements":[G[i] for i in abc],
            "golden_indices":gold},"periods":periods,"symmetry_certificate":hom,
            "golden_additional_nodes":[cg["ins"][i] for i in cert["cc"]],
            "roots":co["roots"],"phase_lifts":lifts,"composite_modulus":mod,
            "scope":"All positive depths in either certified progression; exact arbitrary valuation; no literal tick speed-up or factorization claim."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
