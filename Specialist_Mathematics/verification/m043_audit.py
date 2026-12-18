#!/usr/bin/env python3
"""M043: native prime emergence, exact pencil, large-prime Smith classification.

Uses published M040--M042 helpers; NumPy integer operations and SymPy exact
Smith, determinant and characteristic-polynomial routines.
"""
from collections import Counter
from itertools import product
import json, random
import numpy as np
import sympy as sp
from m040_audit import compose, identity, perm_power, perm_inv, integer_smith, local_smith
from m041_audit import SL25, golden_icosians
from m042_audit import cycles, rank_mod, golden_label_isomorphism

A5=(1,2,0,3,4);B5=(1,2,3,4,0);C5=(0,1,3,4,2)

def subgroup(P,I,gens):
    H={I};todo=[I]
    for x in todo:
        for g in gens:
            y=P[g][x]
            if y not in H:H.add(y);todo.append(y)
    return H

def native_action5(P,O,I):
    H=None;generators=None
    for i,o in enumerate(O):
        if o!=4:continue
        for j,k in enumerate(O):
            if k!=3:continue
            h=subgroup(P,I,(i,j))
            if len(h)==24:H=h;generators=(i,j);break
        if H is not None:break
    assert H is not None
    labels={};reps=[]
    for i in range(len(P)):
        if i in labels:continue
        k=len(reps);reps.append(i)
        for j in H:labels[P[i][j]]=k
    act=[tuple(labels[row[i]] for i in reps) for row in P]
    assert len(set(act))==60
    a,b,c=(next(i for i,g in enumerate(act) if g==w and O[i]==o)
           for w,o in ((A5,3),(B5,5),(C5,3)))
    return act, generators, sorted(H), (a,b,c)

def mat(g):
    n=len(g);A=np.zeros((n,n),dtype=np.int64)
    A[np.arange(n),np.array(perm_inv(g))]=1
    return A

def transfer(g,h,k):
    """Input augmentation basis for D_g; nonroot output coords of D_k."""
    n=len(g);I=np.eye(n,dtype=np.int64);Pb=mat(h);Dc=mat(k)-I
    S=Pb+Pb.T-2*I
    U=5*I-sum(np.linalg.matrix_power(Pb,j) for j in range(5))
    cols=[];rows=[]
    for cy in cycles(g):
        for v in cy[1:]:
            col=np.zeros(n,dtype=np.int64);col[v]=1;col[cy[0]]=-1;cols.append(col)
    for cy in cycles(k):rows+=cy[1:]
    A=np.array(cols).T
    X=sp.Matrix((Dc@S@A)[rows].tolist())
    Y=sp.Matrix((Dc@U@A)[rows].tolist())
    return X,Y,A,rows

def fibpair(n,m=None):
    a,b=0,1
    for bit in bin(n)[2:]:
        c=a*(2*b-a);d=a*a+b*b
        if bit=='0':a,b=c,d
        else:a,b=d,c+d
        if m:a,b=a%m,b%m
    return a,b

def lucas(n,m=None):
    a,b=fibpair(n,m);x=2*b-a
    return x if m is None else x%m

def factors(n,m=None):
    f,g=fibpair(n,m)
    if n%2==0:
        z=f*lucas(n+1,m);h=7+3*lucas(n-1,m)**2
    else:
        z=lucas(n,m)*g;h=7+15*fibpair(n-1,m)[0]**2
    return (z,h) if m is None else (z%m,h%m)

def exact_coeff(n):
    if n==0:return 0
    if n%2==0:return -5**(n//2)*fibpair(n)[0]
    return 5**((n-1)//2)*lucas(n)

def five_smith(n):
    cn=compose(perm_power(B5,n%5),compose(C5,perm_power(B5,(-n)%5)))
    I=sp.eye(5);M=(sp.Matrix(mat(cn).tolist())-I)*(sp.Matrix(mat(B5).tolist())-I)**(2*n)*(sp.Matrix(mat(A5).tolist())-I)
    z,h=factors(n)
    pred=[5**(n//2),5**((n+1)//2)*z,0,0,0]
    assert integer_smith(M.tolist())==pred
    return pred

def word_mod(P,a,b,c,n,p):
    """Actual modular D_c(n) D_b^(2n) D_a by cyclic polynomial exponentiation."""
    N=len(P[0]);A=np.eye(N,dtype=np.int64)
    A=(A[np.array(perm_inv(P[a]))]-A)%p
    def mul(x,y):
        out=[0]*5
        for i,j in product(range(5),repeat=2):out[(i+j)%5]=(out[(i+j)%5]+x[i]*y[j])%p
        return out
    x=[p-1,1,0,0,0];r=2*n;res=[1,0,0,0,0]
    while r:
        if r&1:res=mul(res,x)
        r//=2;x=mul(x,x)
    acc=np.zeros_like(A);i=identity(N);bi=perm_inv(P[b])
    for co in res:
        acc=(acc+co*A[np.array(i)])%p;i=compose(bi,i)
    cp=compose(perm_power(P[b],n%5),compose(P[c],perm_power(P[b],(-n)%5)))
    return (acc[np.array(perm_inv(cp))]-acc)%p

def vp(x,p):
    assert x
    e=0
    while x%p==0:x//=p;e+=1
    return e

def local_check(P,abc,n,p,K=None):
    if K is None:
        z,h=factors(n);vz,vh=vp(z,p),vp(h,p)
        K=max(vz,vh)+2
    else:
        z,h=factors(n,p**K);assert z and h
        vz,vh=vp(z,p),vp(h,p);assert max(vz,vh)<K
    pred=sorted([0]*72+[vz]*4+[vh]*4)+[None]*40
    assert p**K<10**12
    actual=local_smith(word_mod(P,*abc,n,p**K).tolist(),p,K)
    assert actual==pred,(n,p,vz,vh,Counter(actual))
    return vz,vh

def certificate(P,abc,act,I,counts):
    X,Y,inp,rows=transfer(*(P[i] for i in abc))
    T=-5*X-Y;N=80
    assert X.shape==Y.shape==(N,N)
    dx=int(X.det(method='domain-ge'));dt=int(T.det(method='domain-ge'))
    assert dx==3**14*5**28*7**4
    assert dt==2**12*3**14*5**72
    Z=105*(X.inv()*Y);assert all(t.q==1 for t in Z)
    t=sp.symbols('t')
    expected=t**4*(t+105)**4*(t*t+525*t+55125)**32*(t*t+525*t+78750)**4
    assert Z.charpoly(t).as_expr()==sp.expand(expected)
    K=600*(T.inv()*X);assert all(t.q==1 for t in K)
    f=[t+120,t+150,t*t+420*t+50400,t*t+600*t+72000]
    mult=[4,4,4,32]
    expected=sp.prod(a**b for a,b in zip(f,mult))
    assert K.charpoly(t).as_expr()==sp.expand(expected)
    minimal=sp.Poly(sp.prod(f),t)
    V=sp.zeros(N)
    for co in minimal.all_coeffs():V=V*K+co*sp.eye(N)
    assert V==sp.zeros(N)
    counts["regular_pencil_exact_certificates"]+=5
    # W = augmentation of the 5-point action. Direct 2x2 pencil.
    x,y,_,_=transfer(A5,B5,C5)
    k=600*((-5*x-y).inv()*x)
    assert k.charpoly(t).as_expr()==sp.expand(f[0]*f[1])
    counts["five_point_pencil_exact_certificates"]+=1
    # Integral matrix coefficient maps: pi L=30I, L is equivariant.
    basis=np.zeros((5,4),dtype=np.int64)
    basis[:4,:]=np.eye(4,dtype=np.int64);basis[4,:]=-1
    rho=[(mat(g)@basis)[:4,:] for g in act]
    Q=np.stack([v.reshape(-1) for v in rho],axis=1)
    inv=[perm_inv(p)[I] for p in P]
    L=np.stack([rho[j].T.reshape(-1) for j in inv],axis=0)
    assert np.array_equal(Q@L,30*np.eye(16,dtype=np.int64))
    counts["matrix_coefficient_retraction_checks"]+=1
    for i in range(120):
        D=np.kron(rho[i],np.eye(4,dtype=np.int64))
        assert np.array_equal(L[np.array(perm_inv(P[i]))],L@D)
        assert np.array_equal(Q[:,np.array(P[i])],D@Q)
        counts["matrix_coefficient_equivariance_checks"]+=2
    # Actual uncompressed integer word, remove output P_b^n, restrict.
    a,b,c=abc;Id=np.eye(120,dtype=np.int64);Da=mat(P[a])-Id;Pb=mat(P[b])
    for n in range(1,11):
        u,v=exact_coeff(n),-exact_coeff(n-1)
        M=(mat(P[c])-Id)@np.linalg.matrix_power(Pb-Id,2*n)
        M=np.linalg.matrix_power(Pb.T,n)@((mat(compose(perm_power(P[b],n%5),compose(P[c],perm_power(P[b],(-n)%5))))-Id)@np.linalg.matrix_power(Pb-Id,2*n))
        actual=sp.Matrix((M@inp)[rows].tolist());pred=u*X+v*Y
        assert actual==pred
        z,h=factors(n)
        assert int(actual.det(method='domain-ge'))==3**14*5**(40*n-12)*(z*h)**4
        counts["direct_regular_pencil_and_determinant_checks"]+=1
    return {"det_X_factorization":{"3":14,"5":28,"7":4},
            "det_T2_factorization":{"2":12,"3":14,"5":72},
            "K_charpoly_factor_degrees":[1,1,2,2],"K_charpoly_multiplicities":mult,
            "squarefree_product_annihilates_K":True,
            "resultant_factorizations":{
                f"{i},{j}":{str(k):int(v) for k,v in sp.factorint(abs(sp.resultant(f[i],f[j],t))).items()}
                for i in range(4) for j in range(i+1,4)},
            "quadratic_discriminants":[int(sp.discriminant(a,t)) for a in f[2:]]}

def run():
    rng=random.Random(430121);counts=Counter();G,P,O,J,I=SL25()
    act,hgens,H,abc=native_action5(P,O,I)
    cert=certificate(P,abc,act,I,counts)
    for n in list(range(1,161))+[256,511,512,999,1000]:
        five_smith(n);counts["five_point_direct_integer_smith_checks"]+=1
    regular_examples={}
    for n in list(range(1,31))+[rng.randrange(31,1200) for _ in range(10)]:
        for p in (7,11,13,17,19,23):
            a,b=local_check(P,abc,n,p);counts["regular_direct_local_smith_checks"]+=1
            if n in (1,2,3,4) and a+b:regular_examples[f"n={n},p={p}"]=[a,b]
    # Check every p>5 up to 1500; both adaptive and fixed third generator.
    tested=[int(p) for p in sp.primerange(7,1501)];targets={}
    for p in tested:
        chi=1 if pow(5,(p-1)//2,p)==1 else -1
        n=p-chi
        for d in (n,5*n):
            assert fibpair(d,p)[0]==0
            assert factors(d,p)[1]!=0
            assert rank_mod(word_mod(P,*abc,d,p),p)==76
            counts["universal_prime_direct_regular_rank_checks"]+=1
        if p in (7,13,101,1009):
            targets[str(p)]={"n":n,"adaptive_middle_depth":2*n,"fixed_middle_depth":10*n,"rank_mod_p":76}
    # Higher prescribed powers with fixed generators; exact local Smith through
    # a precision above actual finite valuation, no huge integer word expansion.
    higher=[]
    for p in (7,11,13,17,19,23,29,31):
        chi=1 if pow(5,(p-1)//2,p)==1 else -1
        for e in (2,3):
            n=5*(p-chi)*p**(e-1)
            vz,vh=local_check(P,abc,n,p,K=e+2)
            assert vz>=e and vh==0
            counts["targeted_prime_power_direct_regular_smith_checks"]+=1
            higher.append({"p":p,"target":e,"n":n,"middle_depth":2*n,"vZ":vz,"vH":vh})
    # Native golden coordinate carrier, independently realize the same elements.
    Q,QO,QJ=golden_icosians();f=golden_label_isomorphism(P,O,I,Q,QO,QO.index(1));gold=tuple(f[i] for i in abc)
    for n in range(1,9):
        for p in (7,11,13,19):
            local_check(Q,gold,n,p);counts["golden_direct_local_smith_checks"]+=1
    for p in tested[:32]:
        n=5*(p-(1 if pow(5,(p-1)//2,p)==1 else -1))
        assert rank_mod(word_mod(Q,*gold,n,p),p)==76
        counts["golden_universal_prime_rank_checks"]+=1
    return {"counts":dict(counts),"carrier":{"SL25_elements":[G[i] for i in abc],
             "SL25_sorted_indices":abc,"golden_sorted_vertex_indices":gold,
             "index5_subgroup_generators":[G[i] for i in hgens],
             "index5_subgroup_order":len(H)},
            "pencil_certificate":cert,"regular_local_examples_vZ_vH":regular_examples,
            "prime_target_examples":targets,"targeted_prime_powers":higher,
            "number_of_distinct_tested_primes":len(tested),"max_tested_prime":max(tested),
            "scope":"Exact proof for all n and p>5; finite pencil certificates; tests only exercise listed samples. Individual small-prime Smith exponents not classified."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
