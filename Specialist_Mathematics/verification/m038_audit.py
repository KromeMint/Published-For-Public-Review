#!/usr/bin/env python3
"""M038: independent exact audit of the complete cyclotomic-layer formula.

Requires Python 3. Optional SymPy checks are enabled with --sympy.
No floating-point arithmetic is used. The general theorem is proved in
the accompanying manuscript; this finite program is not that proof.
"""
import argparse
import json
from math import comb, prod
from itertools import product

def vp(x,p):
    if not x:
        return None
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k

def predicted(p,a,s,n):
    """Positive exponents, as a sorted list; no matrix operations."""
    out=[]
    for j in range(1,s+1):
        d=p**(a+j-1)*(p-1)
        D=p**a*(p**(j-1)-1)
        m=max(n-D,0)
        q,r=divmod(m,d)
        if q:
            out.extend([q+s-j]*(d-r))
        if r:
            out.extend([q+1+s-j]*r)
    return sorted(out)

def binom(n,k):
    return comb(n,k) if 0<=k<=n else 0

def coeffs(L,R,n):
    """Independent division of ( (1+t)^(LR)-1 ) / ( (1+t)^L-1 ).
    Cancels t, then uses exact integer division by L at each coefficient.
    """
    b=[binom(L,k+1) for k in range(n)]
    c=[]
    for k in range(n):
        z=binom(L*R,k+1)-sum(b[i]*c[k-i] for i in range(1,k+1))
        q,r=divmod(z,L)
        assert r==0
        c.append(q)
    return c

def toeplitz(c):
    return [[c[i-j] if i>=j else 0 for j in range(len(c))] for i in range(len(c))]

def local_smith(matrix,p,precision):
    """Independent elementary DVR row/column elimination mod p^precision.

    Picks a minimal valuation nonzero pivot, clears its column by an
    exact quotient times inverse of its unit part; zero pivot rows are
    represented by exponent >= precision. For the full-rank test matrices,
    precision is strictly greater than the determinant valuation.
    """
    M=p**precision
    A=[[x%M for x in row] for row in matrix]
    out=[]
    n=len(A)
    cols=len(A[0]) if n else 0
    for k in range(min(n,cols)):
        pos=None
        best=precision
        for i in range(k,n):
            for j in range(k,cols):
                e=vp(A[i][j],p)
                if e is not None and e<best:
                    pos=(i,j)
                    best=e
                    if best==0:
                        break
            if best==0:
                break
        if pos is None:
            out.extend([precision]*(min(n,cols)-k))
            break
        i,j=pos
        A[k],A[i]=A[i],A[k]
        for row in A:
            row[k],row[j]=row[j],row[k]
        d=p**best
        mm=M//d
        u=pow(A[k][k]//d,-1,mm)
        for i in range(k+1,n):
            assert A[i][k]%d==0
            q=(A[i][k]//d*u)%mm
            if q:
                for j in range(k+1,cols):
                    A[i][j]=(A[i][j]-q*A[k][j])%M
            A[i][k]=0
        # Remaining row entries are divisible by pivot p^best.
        # Clear them with column operations; lower-right block is unchanged.
        out.append(best)
    assert out==sorted(out)
    return out

def check_toeplitz(p,a,s,n,L=None,R=None):
    L=p**a if L is None else L
    R=p**s if R is None else R
    c=coeffs(L,R,n)
    actual=local_smith(toeplitz(c),p,s*n+1)
    assert max(actual,default=0)<=s*n
    positive=[e for e in actual if e]
    want=predicted(p,a,s,n)
    assert positive==want,(p,a,s,n,L,R,positive,want)
    assert sum(positive)==s*n
    assert len(positive)==min(n,p**a*(p**s-1))
    return actual

def integer_smith(matrix):
    from sympy import Matrix, ZZ
    from sympy.matrices.normalforms import smith_normal_form
    S=smith_normal_form(Matrix(matrix),domain=ZZ)
    return [abs(int(S[i,i])) for i in range(min(S.rows,S.cols))]

def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def cyclic_diff_power(N,r):
    D=[[int(j==(i+1)%N)-int(j==i) for j in range(N)] for i in range(N)]
    A=[[int(i==j) for j in range(N)] for i in range(N)]
    for _ in range(r):
        A=matmul(A,D)
    return A

def prime_factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            k=0
            while n%p==0:
                n//=p;k+=1
            yield p,k
        p+=1
    if n>1:
        yield n,1

def combined_smith(N,r):
    d=[1]*(N-1)
    for p,s in prime_factors(N):
        e=predicted(p,0,s,r-1)
        e=[0]*(N-1-len(e))+e
        d=[x*p**k for x,k in zip(d,e)]
    return d+[0]

def run(use_sympy):
    counts={}
    # Reproduce and enlarge the exploratory census with independent code.
    count=0
    for p,s,n in product((2,3,5,7,11),range(1,5),range(1,53)):
        check_toeplitz(p,0,s,n)
        count+=1
    counts["period_one_prime_power_cases"]=count
    # Shifted cyclotomic towers, with p-divisible periods and coprime factors.
    count=0
    for p,a,s,n in product((2,3,5,7),(1,2,3),(1,2,3),(1,2,3,4,5,7,9,12,16,21,28,36,48,64)):
        check_toeplitz(p,a,s,n,L=p**a*(p+1),R=p**s*(2*p+1))
        count+=1
    counts["shifted_and_coprime_factor_cases"]=count
    # Direct M008 chronological moment matrix, rather than Toeplitz quotient.
    count=0
    for L,R in product(range(1,19),range(2,19)):
        T=[[sum(binom(j+i*L,k) for i in range(R)) for j in range(L)] for k in range(L)]
        for p,s in prime_factors(R):
            a=vp(L,p) or 0
            actual=local_smith(T,p,s*L+1)
            assert [e for e in actual if e]==predicted(p,a,s,L)
            count+=1
    counts["direct_ordered_moment_prime_components"]=count
    # Direct cyclic difference matrices, independent of the ring presentation.
    count=0
    for N in range(2,31):
        for r in (1,2,3,4,5,7,10,16,23,33):
            A=cyclic_diff_power(N,r)
            for p,s in prime_factors(N):
                precision=s*(r-1)+1
                got=local_smith(A,p,precision)
                assert got[-1]==precision
                want=predicted(p,0,s,r-1)
                assert [e for e in got[:-1] if e]==want
                count+=1
    counts["direct_cyclic_difference_prime_components"]=count
    if use_sympy:
        count=0
        for p,a,s,n in product((2,3,5),(0,1,2),(1,2,3),(1,2,3,4,5,6,8,10)):
            A=toeplitz(coeffs(p**a,p**s,n))
            want=[p**e for e in predicted(p,a,s,n)]
            want=[1]*(n-len(want))+want
            assert integer_smith(A)==want
            count+=1
        counts["independent_integer_smith_of_repetition_matrices"]=count
        count=0
        for N,r in product(range(2,15),(1,2,3,5,8,12,20)):
            assert integer_smith(cyclic_diff_power(N,r))==combined_smith(N,r)
            count+=1
        counts["independent_integer_smith_of_cyclic_differences"]=count
    examples={}
    for p,a,s,n in [(2,0,3,15),(3,0,2,30),(5,0,2,30),(2,1,2,30),(3,1,2,30),(5,1,2,30)]:
        e=predicted(p,a,s,n)
        hist={str(k):e.count(k) for k in sorted(set(e))}
        examples[f"p={p},a={a},s={s},window={n}"]={"exponents":hist,"positive_count":len(e),"sum_exponents":sum(e)}
    return {"arithmetic":"exact integer DVR elimination; optional independent SymPy integer Smith", "counts":counts,"total_comparisons":sum(counts.values()),"examples":examples,"scope":"Finite audit of universal analytic classification; no extrapolation or hardware claim"}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--sympy",action="store_true")
    opts=parser.parse_args()
    print(json.dumps(run(opts.sympy),indent=2,sort_keys=True))
