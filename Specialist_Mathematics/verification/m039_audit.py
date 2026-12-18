#!/usr/bin/env python3
"""M039 independent exact mixed-order multistride audit.

Python 3 standard library; use --sympy for extra integral Smith checks.
Prediction uses truncated polynomial ideals and p-colon peeling only.
The independent controls use full stacked cyclic-shift matrices.
"""
from collections import Counter
from functools import reduce
from itertools import product
from math import comb,gcd,lcm
import argparse,json,random

def v_p(x,p):
    if x==0: return None
    e=0
    while x%p==0:
        x//=p;e+=1
    return e

def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            s=0
            while n%p==0: n//=p;s+=1
            yield p,s
        p+=1
    if n>1: yield n,1

def normalize(N,pairs):
    g=reduce(gcd,(s for s,r in pairs),N)
    return g,N//g,[(s//g,r) for s,r in pairs]

def ladder(n,pairs):
    g=n;out=[]
    for r in sorted({r for s,r in pairs}):
        d=reduce(gcd,(s for s,rr in pairs if rr==r),g)
        if d!=g:
            out.append((d,r));g=d
        if g==1: break
    return out

def h_field(n,p,uv):
    if n==1:return 1
    return min([p**(v_p(n,p) or 0)]+[r*p**(v_p(u,p) or 0) for u,r in uv])

def mul(f,g,w,M):
    c=[0]*w
    for i,x in enumerate(f[:w]):
        if x:
            for j,y in enumerate(g[:w-i]):
                if y:c[i+j]=(c[i+j]+x*y)%M
    return c

def power(f,r,w,M):
    a=[1]+[0]*(w-1)
    while r:
        if r&1:a=mul(a,f,w,M)
        f=mul(f,f,w,M);r//=2
    return a

def ord_mod(f,p,w):
    return next((i for i,a in enumerate(f) if a%p),w)

def unit_inverse(f,m,p):
    assert f[0]%p
    z=[pow(f[0],-1,p)]
    for j in range(1,m):
        z.append(-z[0]*sum(f[i]*z[j-i] for i in range(1,min(j+1,len(f))))%p)
    return z

def peel(gens,w,p,K):
    """Return h_j = count of exponents >= j+1, until h=0.

    At each iteration work modulo p^(remaining), one digit is lost in a
    certified exact division. h=w means every generator is p-divisible.
    """
    M=p**(K+1)
    gens=[[x%M for x in f] for f in gens]
    ranks=[]
    for j in range(K+1):
        h=min(ord_mod(f,p,w) for f in gens)
        if ranks:assert h<=ranks[-1]
        if h==0:return ranks
        ranks.append(h)
        assert M>p
        M2=M//p
        if h==w:
            assert all(x%p==0 for f in gens for x in f)
            gens=[[x//p for x in f] for f in gens]
        else:
            i=next(i for i,f in enumerate(gens) if ord_mod(f,p,w)==h)
            f=gens[i]
            inv=unit_inverse([x%p for x in f[h:]],w-h,p)
            piv=mul(f,inv,w,M)
            assert [x%p for x in piv]==[int(k==h) for k in range(w)]
            nxt=[ [x%M2 for x in piv] ]
            for k,q in enumerate(gens):
                if k==i:continue
                quot=[x%p for x in q[h:]]
                t=mul(quot,piv,w,M)
                d=[(x-y)%M for x,y in zip(q,t)]
                assert all(x%p==0 for x in d)
                nxt.append([x//p for x in d])
            tail=[0]*(w-h)+piv[:h]
            assert all(x%p==0 for x in tail)
            nxt.append([x//p for x in tail])
            gens=nxt
        # Remove exactly zero residues; they cannot affect later digits.
        gens=[f for f in gens if any(f)] or [[0]*w]
        M=M2
    raise AssertionError("exceeded single-comparative exponent bound")

def profile(n,uv,p):
    """Per reduced cycle, local polynomial calculation."""
    a=v_p(n,p) or 0
    if a==0:return [],0,[]
    R=min(r for u,r in uv if u%p)
    w=R-1
    if not w:return [],0,[]
    K=a-1+(w+p-2)//(p-1)
    M=p**(K+1)
    def C(b):
        return [comb(p**b,i+1)%M if i+1<=p**b else 0 for i in range(w)]
    gens=[C(a)]
    # Prune same valuation to its lowest order, and nested divisible blocks.
    best=R
    for b in sorted({v_p(u,p) or 0 for u,r in uv}):
        if b==0 or b>=a:continue
        r=min(r for u,r in uv if (v_p(u,p) or 0)==b)
        if r>=best:continue
        best=r
        if r-1>=w:continue
        f=power(C(b),r,w,M)
        gens.append([0]*(r-1)+f[:w-(r-1)])
    hs=peel(gens,w,p,K)
    e=[]
    for j,h in enumerate(hs,1):
        next_h=hs[j] if j<len(hs) else 0
        e.extend([j]*(h-next_h))
    assert len(e)==h_field(n,p,uv)-1
    return e,w,hs

def predict(N,pairs):
    g,n,uv=normalize(N,pairs)
    d=[1]*(N-g)
    profiles={}
    for p,a in factors(n):
        e,w,hs=profile(n,uv,p)
        er=sorted(e*g)
        pad=[0]*(N-g-len(er))+er
        d=[x*p**j for x,j in zip(d,pad)]
        profiles[p]=(e,w,hs)
    return d+[0]*g,profiles

def stack(N,pairs):
    a=[]
    for s,r in pairs:
        coeff=[0]*N
        for j in range(r+1):
            coeff[(s*j)%N]+=(-1)**(r-j)*comb(r,j)
        a.extend([[coeff[(j-i)%N] for j in range(N)] for i in range(N)])
    return a

def local_smith(A,p,K):
    M=p**K
    A=[[x%M for x in row] for row in A]
    nr=len(A);nc=len(A[0]);out=[]
    for k in range(min(nr,nc)):
        pos=None;minimum=K
        for i in range(k,nr):
            for j in range(k,nc):
                e=v_p(A[i][j],p)
                if e is not None and e<minimum:
                    minimum=e;pos=i,j
                    if not e:break
            if minimum==0:break
        if pos is None:out.extend([K]*(min(nr,nc)-k));break
        i,j=pos;A[k],A[i]=A[i],A[k]
        for row in A:row[k],row[j]=row[j],row[k]
        d=p**minimum
        modu=M//d;inv=pow(A[k][k]//d,-1,modu)
        for i in range(k+1,nr):
            assert A[i][k]%d==0
            q=(A[i][k]//d)*inv%modu
            if q:
                for j in range(k+1,nc):A[i][j]=(A[i][j]-q*A[k][j])%M
            A[i][k]=0
        out.append(minimum)
    assert out==sorted(out)
    return out

def integer_smith(A):
    from sympy import Matrix,ZZ
    from sympy.matrices.normalforms import smith_normal_form
    S=smith_normal_form(Matrix(A),domain=ZZ)
    return [abs(int(S[i,i])) for i in range(min(S.rows,S.cols))]

def modular_solve(A,b,p):
    """Full column rank required; exact field Gaussian solve or rejection."""
    M=[[x%p for x in row]+[y%p] for row,y in zip(A,b)]
    N=len(M[0])-1;r=0;pivots=[]
    for j in range(N):
        i=next((i for i in range(r,len(M)) if M[i][j]),None)
        if i is None:continue
        M[r],M[i]=M[i],M[r];u=pow(M[r][j],-1,p)
        M[r]=[x*u%p for x in M[r]]
        for k in range(len(M)):
            if k!=r and M[k][j]:
                u=M[k][j];M[k]=[(x-u*y)%p for x,y in zip(M[k],M[r])]
        pivots.append(j);r+=1
    if any(not any(row[:-1]) and row[-1] for row in M):return None
    assert len(pivots)==N
    out=[0]*N
    for i,j in enumerate(pivots):out[j]=M[i][-1]
    return out

def matvec(A,x):return [sum(a*b for a,b in zip(row,x)) for row in A]

def decode(A,y,p,k):
    N=len(A[0]);x=[0]*N
    for i in range(k):
        pp=p**i
        b=[]
        for a,z in zip(matvec(A,x),y):
            d=z-a
            assert d%pp==0
            b.append(d//pp%p)
        u=modular_solve(A,b,p)
        if u is None:return None
        x=[a+pp*v for a,v in zip(x,u)]
    return x

def trim(a,p):
    a=[v%p for v in a]
    while a and a[-1]==0:a.pop()
    return a

def poly_add(a,b,p,sign=1):
    return trim([(a[i] if i<len(a) else 0)+sign*(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))],p)

def poly_mul(a,b,p):
    if not a or not b:return []
    return trim(mul(a,b,len(a)+len(b)-1,p),p)

def poly_divrem(a,b,p):
    a=trim(a,p);b=trim(b,p)
    assert b
    q=[0]*max(0,len(a)-len(b)+1);inv=pow(b[-1],-1,p)
    while a and len(a)>=len(b):
        j=len(a)-len(b);z=a[-1]*inv%p;q[j]=z
        a=poly_add(a,[0]*j+[z*v%p for v in b],p,-1)
    return trim(q,p),a

def poly_xgcd(a,b,p):
    a=trim(a,p);b=trim(b,p)
    x,y,u,v=[1],[],[],[1]
    while b:
        q,c=poly_divrem(a,b,p)
        a,b=b,c
        x,u=u,poly_add(x,poly_mul(q,u,p),p,-1)
        y,v=v,poly_add(y,poly_mul(q,v,p),p,-1)
    s=pow(a[-1],-1,p)
    return trim([s*z for z in a],p),trim([s*z for z in x],p),trim([s*z for z in y],p)

def cyclic_poly(n,u,r,p):
    row=[0]*n
    for j in range(r+1):row[(u*j)%n]+=(-1)**(r-j)*comb(r,j)
    return trim(row,p)

def certificate(n,uv,p):
    d=[p-1]+[0]*(n-1)+[1];cs=[[1]]
    for u,r in uv:
        d,a,b=poly_xgcd(d,cyclic_poly(n,u,r,p),p)
        cs=[poly_mul(c,a,p) for c in cs]+[b]
    h=h_field(n,p,uv)
    want=trim([(-1)**(h-j)*comb(h,j) for j in range(h+1)],p)
    assert d==want
    return h,cs[1:]

def apply_poly(f,x,p):
    return [sum(v*x[(i+j)%len(x)] for j,v in enumerate(f))%p for i in range(len(x))]

def native_evaluate(x,pairs,mod):
    N=len(x)
    return [sum((-1)**(r-j)*comb(r,j)*x[(i+j*s)%N] for j in range(r+1))%mod for s,r in pairs for i in range(N)]

def native_field(N,pairs,values,anchors,p,cert):
    g,n,uv=normalize(N,pairs);h,cs=cert
    x=[0]*N
    for c in range(g):
        ys=[[values[i*N+c+j*g]%p for j in range(n)] for i in range(len(pairs))]
        z=[0]*n
        for poly,y in zip(cs,ys):
            z=[(a+b)%p for a,b in zip(z,apply_poly(poly,y,p))]
        w=list(anchors[c*h:(c+1)*h])
        for i in range(n-h):
            w.append((z[i]-sum((-1)**(h-j)*comb(h,j)*w[i+j] for j in range(h)))%p)
        assert len(w)==n
        for j,v in enumerate(w):x[c+j*g]=v
    if native_evaluate(x,pairs,p)!=[v%p for v in values]:return None
    return x

def native_decode(N,pairs,y,p,k):
    g,n,uv=normalize(N,pairs);cert=certificate(n,uv,p)
    h=cert[0];ids=[c+j*g for c in range(g) for j in range(h)]
    x=[0]*N
    for l in range(k):
        pp=p**l
        values=native_evaluate(x,pairs,p**k)+[x[i] for i in ids]
        diffs=[(v-w)%(p**k) for v,w in zip(y,values)]
        assert all(d%pp==0 for d in diffs)
        diff=[d//pp%p for d in diffs]
        u=native_field(N,pairs,diff[:-len(ids)],diff[-len(ids):],p,cert)
        if u is None:return None
        x=[a+pp*v for a,v in zip(x,u)]
    return x

def check(N,pairs,use_sympy=False):
    g,n,uv=normalize(N,pairs)
    A=stack(N,pairs)
    snf,profiles=predict(N,pairs)
    red=ladder(n,uv)
    assert n==1 or red[-1][0]==1
    local=0
    for p in set([2,3,5,7]+[p for p,a in factors(N)]):
        a=v_p(n,p) or 0
        R=min(r for u,r in uv if u%p) if a else 1
        K=max(1,a-1+(R-1+p-2)//(p-1)+1)
        actual=local_smith(A,p,K)
        want=[v_p(x,p) if x else K for x in snf]
        assert actual==want,(N,pairs,p,actual,want)
        rank=sum(e==0 for e in actual)
        assert rank==N-g*h_field(n,p,uv)
        local+=1
    gi=reduce(gcd,(u for u,r in uv if r==1),n)
    assert all(x in (0,1) for x in snf)==(gi==1)
    if use_sympy:
        assert integer_smith(A)==snf,(N,pairs,snf,integer_smith(A))
        # Independent Smith of the exact gcd-by-order ladder after cycle reduction.
        if n>1:assert integer_smith(stack(n,red))==predict(n,uv)[0]
    return local

def run(sym):
    rng=random.Random(391827)
    counts=Counter()
    for N in range(2,13):
        for s,t in product(range(1,N+1),repeat=2):
            for r,z in ((1,2),(2,3),(3,5)):
                counts["full_stack_prime_component_checks"]+=check(N,[(s,r),(t,z)])
                counts["exhaustive_two_block_cases"]+=1
    for _ in range(270):
        N=rng.randint(2,46)
        pairs=[(rng.randint(1,2*N),rng.randint(1,14)) for _ in range(rng.randint(2,5))]
        counts["full_stack_prime_component_checks"]+=check(N,pairs)
        counts["random_multiblock_cases"]+=1
    # Include targeted deeper singular p-power clocks and high orders.
    for N in (16,27,32,36,60,81):
        for s,t in ((2,1),(3,1),(4,3),(6,5)):
            for r,z in ((2,8),(3,12),(5,17)):
                counts["full_stack_prime_component_checks"]+=check(N,[(s,r),(t,z)])
                counts["targeted_prime_power_cases"]+=1
    if sym:
        for _ in range(180):
            N=rng.randint(2,15)
            pairs=[(rng.randint(1,N),rng.randint(1,8)) for _ in range(rng.randint(2,4))]
            counts["full_stack_prime_component_checks"]+=check(N,pairs,True)
            counts["independent_integer_smith_cases"]+=1
    for _ in range(160):
        N=rng.randint(2,22);pairs=[(rng.randint(1,N),rng.randint(1,7)) for _ in range(3)]
        g,n,uv=normalize(N,pairs)
        p=rng.choice([2,3,5,7]);k=rng.randint(2,4)
        h=h_field(n,p,uv)
        A=stack(N,pairs)
        ids=[(i+j*g)%N for i in range(g) for j in range(h)]
        anchor=[[int(j==i) for j in range(N)] for i in ids]
        B=A+anchor
        x=[rng.randrange(p**k) for _ in range(N)]
        y=[z%(p**k) for z in matvec(B,x)]
        assert decode(B,y,p,k)==x
        # Independent native Bezout + consecutive recurrence + digit lifting.
        assert native_decode(N,pairs,y,p,k)==x
        counts["prime_power_anchored_round_trips"]+=1
        counts["native_bézout_recurrence_round_trips"]+=1
        # One independently impossible set of all-ones first-block data
        # when its cycle sum is nonzero mod p, with anchors unchanged.
        bad=y[:]
        bad[0]=(bad[0]+p**(k-1))%(p**k)
        assert decode(B,bad,p,k) is None
        assert native_decode(N,pairs,bad,p,k) is None
        counts["prime_power_inconsistent_data_rejected"]+=1
        counts["native_bézout_inconsistent_data_rejected"]+=1
    examples={}
    for N,pairs in [(30,[(6,1),(5,2)]),(60,[(6,2),(5,5)]),(32,[(2,2),(1,12)]),(120,[(5,3),(6,5),(10,2)])]:
        snf,ps=predict(N,pairs)
        g,n,uv=normalize(N,pairs)
        examples[str(N)+":"+str(pairs)]={"g":g,"cycle_length":n,"stride_order_ladder":ladder(n,uv),"smith_histogram":{str(i):k for i,k in sorted(Counter(snf).items())},"local_profiles":{str(p):{"positive_exponents_per_cycle":e,"window":w,"peeling_counts":h} for p,(e,w,h) in ps.items()}}
    return {"arithmetic":"integer arithmetic, polynomial colon peeling and independent stacked DVR elimination","counts":dict(counts),"examples":examples,"scope":"Finite audit; analytic theorems supply arbitrary-period and arbitrary-order validity."}

if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--sympy",action="store_true");args=q.parse_args()
    print(json.dumps(run(args.sympy),indent=2,sort_keys=True))
