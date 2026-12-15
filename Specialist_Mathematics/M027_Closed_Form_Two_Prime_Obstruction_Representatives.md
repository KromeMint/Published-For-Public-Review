# Closed-form two-prime obstruction representatives and their doubled certificates

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**
Specialist mathematics preprint M027 · 15 December 2026 · Version 1.0

## Abstract

We eliminate binary dependency searches for the two-prime part of the comparative period obstruction basis of M026. For two odd primes, a rectangle of mixed-sign primitive residues plus two explicit lower-denominator corrections gives a nonzero obstruction. For a pair containing two, a single half-residue sum and a parity correction suffice. Both constructions have closed doubled certificates in the elementary distribution lattice, exact support formulas, and a direct mod-two nonvanishing test. The pair representatives dilate to independent classes at every multiple by M026's prime-subset filtration. This resolves the two-prime case only; the genuinely four-prime and higher representatives still require separate construction. The approach specializes established universal-distribution theory, including Kubert's relative cohomology construction, and does not claim novelty for that theory.

## 1. Notation and inherited results

Use the integer kernel K_m and elementary lattice D_m of M023–M026. The ambient free lattice after complementary folding is E'_m with basis e_i, 1<=i<=floor(m/2). Write F_m(x) for the folded integer label of x in (1/(2m))Z/Z. For its residue r=2m x modulo 2m in [0,2m), set

    F_m(x)=0                         if r=0 or m,
          =e_min(r,m-r)              if 0<r<m,
          =-e_min(r-m,2m-r)          if m<r<2m.

Thus F_m(-x)=-F_m(x), F_m(x+1/2)=-F_m(x). This map takes values in the free lattice, not its quotient.

For an odd prime l dividing m and a in l A_(2m), define the elementary residual

    R_l(a)=F_m(a)-sum_(l x=a) F_m(x).

It lies in D'_m, the folded elementary lattice. Indeed at a=l r/(2m), 1<=r<m/l, it is the negative of the folded generator d_(l,r) of M023. At zero it vanishes by oddness; at 1/2 it vanishes by half-translation. Every other target is obtained by applying the sign rules, which preserve the preimage equations.

M024 proves K'_m/D'_m is elementary abelian of dimension 2^(omega(m)-1)-1. M026 proves the squarefree prime-subset filtration and independence of selected local nonzero generators at pair levels; its foundation is Kubert's classical finite-level cohomology theorem. We use these results for extension across different levels. At a two-prime level, the formulas below prove nontriviality directly, without reliance on computational rank tests or a choice of cohomology basis.

## 2. Two distinct odd primes

Let p<q be distinct odd primes, m=pq, and define

    P={i/p : 1<=i<=(p-1)/2},
    Q={j/q : 1<=j<=(q-1)/2}.

For a fraction x let {x} denote its least nonnegative fractional part. Define the following integer vector, with F=F_m:

    v_(p,q) = sum_(y in P, {qy}>1/2) F(qy)
              - sum_(z in Q, {pz}>1/2) F(pz)
              - sum_(y in P, z in Q) F(y-z).

**Theorem 1.** The vector is in K'_m, has a nonzero class in K'_m/D'_m, and has exact doubled certificate

    2 v_(p,q) = sum_(y in P) R_q(qy)
                  - sum_(z in Q) R_p(pz).

Proof. The preimages of qy under multiplication by q are y+z for z in A_q, and those of pz under multiplication by p are y+z for y in A_p. Thus the right side is

    sum_P (F(qy)-F(y)) - sum_Q (F(pz)-F(z))
    - sum_(P × (A_q\{0})) F(y+z)
    + sum_((A_p\{0}) × Q) F(y+z).

Multiplication by q permutes the pairs {y,-y} of nonzero p-primary fractions. Consequently the first sum equals twice the sum of F(qy) for which qy is in the upper half: it replaces each positive representative either by itself or its negative, once per pair. The same argument holds for the second sum with p and q interchanged.

In the two double sums the common P×Q rectangle cancels. The remaining rectangles are P×(-Q) and (-P)×Q; by oddness the latter contributes the negative of the former. The net contribution is -2 sum_(P×Q) F(y-z). This proves the certificate in the free folded lattice, not just modulo D'.

The certificate gives 2v in D', hence S'v=0 by torsion-freeness of the target signature lattice.

For nontriviality, choose any y0 in P and z0 in Q. Decompose every x in A_(2m) uniquely as t+y+z with t in A_2, y in A_p, z in A_q. Define a binary functional on folded labels by assigning value one exactly when y belongs to {y0,-y0} and z belongs to {z0,-z0}, and zero otherwise. It respects negation and half-translation modulo two and kills F(0), so defines a linear functional on E'_m mod 2. It kills every q-distribution residual: the target has q-primary component zero, while the preimages have all q-primary components once, and either zero or two of them contribute. The p-distribution argument is identical. Therefore it annihilates D'. The two correction sums of v have a missing primary component and vanish under this functional. The mixed rectangle has exactly one term with both designated components, which evaluates to one. Thus v does not belong to D'. QED.

This proof gives an independent certificate of nontriviality at the pair level. It is not simply a heuristic choice of a sparse dependency.

**Exact support.** Put

    c_p(q)=# {1<=i<=(p-1)/2 : (q i mod p)>p/2}.

Then

    support(v_(p,q)) = (p-1)(q-1)/4 + c_p(q)+c_q(p).

Indeed primitive mixed terms have distinct labels even after identifying signs: the primary components of a negative of a mixed term have the opposite orientation in P and Q. Half-translation cannot identify distinct odd-order fractions except through the same sign equivalence, because it changes the two-primary component. Correction terms have exact order p or q, remain distinct within each sum, and cannot collide with the primitive terms or each other. All nonzero coefficients are ±1. The formula also gives the sum of absolute coefficients. This is an exact size of this representative, not a lower bound for every representative of its class.

## 3. A pair containing two

Let p be an odd prime and m=2p. Put t=1/4, epsilon=1 if p=1 modulo 4 and epsilon=-1 if p=3 modulo 4, and define

    v_(2,p) = ((1-epsilon)/2) F_m(t)
              + sum_(j=1)^((p-1)/2) F_m(t+j/p).

**Theorem 2.** This vector belongs to K'_m, has nonzero obstruction class, and satisfies

    2 v_(2,p) = - R_p(p t).

Proof. Because p t equals epsilon t modulo one, F(p t)=epsilon F(t). The preimages of p t are t+y for y in A_p. In the free folded lattice F(t-y)=F(t+y), since negation followed by half-translation sends one to the other and their two minus signs cancel. The residual is therefore (epsilon-1)F(t)-2 sum F(t+j/p), proving the certificate and membership in K' as before.

For nontriviality choose any nonzero pair {y0,-y0} in A_p. Decompose x in A_(4p) as t'+y with t' in A_4. The binary functional is one precisely when t' has exact order four and y is in the chosen pair. It respects the fold, kills the origin, and annihilates all odd-prime residuals: the target has y=0 and the preimages run over all y, with the two-primary order preserved. Their contribution is zero or two. Exactly one term of v evaluates to one. This proves nontriviality. QED.

All summands have distinct folded labels, by the primary decomposition and the fact that j runs through one representative of each sign pair. The correction at y=0 is distinct. Thus the exact support is

    support(v_(2,p))=(p-1)/2 + (1-epsilon)/2,

again with coefficients ±1.

## 4. Pairwise independence and scope

At a squarefree level pq there is exactly one binary obstruction by M024, so each nonzero representative above generates it. If p q divides m, coordinate dilation e_i -> e_(i m/(pq)) sends the vector and its certificate into the corresponding lattices at m. By M026, these pair-level generators, over all unordered prime pairs dividing m, are independent. They span a subspace of dimension binomial(omega(m),2).

For omega(m)<=3 this is the full obstruction space, since there are no nonempty even subsets larger than two. For omega(m)>=4, the missing dimension is 2^(omega(m)-1)-1-binomial(omega(m),2). This paper does not construct those higher-subset representatives without search. Combining the present formulas for pairs with M026's search for the remaining even subsets gives a complete basis with a search-free pair component. No claim of global sparsity optimality is made.

At m=2310 there are ten pair classes and five higher classes. Our formula gives pair support 70, but is not guaranteed to improve the previous M026 candidate selection. In fact its earlier pair support was also 70. The improvement here is the removal of the dependency-search requirement, not a new numerical compression record.

## 5. Executed verification

The following audit was executed on 15 December 2026 using Python 3 and SymPy. It checks the formula and its certificate exactly, evaluates every signature row at each tested pair, then verifies nonzero and independent classes by binary elimination. Elimination is used here as an independent test, not as part of the formula.

~~~python
from collections import Counter
from fractions import Fraction as F
from math import gcd
from itertools import combinations
from sympy import primerange,factorint

def fold(m,x):
    x=x%1; r=x*2*m
    assert r.denominator==1
    r=int(r)
    if r in (0,m):return Counter()
    s=1 if r<m else -1
    if r>m:r-=m
    return Counter({min(r,m-r):s})

def accum(c,v,k=1):
    for i,a in v.items():c[i]+=k*a

def rel(m,p,a):
    c=fold(m,a)
    for j in range(p):accum(c,fold(m,(a+j)/p),-1)
    return c

def rep(p,q):
    m=p*q; C=Counter(); V=Counter()
    if p==2:
        t=F(1,4); eps=1 if q%4==1 else -1
        accum(V,fold(m,t),(1-eps)//2)
        for j in range(1,(q+1)//2):accum(V,fold(m,t+F(j,q)))
        accum(C,rel(m,q,q*t),-1)
    else:
        P=[F(i,p) for i in range(1,(p+1)//2)]
        Q=[F(j,q) for j in range(1,(q+1)//2)]
        for y in P:
            accum(C,rel(m,q,q*y))
            if (q*y)%1>F(1,2):accum(V,fold(m,q*y))
        for z in Q:
            accum(C,rel(m,p,p*z),-1)
            if (p*z)%1>F(1,2):accum(V,fold(m,p*z),-1)
        for y in P:
            for z in Q:accum(V,fold(m,y-z),-1)
    V={i:a for i,a in V.items() if a}
    C={i:a for i,a in C.items() if a}
    assert C=={i:2*a for i,a in V.items()}
    assert all(sum(a for i,a in V.items() if t*i%(2*m)<m)==0
        for t in range(1,2*m) if gcd(t,2*m)==1)
    return V

def mask(v):return sum(1<<(i-1) for i,a in v.items() if a%2)
def ins(x,P):
    while x:
        i=x.bit_length()-1
        if i in P:x^=P[i]
        else:P[i]=x;return True
    return False

def piv(m):
    P={}
    for p in factorint(m):
        if p==2:continue
        for r in range(1,m//p):
            ins(mask(rel(m,p,F(p*r,2*m))),P)
    return P

ps=list(primerange(2,32)); n=supp=worst=0
for p,q in combinations(ps,2):
    v=rep(p,q); assert ins(mask(v),piv(p*q))
    n+=1;supp+=len(v);worst=max(worst,len(v))
print('pairs',n,'support',supp,'max',worst)
for m in [6,10,15,30,105,210,330,1155,2310,4620]:
    P=piv(m); vs=[]
    for p,q in combinations(list(factorint(m)),2):
        v=rep(p,q);d=m//(p*q)
        w={i*d:a for i,a in v.items()}
        assert ins(mask(w),P)
        vs.append(len(w))
    print(m,len(vs),sum(vs),max(vs,default=0))
~~~

Actual output:

    pairs 55 support 2748 max 224
    6 1 2 2
    10 1 2 2
    15 1 4 4
    30 3 8 4
    105 3 16 8
    210 6 24 8
    330 6 34 12
    1155 6 56 20
    2310 10 70 20
    4620 10 70 20

All assertions passed. The distinct pair tests use the eleven primes from two through 31; the second set tests simultaneous independence of lifted pair classes. Example outputs were v_(2,3)=e_3-e_1, v_(2,5)=e_1-e_3, v_(3,5)=e_2+e_3-e_4-e_5. These signs or representatives may differ from the M025 choices, as expected. The support formulas are proved by the primary-coordinate argument; no separate exhaustive minimum-support search or runtime comparison was executed. No higher-subset construction was tested here.

## 6. References and scope

* D. S. Kubert, The Z/2Z cohomology of the universal ordinary distribution, Bulletin de la Société Mathématique de France 107 (1979), 203–224, https://doi.org/10.24033/bsmf.1892 . Proposition 3.10 and Theorem 4.2, printed page 218, contain the classical relative half-set generator and its lifting framework. The original page image was consulted. Our mixed rectangle and correction formulas express this kind of construction directly in the particular folded comparative lattice; priority of the formulas is not established.
* Prime Framework M023–M026, especially M026, Prime-Subset Obstruction Bases and Support Reduction in the Comparative Period Lattice, blob 08d6e6d04c51d9085971b04d0ef82db94b352da5. https://github.com/KromeMint/Published-For-Public-Review .
* Y. Ouyang, Group cohomology of universal ordinary distribution, https://arxiv.org/abs/math/9911032 . Related prior computational cohomology.

The proofs establish the concrete two-prime formulas and direct nonvanishing tests. The simultaneous independence statement uses M026's transfer of Kubert's theorem. This is a specialized derivation in the established theory, not a priority claim, not a proof of Rohrlich's conjecture, and not a physical or hardware result. The four-prime and higher closed-form lifting problem remains open in this work.

Standalone AI-assisted preprint for independent review; not peer reviewed.
