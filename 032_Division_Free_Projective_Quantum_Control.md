# Division-free projective quantum control and exact golden norm lineage

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 032 · Version 1.0 · 16 December 2026

**Status:** Exact projective gate calculus and software arithmetic verification. AI-assisted preparation. Not peer reviewed.

## Abstract

The scalar-invariant fold and homogeneous transport research already distinguish information direction from scalar magnitude. Applying the same distinction to the comparative quantum gate inventory eliminates division even by two or three from exact forward gate arithmetic, while retaining the logical projective action. Each gate is represented by a golden-integer numerator operator and a positive scalar squared-norm multiplier. A single accumulated norm lineage suffices for normalized quadratic observations of the coherent state. The specific golden maximally entangled state previously requiring denominator three in normalized coordinates is prepared exactly as a projective state by three native comparative operations. This is not a claim of norm-preserving unscaled matrices or bounded-width exact execution; common scalar lineage and physical gate availability remain explicit resources.

## 1. Inherited setting and scalar distinction

Let A=Z[phi], phi²=phi+1. Use the independent logical labels d,r and shared real/imaginary phase label e constructed in [027](027_Native_Comparative_Gate_Closure.md). Each active sector is an eight-real-coordinate representation of four complex coefficients. Write J for multiplication by i on the phase label. X and Z are the signed exchange and polarity read of each logical register.

The December 8 scalar-invariant fold study and December 15 homogeneous tangent and projective Horner studies distinguish an exact numerator from a scalar normalization factor. The present construction applies that principle to logical gate states, rather than asserting that the physical fold automatically effects a norm update.

Represent a nonzero state by v in A^8 and its squared norm N=v^T v>0 in the physical real embedding. The complex logical ray is the ray of v, not an assertion that N=1. A common scalar applies to all eight real components in this sector.

## 2. Scaled isometry theorem

**Theorem 1.** Suppose an integer-golden real matrix M commutes with J and satisfies M^T M=cI, with c in A positive in the physical embedding. Then M induces the same logical ray transformation as the complex unitary M/sqrt(c). Its forward action is v→Mv and N→cN. For any normalized quadratic observation with projector P, the weight after the gate is

$$
p=\frac{(Mv)^TP(Mv)}{cN}.
$$

Proof: the normalized matrix is complex-linear and orthogonal, hence unitary. The norm identity follows by multiplication. In every coherent component the same positive scalar cancels from the normalized quadratic response. Since c>0, the map never sends a nonzero vector to zero. QED.

For a chronological sequence M_1,...,M_k of such algebraic gates, the numerator is M_k...M_1 v and its squared norm is N_0 times the product of their c values. This follows by induction without a matrix inverse or division. The inverse projective operation is represented by M^T: the composition M^T M=cI restores the ray, but not necessarily its original integer representative. A global norm lineage must not be used for independently rescaled paths that later interfere unless their relative scales have been preserved.

## 3. Exact gate inventory without divisions

Let tau=2-phi=phi^-2 and B_tau=Z+tau X. The existing comparative gates have these numerator representatives:

| Logical gate | Numerator operator | Squared-norm multiplier c |
|---|---|---|
| Pauli X | X | 1 |
| Pauli Z | Z | 1 |
| Hadamard | X+Z | 2 |
| Quarter-phase S | I on logical 0, J on logical 1 | 1 |
| Controlled exchange | Address-conditioned X | 1 |
| Original order-five comparative G | -phi I+JY+(phi-1)JX | 4 |
| Golden weighted mix | B_tau | 1+tau²=3tau |

All entries belong to A. The quarter-phase and controlled exchange are exact signed permutations in the stated address model. The conditional write/selector is an explicit primitive, not an inferred physical contact. The Hadamard numerator is the native sum/difference; its norm identity follows from XZ=-ZX. The order-five numerator is twice the exact unitary in [030](030_Dyadic_Universal_Gates_from_Native_Order_Five.md). For B_tau, the cross terms cancel by anticommutation. The two scalar multipliers 2 and 3tau are exact norm factors, not new rotations or prescribed radial seam steps.

It is not necessary to implement the phase-encoded Hadamard of 026 if only the unconditional logical ray is required; X+Z has the correct projective action without an auxiliary phase rotation. For a controlled version, however, the overall scale and any phase of a branch must be handled coherently. A selectively applied numerator with a different multiplier on the active branch would generally not be a scaled isometry. The table's controlled exchange has multiplier one on both branches.

**Corollary.** The projective universality proof of 030 survives with no scalar divisions during forward logical gate execution: replace each normalized generator by its listed numerator. The exact action on rays is identical gate by gate. This is approximate universality of the gate group and exact implementation of the specified projective words, not exact reachability of every ray.

## 4. Exact three-stage projective preparation

Preprint 031 proved that the normalized representative of s=(1,tau,tau,-1) is unavailable over the dyadic ring in the fixed encoding, regardless of global phase. That theorem does not restrict an integer-golden projective representation.

Start at the single logical basis vector |00> (real phase). Execute:

1. B_d=X_d+Z_d, producing |00>+|10>, norm squared 2.
2. Controlled exchange from d to r, producing |00>+|11>, norm squared 2.
3. B_tau on d, producing exactly

$$
\boxed{s=|00>+\tau|01>+\tau|10>-|11>},\qquad N=6\tau=12-6\phi.
$$

Every coefficient is real and integer-golden. No common complex scalar need be applied. The result is the same logical ray as the exactly normalized state of 029; its norm is tracked rather than materialized as a normalization coefficient. The circuit uses only the specified comparatives and selective exchange. It does not establish physically coherent preparation or that gate dependencies are chronologically eligible.

The norm lineage is 1→2→2→6tau. The prepared ray is maximally entangled because its coefficient matrix B_tau has B_tau B_tau^T=3tau I. No probability or square root is evaluated during this forward preparation.

## 5. Resource accounting and limitations

The representation avoids scalar division in the listed gate updates; it does not remove multiplication by integer-golden coefficients, comparison operations, state-vector arithmetic, or division from a numerical probability read. A normalized read can instead be retained as a numerator-denominator pair. The norm ledger may grow, and so may individual integer coefficients. Exact arbitrary-length computation is not a bounded-width result. The existing homogeneous tangent research proves analogous finite-state limitations in another representation.

Independent direct-sum sectors must preserve relative scale if subsequently coupled; this paper only proves unconditional common-scale operations within a sector. One scalar norm cannot replace the phase and magnitude of independently tagged coherent branches. Nor is an address mask itself evidence of chronological read/write availability. These distinctions are essential for a hardware interpretation.

## 6. Fresh verification

The companion [exact BigInt verification program](Quantum_Verification/verify_032_033.js) checks all 64 Gram entries for eight concrete gate instances, including both logical Hadamards and both order-five numerators, verifies the three-gate prepared vector and its norm, and runs 64 reproducible integer-golden payloads through 128 numerator operations each. In the fresh 16 December 2026 run:

- 512 scaled Gram entries passed;
- 8,192 exact propagated norm identities passed;
- largest observed integer magnitude component in the stated sample was 76 bits;
- the exact prepared ray and norm (12,-6) passed.

The magnitude count measures sampled coefficient growth, not a worst-case register width, throughput or a physical hardware benchmark. The test starts from the established address representation of 027. The companion paper 033 checks the measurement instrument on the prepared state.

Related: [026](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [029](029_Coherent_Preparation_of_Golden_Entangled_State.md), [030](030_Dyadic_Universal_Gates_from_Native_Order_Five.md), [031](031_Exact_Dyadic_Phase_Rigidity_and_State_Preparation_Boundary.md).
