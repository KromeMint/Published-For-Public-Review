# Native comparative gate closure and independently controlled logical registers

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 027 · Version 1.0 · 16 December 2026

**Status:** Exact address-space construction and conditional gate algebra. AI-assisted synthesis. Not peer reviewed.

## Abstract

We extend the native Hadamard of preprint 026 to a two-logical-qubit representation with one shared complex-phase channel. The extension uses the verified 2×2×5×3×2 address decomposition, the existing independent fivefold clock advance, orthogonal exchange and signed address comparatives. Two disjoint pairs of fivefold stations provide an additional binary register, with the remaining station left invariant. Explicit selectively registered clock actions produce reversible controlled-NOT and swap gates; together with the comparative Hadamard and conditional phase, they form a native-coordinate Clifford inventory up to global phase. The construction acts on independent coefficient labels and requires selective routing and coherent comparative writes. These are stated algebraic operations, not proven chronological seam instructions.

## 1. Address and phase convention

Use the native carrier, clock T and orthogonal exchange O of [024](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md). The signed labels are indexed by (p,d,f,t,e) with p,d,e binary, f modulo five, and t modulo three. The respective actions O, T^6, T^10 and T^15 advance d,f,t,e independently.

The Hadamard of [026](026_Native_Hadamard_from_Signed_Fold_Comparatives.md) uses J=X_e Z_e as a common complex structure. The e channel is now a shared phase channel, not an additional logical qubit. The first logical binary variable is d. To obtain a second without assuming a new carrier exchange, partition the fivefold stations into the pairs (0,1), (2,3), and the unused singleton 4. On paired stations write f=2k+r with k,r binary. Fix p,k,t. The eight real coefficient labels (d,r,e) give four complex logical basis vectors. There are 2×2×3=12 such disjoint sectors, using 96 real labels in total. The remaining 24 labels are spectators for the new two-register construction. The choice of station origin and pairing is explicit; it is not claimed to be the unique or symmetry-forced pairing of a pentagon.

## 2. Selectively registered native exchange

Let P_f denote the diagonal selector of station f in the established address representation. A selector is an algebraic read/mask; its existence as a physical port is not implied by an address formula. Write F=T^6, with F^5=I. Define

$$
X_r=F(P_0+P_2)+F^4(P_1+P_3)+P_4.
$$

Both clock powers are positive forward words. This is an involution: it exchanges the two entries in each selected station pair, and fixes the singleton. It commutes with O and the antipodal exchange. Define Z_r with sign +1 on stations 0,2,4 and -1 on 1,3. On active sectors, X_rZ_r=-Z_rX_r, and the d and r channel algebras commute. On the singleton, X_r=Z_r=I, so the anticommutator claim is restricted to the active sectors.

The conditional exchange is not the same thing as taking an unmasked forward tick. Different branches invoke different powers, and common elapsed-time eligibility has not been proved. An implementation must account for that distinction.

## 3. Controlled operations

On an active sector let D_a=(I-Z_a)/2 for a=d,r. This is the projector onto logical value 1. Define

$$
C_{d\to r}=I+D_d(X_r-I),\qquad
C_{r\to d}=I+D_r(X_d-I).
$$

For the full carrier the second formula is additionally restricted to the active-station mask I-P_4; both controlled operations are the identity on the singleton. These operators are exact involutions and orthogonal because each is the identity on the control-zero subspace and a target exchange on the orthogonal control-one subspace. They commute with J and are therefore complex-linear. They act as the standard controlled-NOT permutations of the two logical bits. The three-operation composition C_(d→r) C_(r→d) C_(d→r) exchanges d and r and preserves the sector index and e.

The controlled gate is a direct sum, not the product of an independent target operation and a control operation. Selective registration is an additional allowed primitive in this construction. It is consistent with earlier research on selectively writable diamond coordinates, but that research did not prove these particular coherent gates are chronologically available.

## 4. Gate inventory from native comparatives

On either logical channel a=d,r we have:

| Operation | Exact expression in the active sector |
|---|---|
| Bit exchange X | X_a |
| Signed registration Z | Z_a |
| Complex Pauli Y | J X_a Z_a |
| Projective Hadamard | K_a=(I+J)(X_a+Z_a)/2 |
| Quarter-phase S | I+D_a(J-I) |
| Controlled-NOT | I+D_a(X_b-I) |
| Controlled-Z | I-2D_dD_r |
| SWAP | Three controlled-NOTs as above |

J acts as multiplication by i on the phase-encoded logical state. In particular J X Z represents Pauli Y with the ordinary complex convention. The phase-encoded Hadamard K is e^(iπ/4)H, so K²=J. A common global phase is harmless for unconditional logical gates, but is not automatically harmless when a gate itself is controlled. In particular controlled-K is not simply controlled-H up to a global phase; it adds a phase on the active control branch.

All entries of these real encoded matrices are dyadic integers. Their norm preservation follows from the signed permutation and projector identities and the Hadamard proof of 026. In the active sectors the standard logical Clifford generators have now been realized algebraically up to common phase.

## 5. Full block algebra and boundary

There is a stronger structural observation. Let G0 be the commuting group generated by O and T, acting freely on each of the two 60-label components. If all individual diagonal address selectors P_v are available, then for any v,w in the same component the unique transport g in G0 with g(v)=w yields a matrix unit E_wv=gP_v. The identity E_ab E_cd=δ_bc E_ad proves that golden linear combinations of these operators realize the entire 60×60 matrix algebra independently on each component. Conversely every such operation preserves p, so it cannot connect the two components. This is an operator-span theorem, not a universal unitary synthesis or a claim of zero-cost selection, arbitrary coefficient writes, or causal reachability.

Thus the finite permutation group is not the boundary of the comparative algebra. The resources explicitly allowed—selected reads, sums, signed differences, scalar weights and writes—matter just as much as the underlying permutations. Physical implementations must justify those resources rather than infer them from a dimension count.

## 6. Verification

The accompanying [exact verification source](Quantum_Verification/verify_027_029.js) checks the full 120-label address permutation model, including 96 active labels and 24 unchanged spectators for the controlled exchanges. It verifies controlled-NOT inversion, independent exchanges, the three-controlled-NOT swap, the two phase-encoded Hadamards and complex-linearity/norm identities. The underlying geometric address correspondence is separately certified in 024; this test starts from that established address representation and does not re-enumerate the quaternion coordinates.

The finite check was executed in JavaScript on 16 December 2026. It is a mathematical software test, not a new RTL run or quantum hardware measurement.

Related: [022 — local-gate boundary](022_Independent_Subsystem_Actions_and_Local_Gate_Boundary.md), [024 — independent phase subsystems](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [026 — Hadamard](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [028 — irrational golden phase and universality](028_Golden_Irrational_Phase_and_Comparative_Universality.md).
