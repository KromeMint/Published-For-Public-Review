# IAM-AI-009 — Continuous AI architecture: causal interfaces, recursive adaptation and resident lifecycle

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted; not peer reviewed. Exact interface theorems, original scoped integration evidence, and a new executed mathematical integration reference. This is not a completed physical continuous AI machine or language model.

**17 December 2026 — predictive-scope addendum:** [AI-009A](009A_Ordered_Transport_Residual_Reaudit.md) independently reruns the 0/180 vertex-selector result and demonstrates that it is not a test of the full holonomic learner. On the identical stream and causal lifecycle, an exact ordered transport-residual learner within a supplied operator family gives 172/180 correct, including 170/170 after unique identification. The original negative result and all original source remain preserved.

> **Publication scope note (17 December 2026):** This is a supporting mathematical reference developed during preparation of the public series. It is not the recovered original IAM holonomic learning law, its native recursive weight representation, or a benchmark of that law. For the existing original carrier-derived String relationships and native state/closure evidence, see [AI-010 v2.0](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md). The experiments and proofs below are retained without promoting their chosen topology or update rule to an original architectural requirement.

## Abstract

The IAM AI research comprises geometric carrier evolution, rolling context, versioned feedback, local weight adaptation, operator identification, bounded recursive weights and resident model lifecycle. We specify an architecture joining these mechanisms at matched logical cuts without treating separate experiments as one hardware implementation. We prove ordered context recovery, bounded transport, composition of deterministic versioned adaptation with generation-tagged model lifecycle, and a conditional phase-consistency theorem. A new exact host reference combines three moving suffix stages, depth-three recursive weights, two model slots, delayed feedback and generation reuse. Across five execution schedules, 2,700 contextual feature checks, 720 cross-schedule output comparisons and 34,560 cross-schedule logical leaf-state comparisons passed. Four stale-generation feedback records were rejected in every run. Predictive accuracy was zero on the chosen synthetic stream; the result qualifies interface consistency, not learning quality. Existing silicon, M2 resident software and streaming simulations are separately scoped. Their costs cannot be combined into a measured AI performance claim.

## 1. Native algebra and carrier frame

Let φ=(1+√5)/2, ψ=1−φ. A golden integer A+Bφ has exact pair representation (A,B), with componentwise addition and multiplication

$$(A,B)(D,E)=(AD+BE,AE+BD+BE).$$

Both embeddings obey t²=t+1. Hamilton quaternions use i²=j²=k²=ijk=−1, ij=k, jk=i, ki=j and reverse products negated. The carrier G is the established binary icosahedral group 2I: eight signed coordinate units, sixteen points (±1,±1,±1,±1)/2 and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2 with independent signs. The 120 quaternions are unit vertices of the regular 600-cell. The group property is a premise; the new reference uses the same exact enumeration as the earlier mathematical reference.

Choose a,b∈G of orders five and six. The tick C(q)=aqb satisfies C^p(q)=a^pqb^p for integer p, C^15(q)=−q and C^30(q)=q, since a^5=1 and b³=−1 (the unique order-two real unit quaternion). It is a real-linear norm-preserving bijection. By polarization, common-phase inner products are unchanged. The inverse logical read of an encoded value Q=C^p(q) is C^(−p)(Q)=q. This mathematical transport law does not itself prove physical memory placement, independently writable recursive fields or a particular native contact schedule.

The center of G is {±1}: a quaternion commuting with i and j must have zero imaginary part. Thus the two-sided operator family T_(u,v)(x)=uxv has 120²/2=7,200 distinct maps, since equality for all x forces the factor pairs to differ only by simultaneous sign. Composition is T_(c,d)∘T_(u,v)=T_(cu,vd). In a common carrier frame the operator factors become a^pu a^(−p) and b^(−p)v b^p. Substitution verifies that the resulting map on C^p(x) yields C^p(T_(u,v)(x)). Operator learning can use this interface, but the new integrated test below does not perform operator identification.

## 2. Architecture and evidence boundaries

The logical dataflow is:

    Ordered input
      → bounded admission
      → rolling suffix comparatives
      → contextual feature packet
      → model handle and adaptive readout
      → ordered emitted output
      → delayed versioned feedback
      → generation validation and local correction

A lifecycle coordinator can allocate, inherit, release and reuse a bounded model slot at specified logical cuts. A resident realization would place model values and metadata into qualified co-moving registrations. A separate implementation of the communication, allocation and instruction-control seams is needed; no assumption of free access or instantaneous global ticking is made.

| Interface | Minimum logical fields | Invariant |
|---|---|---|
| Admission / transport | input version, letter, predecessor suffixes | Ordered FIFO; bounded outstanding items |
| Context output | version, ordered recovered features | Exact matched-version comparative |
| Moving value | logical value encoding, phase or equivalent valid frame | Decode or align to recover exact value |
| Prediction | version, slot and generation, output | Deterministic model selection at specified cut |
| Feedback | prediction version, handle, retained context, label, due version | Apply in version order, reject stale generation |
| Lifecycle | slot occupancy, generation, copy/release policy | Disjoint ownership; no generation reuse while old records matter |

Fields describe a logical contract, not a wire layout. Independent clocks may advance at different rates; comparisons occur only at matching versions and compatible frames. The new reference uses host queues and per-leaf phase metadata, not physical carrier registers.

## 3. Theorem 1 — ordered contextual recovery

For input g_n∈G with n≥1, define S_0(n)=1, S_j(0)=1 and

$$S_j(n)=S_{j-1}(n-1)g_n.$$

Then S_j(n) is the chronological ordered product of the last min(j,n) letters.

**Proof.** The statement holds at n=0. The suffix at the preceding stage and prior version contains precisely the required preceding letters by induction; appending g_n completes the suffix. Right cancellation gives

$$x_j(n)=S_j(n)S_{j-1}(n)^{-1}$$

equal to the jth newest letter when n≥j, identity otherwise. At a processing event, stage j consumes the predecessor's old and new suffixes for the same version, retains its own new suffix and forwards its old and new suffixes. Reliable FIFO order ensures that each stage has completed the preceding version. Induction on version and stage proves that the same x_j(n) is recovered on every completed schedule. Phase decoding preserves each logical suffix by Section 1. ∎

No commutative reordering or simultaneous global observation is needed. The reference materializes suffix packets and checks the recovered letters against a host input array solely for verification.

## 4. Theorem 2 — bounded admission and causal progress in the reference

Let A and E denote numbers of admitted and emitted inputs, respectively. Let Q_j denote the number of items in each of K FIFO queues, with no separate in-flight item because the new reference executes one event atomically. Admit only if A−E<W, for positive integer window W.

**Proof.** Initially all counts are zero. Admission increments A and inserts one item. A nonfinal stage moves exactly one item between queues. A final stage removes one item and increments E. Therefore

$$A-E=\sum_{j=1}^K Q_j,\qquad 0\le A-E\le W$$

by induction. Every stage event advances an item one stage and never moves it backward. For a finite stream of N inputs, the total admission plus stage-event count is exactly N(K+1). Whenever unfinished, there is either an admissible input or a nonempty queue, since a full window implies a positive queue count. A scheduler choosing one eligible event per step thus terminates. ∎

This progress proof is for the atomic reference with immediately available due labels, not for arbitrary asynchronous hardware. A real transport may have in-flight service, blocked downstream ports, missing feedback or other resource dependencies; these require explicit credits and liveness qualifications. The historical asynchronous simulator separately models in-flight service delay.

## 5. Adaptive state contract

Two existing native weight mechanisms fit the common interface, without being asserted equivalent.

**Bounded additive weights.** Let M be the additive integer span of G. Store q∈M with both real-embedding norms at most ρ. For a coordinate (A+Bφ)/2, write U=A+Bφ,V=A+Bψ. The identities B=(U−V)/√5 and A=(φV−ψU)/√5 imply |B|≤4ρ/√5 and |A|≤2ρ. The two norm constraints are invariant under C because the exact unit norm identity survives golden conjugation. A paired update w_y+x,w_z−x can be accepted only when all proposed weights remain within the bound. Phase-aligned addition and scoring preserve the logical update. This is bounded closure, not a predictive guarantee.

**Recursively nested weights.** Define W_0=G and W_d=W_(d−1)^3. A nonleaf (g,l,r) consists of selector and payload weights of the same lower-depth type. For context x=(x₁,...,x_d), recursively evaluate the selector on the tail x'. Select l if its inner product with x₁ is nonnegative, r otherwise, then evaluate that payload on x'. At a leaf return its unit quaternion. Use exact golden comparisons: for A+Bφ, compare the sign of u+v√5 with u=2A+B,v=B, using the integer squared-magnitude comparison when signs oppose.

For a supplied target y∈G, a mismatch correction first checks the alternative payload. If that payload already produces y, recursively correct the selector to +x₁ or −x₁ so the correct payload is selected. Otherwise recursively correct the selected payload. At depth zero replace the leaf with y; if already correct do nothing.

### Theorem 3 — nested correction closure and locality

For a finite-depth tree, evaluation and correction terminate, return or retain values in the stated type, and a single-context correction changes at most one logical leaf and makes that context emit y immediately afterward.

**Proof.** Induct on depth. A leaf read or replacement is exact. At a nonleaf both selector and chosen payload have strictly smaller depth. If the alternative already produces y, the recursively corrected selector returns ±x₁, giving comparison ±1 and redirecting to the unchanged alternative. Otherwise the unchanged selector chooses the recursively corrected payload. Only the recursively selected subtree changes and the induction hypothesis bounds writes by one leaf. ∎

Independent phase encodings do not affect the logical branch or update because each read is decoded exactly; a changed logical leaf y is encoded in its current phase. The new reference uses this recursive mechanism, not the additive learner or the operator-identity learner. A one-leaf logical correction is not a bound on all transport, arithmetic or physical writes. Other contexts may be affected. For example at depth one, selector and both payloads initially +1 cause contexts 1 and i to select l; correcting context 1 to −1 changes the other context's result too.

A tree has 3^d leaves, (3^d−1)/2 internal nodes, and exactly 2^d leaf reads for uncached evaluation. The direct correction algorithm including the initial evaluation reads at most 2^(d+2)−3 leaves by the recurrence R_d≤2^(d+1)+R_(d−1), R_0≤1. These counts omit phase movement and other service overhead. A hierarchy formed only by phase-aligned addition would collapse to one effective sum; this selector construction is conditional and is not equivalent to such an additive hierarchy.

## 6. Theorem 4 — generation-safe delayed feedback

A model slot contains a logical tree and a generation g. A handle h=(slot,g) is valid only when the slot is occupied by that generation. Birth selects a free slot, copies the parent's logical state or installs an initial tree and advances a monotone generation counter. Release invalidates the slot. Assume no generation wrap or reuse while relevant handles may persist.

Assign each prediction a version n and record its handle, context, label and due version n+ℓ for fixed ℓ≥1. Before prediction n, retire all records due at or before n in increasing prediction order. For each record, validate the saved handle. If invalid, count a stale rejection and do not change any current model. Otherwise re-evaluate and correct the retained context against the current logical state of that model. This is a specified feedback policy, not an unavoidable IAM law.

**Proof.** A released handle fails validation while the slot is empty. After reuse the new generation differs, so the old record still fails validation even at the same slot address. Thus delayed feedback for a retired model cannot mutate its replacement under this contract. Copying an independent logical tree does not share mutable leaves, so later writes to the selected tree preserve another slot's state. At prediction n, all records through n−ℓ have retired; at most ℓ records remain after inserting the new one. ∎

The proof assumes disjoint mutable state, successful serial operations and exact generation comparison. The test uses deep copies of host objects and a two-slot pool; it does not establish physical independent recursive registrations. A missing due label in an actual system must stall or invoke a separately defined policy. In the reference the synthetic label is computed from the recovered context and held until its due version; it is not consumed early by the learner.

## 7. Theorem 5 — composition at matched logical cuts

Fix the input stream, initial logical model state, lifecycle events specified by output version, deterministic model choice and ordered delayed-feedback policy. Consider completed executions satisfying Theorems 1–4 and the phase read/write contract. Then all emitted predictions and corresponding logical model states agree at each matched output cut, irrespective of eligible FIFO scheduling and local phase choices.

**Proof.** At the first output, contextual recovery yields the same features. The initial lifecycle and model selection are fixed. Exact logical evaluation gives the same result. Assume equality through the preceding output cut, including pending logical records, slot generations and model state. At the next cut the due feedback set and order are determined by versions. Generation validity agrees because lifecycle histories agree. For valid records, deterministic recursive correction preserves equality, and invalid records are rejected in both runs. The prescribed lifecycle operations then perform the same logical copies, invalidations or allocations. The new context is identical by Theorem 1, so selection and evaluation agree. The pending record and resulting state also agree. Induction proves the claim. A deterministic terminal drain in increasing due order preserves equality by the same update argument. ∎

The proof is conditional on the specified ordering: feedback retirement precedes the lifecycle event, which precedes scoring. Different orderings at the same cut can legitimately change results. This is not commutation of arbitrary dependent events. Wall-time feedback provides a historical counterexample because varying input service timing changes the number of predictions before an update.

## 8. Newly executed integration reference

The publication-stage JavaScript reference uses exact golden numerator pairs and Hamilton products on the full 120-vertex alphabet. It combines three suffix stages, a depth-three recursive weight, a fixed eight-version feedback delay and two host model slots. It generates 180 seeded input vertices. Each emitted target is the product of the newest and third-newest recovered letters, including identity-padded warmup. The learner receives no target until feedback is due. The root starts with constant identity payload; at zero-based output index 40 a child copies the root; at index 80 the child is released and its slot reused for another copy of the root with a new generation. From index 40 onward odd-indexed outputs select the current child and even-indexed outputs select the root. Lifecycle events and routing are prescribed by the experiment, not learned or autonomous. The reference retires due records before each event and drains all remaining records at the end.

The stationary serialized schedule is compared against four modeled moving-frame schedules with different admission windows and event ordering. At each event the moving variant materializes the phase evolution of all occupied tree leaves and all suffix cells, then processes one eligible admission or stage event. All comparisons are exact. The code checks the admission invariant, pending limit, recovered contextual features, correction outputs, stale-generation rejection, full output sequence and decoded model states at every output. Final states after drain also agree.

| Window | Schedule | Moving | Peak outstanding | Context checks | Logical correction writes | Stale records | Phase applications | Correct predictions /180 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | first eligible | no | 1 | 540 | 176 | 4 | 0 | 0 |
| 8 | first eligible | yes | 8 | 540 | 176 | 4 | 36,045 | 0 |
| 8 | last eligible | yes | 1 | 540 | 176 | 4 | 36,612 | 0 |
| 8 | seeded eligible | yes | 8 | 540 | 176 | 4 | 36,234 | 0 |
| 16 | seeded eligible | yes | 16 | 540 | 176 | 4 | 36,315 | 0 |

All runs execute exactly 720 admission/stage events, have peak eight pending records, create three models including the root, release one child and reject four old-generation feedback records. Each valid retired record changes one leaf and passes the immediate post-correction check. There are 2,700 context checks across the five runs; 720 cross-schedule output/handle comparisons against the stationary reference; and 34,560 corresponding logical leaf-state comparisons at output cuts. The latter is 4×[40×27+140×54]. Final state equality is checked separately. The five runs reuse the same 180 input positions and are not independent datasets.

**Adverse predictive result:** every profile predicts zero of the 180 targets correctly before feedback. The task is a synthetic group product and the small selector tree is not supplied a product feature; local correction alone does not learn that operation on this stream. We make no statistical inference from this single seed, no claim about language or generalization, and no comparison to an optimized learner. A known-rule direct product gives the target without training. The tested integration establishes exact interface consistency, not learning effectiveness. No throughput gain is asserted: the event count is identical by construction and all model computations and phase applications are performed serially on the host.

### Resource accounting for this reference

At depth three, each live model contains 27 quaternion leaves. Peak two models contain 54 leaves. With eight signed three-bit numerator coefficients per leaf, the hypothetical packed coefficient payload is 1,296 bits =162 bytes; five phase bits per leaf would add 270 bits if materialized. Three suffix cells add three quaternion payloads and phase metadata. A depth-three output evaluation visits eight leaves, and the correction bound is 29 leaf reads in the direct uncached mathematical algorithm. The code also performs post-correction checks, full-tree phase materialization, snapshots, host cloning and assertions, which are not included in that bound.

At most 16 transport packets and eight pending feedback contexts are present in the tested configurations. Each packet stores a letter, two suffixes and up to three contextual features, plus version; a pending record stores a three-vertex context, target, handle and due version. These are logical counts, not measured host allocations. Full-tree movement and validation are materialized and may dominate costs. No physical capacity, compression, energy or memory bandwidth claim follows.

## 9. Historical integrated evidence, with separate scopes

The 15 December v0.7 streaming simulator integrates moving FIFO suffix context and centralized geometric online learning. Across ten runs of 1,003 input letters and 1,000 eligible predictions, it records 40,120 exact feature checks. Five version-based schedules agree on every prediction, final drained logical weight and update count at each prediction. Four parallel wall-time schedules agree with their own serialized reference on only 865–880 of 1,000 predictions; final weights differ. The version learner achieves 847/1000 versus 883/1000 for the categorical control. Virtual elapsed 13,038 versus 3,025 for two profile-0 windows gives a modeled ratio 4.31 against deliberate serialization of the same model. Scoring, update, explicit feedback transport and final drain costs are not charged by that timing. This is not a hardware speedup. The v0.8 simulator separately distributes local scoring and adaptation, as documented in AI-004.

The separate M2 software checkpoint integrates registered rational-golden arithmetic and contact evolution. Its recorded cubic-trajectory acceptance uses 144 resident additions, 500 exact comparisons and an exact PRIME ledger solve, ending with zero nonidentity packed bytes after explicit clear. Its counted 663,694,266,240 logical port updates are not physical operations. The resident model lifecycle tests described in AI-007 demonstrate fixed toy classifier inheritance, adaptation and a four-slot recovery case on that software interface. They do not run the streaming or recursive learner. The frozen M2 archive hash is a767f9f611a9e005649edc701f15b4aaf6bf391c05ef74a36025dd10db6c327c; the full private backend is not included in this public release.

The separate KV260 co-resident hardware record reports arithmetic/permutation agreement on 1,024/1,024 cross-checks, signed fifteen-tick closure on all 120 nodes, group-word execution and register-ISA factorial(5)=120. Post-implementation utilization was 20/1,248 DSPs, 14.2% LUT and 4.5% BRAM, with WNS +2.522 ns at the delivered 29.6 MHz debug capture clock. These figures are for that arithmetic/permutation/CPU bitstream, not for AI inference, recursive weights, the new host integration or M2. Neither this paper nor its public reference independently reruns the hardware capture.

| Evidence layer | Integrated in that layer | Not established |
|---|---|---|
| KV260 arithmetic/permutation hardware | Exact tick, permutation and two CPU engines | AI learning or recursive model hardware |
| Frozen M2 software | Co-moving registered arithmetic, serial application execution, bounded toy model lifecycle | Streaming nested-weight transport and asynchronous model compute |
| v0.7/v0.8 streaming simulation | Ordered contextual transport and delayed geometric learning | Resident backend integration or measured silicon performance |
| New AI-009 host reference | FIFO context, recursive weight correction, versioned feedback, slot generation reuse | Native allocation, autonomous physical execution, predictive success |

The rows cannot be multiplied together to obtain an end-to-end speed, memory-density or power estimate.

## 10. Reproduction and next acceptance criteria

Run the new independent reference with Node.js, without external packages:

```sh
node verification/verify_009_integrated_reference.js
```

[New source](verification/verify_009_integrated_reference.js) and [executed JSON result](verification/verify_009_integrated_reference_results.json). The reference was actually executed for this publication. It builds on the publication-stage AI-008 selector construction; it is not a recovered historical nested-weight implementation.

Historical source and scoped reproductions: [v0.7 simulator](verification/iam_stream_integrated_v07.py), [v0.8 local learner](verification/iam_stream_local_v08.py), [AI-007 resident lifecycle](007_Resident_AI_and_Child_Model_Lifecycle.md), [AI-008 recursive weights](008_Recursive_Nested_Adaptive_Weights.md). Original private records: [v0.7 results](https://github.com/KromeMint/icosian-lattice-computer/blob/6a34aecedac34ae98574cb6d580edff9dd66d363/research/streaming_substrate/V07_INTEGRATED_RESULTS.md), [M2 checkpoint](https://github.com/KromeMint/icosian-lattice-computer/commit/b79c4c34acec1291584663063d81c707a9471b39), [co-resident hardware milestone](https://github.com/KromeMint/icosian-lattice-computer/commit/c599c9e58df5f145f4b57adfb7ff4e9c4d07eefd). Private links may not be accessible to public reviewers. Original historical runs were not independently rerun during this release.

Before an end-to-end physical AI claim, require a concrete implementation joining the logical frame interface to qualified resident registrations; bounded transport and feedback with missing-label and failure policy; atomic generation-tagged ownership under the actual scheduler; actual coefficient and intermediate-width audits; learnable held-out tasks and matched controls; and measured latency, throughput, memory and energy on the same implementation. A center-origin native schedule must be derived or validated rather than equated with the reference's modeled event count.

## 11. Conclusion

The architecture joins independently specified native mathematical interfaces at matched logical versions. The new host reference demonstrates exact composition of context recovery, recursive weight correction and bounded model reuse with delayed feedback. It also exposes the distinction between structural correctness and predictive capability. The result is a verified mathematical integration seam, not the completed physical architecture. The next publication compares learning and solve benchmarks at common targets with explicit costs and negative controls.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
