# IAM-AI-003 — Causally versioned online learning on the moving IAM carrier

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted, not peer reviewed. Exact mathematical results under stated premises and previously executed synthetic event-model verification. This paper introduces adaptive state into the continuous IAM AI series; it is not a claim of language-model performance.

**Native-scope clarification (17 December 2026).** The feedback-version policy and additive mistake rule are the specified historical streaming-host model, not the original native holonomic adaptive law. See [AI-008](008_Recursive_Nested_Adaptive_Weights.md), [AI-009](009_Integrated_Continuous_AI_Architecture.md) and [AI-010](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md) for the original native foundations and the remaining qualification boundary.

## Abstract

We specify an online learner whose contextual features and adaptive coefficients inhabit independently moving golden-quaternion frames. An exact comparative recovers each ordered input feature from the rolling context, and the two-sided carrier action preserves its inner product with a correspondingly transported weight. Additive mistake updates commute with this transport. However, these spatial invariants do not by themselves ensure reproducible learning under variable execution schedules: feedback must also respect a logical causal cut. We prove schedule confluence for a fixed prediction-version feedback delay, give a counterexample for wall-time feedback, and derive a bound on outstanding feedback records. A recorded experiment compared five schedules in each feedback mode. All five version-controlled runs produced identical predictions, logical update counts and final weights. Wall-time feedback changed the learned state. The geometric learner scored 847/1000 versus 883/1000 for a matched categorical learner, an adverse predictive result retained here.

## 1. Exact carrier and information representation

Let φ=(1+√5)/2, φ²=φ+1 and ψ=1−φ. A golden integer a+bφ is represented by (a,b), with componentwise addition and multiplication

$$(a,b)(c,d)=(ac+bd,ad+bc+bd).$$

Use Hamilton quaternions with i²=j²=k²=ijk=−1 and ij=k, jk=i, ki=j; reverse products change sign. The carrier G=2I is the binary icosahedral group of 120 unit quaternions: eight signed coordinate units, sixteen points (±1,±1,±1,±1)/2, and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2. Its established group structure is a premise, not a new classification theorem.

Choose a,b in G of respective orders five and six and define C(q)=aqb. Then C^p(q)=a^pqb^p for every integer p, by associativity and inversion. The unique quaternion of order two is −1 (the real quaternions have no zero divisors, so x²=1 implies x=±1). Hence b³=−1, C^15(q)=−q and C^30(q)=q. The same formula is well defined for arbitrary quaternion values, not just vertices; in particular it fixes zero.

Learning weights are not generally unit vertices. Let M be the additive Z-span of G, i.e. finite integer sums of carrier vertices. It is contained in (1/2)Z[φ]^4. Since left and right multiplication by members of G permute G, they map M bijectively onto itself. Addition and negation close on M by definition. Thus a zero-initialized additive learner with features in G never leaves M. This is exact algebraic closure, **not** a finite bit-width guarantee or a claim that every weight is a single carrier vertex.

The executable represents each quaternion by four golden numerator pairs divided by two, and the inner product by a golden numerator pair divided by four. Integrality of the transported quaternion numerators on M follows from the closure argument above. The implementation uses arbitrary-precision Python integers; a fixed-width datapath must separately account for intermediate and final ranges.

## 2. Native contextual feature recovery

For an input stream g_1,g_2,... in G, define S_0(n)=1, S_j(0)=1 and

$$S_j(n)=S_{j-1}(n-1)g_n.$$

Induction on n proves that S_j(n) is the chronological product of the last min(j,n) letters: the predecessor suffix supplies the product through n−1, followed on the right by g_n. At a matched causal version n the feature

$$x_j(n)=S_j(n)S_{j-1}(n)^{-1}$$

equals g_(n−j+1) when n≥j, by right cancellation. For j>n it is 1. The complete depth-K feature tuple is ordered from newest to oldest. The tested learner waits until all K=4 positions are valid.

Each suffix cell may store its value in its current local phase p_j, as X_j=C^{p_j}(S_j). Idle motion by d ticks takes X_j to C^d(X_j), and a matched-phase read applies C^{−(p_j+d)} to recover S_j. This follows directly from addition of powers of the bijection C. In general C is not a group homomorphism, so arbitrary unaligned physical products cannot replace this decode.

An ordered pipeline passes the input, predecessor old and new suffixes, logical version and recovered features to the next stage. Induction on version n and then stage j proves schedule-independent features: each stage has processed version n−1 and receives version n from its predecessor; the recurrence and cancellation uniquely determine its result. This assumes reliable FIFO delivery, exact arithmetic, and no omitted or duplicated updates. Concurrent physical activity need not represent a single instantaneous logical cut.

## 3. Theorem 1 — exact moving-frame relevance

Define the real Euclidean quaternion inner product

$$\langle x,w\rangle=\sum_{r=0}^3x_rw_r=\operatorname{Re}(x\overline w).$$

For unit a,b, and any integer p,

$$\langle C^p(x),C^p(w)\rangle=\langle x,w\rangle.$$

**Proof.** Quaternion norm is multiplicative: |xy|²=xy conjugate(xy)=x(y conjugate(y)) conjugate(x)=|y|²|x|². Hence |a^p x b^p|=|x|. Left and right quaternion multiplication are real-linear, so C^p(x+w)=C^p(x)+C^p(w). Apply polarization, 2〈x,w〉=|x+w|²−|x|²−|w|². All three norms are preserved, proving the inner product identity. ∎

For depth K define logical score s(n)=Σ_j〈x_j(n),w_j〉 and a binary prediction h(n)=+1 if s(n)≥0 and −1 otherwise. For each local phase p_j, store W_j=C^{p_j}(w_j) and evaluate the matching feature C^{p_j}(x_j). The identity holds separately at each j, so

$$s(n)=\sum_{j=1}^K\langle C^{p_j}(x_j(n)),W_j\rangle.$$

The phases need not agree across stages, but each individual weight/feature pair must share its phase. This establishes equality of scores, including ties, not merely equality of ranks under a numerical tolerance.

### Exact sign comparison

To decide the sign of a+bφ, write 2(a+bφ)=u+v√5 with u=2a+b and v=b. If u=0 use the sign of v; if v=0 or the nonzero signs agree use the sign of u. Otherwise compare u² with 5v² and use sign(u) times sign(u²−5v²). The opposite-sign case follows by comparing the absolute magnitudes of the two terms. The comparison is exact for integers; irrationality of √5 precludes equality in the nonzero opposite-sign case. A positive common denominator does not change sign.

## 4. Theorem 2 — equivariance of mistake-driven learning

At prediction i retain its feature tuple x(i), prediction h_i and subsequently supplied label y_i∈{−1,+1}. On feedback, if h_i≠y_i, update each logical weight w_j by

$$w_j'=w_j+y_i x_j(i).$$

The prediction used here is the one actually emitted for i, not a recomputation at feedback time. In the local frame existing at the time feedback is applied, perform

$$W_j'=W_j+y_i C^{p_j}(x_j(i)).$$

Then the physical update decodes exactly to the logical update. If no mistake occurred both states remain unchanged except for ordinary frame evolution.

**Proof.** C^p is linear, so C^p(w+y x)=C^p(w)+y C^p(x). Substituting W=C^p(w) gives W'=C^p(w'). Apply C^{−p} to recover w'. The same identity shows that an idle phase advance d before or after the update gives the same encoded value at phase p+d, provided the feature is aligned to that phase. Induction over the applied update sequence preserves the invariant for arbitrarily many exact operations. ∎

The theorem neither makes all dependent events commute nor guarantees learning convergence. With delayed feedback a stored mistake can be stale relative to current weights. No claim of monotonic future accuracy follows.

### A finite-step norm bound

If all K features are unit quaternions, initial weights are zero and m mistake updates have occurred, the triangle inequality gives |w_j|≤m for each stage and total concatenated Euclidean norm at most m√K. Phase transport preserves that norm. This provides a magnitude bound after a specified number of updates, not a uniform bound on golden integer coefficient limbs: an algebraic integer may have large coefficients despite a small value in one real embedding. No fixed storage width follows from this inequality alone.

## 5. Theorem 3 — prediction-version feedback confluence

Fix an integer lag ℓ≥1. Number predictions consecutively after context warmup. Before emitting prediction n, apply every not-yet-applied feedback item i with i≤n−ℓ, in increasing prediction order. If a required label has not arrived, stall or explicitly declare a different policy. The proof assumes the label sequence is identical across schedules and that a due label is available before advancing.

Let the logical state just before prediction n be w(n). The complete update recurrence is deterministic in the ordered context, initial state, labels and earlier predictions.

**Proof.** At the first prediction no earlier feedback is due. The initial logical state and contextual features determine the score and prediction uniquely. Assume all predictions before n, retained features and labels, and logical updates through the preceding causal cut are identical across two valid schedules. The due feedback set and its order at n are determined solely by n and ℓ. Its retained predictions, features and labels agree by hypothesis. Consequently the logical updates yield identical w(n). The context recurrence supplies identical x(n); Theorem 1 gives the same score at any allowed local phases, and the fixed tie rule gives the same prediction. Induction proves equality of all predictions, logical weights at corresponding prediction cuts and update counts. Applying any remaining feedback in the same order after the stream yields identical final logical weights. ∎

The physical encoded weights at arbitrary wall times need not coincide. The invariant is logical state at a matched cut, not simultaneity. This version rule is a chosen causal protocol for the IAM prototype; it is not asserted to be forced by the carrier geometry.

## 6. Theorem 4 — bounded outstanding feedback

Under the above rule, after emitting prediction n, every positive index i≤n−ℓ has been retired. Thus the pending prediction indices are contained in max(1,n−ℓ+1),...,n. There are at most ℓ pending feedback records.

**Proof.** All due items are retired before prediction n by the rule. That leaves at most ℓ−1 earlier indices, and the newly emitted prediction adds at most one. Induction preserves the bound; a stall admits no additional prediction when a due item is missing. ∎

Each record requires retained features or an equivalent recoverable representation, the emitted decision, version and feedback data. The v0.7 simulator additionally retains raw IDs for the synthetic label provider and categorical control. The bound is on count, not a physical memory measurement. Combined with finite transport credits, it separates bounded pending context from bounded pending adaptation. The simulator also maintains host-side prediction histories, reference weights and verification counters, whose storage is not covered by the feedback bound.

## 7. Counterexample — wall-time delays need not preserve learning

Take one unit feature x, initial weight zero, fixed positive tie decision, and two identical inputs with true label −1. Give feedback for the first prediction a wall-time delay of two units.

In schedule A predictions occur at times 1 and 2. The first prediction is +1 and the second is also +1 because feedback arrives at time 3. In schedule B predictions occur at times 1 and 4; the first feedback is applied at 3, changing w to −x. The second prediction now has score −1 and emits −1.

Both schedules preserve input order and use the same exact learning rule and wall-time delay. Yet their emitted sequences differ; after draining feedback, schedule A has weight −2x and schedule B has −x. This is a mathematical counterexample independent of simulation. A version lag of one would instead apply the first feedback before the second prediction in both schedules, assuming label availability.

Wall-time feedback is not intrinsically wrong: it can define a deliberately time-dependent learning process. It simply does not generally provide the schedule-confluence guarantee proved above.

## 8. Recorded experimental verification

The original v0.7 research run dated 15 December 2026 tested a synthetic binary teacher on K=4 geometric context positions. The edge alphabet consists of the twelve G vertices with real part φ/2. The sorted enumeration supplies the feature IDs; training draws from IDs {0,1,2,3,8,9,10,11} with Python Random seed 11. The teacher uses the imaginary parts of edge vertices 2,5,9,0 as four fixed directions, summing inner products with corresponding imaginary feature parts and assigning positive ties. This is a constructed geometric classification task, not next-token language modeling.

The geometric learner uses the full quaternion feature at each position and a zero-initialized weight. The matched categorical learner holds one integer coefficient per position and symbol (4×12), sums the coefficients at the four observed symbols and uses the same mistake and feedback schedule. Both use a positive tie rule. No future feedback is used for a version-controlled prediction; labels are generated at prediction time and withheld from the update until due. The geometric prediction in v0.7 is computed using reference logical scores, with assertions that the scores in the moving physical frames are identical. Reference state therefore remains part of the executable, and fully distributed physical scoring is not yet demonstrated.

Ten runs reused the same seeded sequence, each with 1,003 letters (three warmup) and 1,000 predictions. Four stage features per letter yielded 40,120 exact feature checks, reported all passing. The five version-mode runs with lag four reported identical predictions, update counts at every prediction and final logical weights, signature digest 1a9445a45dda97ba. The independent v0.6 reference run reported matching aggregate counts: 847 geometric correct, 883 categorical correct and 153 geometric mistake updates.

| Feedback | Profile | Window | Reversed ties | Geometric correct /1000 | Categorical /1000 | Virtual elapsed | Predictions matching own serialized reference /1000 | Final logical weights equal |
|---|---:|---:|---|---:|---:|---:|---:|---|
| Version | 0 | 1 | No | 847 | 883 | 13038 | 1000 | Yes |
| Version | 0 | 8 | No | 847 | 883 | 3025 | 1000 | Yes |
| Version | 1 | 8 | No | 847 | 883 | 3522 | 1000 | Yes |
| Version | 1 | 8 | Yes | 847 | 883 | 3522 | 1000 | Yes |
| Version | 2 | 8 | No | 847 | 883 | 3014 | 1000 | Yes |
| Wall | 0 | 1 | No | 855 | 881 | 13038 | 1000 | Yes |
| Wall | 0 | 8 | No | 857 | 870 | 3025 | 868 | No |
| Wall | 1 | 8 | No | 858 | 888 | 3522 | 865 | No |
| Wall | 1 | 8 | Yes | 858 | 888 | 3522 | 865 | No |
| Wall | 2 | 8 | No | 857 | 890 | 3014 | 880 | No |

These are prior reported execution results, not an independent rerun for this publication. The five schedules per mode are repeated tests on one dataset rather than five independent trials. No statistical generalization or speed comparison against a competing optimized architecture is justified.

The adverse predictive comparison is explicit: 84.7% geometric versus 88.3% categorical, a 3.6-percentage-point deficit on this stream. The experiment establishes causal reproducibility, not predictive superiority. The version-mode peak feedback queue was four and observed maximum absolute stored physical golden numerator coefficient was 34. That observed coefficient fits signed seven-bit storage at the tested event boundaries only; no intermediate or lifetime bound is established.

Profile 0 at window eight took 13038/3025≈4.31 times fewer virtual service units than the deliberately serialized version of the same pipeline. This is modeled overlap, not hardware throughput. The model assigns illustrative activation offsets and periods and excludes explicit scoring/update service costs and post-stream feedback drain from elapsed time. It has not been integrated with the native physical clock or dynamic memory RTL.

## 9. Reproduction and provenance

From the public AI directory, use Python 3 (standard library only):

```sh
python3 verification/iam_stream_integrated_v07.py
```

All required local modules are included: [v0.1 carrier](verification/iam_stream_v01.py), [v0.3 context](verification/iam_stream_context_v03.py), [v0.4 association](verification/iam_stream_association_v04.py), [v0.5 relevance](verification/iam_stream_relevance_v05.py), [v0.6 learner](verification/iam_stream_learning_v06.py) and [v0.7 integration](verification/iam_stream_integrated_v07.py).

Original research: [v0.7 results and proof note](https://github.com/KromeMint/icosian-lattice-computer/blob/6a34aecedac34ae98574cb6d580edff9dd66d363/research/streaming_substrate/V07_INTEGRATED_RESULTS.md); [v0.7 implementation commit](https://github.com/KromeMint/icosian-lattice-computer/commit/41eac69c9d28bf87d534fd94e2831dd85b36f9b8). New public verification copies are pinned to revision 6a34aecedac34ae98574cb6d580edff9dd66d363. Original source blobs:

| Module | Git blob SHA |
|---|---|
| Association v0.4 | 4862468e8178c1c258a52551c1a3126161fd37c3 |
| Relevance v0.5 | 1281231997aa848c1162cdc0a02e726b28ca607f |
| Learning v0.6 | 5058118a071f1994b21147a7edda448423430ea4 |
| Integrated v0.7 | 2774ca5da99ca6d69907aabc9a0f6a64c0ced436 |

## 10. Conclusion

The IAM carrier can support exact covariant weight adaptation and reproducible online learning in a causal event model. The spatial invariant is phase-aligned inner product and additive update equivariance; the temporal invariant is feedback ordered by prediction version. The two are distinct and jointly necessary for the demonstrated schedule-independent behavior. The paper does not claim novelty of the perceptron, norm-preserving quaternion action, or deterministic logical clocks in isolation, nor does it establish an LLM, native autonomous feedback, energy advantage or superior convergence. The next research step distributes score production and feedback updates across the local context stages, with matched conventional controls and explicit resource accounting.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
