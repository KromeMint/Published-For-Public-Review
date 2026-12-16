# Independent bank displacements and a unique maximal invariant encoding

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 045 · Version 1.0 · 16 December 2026

**Status:** Exact representation-theoretic classification and conditional coefficient-space construction. AI-assisted preparation; not peer reviewed.

## Abstract

Two independent carrier banks are sufficient to protect four real logical coefficients against a common signed clock/orthogonal displacement. If the two banks instead suffer arbitrary independent displacements, their error group becomes L×L. We prove that the protected dimension remains at most four under the real scalar-compression criterion, but that every code attaining four must equal the joint invariant subspace. In contrast to a localized shared station code, this invariant code stores each logical coefficient uniformly across its own sixty-position orbit. All independent bank displacements then act trivially. The result is a sharp distinction between correcting a common displacement, tolerating independent displacements through invariance, and identifying independently slipped stations without revealing logical data. No chronological or physical gate implementation is claimed.

## 1. Two-bank coefficient model

Let L=C30×C2 and let each of two independent 120-real-coordinate banks have two regular orbits of L. The complete real space is R^240. Write its coordinates as (bank,p,g), bank,p binary and g in L. For a common displacement a, both banks transform by left translation of g by a. For independent displacements (a,b) in L×L, the first bank translates by a and the second by b. This is a direct sum of independent coefficient spaces, not a tensor product of two physical systems or a deterministic conjugate view.

The criterion is the one stated in 043: a real isometry C:R^k→R^240 obeys C^T U_x^T U_y C=lambda_xy I_k for the specified error group. Since the group includes identity this is equivalent to scalar compression of every U_x. We analyze that criterion, including degenerate codes, not every conceivable projective-only decoder with external fault flags.

## 2. Common displacements versus independent slips

For common displacements the group is L acting on four regular orbits. By 043, k≤4, and four coefficients supported at one common station attain the bound with sixty orthogonal four-dimensional error images.

For independent displacements, this localized code no longer satisfies the joint criterion. If a is identity and b is nonidentity, the compression on the four orbit seeds is diag(1,1,0,0); interchanging banks gives diag(0,0,1,1). Neither is scalar. The syndrome that determines which bank is at the original station can distinguish the distribution of logical coefficients between the banks. Independent station reads cannot simply be assumed to be a nondestructive common syndrome. The exact finite test finds 118 nonscalar compressions of this form among the 3,600 independent relative displacement pairs.

## 3. The full independent-group theorem

Complexify the real representation only for the character argument. For the group L×L, the first bank contains characters (chi,1) with multiplicity two, while the second contains (1,chi) with multiplicity two. Here chi ranges over the sixty characters of L. The trivial pair (1,1) has multiplicity four. The other 118 occurring characters have multiplicity two; characters nontrivial in both factors do not occur.

**Theorem.** Under the real scalar-compression criterion for all independent bank displacements:

1. The protected real dimension satisfies k≤4.
2. If k≥3, the encoded subspace is contained in the joint invariant subspace.
3. At k=4, the encoded subspace equals that invariant subspace, uniquely as a subspace (not as a choice of basis).

Proof. Let P_chi be the Hermitian character projectors. Scalar compression of all group elements implies C*P_chi C=a_chi I_k. Each a_chi≥0 and their sum is one. If a_chi>0 then k≤rank P_chi, exactly as in 043. The maximum rank is four, proving the bound. If k≥3 all nontrivial occurring characters have rank two and therefore a_chi=0. Positivity implies P_chi C=0 for each such character: its compression is (P_chi C)* (P_chi C). Thus the image of C lies entirely in the rank-four trivial subspace. At k=4 their dimensions agree. Since the invariant subspace has a real basis, the same conclusions hold for the original real code. QED.

This proof permits degenerate error images; it is stronger than counting pairwise orthogonal syndrome spaces.

## 4. Constructive invariant state

Let u_(bank,p) be the indicator vector of the corresponding sixty-position orbit. These four vectors have mutually disjoint supports and squared norm sixty. For an arbitrary four-real-coordinate logical vector v define

$$
C(v)=\sum_{\mathrm{bank},p}v_{\mathrm{bank},p}u_{\mathrm{bank},p}.
$$

Then ||C(v)||²=60||v||², and every independent displacement satisfies U_(a,b) C(v)=C(v). The state is unchanged, not merely recovered after measuring a syndrome. The scalar sixty can be retained as a projective norm lineage; no normalized irrational coefficient need be stored. The logical complex structure can be chosen as a fixed pairing of the four invariant coefficients and commutes with the displacement action on this subspace.

The uniform state can be prepared from one seed per orbit by the sum of its sixty translated registrations. This is an algebraic coherent gather/replication operation on scalar amplitudes, not permission to clone an unknown physical state. It requires access to the corresponding independently writable fields. There is no ability to infer either actual displacement from the invariant state, since every displacement acts identically on it. An independent fault flag would be needed to repair external clock control state.

To operate on the protected state, a gate must preserve the invariant subspace. For example a common real linear mixing of the four orbit coefficients applied identically at every station preserves the encoding. Logical complex-linear gates require the additional condition that their four-real-coordinate matrices commute with the chosen complex structure. This is an exact algebraic interface; a simultaneous coherent mixing across actual physical conjugate banks has not been established. Paper 044 identifies the restricted common-contact geometry.

The invariant code protects against permutations of the prescribed form, not arbitrary coefficient corruption, local deletion, phase error, or leakage. Its sixty-position occupation per orbit is a cost, not new storage capacity.

## 5. Exact verification

The companion [checker](Quantum_Verification/verify_044_045.js) tests every one of 3,600 independent displacement pairs on each of the four integer invariant basis vectors: 14,400 exact invariance checks. It also checks all 57,600 Gram entries between the 240 common-displacement localized code basis vectors, and verifies the 118 nonscalar localized compressions for independent slips. All sampled or enumerated assertions passed in fresh JavaScript execution on 16 December 2026. The uniqueness theorem is analytical and does not depend on the finite tests.

Related: [041](041_Full_H30_Signed_Clock_Recovery.md), [043](043_Joint_Clock_Orthogonal_Recovery_Bound.md), [044](044_Conjugate_Inverse_Carrier_Contact_Resources.md).

## Conclusion

Independent bank resources solve the multiplicity problem, but independent bank faults change the protected encoding. Localized common-station recovery and invariant distributed storage have distinct operational contracts. The maximal invariant encoding is forced by the independent-group representation under the stated criterion. The next implementation question is whether eligible native contacts support coherent logical mixing of these invariant orbit coefficients without releasing their protection.
