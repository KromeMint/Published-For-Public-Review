# Exact rational contact refinement and quadratic intermediate leakage bounds

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 051 · Version 1.0 · 16 December 2026

**Status:** Exact conditional sequential gate construction and analytical error bounds, with integer arithmetic verification. AI-assisted preparation; not peer reviewed.

## Abstract

The sparse-contact obstruction of 046 excludes nontrivial single-window gates that preserve the entire maximal invariant code. We show that, if adjustable rational pair rotations are available at the same native coincidence masks, the desired logical gate of 047 can instead be factored exactly into arbitrarily small rational rotations. Five windows implement each factor exactly; the leakage of every ideal intermediate state is bounded by 169/(2500m²) for m refined sweeps. Up to K arbitrary independent bank displacement faults at operation boundaries then cause relative Euclidean state error at most 13K/(25m). The final ideal logical phase is exact for every refinement level, not an approximation obtained by fitting a transcendental angle. This is quantitative approximate protection during sequential execution, distinct from the exact equivariant collective operation of 050. The construction requires adjustable coherent contact rotations not yet qualified in the physical architecture.

## 1. Exact target and local rotation resource

Retain the independently writable native/conjugate banks and five contact masks of 044–047. The uniform encoding C satisfies C^T C=60I. As in 050 choose the projectively equivalent target

$$U_L=\operatorname{diag}(1,(15-8i)/17).$$

Only the bank pair of logical component p=1 must rotate. The other component is left unchanged. Write the positive angle theta=2 atan(1/4), so 0<theta<1/2, and the target rotation of the second component is by -theta.

For any rational t≥0, the rational unit-circle element

$$
r(t)=\frac{1-t^2+2it}{1+t^2}
$$

has argument 2 atan(t) in the range used below. Its conjugate acts on p=1 as the desired negative rotation. At a selected contact we assume that this adjustable two-coordinate orthogonal operation is available; on all other labels the identity acts. This is a new assumed gate resource beyond the fixed quarter-turn S in 046. Rational entries may be carried as common integer numerators and denominators, applying the denominator equally to untouched components. All corresponding masks still come from the same geometric census, not new physical seams.

A complete five-window sweep applies the given rotation exactly once at every p=1 station. As in 046 it can be described with common forward clock steps between the fixed masks, or with the five translated masks in the initial chart. We use the latter for verification. Independent slips may be inserted at specified boundaries without treating them as physical inverses of time.

## 2. Exact rational factorization

Choose an integer m≥1. Let D=100m² and choose the largest integer j in [0,25m] for which r(j/D)^m has argument at most theta. This selection can be performed with integer Gaussian arithmetic: if (a+ib) is its numerator, compare 15b≤8a. All candidate powers have positive real part, because their arguments lie in [0,2m atan(1/(4m))]⊂[0,1/2]. The top endpoint is at least theta because atan is concave on nonnegative arguments and atan(x/m)≥atan(x)/m. Monotonicity therefore justifies integer bisection.

Let u=r(j/D) and

$$
v=\frac{15+8i}{17}\overline u^{\,m-1}.
$$

Both are exact rational unit-circle elements and u^(m-1)v=(15+8i)/17 exactly. Thus m-1 sweeps with the conjugate of u and a final sweep with the conjugate of v implement precisely the target. For m=1 there is just the target sweep. The algorithm does not require a materialized evaluation of pi, theta, or a real root.

If delta=arg u, the grid spacing and the derivative bound for 2 atan(t) imply

$$0\le\theta/m-\delta\le 2/D=1/(50m^2).$$

This also holds if the top endpoint is exactly the threshold. The residual factor has argument theta-(m-1)delta, so every factor angle is nonnegative and at most

$$\boxed{\delta_{\max}\le 13/(25m).}$$

Here theta<1/2 and (m-1)/(50m²)<1/(50m). The exact residual can require growing integer numerators and denominators; no bounded-width claim is made.

## 3. Intermediate leakage theorem

Begin a sweep with an invariant encoded state. Let a=k/5 after k of its five masks, and let U be that sweep's uniform logical rotation. A fraction a of each orbit now carries Uv and the remainder v. The invariant projection is C((1-a)v+aUv). The total norm is unchanged, since the masked gates are orthogonal.

Write rho=||v_(p=1)||²/||v||². Only the second component rotates. Then for the ideal intermediate state x,

$$
\frac{\|(I-P)x\|^2}{\|x\|^2}=2a(1-a)(1-\cos\delta)\rho.
$$

The identity follows by expanding the squared norm of the orbit mean, using v_(p=1)^T U v_(p=1)=cos(delta)||v_(p=1)||². Since rho≤1, a(1-a)≤1/4 and 1-cos(delta)≤delta²/2,

$$
\boxed{\frac{\|(I-P)x\|^2}{\|x\|^2}\le\frac{169}{2500m^2}.}
$$

This bound holds for every nonzero logical input at every ideal mask boundary; the state is exactly invariant between complete sweeps. It also applies during an individual masked rotation if every selected pair follows the same continuous angle and the other coordinates are unchanged: the intermediate state is a mixture of at most three angles within an interval of length delta, whose pairwise variance is bounded by the endpoint case (equivalently the real part of the centered angle mean is at least cos(delta/2)). This extension assumes uniform continuous local rotation, not demonstrated hardware timing.

This is approximate protection, not exact membership of the invariant code during a nonzero sparse operation. The theorem of 046 is not bypassed by refinement.

## 4. Unflagged displacement fault bound

Let E be any independent bank permutation from the group L×L. It fixes every invariant vector and preserves Euclidean norm. For any ideal intermediate state x,

$$\|(E-I)x\|=\|(E-I)(I-P)x\|\le2\|(I-P)x\|.$$

Suppose at most K such faults are inserted at arbitrary mask boundaries of the ideal sequence. The actual state follows the same prescribed gates thereafter; the faults need not be diagnosed. Compare actual and ideal trajectories, one operation at a time. Each intended gate and each fault is norm preserving. A triangle inequality at a fault adds at most ||(E-I)x_ideal|| to the accumulated deviation, and an ordinary gate preserves that deviation. Consequently,

$$
\boxed{\frac{\|x_{\rm actual}-x_{\rm ideal}\|}{\|x_{\rm input}\|}
\le \frac{13K}{25m}.}
$$

Faults at exact invariant sweep boundaries add zero ideal deviation. The estimate is valid for arbitrary placements and combinations of at most K faults in the stated group. It is a worst-case upper bound, not a stochastic noise threshold. In particular refining the schedule increases its length; if the number of faults grows proportionally to m, the theorem does not guarantee vanishing error. Neither arbitrary coefficient corruption nor faulty gates are included. The bound is in the real coefficient norm, not a claim of a physical quantum fidelity experiment.

## 5. Exact numerical audit

The checker [verify_050_051.js](Quantum_Verification/verify_050_051.js) uses BigInt Gaussian pairs, rational Cayley factors and exact integer comparisons. For m=1,2,4,8,16,32,64,128 it verifies the factorization, unit norms, every ideal intermediate leakage bound, and the complete sequence product. The table reports the largest intermediate leakage fraction for input entirely in the rotating component, rounded down to the displayed digits; the analytical bound above is exact.

| Sweeps m | Contact windows | Maximum ideal leakage fraction | Residual denominator bits |
|---:|---:|---:|---:|
|1|5|0.056470588235|5|
|2|10|0.014470846854|14|
|4|20|0.003621431209|62|
|8|40|0.000902777827|154|
|16|80|0.000242521900|444|
|32|160|0.000060555150|1037|
|64|320|0.000015067737|2354|
|128|640|0.000003727690|4658|

The checker independently materializes the full 240-coordinate sequence for m=1,2,4,8,16,32 on two logical vectors (12 cases), both without faults and with two explicit unflagged faults: one conjugate-bank tick after window 2 of the first sweep, and one native-bank orthogonal exchange after window 4 of the final sweep. All fault-free outputs equal the exact target by cross multiplication; all faulted outputs preserve norm and meet the analytical two-fault bound. For the input solely in p=1, the measured relative Euclidean deviations (display rounded) are:

|m|Observed relative deviation|Proved upper bound|
|---:|---:|---:|
|1|0.306786|1.04|
|2|0.156063|0.52|
|4|0.078138|0.26|
|8|0.038948|0.13|
|16|0.019465|0.065|
|32|0.009730|0.0325|

These are exact finite-coordinate simulations with rounded decimal presentation, not physical fault tests. The leakage table uses ideal analytical norm identities, not an independent full-coordinate simulation at m=64 and 128. The actual 16 December 2026 execution checked 67 integer threshold comparisons, 96 local leakage-bound comparisons, 1,530 five-window norm identities, and twelve complete clean/faulted carrier pairs. Coefficient growth and additional rotation availability are real costs.

## 6. Scope and distinction

Paper 050 provides an exact continuously invariant collective algebraic path if its full equivariant lift can be implemented. This paper offers a different tradeoff under a weaker spatial interface but an adjustable local rotation resource: exact final logical action, arbitrarily small ideal intermediate leakage, and a quantitative bound for a fixed number of displacement faults. It does not claim autonomous contact eligibility, a fault-tolerant threshold, unlimited independent carrier capacity, or protection against arbitrary noise. The next engineering task is to qualify local rational rotation and coherent collective sum access in the original chronological geometry.

Related: [032](032_Division_Free_Projective_Quantum_Control.md), [044](044_Conjugate_Inverse_Carrier_Contact_Resources.md), [046](046_Five_Window_Contact_Gates_and_Protection_Obstruction.md), [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [050](050_Equivariant_Logical_Gates_and_Complete_Contact_Cover.md).
