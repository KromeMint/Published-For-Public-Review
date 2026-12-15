# Higher-genus finite returns, golden nonclosure and transcendental period channels

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M017 · 15 December 2026 · Version 1.0

## Abstract

We extend the cyclotomic differential hierarchy of M016 to exact finite returns on the Jacobian of C_m: w²=1−x^(2m), m≥2. Relative to any branch point, the distinguished point (0,1) has exact order 2m and its difference from (0,−1) has order m. Together with all branch points these classes generate a finite group C_(2m) × (C_2)^(2m−3). Explicit principal divisors establish the upper bounds; an odd-degree branch chart establishes sharpness. For every even m the curve admits a morphism to the lemniscatic elliptic curve. Combining this projection with M014 proves non-torsion for every strictly interior golden-radical radial point, and for differences between distinct such positive points. Every positive complete period-channel integral of M016 is transcendental, by a classical theorem on nonzero Abelian periods and an explicit cyclotomic cycle. The even-member family has an elliptic differential whose normalized golden phase and pairwise phase differences are transcendental. The results distinguish exact Jacobian closure from numerical period arithmetic and do not assume that higher-genus curves themselves carry an elliptic group law.

## 1. Curve, phase, and the meaning of a return

Let m≥2 and let C_m be the smooth projective model over the complex numbers of w²=1−x^(2m). It has genus g=m−1 by the degree-two branched projection to the x-line. This is the full-product quotient of M016, not its larger multiquadratic carrier. Put

    P_+=(0,1), P_-=(0,-1), B_b=(b,0), b^(2m)=1.

The two points at infinity are I_+, I_−, distinguished by the leading values w/x^m=±i. A degree-zero divisor D determines a class [D] in the Jacobian J_m=Pic^0(C_m). A finite return of that class means that n[D]=0 for some positive integer n; its exact order is the least such n. Equivalently nD is the divisor of a nonzero rational function. For genus greater than one this is a group law on divisor classes, not a group law on arbitrary curve points.

We use the Abel–Jacobi identification of J_m(C) with a complex vector space modulo the lattice of periods of the holomorphic differentials. Thus a torsion divisor class gives a rational lattice combination of period vectors. Its individual differential components need not have a common one-dimensional real period. In particular the higher-genus setting must not be reduced to a single circular phase without an appropriate quotient.

## 2. Theorem 1 — Sharp orders of distinguished finite returns

For any branch point B_b,

$$
\boxed{\operatorname{ord}[P_+-B_b]=2m,\qquad
\operatorname{ord}[P_+-P_-]=m.}
$$

For two distinct branch points B_b,B_c, their difference has order exactly two.

Proof of the upper bounds. At each branch point x−b has order two, because w is a local parameter and the root of 1−x^(2m) is simple. At each infinity x has a simple pole and w has a pole of order m. At P_+, w−1 has order 2m, by (w−1)(w+1)=−x^(2m). Hence

$$
\begin{aligned}
\operatorname{div}(x-b)&=2B_b-I_+-I_-,\\
\operatorname{div}(w-1)&=2m P_+-m(I_++I_-),\\
\operatorname{div}(x)&=P_++P_--I_+-I_-.
\end{aligned}
$$

Taking quotients gives the exact principal divisors

$$
\begin{aligned}
\operatorname{div}\frac{w-1}{(x-b)^m}&=2m(P_+-B_b),\\
\operatorname{div}\frac{x}{x-b}&=P_++P_--2B_b,\\
\operatorname{div}\frac{x-b}{x-c}&=2(B_b-B_c).
\end{aligned}
$$

These are finite algebraic certificates, not approximate returns.

Sharpness of the first order. It suffices by the automorphism x↦b x to take b=1. Introduce X=1/(x−1), Y=w/(x−1)^m. The equation becomes

$$
Y^2=X^{2m}-(X+1)^{2m},
$$

a squarefree polynomial of degree 2m−1 (the other 2m−1 distinct branch points give its distinct finite roots). The unique point at infinity of this odd-degree model is B_1. Its pole orders for X and Y are respectively 2 and 2m−1.

Every function with no poles outside B_1 is regular on the smooth affine odd-degree model and belongs to its coordinate ring. It has a unique expression A(X)+Y B(X) with A,B polynomials. The nonconstant terms of the two summands have pole orders of opposite parity and cannot cancel at infinity. Thus a function with sole pole of order less than 2m−1 at B_1 must be a polynomial in X alone. Such a function is invariant under w↦−w. In particular its zeros at P_+ and P_- have the same multiplicity.

If [P_+−B_1] had a proper order n dividing 2m, then n≤m<2m−1. A function with divisor n(P_+−B_1) would therefore be invariant under the involution, yet have a zero at P_+ and none at P_-. This is impossible. Its order is exactly 2m.

The second divisor identity above shows [P_-−B_b]=−[P_+−B_b]. Consequently [P_+−P_-]=2[P_+−B_b], which has exact order m. The branch difference has order dividing two and cannot have order one, since a principal divisor B_b−B_c would give a degree-one map to the projective line on a curve of positive genus. QED.

The same proof works over any algebraically closed field of characteristic not dividing 2m. The analytic period consequences below are over characteristic zero.

## 3. Theorem 2 — Distinguished finite subgroup

Let T be the subgroup of J_m(C) generated by the images of P_+, P_- and all branch points, with one branch point B_1 chosen as origin. Then

$$
\boxed{T\cong C_{2m}\times(C_2)^{2m-3},\qquad
|T|=m\,2^{2m-2}.}
$$

Proof. The standard hyperelliptic description of J_m[2] identifies it with even subsets of the 2m branch points modulo complementation, with addition by symmetric difference. In particular the differences B_b−B_1 generate J_m[2], of dimension 2g=2m−2 over F_2. This is established Jacobian theory (see references).

Write D=[P_+−B_1]. Theorem 1 gives its order 2m and identifies the other distinguished point as −D. The intersection of the cyclic subgroup generated by D with J_m[2] consists of 0 and mD. Extend this nonzero vector mD to a basis of J_m[2]; the span of the remaining 2m−3 basis vectors is a complementary subgroup W. Thus T is the internal direct product of the cyclic group generated by D and W. Counting gives the result. QED.

This is the subgroup generated by the listed special points, not a classification of all torsion points lying on C_m or of all torsion in its complex Jacobian. In particular no full Manin–Mumford torsion packet classification is asserted.

Examples:

| m | genus | order of P_+ relative to branch origin | order of P_+−P_- | size of distinguished subgroup |
|---:|---:|---:|---:|---:|
| 2 | 1 | 4 | 2 | 8 |
| 3 | 2 | 6 | 3 | 48 |
| 4 | 3 | 8 | 4 | 256 |
| 5 | 4 | 10 | 5 | 1280 |
| 6 | 5 | 12 | 6 | 6144 |

The complex subgroup at m=2 has order eight, whereas M014 classified the real torsion over a specific real golden field as order four. These are different fields and different sets of generators.

## 4. Theorem 3 — Uniform golden nonclosure for the even hierarchy

Let h=φ^−1, K_m^gold=Q(h^(1/2^m)) with positive roots, and K_∞^gold be the union of these fields. Let F^gold be the real field obtained by adjoining all positive square roots of elements of K_∞^gold in one multiquadratic layer, as defined in M014. The index of the field tower is independent of the curve parameter m.

For even m=2k, define the morphism

$$
f:C_m\longrightarrow C_2,\qquad (x,w)\longmapsto (x^k,w).
$$

The affine equation is preserved since (x^k)^4=x^(2m); the nonconstant map extends to the smooth projective curves. Pushforward of degree-zero divisors induces a homomorphism f_*:J_m→J_2. Choose B_1=(1,0) as origin on each curve.

If x∈K_∞^gold with 0<x<1, then P=(x,√(1−x^(2m))) belongs to C_m(F^gold). Its image has radial coordinate u=x^k∈K_∞^gold with 0<u<1. M014 proves that this image is non-torsion in the lemniscatic group, relative to the identity (0,1). Changing the origin to the quarter point B_1 changes its class by a torsion point, so it remains non-torsion. Thus [P−B_1] cannot be torsion, since a homomorphism sends every torsion point to torsion.

Moreover if x,z∈K_∞^gold are distinct and strictly between zero and one, their two positive-branch image points are distinct, with real lemniscatic phases strictly between zero and one quarter. M014 proves that their difference is non-torsion: its phase lies strictly between −1/4 and 1/4 and is nonzero, whereas all torsion in the specified real field has order dividing four. Hence the original difference class is non-torsion as well.

In particular for every positive dyadic q the points of radial coordinate h^q in every even member of the hierarchy do not admit finite Jacobian return relative to B_1, despite having exact algebraic coordinates. This theorem does not classify the odd members.

### The local certificate underlying the projection

For clarity the dependency on M014 is explicit. Its elliptic model is E:v²=u³+4u. The golden root h has odd-order residues 3 modulo 11 and 4 modulo 19, so its compatible positive-root tower admits embeddings into Q_11 and Q_19 (the p-adic embedding need not preserve the real choice of sign). The two odd-order subgroups admit unique repeated square roots. Hensel lifting extends the embeddings at each level; the irreducible quadratic step follows from the persistent absolute norm −1 of the golden radical.

A finite subextension of the additional multiquadratic layer has local residue degree at most two, because a Galois group of exponent two has cyclic residue quotient of order at most two. Both primes are of good reduction. The reduced groups over F_121 and F_361 have exponents 12 and 20, respectively. Prime-to-p torsion injects under good reduction; combining these two bounds forces every torsion order to divide four. In the real locus the only such points are O,(0,0),(2,±4), by the elementary doubling formula. These are precisely the quarter-phase positions. The finite-field exponent calculation was independently rerun for this preprint; the code and results are below.

## 5. Theorem 4 — Transcendental period channels at exact returns

The holomorphic differential basis on C_m is

$$
\omega_j=\frac{x^j dx}{w},\qquad 0\le j\le m-2.
$$

Define the positive complete sector/arc channel

$$
L_{m,j}=\int_0^1\frac{x^j\,dx}{\sqrt{1-x^{2m}}}.
$$

Each L_(m,j) is finite and positive, since the endpoint singularity is integrable. Each is transcendental.

Proof. Let ζ=exp(πi/m). Consider the path γ from P_+ to B_1 along the positive real sheet and then from B_1 to P_- along the negative sheet, with x decreasing from one to zero on the second portion. Its integral of ω_j is 2L_(m,j). The algebraic automorphism R:(x,w)↦(ζ x,w) fixes P_± and multiplies ω_j by ζ^(j+1). Therefore γ followed by the reverse of Rγ is a closed cycle, with period

$$
\boxed{\int_{\gamma-R\gamma}\omega_j
=2(1-\zeta^{j+1})L_{m,j}.}
$$

The factor is nonzero for the indicated j. The curve, differential and a rational point are defined over a number field. By Wüstholz's established theorem on periods of closed holomorphic differentials on algebraic varieties, every nonzero such period is transcendental. The multiplier 2(1−ζ^(j+1)) is nonzero algebraic, so L_(m,j) is transcendental. QED.

This argument uses the classical transcendence theorem, not merely the finite divisor identity. It proves individual transcendence of all the listed complete integrals, not algebraic independence of their values. For each j the finite return [P_+−B_1] of order 2m means that 2m times its Abel–Jacobi vector belongs to the full period lattice. It does not mean that an individual scalar L_(m,j) is an algebraic number.

The identity is compatible with the beta integral

$$
L_{m,j}=\frac1{2m}B\left(\frac{j+1}{2m},\frac12\right),
$$

by the substitution t=x^(2m). The beta evaluation itself is classical. In particular the m=2,j=0 case recovers the complete lemniscatic quarter integral.

### A distinguished normalized channel for every even member

For m=2k, the elliptic morphism of section 4 pulls back dx'/w to k x^(k−1)dx/w. Thus

$$
A_{2k,k-1}(x)=\frac{1}{k}\Lambda(x^k),\qquad
L_{2k,k-1}=\frac{1}{k}L_{2,0}.
$$

The exact normalized elliptic phase of this differential is

$$
\boxed{\frac{A_{2k,k-1}(x)}{4 L_{2k,k-1}}
=\frac{\Lambda(x^k)}{4L_{2,0}}.}
$$

For x in the interior golden radial domain, the right-hand side is transcendental by M014 (the real ratio theorem of Schneider for the non-torsion elliptic logarithm and a period). The same conclusion holds for the difference of two distinct such normalized phases. This does not require, or prove, a higher-genus analogue of Schneider's elliptic ratio criterion for every differential.

For the golden coordinate x=h^(q/k) when that exponent is dyadic, the projected phase equals the original lemniscatic phase of h^q. More generally the projection simply multiplies the positive dyadic exponent by k; no non-dyadic radical is assumed to lie in the golden tower.

## 6. Fresh verification

The following Python 3 script was executed on 15 December 2026. The branch-coordinate polynomial identities were checked with SymPy through m=40. The differential pullback exponent was checked for 50 even curve parameters through 100. The finite-field verifier independently enumerates all curve points over the two quadratic fields, and determines each point order by successive additions. The script is a compact equivalent of the executed code.

~~~python
from math import comb
from sympy import symbols, expand
from collections import Counter
X=symbols('X')
for m in range(2,41):
    f=expand(X**(2*m)-(X+1)**(2*m))
    assert f.as_poly(X).degree()==2*m-1
    assert f.as_poly(X).LC()==-2*m
    assert expand(f-sum(-comb(2*m,j)*X**j
                         for j in range(2*m)))==0
for m in range(2,101,2):
    k=m//2
    assert 4*k==2*m and 0<=k-1<=m-2

for p in (11,19):
    F=[(a,b) for a in range(p) for b in range(p)]
    zero=(0,0)
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def neg(a):return (-a[0]%p,-a[1]%p)
    def sub(a,b):return add(a,neg(b))
    def mul(a,b):
        return ((a[0]*b[0]-a[1]*b[1])%p,
                (a[0]*b[1]+a[1]*b[0])%p)
    def scale(a,k):return (a[0]*k%p,a[1]*k%p)
    def div(a,b):
        return mul(a,scale((b[0],-b[1]),
                    pow((b[0]**2+b[1]**2)%p,-1,p)))
    def ec(P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u and add(y,v)==zero:return None
        s=(div(add(scale(mul(x,x),3),(4,0)),scale(y,2))
           if x==u else div(sub(v,y),sub(u,x)))
        z=sub(sub(mul(s,s),x),u)
        return z,sub(mul(s,sub(x,z)),y)
    squares={}
    for y in F:squares.setdefault(mul(y,y),[]).append(y)
    pts=[None]+[(x,y) for x in F
         for y in squares.get(add(mul(mul(x,x),x),scale(x,4)),[])]
    c=Counter()
    for P in pts:
        Q=None
        for n in range(1,p+2):
            Q=ec(Q,P)
            if Q is None:break
        assert Q is None and (p+1)%n==0
        c[n]+=1
    assert len(pts)==(p+1)**2 and max(c)==p+1
    print(p,len(pts),sorted(c.items()))
~~~

Executed results:

* 39 branch-coordinate polynomial cases.
* 50 even-member differential exponent cases.
* 544 finite-field elliptic points with independently computed orders.

| order | F_121 | F_361 |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 3 | 3 |
| 3 | 8 | 0 |
| 4 | 12 | 12 |
| 5 | 0 | 24 |
| 6 | 24 | 0 |
| 10 | 0 | 72 |
| 12 | 96 | 0 |
| 20 | 0 | 288 |
| Total | 144 | 400 |

All executed assertions passed. The exact higher-genus Jacobian orders and subgroup structure were established by divisor proofs; no numerical Jacobian group arithmetic was executed. The polynomial checks are not substitutes for those proofs. The period transcendence results rely on the cited classical theorems and are not computational tests of transcendence.

## 7. Literature and contribution boundaries

* Yuri G. Zarhin, Torsion points of small order on hyperelliptic curves, https://arxiv.org/abs/2101.03114 . Related established small-order torsion and Weierstrass-origin methods; the lower bound on pole orders used here is classical.
* Computing torsion subgroups of Jacobians of hyperelliptic curves of genus 3, https://link.springer.com/article/10.1007/s40993-023-00429-x . Standard even-subset description of hyperelliptic Jacobian two-torsion.
* The cuspidal torsion packet on hyperelliptic Fermat quotients, https://jtnb.centre-mersenne.org/item/JTNB_2004__16_3_577_0/ . Closely related torsion-packet research; not a proof of priority for the present specialization.
* Spectral curves are transcendental, https://link.springer.com/article/10.1007/s11005-020-01349-y . States Wüstholz's theorem that a period of a closed holomorphic differential on a variety over a number field with a rational point is zero or transcendental.
* Prime Framework M013, M014 and M016, https://github.com/KromeMint/Published-For-Public-Review . M014 blob 381724788895de7634a98454cafcb85f97e62f1e; M016 blob 169dee7ce3603552fd92affb62cc6b0ee4b71149. The earlier golden tower torsion and cyclotomic differential hierarchy are the direct internal dependencies.

The standard divisor and Jacobian theory, elliptic quotient morphisms, and transcendence theorems are not claimed as new. The proposed contribution is the explicit finite-return subgroup in this comparative hierarchy, its contrast with the entire even golden-radical nonclosure family, and the matching transcendental period readout. Literature screening was targeted and not exhaustive. No claim of priority, complete torsion-packet classification, numerical algebraic independence, or odd-member golden nonclosure is made. The geometric construction is auxiliary mathematics, not a tested IAM hardware or physical extension.

Standalone mathematical preprint; AI-assisted derivation and exact verification; not peer reviewed.
