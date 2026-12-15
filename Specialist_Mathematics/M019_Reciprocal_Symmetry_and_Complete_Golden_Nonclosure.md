# Reciprocal symmetry, prime quotients and complete golden radial nonclosure

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M019 · 15 December 2026 · Version 1.0

## Abstract

We complete the individual golden radial nonclosure classification left open in M018. For C_m: w²=1−x^(2m), every index m having a prime divisor at least five admits a quotient to an odd-degree hyperelliptic Fermat curve with a known cuspidal torsion packet. In the exceptional fivefold case, reciprocal symmetry excludes every exceptional candidate. Thus for such m the entire branch-origin torsion packet over the algebraic closure of Q consists of exactly 2m+4 points: the 2m finite branch points, the two radial origin points, and the two infinities. Combining this with the golden field results of M017–M018 proves individual nonclosure for all strictly interior golden radial points and every m≥2. The key inputs are the published classifications of Coleman (1986) and Grant–Shaulis (2004), not new proofs of those theorems. The explicit quotient-plus-reciprocal deduction and unified golden classification are offered as a derived result for independent review.

## 1. Definitions

Let m≥2. Let C_m be the smooth projective curve of the affine equation w²=1−x^(2m), of genus m−1. Write B=(1,0), P_±=(0,±1), and I_± for the two infinities distinguished by w/x^m→±i. A point P is said to return relative to B if its Abel–Jacobi class [P−B] is torsion in J_m=Pic^0(C_m). The torsion packet of B is the set of points satisfying this condition; it is not the entire torsion subgroup of J_m.

Let h=φ⁻¹, K=union_(n≥0) Q(h^(1/2^n)), with positive real roots, and F=K(√b:b∈K,b>0), as in M014. No iterated additional radical layers are assumed.

## 2. Prior theorem: the odd-prime quotient packets

For an odd prime ℓ≥5 put D_ℓ: v²=1−u^ℓ, with unique infinity O. The torsion packet relative to O is known:

* For ℓ≥7 it consists of O, (0,±1), and the ℓ branch points (u,0), u^ℓ=1. This is Grant–Shaulis, Theorem 1.1, 2004, DOI 10.5802/jtnb.462.
* For ℓ=5 the same eight points occur, together with ten points having u^5=−4 and v=±√5. This is Coleman's classification, *Torsion points on Fermat curves*, Compositio Mathematica 58 (1986), pp. 206–207.

To check the scaling conventions against the original papers, the change of variables U=(1+v)/2, W=u/4^(1/ℓ) sends D_ℓ to W^ℓ=U(1−U), fixing the unique point at infinity. Coleman's additional points have U=(1±√5)/2, W=−ξ, ξ^5=1, giving u^5=−4 and v²=5 in our coordinates. Grant–Shaulis's two non-Weierstrass affine points (W,U)=(0,0),(0,1) become (0,±1). These classifications are taken as established external results; we do not reprove their exclusion arguments. Coleman's original printed pp. 206–207 and Grant–Shaulis's published abstract were consulted.

For an elementary confirmation of the inclusion of the exceptional fivefold points, fix a^5=−4, b²=5 and put t=u/a. Then on D_5,

    v² − b²(2t²−2t+1)² = 4(t−1)^5.

The function v−b(2t²−2t+1) therefore has divisor 5((a,b)−O): its other factor is nonzero at (a,b), and its sole pole at O has order five, since v has pole order five and the quadratic term has pole order four. The exceptional class has exact order five (a degree-one principal divisor is impossible on a positive-genus curve). The identity checks the coordinate conversion independently but does not replace Coleman's completeness theorem.

## 3. Theorem 1 — Prime quotient obstruction

Suppose ℓ≥5 is a prime divisor of m and k=m/ℓ. The formula

    f_ℓ:C_m → D_ℓ,   (x,w) ↦ (x^(2k),w)

preserves the defining equations and extends to a nonconstant morphism of smooth projective curves. Pushforward of divisors induces a Jacobian homomorphism. It sends [P−B] to [f_ℓ(P)−(1,0)]. The point (1,0) is a branch point on D_ℓ, hence [ (1,0)−O ] is two-torsion, by the divisor of u−1.

Consequently a torsion point P relative to B must map into the torsion packet of O on D_ℓ. For an affine P with finite x, the image is affine. If ℓ≥7 the classification forces x=0 or x^(2m)=1. If ℓ=5, it allows those possibilities and x^(2m)=−4. In particular every real interior point 0<|x|<1 is already excluded, regardless of its algebraic field.

## 4. Theorem 2 — Reciprocal symmetry eliminates the fivefold exception

Define the map R on the chart x≠0 by

    R(x,w)=(1/x, i w/x^m).

Since (i w/x^m)²=1−x^(−2m), it preserves the curve. Its square is the hyperelliptic involution (x,w)↦(x,−w), and its fourth power is identity. It extends to a projective automorphism, fixes B, and therefore preserves its torsion packet. It exchanges P_± with I_± (with the labeling as above).

Suppose 5|m and [P−B] is torsion with x^(2m)=−4. Then R(P) is also torsion relative to B. Its radial power is −1/4, which is not 0, 1 or −4. The fivefold quotient theorem therefore excludes R(P), a contradiction. Thus the exceptional candidates never lift to torsion on C_m.

This argument uses no golden field restriction. In particular it excludes exceptional complex points as well as real ones. The contradiction uses preservation of torsion under an automorphism, not an inference that an arbitrary lift of a torsion point through a quotient is torsion.

## 5. Theorem 3 — Exact branch-origin torsion packet

If m has a prime divisor at least five, the complete torsion packet of B over the algebraic closure of Q is

    {B_b : b^(2m)=1} ∪ {P_+,P_-,I_+,I_-}.

Its cardinality is exactly 2m+4.

Proof of inclusion: the quotient of x−b by x−1 has divisor 2(B_b−B); every branch difference is torsion. As in M017, the function (w−1)/(x−1)^m has divisor 2m(P_+−B). The function (w+1)/(x−1)^m gives the corresponding result for P_−. The two infinities belong to the packet because the reciprocal automorphism maps the two origin points to them and fixes B. Theorem 1 excludes every other affine point except the possible fivefold exceptions, which Theorem 2 excludes. This proves equality.

The exact orders are one at B, two at every other branch point, and 2m at each P_± and I_±. For the last assertion, M017's odd-degree chart X=1/(x−1), Y=w/(x−1)^m has equation Y²=X^(2m)−(X+1)^(2m); X and Y have pole orders two and 2m−1 at B. Any function with a sole pole of order less than 2m−1 at B is polynomial in X and hence invariant under the involution. A proper divisor n of 2m is at most m, so a function with divisor n(P_+−B) would have equal zeros at P_±, an impossibility. The same holds at P_−, and R preserves exact order for I_±. Distinct branch differences cannot have order one because the genus is positive.

The same packet description holds over C: the Abel–Jacobi embedding is defined over Q, torsion points of the Jacobian are algebraic, and the inverse on the embedded curve recovers an algebraic point. This does not classify every torsion packet with a different origin.

Examples: m=5 gives 14 points, m=7 gives 18, m=10 gives 24, and m=25 gives 54. The theorem makes no such complete complex packet claim for m=2^a 3^b.

## 6. Theorem 4 — Complete individual golden radial classification

For every integer m≥2 and x∈K with |x|≤1, take either real ordinate w satisfying w²=1−x^(2m). Then [ (x,w)−B ] is torsion if and only if x∈{−1,0,1}.

Proof. The endpoints and radial origin are torsion by the explicit principal divisors of section 5, which apply to all m. For 0<|x|<1, if m has a prime divisor ≥5, Theorem 3 excludes the point even over the algebraic closure. Otherwise m=2^a3^b with a+b>0. If m is even, use the lemniscatic quotient (x,w)↦(x^(m/2),w) and the exact real torsion classification of M014 (torsion C4 over F). Its image has a nonzero interior radial coordinate and is not in the four-point torsion packet; translating the origin by a torsion branch point cannot change non-torsion. If m is odd, it is divisible by three; use M018's equianharmonic quotient (x,w)↦(−x^(2m/3),w), and the real torsion classification C6 over F. Again the image has −1<u<0 and v≠0, excluding all six torsion points. All required radicals lie in F. Pushforward of a torsion class would be torsion, so the original class cannot be torsion. This proves the classification for all m.

For clarity, the two earlier real torsion bounds use compatible golden tower embeddings at 11 and 19 (lemniscatic) or 11 and 29 (equianharmonic). At one extra multiquadratic layer the local residue degree is at most two. Good reduction and the reduced group exponent bounds 12 and 20, or 12 and 30, force real torsion to have order dividing four or six, respectively. The real groups are connected circles with exactly that many torsion points killed by the respective bound, all explicitly rational. Those proofs are dependencies, not freshly repeated computational experiments here.

This theorem is individual nonclosure relative to B; it does not assert that the difference of any two distinct golden interior points has infinite order when m is coprime to six. The previous difference theorem remains valid when 2|m or 3|m. Nor does this theorem prove transcendence of each normalized individual higher-genus differential integral: a Jacobian vector condition is not a scalar elliptic logarithm criterion.

## 7. Exact computational checks

The following Python 3 / SymPy script was actually executed for this preprint on 15 December 2026. It checks 88 prime-divisor substitutions, 99 reciprocal identities and 99 odd-branch-chart degrees, and the exceptional polynomial identity. The finite checks verify algebraic bookkeeping; the torsion conclusions are deduced from symbolic proofs and published theorems.

~~~python
from fractions import Fraction as F
from sympy import symbols, expand, Poly
x,t=symbols('x t')
n=0
for m in range(2,101):
    for ell in range(5,m+1,2):
        if m%ell or any(ell%d==0 for d in range(2,int(ell**.5)+1)):
            continue
        k=m//ell
        assert expand(1-(x**(2*k))**ell-(1-x**(2*m)))==0
        n+=1
for m in range(2,101):
    assert expand(x**(2*m)*(1-x**(-2*m))+(1-x**(2*m)))==0
    assert Poly(expand(x**(2*m)-(x+1)**(2*m)),x).degree()==2*m-1
assert expand(1+4*t**5-5*(2*t*t-2*t+1)**2-4*(t-1)**5)==0
assert F(-4)**-1==F(-1,4) and F(-1,4) not in (F(-4),F(0),F(1))
print(n,99,99)
~~~

Executed output (with descriptive labels): 88, 99, 99; exceptional polynomial identity verified. No genus-two Jacobian group enumeration was executed. The literature-driven proof supersedes the originally contemplated finite-field enumeration. No priority search beyond the targeted literature review, and no independent re-verification of the classical packet exclusion proofs, is claimed.

## 8. References and scope

* Robert F. Coleman, *Torsion points on Fermat curves*, Compositio Mathematica 58 (1986), 191–208, specifically pp. 206–207. https://www.numdam.org/item/CM_1986__58_2_191_0.pdf
* David Grant and Delphy Shaulis, *The cuspidal torsion packet on hyperelliptic Fermat quotients*, Journal de théorie des nombres de Bordeaux 16 (2004), 577–585. https://doi.org/10.5802/jtnb.462
* Prime Framework M014, M017 and M018, https://github.com/KromeMint/Published-For-Public-Review . Direct dependencies for the golden field and prior even/threefold classification.

The foundational torsion-packet results are established prior mathematics. The specific reciprocal-lift deduction and unified comparative closure classification are consequences of those results, not a new proof of the original theorems or an exclusive novelty claim. Priority for the synthesis itself is unconfirmed. This is an AI-assisted standalone mathematical preprint for public review, not peer reviewed. No physical implementation, numerical algebraic-independence theorem or hardware result is asserted.
