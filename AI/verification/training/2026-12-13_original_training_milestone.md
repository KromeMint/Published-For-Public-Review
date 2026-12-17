# IAM training milestone · 13 December 2026

**Exact weight recovery, stopping on balance, and measured solve scaling**

Project record for Aaron Stewart and the IAM team. This software replication uses [source revision ad430f4](https://github.com/KromeMint/icosian-lattice-computer/tree/ad430f464b8f1ae589afc4c922acf1ccac6ab9d7/compiler). The tables distinguish recovered weights, outer training steps, inner iterations and linear-system residuals.

## 1. The weight matrix itself closed

In the [bounded golden layer](../compiler/llm_golden_bounded_test.py), eight input pairs determine a training task with a known 2 × 2 target. Starting at zero, every update rounds the two rational coefficients of each golden weight to a grid of spacing 2⁻²⁰. The first exactly zero loss occurs after **35 updates**. Both 60-update runs recovered every target coefficient exactly and followed identical loss trajectories.

The largest denominator reached 1,048,576 during the run and finished at 1. The original printout labels the final denominator as the maximum. The check below evaluates both. The recovered entries were (1+φ, φ) and (−1+2φ, 1).

| Grid spacing | First zero-loss index | Target matched after 120 updates |
|---|---:|---|
| 2⁻⁸ | none observed | no |
| 2⁻¹² | none observed | no |
| 2⁻¹⁶ | 28 | yes |
| 2⁻²⁰ | 35 | yes |
| 2⁻²⁴ | 41 | yes |

This precision sweep holds data and step size fixed. It demonstrates exact recovery on this instance and gives two controls where the same test did not pass.

## 2. Steps to a common loss threshold

The [two-layer tanh test](../compiler/relaxation_vs_sgd_steps.py) uses 19 parameters, 40 examples, a realizable target and a common initialization. The target is half mean squared error below 10⁻¹⁰.

| Method | Steps reported | Loss |
|---|---:|---:|
| Full-batch first-order descent, called SGD in the script | 500,000 cap, target missed | 4.08 × 10⁻⁸ |
| Damped Gauss–Newton, dense NumPy solve | 269 | 9.9988 × 10⁻¹¹ |
| [Matrix-free Gauss–Newton](../compiler/relaxation_matrixfree.py) | 283 | 9.88 × 10⁻¹¹ |

The first-order sweep tried rates 3, 1, 0.3 and 0.1. It emitted an overflow warning. The best final loss came from 0.3. The first-order budget divided by the dense solver's step count is **500,000 / 269 = 1,858.74**. This is a lower bound on the step comparison for that baseline, with its completion time unknown. The two algorithms perform different work per step. The test does not measure a hardware speedup.

## 3. Reversible network with noisy targets

[Reversible test](../compiler/reversible_nonrealizable_halt.py) · At noise 0.01, a loss threshold of 10⁻⁸ failed to halt within 400 iterations. Testing gradient norm below 10⁻⁹ halted at check 9. Both runs reported loss 4.046 × 10⁻⁵. A gradient norm of 1.628 × 10⁻¹¹ at the early stop indicates stationarity despite irreducible error in this example. The deliberate sign reversal failed the adjoint check as intended. The harness reports zero stored layer activations.

For the separate noise 0.02 sweep, the original harness compares first-order seed 0 to mean GN counts over three seeds. We reran GN on seed 0 alone to match the comparison. Counts include the stopping check.

| Parameters | First-order seed 0 | GN seed 0 | Ratio | GN mean, three seeds |
|---:|---:|---:|---:|---:|
| 8 | 623 | 7 | 89.0 | 7.7 |
| 16 | 284 | 10 | 28.4 | 8.3 |
| 24 | 26,445 | 8 | 3,305.6 | 8.0 |
| 48 | 1,191 | 10 | 119.1 | 9.0 |
| 64 | 10,069 | 12 | 839.1 | 10.7 |
| 100 | 31,376 | 11 | 2,852.4 | 11.3 |

The wide spread matters. A single ratio cannot describe all these instances.

## 4. Inner conjugate-gradient iterations

Fits use ordinary least squares of log mean CG iterations per solve against log parameter count P, using rounded output. These are empirical slopes for the listed MLPs.

| Harness | P | Mean CG iterations per solve | Slope | R² |
|---|---|---|---:|---:|
| [Shallow MLP control](../compiler/transformer_block_exponent.py), 5 seeds | 13, 25, 49, 97, 193, 385 | 14.3, 18.7, 24.4, 31.7, 33.9, 43.9 | 0.322 | 0.978 |
| [Three hidden layers](../compiler/deep_mlp_2nd_order.py), 3 seeds requested | 53, 169, 349, 593 | 19.9, 38.4, 68.3, 100.6 | 0.674 | 0.993 |

Both curves are sublinear in iteration count over the measured range. The cost of each iteration also varies with the model and data. The shallow sweep here stops at the last available completed row. No fresh 769-parameter or attention scaling result is claimed.

## 5. Exact linear solves

The [exact comparison](../compiler/exact_vs_float_gn_solve.py) rationalizes the damped system at initialization on a 10⁻¹⁴ grid. For each of three damping values (10⁻³, 10⁻⁶, 10⁻⁹), the rational solve returned exactly zero residual in 13, 25 and 28 iterations respectively for the 13- and 25-parameter MLPs and the 28-parameter attention model. Each dimension took the same count at all three damping values. This tests one linear system per setting, not convergence of an entire attention training run.

The [3.524 W INA260 measurement](../silicon/BENCHMARK_FULL.md#3-power--compute-per-unit-measured-power-anchor--3524-w-ina260) belongs to the sieve benchmark. A matched training run measuring elapsed time and joules to the same target remains the next hardware test.

## Reproduction

From the source revision above, use Python 3.12.16 and NumPy 2.3.5. Larger sweeps can run well beyond this checkpoint.

```bash
cd compiler
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 - <<'PY'
import llm_golden_bounded_test as g
import reversible_nonrealizable_halt as r
def matches(w):
    return all(w[i][j] == g.Wstar[i][j] for i in range(2) for j in range(2))
assert matches(g.W1) and matches(g.W2) and g.L1 == g.L2
print(g.L1.index(0), max(g.md1), g.md1[-1])
for b in (8,12,16,20,24):
    w, loss, den = g.train_bounded(120, g.Fr(1,40), 2**b)
    print(b, loss.index(0) if 0 in loss else None, matches(w))
for d,l in [(4,2),(4,4),(6,4),(6,8),(8,8),(10,10)]:
    pb = r.make_problem(d,l,seed=0,noise=0.02)
    print(d*l,r.run_gn(pb,halt="balance"))
PY
for test in relaxation_vs_sgd_steps relaxation_matrixfree reversible_nonrealizable_halt deep_mlp_2nd_order exact_vs_float_gn_solve transformer_block_exponent
do
    python3 -u "$test.py"
done
```
