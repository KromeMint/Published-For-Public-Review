# Native orthogonal phase reference and exact correction of common phase-register reflections

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 040 · Version 1.0 · 16 December 2026

**Status:** Exact real-coefficient encoding and recovery theorem. AI-assisted preparation; not peer reviewed. Not a physical antiunitary quantum operation or a fault-tolerance claim.

## Abstract

Preprint 039 showed that a common reflection of the shared real/imaginary phase register conjugates the unknown logical state while remaining invisible to the real stabilizer syndrome. We introduce a relational phase reference using the already available orthogonal clock bit. The encoded state is proportional to the pair (v,Jv), where J is the existing native phase structure. Common phase reflection takes this relation into the orthogonal pair (v,-Jv), with appropriately transformed logical coefficients. The signed orthogonal comparative distinguishes the two relations without determining the unknown logical coefficients. All common signed phase-register permutations are thereby correctable up to a common logical phase in the real-coefficient model. This uses a dedicated reference degree of freedom, not a duplication of independent unknown quantum states.

## 1. Native resources and selected encoding

Use the fixed address (p,d,f,t,e) of preprint 024, with d the orthogonal exchange bit and e the shared real/imaginary phase bit. The corresponding signed operators are X_d,Z_d,X_e,Z_e. Let J=X_e Z_e, so J²=-I and J^T=-J. In the complex interpretation J represents multiplication by i.

Let v denote arbitrary logical coefficients in a subspace on which both J and the logical operations are defined. Dedicate the orthogonal bit d to a reference rather than treating it simultaneously as an independent data qubit. Define the two real-linear injections

$$
V_+(v)=(v,Jv),\qquad V_-(v)=(v,-Jv),
$$

where the first and second blocks are d=0,1. They are complex-linear in the fixed shared phase convention, and each has squared norm 2||v||². Their images are orthogonal because the two terms in their inner product cancel. In ordinary complex notation these are the logical data tensored with the fixed reference rays |0>+i|1> and |0>-i|1>.

From a seed v in d=0, the numerator operation I+J X_d prepares V_+(v). Its full scaled Gram identity is (I+J X_d)^T(I+J X_d)=2I, since J X_d is skew orthogonal and squares to -I. This is a reversible projective operation with no square-root normalization. It preserves arbitrary logical amplitudes; it is not the nonlinear map v→v⊗v and does not clone an unknown state.

## 2. Signed reference syndrome

Define the signed comparative

$$
A=J X_d Z_d.
$$

This is the logical Y observable on the reference bit. It is real symmetric, squares to identity, and commutes with J. Direct substitution yields

$$
A V_+(v)=V_+(v),\qquad
A V_-(v)=-V_-(v).
$$

Thus I±A is a division-free numerator for the two orthogonal syndrome projectors. It selects the sign of the fixed relational phase without determining or measuring the unknown logical input v. The squared-norm rule for a selected branch is the explicit instrument assumption inherited from 033.

## 3. Common phase-register fault group

A phase-register polarity fault K=Z_e acts by complex conjugation on all coefficients. It satisfies KJ=-JK. The exchange X_e=JK also anticommutes with J. A common signed permutation of the two real/imaginary coordinates has the form F=J^m K^b, with m modulo four and b binary; these eight maps are the dihedral group of signed two-coordinate permutations.

**Theorem 1.** The reference syndrome is (-1)^b after F. Applying K to the entire state if b=1 restores its original encoded logical ray, regardless of m.

Proof. F V_+(v)=V_{(-1)^b}(Fv), because FJ=(-1)^b JF. Its syndrome is therefore the indicated sign independently of v. If b=0 the resulting logical vector is J^m v. If b=1, applying K gives K J^m K v=J^-m v. In either case the difference from the original is a common phase i^m or i^-m. QED.

The common phase cannot in general be determined from an isolated logical ray. If a formerly global phase becomes relative to another coherently coupled sector, this theorem alone does not determine or correct it. Likewise the proof assumes the same signed phase fault acts on both reference blocks; independent corruption of the tag or syndrome instrument is a different fault model.

The correction K is a real coefficient operation and anti-linear with respect to the declared complex interpretation. It is not a permissible universal physical complex conjugation channel on an arbitrary quantum system. The present theorem concerns faults and correction of the real encoding, not the reversibility of an actual antiunitary physical channel.

## 4. Failure modes and resource costs

The reference bit is consumed by the encoding; it cannot simultaneously be counted as another independent logical complex qubit. The two tag eigenspaces require twice the real dimension of the original logical coefficient space. The five-factor perfect-code construction of 037 used 64 real coordinates for its sixteen orthogonal Pauli error spaces. A direct nondegenerate duplication of that entire space for two phase-syndrome classes requires 128 real coordinates, more than the single 120-label carrier. This is a dimension obstruction for that direct duplication, not a no-go theorem for every possible joint protection code.

A fault of the orthogonal exchange X_d itself also interchanges the two reference eigenspaces: X_d V_+(v)=V_-(Jv). It mimics a phase reflection in this syndrome, although the logical data transformation differs. Correction by K for such an unflagged tag exchange generally conjugates the logical information incorrectly. Protecting both fault types requires an additional independent relation or a different code. A data-bit exchange likewise is not detected by this reference syndrome.

## 5. Verification and provenance

The [exact verification program](Quantum_Verification/verify_040_041.js) uses the address representation of 024, constructs the reference from its signed real/imaginary pairs, and checks all eight common phase-register permutations on six logical test vectors, including nontrivial complex relative phases. All 48 exact syndrome and recovery cases passed on 16 December 2026. The universal claim follows from the algebraic proof, not the sample count.

The earlier native control-anchor and live SECDED research of 13 December 2026 explicitly required an independent intended witness and did not obtain fault recovery from the corrupted state alone. This construction addresses a different, coherent real-encoding fault by using a relational reference; it does not supply physical access to that reference. The earlier 039 impossibility on untagged arbitrary input remains valid.

Related: [024 — native orthogonal phase](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [026 — phase encoding](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [039 — shared-phase boundary](039_Multiple_Faults_and_Shared_Phase_Integrity.md), [041 — full signed clock recovery](041_Full_H30_Signed_Clock_Recovery.md).
