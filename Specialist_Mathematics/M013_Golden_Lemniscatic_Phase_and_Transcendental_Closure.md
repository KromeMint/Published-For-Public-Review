# Golden lemniscatic phase: finite closure, non-torsion and transcendental geometric readouts

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M013 · 15 December 2026 · Version 1.0

## Abstract

We extend the circle and hyperbola comparisons of M012 to the lemniscatic elliptic curve. A golden-derived symmetric point on y²=1−x⁴ provides a sharp contrast to the finite signed decagonal return: it has infinite elliptic-group order. The proof is an explicit two-prime reduction certificate on the Weierstrass model v²=u³+4u. Consequently its real elliptic logarithm is an irrational fraction of the full real period. Applying the established transcendence theorem of Schneider strengthens the fraction to transcendental and also establishes transcendence of the incomplete integral and its exponential. A denominator-cleared binomial Root String, combined with classical Fagnano duplication, evaluates the complete and incomplete lemniscatic integrals by certified rational intervals. Both tested enclosures have widths below 2^−108. This is a constructive golden specialization of classical elliptic-function and arithmetic geometry, not a claim of priority for the general theory.

## 1. Comparative geometry and the declared endpoint

Set φ=(1+√5)/2, h=φ^−1=φ−1 and a=√h>0. The golden identity h²+h=1 gives

$$
a^4+a^2=1.
$$

Let C be the smooth projective model of the quartic y²=1−x⁴, with distinguished identity point (0,1). Define

$$
\Lambda(x)=\int_0^x\frac{dt}{\sqrt{1-t^4}},\qquad
L=\Lambda(1),\qquad G=\Lambda(a).
$$

Here 0<a<1 and the positive square root is used along this arc. The endpoint of G is precisely (a,a). In polar coordinates the Bernoulli lemniscate r²=cos(2θ) has arclength magnitude dr/√(1−r⁴), by differentiating the polar equation and using ds²=dr²+r²dθ². Thus Λ is an exact arc measure of a declared geometric curve, not the area of an arbitrary quartic graph.

The symbols L and G here are scalar integrals; G does not denote a finite carrier group. This curve is an auxiliary elliptic construction, not asserted to be a subgroup of the 120-vertex carrier.

## 2. Theorem 1 — Exact quarter closure and a golden endpoint

Use the change of variables

$$
u=\frac{2(1+y)}{x^2},\qquad
v=\frac{4(1+y)}{x^3}.
$$

On the open chart x≠0 and y≠−1 the defining quartic gives

$$
v^2=u^3+4u.
$$

Indeed (1+y)²+x⁴=2(1+y); substituting proves the equality. The inverse on the corresponding open chart is x=2u/v, y=ux²/2−1. Thus the map extends to an isomorphism of the smooth projective genus-one curves, sending (0,1) to the point at infinity O. Along the real arc, direct differentiation, using y'=-2x³/y, gives

$$
\frac{du}{v}=-\frac{dx}{y}.
$$

The standard invariant differential on E: v²=u³+4u is du/(2v), so its logarithm along the indicated arc is −Λ(x)/2.

At x=1,y=0 the point becomes Q=(2,4). In the Weierstrass group law its doubling slope is (3·2²+4)/(2·4)=2, so

$$
[2]Q=(0,0),\qquad [4]Q=O.
$$

Since (0,0) is a nonidentity point of order two, Q has exact order four.

The real locus of E consists of O and the two branches v=±√(u³+4u), u≥0, forming one connected circle. The positive branch from O to Q and then to (0,0) corresponds respectively to the quartic arcs (0,1)→(1,0)→(0,−1). Each contributes L in absolute integral of dx/y, using the sign of y and direction of x. The other branch contributes the same 2L by reflection. Therefore the primitive positive real period for du/v is 4L, and for du/(2v) it is 2L. In the quartic's orientation, the full real return has period 4L in Λ units. The distinguished quarter point is algebraic and has exact order four, even though L is transcendental (section 4).

At the golden endpoint the group point is

$$
P=\left(\frac{2(1+a)}{a^2},\frac{4(1+a)}{a^3}\right).
$$

This point belongs to the real number field K=Q(a). The minimal polynomial of a is X⁴+X²−1: h=a² generates Q(√5), and h is not a square in that field because its field norm is −1, whereas the norm of a square is a rational square. Thus K has degree four. No algebraic relation between the transcendental measures has been assumed.

## 3. Theorem 2 — The golden endpoint has infinite order

The discriminant of the displayed short Weierstrass model is −16·4·4³=−4096, so every odd prime is of good reduction.

At p=11 the value a≡5 is a simple root of X⁴+X²−1; at p=19 the value a≡2 is a simple root. The derivative 4X³+2X is nonzero at both roots modulo their respective primes. Hensel lifting therefore yields embeddings of K into Q_11 and Q_19 inducing these reductions. The denominators a² and a³ are units there.

Reducing P gives (4,6) over F_11 and (11,11) over F_19. The complete finite group-law certificates, in order from P to its first identity return, are:

| Multiple | Modulo 11 | Modulo 19 |
|---:|---|---|
| 1 | (4,6) | (11,11) |
| 2 | (1,7) | (1,9) |
| 3 | (0,0) | (4,17) |
| 4 | (1,4) | (9,9) |
| 5 | (4,5) | (0,0) |
| 6 | O | (9,10) |
| 7 | — | (4,2) |
| 8 | — | (1,10) |
| 9 | — | (11,8) |
| 10 | — | O |

These computations use the ordinary elliptic group law with slope m=(w−y)/(z−x) for distinct abscissae and m=(3x²+4)/(2y) for doubling; the result is (m²−x−z,m(x−(m²−x−z))−y). Vertical pairs sum to O.

Suppose P had finite order n. Reduction is a homomorphism, so 6 divides n by the first reduction. In particular the global cyclic subgroup would contain a point of order three. At the prime above 19, the standard good-reduction injection on prime-to-19 torsion preserves this order-three subgroup. But the reduction of the entire cyclic subgroup generated by P has order ten, which has no element of order three. This contradiction proves that P has infinite order.

The conclusion is not a numerical failure to find a return: the two reductions constitute a proof of non-torsion in characteristic zero. The good-reduction injection is a standard theorem, cited in section 7. Only the explicit golden point and finite certificate are computed here.

### Real phase consequence

The elliptic logarithm of P is represented by −G/2 in the real subgroup, whose primitive period is 2L. Hence

$$
\boxed{G/(4L)\notin\mathbb Q.}
$$

Otherwise some nonzero integer multiple of −G/2 would be an integer multiple of the real period 2L, forcing torsion. Conversely a rational fraction would give a finite return. Since the real component is a circle group, the integer multiples of P are dense in that component by the standard irrational-rotation theorem. This is a density statement about exact elliptic-group points, not an assertion of uniform finite precision or an independently bounded return time.

## 4. Theorem 3 — Transcendence of the normalized phase

We now explicitly use established transcendence theory rather than deriving transcendence from the finite-field census.

The curve E has algebraic Weierstrass invariants; with coordinates (u,2v) its equation is (2v)²=4u³+16u, giving g₂=−16,g₃=0. The automorphism (u,v)→(−u,iv) has square equal to negation, so the complex endomorphism field is Q(i) (by the classical characteristic-zero classification of elliptic endomorphism fields). The only real elements of this field are rational numbers.

Schneider's theorem on elliptic logarithms implies that the ratio of an elliptic integral of the first kind between algebraic points to a nonzero period either belongs to the field of endomorphisms or is transcendental. Here the real logarithm −G/2 is taken between O and the algebraic point P, and 2L is a period for the same invariant differential. Consequently, by Theorem 2,

$$
\boxed{\rho=\frac{G}{4L}\text{ is transcendental}.}
$$

We also have the following established-theory consequences:

* L is transcendental, since 2L is a nonzero period of an elliptic curve with algebraic invariants.
* G is transcendental, since −G/2 is a nonzero elliptic logarithm with algebraic elliptic-function value at a non-pole.
* exp(G) is transcendental: Schneider's elliptic/exponential theorem states that at a non-pole at least one of the Weierstrass function value and the ordinary exponential value is transcendental. Apply it to −G/2, where the Weierstrass value u(P) is algebraic. If exp(G) were algebraic, exp(−G/2), a square root of its reciprocal, would be algebraic, a contradiction.

These consequences depend on the classical transcendence theorem, not merely on the explicit reduction certificate. We do not claim a proof of Schneider's theorem, algebraic independence of L and G, or algebraic independence involving e and π. Transcendence of a ratio is stronger than irrationality but weaker than algebraic independence of its two operands.

## 5. Theorem 4 — Certified comparative Root String

The classical binomial series gives, for 0≤x<1,

$$
\Lambda(x)=\sum_{k=0}^{\infty}
\frac{\binom{2k}{k}x^{4k+1}}{4^k(4k+1)}.
$$

This follows by integrating the expansion of (1−x⁴)^−1/2, uniformly convergent on each compact subinterval of [0,1). Let S_n(x) be its first n terms. The coefficients binom(2k,k)/4^k lie in (0,1], so the following exact enclosure holds:

$$
0\le\Lambda(x)-S_n(x)
\le\frac{x^{4n+1}}{(4n+1)(1-x^4)}.
$$

The integer central binomial coefficients may be formed by Pascal addition. A rational x=m/d, d>0, yields a finite rational partial sum: choose the common denominator 4^(n−1)d^(4n−3) times the product of the odd-index factors 4k+1 for 0≤k<n. Each term denominator divides that integer. Numerators can therefore be accumulated as integer Strings. Exact quotient comparisons use cross multiplication of positive denominators. This is a denominator-cleared readout, not a finite representation of the limit.

To avoid the slow convergence at x=1, use classical Fagnano duplication

$$
D(x)=\frac{2x\sqrt{1-x^4}}{1+x^4},\qquad
b=\sqrt{\sqrt2-1}.
$$

For 0≤x≤b,

$$
\Lambda(D(x))=2\Lambda(x),\qquad D(b)=1.
$$

For completeness, put z=x⁴. Direct expansion gives

$$
1-D(x)^4=\frac{(1-6z+z^2)^2}{(1+z)^4},
\qquad
D'(x)\sqrt{1-x^4}=\frac{2(1-6z+z^2)}{(1+z)^2}.
$$

The factor 1−6z+z² is positive for 0≤x<b. Substitution into the derivative of Λ(D(x)) gives 2/√(1−x⁴). Both functions vanish at zero, proving duplication below b; continuity extends it to b. Substituting b⁴=3−2√2 yields D(b)=1. Thus

$$
L=2\Lambda(b).
$$

Both required endpoints a and b are strictly inside the fast-convergent series chart. Integer square-root brackets give rational endpoints enclosing them, and monotonicity of Λ transfers those endpoint brackets into rigorous integral enclosures. For any requested accuracy the bracket resolution and series length can be increased. No elliptic-function evaluator or preloaded constant is needed for the constructive calculation.

## 6. Reproducible exact calculations

The following standard-library Python script reproduces the finite-field order certificates and rational enclosures executed on 15 December 2026. It uses exact fractions throughout, and the printed decimal diagnostics of the actual run are not used in assertions.

~~~python
from fractions import Fraction as F
from math import comb,isqrt

def sqrt_bounds(q,bits=112):
    D=1<<bits
    n=isqrt(q.numerator*D*D//q.denominator)
    lo,hi=F(n,D),F(n+1,D)
    assert lo*lo<=q<hi*hi
    return lo,hi

def enclosure(x,n=100):
    s=sum((F(comb(2*k,k),4**k*(4*k+1))*x**(4*k+1)
           for k in range(n)),F(0))
    return s,s+x**(4*n+1)/((4*n+1)*(1-x**4))

rlo,rhi=sqrt_bounds(F(2))
blo=sqrt_bounds(rlo-1)[0]
bhi=sqrt_bounds(rhi-1)[1]
Llo,Lhi=2*enclosure(blo)[0],2*enclosure(bhi)[1]

slo,shi=sqrt_bounds(F(5))
alo=sqrt_bounds((slo-1)/2)[0]
ahi=sqrt_bounds((shi-1)/2)[1]
Glo,Ghi=enclosure(alo)[0],enclosure(ahi)[1]
ratio=(Glo/(4*Lhi),Ghi/(4*Llo))
assert Lhi-Llo<F(1,2**108)
assert Ghi-Glo<F(1,2**108)

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;z,w=Q
    if x==z and (y+w)%p==0:return None
    m=((3*x*x+4)*pow(2*y,-1,p) if x==z else
       (w-y)*pow(z-x,-1,p))%p
    u=(m*m-x-z)%p
    return u,(m*(x-u)-y)%p

for p,a,n in [(11,5,6),(19,2,10)]:
    assert (a**4+a*a-1)%p==0
    assert (4*a**3+2*a)%p!=0
    P=(2*(1+a)*pow(a*a,-1,p)%p,
       4*(1+a)*pow(a**3,-1,p)%p)
    assert (P[1]**2-P[0]**3-4*P[0])%p==0
    Q=None;seq=[]
    for _ in range(n):
        Q=add(Q,P,p);seq.append(Q)
    assert seq[-1] is None
    assert all(x is not None for x in seq[:-1])
    print(p,P,seq)
~~~

All executed assertions passed. The measured interval widths before decimal formatting were approximately 4.2320×10^−34 for L, 2.4499×10^−34 for G, and 9.7338×10^−35 for ρ. Outward-rounded decimal enclosures are:

| Quantity | Lower endpoint | Upper endpoint |
|---|---|---|
| L | 1.3110287771460599052324197949455595 | 1.3110287771460599052324197949455600 |
| G | 0.8223878826011659106396243863424153 | 0.8223878826011659106396243863424156 |
| ρ | 0.1568210967099055546787690012465656 | 0.1568210967099055546787690012465658 |

The proofs of non-torsion and transcendence do not rely on these decimal approximations. The interval width tests are not independent numerical verification against an elliptic library; the certified tail bound and proved duplication identity are the mathematical guarantees.

## 7. References and research positioning

* Michel Waldschmidt, *Elliptic Functions and Transcendence*, in Surveys in Number Theory (2008), Theorem 20 and the following ratio consequence, pp. 158–159, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf . The established Schneider results used in section 4.
* Andrew Snowden, *Lecture 18: Criterion for non-existence of torsion points*, https://public.websites.umich.edu/~asnowden/teaching/2013/679/L18.html ; Joseph H. Silverman, *The Arithmetic of Elliptic Curves*, VII.3.1. Standard good-reduction torsion injection.
* John Stillwell, *Mathematics and Its History*, section 12.4, *Doubling the Arc of the Lemniscate*. Classical Fagnano duplication and historical context.
* NIST Digital Library of Mathematical Functions, §19.20, https://dlmf.nist.gov/19.20 . Lemniscatic elliptic integrals and their standard evaluations.
* Prime Framework M012, *Golden Conic Sector Closure of π and e*, and public preprint 010, https://github.com/KromeMint/Published-For-Public-Review . Direct motivation: distinguish algebraic endpoint, exact return and transcendental scalar readout.

The proposed contribution is the specific golden symmetric endpoint, its short two-prime non-torsion certificate, the normalized transcendental phase consequence and its certified String readout. Classical elliptic group theory, Fagnano duplication, binomial expansion, and Schneider's results are established and not claimed as new. The targeted literature search was not exhaustive; priority for the golden specialization remains unconfirmed. The auxiliary elliptic clock is not yet integrated into the IAM and no physical or hardware claim follows.

Standalone mathematical preprint; AI-assisted derivation and exact computational checks; not peer reviewed.
