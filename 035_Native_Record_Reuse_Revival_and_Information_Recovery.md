# Native record reuse, exact coherence revival and the boundary of information recovery

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 035 · Version 1.0 · 16 December 2026

**Status:** Exact finite-group recurrence and conditional reduced-state theorem. AI-assisted preparation; not peer reviewed.

## Abstract

We distinguish two superficially similar record operations: repeatedly coupling a path to independent fresh geometric markers, and repeatedly coupling it to the same native marker. In the first model the interference overlap is a power of the single-record overlap; in the second, it is the scalar part of a finite unit-icosian power and returns exactly after at most ten operations. A forward controlled inverse word restores an arbitrary path ray if the coherent record is retained. A reduced path with any genuine attenuation, by contrast, does not admit universal state recovery by a positive trace-preserving map on the path alone. This separates finite carrier recurrence, conditional decoherence, and actual loss of access to information.

## 1. Controlled marker operation

Let q,r in Q=2I be chosen unit marker vertices and w=r qbar. Then wq=r. The conditional transport

$$
U=|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes L_w
$$

is orthogonal on the path-plus-marker coefficient space and unitary on its complexification. Here L_w is the existing native left quaternion multiplication. This is an explicitly defined controlled operation: its availability as a chronological carrier seam or as physical coherent hardware is not established. The path space has two independent labels, and the marker space is a distinct quaternion readout, not the same four-label sector counted twice as independent data.

Starting from (a|0>+b|1>)⊗q, U produces a|0>q+b|1>r, preserving the total norm. If the marker is ignored, the path's reduced density matrix has its diagonal entries unchanged and its off-diagonal entries multiplied by gamma=q·r. This follows by tracing the marker factor; gamma is real here. The same formula applies with paired marker (q,sigma(q)) and gamma_pair if L_w and L_sigma(w) act on their corresponding components.

## 2. Fresh record accumulation

Suppose n distinct marker factors are initialized separately at q and coupled once each using the same controlled transport. Their conditional marker vectors are q^(tensor n) and r^(tensor n). Consequently the off-diagonal multiplier becomes gamma^n, by the tensor inner-product identity.

For a balanced pure input the reduced eigenvalues are (1±|gamma|^n)/2. Its purity is (1+gamma^(2n))/2, and the visibility is |gamma|^n. The entropy in bits is the binary entropy of (1+|gamma|^n)/2. For 0≤|gamma|<1 the reduced state tends to the maximally mixed path state; if |gamma|=1 there is no attenuation of visibility, though a negative overlap reverses the sign at odd n.

This is an independent-record assumption and requires a growing product environment. It is not a prediction that a single 120-vertex carrier contains all those independent factors or that native clock evolution inherently generates irreversible damping. The golden visibility alphabets of preprint 034 give exact attenuation bases without fitting a decay coefficient.

## 3. Same-record reuse

**Theorem 1.** If the same marker is reused under U n times, the two conditional vectors are q and w^n q, and

$$
\gamma_n=q\cdot(w^n q)=\operatorname{Re}(w^n).
$$

Proof. Conditional powers preserve the path label, so the controlled branch is L_w^n. The dot product is Re(qbar w^n q), equal to Re(w^n) by unit-quaternion conjugation. QED.

The group order distribution is

| Relative element order | Number of elements |
|---|---:|
| 1 | 1 |
| 2 | 1 |
| 3 | 20 |
| 4 | 30 |
| 5 | 24 |
| 6 | 20 |
| 10 | 24 |

Each relative element corresponds to exactly 120 ordered pairs (q,wq). The order census is directly reconstructed by exact powering in the companion program. In particular w^m=1 for its order m≤10, so the joint state and visibility return exactly after m repeated couplings. Visibility alone may return earlier, e.g. w^j=-1, but the signed relative phase must be retained until full return.

For the original order-five generator g=(-phi,0,1,phi-1)/2, the signed overlap sequence over one period, starting at n=0, is

$$
1,\ -\phi/2,\ (\phi-1)/2,\ (\phi-1)/2,\ -\phi/2,\ 1.
$$

The fresh-record overlap at n=5 for that same initial marker is (-phi/2)^5, not one. If the marker is read in the paired native/conjugate metric, the same-record overlap is half the golden trace of Re(w^n), with the same guaranteed full recurrence.

Thus the same native coupling can lead to very different reduced observations depending on the record topology. Counting repeated contacts is insufficient to infer an exponential decoherence law. A fixed finite marker is not a supply of fresh independent record factors.

A common unit orthogonal transport of both marker branches leaves their overlap unchanged. In particular ordinary synchronized native clock transport cannot by itself produce attenuation or revival of the overlap; the relative controlled action in this theorem is a different operation.

## 4. Forward coherent recovery and inaccessible records

**Theorem 2.** If the full coherent joint record is retained, an arbitrary input path state is exactly restored by m-1 additional applications of the same conditional word after one marking, where m is the order of w. This uses only nonnegative forward powers.

Proof. U^m is identity because L_w^m=I. Consequently U^(m-1)U restores the initial tensor product, including the relative phase and the marker. No inversion of physical time is needed in the algebra. QED.

The recovery word is an operation-count statement. It does not establish actual contact duration or require that a geometrically repeated visit is automatically eligible for another controlled action.

**Theorem 3.** If |gamma|<1, no positive trace-preserving linear map on the reduced path alone recovers all possible input path density matrices from the single-marking attenuation channel.

Proof. If gamma=0, two distinct input states |+><+| and |-><-| have identical reduced output, so no inverse exists. If 0<|gamma|<1 the attenuation channel is an invertible linear transformation on the Hermitian matrix space; any linear recovery valid for every density matrix must equal its unique inverse on that space, since density matrices span it over the reals. The inverse maps the valid |+><+| density matrix to the matrix with diagonals 1/2 and off-diagonals 1/(2gamma). Its eigenvalues are (1±1/|gamma|)/2, one negative. The inverse is not positive. QED.

Hence retaining the complete coherent record is materially different from retaining only the attenuated path state. Conditional erasure (preprint 034) requires access to the marker and its outcome. These results are compatible with the author's observation-collapse distinction: what becomes inaccessible under an incomplete read need not have been destroyed by the joint invertible evolution. They do not prove that all physical measurements are recoverable or that collapse is never physical.

## 5. Fresh verification and research boundary

The [exact checker](Quantum_Verification/verify_034_035.js) generates all 120 relative elements, reconstructs their orders, and tests all 14,400 controlled marker preparations wq=r. It compares the actual same-marker dot product at every power from zero through the element's order with the real-part formula; 93,960 exact power/overlap checks passed in the fresh 16 December 2026 execution. All 14,400 full returns were verified. No floating-point decay simulation or assumed physical rate is used.

The next implementation milestone is to establish coherent conditional control at an actual eligible native contact, distinguish a newly allocated record from a reused carrier, and retain signed lineage across read and recombination. The finite recurrence theorem alone provides neither an environment model nor a physical collapse-selection rule.

Related: [001 — observation and signed interference](001_Wave_Particle_Duality_and_Observational_Collapse.md), [024 — native phase channels](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [032 — scalar lineage](032_Division_Free_Projective_Quantum_Control.md), [034 — geometric record overlap](034_Native_Geometric_Record_Overlap_and_Quantum_Erasure.md).
