# IAM-AI-005 — Native interaction features and exact operator learning on the 600-cell

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted, not peer reviewed. Self-contained algebraic proofs and recorded synthetic replay experiments. No physical IAM AI implementation, general language-model performance or learning of arbitrary programs is asserted.

**Native-scope clarification (17 December 2026).** The signed quaternion identities and finite operator identification theorem are mathematical results. The particular feature selection, replay and candidate scoring policies are historical controls rather than the defining native learning mechanism. See [AI-008](008_Recursive_Nested_Adaptive_Weights.md), [AI-009](009_Integrated_Continuous_AI_Architecture.md) and [AI-010](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md) for the original native foundations and the remaining qualification boundary.

## Abstract

Independent additive contextual scores cannot represent every interaction between letters. We examine native noncommutative quaternion products, their reverse products and conjugation as compound features, and derive exact task-dependent sufficiency limits from their collision fibers. We then consider learning an unknown geometric operation rather than accumulating scalar or quaternion scores alone. The two-sided IAM family has exactly 7,200 distinct operators; one noiseless input-output observation reduces the candidates to 60, and three observations uniquely identify the operator when their two relative inputs do not commute. We prove an exact sparse evidence update equivalent to exhaustive hypothesis scoring, and establish how a learned operator is represented under the moving carrier phase. Recorded experiments show that teacher-aligned conjugation features improve a geometric synthetic task, but categorical pair counts still win; specialist recall can reduce counted applications relative to exhaustive enumeration, but the stronger sparse control removes that apparent advantage in noisy two-sided identification. The results establish precise expressivity and identifiability boundaries, not predictive or hardware superiority.

## 1. Native carrier and arithmetic

Let φ=(1+√5)/2, φ²=φ+1. A golden integer A+Bφ is represented by the integer pair (A,B); addition is componentwise and

$$(A,B)(D,E)=(AD+BE,AE+BD+BE).$$

Use Hamilton quaternions with i²=j²=k²=ijk=−1, ij=k, jk=i, ki=j and opposite products negated. The carrier G=2I is the binary icosahedral group of 120 unit quaternions, represented by eight signed coordinate units, sixteen points (±1,±1,±1,±1)/2, and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2. The established group property is a premise. For unit q, q⁻¹ is its quaternion conjugate. The public verifier enumerates this carrier exactly; integer numerator pairs divided by two represent its quaternion coordinates.

The center Z(G)={1,−1}. Indeed, G contains i and j. A quaternion commuting with both has zero imaginary part (commutation with i forces the imaginary vector to be parallel to i, and commutation with j forces it parallel to j). A real unit quaternion is ±1. Both are central. Therefore G/Z(G) has 60 elements.

Let E be the twelve edge quaternions with scalar component φ/2, ordered by the exact lexicographic numerator-pair enumeration. Conjugation by G preserves the real component and membership in G, so it permutes E. Opposite imaginary edge directions are related by inversion. The numerical index of an edge is a convention, not an intrinsic modular addition law on the carrier.

The IAM tick is C(x)=axb for fixed a,b∈G of orders five and six. For integer p, C^p(x)=a^pxb^p. The unique order-two quaternion is −1; hence b³=−1, C^15(x)=−x and C^30(x)=x. Left and right unit multiplication are real-linear isometries; in particular they preserve inner products when both operands are moved in the same frame. This follows from norm multiplicativity and polarization. The tick is not generally a group homomorphism.

## 2. Context recovery and the need for interactions

For input g_n∈G define chronological suffixes S_0(n)=1, S_j(0)=1, and S_j(n)=S_(j−1)(n−1)g_n. Induction gives the product of the last min(j,n) letters. At a matched cut, S_j(n)S_(j−1)(n)⁻¹ recovers the jth newest letter exactly (identity before fill). No commutative rearrangement is needed.

Consider newest and third-newest edge IDs u,v∈{0,...,11} with target class (u+v) mod 12. Independent additive per-position class scores, with lowest-index ties, cannot classify every clean input. Fix the other context positions, restrict u,v to {0,6}, and let D(u,v) be score(class 0) minus score(class 6). Additivity implies D(0,0)+D(6,6)=D(0,6)+D(6,0). Correct predictions on the diagonal require the left sum nonnegative; off-diagonal predictions require both right terms strictly negative. Contradiction. This obstruction holds even with arbitrary per-letter tables and unlimited coefficient precision. Joint features are consequently justified on expressivity grounds, although not every joint feature is sufficient.

For a pair x,y∈E consider the signatures

$$F(x,y)=xy,\qquad R(x,y)=(xy,yx),\qquad H(x,y)=xyx^{-1}.$$

Products and conjugation close in G. The third signature closes in E as well. In general xy≠yx, and reversing a product may change the information carried.

## 3. Theorem 1 — exact collision-fiber bound

Let D be a finite input domain, f:D→S a deterministic feature signature and t:D→Y the desired noiseless target. For each signature s and target y, let N(s,y) be the number of inputs with f(x)=s and t(x)=y. Under a uniform distribution on D, the maximum number of correct decisions by any deterministic classifier of f alone is

$$B(f,t)=\sum_{s\in f(D)}\max_y N(s,y).$$

**Proof.** Every input in the fiber f⁻¹(s) receives the same decision, so no classifier can correctly label more than the largest target multiplicity in that fiber. Choosing a maximizing label independently for each signature attains the sum. ∎

Thus perfect noiseless prediction from f is possible precisely when t is constant on each fiber. This is target sufficiency, distinct from recovering the input itself, which requires singleton fibers. A more restricted learner may fail to attain this bound even when B=|D|.

The original exact enumeration of all 144 ordered edge pairs reported:

| Signature | Distinct signatures | Maximum modular target correct /144 | Maximum conjugation target correct /144 |
|---|---:|---:|---:|
| xy | 45 | 64 | 45 |
| (xy,yx) | 133 | 144 | 133 |
| xyx⁻¹ | 12 | 30 | 144 |

For example, the twelve inverse pairs (x,x⁻¹) all produce (1,1) under R. Their modular target is 11 in the particular sorted enumeration, so this collision is harmless for that task; the conjugation target is x⁻¹, which distinguishes all twelve. The census is an exact finite calculation reproducible with the supplied code, not an asserted universal sufficiency theorem for other alphabets or tasks.

### Corollary — exact teacher-aligned geometric readout

For the clean conjugation task t(x,y)=xyx⁻¹∈E, the feature H itself determines the answer. Even a linear inner-product readout can classify it perfectly if the class weights are the corresponding edge quaternions: for z=H(x,y), the correct class has score 〈z,z〉=1, and every different edge w has 〈z,w〉<1 by the equality case of Cauchy–Schwarz for distinct unit vectors. This is an existence proof for a known-rule readout, not evidence that the tested online learner attained these weights or discovered the feature without prior knowledge.

## 4. Theorem 2 — the two-sided operator family and closure

Let T_(u,v)(x)=uxv with u,v∈G. The pairs (u,v) and (−u,−v) induce the same map on G. Conversely, if T_(u,v)=T_(u',v') on G, then those pairs differ only by the simultaneous sign.

**Proof.** Put r=u'⁻¹u and s=vv'⁻¹. Equality for every x gives rxs=x. Setting x=1 yields s=r⁻¹, so r commutes with every x∈G. Section 1 shows r=±1, giving the claimed simultaneous sign. ∎

There are exactly 120²/2=7,200 distinct maps. Their composition and inverse satisfy

$$T_{c,d}\circ T_{u,v}=T_{cu,vd},\qquad T_{u,v}^{-1}=T_{u^{-1},v^{-1}}.$$

These follow directly from associativity; note the reversed order on the right factor of a composed map. This proves closure within the two-sided family, not that an arbitrary computation or a unique decomposition into a history of factors is learnable.

Conjugation is the subfamily T_(u,u⁻¹), which contains exactly 60 distinct actions by the center argument. It is useful to separate learning the identity of an operation within this known family from learning an unknown family of operations.

## 5. Theorem 3 — exact operator identification by relative observations

Suppose observations (x_i,y_i) with x_i,y_i∈G are noiseless and consistent with one unknown T_(u,v). Choose an anchor (x_0,y_0). Since y_0=ux_0v,

$$v=x_0^{-1}u^{-1}y_0.$$

Every additional observation is equivalent to

$$y_i y_0^{-1}=u(x_i x_0^{-1})u^{-1}.$$

**Proof.** Substitute y_i=ux_iv and y_0⁻¹=v⁻¹x_0⁻¹u⁻¹, then cancel the right factors. Conversely, multiply a satisfied relative equation on the right by y_0 and use the anchor expression for v. ∎

One observation leaves exactly 60 distinct two-sided maps: there are 60 choices of u modulo the simultaneous sign, each fixing v uniquely modulo that same sign. With a consistent second observation, surviving u classes form a coset of the centralizer of the relative input r=x_1x_0⁻¹ modulo the center.

**Proof.** Given one solution u_*, another u satisfies the relative equation precisely when u_*⁻¹u commutes with r. For several observations it must commute with all their relative inputs. Conversely any such centralizer element generates a solution. Taking the quotient by ±1 gives the map count. ∎

### Unique identification by two noncommuting relatives

If r=x_1x_0⁻¹ and s=x_2x_0⁻¹ do not commute, their imaginary parts are nonzero and not parallel. The joint centralizer in real quaternions consists only of real scalars: if q=A+U and r=B+V then qr−rq=2U×V, using imaginary-vector coordinates. Commutation with both r and s forces U=0. Intersect with G to obtain ±1. The candidate set has exactly one map.

Thus three noiseless, consistent observations with noncommuting relatives are sufficient. They are not necessary in every restricted subfamily; nor does every arbitrary triple suffice. Noise, operator changes and observations not in the stated domain invalidate the unique-identification conclusion.

### Conjugation-only specialization

For y=uxu⁻¹ with x,y∈E, the original exact carrier census verifies that each of 144 possible input-output constraints has five distinct conjugation solutions. A second consistent observation from a nonparallel imaginary direction leaves exactly one solution by the joint-centralizer proof. Equivalently, a uniform prior on the 60 conjugation actions leaves log₂5 bits of candidate uncertainty after one such observation and zero after the second. These are noiseless finite-hypothesis counts, not entropy estimates under an arbitrary data distribution.

## 6. Theorem 4 — moving-frame representation of an identified operator

For a common carrier phase p, write A=a^p, B=b^p and X=AxB. If y=uxv, then the physical output is

$$C^p(y)=(AuA^{-1})X(B^{-1}vB).$$

**Proof.** Substitute X and cancel A⁻¹A and BB⁻¹, giving AuxvB=C^p(y). ∎

Both phase-adjusted factors remain in G. Even if the logical operator is conjugation (v=u⁻¹), the two adjusted factors generally are not mutual inverses because A and B may differ. A naive single-factor physical conjugation need not reproduce the desired logical map. This is a representation invariant, not proof of an integrated phase-evolving training circuit.

## 7. Theorem 5 — sparse exact evidence is equivalent to exhaustive scoring

Let H be the set of 7,200 distinct maps and W a finite FIFO window of arrived labeled observations. For each h∈H define

$$S_h(W)=\sum_{(x,y)\in W}[h(x)=y],$$

where brackets denote the indicator of equality.

For a new observation (x,y), enumerate the 60 left-factor representatives u modulo center and generate the unique matching right factor v=x⁻¹u⁻¹y. This generates exactly the 60 distinct maps satisfying that observation, by Theorems 2 and 3.

**Proof of equivalence.** Start all scores at zero. On insertion of (x,y), increment precisely the scores of the generated maps; all others have indicator zero. On FIFO expiration subtract the corresponding indicators using the saved matching IDs or regenerate them. Each operation changes the sparse-maintained score exactly as the defining sum changes. Induction on insertions and expirations proves equality of all 7,200 scores with exhaustive evaluation. Fixed deterministic tie-breaking consequently produces identical decisions. ∎

The candidate generation count is 60 rather than 7,200 hypotheses per new observation (a factor of 120). This is not a factor-of-120 theorem for time, memory or power: group products, expired-score decrements, index handling and argmax still cost resources, and the tested sparse control maintains a dense 7,200-element score array. Sparse evidence generation does not by itself establish sparse persistent storage.

With fixed label delay ℓ≥1, apply only observations whose label is due before a decision, in logical input order. For the same observations and deterministic selection rule the state is then fixed at every matched prediction version. This follows by induction using the score recurrence. The experiments below use offline causal replay, not a physical asynchronous feedback transport.

## 8. Recorded interaction-feature experiment (v0.9)

The data consist of two synthetic next-symbol tasks. Given newest and third-newest edge IDs i,j, the clean modular teacher emits (i+j) mod 12; the geometric teacher emits the edge ID of xyx⁻¹. A seeded random replacement branch occurs with probability 0.1 (it may coincidentally agree with the clean output). Seeds 81,29,47 each supply 1,200 prequential training decisions then 600 frozen chronological test decisions per task. Feedback lag is eight; only feedback due during training updates the weights. Test windows may overlap the training input history. The relevant pair positions and feature families are supplied, not inferred.

The geometric readout uses a multiclass perceptron with one quaternion weight per class per feature. For a mistake at prior version h, add each feature from h to its true-class weight and subtract it from the emitted wrong-class weight. Predict by largest sum of exact quaternion inner products, lowest class index on ties. Weights remain in the additive integer span of G. Dot-product numerators are computed in golden pairs with a common denominator four. Sign is determined exactly from u+v√5, where u=2A+B, v=B for numerator A+Bφ: when signs oppose compare u² and 5v². The benchmark uses NumPy int64 coefficient sums and Python-integer sign comparisons, not a bounded-width silicon implementation; no general overflow guarantee follows from finite observed values.

The categorical control counts delayed labels for each supplied ordered pair, backs off to global frequencies, and uses the same freeze and tie rule. Dense pair counts would require 144×12 counters plus global counts, but the actual sparse Python representation was not measured.

| Feature/readout | Modular frozen correct /1800 | Geometric frozen correct /1800 | Weight coefficients |
|---|---:|---:|---:|
| Four independent letters | 162 | 277 | 384 |
| Letters + forward/reverse product | 201 | 523 | 576 |
| Letters + products + conjugation | 200 | 967 | 672 |
| Conjugation only | 159 | 1346 | 96 |
| Categorical pair counts | 1618 | 1625 | Not comparable |

The geometric task's conjugation-only result is 74.78% versus 15.39% for independent letters; the pair-count control obtains 90.28%. The modular task illustrates that the same feature need not help on another target. The conjugation-only model has one quarter of the weight coefficient count of the four-letter model (96 versus 384; hypothetical 12-bit payloads 144 versus 576 bytes). Feature generation, context, transport, metadata and arithmetic widths are excluded; no total memory advantage is established.

The source reports 18,000 frozen test decisions across five learners, two tasks and three seeds, representing 3,600 shared test positions per learner. Features were precomputed from raw symbols to isolate expressivity. This is not an integrated streaming or dynamic-memory experiment. The conjugation feature is deliberately aligned with its synthetic teacher; a known-rule readout needs no training for clean labels.

## 9. Recorded conjugation specialist recall experiment (v0.18)

The learner knows the 60-action conjugation family but not the current operator, rule-change times or current label. It retains at most two discovered operator IDs, scores retained actions on the last eight due observations, and may search all 60 on the last sixteen when no retained score exceeds four or when empty, with at least eight events between searches. Admit a candidate when it has at least twelve matches and a margin of two; evict the least recently selected when full. These are experimental choices, not carrier necessities. The exhaustive comparator incrementally maintains all 60 last-sixteen scores. Both use exact precomputed conjugation matrices, not a physical native carrier allocation.

The source reports 144 single-constraint checks, 3,600 consistent nonparallel pair checks over the 60 actions, 720 direct matrix-output comparisons and 3,600 moving-frame checks across five phases. All passed. The replay used three seeds 109,113,127, two or three recurrent rules, 10% random replacement probability, regular 256-event or irregular 128–384-event blocks, and lags eight or thirty-two. The report records 80,188 prediction decisions across both methods and lag settings, 20,047 distinct input positions. No final feedback drain.

Selected aggregate results (counts are across the three seeds for each row):

| Rules / blocks / lag | Full correct | Recall correct | Total positions | Full counted applications | Recall counted applications |
|---|---:|---:|---:|---:|---:|
| 2 / irregular / 8 | 5580 | 5593 | 6478 | 393718 | 130169 |
| 2 / irregular / 32 | 5111 | 5117 | 6478 | 389398 | 128945 |
| 3 / irregular / 8 | 6391 | 6194 | 7425 | 451485 | 184668 |
| 3 / irregular / 32 | 5835 | 5649 | 7425 | 447165 | 183444 |

For two irregular rules with lag eight, recall and full accuracy were 86.34% and 86.14%, respectively, and the recall method used 66.94% fewer counted operator-observation/output applications. In the first 32 positions of recurring blocks after the first two, recall obtained 348/576 versus 285/576. With lag thirty-two both obtained 51/576 in that interval: no new-regime feedback is yet available. With three rules and two slots, sixteen replacements across seeds accompanied lower recall accuracy and poorer early recovery. This is a capacity negative control. Counts exclude matrix construction, buffering and other overhead; they are not runtime measurements.

## 10. Recorded two-sided identification and sparse-control experiment (v0.19)

The exact Hamilton carrier generates a 120×120 product table and a 60×120 conjugation table. This is a table-assisted verification control, not the table-free native runtime architecture. The recorded centralizer census for all relative inputs was:

| Candidate count modulo center | Number of relative vertices |
|---:|---:|
| 2 | 30 |
| 3 | 40 |
| 5 | 48 |
| 60 | 2 |

All 7,021 unordered distinct nonidentity relative pairs (including central −1) gave joint centralizer counts 1, 2, 3, 5 with frequencies 6,660, 45, 100, 216, respectively. The source tested one seeded random observation triple per each of the 7,200 maps and compared the entire factorized candidate set to brute force. The sets agreed and the true map was retained in every reported test. This is exhaustive over map identities but not over all possible observation triples.

The replay uses three seeds 131,137,139, three generated two-sided operators per seed, 1,536 events per seed, 256-event blocks over two recurrent cycles, zero or 10% random replacement and feedback lag eight or thirty-two. The retained-operator learner scores its banks on the last twelve due observations. It searches when no retained score reaches eight and the event index is divisible by four, generates candidates from all 66 anchor pairs, admits a unique top candidate with at least eight matches, and retains all discovered maps. It enforces no fixed bank capacity. The full control maintains all 7,200 rolling match scores; the sparse control derives the exact 60 matching maps per due observation and checks the entire score array against the full control after every update. Both controls thus use the same decisions. No regime identity is supplied to the learner. No prediction is credited to recall before first discovery.

| Replacement probability | Lag | Recall correct /4608 | Full/sparse correct /4608 | Recall counted checks | Exhaustive counted checks | Sparse candidate/output count |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 4329 | 4379 | 265860 | 33009408 | 279648 |
| 0 | 32 | 3897 | 3947 | 263196 | 32491008 | 275328 |
| 0.1 | 8 | 3878 | 3921 | 336600 | 33009408 | 279648 |
| 0.1 | 32 | 3487 | 3532 | 333936 | 32491008 | 275328 |

The source reports 36,864 decisions counting the recall and shared full/sparse prediction streams across configurations. All runs ended with three retained operators. At replacement probability 0.1 and lag eight, recall accuracy was 84.16% and full/sparse accuracy 85.09%. Recall used 98.98% fewer counted checks than exhaustive scoring, yet approximately 20.37% **more** than the stronger sparse candidate/output count. This adverse control is essential: exhaustive enumeration is not the best exact comparison.

The counted operations differ: recall charges candidate comparisons from anchor pairs and scoring applications; exhaustive charges one match per hypothesis per feedback; sparse charges one generated matching ID plus outputs, excluding decrements, argmax and group-product work. Thus neither the favorable comparison nor the adverse comparison alone measures time, memory or energy. Sparse retains 7,200 score slots plus up to twelve lists of 60 matching IDs; recall retains observations, discovered IDs and temporary candidate sets. Actual physical cost remains open.

## 11. Reproduction and provenance

From the AI directory, Python 3 with NumPy installed is required for these three scripts:

```sh
python3 verification/iam_stream_interaction_v09.py
python3 verification/iam_stream_recall_v18.py
python3 verification/iam_stream_compose_v19.py
```

The public files are unchanged source copies from development revision 214b3dfcba9fd311d4d6fd3004bc84d21237b331. Their dependencies v0.1, v0.3–v0.6 and v0.8 are present in the same verification directory and were checked against that revision.

| Source | Original Git blob SHA |
|---|---|
| [Interaction v0.9](verification/iam_stream_interaction_v09.py) | 0c13a6fee71d38bf0b36abd72962dbc2c275c343 |
| [Recall v0.18](verification/iam_stream_recall_v18.py) | 48cd4cdbd530ef8fa14924cb42b9eaf01bd8f34b |
| [Compose v0.19](verification/iam_stream_compose_v19.py) | 2a95d0714ec53e36ab17c0b54965f87a396b2243 |

Original dated research: [v0.9 interaction results](https://github.com/KromeMint/icosian-lattice-computer/blob/4ab5040de2f7b274af84459b38888e6681d94f1c/research/streaming_substrate/V09_INTERACTION_RESULTS.md), [v0.18 specialist recall](https://github.com/KromeMint/icosian-lattice-computer/blob/b1be47885cc7df6ae11ed6a7b49119d6039b7e2b/research/streaming_substrate/V18_RECALL_RESULTS.md), [v0.19 two-sided identification](https://github.com/KromeMint/icosian-lattice-computer/blob/214b3dfcba9fd311d4d6fd3004bc84d21237b331/research/streaming_substrate/V19_COMPOSE_RESULTS.md), dated 15 December 2026. Numerical results are transcribed from those recorded runs; no independent publication-date rerun is claimed. The collision-fiber and sparse-score equivalence statements are supplied with explicit general proofs here.

## 12. Conclusion and boundaries

Native interaction features can make a target identifiable without retaining a full input history, but sufficiency depends on the target. An unknown two-sided carrier operator can be recovered exactly from a small number of suitable noiseless observations, and exact sparse evidence generation sharply reduces the hypothesis count per observation. These results distinguish learning a feature-weight readout, learning an operator identity and learning a general unknown rule. They do not establish arbitrary semantic inference or superiority over conventional AI.

The preprint gathers three scoped experiments, not every intermediate research revision. Selective activation, bounded orientation updates, resident child models, and recursively nested adaptive weights are separate research subjects. In particular, identifying or composing operators is not yet a theorem of weights inside weights. That later publication must establish the actual nested state, internal adaptation, evaluation and closure.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
