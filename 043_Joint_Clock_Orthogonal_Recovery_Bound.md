# Representation bound for joint full H30 and orthogonal-displacement recovery

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 043 · Version 1.0 · 16 December 2026

**Status:** Exact representation-theoretic bound for real-linear error correction under a specified scalar-compression criterion. AI-assisted preparation; not peer reviewed.

## Abstract

The full H30 recovery code of preprint 041 packs thirty four-real-dimensional error spaces into one 120-label carrier, but cannot also diagnose an independent orthogonal exchange. We prove that allowing every combined signed clock and orthogonal displacement forces a stronger limitation than merely counting nondegenerate errors: under the real scalar-compression condition for recovery of arbitrary coherent real-linear combinations, the protected real dimension of any code on this carrier is at most two. The bound follows from the multiplicity-two regular representation of the abelian displacement group, and is attained by a two-dimensional real code. It rules out a four-real-dimensional complex logical qubit under this specific correction criterion, even if degeneracy is permitted. It is not a no-go theorem for every projective recovery convention, physical noise model, or multicarrier architecture.

## 1. Native group and representation

Let T be the fixed signed order-thirty carrier permutation and O the commuting orthogonal involution of 024. Their group L=C30×C2 acts freely on each of the two sixty-label components indexed by p. Each component is a regular orbit with labels (n,d). The real coefficient representation on R^120 is consequently two copies of the real regular representation.

The error set is all sixty permutations U_g=T^n O^d, not just T^n. Assume the real scalar-compression criterion

$$
C^T U_g^T U_h C = \lambda_{g,h} I_k
$$

for a real isometric encoding C:R^k→R^120. This is the exact orthogonal-compression condition for a linear error space with real coefficients and scalar logical inner products. We analyze this stated condition, not every imaginable decoder that restores rays only modulo complex phases, or one that uses independently supplied error flags. Since U_g^T U_h=U_{g^-1 h}, the criterion is equivalent to C^T U_g C being scalar for every g.

## 2. Multiplicity obstruction including degenerate codes

Complexify the real coefficient representation and the isometry C solely as a mathematical proof device; this auxiliary complexification is not the e-channel encoding of the logical data. Each complex character chi of the finite abelian group L has multiplicity two: it occurs once in each regular orbit. The character projector

$$
P_\chi=\frac1{60}\sum_{g\in L}\overline{\chi(g)}U_g
$$

has complex rank two and is Hermitian positive semidefinite. Orthogonality of finite characters gives sum_chi P_chi=I.

**Theorem.** Every encoding satisfying the stated scalar-compression criterion has k≤2.

Proof. By linearity of compression, C^*P_chi C=a_chi I_k for each character, where a_chi≥0 by positivity. Summing yields sum_chi a_chi=1, so some a_chi is strictly positive. For that character, k=rank(C^*P_chi C)≤rank(P_chi)=2. QED.

This proof does not assume that distinct error images are orthogonal; it covers degenerate scalar-compression codes as well. A complex logical qubit in the real coefficient representation of 041 has four real degrees of freedom, hence cannot satisfy this joint full-group criterion within the single carrier.

More generally, if a finite abelian permutation representation has r independent regular orbits, the same argument bounds the protected real dimension by r for its complete group-error set and this criterion.

## 3. Attainment and resource accounting

Place an arbitrary real pair (a,b) at (n,d)=(0,0) in the two components p=0,1. The sixty displacement words carry the two-component real data to sixty distinct (n,d) stations, yielding sixty disjoint orthogonal two-dimensional real spaces. They fill all 120 real coordinates. Reading the common station identifies g and applying the complementary positive group word recovers the real pair.

This construction saturates the bound. It protects a two-real-dimensional data space (sometimes described as a rebit), not an arbitrary four-real-dimensional complex logical qubit in the shared phase-coordinate encoding. It does not require an independently functioning phase bit, since the signed clock digit is part of the displacement syndrome.

For four-real-dimensional protection against the same full group under this criterion, at least four regular-orbit copies are needed in an architecture consisting of regular orbits. Two independent 120-label coefficient carriers give four such orbits if they support the same group action on each and share a reliable recovery interface. The disjoint-station construction then provides an algebraic sufficient example. This is a resource bound and conditional construction, not a claim of a physical multi-carrier implementation or proven conjugate/inverse contact eligibility.

## 4. Relation to earlier recovery modes

The 041 code corrects thirty T errors with a four-real-dimensional logical space by using two regular-orbit components and their orthogonal reference structure. Including all O errors changes the group representation and its multiplicity bound. The 042 reference code solves a different fault family (common phase reflection and one selected reference fault) by dedicating three reference factors, not by claiming simultaneous correction of every full-group displacement.

The bound is specifically for scalar compression over the real encoding. A weaker criterion allowing nonscalar compressions that amount to logical complex global phases, a different accessible phase reference, a flagged noise model or independently implemented additional carriers may change the problem. No impossibility for those cases is asserted.

## 5. Verification

The [exact verification program](Quantum_Verification/verify_042_043.js) additionally reconstructs the regular-orbit indexing (p,n,d), verifies all sixty error words acting on the two seed coordinates and checks the resulting permutation basis covers 120 distinct coordinates. The orthogonality and upper bound follow from the direct support and character-projector proofs; no floating-point eigenvalue test is used.

Related: [024](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [038](038_Native_Clock_Displacement_Faults_and_Leakage_Recovery.md), [041](041_Full_H30_Signed_Clock_Recovery.md), [042](042_Three_Native_Signed_References.md).
