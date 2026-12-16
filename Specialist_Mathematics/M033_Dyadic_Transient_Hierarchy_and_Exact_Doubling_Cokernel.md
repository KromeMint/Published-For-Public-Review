# Dyadic transient hierarchy and exact doubling cokernel at arbitrary curve indices

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M033 · 15 December 2026 · Version 1.0

## Abstract

We extend the residue duality of M032 to arbitrary indices by using the signed doubling operator on the full antipodal residue lattice, rather than on the unit rows of an odd modulus. For N=2m=2^s q with q odd, the centered first-Bernoulli residue has an exact finite dyadic reconstruction from s half-residue comparisons and an odd-core value. We compute the full finite cokernel of 2I-D: its odd summands come from recurrent signed cycles on the odd core, and its two-primary elementary divisors come from the transient levels. A direct lattice filtration argument proves the result without Smith reduction. Fresh exact Smith computations for every m=2,...,150 verify the full group formula, and 45,296 scalar identities pass. The result is about the explicitly defined doubling operator, not the signature image index or the period-relation obstruction group. It specializes elementary signed functional-graph and lattice arguments; priority is unconfirmed.

## 1. Definitions and relation to previous work

For n>=1, write [a]_n for the least nonnegative residue. Define two odd integer functions

    b_n(a)=0 if [a]_n=0, and 2[a]_n-n otherwise;
    h_n(a)=sign(n-2[a]_n) if [a]_n != 0, and 0 otherwise.

In particular h_n and b_n both vanish at n/2 when n is even. The n=1 functions are identically zero. The b function is a scaled periodic first Bernoulli function.

Let N=2m, m>=2, and write N=2^s q, q odd, s>=1. Let E be the free abelian lattice on e_r, 1<=r<m, with signed residue notation e_0=e_m=0, e_(N-r)=-e_r and periodic subscripts modulo N. Define

    D e_r=e_(2r).

This is the full antipodal lattice, NOT the complementary-folded lattice of M029–M031. The doubling map does not in general descend to that complementary quotient. In particular this paper makes no claim that the cokernel computed below equals K_m/D_m from the period relation series.

For rows t in U_N, the unit group modulo N, let H(t,r)=h_N(tr) and B(t,r)=b_N(tr). The H matrix is exactly the signed version of the complete period signature matrix of M021. The notation D here denotes the doubling operator, not the elementary relation lattice of earlier papers.

## 2. Theorem 1 — Finite transient reconstruction

For all integers a and n>=1,

    b_n(2a)-2 b_n(a)=n h_n(a).

Indeed, if the residue is strictly between zero and n/2, doubling does not cross n, and direct subtraction gives n. Above n/2 it gives -n. At zero and the midpoint both sides vanish. Therefore, at level N,

    N H=B(D-2I).

Iterating the scalar recurrence s times gives

    2^s b_N(a)=b_N(2^s a)
               -N sum_(j=0)^(s-1) 2^(s-1-j) h_N(2^j a).

Since b_N(2^s a)=2^s b_q(a), we obtain

    b_N(a)=b_q(a)-q sum_(j=0)^(s-1) 2^(s-1-j) h_N(2^j a).

This formula is integral and valid for all residues, including those that hit the midpoint or zero. If q=1, the odd-core term vanishes. Otherwise the odd-core term is computed by M032's signed-cycle inverse, which holds for arbitrary residues modulo the odd q: if 2^e=delta modulo q, delta in {+1,-1}, then

    (2^e-delta) b_q(a)
       =-q sum_(j=0)^(e-1) 2^(e-1-j) h_q(2^j a).

The odd and even cases thus combine into an exact finite weighted accumulation. This is a geometric residue identity, not a complexity improvement over ordinary modular arithmetic.

## 3. Recurrent core and transient layers

Write E_0 for the span of the signed residues divisible by 2^s. It is isomorphic to the signed nonzero residue lattice modulo q and has dimension (q-1)/2. On E_0 the doubling map is a signed permutation.

The remaining generators split by the exact two-primary order of their residue in the additive cyclic group Z/NZ. Let L_j be the number of signed residue pairs with two-primary order 2^j, after excluding the zero residue and the unique order-two midpoint. Then

    L_0=0 (used only as a counting convention for transient levels),
    L_1=(q-1)/2,
    L_j=2^(j-2) q for 2<=j<=s.

For j=1 there are q residues with two-primary order two, one of which is the excluded midpoint. The remaining q-1 are sign pairs. For j>=2 there are 2^(j-1) q residues of that two-primary order and none are fixed by negation, giving the stated count. Together with the core these exhaust m-1 generators.

On the quotient F=E/E_0, the induced map J sends a level-j basis vector to a signed level-(j-1) basis vector or zero, with all level-one vectors sent to zero. In particular J^s=0. For each k>=0, the image J^k F is exactly the coordinate span of the levels 1,...,s-k, interpreted as zero for k>=s. One inclusion follows from the lowering rule. For the other, any residue with two-primary order 2^j for 1<=j<=s-k has a preimage under multiplication by 2^k with two-primary order 2^(j+k). Its odd-primary component is uniquely determined because two is invertible modulo q. Thus every required signed generator is in the image up to sign.

## 4. Theorem 2 — Complete finite cokernel

Put G=E/(2I-D)E. For every divisor d>1 of q define e_d as the least positive integer for which 2^(e_d)=delta_d modulo d, delta_d in {+1,-1}, and c_d=totient(d)/(2e_d). Here totient denotes Euler's totient, not the golden ratio.

Then the exact group is

    G ≅ direct_sum_(d|q,d>1) (Z/(2^e_d-delta_d)Z)^(c_d)
         ⊕ direct_sum_(j=1)^s (Z/2^j Z)^(L_(s-j+1)-L_(s-j)).

Zero multiplicities are omitted. The decomposition describes the abstract finite abelian group and its primary parts; it need not give a canonical generator for each cyclic factor.

### 4.1. Odd recurrent component

In the odd core, partition residues by their exact additive order d. Multiplication by two up to sign has cycles of length e_d, with c_d such cycles and sign product delta_d. On one cycle, the relations 2e_i=±e_(i+1) allow elimination with unit pivots until the single remaining relation (2^e_d-delta_d)e_1=0. The core cokernel G_0 is therefore the first direct sum of the theorem. Each factor is odd.

### 4.2. Binary transient component

Let G_T=F/(2I-J)F. Since J is nilpotent, 2I-J is nonsingular over Q with determinant 2^rank(F), and G_T is a finite two-group.

For 0<=l<=s let F_l be the coordinate span of levels 1,...,l, with F_0=0. It is stable under J. The image of F_l in G_T is isomorphic to F_l/(2I-J)F_l. To prove this, suppose (2I-J)x lies in F_l. If x has a nonzero coordinate at a highest level above l, its contribution at that level in (2I-J)x is twice that coordinate and cannot be canceled by J, which strictly lowers levels. This contradicts containment in F_l. Hence x belongs to F_l, giving the claimed intersection identity.

In the cokernel multiplication by two agrees with J. Therefore

    2^k G_T = image(F_(s-k)),
    |2^k G_T|=2^(sum_(j=1)^(s-k) L_j),  0<=k<=s.

The second equality uses the preceding injection and the triangular determinant on F_(s-k). For a finite abelian two-group, the difference of successive base-two logarithms of these orders is the number of cyclic factors of order at least 2^(k+1). Thus that number is L_(s-k), and the number of factors of exact order 2^j is L_(s-j+1)-L_(s-j). This proves the transient formula. It uses neither conjectural rank inference nor a numerical eigenvalue calculation.

### 4.3. Combining the parts

The exact sequence 0 -> E_0 -> E -> F -> 0 is compatible with the doubling operators. All three maps 2I minus the respective doubling operator are injective, by the core cycle formula and the transient triangular determinant (or block triangularity for E). The resulting cokernel sequence is

    0 -> G_0 -> G -> G_T -> 0.

Since G_0 has odd order and G_T has two-power order, the ordinary primary decomposition of finite abelian groups identifies G_0 with the odd part of G and G_T with its two-primary part. This proves the theorem.

As an immediate consequence,

    det(2I-D) =
      2^(m-1-(q-1)/2) product_(d|q,d>1) (2^e_d-delta_d)^(c_d).

The determinant is positive, as all block determinants are positive. This is an operator determinant on E, not the square prime signature determinant in M032. There is no inference here that the signature image index at general even levels equals this determinant.

## 5. Examples and special cases

If m=2^a, a>=1, then q=1, s=a+1, and the cokernel is entirely binary. The cyclic factors have multiplicity 2^(a-j-1) for 1<=j<a, and one factor of order 2^a. In particular the exponent is m, and the order is 2^(m-1).

If m is odd then s=1, q=m. The transient part consists of (m-1)/2 factors of order two. The remaining part is exactly the signed doubling-cycle cokernel of the full odd residue lattice. At an odd prime, its determinant recovers the cycle factor of M032; the relation to the relative class number in M032 requires that paper's additional centered-matrix argument.

At m=120, N=240=16*15, the transient group is

    (Z/2Z)^30 ⊕ (Z/4Z)^15 ⊕ (Z/8Z)^8 ⊕ (Z/16Z)^7,

and the odd-core group is Z/3Z ⊕ Z/5Z ⊕ Z/15Z. This example is an operator cokernel, distinct from the binary obstruction group of M024 at the same index.

## 6. Fresh exact reproducibility audit

The following Python 3/SymPy code was actually executed on 15 December 2026. For every m=2,...,150 it checks the scalar forward and transient inverse formulas at every residue modulo 2m, constructs the integer matrix 2I-D, computes Smith normal form, and independently compares the resulting elementary divisors at every prime with the theorem. The product check excludes any unaccounted primes. Factorization of the odd-cycle product is only for this finite audit, not required for the group formula itself.

~~~python
from math import gcd,prod
from sympy import Matrix,ZZ,divisors,totient
from sympy.matrices.normalforms import smith_normal_form
from collections import Counter

def h(n,a):
    a%=n
    return 0 if a==0 or 2*a==n else (1 if 2*a<n else -1)
def b(n,a):
    a%=n
    return 0 if a==0 else 2*a-n
def cycle(d):
    e=1;x=2%d
    while x not in (1,d-1):x=2*x%d;e+=1
    return e,1 if x==1 else -1
def valuation(x,p):
    k=0
    while x%p==0:x//=p;k+=1
    return k

checks=0;cases=0
for m in range(2,151):
    N=2*m;s=valuation(N,2);q=N//2**s
    for a in range(N):
        assert b(N,2*a)-2*b(N,a)==N*h(N,a)
        assert b(N,a)==b(q,a)-q*sum(
            2**(s-1-j)*h(N,2**j*a) for j in range(s))
        checks+=2
    L=[0,(q-1)//2]+[2**(j-2)*q for j in range(2,s+1)]
    expected2=Counter({j:L[s-j+1]-L[s-j]
        for j in range(1,s+1) if L[s-j+1]>L[s-j]})
    odds=[]
    for d in divisors(q):
        if d==1:continue
        e,sg=cycle(d)
        odds += [2**e-sg]*(int(totient(d))//(2*e))
    D=Matrix.zeros(m-1)
    for r in range(1,m):
        a=2*r%N
        if a not in (0,m):
            D[min(a,N-a)-1,r-1]=h(N,a)
    SN=smith_normal_form(2*Matrix.eye(m-1)-D,domain=ZZ)
    ds=[abs(int(SN[i,i])) for i in range(m-1)]
    assert prod(ds)==2**sum(L)*prod(odds)
    assert Counter(v for x in ds if
                   (v:=valuation(x,2)))==expected2
    from sympy import factorint
    for p in factorint(prod(odds)):
        assert sorted(v for x in ds if
                      (v:=valuation(x,p)))==sorted(
                          v for x in odds if (v:=valuation(x,p)))
    cases+=1
print('levels',cases,'scalar identities',checks)
~~~

Executed output: levels 149 scalar identities 45296. All assertions passed. Selected exact primary decompositions (binary factors listed by exponent:multiplicity):

| m | q | s | binary factors | odd cyclic orders |
|---:|---:|---:|---|---|
| 6 | 3 | 2 | 1:2, 2:1 | 3 |
| 8 | 1 | 4 | 1:2, 2:1, 3:1 | none |
| 15 | 15 | 1 | 1:7 | 3,5,15 |
| 30 | 15 | 2 | 1:8, 2:7 | 3,5,15 |
| 60 | 15 | 3 | 1:15, 2:8, 3:7 | 3,5,15 |
| 105 | 105 | 1 | 1:52 | 3,5,7,15,63,4095,4095,4095 |
| 120 | 15 | 4 | 1:30, 2:15, 3:8, 4:7 | 3,5,15 |
| 128 | 1 | 8 | 1:32, 2:16, 3:8, 4:4, 5:2, 6:1, 7:1 | none |
| 150 | 75 | 2 | 1:38, 2:37 | 3,5,15,1025,1048575 |

The verified range is finite. The full theorem follows from the proof, not extrapolation. No hardware timing, larger-level benchmark, signature image-index Smith computation, or independent ideal class-number calculation was performed.

## 7. References and boundaries

* Prime Framework M032, Dyadic Duality and the Cyclotomic Signature Index, blob a4d78f468beeb2ab0d4a912456acf4ea1539864f, https://github.com/KromeMint/Published-For-Public-Review . Odd-modulus signed-cycle formula and class-number application.
* NIST DLMF §24.2, https://dlmf.nist.gov/24.2 . Periodic Bernoulli function definitions.
* Unification of Chowla's Problem and Maillet–Demyanenko Determinants, Mathematics 11 (2023), 655, https://www.mdpi.com/2227-7390/11/3/655 . Established related residue determinant and class-number theory.
* On Demjanenko's Matrix and Maillet's Determinant for Imaginary Abelian Number Fields, https://www.sciencedirect.com/science/article/pii/S0022314X96901134 . Related general class-number determinant literature, including two-power cyclotomic conductors.

The targeted literature check confirms substantial related established number theory. The explicit transient filtration and cokernel proof above use ordinary finite abelian group and signed functional-graph arguments. Originality of the particular presentation is unconfirmed; the literature screen is not exhaustive. The result neither determines the even-level signature image index nor settles the natural generator primitivity question of M030–M031. No new transcendence claim or physical IAM performance claim is made.

Standalone AI-assisted mathematical preprint for independent review, not peer reviewed.
