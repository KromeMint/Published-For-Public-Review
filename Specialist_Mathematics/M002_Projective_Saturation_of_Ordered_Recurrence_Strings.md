# Projective saturation of ordered recurrence Strings over arbitrary fields

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M002 · Version 1.0 · 15 December 2026

## Abstract

We derive the exact minimal common recurrence order of all ordered k-fold products of solutions to an invertible second-order linear recurrence. The coefficient values may belong to any associative unital algebra over the base field; their order is never commuted. The common recurrence order is min(k+1,L), where L is the projective return length of the fundamental two-coordinate recurrence orbit, with L infinite permitted. At saturation the full minimal common polynomial is X^L−s^k, where s is the scalar return multiplier. The proof is constructive: homogeneous interpolation on the distinct projective directions gives the cyclic dimension of the comparative String of monomials. It applies without a separability hypothesis, including repeated-root recurrences. For Fibonacci Strings we give explicit prime-field formulas, distinguish the common order from the smaller order of a single Fibonacci power, and derive an exact binomial-residue cancellation formula. All 3,808 fresh finite-field rank comparisons pass. The contribution is an elementary geometric derivation and explicit specialization of established recurrence-product theory, not an assertion that the classical product-closure theorem is new.

## 1. Setting

Let K be a field and let a,b belong to K with b nonzero. Let A be a nonzero associative unital K-algebra; scalar coefficients act centrally. For j=1,...,k, let u_j(n) satisfy

u_j(n+2)=a u_j(n+1)+b u_j(n).

Define the ordered Product String

P(n)=u_1(n)u_2(n)...u_k(n).

No commutativity of A is assumed. The integer n is the Prime String index. The individual sequences are Base Strings; the coefficient recurrence of their product is the object to be determined.

Let E denote the forward shift. A common annihilator is a monic polynomial f in K[X] such that f(E)P=0 for every choice of k pairs of initial values in A. We seek its minimum degree. This is the common order, not necessarily the order of any particular product. The set of all such annihilators is an ideal; the unique monic generator is the minimal common polynomial.

## 2. The fundamental projective orbit

Define the scalar fundamental pair

(x_0,y_0)=(1,0),  
(x_(n+1),y_(n+1))=(a x_n+b y_n,x_n).

The transfer matrix T has determinant −b, so no pair is zero. Both coordinate sequences satisfy the given recurrence and have independent initial columns: x_0=1, x_1=a, y_0=0, y_1=1. Thus each A-valued solution is uniquely x_n c+y_n d for c,d in A.

Let L be the least positive n with [x_n:y_n]=[1:0], or infinity if there is no return. If finite, (x_L,y_L)=s(1,0) for some s in K nonzero. Commutation with powers of T gives

(x_(n+L),y_(n+L))=s(x_n,y_n).

All L projective directions are distinct: otherwise invertibility of T would give an earlier return. In the infinite case every direction is distinct. For this companion matrix, (1,0) and T(1,0) form a basis. If L is finite, T^L fixes both up to the same multiplier, so T^L=sI on K^2.

## 3. Theorem: exact universal order from projective geometry

**Theorem 1.** For every positive integer k, the minimal common recurrence order of the ordered Product Strings is

$$
d(k)=\min(k+1,L),
$$

where min(k+1,infinity)=k+1.

If L is finite and k≥L−1, the minimal common polynomial is exactly

$$
f_k(X)=X^L-s^k.
$$

Proof. Expanding each factor x_n c_j+y_n d_j in the original factor order gives

$$
P(n)=\sum_{r=0}^k x_n^{k-r}y_n^r C_r,
$$

where C_r is the sum of the ordered coefficient products with exactly r choices of d_j. We have commuted only central scalar coefficients, not the coefficients c_j,d_j. Conversely, by choosing each factor to be either x_n times 1_A or y_n times 1_A, every scalar monomial sequence x_n^(k-r)y_n^r is realized as a product.

Put w_n=(x_n^k,x_n^(k−1)y_n,...,y_n^k). By homogeneous polynomial expansion, there is a (k+1)-dimensional scalar linear map H such that w_(n+1)=H w_n, treating w_n as a column. This map is invertible since the substitution by T has an inverse induced by T^−1. Thus the common annihilator of all products is exactly the minimal polynomial of H on the cyclic subspace spanned by the w_n. Its degree equals the dimension of this subspace: the first linear dependence among consecutive iterates closes the entire future span, and no shorter relation can annihilate it.

We compute that dimension directly from the projective orbit. For any m distinct projective points with m≤k+1, homogeneous degree-k polynomials give independent evaluations at those points. For the i-th point, choose for every other point a nonzero linear form vanishing there but not at i. Multiply those m−1 forms, then multiply by the (k−m+1)-st power of a linear form nonzero at i. The resulting polynomial has zero evaluation at every other point and nonzero evaluation at i. This constructs a diagonal evaluation submatrix, proving rank m over the base field itself. The argument works also when a point is at infinity or the field has small characteristic.

Taking m=min(k+1,L) gives the lower bound. The upper bound follows from the number of monomials, and when L is finite from w_(n+L)=s^k w_n. Hence the exact cyclic dimension is min(k+1,L). At saturation, the degree-L polynomial X^L−s^k annihilates every product, so minimality forces equality. QED.

This gives an addition-and-multiplication derivation without dividing by discriminants or selecting roots in an extension. The common polynomial has nonzero constant coefficient because H is invertible on its invariant cyclic subspace. Consequently the minimal common recurrence also supports backward propagation. No computational speedup follows solely from the dimension bound.

## 4. A general geometric interpretation

The map [x:y]→[x^k:x^(k−1)y:...:y^k] is the rational normal curve (degree-k Veronese map on the projective line). The theorem measures the span of a cyclic projective orbit after that map. Equivalently, the homogeneous comparison functions restricted to the orbit have dimension min(k+1,L).

For k≥L−1 the m=L interpolation polynomials above explicitly isolate every phase of the orbit, with the scalar return s^k still retained. Thus the saturation order is not a loss of access to these L distinct projective phases. Rather, increasing product degree cannot create additional independent homogeneous observations of the same finite orbit. The formula is a statement about the specified function class and linear recurrence order, not the number of independent memory registers of a physical device.

The classical theory of Hadamard products of recurrence spaces gives the product-eigenvalue formulation in a splitting field. The geometric interpolation proof gives the common degree directly and uniformly, including the inseparable case. In characteristic zero a finite orbit can still occur, for instance when the eigenvalue ratio is a root of unity. No generic infinite-orbit premise is required.

## 5. Golden Fibonacci specialization

Take a=b=1. Then x_n=F_(n+1), y_n=F_n. The positive projective return in F_p is exactly the rank of apparition

$$
L_p=\min\{n>0:F_n=0\pmod p\}.
$$

At return s=F_(L_p+1)=F_(L_p−1) in F_p. Theorem 1 proves

$$
d_p(k)=\min(k+1,L_p).
$$

For characteristic zero the projective orbit is infinite (F_n is positive for positive n), giving k+1 exactly.

The golden quadratic X²−X−1 has discriminant five. When p≠5, write its two distinct roots α,β in a splitting field. Their ratio β/α has order L_p: Binet's formula F_n=(α^n−β^n)/(α−β) gives the equivalence. Thus the minimal common polynomial is the product over distinct elements of the set

$$
\{\alpha^{k-j}\beta^j:0\le j\le k\}.
$$

Indeed the scalar solutions α^n and β^n produce each exponential frequency in the extension, and an annihilator over the base field must annihilate the extended product space by multilinearity. Conversely each product is a linear combination of these exponentials. The set is Galois invariant, so the polynomial descends to F_p. Distinct frequencies occur for exactly min(k+1,L_p) values of j, recovering the geometric theorem.

If k≥L_p−1, all ratio classes occur and the polynomial reduces to X^(L_p)−s^k. In particular the characteristic-zero polynomial of order k+1 need not remain minimal after reduction; duplicate eigenvalues must be removed, not counted as independent modes.

### The ramified prime five

At p=5 the repeated root is 3. Every scalar recurrence solution is 3^n(A+nB) with A,B in F5. This follows either by substitution or by its two independent initial values. Thus every product of k solutions is 3^(kn) times a polynomial in n of degree at most k. Polynomial functions of n modulo five reduce by n^5=n to representatives of degree at most four. The forward difference lowers positive polynomial degree by one until degree zero, and the leading coefficient remains nonzero in degrees one through four. It follows that

$$
f_k(X)=(X-3^k)^{\min(k+1,5)}.
$$

For k≥4 this is X^5−(3^k)^5, which equals X^5−s^k since s=3 in F5. This is the same projective saturation, not a special failure of the theorem.

## 6. Theorem: exact order of a single Fibonacci power

The universal order and the order of an individual power need not agree. For example in F2, F_n^k=F_n for every positive k. The individual order is two, although the common order is three for k≥2.

**Theorem 2.** For p≠5 and k≥1 define L=L_p and the residue coefficients

$$
c_r=\sum_{\substack{0\le j\le k\\j\equiv r\pmod L}}(-1)^j\binom{k}{j}\quad\bmod p,\qquad 0\le r<L.
$$

The exact minimal recurrence order of the scalar sequence F_n^k over F_p is

$$
d^{\rm power}_p(k)=\#\{r:c_r\ne0\}.
$$

Its minimal polynomial in a splitting field is the product of X−α^k(β/α)^r over those nonzero coefficients.

Proof. Raise Binet's formula to the k-th power and group exponential terms by their ratio residue. Their coefficients are c_r/(α−β)^k. The denominator is nonzero. Distinct nonzero frequencies are linearly independent, as follows from the ordinary Vandermonde matrix on consecutive indices. Hence the minimal annihilator consists of precisely their simple root factors. The sequence is defined over F_p, and uniqueness of its minimal monic polynomial gives descent. QED.

This coefficient census can also be computed as the support size of (1−Z)^k in F_p[Z]/(Z^L−1). It distinguishes cancellation of an individual String from saturation of the full product space.

At p=5, F_n=n3^(n−1) modulo five, by the repeated-root solution and the initial values F_0=0,F_1=1. For k≥1, the function n^k on F5 has reduced polynomial representative n^d with d=1+((k−1) mod4). Its twisted difference chain has exact nonzero root multiplicity d+1, by the degree-lowering argument in section 5. Hence

$$
d^{\rm power}_5(k)=2+((k-1)\bmod4).
$$

For example k=5 gives order two, whereas the universal order has saturated at five.

The formulas have a simple independent check: if p is prime then F_n^p=F_n in F_p. More generally Frobenius implies d_power(pk)=d_power(k). This identity concerns functions over the prime field and does not hold as an equality of the corresponding integer powers.

## 7. Example census

| Prime | L | k | Common order | Single-power order |
|---:|---:|---:|---:|---:|
| 2 | 3 | 2 | 3 | 2 |
| 3 | 4 | 5 | 4 | 2 |
| 5 | 5 | 4 | 5 | 5 |
| 5 | 5 | 5 | 5 | 2 |
| 7 | 8 | 8 | 8 | 3 |
| 7 | 8 | 10 | 8 | 5 |
| 11 | 10 | 16 | 10 | 7 |
| 11 | 10 | 32 | 10 | 3 |

The gap between the two orders is real. One must not infer the universal state dimension from a special product that cancels some of its frequencies.

## Appendix. Exact fresh reproduction

The following dependency-free Python 3 script verifies the dimension formula from actual homogeneous evaluation ranks and the single-power formula from independent Hankel matrix ranks, not from the predicted recurrence itself. The test covers all 25 primes through 97, product degrees 1–32 plus the immediate saturation boundary, and all invertible companion matrices over the five prime fields F2,F3,F5,F7,F11 with degrees 1–12. In the Hankel test a known scalar return of length L bounds the common recurrence order by L. Therefore the rank of the leading L by L Hankel matrix equals the minimal individual recurrence degree: dependence of the first r columns can be propagated by the common scalar-return recurrence, and the usual minimal-recurrence column argument gives equality.

~~~python
from math import comb
from itertools import product

def rank(A,p):
    A=[r[:] for r in A]; k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if i is None:continue
        A[i],A[k]=A[k],A[i];c=pow(A[k][j]%p,-1,p)
        A[k]=[v*c%p for v in A[k]]
        for i in range(k+1,len(A)):
            c=A[i][j]%p
            if c:A[i]=[(x-c*y)%p for x,y in zip(A[i],A[k])]
        k+=1
        if k==len(A):break
    return k

def orbit(p,a=1,b=1):
    x,y=1,0;rows=[]
    while True:
        rows.append((x,y));x,y=(a*x+b*y)%p,x
        if y==0:return rows,x

def power_rank(p,k,L):
    if p==5:return 2+(k-1)%4
    c=[0]*L
    for j in range(k+1):
        c[j%L]=(c[j%L]+(-1)**j*comb(k,j))%p
    return sum(x!=0 for x in c)

primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,
        43,47,53,59,61,67,71,73,79,83,89,97]
count=power_checks=gen=0
for p in primes:
    rows,s=orbit(p);L=len(rows)
    for k in sorted(set(range(1,33))|{max(1,L-1),L,L+1}):
        w=[[pow(x,k-j,p)*pow(y,j,p)%p for j in range(k+1)]
           for x,y in rows]
        assert rank(w,p)==min(k+1,L);count+=1
        seq=[pow(rows[n%L][1],k,p)*pow(s,k*(n//L),p)%p
             for n in range(2*L-1)]
        r=rank([seq[i:i+L] for i in range(L)],p)
        assert r==power_rank(p,k,L);power_checks+=1
for p in [2,3,5,7,11]:
    for a,b in product(range(p),range(1,p)):
        rows,s=orbit(p,a,b);L=len(rows)
        for k in range(1,13):
            w=[[pow(x,k-j,p)*pow(y,j,p)%p for j in range(k+1)]
               for x,y in rows]
            assert rank(w,p)==min(k+1,L);gen+=1
print('PASS',count,power_checks,gen,'total',count+power_checks+gen)
~~~

Fresh execution of the equivalent script on 15 December 2026 returned:

PASS 824 824 2160 total 3808

The test concerns scalar evaluations; the noncommutative extension follows from the formal ordered expansion in the proof, not an independently exhaustive enumeration of arbitrary algebras.

## References and positioning

1. N. Zierler and W. H. Mills, Products of linear recurring sequences, Journal of Algebra 27 (1973), 147–157, https://doi.org/10.1016/0021-8693(73)90170-1 . General recurrence-product theory and the distinct-root product construction are established.
2. Some notes on the algebraic structure of linear recurrent sequences, https://doi.org/10.1007/s11587-023-00826-5 . Discusses the established Hadamard product and characteristic-polynomial constructions over commutative rings.
3. C. Panraksa and N. Somasunderam, Orbits of Second Order Linear Recurrences over Finite Fields (2024). Related recurrence orbit analysis.
4. Complexity of powers of a constant-recursive sequence, https://ericrowland.github.io/papers/Complexity_of_powers_of_a_constant-recursive_sequence.pdf . Includes the known characteristic-zero Fibonacci-power order k+1.
5. Prime Framework public preprints 005 and 008, https://github.com/KromeMint/Published-For-Public-Review . The ordered product String recurrence and native golden prime-direction return motivate the present combined proof.

The fundamental product-recurrence theorem is not claimed as novel. The present contribution is the projective interpolation proof of exact universal order, explicit scalar-return polynomial at saturation, ordered coefficient-algebra formulation, and prime-field single-power cancellation specialization. Targeted searches revealed substantial related classical literature. The priority of each particular derivation and specialization remains subject to fuller bibliographic review. AI-assisted synthesis and exact verification; not peer reviewed.
