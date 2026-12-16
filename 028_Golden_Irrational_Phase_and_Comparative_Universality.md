# Exact golden irrational phase and projective universality of the comparative gate model

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 028 · Version 1.0 · 16 December 2026

**Status:** Exact number-theoretic and gate-algebra theorem for the explicitly extended coefficient-space model of 027. AI-assisted preparation. Not peer reviewed.

## Abstract

The earlier finite carrier group and the dyadic phase-encoded Clifford operations are not by themselves a universal complex quantum gate set. We derive an exact infinite-order unit phase from the existing golden comparative weight τ=φ^-2. Its real and imaginary components are (2φ−1)/3 and 2/3. The phase does not require a new irrational constant beyond the real golden field and the existing encoded complex structure. Combining it with the native comparative Hadamard gives dense projective single-logical-qubit control, and with the selectively registered controlled-NOT of 027 gives dense projective two-logical-qubit control. This is approximate universality in an algebraic model, not exact synthesis of all unitaries or a demonstration of a physical universal quantum processor.

## 1. Derive the phase from the golden comparative

Use the same τ=2−φ as in [025](025_Golden_Joint_Registration_and_Exact_CHSH_Witness.md). It satisfies τ²−3τ+1=0. The Cayley comparison of the two golden weights 1 and τ gives

$$
c=\frac{1-\tau^2}{1+\tau^2}=\frac{2\phi-1}{3},
\qquad s=\frac{2\tau}{1+\tau^2}=\frac23.
$$

Thus c²+s²=1 exactly, because (2φ−1)²=5. These are the same real coefficients underlying the correlation witness of 025, not a fitted rotation angle.

Let J=X_eZ_e be the shared phase structure of [027](027_Native_Comparative_Gate_Closure.md). Define

$$
R=cI+sJ=\frac{(2\phi-1)I+2J}{3}.
$$

Since J²=-I and J^T=-J, R is exactly orthogonal and complex-linear. Its inverse changes the sign of the J term. All real coefficients belong to Z[φ,1/3]. The denominator three is a new arithmetic requirement relative to the purely dyadic Clifford inventory; its occurrence is derived from the golden weight identity. The mere existence of a threefold clock is not evidence that a physical division by three is free.

On a logical register a, use the projector D_a=(I-Z_a)/2 to define

$$
P_a=I+D_a(R-I).
$$

In the logical complex representation this is diag(1,z) on a, where z=c+is. It is unitary because the selected and unselected subspaces are orthogonal and R is unitary on the selected one.

## 2. Infinite-order certificate

**Theorem.** z has infinite multiplicative order.

Proof. If z were a root of unity, both z and z^-1 would be algebraic integers. Their sum 2c would be an algebraic integer. Its square is 20/9, a rational noninteger. But every rational algebraic integer is an integer, a contradiction. QED.

Equivalently the phase angle is an irrational multiple of 2π. This conclusion is exact and does not depend on a numerical estimate of an angle or a long simulation failing to return.

## 3. Density of single-logical-qubit control

The powers of z are dense in the unit circle. One elementary argument is that for every positive integer n, the pigeonhole principle gives two of the first n+1 fractional multiples of the irrational angle within 1/n of each other. Their difference gives a nonzero arbitrarily small signed angular step modulo 2π; multiples of that step approximate any circle position. Inverses are available by negating the imaginary comparative.

Thus the closure of powers of P_a contains every diagonal phase diag(1,e^(iθ)). Up to global phase these are the Z-axis rotations. The exact Hadamard K_a of 026 conjugates Z to X, so the closure also contains the corresponding X-axis rotations. The Z-X-Z Euler factorization of a two-dimensional unitary up to global phase then proves density in the projective single-qubit unitary group.

This proves approximate universality on the encoded logical qubit, not exact generation of arbitrary real or complex amplitudes. Finite words remain countable, and their coefficients lie in the specified arithmetic ring.

## 4. Two logical qubits

The conditional exchange C of 027 obeys C Z_target C^-1=Z_control Z_target. The closure of the generated group therefore contains all continuous rotations exp(iθ Z⊗Z), in addition to every local rotation. By conjugating with available local rotations it contains exp(iθ σ_a⊗σ_b) for any Pauli directions a,b. Along with the six local traceless Pauli products, the nine two-body products form a real basis of the traceless Hermitian 4×4 matrices (orthogonality follows from the Pauli traces). Their imaginary multiples span the Lie algebra su(4).

For clarity, the conclusion does not require a new controllability assumption: the product formula for matrix exponentials approximates the exponential of any real linear combination of those generators by products of available exponentials. Every special unitary has a traceless skew-Hermitian logarithm, by diagonalization and selection of eigenangle representatives summing to zero. Hence the closure contains SU(4) up to the irrelevant overall logical phase. This establishes dense projective two-logical-qubit control in each eight-real-coordinate sector of 027.

The proof is about the operation set generated by the explicitly supplied selective and coherent comparative primitives, not about the original finite group of icosians.

## 5. Accounting and limitations

The arithmetic used by the gate inventory is Z[φ,1/6] in real phase-encoded coordinates. We have not established a bounded-word approximation compiler, its convergence cost, a fault-tolerance threshold, an implementation of arbitrary local masks in chronological carrier motion, or a physical quantum experiment. In particular the two logical bits in 027 and the shared phase register must be tracked separately; the latter is not a third independent complex qubit.

The exact phase theorem uses no imported T gate or prescribed π/4 rotation as its non-Clifford resource. The non-Clifford phase is derived from the pre-existing golden comparative. Standard unitary approximation and Pauli algebra are mathematical background; no claim of priority for those general theorems is made.

## 6. Reproduction

The [verification source](Quantum_Verification/verify_027_029.js) checks the numerator matrices of both selected phase operations, their exact norm identities with denominator three cleared, commutation with the shared complex structure, and the controlled-NOT conjugation of a local Z into a two-body ZZ. The exact infinite-order and density claims follow analytically from the proofs above, not a finite numerical experiment. The finite matrix certificate was executed on 16 December 2026.

Related: [025 — golden comparative](025_Golden_Joint_Registration_and_Exact_CHSH_Witness.md), [026 — native Hadamard](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [027 — controlled registers](027_Native_Comparative_Gate_Closure.md).
