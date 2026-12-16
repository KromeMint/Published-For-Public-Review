# Exact phase coefficient growth and bounded-width invariant logical arithmetic

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 053 · Version 1.0 · 16 December 2026

**Status:** Exact arithmetic growth theorem and certified finite-precision coefficient benchmark. AI-assisted preparation; not peer reviewed.

## Abstract

Division-free projective arithmetic does not guarantee fixed-width exact universal execution. For the contact-derived phase gate of 047 we prove an explicit exponential lower bound on the integer coefficient height of an exact balanced logical ray after repeated phase applications, even allowing a common golden-integer rescaling. We then provide a bounded-width rational-gate evaluation with a uniform accumulated error bound; orbit-uniform rounding preserves independent displacement invariance exactly, although the logical state is approximate. Exact and approximate arithmetic are separate contracts.

## 1. Exact projective height

Let A=Z[phi,i] with phi²=phi+1, and a=4+i, b=4-i. The phase gate of 047 sends the balanced input ray to (a^n,b^n) after n applications. The two elements are comaximal in A: their ideal contains a-b=2i, hence 2, and ab=17, hence 1. Their powers are also comaximal by Bezout or the binomial expansion of a Bezout identity.

If an exact nonzero representative (x,y) in A² has y/x=b^n/a^n, then a^n y=b^n x. Comaximality implies x=a^n c and y=b^n c with c in A nonzero. Thus in the Gaussian integer subring Z[i], the minimal complex amplitude magnitude of either coordinate is 17^(n/2), attained by c=1. A common phase or scalar cannot avoid this divisibility constraint while retaining integer coefficients.

Over the golden ring, write x=u+v phi+i(w+z phi) with integer coefficients of absolute value at most H. Let sigma be golden conjugation fixing i. Both complex embeddings obey

$$
|x|\le\sqrt2(1+\phi)H,\quad
|\sigma(x)|\le\sqrt2(1+|\psi|)H,\quad\psi=1-\phi.
$$

Since c is a nonzero algebraic integer in Q(sqrt(5),i), the product |c sigma(c)| is the square root of the absolute nonzero integral field norm, hence at least one. As a is fixed by sigma, |x sigma(x)|≥17^n. Therefore

$$
\boxed{H\ge \frac{17^{n/2}}{\sqrt{2(1+\phi)(1+|\psi|)}}.}
$$

The required coefficient magnitude width grows at least (n/2)log2(17)-O(1), even with arbitrary common golden-integer rescaling. This is for a direct exact coefficient representation of the ray. A symbolic exponent, circuit description, or other compressed encoding is not ruled out; exact evaluation into those coefficients is subject to the bound. It is not a lower bound on all possible physical quantum storage. The scalar ledger alone cannot make this example uniformly bounded-width. Exact powers are proved nonrepeating in 047.

## 2. Bounded-width alternative

Retain the invariant logical coefficient encoding of 045, with four real logical coordinates. Use the rational unitary phase representative U=diag(1,(15-8i)/17) of 050 and K=(1+i)(X+Z)/2, the phase-adjusted Hadamard of 026. Both are real orthogonal in the declared real/imaginary coordinate pairing. Their integer numerator matrices have common denominators 17 and 2 respectively. The first uses at most magnitude 23 times the largest input component in each numerator row, the second at most four times.

Let S=2^b be a chosen fixed-point scale, storing integer mantissas x. Apply each numerator matrix exactly, then round each quotient to nearest integer (ties away from zero). Define v_hat=x/S. Each step has local Euclidean rounding error at most sqrt(4)/(2S)=1/S. Since the ideal gates are orthogonal, for an exactly represented unit seed and any N gate word,

$$
\boxed{\|\widehat v_N-v_N\|_2\le N/S.}
$$

For a rounded initial state add its initial error. The norm deviation is at most the same amount by the reverse triangle inequality. This is a bound on coefficient error, not a measurement fidelity or physical noise threshold. One may choose S given the finite operation budget. A fixed S does not guarantee indefinitely accurate computation. No repeated renormalization is used in the test.

Round each orbit coefficient once, then uniformly encode it. Consequently every rounded logical state is still exactly invariant against the independent displacement group, as a real coefficient state. Rounding separately at inconsistent physical sites or partial redistribution is not this operation. Coherent implementation of the logical fixed-point interface remains unproved.

The arithmetic lies in the integer subring of the native golden coefficient ring. The chosen binary fixed-point scale is an explicit engineering choice, not a claim that the geometric lattice requires binary quantization. The earlier [signed golden projective Horner research](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-15/IAM_H30_SIGNED_GOLDEN_PROJECTIVE_HORNER.md) established a distinct golden digit approximation with residual bounds; adapting its width and cost to this gate model is a separate option.

## 3. Fresh exact benchmark

The [checker](Quantum_Verification/verify_052_054.js) generates Gaussian phase powers through n=1024 and verifies their equal squared norm 17^n at the reported checkpoints. For n=1024 the largest Gaussian coefficient magnitude has 2,093 bits and its squared norm has 4,186 bits. These are magnitude widths, excluding a sign bit and metadata.

A reproducible 1,024-gate word of U and K is evaluated for five fixed-point scales. The exact rational reference is retained separately as BigInt numerator and denominator. Every rounded step is checked against the bound by exact integer cross multiplication; 5,120 comparisons pass. The following are final relative Euclidean errors for a unit input, rounded for display:

|Fractional bits b|Final error|Proven upper bound|Peak stored magnitude bits|Peak numerator magnitude bits|
|---:|---:|---:|---:|---:|
|12|0.03629747|0.25|13|17|
|16|0.00265324|0.015625|17|21|
|20|0.00013319|0.0009765625|21|25|
|24|0.00000808845|0.00006103516|25|29|
|32|0.0000000340186|0.000000238419|33|37|

The actual 16 December 2026 run used unbounded BigInt arithmetic to certify these observed widths. A fixed-width signed implementation needs sign and overflow headroom; these sampled peaks alone are not worst-case hardware widths. For a finite word, the general norm bound supplies a worst-case component bound S+N, and numerator magnitudes are bounded by 23(S+N) for these gates. The exact reference and verification arrays are excluded from the fixed-point mantissa accounting, not from host runtime memory.

Related: [026](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [031](031_Exact_Dyadic_Phase_Rigidity_and_State_Preparation_Boundary.md), [032](032_Division_Free_Projective_Quantum_Control.md), [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [050](050_Equivariant_Logical_Gates_and_Complete_Contact_Cover.md).
