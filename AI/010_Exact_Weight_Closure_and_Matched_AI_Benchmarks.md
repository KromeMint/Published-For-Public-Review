# IAM-AI-010 — Exact weight closure, balance and matched AI benchmark evidence

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted, not peer reviewed. Final numbered paper of the initial ten-paper AI series. It assembles the recorded training and holonomic benchmarks, supplies standalone mathematical proofs and an independently executed fixed-grid replication, and distinguishes actual arithmetic, modeled execution and hardware evidence. No claim of completed physical AI, general-purpose learning superiority or measured AI energy advantage is made.


**Author-directed nativity clarification — 17 December 2026.** The first-order, dense and matrix-free Gauss–Newton, conjugate-gradient and fixed-grid gradient-update fixtures in this paper are historical arithmetic/optimization comparison experiments. None is the defining IAM holonomic training procedure, even when its arithmetic is exact or its model is reversible. In particular, the 500,000-step budget versus 269 solve-based steps and the 28/35/41 fixed-grid update counts must not be presented as benchmarks of the original native learner. They are retained for provenance and external comparison only. The native research concerns ordered signed carrier histories, interacting clock families, recursive geometric weight relationships, co-resident state evolution and closure under the actual native transition law. The publication-stage references in AI-008/009/009A/009B are scoped constructions and do not replace that original mechanism. Its full transition and recursive adaptation specification and corresponding native benchmark have not been recovered and verified in this publication sequence; the native training performance claim remains unqualified here. Exact arithmetic alone does not establish nativity. No new learning law is introduced by this clarification.

## Abstract

The native IAM AI research uses exact golden arithmetic, reversible group actions, signed comparative relationships and causal state adaptation. We distinguish exact closure of the learned weight from small loss, stationary balance from zero residual, inner-solve iterations from total computational work, and native operator identification from vertex-output prediction. A fresh fixed-grid integer reference independently reproduces a historical golden training fixture: the four golden matrix entries close exactly at update indices 28, 35 and 41 for three of five precision grids; the two coarser grids do not close. Positive Gram minors certify identifiability. Historical matched-seed solve comparisons show 269 and 283 outer steps on one small realizable task against a 500,000-step unsuccessful first-order budget; these are host numerical optimization controls, not measured native AI speedups. Historical inner conjugate-gradient scaling and exact rational solve records are preserved with their finite-range limits. Native signed operator inference and recursive holonomy results are presented separately, including negative controls and incomplete retention. The initial publication series is complete as a documented research record, not as a claim that all implementation or benchmark objectives are solved.

## 1. Native arithmetic and exact closure

Let φ=(1+√5)/2 and ψ=1−φ. Write a golden field element as a+bφ, with rational a,b. Multiplication is

$$(a,b)(c,d)=(ac+bd,ad+bc+bd).$$

The conjugate embedding σ(a+bφ)=a+bψ=(a+b)−bφ is a field automorphism. Hence N(z)=zσ(z)=a²+ab−b² and N(zw)=N(z)N(w), directly by commutativity and multiplicativity of σ. For z≠0, z^-1=σ(z)/N(z); N(φ)=-1. These are exact identities, independent of floating-point approximations.

A golden pair has uniquely defined coefficients because φ is irrational. A zero coefficient residual is therefore an exact equality in the field. Define the coefficient loss for the golden linear fixture as

$$L(W)=\sum_{i,r}\left(A_{ir}^{2}+B_{ir}^{2}\right),\qquad (A_{ir},B_{ir})=(Wx_r-y_r)_i.$$

This is a Euclidean loss in the two-coefficient chart, not the square of the first real embedding. In particular, L=0 if and only if all predicted golden values equal their targets. It is a defined optimization objective and not a native physical action principle.

For one output row, multiply a weight pair (a,b) by an input pair (c,d). The coefficient block of the linear observation is

$$B(c,d)=\begin{pmatrix}c&d\\d&c+d\end{pmatrix}.$$

Stack the two input blocks for each observation into two rows and stack all observations into a matrix B. If y=Bw* and B has full column rank, L(w)=||B(w−w*)||² vanishes only at w=w*. Proof: zero loss gives B(w−w*)=0; full column rank gives trivial kernel. Consequently a verified zero-loss solution for this fixture is not merely an equivalent prediction on its calibration points; it is the unique coefficient matrix for the given linear model.

## 2. Executed exact golden weight recovery

The historical fixture uses eight seeded pairs of input golden values and the target

$$W_*=\begin{pmatrix}1+\phi&\phi\\-1+2\phi&1\end{pmatrix}.$$

Both output rows start at zero. The full-batch coefficient-gradient update uses η=1/40 and coefficient rounding to the nearest multiple of 2^-b, ties to even. For fixed grid D=2^b represent each weight coefficient as integer m/D. Let T=Dw*. The integer recurrence is

$$m_{k+1}=\operatorname{round}_{\mathrm{even}}\left(m_k-\frac{2B^\top B(m_k-T)}{40}\right).$$

This is exactly the historical Fraction implementation's update under the stated representation: the residual numerator is B(m−T), the exact gradient is 2B^T B(m−T)/D, and multiplying the update by D before rounding yields the displayed recurrence. Integer accumulation is associative, so reversing the row-reduction order leaves the recurrence and entire trajectory invariant; induction proves this at every update. Determinism depends on fixed inputs, update sequence, exact intermediate arithmetic and deterministic rounding. Floating-point calculations can also be reproducible with controlled ordering and implementation; the claim here is independence from the reduction order for this exact recurrence.

The fresh independent BigInt reference derives the Gram matrix from the eight original inputs (Python Random(1) fixture):

$$B^\top B=\begin{pmatrix}11&-1&1&-1\\-1&10&-1&0\\1&-1&10&4\\-1&0&4&14\end{pmatrix}.$$

The leading principal minors are 11,109,1071,13079. Positivity gives positive definiteness by Sylvester's criterion, hence full rank. In particular the exact recovery theorem applies.

| Fractional grid bits | First zero loss (update index) | Exact target after 120 updates | Maximum reduced denominator |
|---:|---:|---|---:|
| 8 | Not observed | No | 256 |
| 12 | Not observed | No | 4,096 |
| 16 | 28 | Yes | 65,536 |
| 20 | 35 | Yes | 1,048,576 |
| 24 | 41 | Yes | 16,777,216 |

All five forward/reversed reduction trajectories matched exactly in the new executable. Index zero is the initial state, so index 35 denotes 35 completed updates. The historical 60-update repeat at 20 bits also matched and ended with denominator one. The new reference confirms the historical reported indices and the maximum denominators. Larger precision did not monotonically reduce update count on this fixture. Bounding the denominator is not generally a bound on numerator growth or intermediate resource use; the new reference additionally records maximum grid numerator for each particular run. These are host exact-arithmetic experiments; the rounding step is explicitly a chosen approximation when a coefficient is not on the grid.

This task does not require iterative training to identify the target: exact full-rank linear solving is a legitimate alternative. The purpose of the fixture is to qualify deterministic bounded-grid update and weight closure, not to establish superiority over a direct solve.

## 3. Balanced ledger and reversible transport

For a linear ledger Ay=b, the residual is r=b−Ay. The relaxation y_(k+1)=y_k+ηr_k has exact residual recurrence r_(k+1)=(I−ηA)r_k. If the induced norm of I−ηA is at most γ<1, then ||r_k||≤γ^k||r_0|| by induction. A rounded update with error e_k instead satisfies r_(k+1)=(I−ηA)r_k−Ae_k, giving a geometric error-floor bound when ||e_k||≤ε. A finite tolerance halt is not an exact zero-residual certificate. The historical three-by-three golden relaxation fixture uses diagonal 8, bounded off-diagonal golden coefficients, η=1/16, grid 2^24 and tolerance 2^-18. Its coefficient-chart row-sum norm for I−ηA is at most 7/8: the diagonal contributes 1/2 and each of two off-diagonal blocks has absolute row sum at most 3/16. Thus the unrounded recurrence contracts in that norm; rounding introduces the explicit perturbation above. The original executable checks its tolerance, determinism, error and residual monotonicity; it is not a native hardware implementation.

For the signed carrier let G=2I be the 120 unit quaternions with Hamilton multiplication. The regular 600-cell coordinates are eight signed units, sixteen half-units and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2. Take a,b∈G of orders five and six. C(q)=aqb gives C^p(q)=a^pqb^p; C^15(q)=−q, C^30(q)=q. Left and right unit multiplication preserve Euclidean norm by the quaternion norm identity, and thus preserve inner products by polarization. An orthogonal transport R has adjoint R^*=R^-1. A fixed unit-quaternion layer y=w x reconstructs x=w^-1 y. For a variable-weight perturbation δw, δx,

$$\delta y=(\delta w)x+w(\delta x).$$

For the Euclidean quaternion inner product, the corresponding pullbacks of an output cotangent e are e x^-1 times ||x||² when x≠0, equivalently e conjugate(x) for all x, and conjugate(w)e for x. This follows from the real-part identity 〈u,v〉=Re(u conjugate(v)) and cyclic invariance of real parts. Quaternion conjugation/inversion is distinct from golden field conjugation σ. They must not be identified without a separate representation theorem. Inverse replay avoids a full layer-activation tape for reversible layers with unchanged parameters; temporary working state, weights, residuals and inverse operations still cost resources. It is not a proof of zero memory or free arithmetic.

For a differentiable residual r(θ) in R^m, a stationary balance for half mean squared loss L=||r||²/(2m) is J^T r/m=0. This follows by differentiation. Nonzero residual can satisfy balance; stationary does not imply global optimum, minimum, generalization or unique parameters. Gauss–Newton uses the damped system

$$(J^\top J/m+\lambda I)\delta=J^\top r/m,\quad \lambda>0.$$

The same system can be applied without constructing a dense matrix by composing J and J^T with a vector. This is standard numerical mathematics. The relevance to IAM is the research question of implementing transport, exact comparative residuals and solves in co-resident native arithmetic; the numerical experiments below do not themselves implement that physical mechanism.

## 4. Historical matched numerical controls — outer steps

Recorded in the 13 December 2026 training-closure milestone at 0128ab4d742f9be084442d171988572ecd9600cf, with benchmark source revision ad430f464b8f1ae589afc4c922acf1ccac6ab9d7. These use host NumPy floating-point optimization, not holonomic carrier training.

A 19-parameter two-layer tanh fixture uses 40 generated points, a realizable target, common initialization, and target half mean squared loss below 10^-10. The first-order method is full-batch gradient descent (called SGD in the source); the fixed learning-rate sweep is 3,1,0.3,0.1. The best final loss at the unsuccessful 500,000-step cap was from rate 0.3; an overflow warning occurred during the sweep.

| Method | Outer steps/checks reported | Loss |
|---|---:|---:|
| First-order full batch | 500,000 cap; target missed | 4.08e-8 |
| Dense damped Gauss–Newton | 269 | 9.9988e-11 |
| Matrix-free Gauss–Newton | 283 | 9.88e-11 |

The dense implementation forms a finite-difference Jacobian and solves the unnormalized normal equations, while the matrix-free implementation uses analytic products and normalizes by N. With the same numerical damping values their effective damping differs; they are separate variants at the same target, not identical trajectories. The ratio 500,000/269≈1,858.74 is a comparison to the exhausted first-order budget, not an observed ratio of two successful completion times or physical speed. The source's step/check conventions and cost per step differ. No optimized Adam, L-BFGS or modern training-stack comparison was run in this fixture.

A separate reversible Givens-rotation model uses continuous float angles, synthetic targets and noisy data. At noise 0.01 a loss threshold of 10^-8 did not halt within 400 iterations; gradient-norm tolerance 10^-9 halted at check nine. Both recorded final loss 4.046e-5; the balance-stop gradient norm was 1.628e-11. The intentionally sign-flipped adjoint failed validation. The implementation recomputes layer states using inverse rotations but retains temporary within-layer states; its zero stored-activation counter is not an audit of total memory.

The noise 0.02 matched-seed comparison (seed zero in each method) from the milestone is:

| Parameters | First-order checks | Gauss–Newton checks | Ratio |
|---:|---:|---:|---:|
| 8 | 623 | 7 | 89.0 |
| 16 | 284 | 10 | 28.4 |
| 24 | 26,445 | 8 | 3,305.6 |
| 48 | 1,191 | 10 | 119.1 |
| 64 | 10,069 | 12 | 839.1 |
| 100 | 31,376 | 11 | 2,852.4 |

These are stopping-check counts on specified seeded problems with a common balance target, not wall-clock speedups. The large variation is important. The first-order method uses one fixed learning rate in this comparison. The data were used to fit the model, not to assess held-out prediction. The noise is supplied in the synthetic teacher, not an analysis of native stochasticity.

## 5. Historical solve scaling and exact residuals

For symmetric positive-definite A on a real n-dimensional space, exact conjugate gradients terminates with zero residual in at most n nonzero iterations. Brief proof: the recurrence maintains pairwise A-conjugate nonzero search directions and residual orthogonality to the span of directions used. These follow by induction from the step α_k=(r_k^T r_k)/(p_k^T A p_k) and recurrence p_(k+1)=r_(k+1)+(r_(k+1)^T r_(k+1)/(r_k^T r_k))p_k. In detail, the current step sets r_(k+1)^T p_k=0 because r_k^T p_k=r_k^T r_k; prior orthogonality is preserved by A-conjugacy. For the next direction, A p_j=(r_j−r_(j+1))/α_j gives conjugacy with j<k since all earlier residuals lie in the previous direction span; for j=k it gives p_k^T A r_(k+1)=−||r_(k+1)||²/α_k, canceled by the recurrence coefficient. Nonzero A-conjugate directions are linearly independent by positive definiteness. After n directions the residual is orthogonal to the whole space and is zero. An exact rational or golden-field implementation of an SPD system obeys the same algebra in its chosen real embedding, provided exact division and sufficient representation are available. Finite-precision rounding can destroy the conjugacy invariants. This is the classical finite-termination property, not a newly asserted IAM theorem.

The 13 December record contains empirical host CG-iterations-per-solve curves:

| Model | Parameter counts | Mean inner iterations per solve | Log-log slope | R² |
|---|---|---|---:|---:|
| Shallow MLP | 13,25,49,97,193,385 | 14.3,18.7,24.4,31.7,33.9,43.9 | 0.322 | 0.978 |
| Three-hidden-layer MLP | 53,169,349,593 | 19.9,38.4,68.3,100.6 | 0.674 | 0.993 |

The slopes are finite-range regressions of log(mean inner iterations) on log(parameter count), not asymptotic complexity exponents. They are based on rounded recorded values. The first harness requests five seeds; the second requests three. Each row's work, dimensions, conditioning, stopping behavior and sample size can vary. No extrapolated LLM training time or new attention scaling result is claimed. The preserved attention source contains exploratory historical claims that are not adopted as measured results here.

A separate exact rational CG fixture constructs normal equations in float64 at initialization and then rationalizes entries on a 10^-14 grid. The recorded completed cases for each damping 10^-3,10^-6,10^-9 are:

| Model | Parameter dimension | Exact iterations | Residual of rationalized system |
|---|---:|---:|---|
| MLP | 13 | 13 | 0 |
| MLP | 25 | 25 | 0 |
| Attention | 28 | 28 | 0 |

These are solves of particular rationalized systems, not complete attention training. Rationalization changes the original float system; exact zero refers to the rational system, not necessarily the pre-rounding equations. The classical bound requires positive definiteness; rounding must not be assumed to preserve it for arbitrary matrices. Exact arithmetic may require growing numerators and denominators. The recorded source measures some numerator lengths but is not a bounded-width native CG implementation. No inference of a universal sublinear exact-solve law follows.

## 6. Native holonomic prediction evidence — separate from the numerical controls

Native operator learning acts on relationships, not memorized output classes. For contextual operands x_i,x_j∈G and an unknown intervening signed weight w∈G, the operator F(x)=x_i w x_j implies

$$w=x_i^{-1}F(x)x_j^{-1}.$$

For a fixed ordered pair this residual is unique by cancellation. If it disagrees across noiseless observations, that candidate is inconsistent. Six possible ordered distinct position pairs in a three-letter context give at most six residual candidates after the first observation, rather than a search across all 720 labeled pair/factor hypotheses. The intersection-of-constraints rule is exact by induction; the correct candidate remains if the target belongs to the supplied family and labels are consistent. Uniqueness may fail for degenerate data. This is the native ordered-operation principle used in AI-009A.

The existing quotient connection uses the fifteen pure axes [u] of G, with root stabilizer H≈Q8. A section s(x) maps the root axis to x, and an edge g:x→y has signed residual c(g,x)=s(y)^-1 g s(x). Along a chronological path, successive section factors cancel, giving the signed root return as the ordered product of residuals. Opposite orders of noncommuting orthogonal pure returns differ by sign, despite identical projected endpoints. On this return alphabet a context-selected operator h acts on a live operand z by y=hz; feedback recovers h=yz^-1 exactly. AI-009B uses a recursive selector whose selector and payloads have the same adaptive recursive type. The one-context correction proof follows by descending either the selector (to switch to an already-correct alternative) or the current payload, strictly decreasing depth; at the leaf replace the factor with its residual. Thus at most one leaf changes, but other contexts may be affected. This is not a universal convergence proof.

The executed public evidence from the current series is preserved as follows:

| Benchmark | Native/structured result | Comparator or boundary |
|---|---|---|
| Same-stream ordered residual, AI-009A | 172/180; 170/170 after unique identification | Original vertex selector 0/180; different representational capacity |
| Hidden pair/factor family, AI-009A | 720/720 identified, 23,040/23,040 frozen predictions, 23,040 sign checks | Supplied noiseless family, shared context pool; 2–4 calibration observations in tested pool |
| Signed return operator weights, AI-009B, seen contexts/new operands | 1,428/3,060 | Vertex-output control 206/3,060 |
| Signed return operator weights, AI-009B, withheld contexts/new operands | 320/1,020 | Vertex-output control 88/1,020 |
| Recursive local correction, AI-009B | 6,120/6,120 immediate correction checks; at most one logical leaf write | Not a retention or generalization measure |
| Historical moving FIFO online learner, AI-003 | 847/1,000 | Categorical control 883/1,000 |
| Historical complementary banks, AI-006 | 551/1,536 | Single equal-payload radius-1023 control 598/1,536 |

The vertex-output controls do not use the live operand as the operator model does and are not optimized equal-information competitors. AI-009A identifies an explicitly supplied algebraic hypothesis family; an equivalent ordinary symbolic solver can express the same logic. AI-009B does not fully learn contextual selection, and neither depth nor accuracy improves monotonically. These facts are essential to the interpretation. Exact consistency and local correction are meaningful native results, distinct from predictive accuracy. No claim of benchmark superiority over all conventional learning systems is supported.

## 7. Resource and performance accounting

A meaningful common-target comparison must charge actual work per prediction, feedback, phase transport, arithmetic, candidate evaluation, memory and stopping check, plus allocation, error correction and synchronization. The original series establishes logical resource bounds (for example, bounded FIFO credits, generation-safe reuse and recursive leaf counts) under stated interface premises. These are not automatically physical memory savings. For a full ternary depth-d selector, 3^d leaves are retained and a direct evaluation visits 2^d leaves. The inverse-residual operator adds a native product; feedback can require evaluation of alternative branches. A one-leaf write count excludes transport and all read work.

Three separately qualified evidence layers must not be merged:

- Host floating-point or exact-rational training/solve controls: the counts above, no native physical AI timing.
- Exact geometric host simulations and scoped M2 software resident tests: state and lifecycle correctness within their interfaces, not a complete physical training implementation.
- Existing KV260 arithmetic/permutation/CPU silicon qualification and the 3.524 W INA260 sieve measurement: actual reported hardware evidence for those workloads, **not** AI training power, time or throughput.

AI-010 does not establish joules-to-train, language-model capability, a completed end-to-end physical AI implementation, or a general advantage over optimized modern training baselines. These are outstanding qualifications, not reasons to delay release of the available documented mathematics. The original detailed historical nested-weight implementation remains unlocated; AI-008 and AI-009B are explicitly new mathematical references rather than a reconstruction claimed to be original.

## 8. Reproduction and source provenance

The following nine historical benchmark files are copied unchanged from source revision ad430f464b8f1ae589afc4c922acf1ccac6ab9d7 in KromeMint/icosian-lattice-computer/compiler. Their original comments and self-reported conclusions are preserved, but stronger statements in those comments do not supersede the scoped claims of this preprint.

| File in verification/training | Original Git blob |
|---|---|
| [llm_golden_bounded_test.py](verification/training/llm_golden_bounded_test.py) | 852448b7cdbcf726e46fcd5fa19a3d80635258ec |
| [llm_golden_layer_test.py](verification/training/llm_golden_layer_test.py) | d18dd206494d40a8db1c6ad77ec135adc0ddaa93 |
| [llm_golden_relaxation_test.py](verification/training/llm_golden_relaxation_test.py) | 30eea19457ca190d541256f055548fffdaa1a024 |
| [relaxation_vs_sgd_steps.py](verification/training/relaxation_vs_sgd_steps.py) | f5e601a16b7586e19e2dc482b332176d3b587a06 |
| [relaxation_matrixfree.py](verification/training/relaxation_matrixfree.py) | d31ceddc56158b98d3d64fd8e9c754ea4b372340 |
| [reversible_nonrealizable_halt.py](verification/training/reversible_nonrealizable_halt.py) | 80ea57769aa76afac81540f68dc64f1d473110e1 |
| [deep_mlp_2nd_order.py](verification/training/deep_mlp_2nd_order.py) | 0963052c94bd20fe506e8e31eb767adc23c71feb |
| [exact_vs_float_gn_solve.py](verification/training/exact_vs_float_gn_solve.py) | 12085abc864b7faa1588f439e5f942ac7130fd41 |
| [transformer_block_exponent.py](verification/training/transformer_block_exponent.py) | 0bf955d8bfdd3569bbcb8c5510c69d610cbe8682 |

The independently executed fixed-grid reference is [verify_010_golden_grid.js](verification/training/verify_010_golden_grid.js), with [recorded results](verification/training/verify_010_golden_grid_results.json). It uses integer arithmetic and no external packages. Historical NumPy experiments were not rerun for publication; the results in Sections 4–5 are transcribed from the 13 December checkpoint, and the golden grid result in Section 2 was freshly replicated.

From the public AI directory:

```sh
node verification/training/verify_010_golden_grid.js
cd verification/training
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 llm_golden_bounded_test.py
python3 llm_golden_relaxation_test.py
# Historical host controls; larger sweeps can be expensive:
python3 relaxation_vs_sgd_steps.py
python3 relaxation_matrixfree.py
python3 reversible_nonrealizable_halt.py
python3 deep_mlp_2nd_order.py
python3 exact_vs_float_gn_solve.py
python3 transformer_block_exponent.py
```

The historical environment was Python 3.12.16 and NumPy 2.3.5. The exact-vs-float script imports the sibling transformer module; Python's script-directory search permits this colocated layout even though the legacy source prepends a development compiler path. Full sweeps may reach additional rows or stop at runtime budgets; the milestone is the scope of the reported completed rows. The historical same-seed balance and five-grid sweeps can be reconstructed from the functions in the copied scripts. Historical record: [13 December training closure and solve scaling](https://github.com/KromeMint/icosian-lattice-computer/blob/0128ab4d742f9be084442d171988572ecd9600cf/MILESTONES/2026-12-13-AI-training-weight-closure-and-solve-scaling.md). This private development link may not be accessible to public reviewers. The unchanged [public copy of the dated milestone](verification/training/2026-12-13_original_training_milestone.md) (original blob 8df44b18404890a23831b0260fb61aeb514b7919) is included for audit; its relative development-tree links are historical, while the runnable public source links are listed above. Public native experiments: [AI-009A](009A_Ordered_Transport_Residual_Reaudit.md) and [AI-009B](009B_Recursive_Operator_Weights_and_Signed_Holonomy.md), including their standalone sources.

## 9. Conclusion — initial publication series

The ten numbered preprints and two corrective supplements document the native carrier, continuous context, exact causal learning, local geometric interactions, bounded weight closure, resident model lifecycle, recursive adaptive weights, integrated logical interfaces and benchmark evidence. Exact golden weight closure, signed operator residual inference and holonomic relationships are not interchangeable with generic neural predictive readouts; the adverse selector experiment and its corrective audits are retained in their original order. The present benchmark record does not qualify an optimized matched full-system AI comparison or a complete physical implementation. Those remain explicitly open rather than silently treated as accomplishments. No original development files have been altered.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
