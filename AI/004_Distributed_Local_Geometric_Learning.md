# IAM-AI-004 — Distributed local geometric learning and exact score propagation

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted; not peer reviewed. Exact proofs under stated premises, with previously executed synthetic event-model verification. No physical IAM AI implementation or language-model performance is claimed.

**Native-scope clarification (17 December 2026).** The additive class-score accumulation and local mistake update are historical host-model controls; the exact carrier covariance proofs do not derive them from native holonomic contact. See [AI-008](008_Recursive_Nested_Adaptive_Weights.md), [AI-009](009_Integrated_Continuous_AI_Architecture.md) and [AI-010](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md) for the original native foundations and the remaining qualification boundary.

## Abstract

We distribute the score and adaptive state of a multiclass online learner across the independently moving context stages of the IAM carrier. Each stage owns its class-specific golden-quaternion weights, recovers its current contextual feature by a native comparative, applies causally versioned feedback locally, and contributes a score vector to the outgoing packet. We prove exact local score invariance, update equivariance, class-weight conservation, schedule-independent prediction, and a finite bound on retained feedback features. We also prove a representational obstruction: independent additive letter scores cannot exactly classify all instances of a modular two-letter interaction, even with unlimited coefficient precision. A recorded five-schedule simulation yielded 3,000 predictions identical to a direct geometric reference and 12,060 successful contextual feature checks. The geometric learner nevertheless obtained 79/600 correct next-symbol predictions against 129/600 for a conventional suffix-frequency baseline. The construction establishes distributed learning correctness, not superior predictive performance.

## 1. Exact geometric substrate

Let φ=(1+√5)/2 with φ²=φ+1. Represent a golden integer a+bφ as (a,b), with componentwise addition and multiplication

$$(a,b)(c,d)=(ac+bd,ad+bc+bd).$$

Use Hamilton quaternion multiplication, i²=j²=k²=ijk=−1 and ij=k, jk=i, ki=j, with reversed products negated. The carrier G is the binary icosahedral group 2I, represented as the 120 unit quaternions at the vertices of the regular 600-cell: eight signed coordinate units, sixteen points (±1,±1,±1,±1)/2, and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2. We take its established group property as a premise. No floating point or normalization is required by the exact construction.

Let M be the additive integer span of G. Each element is in (1/2)Z[φ]^4; weights need not be unit vertices. Choose a,b in G of orders five and six and let C(q)=aqb. Then C^p(q)=a^pqb^p for every integer p. Since the unique quaternion of order two is −1, b³=−1 and C^15(q)=−q, C^30(q)=q. Uniqueness follows from the absence of zero divisors in the real quaternions: x²=1 implies x=±1. The map is real-linear and bijective on M, since multiplication on either side by group elements permutes G and extends additively. It preserves zero, addition and negation.

Define the exact real inner product 〈x,w〉=Σ_r x_r w_r. Its value is in (1/4)Z[φ]. Represent each quaternion by four golden numerator pairs divided by two; compute dot products by summing pair products, with common denominator four. To compare golden numerators A+Bφ, set u=2A+B, v=B. If u=0 the sign is sign(v); if v=0 or the nonzero signs agree the sign is sign(u); otherwise the sign is sign(u) times sign(u²−5v²). These cases follow from the sign of u+v√5. Equality in the nonzero opposite-sign case is excluded by irrationality of √5.

## 2. Ordered contextual information

Let g_n∈G denote the input letter at positive version n. Define the depth-K suffix states S_0(n)=1, S_j(0)=1 and

$$S_j(n)=S_{j-1}(n-1)g_n.$$

Induct on n: the predecessor's suffix at n−1 is the product of the last min(j−1,n−1) letters, and appending g_n on the right gives the desired chronological product of the last min(j,n) letters. In particular the matched-version feature

$$x_j(n)=S_j(n)S_{j-1}(n)^{-1}$$

is g_(n−j+1) when n≥j and identity during padding. This follows by right cancellation; no commutative rearrangement is used.

Each stage stores S_j in a local phase p_j by encoding it as X_j=C^{p_j}(S_j). An idle advance of d ticks maps X_j to C^d(X_j). Decoding with C^{−p_j−d} recovers S_j because powers compose additively. Each stage accepts versions in increasing order and passes the version, input letter, and its old and new suffixes to the successor. Induction on version then stage gives the correct suffix and feature for each local event under every reliable FIFO schedule. This does not identify arbitrarily simultaneous physical states with one logical cut.

## 3. Theorem 1 — local score and update invariants

For class c at stage j let the logical weight be w_(j,c)∈M, initially zero. Its physical encoded weight at phase p_j is W_(j,c)=C^{p_j}(w_(j,c)).

For each version n the stage contribution for class c is

$$s_{j,c}(n)=\langle x_j(n),w_{j,c}\rangle.$$

It can be computed from the aligned moving-frame values without changing its numerical value:

$$s_{j,c}(n)=\langle C^{p_j}(x_j(n)),W_{j,c}\rangle.$$

**Proof.** Quaternion norm is multiplicative, since xy conjugate(xy)=x(y conjugate(y))conjugate(x)=|y|²|x|². Unit left and right multipliers thus preserve norms. The real-linear map C^p preserves the inner product by polarization: 2〈x,w〉=|x+w|²−|x|²−|w|². The two vectors in each dot product must be in the same phase; different stages need not have equal phases. ∎

For a previously emitted wrong class z and the subsequently supplied correct class y, the local multiclass mistake update is

$$w_{j,y}'=w_{j,y}+x_j(h),\qquad w_{j,z}'=w_{j,z}-x_j(h),$$

with all other class weights unchanged. The stored feature is from prediction version h, not the present input. When y=z, no update occurs.

**Proof of update equivariance.** In the current frame, add C^{p_j}(x_j(h)) to W_(j,y) and subtract it from W_(j,z). Linearity gives exactly C^{p_j}(w'_(j,y)) and C^{p_j}(w'_(j,z)). Since M is closed under addition and subtraction, the updated weights remain in M. Transport between feedback events preserves the same relation. ∎

### Corollary — class-weight conservation

At every stage, Σ_c w_(j,c)=0 throughout learning from zero initialization.

**Proof.** A mistake adds and subtracts the same quaternion to two different class weights; all others remain unchanged. Thus the class sum is invariant. Zero initialization gives the stated value. In the common local physical frame linearity gives Σ_c W_(j,c)=C^{p_j}(0)=0. ∎

In particular the sum of all class score contributions at a stage is zero. This invariant does not imply a finite number of reachable weight states or that all weights remain unit quaternions.

## 4. Theorem 2 — distributed exact score propagation

Let the incoming score vector at stage 1 be zero. For an input version n, stage j adds its local score contributions to the incoming vector and forwards the result:

$$A_{0,c}(n)=0,\qquad A_{j,c}(n)=A_{j-1,c}(n)+s_{j,c}(n).$$

At stage K the emitted prediction is the class with largest A_(K,c)(n), choosing the smallest class index on a tie.

**Proof.** Induction on j yields A_(j,c)(n)=Σ_(r=1)^j s_(r,c)(n). Theorem 1 makes each contribution identical to its logical stationary-frame value. Consequently the final vector and its deterministic argmax equal those of the corresponding direct multiclass learner with the same local logical weights at version n. ∎

This replaces a packet containing K retained contextual features for centralized scoring with a packet containing M_c accumulated scores (M_c denotes number of classes, distinct from the module M). The two representations have different sizes; the replacement is not a universal packet-compression theorem. Each stage still needs its own retained feedback features and the transport still carries suffix data and causal metadata.

## 5. Theorem 3 — causally conﬂuent distributed adaptation

Fix a prediction-version lag ℓ≥1. Ignore warmup inputs before a full depth-K context is available. Before processing an eligible version n at any stage, apply the feedback for h=n−ℓ if h is eligible. Require that the previously emitted decision for h and the actual label for h are available; otherwise stall. In the next-symbol task the label for prediction h is the following input, g_(h+1), encoded as a class index. Since ℓ≥1, this input is not future information relative to n. The simulator accesses the class via an input array and checks that the next input has already been admitted.

**Proof.** Induct lexicographically on n and j. At version n, stage j has already processed all earlier versions, so its own logical weights reflect precisely the earlier required updates by the induction hypothesis. Its due feedback is associated with h<n; the emitted decision and label for h are unique by the earlier-version induction and the fixed input sequence. The previously retained feature for h is uniquely recovered by Section 2. Theorem 1 therefore makes its local logical update identical to the direct reference update. The current feature is likewise uniquely determined, and Theorem 2 fixes its partial score from the preceding stage and current local weights. The last stage emits the same deterministic prediction as the reference. The base case uses zero weights and no eligible delayed feedback. Hence every valid completed schedule produces identical predictions and corresponding logical local weights at each version. ∎

The proof assumes exact arithmetic, reliable ordered delivery, and eventual availability of eligible labels and prior predictions. It is a safety/confluence proof, not a general liveness theorem for arbitrary scheduling or faulty transport. The actual event model shares a prediction list and input array rather than implementing physical feedback communication. It performs no end-of-stream feedback drain. Comparisons of final fully drained weights would require an additional protocol and experiment.

## 6. Theorem 4 — bounded retained feedback and explicit storage

At a local stage after processing version n, all eligible feedback through n−ℓ has been applied. Only features belonging to versions max(first eligible,n−ℓ+1),...,n need remain in that stage's FIFO.

**Proof.** Prior to the current processing event at most ℓ earlier features remain. If an eligible due version exists, remove it before appending the new feature. During warmup fewer than ℓ eligible versions have yet been processed, so an append cannot exceed the bound. Induct over versions. Each stage retains at most ℓ features and K stages retain at most Kℓ. A stage stalls rather than advances when required feedback is unavailable. ∎

For the reported configuration K=4, ℓ=8 and M_c=12, the model has 48 quaternion weights and at most 32 retained feedback features across stages. Four quaternion components each carry two integer coefficients; with 12-bit signed coefficients the weight payload alone is

$$4\cdot12\cdot8\cdot12=4608\text{ bits}=576\text{ bytes}.$$

This is a hypothetical packed coefficient payload, not Python runtime memory or measured physical memory use. It excludes contexts, phase counters, score-vector transport, feature FIFOs, version tags, feedback labels, control and scratch. The executable uses arbitrary precision intermediate arithmetic and asserts signed 12-bit coefficient range at local event boundaries. Observed range is not a theorem of lifetime boundedness. No saturation or rescaling policy is implemented.

## 7. Theorem 5 — an exact limitation of independent additive letter scoring

The current next-symbol experiment uses a synthetic interaction between the newest and third-newest class indices:

$$y=(u+v)\bmod12$$

when no random distractor is selected. Consider the clean rule on all possible four-letter contexts. Hold the other two positions fixed. There is no choice of independent additive per-position class scores that correctly classifies all such contexts with the smallest-index tie rule.

**Proof.** Restrict u,v to {0,6}. The target class is 0 on the diagonal (0,0),(6,6), and 6 off the diagonal (0,6),(6,0). Let D(u,v) be the total score for class 0 minus the total score for class 6. Since scores sum independent contributions by position, fixing the other positions gives D(u,v)=f(u)+g(v)+k for some real-valued f,g and constant k. Thus

$$D(0,0)+D(6,6)=D(0,6)+D(6,0).$$

Correct classification of the diagonal requires both left terms to be nonnegative. Correct classification off the diagonal requires both right terms to be strictly negative, since class 0 wins a tie with class 6. The equality is impossible. ∎

This obstruction applies even with arbitrary independent per-letter score tables and unbounded precision. It is not specific to the golden carrier, nor does it imply every occurrence of the synthetic rule is difficult. It concerns the complete clean context domain and does not quantify the maximum empirical accuracy on the particular correlated, noisy stream. It motivates joint contextual features, including ordered quaternion products and conjugation, rather than attributing the adverse result solely to arithmetic precision. Such features must themselves be tested for collisions, expressivity and computational cost.

## 8. Previously executed verification and adverse result

Source research dated 15 December 2026, v0.8. The twelve symbols correspond to the vertices with real component φ/2, in the exact sorted carrier enumeration. Seed 81 initializes four random symbol indices. Each following symbol is (newest + third-newest) mod 12, except that a seeded random branch with probability 1/10 instead samples a uniform symbol. That branch may coincidentally produce the rule's value. The stream contains 604 symbols; 603 input events yield 600 eligible next-symbol predictions after three warmup inputs.

The direct reference is a stationary multiclass geometric perceptron with the identical feedback lag and feature definition. The conventional comparison uses longest matching suffix frequency with backoff from depth four to zero, with lowest-index ties, default class zero and identical delayed access to labels. This comparison does not match storage capacities: the categorical suffix table may grow with observed contexts. No future label is used for a current prediction in either rule.

Five schedules process the same dataset, not independent trials. Four feature checks per input event give 5×603×4=12,060 exact checks. All 3,000 eligible distributed predictions reportedly matched the direct geometric reference. The executable asserts the prediction sequence and local coefficient ranges, but does not independently compare every logical weight with the reference; weight equivalence is established above under exact model premises.

| Profile | Window | Reversed ties | Virtual elapsed | First prediction | Peak outstanding inputs | Peak retained feedback features | Admission retries | Predictions overlapping admission | Local mistake updates | Max abs stored coefficient |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | No | 12662 | 82 | 1 | 32 | 12038 | 599 | 2052 | 23 |
| 0 | 8 | No | 3037 | 36 | 8 | 32 | 2393 | 592 | 2052 | 23 |
| 1 | 8 | No | 3334 | 37 | 8 | 32 | 2688 | 592 | 2052 | 23 |
| 1 | 8 | Yes | 3334 | 37 | 8 | 32 | 2687 | 592 | 2052 | 23 |
| 2 | 8 | No | 3026 | 31 | 8 | 32 | 2384 | 592 | 2052 | 22 |

There are 513 applied mistake events per complete four-stage logical update count (2052/4); the last eight eligible feedback items are not drained. The table's local update count counts each stage separately.

| Predictor | Correct /600 | Accuracy |
|---|---:|---:|
| Distributed geometric / direct geometric | 79 | 13.17% |
| Online suffix-frequency backoff | 129 | 21.50% |
| Uniform independent guessing (theoretical expectation) | 50 | 8.33% |

The categorical baseline wins by 50 correct predictions, or 8.33 percentage points. Uniform guessing is a theoretical expectation, not an executed control. Neither model was evaluated on natural language. The experiment is evidence of local distributed equivalence and a negative result for this particular predictive mechanism, not evidence of an AI performance advantage.

The profile-0 pipeline ratio 12662/3037≈4.17 compares virtual service units against deliberate serialization of the same model. Stage delays are illustrative and include a chosen two-unit increment; this is not measured operation latency. Origin time 1, local activation offsets and phase periods are simulation parameters. The shared feedback list, input array, host queues and oracle are not autonomous physical IAM memory. End-to-end feedback transport, score-vector reduction, intermediate coefficient widths, power and silicon timing remain unmeasured.

## 9. Reproduction and provenance

From the AI directory, use standard-library Python 3:

```sh
python3 verification/iam_stream_local_v08.py
```

The [original v0.8 executable](verification/iam_stream_local_v08.py) is published without modification. Its local dependencies [v0.1 carrier](verification/iam_stream_v01.py), [v0.3 context](verification/iam_stream_context_v03.py), [v0.4 association](verification/iam_stream_association_v04.py), [v0.5 relevance](verification/iam_stream_relevance_v05.py) and [v0.6 learning](verification/iam_stream_learning_v06.py) are already in the public series. All correspond to the development revision 9a963d6d2ac37f3b96e9b5e08c50467dfaa69ae6; original v0.8 source blob cab9946a583d4e33a7d15cd87f7b726768a174a9.

Original sources: [v0.8 results](https://github.com/KromeMint/icosian-lattice-computer/blob/9a963d6d2ac37f3b96e9b5e08c50467dfaa69ae6/research/streaming_substrate/V08_LOCAL_RESULTS.md) and [local implementation commit](https://github.com/KromeMint/icosian-lattice-computer/commit/45b384e163464bdfcad329233799b5c9cd70efd6). The numerical results are transcribed from the recorded execution, not independently rerun during publication. The exact additive-interaction obstruction in Section 7 is a publication-stage proof extending the earlier research note's expressivity observation.

## 10. Conclusion and research boundary

This construction moves scoring and adaptive weight state into local context stages while preserving the direct logical learner under a causal feedback protocol. It proves a bounded pending-feature count, not unlimited memory or free communication. It also identifies a mathematically demonstrable limit of independent additive scoring, motivating the next paper on interaction features and operator learning.

The later recursive learning branch will distinguish nested adaptive weights from mere stacked layers: a weight may itself contain a recursively structured weight state, with explicit internal adaptation, causal versions, evaluation and closure rules. No such recursive weight mechanism is claimed to have been verified by v0.8. Its proof and implementation evidence belong in a separately scoped preprint. The present paper remains independent of that future construction.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
