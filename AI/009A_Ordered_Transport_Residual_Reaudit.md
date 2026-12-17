# IAM-AI-009A — Ordered transport residual re-audit of synthetic prediction

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Publication-stage correction of scope, with new executed evidence.** AI-assisted, not peer reviewed. The original AI-009 integration result remains unchanged; it is not a test of the full IAM holonomic learning mechanism.

> **Publication scope note (17 December 2026):** This is a supporting mathematical reference developed during preparation of the public series. It is not the recovered original IAM holonomic learning law, its native recursive weight representation, or a benchmark of that law. For the existing original carrier-derived String relationships and native state/closure evidence, see [AI-010 v2.0](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md). The experiments and proofs below are retained without promoting their chosen topology or update rule to an original architectural requirement.

> **Archive status:** Retained as an editorial experiment, not a principal native IAM preprint. References to the selector and host integration in AI-008/009 refer to their archived v1 versions ([008](verification/editorial/008_Recursive_Selector_Reference_v1.md), [009](verification/editorial/009_Integrated_Host_Reference_v1.md)). The current numbered preprints are source-grounded v2 replacements.

## 1. Why the original benchmark was insufficient

The author requested a re-audit of the zero-correct synthetic prediction result in AI-009, specifically questioning whether a conventional predictive readout was being tested against a holonomic method. The original public source was fetched at Git blob 881e6c603f15e4a61bbdd5de5532605c5816ace2 and independently rerun during this audit. All five profiles again gave 0/180 correct before feedback.

The original target is the ordered product y=x_0 x_2, where x_0 and x_2 are newest and third-newest contextual quaternions. Its tested learner is the AI-008 recursive selector with **vertex-valued payload leaves**. The internal weights determine which stored vertex is emitted; they do not apply a learned ordered operation to the current operands. A depth-d frozen selector has at most 2^d reachable output leaves (the selector subtree is never itself emitted at that node). This follows by induction: the depth-zero leaf has one possible output, and each positive-depth output is drawn from one of two payload subtrees. At depth three, the output range has at most eight distinct vertices. The product target on unrestricted inputs has all 120 possible outputs: take x_2=1 and vary x_0. Thus the original frozen selector cannot represent the entire product function at this depth. With independent uniform operands the output-range bound alone limits its possible accuracy to at most 8/120, since the product is uniform. That distributional bound is not an asserted empirical distribution for the seeded original stream.

The exact signed-output comparison is a legitimate task measure; the mismatch is in what the learner represents and how it adapts. The 0/180 is a valid negative result for that selector implementation, not evidence against ordered holonomic learning or the IAM architecture as a whole. The independent tests of transport, causal cuts, recursive local correction and stale-generation rejection in AI-009 remain valid within their stated scope.

## 2. Native ordered residual instead of stored output

Let G=2I be the 120 signed unit quaternions, using exact golden coefficient pairs and Hamilton multiplication as defined in AI-009. Every element is invertible, with inverse given by quaternion conjugation. Retain the order and sign of the contextual operands.

Use the supplied hypothesis family

$$F_{i,j,w}(x)=x_i w x_j,\qquad i,j\in\{0,1,2\},\ i\ne j,\ w\in G.$$

The learner is not supplied the correct ordered pair or intervening factor. There are six ordered choices and 120 possible factors per choice. This is a deliberately restricted operator family that contains the original synthetic teacher. It is not a general unknown program family.

**Theorem — exact inverse residual identification.** For any observed context x and target y, a fixed ordered pair (i,j) admits exactly one factor,

$$w_{ij}=x_i^{-1} y x_j^{-1}.$$

Proof: left multiply the target equation by x_i^-1 and right multiply by x_j^-1. Conversely substitute the expression into x_i w x_j and cancel. Thus each observation determines at most six consistent candidates over the family, and exactly six when considered alone as labeled pair-factor hypotheses. For multiple consistent observations a candidate survives if and only if its residual is identical at every observation. Maintain one residual and an alive flag per ordered pair; initialize on its first observation, and remove it on mismatch. Induction proves that the surviving candidates are precisely the intersection of the observation constraints. If one survives, its factor and pair are identified within the family. No gradient descent, output-label frequency table, enumeration of all 720 factors per feedback, or floating-point normalization is required. The no-noise, fixed-rule premise is essential; inconsistent feedback can eliminate the true candidate.

**Signed noncommutative control.** For noncommuting operands a reversed product can differ even when the scalar part and unordered operands agree. A pure orthogonal pair i,j has ij=k and ji=-k; the signed commutator iji^-1j^-1=-1. Therefore unsigned endpoint or scalar matching cannot substitute for the full signed operator relation. The new test rejects the reversed ordered-pair candidate in every qualified hidden rule. It also tests antipodal input changes against the corresponding exact output sign.

**Frame law.** For C^p(q)=AqB with A=a^p,B=b^p, common-phase values X=C^p(x_i), W=C^p(w), Z=C^p(x_j) satisfy

$$C^p(x_i w x_j)=X J W J Z,\quad J=B^{-1}A^{-1}.$$

This follows by substitution and adjacent cancellation. The corresponding common-frame inverse residual is W=J^-1 X^-1 C^p(y) Z^-1 J^-1. Independently phased operands must first be aligned to a common phase or decoded; naive multiplication of physical representations is not generally correct. The executed reference uses exact inverse decoding, not a hardware connection. In particular, this algebraic residual is **holonomy-inspired**, not proof that a specific closed geometric IAM path has been realized. The existing native connection research defines the actual quotient-path residual c(g,x)=s(y)^-1 g s(x), whose ordered products telescope along a path; signed stabilizer returns can be nontrivial even at the same endpoint. This audit preserves the same ordered signed algebraic principle but does not implement the full section, native diamonds, orthogonal clocks or center-origin event dependencies.

## 3. Same-stream re-audit

The original input generator (seed 91), 180 inputs, three rolling suffix stages, target formula, warmup, feedback lag eight, five FIFO schedules, two slots, births at output indices 0 and 40, replacement at 80, odd/even routing, generation tags and final feedback drain are preserved. The only learning mechanism replaced is the output selector by the six-pair residual bank. The default before identification uses the first live pair with identity factor. The correct pair is not privileged in the ordering. A model inherits its parent's candidate state on birth. A label becomes available to the learner only at its due version. Phase transport and model lifecycle remain host simulations. Exact output equality is the same metric as in AI-009.

| Measure | Original recursive selector (rerun) | Ordered residual learner |
|---|---:|---:|
| Correct before feedback /180 | 0 | 172 |
| Correct from output index 10 through 179 | 0 | 170/170 |
| First unique identified rule, zero-based output index | Not applicable | 10 |
| Logical parameter/residual writes | 176 | 6 |
| Candidate eliminations | Not applicable | 5 |
| Candidate residual tests | Not applicable | 187 |
| Stale-generation feedback rejected | 4 | 4 |
| Context checks per schedule | 540 | 540 |

All five ordered-residual runs agree on emitted outputs, handles, identification status, candidate logical states and final drained state. There are 720 cross-schedule output comparisons and 7,680 corresponding candidate-state comparisons. Peak outstanding windows are unchanged, and at most eight feedback records remain pending. The first unique candidate occurs after three due observations, including the identity-padded warmup; final live models both retain (i,j)=(0,2), w=1. The learner produces a correct guess at index zero before any feedback, another at index nine while the rule is still ambiguous, and every output from index ten onward is correct. All 180 outputs, including startup mistakes, are included: 172/180=95.56%.

Six factor writes and five flag changes are not the same cost as 176 selector leaf writes. The residual reference stores six quaternion factors and seen/alive flags per model rather than 27 selector leaves; both carry other state and use different computation. The change is a representation and algorithm comparison on a known structured family, not an equal-capacity universal learning benchmark. All phase movement is materialized; the 720 event count per schedule does not measure throughput.

## 4. Hidden operator family and held-out controls

In a separate qualification test, exhaust all six ordered position pairs and all 120 intervening signed factors. Each teacher is unknown to the learner, which receives only its context and output during calibration. Use a common seeded pool of eight training contexts; stop calibration once a unique candidate survives. Freeze state and test on 32 additional seeded contexts, none used for calibration. No target label is used to modify the model during held-out evaluation. Each context is also tested with one operand replaced by its antipode, checking the predicted output flips accordingly. The correct ordered pair and factor are independently checked against the hidden teacher.

| Qualification | Actual result |
|---|---:|
| Hidden labeled pair/factor cases | 720 |
| Exactly identified | 720/720 |
| Cases requiring two observations | 696 |
| Cases requiring three observations | 20 |
| Cases requiring four observations | 4 |
| Maximum calibration observations in this test | 4 |
| Total calibration observations | 1,468 |
| Frozen held-out predictions | 23,040/23,040 |
| Antipodal output checks | 23,040/23,040 |
| Reversed-order candidate rejected | 720/720 |

The maximum four is an observed bound for this fixed context pool, not a universal sample bound. Some arbitrarily long degenerate histories cannot distinguish order; for example commuting operands can preserve ambiguity. The held-out contexts are shared across teachers, so these are not 23,040 independent random trials. The result establishes identification and extrapolation within a supplied noiseless finite family, not open-ended generalization, noise robustness or superiority over an equivalent conventional symbolic solver. A baseline given the teacher's exact rule can predict without calibration.

## 5. Reproduction, historical context and publication correction

New executed source: [verify_009_holonomic_reaudit.js](verification/verify_009_holonomic_reaudit.js). [Recorded results, including the unchanged original rerun](verification/verify_009_holonomic_reaudit_results.json).

```sh
node verification/verify_009_integrated_reference.js
node verification/verify_009_holonomic_reaudit.js
```

The new reference reuses exact arithmetic and the original deterministic stream/event structure; it is an additional test, not a rewrite of the original source. The historical mathematical basis includes [Native holonomy connection and curvature/axial decomposition](https://github.com/KromeMint/Math/blob/2af3439fe3b3286d40eb21a3892a6e28d2d036d6/IAM_Geometric_Observations/Research_2026-12-08/IAM_Native_Holonomy_Connection.md), [Signed holonomy, divergence and causal history](https://github.com/KromeMint/Math/blob/2af3439fe3b3286d40eb21a3892a6e28d2d036d6/research/randomness/2026-12-15_RND-02_signed_holonomy_stabilizers.md), and the [center-origin correction](https://github.com/KromeMint/Math/blob/2af3439fe3b3286d40eb21a3892a6e28d2d036d6/research/randomness/2026-12-15_RND-09A_causal_origin_correction.md). These development links may not be accessible publicly. No original development repository has been modified.

The original AI-009 negative predictive result must be interpreted narrowly. Its vertex-selector reference and the new ordered-operator learner answer different mathematical questions. The new audit confirms that preserving the native ordered operation rather than memorizing output vertices can resolve the specific synthetic task with exact inverse comparisons and sparse evidence. It does not recover the original detailed nested-weight mechanism, implement the full IAM holonomy connection or establish autonomous physical learning. A future benchmark must use the native path/return specification, include orthogonal and signed clock states, distinguish candidate priors from acquired operator state, and charge all actual transport and memory costs.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
