# Golden conic sector closure of π and e: a shared signed comparative construction

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M012 · 15 December 2026 · Version 1.0

## Abstract

We distinguish exact geometric closure from finite algebraic scalar representation and construct π and e through one signed conic sector operator. For the unit circle and the unit hyperbola, the same bilinear endpoint comparison gives rigorous inscribed and tangent sector bounds, with the inequality order reversed by the quadratic signature. Its exact gap is cubic in the comparative chord coordinate. Rational parameter subdivision yields nested certified enclosures with quadratic convergence in the number of subdivisions; a shared denominator-cleared sector String provides a faster readout. The native golden decagon supplies π as five times a doubled sector area. The reciprocal golden unit pair supplies a hyperbolic sector of doubled area log φ, with Cayley coordinate φ^−3. The endpoint of the hyperbolic sector of doubled area one has null coordinates exactly (e,e^−1). We then join these two closures into a ten-step scalar-covariant spiral with exact scale return e and an exact swept-area ratio π/2. Fresh rational arithmetic tests cover 272 endpoint comparisons, 36 polygon enclosures, and 112 inverse-sector bisections; π and e enclosures of widths below 2^−106 and 2^−109 respectively agree with independent Machin and factorial-series certificates. The circle/hyperbola parametrizations, sector interpretation of logarithm, polygon bounds and exponential functions are classical. The contribution under review is the explicit shared comparative construction, exact gap, golden coordinate specialization, and geometric readout/closure synthesis, not a new proof of transcendence or a claim of finite algebraic representation.

## 1. Scope and the meaning of closure

The original Prime Framework preprint 010 established the ten-step signed golden decagon, factorial Root Strings, convergent readouts of π and e, and a common golden carry representation. This paper investigates a more direct geometric connection. We begin with algebraic conic points and their sector area, rather than taking the numerical values of the constants as inputs.

We distinguish:

* Finite signed closure: a geometric group element returns to identity at an exact finite power.
* Reciprocal norm closure: two scale channels have exactly unit product, while their individual magnitudes can change.
* Scale-quotient closure: a point returns to the same oriented ray, with a specified scale multiplier.
* Effective scalar evaluation: convergent exact-arithmetic enclosures determine a real number.
* Algebraic representation: the real number is an element of the chosen finite algebraic coefficient field.

These notions must not be substituted for one another. In particular, π and e are individually transcendental by the classical transcendence theorems. They are not finite elements of Q(φ), although they have exact geometric characterizations and computable scalar representations.

Let φ=(1+sqrt(5))/2 and h=φ−1=φ^−1. All algebraic coordinates below may be generated from golden integer pairs and explicitly declared algebraic operations. We do not assume that arbitrary real division is available as an exact finite golden operation.

## 2. A common signed conic

Choose ε in {−1,+1} and introduce a formal generator J with J²=ε. The algebra of x+Jy has multiplication

$$
(x,y)\cdot_\epsilon (X,Y)=(xX+\epsilon yY,\ xY+yX).
$$

Conjugation sends (x,y) to (x,−y), and the norm is x²−ε y². Thus norm-one pairs are closed under multiplication and their inverse is their conjugate.

For ε=−1 this is the real complex plane and its unit circle. For ε=+1 this is the split-complex algebra and the positive branch of the unit hyperbola (x>0). The latter is an auxiliary two-dimensional algebra, not a pure imaginary Hamilton quaternion squaring to +1.

Both conics admit the same rational parametrization with signature ε:

$$
P_\epsilon(t)=\left(\frac{1+\epsilon t^2}{1-\epsilon t^2},
\frac{2t}{1-\epsilon t^2}\right).
$$

It is norm one by direct expansion. We restrict to 0≤t≤1/2 in the certified constructions below, avoiding every denominator zero and choosing the circular branch with x>0.

Define doubled oriented sector area from (1,0) to P_ε(t) by

$$
\Theta_\epsilon(t)=\int_0^t (x(u)y'(u)-y(u)x'(u))\,du.
$$

The ordinary oriented sector area is Θ/2 by Green's formula (the radial closing segments have zero wedge contribution). Direct differentiation of P gives the common sector identity

$$
\boxed{\Theta_\epsilon(t)=2\int_0^t\frac{du}{1-\epsilon u^2}.}
$$

This is a geometric readout, not a Euclidean hyperbola arclength. It gives Θ_−=2 arctan t and Θ_+=2 artanh t, with the indicated real branches. The same formula can be used as a definition of the sector coordinate without evaluating either named inverse function.

Area increments are additive under the norm-one group action: its linear matrix has determinant one and hence preserves the wedge x dy−y dx. This explains why the sector parameter is a homomorphism on the positive hyperbola, and on the circle after retaining the winding count. The principal circular branch alone is not a globally additive real coordinate.

## 3. Theorem 1 — Exact two-endpoint comparison

For 0≤t≤u≤1/2 write (x,y)=P_ε(t), (X,Y)=P_ε(u), and define the comparative pair

$$
c=xX-\epsilon yY,\qquad s=xY-yX.
$$

This is precisely the norm-one product P_ε(t)^−1 P_ε(u), so c²−εs²=1. In the chosen chart c>0 and s≥0. Let δ=Θ_ε(u)−Θ_ε(t).

**Theorem.** The common exact enclosure is

$$
\boxed{\min(s,s/c)\le \delta\le\max(s,s/c),}
$$

with lower and upper bounds (s,s/c) for the circle and (s/c,s) for the hyperbola. Its width is

$$
\boxed{|\ s/c-s\ |=\frac{s^3}{c(c+1)}.}
$$

Proof. By the relative norm-one action and sector additivity, (c,s) is (cos δ,sin δ) on the circle and (cosh δ,sinh δ) on the positive hyperbola. The chart ensures 0≤δ<π/2 on the circle. In the circular case sin δ≤δ≤tan δ; in the hyperbolic case tanh δ≤δ≤sinh δ. These follow by differentiating each side starting at zero. The lower and upper geometric quantities are the doubled signed triangle areas: the chord triangle has wedge s, while the tangent-line intersection on the final ray gives wedge s/c. The exact width follows from |c−1|=s²/(c+1), using c²−εs²=1. QED.

The division by c in a bound can be stored as a numerator and a positive denominator. A comparison with a candidate rational value is evaluated by cross multiplication. The width is zero only for a zero step in this chart.

For ε=−1 the chord triangle is the lower estimate; for ε=+1 the same comparison becomes the upper estimate. This sign reversal follows from the geometry, not from relabeling a numerical approximation.

### Corollary — Nested polygon sectors with explicit convergence

Partition [0,t] into m equal rational parameter intervals and sum the lower and upper bounds from Theorem 1. Call the results L_(ε,m)(t), U_(ε,m)(t).

$$
L_{\epsilon,m}(t)\le \Theta_\epsilon(t)\le U_{\epsilon,m}(t).
$$

On dyadic refinement the lower estimates increase and upper estimates decrease. Indeed splitting a positive relative angle δ into δ_1+δ_2 uses the sine and tangent addition formulas on the circle and the sinh and tanh addition formulas on the hyperbola: sin is subadditive and tan superadditive on this chart, while sinh is superadditive and tanh subadditive for nonnegative arguments. These follow directly from the addition identities, and give the indicated inequalities after summation.

For both signs a simple uniform width certificate is

$$
\boxed{0\le U_{\epsilon,m}(t)-L_{\epsilon,m}(t)
\le 20t^3/m^2,\qquad 0\le t\le1/2.}
$$

To verify this, for adjacent parameters a≤b in the chart direct substitution gives

$$
s=\frac{2(b-a)(1-\epsilon ab)}
{(1-\epsilon a^2)(1-\epsilon b^2)}.
$$

For the circle, 1+ab≤1+b², so s≤2(b−a), and c≥3/5 since the largest relative circular angle occurs between parameters zero and one half. Therefore s³/[c(c+1)]≤(25/3)(b−a)^3. For the hyperbola 1−ab≤1−a² and 1−b²≥3/4, so s≤(8/3)(b−a) and c≥1. The gap is at most (256/27)(b−a)^3. Both constants are below 20. Sum over m steps of width t/m. The bound is deliberately loose but explicit. QED.

All endpoint evaluations and wedge comparisons for rational t can use exact rational arithmetic, or homogeneous integer numerators and positive denominators. This constructs sectors from geometrical points alone, with no stored trigonometric or exponential values.

## 4. Theorem 2 — A shared sector Root String readout

For 0≤t≤1/2 the same differential form gives

$$
\boxed{\Theta_\epsilon(t)=2\sum_{k=0}^\infty
\frac{\epsilon^k t^{2k+1}}{2k+1}.}
$$

Proof. The geometric series for 1/(1−εu²) converges uniformly on the chart. Integrate each term. QED.

Let S_n denote the first n terms and W_n=2t^(2n+1)/(2n+1). For the circle, Θ lies between S_n and S_n+(-1)^n W_n, by the alternating-series estimate. For the hyperbola,

$$
S_n\le\Theta_+(t)\le S_n+W_n/(1-t^2).
$$

The latter follows by bounding every remaining reciprocal denominator by 1/(2n+1) and summing the resulting positive geometric series.

This shared series admits a single exact recurrence. Put T_0=t, H_0=2t, D_0=1, representing the partial sum through k=0. For k≥1,

$$
T_k=\epsilon t^2T_{k-1},\qquad
H_k=(2k+1)H_{k-1}+2D_{k-1}T_k,\qquad
D_k=(2k+1)D_{k-1}.
$$

Induction gives H_k/D_k as the partial sum through k. For golden t the recurrence stays in golden numerator arithmetic, and for rational t=a/b each additional denominator b^2 can be cleared by a further positive integer scale. Neither exact rational software arithmetic nor comparison-based division implies that general real division has been eliminated. The signed recurrence changes only ε between the two geometries.

The polygon bounds of section 3 are the geometric certificate. The series is a faster evaluation of the same form, not a premise needed to define the sector. For t≤1/2 its truncation error tends to zero at least geometrically.

## 5. Theorem 3 — Exact golden circular closure determines π

Use the actual native unit quaternion

$$
q=(\phi+i+h j)/2,
$$

with h=φ^−1. Its squared norm is one and its real part is φ/2, so q²=φq−1. Successive multiplication gives q³=−φ+φq, q⁴=−φ+q, q⁵=−1, q^10=1. Its order is exactly ten, since q is neither 1 nor −1 and q²≠1. These identities are the finite signed decagon established in preprint 010.

In its real two-plane identify its normalized pure direction with J²=−1. The circular point has coordinates

$$
(x,y)=\left(\frac{\phi}{2},\frac{\sqrt{3-\phi}}{2}\right).
$$

Indeed 4−φ²=3−φ. Its principal angle is π/5: x>1/2 implies the angle is less than π/3, and its fifth power −1 forces 5θ=π in the interval (0,5π/3). The signed orientation is chosen so y>0. The Cayley parameter of the endpoint is

$$
t_\circ=\frac{y}{1+x}
=\sqrt{\frac{2-\phi}{2+\phi}},
\qquad 0<t_\circ<1/2.
$$

Therefore the exact geometric readout is

$$
\boxed{\pi=5\Theta_-(t_\circ).}
$$

No scalar π is needed to generate q or its exact ten-step return. In the sector construction the circle determines the scalar radian measure. The algebraic square root in t_∘ can be enclosed by comparisons of squared rational bounds. Rational endpoint enclosures and monotonicity of Θ then give certified π enclosures using the single signed sector procedure.

This is a geometric characterization of π with a finite native angular closure. It is not a finite algebraic value for π: the sector measure is transcendental, even though its algebraic endpoint and rational turn fraction are exact. The regular decagon and inverse-angle readout are classical; the new presentation joins the sector certificate and the golden coordinate directly.

## 6. Theorem 4 — The reciprocal golden scale and geometric e

For the positive hyperbola use null coordinates U=x+y and V=x−y. Its norm equation is UV=1. The group law multiplies U and V separately. The reciprocal golden scale pair (U,V)=(φ,φ^−1) corresponds to

$$
(x,y)=\left(\frac{\phi+\phi^{-1}}2,\frac{\phi-\phi^{-1}}2\right)
=\left(\frac{\sqrt5}{2},\frac12\right).
$$

Its Cayley parameter is particularly simple:

$$
t_\phi=\frac{1}{2+\sqrt5}=\sqrt5-2=\phi^{-3}.
$$

The positive golden unit pair is thus an exact algebraic endpoint of the hyperbola. This coordinate is not the same as the circular golden half-angle parameter; their shared structure is the sector operator, not equality of their endpoints.

On the positive hyperbola, differentiate x²−y²=1 to get x dx=y dy. Directly,

$$
d\log(x+y)=\frac{dx+dy}{x+y}=x\,dy-y\,dx.
$$

For example multiplication of the right-hand side by x+y gives dx+dy using x²−y²=1 and x dx=y dy. Equivalently, substituting the rational parametrization gives U=(1+t)/(1−t) and d log U=2dt/(1−t²). Both prove

$$
\boxed{\Theta_+(\phi^{-3})=\log\phi.}
$$

The reciprocal factor here is φ^−1, not the signed Galois conjugate ψ=−φ^−1. Confusing those would move to the wrong norm branch.

Now define t_* to be the unique point of (0,1/2) whose doubled hyperbolic sector area is exactly one:

$$
\Theta_+(t_*)=1.
$$

Existence and uniqueness follow from strict monotonicity, continuity, Θ_+(0)=0 and Θ_+(1/2)>1 (already the first two terms of the positive sector series prove the last inequality). The null coordinates of that endpoint are

$$
\boxed{e=\frac{1+t_*}{1-t_*},\qquad
e^{-1}=\frac{1-t_*}{1+t_*}.}
$$

Proof. From the geometric logarithm identity, log U=1. Its unique positive solution is exp(1)=e, and V=U^−1 by the norm equation. QED.

The hyperbolic sector area is exactly 1/2; the resulting scale pair satisfies ee^−1=1 exactly. This is norm and reciprocal scale closure, not a finite periodic return on the hyperbola. A nonzero positive rapidity never returns to its starting point after a positive finite number of repetitions.

### Constructive inverse sector evaluation

Begin with the rational interval [0,1/2]. At a rational midpoint t, construct lower and upper sector bounds using section 3 or the faster section 4. If the upper bound is less than one, raise the lower parameter bound to t. If the lower bound exceeds one, lower the upper parameter bound to t. Otherwise refine the sector enclosure.

There is no exact rational midpoint equal to t_*: if t_* were rational, then (1+t_*)/(1−t_*) would be rational, contradicting the classical irrationality of e. Thus each comparison eventually resolves, and bisection supplies arbitrarily fine rational t_* enclosures. Applying the increasing Möbius function (1+t)/(1−t) gives certified e enclosures. Its derivative is 2/(1−t)^2≤8 on this chart, so each parameter interval of width w gives an e interval of width at most 8w. All tests may use cross products of positive denominators rather than a general division of unknown real values. The proof of termination uses the known irrationality of e, not a newly claimed proof of that result.

## 7. Theorem 5 — Joint angular and scale closure

The two constructions admit a common scalar-covariant geometry. In the complex plane of the native decagon define

$$
Z(t)=\exp(t)(\cos(2\pi t)+J\sin(2\pi t)),\quad J^2=-1.
$$

The scale factor is the hyperbolic null coordinate at doubled sector area t, and the circular turn fraction is t. The two coordinates are defined independently and no algebraic relation between π and e is assumed.

At integer tenths t=n/10, this is the native angular state q^n multiplied by the positive scale factor e^(n/10). Thus

$$
Z(1/2)=-\sqrt e,\qquad Z(1)=e,\qquad Z(t+1)=eZ(t).
$$

The decagon closes exactly on the oriented angular ray after ten steps, with scalar multiplier e. Its radius does not return to one. This is a precise scale-quotient closure consistent with the framework's scalar-covariant description, rather than an assertion that e is a golden unit.

Define swept oriented area of one turn by A=1/2∫_0^1 (x y'−y x')dt. Radial closing segments contribute zero. Direct substitution gives x y'−y x'=2πe^(2t). Integration yields

$$
\boxed{A=\frac{\pi}{2}(e^2-1),\qquad
\frac{2A}{|Z(1)|^2-|Z(0)|^2}=\pi.}
$$

More generally a positive radial scale multiplier R≠1, starting radius s>0 and winding count k∈Z, with Z(t)=s R^t exp(J 2πkt), has area

$$
A=\frac{\pi k s^2(R^2-1)}{2\log R}.
$$

For R=1 the continuous limit is πks². This follows by the same wedge computation and exponential integral. At R=e and k=1 the normalized area ratio equals π, independently of the initial scalar rung s. The result is the standard logarithmic-spiral swept-area identity specialized to the two geometric readouts. It does not select the physical trajectory of any particle, force or clock.

The combined closure is exact even though both scalar measures are transcendental. A finite sequence of field operations on algebraic numbers cannot produce either transcendental value. In fact even adjoining finitely many algebraic roots keeps the field algebraic over Q. The construction therefore does not make e or π rational or algebraic, and does not imply their joint algebraic independence. It specifies geometric objects and comparisons that determine their values exactly in the real completion.

## 8. Fresh independent exact checks

The following Python 3 standard-library program was executed in this session. Fraction uses exact rational arithmetic; isqrt gives integer square-root brackets; Decimal is used only for display in the executed diagnostic. The circle readout is independently checked against Machin's formula, and the hyperbolic readout against the factorial exponential series. Neither oracle is used to determine the geometric bisection or circular endpoint. The logarithmic golden check compares the sector enclosure against a separate alternating log series. Its test asserts overlap rather than inclusion, since the latter uses a less narrow enclosure.

~~~python
from fractions import Fraction as F
from math import isqrt, factorial

def point(t,eps):
    d=1-eps*t*t
    return ((1+eps*t*t)/d,2*t/d)
def edge(t,u,eps):
    x,y=point(t,eps); X,Y=point(u,eps)
    c=x*X-eps*y*Y; s=x*Y-y*X
    assert c*c-eps*s*s==1 and c>0 and s>=0
    l,h=sorted((s,s/c))
    assert h-l==s**3/(c*(c+1))
    return l,h

def series(t,eps,n):
    S=2*sum((eps**k*t**(2*k+1)/(2*k+1)
             for k in range(n)),F(0))
    term=2*t**(2*n+1)/(2*n+1)
    if eps==-1:
        return tuple(sorted((S,S+(-1)**n*term)))
    return S,S+term/(1-t*t)

def poly(t,eps,m):
    lo=hi=F(0)
    for i in range(m):
        a,b=edge(t*i/m,t*(i+1)/m,eps)
        lo+=a;hi+=b
    return lo,hi

edges=polys=0
for eps in (-1,1):
    for i in range(16):
        for j in range(i+1,17):
            t,u=F(i,32),F(j,32)
            lo,hi=edge(t,u,eps)
            a,b=series(t,eps,32); c,d=series(u,eps,32)
            assert lo<=c-b<=d-a<=hi
            edges+=1
    for t in (F(1,8),F(1,4),F(1,2)):
        prev=None
        for m in (1,2,4,8,16,32):
            lo,hi=poly(t,eps,m);a,b=series(t,eps,32)
            assert lo<=a<=b<=hi
            assert hi-lo <= F(20)*t**3/m**2
            if prev:assert prev[0]<=lo<=hi<=prev[1]
            prev=(lo,hi);polys+=1

def sqrt_bounds(x,bits):
    D=1<<bits
    n=isqrt(x.numerator*D*D//x.denominator)
    return F(n,D),F(n+1,D)

s5lo,s5hi=sqrt_bounds(F(5),112)
pl,ph=(1+s5lo)/2,(1+s5hi)/2
zl,zh=(2-ph)/(2+ph),(2-pl)/(2+pl)
tl=sqrt_bounds(zl,112)[0];th=sqrt_bounds(zh,112)[1]
pilo=5*series(tl,-1,80)[0];pihi=5*series(th,-1,80)[1]
a,b=series(F(1,5),-1,100);c,d=series(F(1,239),-1,100)
ml,mh=8*a-2*d,8*b-2*c
assert pilo<=ml<=mh<=pihi and pihi-pilo<F(1,2**106)

l,h=F(0),F(1,2);calls=0;maxn=0
for _ in range(112):
    t=(l+h)/2;n=4
    while True:
        a,b=series(t,1,n);calls+=1;maxn=max(maxn,n)
        if b<1:l=t;break
        if a>1:h=t;break
        n*=2
el,eh=(1+l)/(1-l),(1+h)/(1-h)
eoracle=sum((F(1,factorial(k)) for k in range(101)),F(0))
assert el<=eoracle<=eoracle+F(2,factorial(101))<=eh
assert eh-el<F(1,2**109)

gl,gh=1/(ph**3),1/(pl**3)
loglo,loghi=series(gl,1,80)[0],series(gh,1,80)[1]
def logalt(x,n):
    s=sum(((-1)**(k-1)*x**k/k for k in range(1,n+1)),F(0))
    return tuple(sorted((s,s+(-1)**n*x**(n+1)/(n+1))))
ll,lh=logalt(pl-1,200)[0],logalt(ph-1,200)[1]
assert max(ll,loglo)<=min(lh,loghi)
print(edges,polys,112,calls,maxn)
~~~

Executed results on 15 December 2026:

* 272 exact endpoint identities and interval comparisons.
* 36 polygon enclosure cases with gap and nested-refinement checks.
* 112 inverse-sector bisections, 403 series-bound calls, maximum 64 terms per call.
* All assertions passed, including independent π and e oracle containment and the golden logarithm overlap.

Representative certified decimal enclosures, rounded outward here (the exact rational results are given by the program):

| Constant | Lower endpoint | Upper endpoint |
|---|---|---|
| π | 3.1415926535897932384626433832795010 | 3.1415926535897932384626433832795046 |
| e | 2.7182818284590452353602874713526622 | 2.7182818284590452353602874713526629 |

The exact interval widths before outward decimal formatting are approximately 3.48404×10^−33 and 6.65679×10^−34 respectively. The proof of arbitrary accuracy is independent of this finite test depth. The combined spiral identity and the denominator-cleared numerator recurrence are proved symbolically here; no independent numerical test of the spiral is included in the fresh test count. The code is a formatting-equivalent excerpt of the executed file, omitting its Decimal display diagnostics.

## 9. Prior literature and scope of contribution

Circular sector area, polygon enclosures, and the logarithmic area of a unit hyperbola are longstanding mathematics. Related sources include:

* *Modernizing Archimedes' Construction of π*, Mathematics 8 (2020), article 2204, https://doi.org/10.3390/math8122204 . Circle sector and polygon approximation background.
* D. M. Y. Sommerville, *Analytical Conics*, chapter on area, including the hyperbola sector construction. Classical geometric treatment.
* NIST Digital Library of Mathematical Functions, chapter 4, https://dlmf.nist.gov/4 . Standard logarithmic, exponential, inverse trigonometric and hyperbolic identities.
* Prime Framework public preprint 010, *Native Transcendental Mathematics: Golden Geometric Closure of π and e*, Git blob eb16423e71861a09f46a12ca24228984eaeca000; preprint 003, scalar-invariant golden fold; preprint 009, swept-area calculus. https://github.com/KromeMint/Published-For-Public-Review .

The specific synthesis is the single signed endpoint comparison, exact cubic-width identity, nested geometric enclosure, golden circular and reciprocal hyperbolic endpoints, and inverse unit-sector construction tied to the exact ten-step scale-quotient return. The individual ingredients are standard; targeted literature screening has not established priority for their particular combination. The work is presented as a constructive derivation from the framework, not as an exclusive claim to classical conic or exponential theory.

Standalone mathematical preprint; AI-assisted synthesis and exact verification; not peer reviewed. No claim of finite-state representation of transcendental numbers, a resolution of their joint algebraic independence, a physical law, or hardware speed is made.
