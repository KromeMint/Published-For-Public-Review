# IAM-AI-002 — Exact moving-frame rolling context on the 600-cell

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 | Preprint for public review.** AI-assisted; not peer reviewed. Exact theorems and previously executed event-simulation results. This paper is self-contained and defines the rolling context required for later IAM AI learning mechanisms.

## Abstract

A single accumulated quaternion does not retain the order of an arbitrary input history. We construct a rolling context from nested chronological group products, carried by independently advancing local phases. The entire ordered window is recoverable by adjacent native comparative products, without commutation or an external indexed history of input letters. We prove exact reconstruction, causal schedule confluence and moving-frame read/write consistency. A previously executed eight-stage simulation reported 40,960 stage-event checks and 3,600 forward phase comparisons, with inverse checks. The representation is lossless for its bounded window but does not by itself confer a storage-density or language-model advantage.

## 1. Algebra and carrier

Let φ=(1+√5)/2, with φ²=φ+1. Represent a golden integer a+bφ as (a,b), with componentwise addition and multiplication (a,b)(c,d)=(ac+bd,ad+bc+bd). A quaternion is represented by four such pairs divided by two; Hamilton multiplication of numerator quaternions followed by division of every numerator component by two implements exact multiplication of represented values.

The carrier G=2I is the binary icosahedral group of 120 unit quaternions: eight signed coordinate units, sixteen points (±1,±1,±1,±1)/2 and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2. We take the established group property as a premise. For unit q, q⁻¹ is its quaternion conjugate. All products and inverses in this paper are exact. Let E be the twelve vertices whose real quaternion component is φ/2; these are the shortest edge steps from the identity on the carrier. The verification stream uses this alphabet, including inverse excursions. The algebraic theorems below actually hold for any group and any chosen input subset.

Choose a,b in G with respective orders five and six, and let C(q)=aqb. The inverse is C⁻¹(q)=a⁻¹qb⁻¹. For any integer p, C^p(q)=a^p q b^p. In the real quaternions −1 is the unique element of order two (x²=1 implies x=±1), so b³=−1. Thus C^15(q)=−q, C^30(q)=q. If C^p(q)=q then q⁻¹a^pq=b⁻ᵖ has order dividing both five and six, forcing both powers to be the identity. Each q has period 30. The phase is therefore an element of Z/30 for this fixed tick. This transport is a bijection, not in general a group homomorphism.

## 2. Theorem 1 — exact chronological suffix recurrence

Let g₁,g₂,... be an input stream in G and fix a context depth k≥1. Define S₀(n)=1 for n≥0, S_j(0)=1 for j≥1, and

$$S_j(n)=S_{j-1}(n-1)g_n,\qquad 1\le j\le k.$$

Then S_j(n) is the chronological product g_max(1,n−j+1) ··· g_n.

**Proof.** The empty prefix is the identity. For n≥1 the induction hypothesis makes S_{j−1}(n−1) precisely the chronological product from max(1,n−j+1) through n−1, with the empty product understood when j=1. Multiplication on the right by g_n completes the claimed suffix. This proves the identity for all n and j without assuming commutativity. ∎

## 3. Theorem 2 — native comparative recovery and information content

At a matched logical cut n, define the adjacent comparative

$$D_j(n)=S_j(n)S_{j-1}(n)^{-1}.$$

For j≤n, D_j(n)=g_(n−j+1); for j>n, D_j(n)=1.

**Proof.** When j≤n the suffix S_j(n) is the oldest letter g_(n−j+1) followed by S_{j−1}(n). Right cancellation proves the first statement. When j>n both suffixes contain the same complete input prefix, so the comparative is the identity. ∎

For full windows (n≥k), the map from the ordered k-letter window to (S₁,...,S_k) is injective: the comparatives recover every letter. It has an inverse on its image, constructed by suffix products. Hence this representation is exactly equivalent in information to the last k letters, not a compression theorem. A single terminal suffix is generally insufficient: there are at most 120 possible group products regardless of k, versus 12^k possible windows on a freely selectable 12-letter alphabet. For k≥2, 12^k>120.

Before fill, an explicit valid-length or causal version is required to distinguish padding from genuine identity inputs if the alphabet includes identity. This matters for generalized use even though the twelve-edge alphabet excludes identity.

## 4. Theorem 3 — asynchronous moving-frame state consistency

Assign each stage j a local phase p_j that advances with its local tick. Store

$$X_j=C^{p_j}(S_j).$$

For any d elapsed phase steps, idle evolution is X_j→C^d(X_j), and the new phase is p_j+d. A matched-phase read returns C^(−p_j)(X_j), while a write of S replaces X_j with C^p_j(S).

**Proof.** Since powers of a bijection compose by addition, C^d(C^p(S))=C^(p+d)(S). Decoding gives C^(−p−d)(C^(p+d)(S))=S. Writing followed by a matched-phase read returns S by the same identity. The proof allows each local phase to differ. ∎

One must decode before the comparative, or derive a correct phase-aware operator. In general C^p(xy) is not C^p(x)C^p(y); blindly multiplying differently phased physical states is not the proposed algorithm. For example, with x=y=1, C(1)=ab while C(1)C(1)=(ab)², unequal because ab≠1 for the selected orders. Thus moving-frame consistency does not justify arbitrary unaligned reads.

## 5. Theorem 4 — causal pipeline confluence

Stage j processes versions n in increasing order. For version n it receives a packet containing n, g_n, the predecessor's old suffix S_{j−1}(n−1), and the predecessor's new suffix S_{j−1}(n). Stage 1 uses identities for both predecessor states. Each stage reads its own old suffix, computes the new suffix by Theorem 1, performs its comparative using the supplied new predecessor suffix, writes the new suffix in its current local phase, and sends its old and new suffixes with the version and input to stage j+1.

**Proof.** Induct lexicographically on n and j. At stage j, the FIFO rule ensures its own old state is version n−1; the predecessor packet is version n, generated by the already completed predecessor event. Theorem 3 identifies the logical old state even if its physical phase has moved. Theorem 1 uniquely determines the new suffix from the supplied old predecessor state. Theorem 2 uniquely determines the comparative from the supplied new predecessor state. A correctly phased write preserves this logical value. The induction proves equality with the serial suffix oracle at every stage for any fair interleaving respecting these dependencies. ∎

Earlier stages need not wait for later ones to complete before advancing to the next version. The result does not assert that all physical cells at an arbitrary wall-time instant correspond to one logical cut. At most W unretired versions may be admitted with credit A−E<W, where E counts completed last-stage outputs. Each unretired token has exactly one active or queued stage record (assuming atomic stage handoff); thus the modeled transport needs at most W such records, in addition to the k state cells, versions, phases and event scheduler. No external indexed context history is required for this recurrence. Neither the metadata nor the transport buffers are free.

## 6. Previously executed verification

The v0.3 research record dated 15 December 2026 reports exact checks against direct suffix products on a deterministic 512-input sequence. It reports 120 vertices × 30 phases = 3,600 forward moving-frame comparisons with inverse checks, and all-vertex 15-step folds and 30-step returns. Three service profiles at three credit windows, plus one reversed tie-order run, supplied 10 × 512 × 8 = 40,960 stage events checked against the oracle for old state, new suffix, oldest letter and frame readback. All assertions reportedly passed. These are repeated exact checks, not independent statistical trials.

| Virtual service profile | W=1 | W=4 | W=16 | W=1 / W=16 |
|---|---:|---:|---:|---:|
| Varying 1–5 | 12797 | 3293 | 1572 | 8.14 |
| Alternating 1/6 | 14848 | 3720 | 1815 | 8.18 |
| Fixed stage 1–3 | 8192 | 2057 | 1549 | 5.29 |

The reversed-tie alternating W=16 run also took 1815 virtual units. Each W=16 run emitted 496 outputs before the last admission, counting event ordering, and reached peak outstanding 16. Backpressure remained present. These numbers are prior recorded simulated service times, not measured physical clock periods. The phase evolution uses illustrative activation offsets and local periods; encode/decode, event scheduling and packet overhead are not fully charged. The model is pipelined versus deliberately serialized execution, not benchmarked against an optimized conventional context buffer.

## 7. Capacity and accounting

For the tested eight-letter, twelve-symbol context, there are 12^8 possibilities and log₂(12^8)≈28.68 bits of uniform entropy. Eight arbitrary 120-state cells can distinguish at most 120^8 alternatives, corresponding to approximately 55.26 bits of state-space capacity; this upper bound includes states outside the suffix-code image. A straightforward ordinary shift buffer needs 8×4=32 bits to store the eight letters. In a direct separately encoded 120-state representation the eight cells would require 56 bits before phase and transport metadata. The current exact Python quaternion representation is larger still. No density advantage follows. A future native memory implementation must separately demonstrate actual physical state independence, allocation, read/write access, phase accounting and costs.

There is no learned weight adaptation or natural language inference in this paper. The result establishes a well-defined context interface for subsequent learning, not evidence that a transformer has been replaced.

## 8. Reproduction and provenance

From the AI directory, execute:

```sh
python3 verification/iam_stream_context_v03.py
```

The standard-library script [iam_stream_context_v03.py](verification/iam_stream_context_v03.py) imports [iam_stream_v01.py](verification/iam_stream_v01.py). Both are included in this public repository. Source: [rolling-context proof and results at revision 0dbcbe9](https://github.com/KromeMint/icosian-lattice-computer/blob/0dbcbe91e1ad6e5cb17b2266123a45ea6a426960/research/streaming_substrate/V03_CONTEXT_RESULTS.md). Original source blob for the context executable: 2990847c89272c4e754faad83848f310331e8af3. The public copy is preserved from that revision. The results in Section 6 are transcribed from the previous execution report; the publication step did not independently rerun the executable.

## 9. Conclusion

An ordered rolling context may be represented by exact comparative relationships on a moving group carrier. Its logical sequence is preserved through asynchronous phase evolution provided the causal cuts and phase decodes are respected. This is the interface from continuous geometric transport to contextual AI operators. The underlying group identities are general mathematics; the particular exact 600-cell implementation and test record are the subject of this preprint. No claim of historical priority for suffix products or pipelined context is asserted.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.