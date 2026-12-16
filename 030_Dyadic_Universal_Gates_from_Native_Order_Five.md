# Dyadic universal comparative gates from the native order-five icosian

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 030 · Version 1.0 · 16 December 2026

**Status:** Exact algebraic and approximate universality theorem for the phase-encoded comparative gate model. AI-assisted preparation; not peer reviewed.

## Abstract

Preprint 028 established approximate universality by introducing an exact golden phase with denominator three. Returning to the native order-five quaternion itself removes that denominator from the universality requirement. In the shared phase encoding of preprints 026–027, the original H5 generator defines a local complex unitary with dyadic golden coefficients. Its composition with the quarter-phase gate has infinite projective order, certified by a nonintegral algebraic trace invariant. Together with the previously constructed Clifford controls it generates dense projective single-logical-qubit control, and with the selective controlled-NOT it gives dense projective two-logical-qubit control. All gates in this generating set have real encoded entries in Z[phi,1/2]. No division by three is necessary for approximate universality. The theorem is about the declared coherent comparative operations; physical chronology and hardware access remain separate questions.

## 1. Reuse the native generator

Retain the phase channel J of preprint 026, J²=-I. In either active logical channel of preprint 027 let X,Z denote the respective signed exchange and polarity operators, and Y=JXZ. These obey the standard Pauli relations in the logical complex representation, with J playing the role of multiplication by i.

The following map represents Hamilton quaternions on a single logical complex two-dimensional space:

$$
\mathcal Q(w+xi+yj+zk)=wI+xJZ+yJY+zJX.
$$

Indeed the three imaginary generators square to -I and (JZ)(JY)=JX; cyclic products follow. For a unit quaternion this is a unitary of determinant one. Its real four-coordinate encoding uses only the two logical-bit values and their shared two-value phase register.

Use the original native generator

$$
g=(-\phi,0,1,\phi-1)/2.
$$

Its real part is cos(4π/5), and g has exact order five. Define the logical comparative operation

$$
G=\mathcal Q(g)=\frac{-\phi I+JY+(\phi-1)JX}{2}.
$$

The coefficients are exactly the native golden quaternion coordinates. No fitted angle, new quaternion generator, or division by three is introduced. This is a newly specified linear comparative operation in the encoded logical space, not a claim that the original geometric map T is already a local logical gate. Its exact inverse is its transpose in the real phase encoding.

## 2. Infinite projective order from two finite-order gates

Define the quarter-phase gate S=diag(1,i), equivalently I+D(J-I) for D=(I-Z)/2. Both G and S have finite order separately.

**Theorem 1.** W=GS has infinite order in the projective unitary group.

Proof. In the complex representation, det G=1 and det S=i. The diagonal entries of G are both -phi/2 because the i-coordinate of g vanishes. Therefore

$$
\operatorname{tr}(W)=-\frac{\phi(1+i)}2,\qquad
\det(W)=i,\qquad
\frac{\operatorname{tr}(W)^2}{\det(W)}=\frac{\phi^2}{2}.
$$

For a unitary with eigenvalues λ₁,λ₂, this last invariant equals 2+λ₁/λ₂+λ₂/λ₁. If W had finite projective order then the eigenvalue ratio would be a root of unity and the invariant would be an algebraic integer. But the field norm of φ²/2 from Q(√5) to Q is 1/4, a rational noninteger. An algebraic integer in a number field has integral field norm. Contradiction. QED.

In particular the two finite rotations need not generate a finite group once we include the native quarter-phase comparative. No long-run nonreturn test is used as a proof of irrationality.

## 3. Density of the logical gate group

**Theorem 2.** G, S and the phase-encoded Hadamard K of preprint 026 generate a dense projective single-qubit unitary group.

Proof. The projective powers of W have dense closure in a circle subgroup about its rotation axis: the eigenvalue ratio has infinite order, so its angular multiples are dense modulo 2π. Conjugation by the projective Clifford gates S,K rotates that circle axis. The corresponding signed coordinate permutations include quarter-turns about Z and the rotation interchanging X and Z. No real line is invariant under both rotations: a line invariant under the Z quarter-turn must be the Z axis, and the interchange sends it to the X axis. Thus some Clifford conjugate of the first circle has a nonparallel axis. The two corresponding nonparallel traceless skew-Hermitian generators, together with their commutator, span su(2), by the Pauli commutation identities. The closed generated group contains the associated exponentials and their Lie closure, hence all projective single-qubit unitaries. Equivalently the exponential product and commutator formulas approximate the three independent generators. QED.

This is approximate, not exact, universality. Inverses of the gates are available within their finite powers (including K, whose eighth power is identity). The proof does not specify an efficient approximation compiler.

## 4. Two logical qubits and arithmetic resource reduction

Apply the same local gate construction on either active logical bit d or r of preprint 027, using the shared phase J. The selective controlled-NOT of that paper conjugates Z on its target to the two-body ZZ observable. The standard Pauli-product Lie algebra argument given in preprint 028 therefore establishes dense projective two-qubit control in each active eight-real-coordinate sector.

The gate matrices in this generating set require only real coefficients in

$$
\boxed{\mathbb Z[\phi,1/2]}.
$$

G has denominator two; K has denominator two; S and controlled-NOT are signed permutation operations in the real phase representation. Any finite circuit word retains the same ring. A third-denominator diagonal phase is not required for approximate universality. This does not make coefficient growth, physical halving, selective masks, or coherent comparative writes free.

There are twelve disjoint active sectors in the 120-label model of 027. They share the same algebraic gate construction. This is not a claim that the carrier implements a 24-qubit tensor-product state space; direct-sum sectors are not tensor factors.

## 5. Verification

The companion exact program [verify_030_031.js](Quantum_Verification/verify_030_031.js) uses integer golden pairs with BigInt. Fresh execution on 16 December 2026 verified the numerator identity GᵀG=I with denominator four cleared, G⁵=I with denominator 32 cleared, SᵀS=I, and the exact real and imaginary numerator of tr(GS), both -phi with denominator two. The projective trace invariant and density are established by the analytical proofs, not by numerical approximation.

Related public preprints: [026 — Hadamard](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [027 — comparative gates](027_Native_Comparative_Gate_Closure.md), [028 — earlier golden phase](028_Golden_Irrational_Phase_and_Comparative_Universality.md), [029 — exact golden state preparation](029_Coherent_Preparation_of_Golden_Entangled_State.md).

## Conclusion

The original order-five generator contains a non-Clifford resource when interpreted through the native phase-encoded comparative algebra. Its composition with the quarter-phase gate gives infinite projective order with a short exact arithmetic certificate. The result strengthens preprint 028: the approximate universality theorem no longer requires division by three, although the implementation and exact-state restrictions of the model remain.
