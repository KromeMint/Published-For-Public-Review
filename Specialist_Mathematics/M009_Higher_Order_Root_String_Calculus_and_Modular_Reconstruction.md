# Higher-order Root String calculus: balanced prime denominators and exact modular differential reconstruction

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M009 · 15 December 2026 · Version 1.0

## Abstract

We study higher derivatives in the finite Newton comparative-coordinate space of integer-valued polynomials. Building explicitly on Farhi's minimal-denominator theorem, we evaluate the prime valuation of its composition-product upper bound in closed form via balanced exponent allocation. When the corresponding binomial multiplicity is nonzero modulo p, this upper bound is attained by the derivative denominator, and its earliest attaining coefficient occurs at an explicit threshold. This yields an exact rank theorem and a sharp anchored inverse for the reduced scaled differential operator. The condition includes every prime exceeding the derivative order, and certain cases in smaller characteristic. General cancellation cases retain rigorous upper and lower bounds and an exact signed-Stirling coefficient algorithm. Fresh independent exact computation checks 37,000 prime-denominator bounds, 34,642 instances of the sharp formula, 984 modular matrix ranks and 14,880 reconstructed coordinates. The established integer-valued polynomial denominator theory is credited; the contribution under review is the balanced threshold derivation and its modular reconstruction consequences.

## 1. Root Strings and the polynomial coordinate lattice

Let d≥r≥1 be integers. Let E_d denote the additive group of rational polynomials of degree at most d taking integer values at every integer. Define e_j(x)=binom(x,j), 0≤j≤d. These form an integral basis of E_d: the coefficients of a polynomial in this basis are its successive forward differences at zero, and the binomial polynomials themselves are integer-valued on all integers.

A polynomial Base String f(n) therefore has a finite comparative boundary column (f(0), Δf(0),...,Δ^d f(0)), where Δf(x)=f(x+1)−f(x). Its Root String is constant and the next comparison vanishes. For the monomial x^d that root is d!. In these coordinates Δe_j=e_(j−1) for j≥1, Δe_0=0.

The nilpotent identity

$$
D=\log(1+\Delta)=\sum_{k=1}^d\frac{(-1)^{k-1}}k\Delta^k
$$

follows from Taylor translation exp(D)=1+Δ on the rational polynomial space, using the mutually inverse formal series truncated at the nilpotence degree. Here D is ordinary characteristic-zero differentiation. The identity is classical; it was also developed in public preprints 005 and 009 of the framework.

For order r put

$$
D^r=\sum_{k=r}^d A_{k,r}\Delta^k,\qquad
A_{k,r}=[z^k](\log(1+z))^r.
$$

The signed Stirling number of the first kind s(k,r) is the coefficient of x^r in x(x−1)...(x−k+1). The binomial series (1+z)^x=exp(x log(1+z)) gives the identity

$$
A_{k,r}=\frac{r!s(k,r)}{k!}.
$$

It also gives the ordered composition sum

$$
A_{k,r}=(-1)^{k-r}\sum_{\substack{i_1,\ldots,i_r\ge1\\\sum i_j=k}}\frac1{i_1\cdots i_r}.
$$

This is a finite comparative operator formula; it does not approximate a derivative by a finite stencil on an unrestricted class of smooth functions.

## 2. Established denominator theory

Define c_(d,r) to be the least positive integer such that c_(d,r) D^r(E_d)⊂E_d. In his 2018 paper *On the derivatives of the integer-valued polynomials*, Bakir Farhi proved

$$
c_{d,r}=\operatorname{lcm}_{r\le k\le d}\operatorname{den}(A_{k,r}).
$$

The proof can be seen directly in the Newton basis: clearing the coefficients suffices, and applying the scaled operator to e_d shows that every coefficient must be integral. Farhi also defined

$$
q_{d,r}=\operatorname{lcm}_{i_1+\cdots+i_r\le d,\ i_j\ge1}(i_1\cdots i_r)
$$

and proved c_(d,r) divides q_(d,r), while q_(d,r) divides r! c_(d,r). The upper bound is immediate from the ordered composition expansion. For the lower bound take the product of binomial polynomials e_(i_1)...e_(i_r). Its degree is at most d and its lowest nonzero monomial has degree r with coefficient ±1/(i_1...i_r). Thus its r-th derivative at zero has value ±r!/(i_1...i_r). Integrality after scaling forces the claimed divisibility.

These statements and their first-derivative specialization c_(d,1)=lcm(1,...,d) are not claimed as new. The objective here is to evaluate the bound and identify the exact modular operator it produces.

## 3. Theorem 1 — Balanced prime threshold

Fix a prime p. Define integers a,b by

$$
p^a\le d/r<p^{a+1},\qquad
b=\left\lfloor\frac{d-rp^a}{(p-1)p^a}\right\rfloor.
$$

Thus a≥0 and 0≤b<r. Set V=ra+b and K=p^a[r+(p-1)b].

**Theorem.** The exact prime exponent of Farhi's composition-product bound is

$$
\boxed{v_p(q_{d,r})=V.}
$$

The earliest total composition length at which valuation V is attainable is K. At that length the only maximizing ordered compositions are the permutations of r−b copies of p^a and b copies of p^(a+1).

**Proof.** For a composition (i_1,...,i_r), put e_j=v_p(i_j). Each i_j≥p^(e_j). For fixed total valuation W=Σ e_j, the minimum possible sum of positive lengths is therefore the minimum of Σ p^(e_j) over nonnegative integer exponents summing to W.

If two exponents differ by at least two, moving one unit from the larger exponent v to the smaller u strictly decreases the sum: p^v+p^u−p^(v−1)−p^(u+1)=(p−1)(p^(v−1)−p^u)>0. Hence a minimizing tuple must have all exponents differing by at most one. Writing W=ra'+b' with 0≤b'<r, its minimum length is

$$
m(W)=p^{a'}[r+(p-1)b'].
$$

All minimizing compositions have the indicated multiset, with equality i_j=p^(e_j) in every position. The function m(W) strictly increases with W. By the definitions of a,b we have m(V)≤d<m(V+1), including the case b=r−1 where the next threshold is rp^(a+1). Therefore V is the maximum possible valuation of a composition product, and K=m(V) is the first attainable length. QED.

This balanced allocation evaluates q_(d,r) without enumerating integer compositions. Combining it with Farhi's inequalities gives

$$
\boxed{\max(0,V-v_p(r!))\le v_p(c_{d,r})\le V.}
$$

The inequalities alone do not imply equality at primes dividing r!.

## 4. Theorem 2 — Exact denominator and earliest attaining coefficient

Suppose p does not divide binom(r,b). Then

$$
\boxed{v_p(c_{d,r})=V,\qquad
\min\{k:v_p(A_{k,r})=-V\}=K.}
$$

More precisely p^V A_(K,r) is a p-adic unit with residue

$$
p^V A_{K,r}\equiv(-1)^{K-r}\binom rb\pmod p.
$$

**Proof.** Every denominator product of a composition with total length at most d has p-valuation at most V, by Theorem 1. Consequently all p^V A_(k,r) are p-integral (rational numbers with denominator prime to p). For k<K no composition attains V, so every term in the scaled sum vanishes modulo p.

At k=K there are exactly binom(r,b) ordered compositions of valuation V. Each product is precisely p^V because all its parts are the minimizing powers of p. All have the same sign (-1)^(K-r) in the coefficient formula. Every other term vanishes modulo p. This proves the residue formula, and its assumed nonvanishing proves both the exact denominator exponent and the earliest index. QED.

The condition holds automatically for p>r, and for b=0 or whenever Lucas's binomial digit criterion gives a nonzero residue. The latter criterion is classical and need not be invoked to use the theorem.

If p divides binom(r,b), the leading scaled coefficient at K vanishes. This is a genuine cancellation case; equality of the denominator bound is not guaranteed. For d=3,r=2,p=2, one obtains V=1, K=3 but log(1+z)^2=z²−z³+... has no denominator two through degree three, so v_2(c_(3,2))=0. The theorem intentionally excludes this case rather than silently treating composition terms as independent.

At r=1, the result specializes to the familiar lcm denominator and identifies the first surviving comparative order as the largest power of p not exceeding d.

## 5. Theorem 3 — Exact modular differential rank and anchored inverse

Define the integral operator T=c_(d,r)D^r in the Newton basis of E_d, and reduce its integer matrix modulo p. This is an operator on the abstract coefficient space E_d/pE_d of dimension d+1. It is not ordinary formal differentiation on F_p[x], nor is that space identified with functions on the p field points. In particular the binomial basis is retained by coefficient reduction, without evaluating factorial denominators in F_p.

Write c=c_(d,r), t_k=c A_(k,r), and let h be the least index for which t_h is nonzero modulo p. Such an index exists: minimality of c implies that not all its scaled coefficients are divisible by p, or alternatively t_r=c gives a unit if p∤c.

**Theorem.**

$$
\boxed{\operatorname{rank}_{\mathbf F_p}T=d+1-h,\qquad
\ker T=\operatorname{span}(e_0,\ldots,e_{h-1}).}
$$

If the condition of Theorem 2 holds, h=K, so the rank has the explicit formula

$$
\boxed{\operatorname{rank}T=d+1-p^a[r+(p-1)b].}
$$

Proof. Modulo p, factor T=Δ^h U(Δ), where the polynomial U has nonzero constant t_h. The latter is invertible on the finite nilpotent shift module, by the finite geometric-series inverse after dividing by its constant unit. It commutes with Δ. Consequently the kernel is exactly the kernel of Δ^h and the image is exactly its image, proving the dimension and basis statements. Under Theorem 2, c/p^V is a p-adic unit, so the first nonzero coefficient of T occurs exactly at K. QED.

For reconstruction let x_j be the original Newton coefficients and y_i the output of T. The nonzero output positions have indices 0≤i≤d−h. Their equations are

$$
y_i=t_h x_{i+h}+\sum_{k=h+1}^{d-i}t_k x_{i+k}.
$$

Starting with i=d−h and descending to zero, recover

$$
x_{i+h}=t_h^{-1}\left(y_i-\sum_{k=h+1}^{d-i}t_k x_{i+k}\right).
$$

Retain the h coordinates x_0,...,x_(h−1) as anchors. The result is an exact inverse over F_p, with only division by the known unit t_h. The h anchors are necessary among linear scalar observations by the kernel dimension and sufficient by the inverse. The same recursion works for modules over F_p. It does not imply recovery of discarded coefficients without anchors, or a lossless arbitrary real differentiation procedure.

For all cancellation cases the exact formula remains valid with h computed from the signed-Stirling coefficient table and the actual denominator c. The closed form for h=K is asserted only when its stated noncancellation hypothesis is satisfied.

## 6. Examples and interpretation

| Degree d | Order r | Prime p | Exact v_p(c) | First nonzero h | Rank |
|---:|---:|---:|---:|---:|---:|
| 30 | 2 | 3 | 4 | 18 | 13 |
| 30 | 3 | 5 | 3 | 15 | 16 |
| 30 | 4 | 5 | 4 | 20 | 11 |
| 30 | 2 | 2 | 6 | 16 | 15 |
| 30 | 5 | 5 | 5 | 25 | 6 |
| 15 | 2 | 3 | 3 | 12 | 4 |
| 3 | 2 | 2 | 0 | 2 | 2 |

The fourth and final rows illustrate cancellation cases computed by exact signed-Stirling arithmetic; they are not evaluations of the conditional closed formula. The other listed cases satisfy the noncancellation condition.

The same integer matrices act componentwise on golden coefficient pairs and other additive coefficient modules. If reduced coefficients belong to an extension field of characteristic p, the rank over that extension is unchanged, since the nonzero minor and row reduction use only the prime field. This makes the reconstruction applicable to the native golden coefficient algebra wherever an appropriate residue-field realization is used. It does not require the 600-cell geometry, and it is not a theorem of physical dynamics.

## 7. Standalone exact reproduction

The following Python 3 code was executed in this research session. It uses only the standard library and integer/rational arithmetic. Signed Stirling coefficients are generated by their independent recurrence, rather than the balanced composition formula. The matrix rank is independently obtained by elimination, and the decoder is tested against deterministic vectors.

~~~python
from math import factorial, comb, lcm
from fractions import Fraction
N=100; R=16
s=[[0]*(R+1) for _ in range(N+1)];s[0][0]=1
for n in range(1,N+1):
    for r in range(1,min(n,R)+1):
        s[n][r]=s[n-1][r-1]-(n-1)*s[n-1][r]
C={r:[Fraction(factorial(r)*s[k][r],factorial(k))
      for k in range(N+1)] for r in range(1,R+1)}
primes=[p for p in range(2,N+1)
        if all(p%i for i in range(2,int(p**.5)+1))]
def vp(x,p):
    x=abs(x);assert x;v=0
    while x%p==0:v+=1;x//=p
    return v
def val(x,p):return vp(x.numerator,p)-vp(x.denominator,p)
def bound(d,r,p):
    u=1;a=0
    while r*u*p<=d:u*=p;a+=1
    b=(d-r*u)//((p-1)*u)
    return r*a+b,(r-b)*u+b*p*u,b
counts={'denom':0,'sharp':0,'cancel':0,'rank':0,'reconstruction':0}
ex=None
for r in range(1,R+1):
    c=C[r];D=1
    for d in range(r,N+1):
        D=lcm(D,c[d].denominator)
        for p in primes:
            V,k,b=bound(d,r,p);e=vp(D,p)
            assert max(0,V-vp(factorial(r),p))<=e<=V
            counts['denom']+=1
            if comb(r,b)%p:
                assert e==V
                q=next(i for i in range(r,d+1) if val(c[i],p)==-e)
                assert q==k
                residue=c[k]*p**e
                assert residue.denominator%p
                assert residue.numerator*pow(residue.denominator,-1,p)%p \
                       ==((-1)**(k+r)*comb(r,b))%p
                counts['sharp']+=1
            elif e<V:
                counts['cancel']+=1;ex=ex or (d,r,p,V,e)
            if d<=24 and r<=8 and p<=13:
                cs=[int(D*v)%p for v in c[:d+1]]
                h=next(i for i,v in enumerate(cs) if v);n=d+1
                A=[[cs[j-i] if j>=i else 0 for j in range(n)]
                   for i in range(n)];rank=0
                for j in range(n):
                    i=next((i for i in range(rank,n) if A[i][j]),None)
                    if i is None:continue
                    A[rank],A[i]=A[i],A[rank]
                    v=pow(A[rank][j],-1,p)
                    A[rank]=[v*x%p for x in A[rank]]
                    for i in range(rank+1,n):
                        v=A[i][j]
                        if v:A[i]=[(x-v*y)%p for x,y in zip(A[i],A[rank])]
                    rank+=1
                assert rank==n-h;counts['rank']+=1
                x=[(j*j+3*j+d+r)%p for j in range(n)]
                y=[sum(cs[j-i]*x[j] for j in range(i,n))%p for i in range(n)]
                z=x[:h]+[0]*(n-h)
                for j in range(d,h-1,-1):
                    i=j-h
                    z[j]=(y[i]-sum(cs[k-i]*z[k] for k in range(j+1,n))) \
                         *pow(cs[h],-1,p)%p
                assert z==x;counts['reconstruction']+=n
print(counts,ex)
~~~

Executed output on 15 December 2026:

~~~text
{'denom': 37000, 'sharp': 34642, 'cancel': 2309,
 'rank': 984, 'reconstruction': 14880} (3, 2, 2, 1, 0)
~~~

All assertions passed. Among the 2,358 cases excluded by the noncancellation condition, 2,309 had a strictly smaller denominator exponent than the composition-product bound; in the remaining 49 the bound was still attained at a later index. These counts concern degrees through 100, derivative orders through 16 and the primes through 97, not an asymptotic frequency claim. The test of matrix ranks uses degrees through 24, derivative orders through eight and primes through 13. The script is a formatting-equivalent transcription of the executed file; the appended example-printing diagnostics of that file are omitted here.

## 8. Literature, originality and limitations

* Bakir Farhi, *On the derivatives of the integer-valued polynomials*, arXiv:1810.07560 (2018), https://arxiv.org/abs/1810.07560 . Theorem 3.1 establishes the exact lcm denominator, Theorem 3.2 its relation to q_(d,r), and Proposition 4.1 the Stirling expression. The paper also studies the uniform denominator over every derivative order. Those results are prior work, not claimed here.
* *On the p-adic valuation of Stirling numbers of the first kind*, arXiv:1605.07424, https://arxiv.org/abs/1605.07424 . More generally the valuations of first-kind Stirling numbers are an established and substantial research subject.
* Prime Framework public preprints 005 and 009, https://github.com/KromeMint/Published-For-Public-Review . The finite logarithmic derivative and Newton boundary reconstruction motivate the present arithmetic investigation.

The explicit contribution is the balancing formula for the composition-product prime exponent, the first attaining coefficient under the noncancellation condition, and the associated sharp modular rank and anchored reconstruction. A targeted literature review located the closely related Farhi theorem, so it is important to distinguish the present extension and derivation from that existing denominator result. Priority for the new statements has not been established exhaustively. The small-characteristic cancellation problem outside the stated condition is not solved in closed form.

Standalone mathematical preprint; AI-assisted synthesis and verification; not peer reviewed. No claim about physical computation, hardware speed, or arbitrary-function differentiation is made.
