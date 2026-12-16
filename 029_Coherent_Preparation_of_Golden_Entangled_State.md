# Coherent preparation of the golden maximally entangled registration state

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 029 · Version 1.0 · 16 December 2026

**Status:** Exact reversible preparation circuit in the declared comparative gate model. AI-assisted preparation. Not peer reviewed.

## Abstract

Preprint 025 specified a golden-weighted maximally entangled coefficient state to produce an exact CHSH witness. Here we provide a norm-preserving preparation from a single logical basis seed using the native comparative Hadamard, a selectively registered controlled exchange, and a second golden comparative with a shared phase channel. Every real coefficient of the resulting state lies in Z[φ,1/6]. No square-root normalization, preloaded entangled vector or singlet correlation formula is required in the circuit. The original Bell witness is recovered in a new, explicitly phase-encoded two-logical-qubit representation. This is a gate-model preparation theorem; chronological coherent hardware execution remains open.

## 1. Target and representation

Let τ=2−φ. The desired logical state, up to normalization and global phase, is

$$
s=(1,\tau,\tau,-1)^T,\qquad \|s\|^2=2(1+\tau^2).
$$

The model of [025](025_Golden_Joint_Registration_and_Exact_CHSH_Witness.md) used the orthogonal and antipodal bits as independent logical real channels. The present construction uses the two logical channels d,r of [027](027_Native_Comparative_Gate_Closure.md), with e reserved for the real/imaginary phase encoding. This change of representation is essential: the phase bit is not simultaneously a second data qubit.

The four logical X/Z matrices in the new representation have the same coefficient action as the old ones, so their correlation formulas transfer to this explicitly prepared logical state. This is not a claim that the old four-label real state was prepared within its original four-dimensional representation.

## 2. Exact normalization without radicals

The golden identities φ^-1=φ−1 and τ=φ^-2 imply

$$
1+\tau^2=3\tau,\qquad
\phi^2+\phi^{-2}=3.
$$

Introduce the symmetric comparative

$$
B_\tau=Z+\tau X=\begin{pmatrix}1&\tau\\\tau&-1\end{pmatrix}.
$$

It has Bτ²=(1+τ²)I. The phase-encoded scalar

$$
u=\frac{\phi^2+i}{3}
$$

satisfies

$$
|u|^2(1+\tau^2)=1.
$$

Indeed (φ^4+1)(1+τ²)=9: multiply φ²+φ^-2=3 by φ² and then use 1+τ²=3φ^-2.

Consequently the exact logical unitary Uτ=uBτ is available as the algebraic combination of the signed comparison Z, exchange X, golden weighting τ, and the phase-encoded scalar multiplication (φ² I+J)/3. It is a norm-preserving combined operation, although neither factor is asserted individually norm-preserving. Its inverse is its conjugate transpose, directly expressed in the same arithmetic. Uτ is an explicitly added comparative gate; we do not assert that it is an exact finite word in the smaller gate set of 028.

## 3. Prepare from one seed

Start from logical |00> with phase register in its real basis state.

1. Apply the phase-encoded Hadamard K_d=(1+i)H_d/√2, equivalently (1+i)(X_d+Z_d)/2. The first expression uses a unit global phase; the second is the actual arithmetic.
2. Apply the native selective controlled exchange C_(d→r). The resulting logical vector is (1+i)(|00>+|11>)/2.
3. Apply Uτ to the d register. The coefficient matrix of the Bell pair is proportional to I, so multiplication on d gives Bτ and the resulting logical vector is

$$
|\Psi\rangle=\frac{(\phi^2+i)(1+i)}{6}
\begin{pmatrix}1\\\tau\\\tau\\-1\end{pmatrix}.
$$

The common coefficient is (φ+i(φ+2))/6, from φ²=φ+1. Its squared magnitude times the squared norm of s equals one. The real encoded state in the ordered (d,r,e) coordinates has numerator pairs over six

$$
(\phi,\ \phi+2,\ \phi-1,\ 3-\phi,\
\phi-1,\ 3-\phi,\ -\phi,\ -(\phi+2)).
$$

The sum of the eight squared numerators is exactly 36. No √2, √3, or arbitrary real normalization coefficient is introduced in the executed arithmetic.

## 4. Joint registration and entanglement

The logical coefficient matrix is proportional to Bτ, with Bτ Bτ^T=(1+τ²)I. Its normalized reduced density matrix is I/2. Hence the logical state is maximally entangled in this factorization.

The X/Z registrations of the two logical bits commute across channels. With quadratic norm registration, their correlations are those of 025:

$$
E_{00}=(2\phi-1)/3,\quad E_{01}=E_{10}=2/3,\quad
E_{11}=-(2\phi-1)/3,
$$

and the exact CHSH witness is (4φ+2)/3. This follows by applying the four logical observable products to s and noting that a common unitary phase convention cancels in the normalized response. No conventional singlet dot-product formula enters the calculation.

## 5. Verification and scope

The [exact verification source](Quantum_Verification/verify_027_029.js) checks the golden scalar identity with denominators cleared, the eight real numerator coefficients of the prepared state and its exact norm. The preparation formula itself follows analytically from the three sequential logical gates above. These are reversible linear coefficient-space operations and software arithmetic checks, not quantum hardware experiments.

The actual coherent comparative read/write operations, their simultaneous or sequential availability under native clock scheduling, and the interpretation of squared responses as physical measurement probabilities remain open. A controlled exchange based on a selective clock word must not be silently equated with a common-duration causal seam. The preparation theorem therefore closes the specified algebraic initialization problem without claiming the physical registration problem is solved.

Related: [025 — exact CHSH witness](025_Golden_Joint_Registration_and_Exact_CHSH_Witness.md), [026 — Hadamard](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [027 — two logical registers](027_Native_Comparative_Gate_Closure.md), [028 — golden phase universality](028_Golden_Irrational_Phase_and_Comparative_Universality.md).
