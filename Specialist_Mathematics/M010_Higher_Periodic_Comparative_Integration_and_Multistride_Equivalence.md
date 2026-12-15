# Higher periodic comparative integration: integral obstructions, sharp anchors and multistride equivalence

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M010 · 15 December 2026 · Version 1.0

## Abstract

For a periodic String of length N, we classify the obstruction to solving the r-th comparative integration equation (E−I)^r x=y. The integral cokernel splits into one free constant obstruction and a finite group of order N^(r−1). We identify that finite group with the cokernel of a triangular binomial matrix of size r−1, which is exactly the repetition multiplier of the path-moment construction M008. This gives a constructive connection between temporal repetition and periodic integration. In characteristic p the rank is N−min(r,p^v_p(N)); a matching number of consecutive anchors suffices for exact reconstruction. We obtain local Smith formulas for squarefree prime factors at every order, and for arbitrary prime powers at the first p+1 integration orders. A multistride theorem further shows that any collection of equal-order comparative measurements is integrally equivalent, as a row module, to the single comparative at the gcd of the strides and the period. Integer reconstruction is given by cumulative addition and explicit divisibility tests. The underlying cyclic augmentation-ideal and Smith theory is established mathematics; the contribution under review is the explicit comparative integration formulation, its connection with repetition moments, and the multistride and anchored reconstruction consequences.

## 1. Definitions and relationship to String Mathematics

Let N≥1 and let M be an additive abelian group. A periodic String is x=(x_0,...,x_(N−1))∈M^N with indices modulo N. Define E by (Ex)_i=x_(i+1), and Δ=E−I. The higher comparative String is Δ^r x, r≥1. The integration problem is to recover x from y=Δ^r x and a declared set of anchors.

For nonperiodic polynomial Strings, the Newton basis e_j(n)=binom(n,j) obeys Δ e_(j+1)=e_j. Thus an anchored antidifference always exists in the enlarged Newton degree class, by shifting its coefficient column. The same is not true in the periodic degree class: requiring closure creates arithmetic consistency conditions.

All calculations here concern linear finite differences, not ordinary physical differentiation. The notation R for a repetition count in M008 is independent of the coefficient ring Z[φ]. Every integer identity applies componentwise to a golden pair, quaternion additive coefficient, or other additive module. No division by a general coefficient is silently assumed.

## 2. Theorem 1 — Exact integral obstruction group

Let Δ act on Z^N. Define

$$
C_N(t)=\frac{(1+t)^N-1}{t}
=\sum_{k=0}^{N-1}\binom N{k+1}t^k.
$$

For l=r−1 define the l×l lower triangular integer matrix

$$
B_{N,l}[i,j]=
\begin{cases}
\binom N{i-j+1}&i\ge j,\\
0&i<j,
\end{cases}
$$

using zero binomial coefficients beyond N. The empty matrix has trivial cokernel.

**Theorem.** There is an isomorphism of abelian groups

$$
\boxed{\operatorname{coker}(\Delta^r)
\cong \mathbb Z\oplus\operatorname{coker} B_{N,r-1}.}
$$

The finite summand has order exactly N^(r−1). In particular the nonunit nonzero Smith factors of Δ^r are precisely those of B_(N,r−1), with the remaining nonzero factors padded by units and one zero factor for the free summand.

**Proof.** Identify a vector x with Σ_i x_i X^(-i) in Z[X,X^−1]/(X^N−1). Then E corresponds to multiplication by X. Put t=X−1. The group ring is Z[t]/(t C_N(t)); X=1+t is already a unit there. Quotienting by Δ^r gives

$$
\mathbb Z[t]/(t^r,tC_N(t)).
$$

All relations in the ideal have zero constant term, so the additive constant coefficient splits off as a free Z. Its kernel is represented by multiples t f(t), with the relation t f in the defining ideal exactly when f belongs to (t^(r−1),C_N). This follows by cancellation of t in Z[t]. Therefore the remaining summand is Z[t]/(t^(r−1),C_N). In the basis 1,t,...,t^(r−2), multiplication by C_N is represented by B_(N,r−1). Its diagonal entries are all N, so its determinant is N^(r−1), proving finiteness and order. QED.

The free cokernel coordinate in this polynomial representation is evaluation at X=1, i.e. the sum of y. It is an obstruction on the output, distinct from the additive constant ambiguity in the input.

### Comparison with repeated path moments

M008 studies repeated observation polynomials. For a path of period L repeated N times the multiplier is

$$
\sum_{j=0}^{N-1}(1+t)^{jL}.
$$

For L=1 it is precisely C_N(t). More generally M008 allows any truncation of the multiplier polynomial as a Toeplitz operation; at truncation length l the period-one repetition multiplier is B_(N,l). Hence the torsion obstruction to r-th periodic integration is exactly the obstruction of the period-one repetition multiplier acting on a formal moment window of length r−1. This is an algebraic identification of matrices, not a claim that a one-slot physical path has r−1 independent observations.

This connects the same comparative polynomial to two different operations: repeated chronological moment weighting and closure of repeated antidifferences. Both are classical consequences of the cyclic group ring presentation, made explicit in the framework's reconstruction conventions.

## 3. Theorem 2 — Exact integer integration without arbitrary division

For integer input y, let v=y. Repeat the following operation for j=1,...,r:

1. If Σ_i v_i≠0, reject the integration request.
2. Form the anchored primitive u_0=0, u_i=Σ_(k=0)^(i−1) v_k.
3. If j<r, require N to divide −Σ_i u_i; if it does, add the integer constant −Σ_i u_i/N to every entry of u. Otherwise reject.
4. Replace v by u.

If every step succeeds, return v. Add any prescribed final constant to set the desired original anchor.

**Theorem.** This algorithm accepts exactly the image Δ^r(Z^N), and returns its unique solution with x_0=0.

Proof. A first primitive exists exactly when the cycle sum is zero: the cumulative construction then closes, and every other primitive differs by a constant. In any integration stage except the final one, that primitive must itself admit a further periodic primitive, so its sum must be zero. Among integer constant adjustments there is exactly one that makes the sum zero if and only if N divides the required correction. Thus every rejection is necessary. Conversely every accepted stage supplies a genuine periodic primitive of its predecessor, so r accepted stages give Δ^r x=y. Over Z the kernel of Δ^r consists only of constants: this follows either from the rational diagonalization of E or by successively using the zero-sum condition on intermediate constants. Thus the final anchor fixes the solution uniquely. QED.

The algorithm uses cumulative addition, subtraction and exact divisibility checks. A successful quotient is an integer; it is not a presumed unit of the coefficient ring. In characteristic dividing N the sum correction can instead have multiple solutions or none, so this exact integer algorithm must not be imported unchanged into that setting.

For r=1, the sole condition is zero sum. For r=2, the second condition is that the sum of the anchored primitive be divisible by N. Theorem 1 quantifies the aggregate index of the successive additional integral conditions for all r, regardless of whether they are independent modulo any particular prime.

## 4. Theorem 3 — Modular rank and sharp consecutive anchors

Let K be a field of characteristic p, and put h=min(r,p^v_p(N)). Then

$$
\boxed{\operatorname{rank}_K(\Delta^r)=N-h.}
$$

Proof. Write N=p^s m with p not dividing m. In K[X],

$$
X^N-1=(X^m-1)^{p^s}.
$$

The root X=1 is simple in X^m−1, so its multiplicity in X^N−1 is precisely p^s. The cokernel of multiplication by (X−1)^r in K[X]/(X^N−1) is the quotient by the gcd of those two polynomials, namely (X−1)^h, hence has dimension h. The rank statement follows. In characteristic zero the same argument gives h=1. QED.

**Consecutive-anchor theorem.** For every consistent output y over K, any h consecutive original entries determine the entire original String uniquely.

Proof. For 0≤k<h, let f_k(n)=binom(n,k) reduced from integer values modulo p. These are periodic of length N: by the binomial multiplication formula and the vanishing of the coefficients of (1+z)^N below degree p^s except at degree zero, binom(n+N,k)=binom(n,k) modulo p for k<p^s. Pascal's identity gives Δf_k=f_(k−1), hence Δ^r f_k=0. Their evaluations at 0,...,h−1 form a triangular matrix of determinant one. Consequently the h functions are independent and, by the rank formula, form a basis of the kernel.

At any consecutive window a,...,a+h−1, the translation rule for binomial coefficients is triangular with diagonal one, so the evaluation matrix remains invertible. Given one solution x*, adjust it by a unique kernel combination to match those h entries. The needed coefficients can be found by successive differences of the anchor discrepancies in that window. Fewer than h scalar linear anchors cannot distinguish the kernel by dimension. QED.

The construction uses integer binomial values reduced modulo p. It does not identify these functions with the formal polynomial binom(X,k) over a field in which k! may vanish. When h exceeds p, their integer-index dependence can involve more than the residue n mod p, exactly as required by the periodic clock.

For a modulus m≥2, write d_i for the N−1 positive Smith factors of Δ^r. The total homogeneous kernel cardinality on (Z/m)^N is

$$
m\prod_{i=1}^{N-1}\gcd(m,d_i).
$$

This follows by reducing the unimodular Smith basis changes. Rank and cardinality must not be conflated for a composite coefficient modulus.

## 5. Theorem 4 — Local integral Smith formulas

Let l=r−1 and suppose p^s exactly divides N, s≥1. Work over the p-adic integer ring Z_p. The p-primary torsion is the cokernel of multiplication by C_N on Z_p[t]/(t^l).

Write N=p^s m with m a p-adic unit. The identity

$$
C_N(t)=C_{p^s}(t)\sum_{j=0}^{m-1}(1+t)^{jp^s}
$$

shows that the local matrix is equivalent to B_(p^s,l), since the second factor has unit constant m. This reduces the full local problem to a prime-power period without enlarging the coefficient module.

### Case A: s=1, arbitrary order

Let d=p−1 and write l=ad+b, 0≤b<d. Then the p-primary invariant exponents, with zero exponents omitted, are

$$
\boxed{a\text{ repeated }d-b\text{ times},\qquad
a+1\text{ repeated }b\text{ times}.}
$$

Proof. C_p(t)=p+binom(p,2)t+...+t^(p−1) is Eisenstein at p. The ring Z_p[t]/(C_p) is the integer ring of the totally ramified cyclotomic extension of degree d, with t as uniformizer and p equal to a unit times t^d. Thus the local cokernel is that ring modulo t^l. For j≥1 the dimension over F_p of p^(j−1) times this quotient modulo p^j times it is

$$
\max(0,\min(d,l-(j-1)d)).
$$

This counts the cyclic invariant exponents at least j. The dimensions are d for j≤a, b for j=a+1 and zero thereafter, proving the formula. This is the same standard local-field argument used in M008 and applies also to p=2. QED.

For squarefree N, apply this independently at every prime divisor. To recover the ordinary integer invariant factors, sort each prime's exponent list in increasing order, pad on the left by zeros to length N−1, then multiply the aligned prime powers. For N=1 the torsion is trivial. This gives the entire integral Smith form for all orders when N is squarefree.

### Case B: arbitrary s, early orders

For 1≤l<p, the p-primary exponent list is s repeated l times. Indeed for 1≤k<p the identity binom(N,k)=(N/k)binom(N−1,k−1) gives valuation s, because k and each factor (N−j)/j for 1≤j<k are p-adic units. Thus B_(N,l) is p^s times an invertible lower triangular matrix over Z_p.

At l=p the exponent list is

$$
\boxed{s-1,\ \underbrace{s,\ldots,s}_{p-2},\ s+1}
$$

again omitting zeros. To prove this, note that v_p(binom(N,p))=s−1 by the same identity. The only entry with valuation below s is the bottom-left corner. Write B=p^s U+c e_(p−1)e_0^T, where U is invertible lower triangular with a unit diagonal and c has valuation s−1. Left multiplication by U^-1 leaves its last basis column a unit multiple of that same column. The matrix becomes p^s I plus a single bottom-left entry of valuation s−1. Its middle p−2 coordinates split off; the remaining 2×2 block has first invariant valuation s−1 (minimum entry valuation) and determinant valuation 2s. The last invariant is therefore s+1. QED.

The case s>1 and l>p is not classified by these formulas; the binomial presentation nevertheless remains exact, and the rank and determinant theorems remain valid.

## 6. Theorem 5 — Multistride integral equivalence

Let s_1,...,s_k be positive strides on a periodic String of length N. Define Δ_s=E^s−I. Fix a common order r≥1 and put

$$
g=\gcd(N,s_1,\ldots,s_k).
$$

Consider the stacked operator

$$
\mathcal D x=(\Delta_{s_1}^r x,\ldots,\Delta_{s_k}^r x).
$$

**Theorem.** The integer row module of the stacked matrix is exactly the integer row module of Δ_g^r. Consequently they have the same nonzero Smith factors and the same kernel over every additive abelian coefficient group. Their common obstruction is governed by g disjoint cycles of length N/g, rather than by the separate stride lengths.

Proof. In Z[X], the polynomials X^a−1 and X^b−1 generate the ideal (X^gcd(a,b)−1). This follows from the identity X^a−1−X^(a−b)(X^b−1)=X^(a−b)−1 for a≥b, applying the Euclidean algorithm on exponents. Iterating over the strides and N gives

$$
\sum_{i=0}^k u_i(X)(X^{s_i}-1)=X^g-1,\quad s_0=N,
$$

with integer polynomials u_i. Divide this polynomial equality by X^g−1, writing F_i=(X^{s_i}−1)/(X^g−1). Then Σ_i u_i F_i=1. Raise the equality to exponent (k+1)(r−1)+1. In every expanded term at least one F_i has exponent ≥r, by the pigeonhole principle. Grouping terms therefore gives integer polynomial coefficients v_i with Σ_i v_i F_i^r=1. Multiplying back by (X^g−1)^r gives

$$
(X^g-1)^r=\sum_{i=0}^k v_i(X)(X^{s_i}-1)^r.
$$

Substitute E for X; the term with s_0=N vanishes. Thus every row of Δ_g^r is an integer combination of rows of the measured blocks. Conversely each Δ_(s_i)^r is a polynomial in E times Δ_g^r because g divides s_i. Its rows are therefore integer combinations of the rows of Δ_g^r. This proves equality of the row modules and mutual reconstructibility of the two types of measurement over any additive group. Equal row modules give the same nonzero Smith factors, e.g. by adjoining zero rows and using the mutually generated integral lattices. QED.

The row-module assertion is stronger than equality of rational rank or equality of kernels over one field. The polynomial construction is finite and division-free as an operator identity; it does not bound the cost of expanding all coefficients or claim a minimum length Bézout representation.

For an arbitrary supplied tuple of measurements, compute the gcd-stride measurement using the exhibited v_i(E). It is consistent precisely when it is in the image of Δ_g^r and every original block agrees with the corresponding multiplier F_i(E)^r applied to it. This gives a complete two-part consistency test. The theorem applies to equal-order differences; mixed derivative orders require separate analysis.

The shift E^g partitions the N labels into g cycles of length n=N/g. Hence over integers the torsion order for the square representative Δ_g^r is n^(g(r−1)); its free cokernel rank is g. For the rectangular stack there may be additional free output relations, but its nonzero Smith factors are unchanged. Over characteristic p its rank is

$$
\boxed{N-g\min(r,p^{v_p(N/g)}).}
$$

Exactly g min(r,p^v_p(N/g)) anchors, arranged consecutively along each gcd-stride cycle, suffice and are necessary among scalar linear anchors. This follows from Theorem 3 on each independent cycle.

As an example, on N=30, strides 6 and 10 have g=2. All joint second-order comparative data are equivalent to two independent second differences on length-15 Strings. The third-order stack has rank 28 in characteristic two and rank 24 in characteristics three and five. On the same carrier, strides 5 and 6 have g=1; measuring both is integrally equivalent to the single unit-stride comparison at the same order. This does not mean that physical H5 and H6 clocks are automatically the declared powers of one E; that identification is a separate architectural premise.

## 7. Representative native obstruction census

The following entries list only nonunit positive Smith factors; each system also has one zero factor and sufficient unit factors to give N total positions.

| Period N | Order r | Nonunit factors |
|---:|---:|---|
| 5 | 2 | 5 |
| 5 | 8 | 5,25,25,25 |
| 6 | 3 | 3,12 |
| 15 | 4 | 5,15,45 |
| 30 | 2 | 30 |
| 30 | 3 | 15,60 |
| 30 | 5 | 5,5,45,720 |
| 30 | 8 | 5,25,675,259200 |

In particular the order-three comparison on a thirty-position clock has torsion Z/15⊕Z/60. It has one rational blind dimension, two binary blind dimensions, and three blind dimensions in each of characteristics three and five. These distinctions are arithmetic properties of the declared finite comparative module, not a count of independent physical memory states.

## 8. Reproduction certificate

The following Python 3 plus SymPy code was executed in equivalent component files on 15 December 2026. It verifies the full nonunit Smith list against the binomial presentation, the torsion order, characteristic ranks, anchored integer reconstruction, rejection of inconsistent outputs and equal Smith forms of multistride stacks. The final test checks the early-order local formula for several prime-power periods, including powers beyond the range of the full cyclic-matrix tests.

~~~python
from math import comb,gcd,prod
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def shift(n,s):
    return Matrix(n,n,lambda i,j:int(j==(i+s)%n))
def snf(A):
    D=smith_normal_form(A,domain=ZZ)
    return [abs(int(D[i,i])) for i in range(min(D.shape))]
def vp(n,p):
    v=0
    while n%p==0:n//=p;v+=1
    return v
def local(d,p):
    a,b=divmod(d,p-1)
    return [e for e in [a]*(p-1-b)+[a+1]*b if e]
def rankmod(A,p):
    a=[[int(v)%p for v in r] for r in A.tolist()];k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        u=pow(a[k][j],-1,p);a[k]=[u*x%p for x in a[k]]
        for i in range(k+1,len(a)):
            if a[i][j]:
                u=a[i][j]
                a[i]=[(x-u*y)%p for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k
def diff(x,s=1):
    return [x[(i+s)%len(x)]-v for i,v in enumerate(x)]
def primitive(y,r):
    n=len(y);v=y[:]
    for j in range(r):
        if sum(v):return None
        u=[0]
        for x in v[:-1]:u.append(u[-1]+x)
        if j<r-1:
            t=-sum(u)
            if t%n:return None
            u=[x+t//n for x in u]
        v=u
    return v

counts=dict(smith=0,rank=0,local=0,decode=0,reject=0,multistride=0)
for n in range(2,31):
    D=shift(n,1)-Matrix.eye(n);A=Matrix.eye(n)
    for r in range(1,9):
        A=A*D;s=snf(A);z=[v for v in s if v>1]
        l=r-1
        C=Matrix(l,l,lambda i,j:comb(n,i-j+1) if 0<=i-j<n else 0)
        assert z==([v for v in snf(C) if v>1] if l else [])
        assert s.count(0)==1 and prod(z)==n**l
        counts['smith']+=1
        for p in (2,3,5,7,11):
            assert rankmod(A,p)==n-min(r,p**vp(n,p))
            counts['rank']+=1
            if n%p==0 and n%(p*p):
                assert sorted(vp(v,p) for v in z if v%p==0)==local(l,p)
                counts['local']+=1
        x=[(i*i+3*i+n*r)%23-11 for i in range(n)];y=x[:]
        for _ in range(r):y=diff(y)
        u=primitive(y,r)
        assert u==[v-x[0] for v in x]
        counts['decode']+=n
        y[0]+=1;assert primitive(y,r) is None
        counts['reject']+=1
for n in range(2,15):
    for a in range(1,n):
        for b in range(a,n):
            g=gcd(n,gcd(a,b));D=shift(n,g)-Matrix.eye(n)
            A=shift(n,a)-Matrix.eye(n);B=shift(n,b)-Matrix.eye(n)
            for r in (1,2,3):
                assert snf((A**r).col_join(B**r))==snf(D**r)
                counts['multistride']+=1
print(counts)
assert counts==dict(smith=232,rank=1160,local=208,decode=3712,
                    reject=232,multistride=1365)

count=0
for p in (2,3,5,7,11):
    for s in (1,2,3,4):
        for m in (1,2,3,7):
            if m%p==0:continue
            n=p**s*m
            for l in range(1,p+1):
                C=Matrix(l,l,lambda i,j:comb(n,i-j+1) if i>=j else 0)
                D=snf(C)
                assert sorted(vp(v,p) for v in D)==(
                    [s]*l if l<p else [s-1]+[s]*(p-2)+[s+1])
                count+=1
assert count==400
print('early-order prime-power checks',count)
~~~

Fresh executed results:

| Verification | Count |
|---|---:|
| Cyclic versus binomial Smith forms | 232 |
| Independent modular ranks | 1,160 |
| Squarefree local exponent checks | 208 |
| Integer reconstructed coordinates | 3,712 |
| Inconsistent inputs rejected | 232 |
| Multistride versus gcd-stride Smith forms | 1,365 |
| Early-order prime-power checks | 400 |

All executed assertions passed. The inconsistent test perturbs a valid output by one at a single coordinate; it checks a zero-sum failure, not all higher divisibility failures. The proof establishes the complete rejection criterion. Consecutive modular anchor sufficiency is proved symbolically rather than counted as a separate computational test. The multistride tests compare Smith forms; the stronger equality of integer row modules follows from the polynomial proof. No historical hardware or physics workload is rerun.

## 9. Prior mathematics and research positioning

* *Quotients of the augmentation ideal of a group ring by powers of itself*, Illinois Journal of Mathematics 19 (1975), https://doi.org/10.1215/ijm/1256050919 . Prior literature directly addresses augmentation ideal quotients.
* *A basis for augmentation quotients of finite abelian groups*, Journal of Algebra, https://www.sciencedirect.com/science/article/pii/S0021869310004060 . Related finite-abelian group ring theory.
* Peter Sin, *Smith Normal Forms of Incidence Matrices*, https://arxiv.org/abs/1401.8210 . General integral invariant-factor background.
* Prime Framework public preprints 005 and 009; specialist M008, integral path moments, and M009, higher-order Root String differential reconstruction, https://github.com/KromeMint/Published-For-Public-Review . The earlier native periodic antidifference, finite Newton calculus and repetition multiplier are the direct internal starting points.

The cyclic augmentation presentation, cyclotomic ramification, binomial inversion and ideal-theoretic ingredients are standard. We do not claim novelty of those subjects or of the general problem of augmentation quotients. The contribution presented for review is the explicit comparative reconstruction synthesis, the shared repetition/integration obstruction, exact modular consecutive anchors, local formulas in the stated domains and the integral multistride equivalence. A preliminary literature search located substantial closely related work; it is not a comprehensive priority review. The full Smith classification for higher orders at non-squarefree prime powers remains a separate problem.

Standalone mathematical preprint; AI-assisted synthesis and exact verification; not peer reviewed. No physical time law or hardware speed claim is made.
