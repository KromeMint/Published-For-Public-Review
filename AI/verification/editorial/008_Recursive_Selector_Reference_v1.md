# IAM-AI-008 — Recursive nested adaptive weights and contextual geometric selection

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted, not peer reviewed. A new, explicitly scoped mathematical construction and executable reference, with historical research context. The original earlier nested-weight implementation has not been located in the accessible development records. This construction is not represented as a recovery of that implementation or as physical IAM integration.

> **Publication scope note (17 December 2026):** This is a supporting mathematical reference developed during preparation of the public series. It is not the recovered original IAM holonomic learning law, its native recursive weight representation, or a benchmark of that law. For the existing original carrier-derived String relationships and native state/closure evidence, see [AI-010 v2.0](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md). The experiments and proofs below are retained without promoting their chosen topology or update rule to an original architectural requirement.

## Abstract

A recursively nested weight is defined here as an adaptive geometric value whose evaluation is controlled by another adaptive weight of the same recursive type. This differs from stacking network layers, summing weight banks or copying a child model. We formulate a finite-depth ternary structure of recursively evaluated selector and payload weights on the binary icosahedral carrier. Exact golden comparison chooses an active payload; corrective feedback can adapt the selector itself through its own internal weights. We prove closure, phase equivariance, termination, a one-leaf correction bound for a single context, and a concrete nonadditive interaction witness. We give explicit exponential storage and evaluation bounds, a counterexample to preservation of previously corrected contexts, and a versioned-feedback specification. A new independent exact reference executed at depths one through five verifies 14,400 group products, 600 phase inversions, 1,000 paired prediction/correction contexts and 72,600 corresponding logical leaf-state comparisons. This is a foundational recursive-weight construction, not evidence of generalization, sublinear convergence, physical memory gain or a recovered historical implementation.

## 1. Research lineage and scope

The author explicitly requested weights inside nested weights, rather than ordinary multilayer networks, as part of the public AI series. Prior IAM work establishes related ingredients: exact golden weight recovery and solve scaling (13 December 2026 milestone); phase-aligned adaptation, bounded orientation updates and complementary weight banks (15 December streaming research); resident child-model inheritance and resource lifecycle. Earlier work also addresses recursively structured memory, which is distinct from recursive weight evaluation.

The 15 December v0.16 complementary-bank result proves that two independently moving weights combined by phase-aligned addition are equivalent to their effective sum. Induction extends this result to any finite hierarchy of sums. The v0.17 experiment differentiates feedback histories and conditional activation: on 4,608 recurring-rule stimulus positions, one wider weight bank obtained 1,841 correct predictions, fast/slow banks 1,162, and binary-cue gated banks 1,527. In the first 32 positions of returning blocks, the counts were respectively 36, 72 and 144 out of 384. The cue explicitly identified the current rule, unlike the other controls; total accuracy was lower for the split banks despite better early return performance. This is related contextual selection, not recursive weight-within-weight learning.

The accessible commit and code searches and prior-conversation retrieval did not locate the original detailed recursive nested-weight definition or a corresponding historical executable. Therefore the present construction is labeled publication-stage work, developed from already established native arithmetic and operator ingredients. It must not replace an earlier mechanism if recovered. The historical lineage remains open to supplementation; the explicit author-directed recursive requirement is not marked complete for physical integration.

## 2. Native carrier and exact comparison

Let φ=(1+√5)/2 and ψ=1−φ; both satisfy t²=t+1. Represent golden integers A+Bφ by pairs (A,B), using componentwise addition and multiplication

$$(A,B)(D,E)=(AD+BE,AE+BD+BE).$$

Hamilton quaternions obey i²=j²=k²=ijk=−1, ij=k, jk=i, ki=j, with reversed products negated. Let G=2I be the established binary icosahedral group of 120 unit quaternions: eight signed coordinate units, sixteen points (±1,±1,±1,±1)/2, and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2 with independent signs. The verifier constructs this set explicitly and checks closure for every ordered pair. Quaternion coordinates are stored as integer golden numerator pairs divided by two.

Let a,b∈G have orders five and six, respectively, and define C(q)=aqb. By associativity and inversion C^p(q)=a^pqb^p for integral p. The unique nonidentity quaternion of order two is −1, since (q−1)(q+1)=0 in the quaternion division algebra implies q=±1. Thus b³=−1, C^15(q)=−q and C^30(q)=q. Left and right unit multiplication are real-linear isometries. By polarization their common-phase inner products satisfy

$$\langle C^p(x),C^p(y)\rangle=\langle x,y\rangle.$$

The inner product is the sum of four coordinate products. Its numerator is a golden pair with common denominator four. For A+Bφ, put u=2A+B and v=B. Its sign is the sign of u+v√5; if u=0 use sign(v), if v=0 or signs agree use sign(u), and otherwise use sign(u) times sign(u²−5v²). Irrationality excludes nonzero exact cancellation in the latter case. This supplies the exact comparative used below, including ties.

Each leaf is a signed unit vertex, so every stored numerator coefficient has absolute value at most two. The same bound holds in every carrier phase because C permutes G. Also the two embedding norms are one: apply golden conjugation to the exact norm identity. There is no normalization or floating-point ranking in the construction.

## 3. Definition — a weight containing recursively adaptive weights

The depth-zero weight space is W₀=G. For d≥1 define

$$W_d=W_{d-1}\times W_{d-1}\times W_{d-1}.$$

An element W=(g,l,r) contains a **selector weight** g and two **payload weights** l,r, all of the same recursively defined lower-depth type. This is an ordered triple, not the sum of its children. The letters l and r denote the two payload choices, not physical carrier chirality.

Let a context be x=(x₁,...,x_d)∈G^d. The effective quaternion weight is recursively evaluated:

$$E_0(w;())=w.$$

For d≥1 put x'=(x₂,...,x_d), compute s=〈E_(d−1)(g;x'),x₁〉, and set

$$E_d(W;x)=\begin{cases}E_{d-1}(l;x')&s\ge0,\\E_{d-1}(r;x')&s<0.\end{cases}$$

The nonnegative tie is part of the definition. The selector is itself an evaluated recursive weight and can change its internal state through learning. A caller may consume the resulting quaternion as a feature, an operator factor or a score weight; those larger interfaces require separate qualification. This paper tests the emitted quaternion itself.

The full ternary topology is a design choice for this reference, not a claim that the IAM geometry forces branching factor three. It uses native unit quaternion values, signed comparatives and exact transport; the reference stores the topology in ordinary host objects. It does not claim an independently allocated geometric path for each node or use physical memory expansion as a premise.

## 4. Theorem 1 — closure and termination

For any finite depth d, W∈W_d and x∈G^d, evaluation terminates and E_d(W;x)∈G.

**Proof.** At depth zero the weight belongs to G by definition. At positive depth the selector evaluation terminates and returns a member of G by induction. The exact comparative selects one payload. That evaluation has strictly smaller depth and returns a member of G by induction. Both calls terminate and the returned value is a vertex. ∎

No additional ambient scalar or approximated normalization is required to return an admissible weight. This is recursive type closure; it does not imply closure of arbitrary real-valued network weights or infinite-depth recursion.

## 5. Theorem 2 — phase-consistent recursive evaluation

Assign each leaf i an independently chosen integer phase p_i and encode its logical value w_i by C^{p_i}(w_i). On phase advance Δ, replace the encoded value by C^Δ of that value and increment the phase. For a matched logical read, decode by C^{-p_i}. Then evaluation of the decoded tree is equal to evaluation of the stationary logical tree for every context.

**Proof.** The base leaf read recovers w_i exactly by composition of inverse tick powers. Induction at each internal node gives identical selector outputs, hence identical exact inner-product comparisons and branch choices. The selected payload evaluations are equal by the same induction. ∎

An equivalent aligned comparison can be made in any common phase p, since the inner product is preserved by C^p. The executable uses explicit inverse decoding, not a physically transported distributed gate. Cross-leaf phase metadata, context delivery and logical version matching remain necessary. Arbitrary simultaneously sampled moving values need not form a valid logical cut.

## 6. Definition and Theorem 3 — recursive internal adaptation

For a context x and desired vertex y∈G, define U_d(W;x,y) by the following deterministic feedback rule. If E_d(W;x)=y, perform no write. At depth zero replace the leaf by y. At positive depth let k be the currently selected payload and j the unselected payload. If E_(d−1)(j;x')=y, adapt the selector weight g recursively at context x' to target +x₁ when j=l and −x₁ when j=r. Otherwise adapt the selected payload k recursively at x' to target y. Leave every other subtree unchanged.

This is a counterfactual local selection rule: when the alternative payload already has the requested output, adapt the weight that selects it instead of overwriting the current payload. The alternative is evaluated as part of the update and its cost is counted in Section 9. No external correct branch label is supplied. The desired output y is supplied supervision; the algorithm does not infer goals or arbitrary tasks.

**Theorem.** U_d terminates, preserves W_d, changes at most one leaf and yields E_d(U_d(W;x,y);x)=y. If the original prediction differs from y, it changes exactly one logical leaf.

**Proof.** At depth zero a mismatched vertex is replaced by another vertex, so the assertion holds. If a positive-depth weight already yields y, no write is needed. Otherwise the selected payload is wrong. If the alternative yields y, the selector correction terminates by induction and makes its output +x₁ or −x₁ as required. Since ||x₁||²=1, its new comparative is +1 or −1, strictly selecting the alternative. Payloads are disjoint and unchanged. The selector target necessarily differs from the original selector output: the original branch was the other branch. The induction hypothesis therefore changes exactly one leaf in g. If the alternative is also wrong, recurse on the selected payload with target y; the selector remains unchanged and the chosen child returns y by induction. Exactly one leaf changes there. In both cases recursion decreases depth, preserves all types and produces the desired vertex. ∎

The theorem is a one-context corrective property, not a global learning convergence theorem. It demonstrates an internal adaptive selector which may itself contain adaptive selectors. The tree does not need to allocate additional nodes during this particular update.

### Phase-equivariant adaptation

For the moving representation of Section 5, write a changed logical leaf y as C^{p_i}(y) at its current phase. The entire correction is equivalent to the stationary correction: evaluate equal logical selector and payload values, choose the same recursive update path, and decode the changed leaf to y. All other logical leaves remain the same. Induction gives equality of corresponding logical leaf states and output decisions over any common ordered sequence of corrections and phase advances.

## 7. Theorem 4 — contextual interaction beyond additive readout

If a recursive hierarchy consists only of phase-aligned addition, it flattens to the sum of its leaves by associativity and linear phase transport. Its effective score is a single linear readout. The present recursive selector is not generally of that form.

For a depth-two example restrict x₁,x₂ to {+1,−1}. Construct the top selector g at depth one with selector leaf +1, left payload +1 and right payload −1. Thus E₁(g;x₂)=x₂. Make the top left payload constant +1 and top right payload constant −1. The resulting E₂ is +1 when the two input signs agree and −1 otherwise, since the top comparison is x₁x₂.

**Proof that independent additive scoring cannot represent these decisions.** Suppose a scalar score D(x₁,x₂)=f(x₁)+h(x₂)+k predicts positive at nonnegative scores and negative otherwise. Then D(+,+)+D(−,−)=D(+,−)+D(−,+). Correct signs on the diagonal require the left sum nonnegative, while the off-diagonal sum must be negative. Contradiction. ∎

This establishes a concrete nonadditive interaction, not a universal depth hierarchy or an advantage over conventional decision trees, multiplexers or conditional linear models. Such models can express the same witness. The contribution is the precise recursive weight type, exact carrier-valued update and corresponding phase representation.

### Negative control — local correction can interfere

At depth one initialize the selector and both payloads to +1. Contexts x=1 and x=i both select the left payload: the former has positive comparison, the latter has zero. Correct x=1 to target −1. Neither old payload equals −1, so the rule updates the selected payload. The other context x=i now also emits −1 instead of +1. Thus a single-leaf write does not imply isolation between arbitrary contexts. This explicit counterexample is included in the executable. No claim of catastrophic-forgetting elimination or retention of all trained examples follows.

## 8. Theorem 5 — causal version consistency

Number supplied prediction contexts by n. For fixed lag ℓ≥1, before prediction n apply all unprocessed feedback for i≤n−ℓ in increasing i, using its retained context x(i) and received target y(i). The rule U re-evaluates that context using the current logical weight state at feedback time; it does not blindly update based on the earlier emitted mistake. If a required label is not available, stall or define a different policy explicitly.

Given the same initial state, context/target sequence and exact ordered feedback policy, logical tree states and emitted outputs agree across all completed schedules respecting that order and the matched-frame contract.

**Proof.** At the first prediction the initial tree and context determine the output by Theorems 1 and 2. Assume equality through the previous matched cut. The due set, its order, and the retained context/target values are fixed; Theorem 3 and its phase-equivariant extension give identical logical updates, one at a time. The current evaluation then agrees. Induction completes the proof. ∎

At most ℓ feedback contexts remain after each prediction because all indices through n−ℓ are retired before emitting n. Each contains d vertices plus metadata/label information. This is a conditional bound, not physical feedback transport. The fresh executable tests immediate ordered correction and moving frames, not a delayed asynchronous event pipeline. The delayed protocol is specified and proved under the stated premises but has not been independently implemented here.

## 9. Theorem 6 — explicit recursive resource bounds

A complete depth-d tree has L_d=3^d leaves, and (3^d−1)/2 internal nodes. This follows from L₀=1, L_d=3L_(d−1), and the geometric sum for internal nodes. An ordinary evaluation visits exactly 2^d leaves (selector and one payload at each level), by the recurrence V₀=1,V_d=2V_(d−1).

A mismatch correction, including its preliminary evaluation, gate evaluation and unselected-payload check at each level, reads at most R_d≤2^(d+1)+R_(d−1) leaves, with R₀≤1. Therefore R_d≤2^(d+2)−3. This bound counts leaf reads in the direct recursive algorithm without caching; it excludes additional verification, frame updates, routing and integer operations. The single changed leaf is a write bound, not an overall time bound.

Each leaf can be represented by eight signed three-bit numerator coefficients, yielding hypothetical packed payload 24·3^d bits. A fixed alphabet code for 120 vertices could instead use seven bits per leaf but requires an encoding/decoding mechanism not implemented. A stored phase in {0,...,29} could use five bits per leaf, separate from the value payload. Tree topology, control, feedback, oracle and temporary data are excluded. Full materialized phase motion in the reference visits all 3^d leaves; no sublinear physical carrier update is established.

## 10. Executed publication-stage verification

The standalone JavaScript reference uses exact small integer golden pairs and Hamilton multiplication, independent of the historical Python implementations. It enumerates G, verifies all 14,400 pair products remain in G, finds factors of orders five and six, checks signed and full tick closure for all 120 vertices, and tests 600 phase inversions (120 vertices × five phases). Intermediate integers in these fixed-size operations are small and exactly representable in JavaScript Number; this is not a general unbounded arithmetic implementation.

At each depth one through five, the program initializes a tree with seeded pseudorandom vertices, copies it for a moving-phase run, and processes 200 pseudorandom contexts and desired vertices. Each event advances all moving leaves to deterministic independent modeled phases. It compares the prediction, correction counters and every corresponding decoded logical leaf, asserts that both post-correction outputs equal the supplied target, and asserts at most one leaf write. The simple deterministic generator uses a linear congruential sequence reduced modulo 120; no independence, uniformity or statistical generalization claim is made.

| Depth | Leaves | Contexts | Pre-correction mistakes | Logical leaf writes | Selector redirect steps | Leaf-state comparisons |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 200 | 200 | 200 | 0 | 600 |
| 2 | 9 | 200 | 200 | 200 | 1 | 1800 |
| 3 | 27 | 200 | 195 | 195 | 16 | 5400 |
| 4 | 81 | 200 | 200 | 200 | 8 | 16200 |
| 5 | 243 | 200 | 196 | 196 | 16 | 48600 |
| Total | — | 1000 | 991 | 991 | 41 | 72600 |

All assertions passed. All 1,000 supplied targets were reproduced immediately after correction in both frames; this is training-example correction, not predictive accuracy. Only nine pre-correction predictions matched the pseudorandom targets; there is no learnable target rule in this test. The counts do not support generalization or convergence. The four-case parity witness passed, an explicit depth-two selector-subtree adaptation redirected the output with one leaf write, and the interference negative control passed. The latter means the predicted interference was observed, not that interference was prevented.

The reference was actually executed for this publication, not transcribed from a historical run. No physical IAM memory, M2 backend, autonomous model creation, optimized matched conventional learner, latency or power was tested.

## 11. Reproduction and historical provenance

Run the new public reference with Node.js (no external packages):

```sh
node verification/verify_008_nested_weights.js
```

[Exact reference source](verification/verify_008_nested_weights.js) and [executed JSON results](verification/verify_008_nested_weights_results.json).

Historical adjacent work: [13 December training closure and solve-scaling record](https://github.com/KromeMint/icosian-lattice-computer/blob/0128ab4d742f9be084442d171988572ecd9600cf/MILESTONES/2026-12-13-AI-training-weight-closure-and-solve-scaling.md); [15 December complementary-bank results](https://github.com/KromeMint/icosian-lattice-computer/blob/891d6024e80edc625896374935f32c461487d561/research/streaming_substrate/V16_COMPLEMENT_RESULTS.md); [15 December differentiated retention results](https://github.com/KromeMint/icosian-lattice-computer/blob/5cd237669ed4a23caa114a310de6b7a361062dcb/research/streaming_substrate/V17_RETENTION_RESULTS.md). These private development links document lineage but may not be accessible to public reviewers. The previous historical results were not independently rerun here. Public [AI-006](006_Bounded_Orientation_and_Weight_Closure.md) provides the complementary-bank proof and source, and [AI-007](007_Resident_AI_and_Child_Model_Lifecycle.md) provides the separate bounded resident model lifecycle.

## 12. Conclusion and open qualification

The finite recursive weight construction establishes an explicit weight within a weight, with nested selector evaluation and internal adaptive feedback, exact golden carrier closure, matched-frame consistency and one-leaf local correction. It is nonadditive in the stated interaction example. It has exponential full-tree storage, exponential direct evaluation in depth, and demonstrable interference between contexts. Delayed-feedback confluence is conditional; the physical placement, asynchronous transport, dynamic allocation, learnable held-out tasks, retention, and matched resource comparisons remain open.

The original historical nested-weight implementation has not yet been recovered from the accessible records; this paper is a new constructive reference, not a substitute for historical attribution. A later paper or revision should incorporate that source if located and compare the two definitions. No original development repository was modified.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
