# Native clock-displacement faults and exact leakage-aware recovery

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 038 · Version 1.0 · 16 December 2026

**Status:** Exact finite error-model classification for the selected code of 036–037. AI-assisted preparation. Not peer reviewed.

## Abstract

The standard five-qubit code realized in preprint 037 corrects single-factor Pauli faults. A native clock displacement is not generally such a fault: it can move coefficients into the unselected stations of the 120-label carrier. We therefore retain all sixty complex address labels and classify the errors induced by independent clock shifts, orthogonal exchange and the cross-component exchange. For the fixed encoded subspace, the sixty relative displacements have only twenty-eight scalar code compressions, including identity. Exhaustive finite search establishes maximal mutually correctable displacement families of size five for clock shifts, six with orthogonal exchange, and twelve with the cross-component exchange. A twelve-error family has mutually orthogonal two-dimensional error spaces, giving an exact recovery instrument even when some of its support leaves the selected 32-complex-dimensional block. This is a coherent coefficient-space result, not a physical fault model or a hardware scrub benchmark.

## 1. Ambient space and fault definition

Retain the 120-label address decomposition of 024 and 036: (p,d,f,t,e) with binary p,d,e, fivefold f and threefold t. Interpret e as a common real/imaginary coordinate. The ambient space has sixty complex coefficients indexed by (p,d,f,t). The five-qubit code C of 037 is embedded in the selected stations f<4, t<2 by identifying the five logical bits (p,d,b,a,c), f=2b+a and t=c. The unnormalized real codeword columns C0,C1 have squared norm sixteen.

Define the complex-linear permutation error U_l on all sixty coefficients by

$$
(p,d,f,t)\mapsto(p\oplus u,d\oplus v,f+a\bmod5,t+b\bmod3),
\quad l=(u,v,a,b).
$$

These are the completed independent residue shifts T^6 and T^10, the orthogonal involution O, and the anchor-derived component exchange X_p of 036 before restricting it to the selected block. They form a commuting group L=C2×C2×C5×C3. Their composition law is componentwise. The first two factors are not ordinary elapsed T ticks, and a displacement in this model does not establish any physical seam event. Unmasked shifts can leak outside the selected station block. No assumption of arbitrary single-factor Pauli form is made for these permutations.

## 2. Exact error criterion

For the 60×2 integer codeword matrix C=[C0 C1], set

$$
B(l)=C^T U_l C.
$$

Then C^T C=16I. For two candidate errors U_l,U_m the quantum correction condition is that B(m-l) is a scalar 2×2 matrix. This is the usual code-space error correction criterion (not claimed as a new general theorem). It also follows directly when all distinct error spaces are orthogonal, as in the families below.

**Theorem 1.** Among all sixty relative shifts, B(0)=16I, exactly twenty-seven nonidentity shifts have B(l)=0, and the remaining thirty-two shifts have nonscalar compression.

The exact census, with matrix entries in row-major order, is

| Compression | Count |
|---|---:|
| (16,0,0,16) | 1 |
| (0,0,0,0) | 27 |
| (0,-2,2,0), (0,2,-2,0) | 4 each |
| (0,4,-4,0), (0,-4,4,0) | 4 each |
| (0,4,4,0), (0,-4,-4,0) | 4 each |
| (0,2,2,0) | 4 |
| (-4,2,2,-4), (4,2,2,4) | 2 each |

Proof by exact finite certificate: construct the two codewords by four stabilizer sum operations from the basis seeds, embed them in the actual address chart, permute the 60 coefficients by each shift, and take four integer inner products. The companion script supplies all sixty entries, checks the scalar classification, and reproduces the census. No approximate tolerance is used. QED.

In particular all pure fivefold shifts and all pure threefold shifts have zero compression except identity. They are each individually correctable error families, but their union is not: the combined displacement (0,0,1,1) has compression [[0,-2],[2,0]]. Thus simultaneously tolerating unknown errors from two different clock families requires a joint error criterion, not two separate successful calibration tests.

## 3. Maximal correctable displacement sets

Construct the finite graph on candidate shifts in a specified subgroup of L, with distinct vertices l,m adjacent exactly when B(m-l) is scalar. All compatible nonidentity differences here have zero compression, so cliques are mutually orthogonal error families. The graph is translation invariant, and any maximum clique can be translated to include identity. Enumerate cliques containing identity by recursive intersection of the remaining neighbor sets; prune a branch when its selected size plus remaining candidate count cannot exceed the best known size.

**Theorem 2 (finite certificate).** For the fixed code and the following candidate sets, the exact maximum numbers of mutually correctable displacement errors, including identity, are

| Candidate displacement group | Maximum family | Explicit attaining family |
|---|---:|---|
| C5×C3 (clock shifts only) | 5 | all fivefold shifts |
| C2×C5×C3 (include O) | 6 | O^v times the threefold shifts |
| C2×C2×C5×C3 (include X_p) | 12 | X_p^u O^v times the threefold shifts |

The exhaustive graph search in the companion script certifies the upper bounds as well as the displayed constructions. These maxima apply to this code, chart, and candidate permutation group; they are not universal limits on other codes or native architectures.

## 4. Division-free recovery with leakage

For the attaining twelve-error family E={U_(u,v,0,b)}, define C_l=U_l C. The exact Gram identities are C_l^T C_m=16 delta_lm I. The two-dimensional complex error spaces therefore occupy 24 of the 60 ambient complex dimensions. Define their orthogonal projectors P_l=C_l C_l^T/16. The additional projector onto the remaining 36 dimensions is I-sum_l P_l; it is a reject outcome for states outside the correctable span, not evidence that every other error can be detected.

For a coherent error sum E=sum_l lambda_l U_l and any logical coefficient vector z, the corrupted state is ECz. The integer-numerator recovery branch is

$$
U_l^{-1}C_l C_l^T E C z=16\lambda_l C z.
$$

The equality follows immediately from the Gram identities. Each nonzero branch restores the original logical ray, including its complex relative phase. The inverse displacement is a positive residue word on the address group. The projector numerators and common denominator sixteen can be retained homogeneously.

A threefold displacement can carry nonzero code coefficients into the spectator station t=2. For example both codewords have eight nonzero entries at each of t=0,1 in the selected chart, and a shift of one moves the eight t=1 entries to t=2. Projecting away all spectator labels before recovery would discard part of the error space. The recovery instrument above explicitly reads all sixty complex labels instead.

The syndrome projectors of 037 and these displacement projectors are different instruments; their union is not automatically correctable. No actual syndrome hardware or physical interaction rate is claimed.

## 5. Verification and limitations

The [exact checker](Quantum_Verification/verify_038_039.js) generates the codeword columns from the stabilizers, tests the sixty compressions, executes the clique search on all three candidate subgroups, and checks all 576 entries of the Gram matrix for the 24 shifted code basis vectors. Fresh JavaScript execution on 16 December 2026 obtained maxima 5, 6, 12 and all Gram checks passed. The finite search uses exact integers.

These results assume coherent selected transport, shared phase integrity and projective access to ambient coefficients. They do not establish that actual hardware noise follows this permutation model, that the necessary projectors are chronologically accessible, or that correcting the model is fault tolerant.

Related: [036 — native address block](036_Native_Five_Logical_Bit_Address_Block.md), [037 — single-qubit correction](037_Native_Five_Qubit_Error_Correction_and_Syndrome_Recovery.md), [039 — multiple faults and phase integrity](039_Multiple_Faults_and_Shared_Phase_Integrity.md).
