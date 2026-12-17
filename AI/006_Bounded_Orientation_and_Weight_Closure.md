# IAM-AI-006 — Bounded orientation, golden weight closure and complementary adaptive banks

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted; not peer reviewed. Exact proofs under stated premises and previously executed synthetic replay results. No physical AI implementation, general convergence advantage or language-model performance is asserted.

**Native-scope clarification (17 December 2026).** The dual-embedding bound and orientation identities are mathematical results. Additive, rotational and complementary-bank update policies are historical controls, not a derivation of original recursive weight-within-weight dynamics. See [AI-008](008_Recursive_Nested_Adaptive_Weights.md), [AI-009](009_Integrated_Continuous_AI_Architecture.md) and [AI-010](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md) for the original native foundations and the remaining qualification boundary.

## Abstract

An additive golden-quaternion weight may remain algebraically exact while its integer coefficients grow without bound. We distinguish algebraic closure, bounded representation and adaptive expressivity on the IAM carrier. By constraining quaternion norms in both real embeddings of the golden field, we derive explicit finite coefficient bounds invariant under the two-sided carrier tick. We prove a bounded paired-update rule, a finite-orbit orientation update with nondecreasing feedback-example margin, and the collapse of additively combined moving weight banks to one effective linear weight. Three recorded experiments compare bounded additive, rotational, hybrid and complementary-bank learners. Rotation preserves a small alphabet but reduces predictive accuracy; splitting weights across two banks improves over a smaller single bank but loses to single-bank controls of equal aggregate radius and equal hypothetical payload. These negative controls distinguish meaningful recursive adaptive weights from mere accumulation of additional banks.

## 1. Native arithmetic and carrier

Let φ=(1+√5)/2 and ψ=1−φ=(1−√5)/2. Both satisfy t²=t+1. Define the golden integer ring R=Z[φ]; write its elements as integer pairs (A,B), representing A+Bφ. Multiplication is

$$(A,B)(D,E)=(AD+BE,AE+BD+BE).$$

The second real embedding σ maps φ to ψ, so σ(A+Bφ)=A+Bψ; it preserves sums and products. Apply σ coordinatewise to quaternions, using Hamilton multiplication with i²=j²=k²=ijk=−1, ij=k, jk=i, ki=j and opposite products negated. Thus σ also respects quaternion multiplication and commutes with quaternion conjugation.

Let G=2I be the established binary icosahedral group of 120 unit quaternions at the vertices of the regular 600-cell. Its explicit enumeration consists of the eight signed coordinate units, the sixteen points (±1,±1,±1,±1)/2, and the 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2 with independent signs. The group property is a premise, not a new classification theorem. Let M be the additive integer span of G. Every q∈M has four coordinates (A_r+B_rφ)/2 with integer numerator coefficients. This expression is unique because φ is irrational.

Choose a,b∈G of orders five and six respectively, and set C(q)=aqb. For every integer p, C^p(q)=a^pqb^p by associativity and inversion. The unique order-two quaternion is −1, because q²=1 implies (q−1)(q+1)=0 in the real division algebra. Consequently b³=−1 and

$$C^{15}(q)=-q,\qquad C^{30}(q)=q.$$

Both left and right multiplication by members of G permute G and extend linearly to bijections of M. Therefore C^p preserves the module, including zero; additive weights need not be vertices themselves. All algebraic operations below are exact. Neither this module closure nor the finite clock period alone provides a finite bound on weight magnitudes.

## 2. Theorem 1 — dual-embedding norm invariance and bounded coefficients

For a quaternion q in M, define the two squared norms

$$N_+(q)=\sum_{r=0}^3 q_r^2,\qquad N_-(q)=\sum_{r=0}^3 \sigma(q_r)^2.$$

These are ordinary real Euclidean squared norms in the respective embeddings. Let B_ρ be the subset of M for which both norms are at most ρ², with ρ≥0.

**Invariance.** For every integer p, C^p maps B_ρ bijectively onto itself.

**Proof.** The quaternion identity q conjugate(q)=Σ_r q_r² implies multiplicativity of the squared norm. For a,b∈G their squared norms equal one as exact golden-field identities. Applying σ preserves those identities, so σ(a),σ(b) are also unit quaternions. Consequently left and right multiplication by their respective powers preserve norms in both embeddings. The inverse tick preserves the same bounds, proving bijectivity. No premise that σ permutes G is required. ∎

**Coefficient bound.** For any stored coordinate (A+Bφ)/2 of q∈B_ρ,

$$|B|\le \frac{4\rho}{\sqrt5},\qquad |A|\le 2\rho.$$

**Proof.** Let U=A+Bφ and V=A+Bψ. The respective norm bounds imply |U|≤2ρ and |V|≤2ρ. Since φ−ψ=√5,

$$B=\frac{U-V}{\sqrt5},\qquad A=\frac{\phi V-\psi U}{\sqrt5}.$$

The triangle inequality proves the bound on B. Since φ>0, ψ<0 and φ+|ψ|=√5, the second identity gives |A|≤2ρ. ∎

Both absolute coefficients are therefore at most 2ρ. B_ρ is finite: as a coarse coordinate-wise upper bound there are at most (2 floor(2ρ)+1)^8 possible coefficient tuples, including some that do not satisfy the norm tests or lie in M. For integer ρ=8 the coefficient bound is 16, and signed six-bit integers suffice for the stored coefficients (five-bit signed values do not include +16). For ρ=16 and ρ=1023, sufficient widths are seven and twelve bits respectively.

The second embedding is essential to this proof. The first real value alone does not bound golden numerator coefficients uniformly. For example, φ⁻ⁿ=(φ−1)^n belongs to R and tends to zero, while its conjugate ψ⁻ⁿ has unbounded absolute value. Even the module M contains R in its scalar coordinate: G contains 1 and contains vertices with real component φ/2, so adding such a vertex to its quaternion conjugate yields φ. This gives a sequence in M with small first-embedding norm and unbounded coefficient size. The second embedding rules out this cancellation mechanism.

### Exact admissibility test

For q with numerator coefficients (A_r,B_r), expand

$$4N_+(q)=U+V\phi,$$

where U=Σ_r(A_r²+B_r²) and V=Σ_r(2A_rB_r+B_r²). The conjugate squared norm has numerator U+Vψ=(U+V)−Vφ. Hence membership in B_ρ is decided exactly by the signs of

$$(U-4\rho^2)+V\phi,\quad (U+V-4\rho^2)-V\phi.$$

For integer radius these are golden integer pairs. To decide the sign of A+Bφ put u=2A+B and v=B. If u=0 use sign(v); if v=0 or both nonzero signs agree use sign(u); otherwise use sign(u) times sign(u²−5v²). The last comparison follows by comparing magnitudes of u and v√5; a nonzero integer pair cannot cancel exactly in the opposite-sign case. The verifier uses this procedure, with NumPy int64 sums and Python-integer sign evaluation. The exact mathematical bound is on stored weights only; product, sum, transport and comparison intermediates need their own hardware-width audit.

## 3. Theorem 2 — bounded paired correction and phase-consistent scoring

Let x_j∈G be the components of a contextual feature tuple (j indexes the quaternion features in one expert), and let w_(c,j)∈B_ρ be the weights of class c. The class score is

$$s_c(x)=\sum_j\langle x_j,w_{c,j}\rangle,$$

using the real Euclidean quaternion inner product. Predict the largest score, with lowest-index ties.

If the emitted class z differs from the later received true class y, propose w_(y,j)+x_j and w_(z,j)−x_j for each j. Accept the entire paired correction only if every proposed quaternion lies in B_ρ. Otherwise preserve all existing weights.

**Proof of bounded closure.** Zero initialization lies in B_ρ. Every accepted weight satisfies the norm tests and remains in M by addition or subtraction of a group vertex. Rejected weights retain their bounds. Idle ticks preserve B_ρ by Theorem 1. Induction over updates and ticks proves the coefficient bound for all stored weights under exact implementation. ∎

**Proof of phase consistency.** Left and right multiplication by unit quaternions are linear norm-preserving maps in the first embedding, hence inner-product preserving by polarization. When W=C^p(w) is the stored weight and X=C^p(x) is the aligned feature, 〈X,W〉=〈x,w〉 and W±X=C^p(w±x). The admissibility decision is unchanged by phase transport by Theorem 1. Thus moving and stationary executions with the same ordered feature/feedback stream, initial weights, gate decisions and deterministic tie rule produce equal logical scores, decisions and accepted or rejected updates. If a gate uses only previous due feedback and phase-invariant scores, its decisions also agree by induction. ∎

For additive updates the sum over class weights at each feature position is preserved (the same feature is added and subtracted); rejection is a no-op. The margin of y against z on the feedback feature increases by 2Σ_j||x_j||² for an accepted correction, and stays unchanged for a rejection. This is a property of the particular feedback example at update time, not convergence or improvement on future predictions.

The protocol applies delayed feedback in logical version order before scoring the current example. It retains the emitted decisions and features needed by each update. A missing label must stall the due update or trigger a separately specified policy. The tested replay provides labels with a fixed delay from a generated stimulus; it does not implement autonomous native feedback transport.

## 4. Theorem 3 — finite-orbit orientation adaptation

The tick admits two pure-sided powers:

$$C^6(q)=aq,\qquad C^5(q)=qb^{-1},$$

since a has order five and b order six. Consider the candidate set of orientations

$$\mathcal O(w)=\{C^k(w):k\in(0,6,-6,5,-5)\}.$$

The list includes the identity first. For a wrong prediction z and true class y, replace each nonzero true-class weight by the candidate maximizing its dot product with the current feedback feature; replace each nonzero wrong-class weight by the candidate minimizing that dot product. Keep earliest ties. When a relevant weight is zero initialize it to +x_j for the true class and −x_j for the wrong class.

**Proof of boundedness and covariance.** Every candidate preserves both norms and belongs to M by Theorem 1. Initialization uses a signed unit vertex, so both norms equal one. Under pure rotation starting from zero, all weights therefore lie in G∪{0}; all numerator coefficients have absolute value at most two by explicit enumeration of G. Signed three-bit coefficients suffice. If ρ≥1, both initialization and nonzero rotation are admissible in B_ρ. Each candidate commutes with phase advance because both are powers of C. Phase-aligned scores are identical by Theorem 2, and deterministic tie selection gives the same candidate index in any phase. Zero initialization is also equivariant by linearity. ∎

**Proof of the feedback-margin invariant.** For each nonzero weight, the identity candidate is available. The selected true-class contribution cannot decrease and the selected wrong-class contribution cannot increase. For zero initialization the true-class score changes from zero to ||x_j||² and the wrong-class score from zero to −||x_j||². Summing across features proves that the true-minus-wrong score on the feedback example cannot decrease. The hybrid rule first tries the bounded paired additive update; if rejected, it uses the above rotation alternative. Both cases satisfy this margin property. ∎

This does not guarantee that the true class overtakes the wrong class or any other class. For a nonzero quaternion q, its C orbit has exactly thirty distinct points: if C^k(q)=q then q⁻¹a^kq=b⁻ᵏ, an element whose order divides both five and six, hence identity; both five and six divide k. In the pure-rotation learner each initialized weight remains in its own thirty-point orbit thereafter. It can change orientation but not magnitude, or move between distinct orbits. The overall zero-or-vertex alphabet has 121 possibilities; an abstract alphabet code would need seven bits per weight, but this code and its access costs are not implemented. Three-bit numerator limbs require 24 bits per quaternion. Orientation updates do not in general conserve the additive sum over class weights, unlike paired additive updates.

## 5. Theorem 4 — complementary bank collapse and its boundary

Suppose two banks contain logical weights u and v with respective phases p and r, encoded as U=C^p(u) and V=C^r(v). Align the second bank into the first phase and add:

$$W=U+C^{p-r}(V)=C^p(u+v).$$

Then 〈C^p(x),W〉=〈x,u+v〉. For u,v∈B_ρ, their sum lies in B_(2ρ).

**Proof.** The expression for W follows from composition of powers and linearity. Inner-product invariance gives the score identity. The triangle inequality for the quaternion norm in each real embedding gives a bound 2ρ in both. ∎

Thus the tested two-bank readout is exactly equivalent, at each causal cut, to a single effective weight of radius 2ρ. Splitting does not create a new linear decision function that could not be represented by such a single weight. It may change update feasibility, storage organization and the trajectory through effective weights. The converse claim that every single radius-2ρ weight can be split into two admissible module elements is not needed or asserted.

The tested bank rule chooses the first feasible bank for each true and wrong class independently, and commits only if both classes have feasible candidates. Each bank remains bounded and the effective paired class correction is identical to the ordinary additive correction whenever accepted. Consequently the effective sum over class weights is conserved. The individual banks may follow different histories; the proof establishes the effective weight relation, not equality of all possible allocations.

For any finite hierarchy consisting solely of phase-aligned sums, repeated application of the same identity flattens the hierarchy to a sum of its leaf weights. This follows by induction on the depth. Therefore merely putting banks inside banks under an additive readout is insufficient to establish genuinely recursive adaptive weights with new expressivity. Such an architecture needs a separately defined internal evaluation/update mechanism, potentially conditional on context or internal state, and proofs of its closure, causality, termination and resource costs. This observation is a necessary distinction for the later nested-weight preprint, not a negative claim about all recursive architectures.

## 6. Experimental construction

The three original research experiments dated 15 December 2026 use the twelve edge vertices of G with real coordinate φ/2. A deterministic seed generates an exogenous stream of edge IDs. The newest and third-newest input form an ordered pair x,y. The synthetic teacher switches cyclically among forward conjugation xyx⁻¹, reverse conjugation yxy⁻¹, and addition of the numerical IDs modulo twelve. Irregular regime durations are generated in the range 160–800 input events. A 10% random replacement branch can produce a uniformly sampled label, possibly coinciding with the clean target. Seeds 101,103,107 and lag eight are shared across experiments; the prefixes differ in length and overlap. The learner is not given regime changes or current labels for selection; the candidate feature families and pair positions are supplied.

The four geometric experts use the raw ordered pair, forward/reverse products together, forward conjugation and reverse conjugation. Each has twelve classes with either two quaternion features or one. Total weight count is 12(2+2+1+1)=72 quaternions, each with eight golden numerator coefficients. The gate compares recent paired probe accuracy, preferring fewer weight coefficients and then lower expert index on ties. A probe activates all four experts; otherwise only the chosen expert is evaluated. Feedback is applied only when due; the recorded tests do not drain the final eight pending items.

The bounded replay uses activation periods 1,4,8 with a periodic or error-triggered policy. One exploration credit arrives each input; a probe costs P credits, stored credit is capped at 4P and excess is discarded. Conservation P times probes plus stored plus discarded credits equals number of processed inputs by induction on these operations. This is a model accounting identity, not a native physical clock derivation.

For moving-frame verification the code precomputes thirty exact linear phase matrices and uses NumPy int64. Stationary and moving variants process identical stimuli, feedback rules and gate policies. Model phases advance according to chosen expert-dependent schedules; complementary banks use p and 2p. No actual autonomous physical phase circuit, child-model integration or silicon memory/energy measurement is included.

## 7. Recorded v0.14 bounded additive results

The radius is eight in both embeddings. The original run takes the first 2,048 inputs of each seed, four activation settings and both moving and stationary variants: 24 runs and 49,152 decisions. Twelve paired runs reportedly agree on predictions, operator choices, final logical weights, accepted/rejected counts, activation counts and credits. Maximum observed absolute coefficient was 14, within the proven bound of 16. The earlier frequency learner is an eight-expert signature-count control on the same shortened streams; neither expert count nor payload is matched.

| Activation policy | Bounded weights correct /6144 | Frequency control correct /6144 |
|---|---:|---:|
| Full P1 | 1502 | 4475 |
| Periodic P4 | 1219 | 3875 |
| Error P4 | 1167 | 3895 |
| Error P8 | 1104 | 3403 |

The full bounded learner accepted 13,475 and rejected 6,986 proposed corrections across seeds. Reported full activation feature counts were 24,576 expert evaluations and 24,576 counted quaternion products. Periodic P4 recorded 10,752 evaluations and 14,454 products; error P4 10,752 and 14,682; error P8 8,448 and 12,578. No credits were discarded. Counts exclude scoring, phase matrices, norm tests, oracle and gate costs. Full accuracy was 24.45% versus 72.84% for the frequency control; the bounded learner is not a predictive replacement for that control. The code does not isolate how much of the deficit comes from radius rejection rather than representation, gate or learning rule.

## 8. Recorded v0.15 orientation and hybrid results

Use the first 1,024 inputs of each seed, full activation and identical delay. Three learning rules repeated in moving and stationary frames yield 18 runs, 18,432 decisions and 3,072 distinct stimulus positions within this experiment. The nine pairs reportedly agree on predictions, choices and final logical weights. All divisibility and storage-bound assertions passed.

| Rule | Correct /3072 | Accuracy | Largest observed stored coefficient | Hypothetical weight payload |
|---|---:|---:|---:|---:|
| Bounded additive | 927 | 30.18% | 14 | 432 B |
| Pure rotation | 629 | 20.48% | 2 | 216 B |
| Hybrid | 702 | 22.85% | 14 | 432 B |

Additive rejected 3,227 of 9,872 proposed expert mistake corrections. Hybrid made no change on 33 of 10,375; rotation on 528 of 10,564. These counts describe different events (rejection versus no-change), and are not equivalent performance measures. Despite fewer no-change outcomes and a smaller pure-rotation alphabet, the rotation and hybrid learners were less accurate. Local feedback-margin monotonicity does not imply future predictive success.

The hypothetical packed payload follows from 72 quaternions × eight limbs × six or three bits; actual NumPy storage is int64. No phase transforms, gate state, temporary candidates, feedback buffers or intermediate arithmetic are included.

## 9. Recorded v0.16 complementary-bank results

Use the first 512 inputs of each seed with full activation and lag eight. Compare one radius-eight bank, one radius-sixteen bank, one radius-1023 bank, and two complementary radius-eight banks. These respectively compare the smaller capacity, equal aggregate radius, equal hypothetical coefficient payload and split construction. All four variants are repeated in moving and stationary frames: 24 runs, 12,288 decisions, 1,536 distinct stimulus positions. The twelve paired runs reportedly agree on predictions, choices, final effective logical weights and correction counts; individual bank final states were not independently compared.

| Weight construction | Correct /1536 | Accuracy | Rejected corrections | Payload bytes |
|---|---:|---:|---:|---:|
| Single radius 8 | 406 | 26.43% | 1432 | 432 |
| Single radius 16 | 558 | 36.33% | 291 | 504 |
| Single radius 1023 | 598 | 38.93% | 0 | 864 |
| Two radius-8 banks | 551 | 35.87% | 332 | 864 |

The payload uses the sufficient widths from Theorem 1: 6,7,12, and twice 6 bits per coefficient respectively. It is not measured storage. Two banks outperform the smaller single radius-eight bank, but not the more compact radius-sixteen or the equal-payload radius-1023 control. The test does not establish a retention advantage; only short stream prefixes are used. Feature multiplication counts are equal across variants and phase alignment/addition overhead is excluded. The bank split must not be presented as a new expressive mechanism or a memory/efficiency advantage.

Across v0.14–v0.16 the reports contain 79,872 decisions, but the moving/stationary repeats, alternative rules and overlapping seeded prefixes are not independent statistical samples. These experiments support exact phase consistency and boundedness in the tested models, not generalization or physical AI performance.

## 10. Reproduction and provenance

Run from the public AI directory with Python 3 and NumPy installed:

```sh
python3 verification/iam_stream_bounded_v14.py
python3 verification/iam_stream_rotate_v15.py
python3 verification/iam_stream_complement_v16.py
```

The v0.14 frequency control can be reproduced by calling verification/iam_stream_credit_v13.py's run function with the first 2,048 examples of iam_stream_trigger_v12.stimuli(seed,True), lag 8 and the same period/policy. Earlier source dependencies are provided in the public verification directory. No original research repository is changed.

The following unchanged source files were copied from development revision 891d6024e80edc625896374935f32c461487d561:

| Public source | Original Git blob SHA |
|---|---|
| [Operator v0.10](verification/iam_stream_operator_v10.py) | 96e04e4a59d700d9d9c8a1789907c8df118d13f1 |
| [Sparse v0.11](verification/iam_stream_sparse_v11.py) | f1baf6ae20cf6802ec3c7cbc64f973f4befe15ef |
| [Trigger v0.12](verification/iam_stream_trigger_v12.py) | 536ab4d1516c8445a5fb62a8a2892b3956e45e36 |
| [Credit v0.13](verification/iam_stream_credit_v13.py) | 79e1da9a7ffd1c00664ba29ecef1e3c6a2c5ee17 |
| [Bounded v0.14](verification/iam_stream_bounded_v14.py) | 7ca89846c3aed9b214cfca4ef3fa1099b1153d2b |
| [Rotation v0.15](verification/iam_stream_rotate_v15.py) | 8a04a5ac126443d6f695ccb88267927a6a3150a9 |
| [Complement v0.16](verification/iam_stream_complement_v16.py) | 3ae95068f972e7ee9b6f28c0bf2f7a94887d34a0 |

Original dated records: [v0.14 bounded results](https://github.com/KromeMint/icosian-lattice-computer/blob/d20847c7c43fc637176569e01522ea0edeb0a836/research/streaming_substrate/V14_BOUNDED_RESULTS.md), [v0.15 orientation results](https://github.com/KromeMint/icosian-lattice-computer/blob/0326201163c45b256b1043c4852e0f038de70723/research/streaming_substrate/V15_ROTATION_RESULTS.md), [v0.16 complementary results](https://github.com/KromeMint/icosian-lattice-computer/blob/891d6024e80edc625896374935f32c461487d561/research/streaming_substrate/V16_COMPLEMENT_RESULTS.md). The numerical results are preserved from those records, not independently rerun for publication. The paper supplies the proofs explicitly, including the recursive additive-flattening corollary as a publication-stage extension of the two-bank collapse theorem.

## 11. Conclusion

The two golden embeddings supply a native exact method to constrain stored weight coefficients without floating-point normalization. Bounded paired updates and orientation changes preserve the relevant phase invariants, and a pure-rotation learner inhabits a finite alphabet. Yet boundedness, feedback-margin nondecrease and bank multiplicity do not alone guarantee accuracy, convergence or additional expressivity. The recorded matched-radius and matched-payload controls demonstrate why recursive adaptive weights must be defined through their internal operation and adaptation, rather than merely nesting linear sums.

The next preprint turns to independently verified resident child-model lifecycle and its boundaries. Subsequent work will address genuine recursive nested weights separately, checking existing research lineage before proposing new mechanisms.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
