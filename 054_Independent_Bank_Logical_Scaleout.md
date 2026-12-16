# Independent-bank logical scaleout: exact dimension bounds and protected entangling operations

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 054 · Version 1.0 · 16 December 2026

**Status:** Exact conditional coefficient-space scaleout theorem and multi-logical-qubit software tests. AI-assisted preparation; not peer reviewed.

## 1. Independent bank bound

Generalize 045 to B independently writable 120-real-coordinate banks, each consisting of two regular orbits of L=C30×C2. The independent displacement group is L^B acting on their direct sum. Require the same real scalar-compression error criterion as 043 and 045, for the full group.

**Theorem.** The maximum protected real dimension is 2B. Every code of dimension k≥3 satisfying that criterion lies entirely in the joint invariant subspace; at dimension 2B, when B≥2, the protected subspace is unique.

Proof. Complexify the real representation only as a proof device. Each bank contributes two copies of each character of L, with that character nontrivial only in its own group factor. The trivial character has multiplicity 2B, all other occurring characters multiplicity two. Scalar compression of all group elements implies scalar positive compression of each character projector. At least one is nonzero, so k≤2B by its rank. For k≥3, every nontrivial character projector must compress to zero, which by positivity implies it annihilates the code. Therefore the code lies in the joint invariant subspace. Equality gives the uniqueness claim. Uniform orbit coefficients attain the bound. QED.

For B=1 the maximum is two, but uniqueness is not asserted. A complex logical n-qubit coefficient space has real dimension 2^(n+1). Hence, for n≥1,

$$
\boxed{B\ge2^n,\qquad N_{\rm real}\ge120\,2^n}
$$

in this full independent-displacement encoding. This is not a universal bound on all IAM encodings, tensor-product hardware, correlated errors, or quantum devices. It is exponential scaleout of a direct-sum amplitude representation, not an exponential quantum-memory advantage. Independent banks must actually supply independent coefficients; deterministic golden conjugation of an existing field does not increase the dimension.

## 2. Logical gate lift

Use B=2^n, one bank for each complex basis label j, and its two invariant orbit values for real and imaginary coefficients of z_j. This is an explicitly chosen different complex pairing from 046, where the banks were paired across a logical amplitude. It is permitted by the invariant representation but does not automatically inherit the physical contact gate of 046. Let C repeat each of the 2B real values over its orbit, C^T C=60I, and P=CC^T/60.

Every real logical orthogonal matrix M has the independently equivariant lift I-P+C M C^T/60. It acts on the code as M and on the complement as identity. If M commutes with the chosen logical complex structure it is a complex-linear unitary logical gate. In particular arbitrary single-qubit rotations applied across selected logical basis pairs, and the controlled exchange CX on two chosen bits, have such lifts. Since the phase and Hadamard gates of 047 and 026 are approximately universal on one logical qubit and controlled-NOT is entangling, the abstract logical gate algebra is approximately universal for n qubits (the standard universality result, not a new general theorem). The gates must be qualified with the newly chosen bank pairing; no physical cross-bank coherent port is inferred.

For a projective numerator B_L with B_L^T B_L=cI on the logical space, the action C(v)→C(B_L v) preserves invariance exactly and has norm multiplier c. It need not be a scaled isometry on the entire ambient space unless an appropriate common complement scale is included. No scalar division is needed for the specified projective numerator words on the invariant code.

## 3. Exact protected entangled states

Prepare a single logical seed |0...0>. Use the phase-adjusted Hadamard numerator (1+i)(X+Z) on the first bit; then apply controlled exchanges from that bit to each other bit. The unnormalized result is

$$
(1+i)(|0...0\rangle+|1...1\rangle),
$$

of squared logical norm four, for every n≥1. For n≥2 it is the GHZ entangled ray, not a product state. This is a coherent coefficient-vector construction and not an experimental Bell or GHZ test. The relative weights remain exact integer Gaussian coefficients.

Each complete gate preserves the uniform orbit code. Arbitrary independent bank displacement at complete logical operation boundaries fixes the encoded state, including the entangled ray. Protection during partial physical writes requires an actual equivariant implementation, not merely the existence of the gate lift.

## 4. Fresh verification and resource accounting

The [checker](Quantum_Verification/verify_052_054.js) generates the GHZ preparation using the actual numerator and controlled-bit permutations, not a preloaded final vector, for n=1,2,3,4. It checks the exact amplitudes and norm, verifies orbit sums, and applies 100 reproducibly selected joint displacement vectors to each final encoded state (400 exact invariance checks). All passed on 16 December 2026. The universal protection claim is algebraic, not inferred from these selected trials.

|Logical qubits|Independent banks|Real coefficient labels|Protected real dimension|
|---:|---:|---:|---:|
|1|2|240|4|
|2|4|480|8|
|3|8|960|16|
|4|16|1920|32|
|8|256|30720|512|
|16|65536|7864320|131072|

Only the first four rows were materialized and tested. Remaining rows are exact resource formulas, not executed benchmarks. Each label is a coefficient slot, not a single bit. Word widths, coherent operator resources, phase and control metadata, independently writable fields and chronological access are additional costs. The earlier six-plate historical payload simulation of 044 does not establish this gate interface or a physical quantum device.

Related: [043](043_Joint_Clock_Orthogonal_Recovery_Bound.md), [044](044_Conjugate_Inverse_Carrier_Contact_Resources.md), [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md), [050](050_Equivariant_Logical_Gates_and_Complete_Contact_Cover.md), [052](052_Native_Factorized_Orbit_Accumulation.md).
