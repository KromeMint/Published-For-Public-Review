# Integral reconstruction of ordered path moments and arithmetic obstructions under repetition

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M008 · 15 December 2026 · Version 1.0

## Abstract

We replace ordinary power-weighted path moments by binomial comparative moments to obtain a unimodular observation system on an ordered finite path. This makes reconstruction valid over arbitrary additive abelian groups, including golden coefficients and additive quaternion values, without dividing by factorials. For a path whose observation String repeats R times with period L, the first L binomial moments have determinant R^L. Over characteristic p their rank is exactly max(0,L−p^{v_p(L)}(p^{v_p(R)}−1)). The same expression identifies the first potentially nonzero moment and gives a sharp delayed window of L moments that restores the full period. When p does not divide L and v_p(R)=1, we additionally determine the complete p-primary Smith exponents by an Eisenstein cyclotomic argument. These results extend the native ordered path-moment composition of public preprint 007. Independent exact tests include 2,400 modular ranks, 96 determinants, 122 p-primary Smith computations, 1,200 delayed reconstructions, and 6,400 composition identities. The ingredients of binomial inversion, Hasse differentiation and cyclotomic ramification are classical; the contribution is the explicit path-repetition reconstruction and obstruction formulas.

## 1. Ordered Strings and their moments

Let M be any additive abelian group. An ordered path of length L supplies observations a_0,...,a_(L−1) in M. For a quaternion-valued observation, M is the additive quaternion module; products of quaternions are not commuted. An example from the IAM is the oriented area contribution of each successive edge. The path endpoints, signed phase and the observation rule are declared separately. Recovering these observations need not recover the entire path, since a geometric observation may not be injective.

Define the ordinary power moments A_k=Σ_t t^k a_t (with t^0=1), and the binomial comparative moments

$$
B_k=\sum_{t=0}^{L-1}\binom tk a_t.
$$

Binomial coefficients here are evaluated as integers before acting on M. They are not calculated by division in a field of small characteristic. Introduce the formal polynomial

$$
F(z)=\sum_{t=0}^{L-1}a_t(1+z)^t=\sum_{k=0}^{L-1} B_kz^k.
$$

With scalar coefficients this is the Hasse–Taylor expansion at one of Σ a_t X^t. With module coefficients the same formula follows by integer multiplication and addition. The observation order is retained in the exponent.

## 2. Theorem 1 — Exact integral path reconstruction

The binomial moment map from M^L to M^L is an additive bijection, with inverse

$$
\boxed{a_j=\sum_{k=j}^{L-1}(-1)^{k-j}\binom kj B_k.}
$$

Proof. Substitute z=X−1 into F. The coefficient of X^j on the left is a_j. On the right the binomial expansion gives the stated inverse. Equivalently the matrix with entries binom(t,k), row k and column t, is upper triangular with diagonal one and hence unimodular. QED.

For the ordinary moment map, write t^k=Σ_{j=0}^k S(k,j) j! binom(t,j), where S(k,j) are Stirling numbers of the second kind. This identity follows by expanding powers in falling factorials, or by induction with t times the j-th falling factorial equal to the (j+1)-st plus j times the j-th. The matrix of Stirling coefficients is lower triangular with diagonal one. Thus the ordinary moment matrix is integrally equivalent to diag(0!,1!,..., (L−1)!). These form its Smith normal form since each divides the next.

Consequently ordinary moments of orders zero through L−1 have rank min(p,L) in characteristic p, while binomial moments have rank L. Indeed every higher ordinary power is also redundant on the residues t mod p. Over Z/mZ the ordinary kernel has cardinality Π_{k=0}^{L−1} gcd(m,k!). This is an arithmetic obstruction rather than a numerical conditioning effect. The binomial coordinate system removes that obstruction on a single traversal.

## 3. Theorem 2 — Comparative composition and reversal

Let w,v be chronological words, with lengths L_w,L_v, and endpoint maps P_w,P_v. An edge observation may depend on its starting state u, and on the specified chronological word. Let F_w(u;z) be its binomial moment polynomial. If the edge rule for v is the same when executed after w, then

$$
\boxed{F_{wv}(u;z)=F_w(u;z)+(1+z)^{L_w}F_v(P_wu;z).}
$$

Here the endpoint map of wv is P_v∘P_w. Coefficient extraction gives

$$
B_k(wv)(u)=B_k(w)(u)+\sum_{j=0}^k
\binom{L_w}{k-j}B_j(v)(P_wu).
$$

Proof. The second word's local edge index t becomes L_w+t in the concatenation. Expanding the corresponding power of 1+z proves the formula. Associativity follows from the exponent addition and endpoint-map composition. QED.

The formula remains exact when truncated modulo z^d. Hence the first d moments of a specified repeated word can be evaluated by repeated squaring of the triple (endpoint map, length, truncated moment polynomial), in logarithmically many word-composition steps. This is not a bound on bit complexity or physical execution time. General unrelated words need not admit a compressed specification.

For an oriented edge cost that changes sign under exact path reversal, let w have length L and endpoint P_wu. Then

$$
F_{w^{-1}}(P_wu;z)=-(1+z)^{L-1}F_w(u;-z/(1+z)).
$$

Indeed each reversed observation has index L−1−t and value −a_t. This identity is a polynomial after simplification and may also be interpreted in formal series, where 1+z is a unit. It retains the chronological factor order in the path definition; it is not an unordered quaternion-product identity.

## 4. Theorem 3 — Repetition determinant and complete field rank

Assume the observation sequence is exactly periodic with length L and repeated a positive integer R times. L need not be the least period; we seek recovery of L independently variable slots. This premise holds, for example, when a repeated closed word returns to the same state and the observation rule has no extra epoch dependence. A nonclosed word may need several repetitions to make a complete observation period.

Let the first L global binomial moments be b_0,...,b_(L−1). The entire repeated polynomial is

$$
G(z)=C_{L,R}(z)F(z),\qquad
C_{L,R}(z)=\sum_{r=0}^{R-1}(1+z)^{rL}.
$$

The matrix of the first L moments in terms of the L period slots is

$$
T_{k,j}=\sum_{r=0}^{R-1}\binom{j+rL}{k},
\qquad 0\le k,j<L.
$$

Let U be the single-period binomial moment matrix of Theorem 1. The factorization T=DU holds, where D is lower triangular Toeplitz with D_(k,j)=[z^{k−j}]C_{L,R}(z) for k≥j, and zero otherwise. Its diagonal is R. Therefore

$$
\boxed{\det T=R^L.}
$$

This is an integer identity. The image index in Z^L is R^L. Over an arbitrary commutative unital ring the map is invertible precisely when R is a unit (by the determinant criterion). Over Z it is injective, but need not be surjective; a consistent integer readout is reconstructed by successive exact divisibility checks:

$$
B_k=(b_k-\sum_{j=0}^{k-1}c_{k-j}B_j)/R,
\qquad c_i=[z^i]C_{L,R}.
$$

The first theorem then recovers a_j. These are exact divisions on the consistent integer image, not operations licensed in a ring where R is not invertible.

Now let K be a field of prime characteristic p, and let v_p(n) denote the exponent of p in the positive integer n. Define

$$
h=p^{v_p(L)}(p^{v_p(R)}-1).
$$

**Rank formula.**

$$
\boxed{\operatorname{rank}_K T=\max(0,L-h),\quad
\dim_K\ker T=\min(L,h).}
$$

Proof. In K[z], the geometric sum identity gives

$$
((1+z)^L-1)C_{L,R}(z)=(1+z)^{LR}-1.
$$

For a positive integer n=p^s n_0 with p not dividing n_0, Frobenius gives (1+z)^n−1=((1+z)^{n_0}−1)^{p^s}. Its z-adic order is exactly p^s because the coefficient of z in the inner polynomial is n_0, nonzero in K. Subtracting the two orders gives ord_z C=h. Thus C=z^h V(z) with V(0) nonzero. In K[z]/(z^L), multiplication by V is invertible, and multiplication by z^h has rank max(0,L−h). The single-period map U is invertible, so T has the same rank. QED.

This proves full rank whenever p does not divide R, regardless of whether p divides the native period. When p divides R, the first L moments lose exactly the stated dimension. It also proves that the kernel dimension is independent of all numerical phase values of the path.

## 5. Theorem 4 — Sharp delayed-moment recovery

In characteristic p, the first h global binomial moments of a repeated period vanish identically, even for arbitrary period coefficients. The next L moments, of orders h,...,h+L−1, form an invertible observation system on the original period slots.

Proof. From G=z^h VF, the delayed coefficients are the first L coefficients of VF. Their matrix on the B_k is lower triangular with nonzero constant diagonal V(0). Recursion recovers the B_k, then Theorem 1 recovers the a_j. Conversely the first h zero coefficients convey no information and fewer than L subsequent scalar observations cannot determine L independent scalar variables. Thus among initial consecutive windows the shortest sufficient prefix has h+L coefficients; the delayed L-coefficient window is optimal in observation count. QED.

More explicitly, let v_i=[z^{h+i}]C. The decoder is

$$
B_k=v_0^{-1}\left(b_{h+k}-\sum_{j=0}^{k-1}v_{k-j}B_j\right).
$$

The only division is by the proven field unit v_0, not by R. The theorem also works in any additive module over that field. The delayed window is within the full observation polynomial: ord C≤deg C=(R−1)L, so h+L−1≤RL−1.

The shift h is an arithmetic multiplicity, not physical time or a requirement to repeat the path a further h times. It refers to the order of moment weights evaluated on the same repeated observation String. Access to higher moments is an additional observation contract.

### Native examples

| Period L | Repetitions R | Characteristic p | Lost dimensions among first L | Optimal delayed window |
|---:|---:|---:|---:|---|
| 5 | 2 | 2 | 1 | 1..5 |
| 5 | 3 | 3 | 2 | 2..6 |
| 5 | 5 | 5 | 5 | 20..24 |
| 15 | 2 | 2 | 1 | 1..15 |
| 15 | 3 | 3 | 6 | 6..20 |
| 15 | 5 | 5 | 15 | 20..34 |
| 30 | 2 | 2 | 2 | 2..31 |
| 30 | 3 | 3 | 6 | 6..35 |
| 30 | 5 | 5 | 20 | 20..49 |

These are mathematical examples using native clock lengths, not an assertion that every path observable has all L slots independent or repeats after that period.

## 6. Theorem 5 — A full p-primary Smith classification

Assume p does not divide L and v_p(R)=1. Write L=a(p−1)+b, with integers a≥0 and 0≤b<p−1. The p-primary invariant factors of T that are nonunits are obtained from

$$
\boxed{\underbrace{p^a,\ldots,p^a}_{p-1-b},
\quad\underbrace{p^{a+1},\ldots,p^{a+1}}_{b}}
$$

by deleting unit factors and padding to L factors with units. In particular the sum of exponents is L. The formula determines the entire p-primary cokernel, not merely its rank modulo p. If R=p, there are no other prime factors in the determinant, so it determines the full integer Smith form.

Proof. Work over the p-adic integers Z_p. Since U is unimodular, the cokernel is that of multiplication by C on Z_p[z]/(z^L). The substitution y=(1+z)^L−1 has linear coefficient L, a p-adic unit. Its formal compositional inverse exists recursively and descends to an automorphism of the truncated ring, taking the ideal (z^L) to (y^L).

Write R=pr with r coprime to p. The multiplier becomes

$$
\sum_{i=0}^{R-1}(1+y)^i
=\left(\sum_{i=0}^{p-1}(1+y)^i\right)
\left(\sum_{j=0}^{r-1}(1+y)^{pj}\right).
$$

The second factor has unit constant r and is invertible in the truncated ring. The first is

$$
A_p(y)=((1+y)^p-1)/y
=p+\binom p2 y+\cdots+y^{p-1}.
$$

It is Eisenstein at p. By the standard Eisenstein local-field theorem, O=Z_p[y]/(A_p) is the ring of integers of the totally ramified degree d=p−1 cyclotomic extension, with y a uniformizer and p a unit times y^d. This includes p=2, where d=1. Consequently the p-adic cokernel is O/(y^L).

For each j≥1 the F_p dimension of p^{j−1}(O/(y^L))/p^j(O/(y^L)) is

$$
\max(0,\min(d,L-(j-1)d)).
$$

Indeed p^{j−1}O=y^{(j−1)d}O up to multiplication by a unit, and each successive uniformizer quotient has residue field F_p. If a finite p-primary abelian group has exponents e_i, this filtration dimension counts those e_i≥j, as seen directly on each cyclic summand. The displayed dimensions are d for j≤a, b for j=a+1, and zero after that. Hence the exponents are a with multiplicity d−b and a+1 with multiplicity b, with zero exponents omitted. This proves the formula. QED.

As a striking special case, for odd L and R=2 the first L repeated binomial moments have Smith factors

$$
1^{L-1},2^L.
$$

Thus the single binary blind direction represents one cyclic obstruction of order 2^L, not L independent order-two obstructions. For L=15,R=2 the cokernel is Z/32768Z. For L=5,R=3 it is Z/9Z ⊕ Z/27Z. These distinguish mod-p rank from integral information loss.

For arbitrary v_p(R)>1 or p dividing L, Theorem 3 still gives the exact field rank and determinant, but Theorem 5 does not claim the full p-primary Smith form. Those are separate integral classification problems.

## 7. Reproducible exact verification

Python 3 with SymPy for the independent determinant and Smith routines. The following code reproduces the exact executed test populations. No floating-point evaluations are used.

~~~python
from math import comb
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def choose(n,k):return comb(n,k) if n>=k else 0
def vp(n,p):
    a=0
    while n%p==0:n//=p;a+=1
    return a
def rank(A,p):
    A=[[v%p for v in r] for r in A]
    n=len(A);m=len(A[0]);r=0
    for j in range(m):
        i=next((i for i in range(r,n) if A[i][j]),None)
        if i is None:continue
        A[i],A[r]=A[r],A[i]
        c=pow(A[r][j],-1,p);A[r]=[v*c%p for v in A[r]]
        for i in range(r+1,n):
            c=A[i][j]
            if c:A[i]=[(u-c*v)%p for u,v in zip(A[i],A[r])]
        r+=1
        if r==n:break
    return r
def mat(L,R):
    return [[sum(choose(j+r*L,k) for r in range(R))
             for j in range(L)] for k in range(L)]

checks=smith=detchecks=recover=0
for L in range(1,21):
    for R in range(1,25):
        B=mat(L,R)
        for p in (2,3,5,7,11):
            h=p**vp(L,p)*(p**vp(R,p)-1)
            assert rank(B,p)==max(0,L-h)
            checks+=1
        x=[(j*j+7*j+L-R)%17-8 for j in range(L)]
        y=[sum(a*b for a,b in zip(r,x)) for r in B]
        c=[sum(choose(r*L,k) for r in range(R)) for k in range(L)]
        u=[]
        for k in range(L):
            a=y[k]-sum(c[k-j]*u[j] for j in range(k))
            assert a%R==0;u.append(a//R)
        z=[sum((-1)**(k-j)*comb(k,j)*u[k]
               for k in range(j,L)) for j in range(L)]
        assert z==x;recover+=L
        if L<=8 and R<=12:
            assert Matrix(B).det()==R**L;detchecks+=1
for p in (2,3,5,7,11):
    for L in range(1,17):
        if L%p==0:continue
        for R in (p,p*(3 if p==2 else 2)):
            D=smith_normal_form(Matrix(mat(L,R)),domain=ZZ)
            actual=sorted(vp(abs(int(D[i,i])),p) for i in range(L))
            d=p-1;a,b=divmod(L,d)
            expected=sorted([a]*(d-b)+[a+1]*b)
            expected=[v for v in expected if v]
            expected=[0]*(L-len(expected))+expected
            assert actual==expected;smith+=1
window=shiftchecks=compositions=0
for L in range(1,16):
    for R in range(1,17):
        for p in (2,3,5,7,11):
            h=p**vp(L,p)*(p**vp(R,p)-1)
            x=[(j*j+3*j+L+R)%p for j in range(L)]
            c=[sum(choose(r*L,k) for r in range(R))%p
               for k in range(h+L)]
            assert not any(c[:h]) and c[h]!=0
            y=[sum(x[j]*sum(choose(j+r*L,k) for r in range(R))
                   for j in range(L))%p for k in range(h+L)]
            assert not any(y[:h]);u=[]
            for k in range(L):
                u.append((y[h+k]-sum(c[h+k-j]*u[j] for j in range(k)))
                         *pow(c[h],-1,p)%p)
            z=[sum((-1)**(k-j)*comb(k,j)*u[k] for k in range(j,L))%p
               for j in range(L)]
            assert z==x;window+=1;shiftchecks+=L
for L in range(1,21):
    for R in range(1,21):
        a=[(j*j+2*L)%13-6 for j in range(L)]
        b=[(j*j+R)%11-5 for j in range(R)]
        for k in range(16):
            u=[sum(choose(t,i)*v for t,v in enumerate(a)) for i in range(k+1)]
            v=[sum(choose(t,i)*v for t,v in enumerate(b)) for i in range(k+1)]
            assert u[k]+sum(choose(L,k-i)*v[i] for i in range(k+1)) \
                   ==sum(choose(t,k)*v for t,v in enumerate(a+b))
            compositions+=1
assert (checks,detchecks,recover,smith)==(2400,96,5040,122)
assert (window,shiftchecks,compositions)==(1200,9600,6400)
print(checks,detchecks,recover,smith,window,shiftchecks,compositions)
~~~

Fresh Python execution of the equivalent component script on 15 December 2026 returned:

| Verification | Count |
|---|---:|
| Modular matrix rank comparisons | 2,400 |
| Exact determinant comparisons | 96 |
| Integer reconstructed coordinates | 5,040 |
| Independent p-primary Smith computations | 122 |
| Delayed-window reconstructions | 1,200 |
| Delayed-window reconstructed coordinates | 9,600 |
| Binomial composition coefficient comparisons | 6,400 |

All executed assertions passed. The integer and modular reconstruction cases each use a deterministic observation vector per parameter pair; general reconstruction follows from the proofs. The program does not benchmark quaternion hardware or rerun the historical trillion-edge composed word. The formatted code is equivalent to the executed script, not a separately executed extraction from the publication.

## 8. Literature and scope of contribution

* Integer-valued polynomial theory: classical binomial basis and Newton interpolation; see *Integer-Valued Polynomial Rings*, SageMath reference, https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/integer_valued_polynomials.html .
* Hasse derivatives are established in finite-field polynomial theory and multiplicity codes; see *Duals of multiplicity codes*, https://doi.org/10.1007/s10623-026-01812-2 .
* The cyclotomic Eisenstein and uniformizer statements are classical local-field results; see Romyar Sharifi, *Algebraic Number Theory*, Chapter 6, https://www.math.ucla.edu/~sharifi/notes/algnum-ch06.html .
* Prime Framework public preprints 005 and 007, https://github.com/KromeMint/Published-For-Public-Review . In particular 007, blob cc7ece8d995191e74db131007aaf9c54e300dbbf, Theorem 7 supplied the prior ordered power-moment composition law.

The binomial basis, Smith theory, geometric series and local cyclotomic ramification are established mathematics. The present derivation joins them to the ordered String path model, obtains the explicit repeated-path rank and sharp delayed observation formula, and computes a p-primary Smith specialization. Targeted searches located the classical mathematical ingredients, but did not certify originality of the specific repeated-observation formulas. No priority or physical-computation claim is made. Further independent review is invited.

**Review status:** standalone mathematics preprint; AI-assisted synthesis and exact verification; not peer reviewed.
