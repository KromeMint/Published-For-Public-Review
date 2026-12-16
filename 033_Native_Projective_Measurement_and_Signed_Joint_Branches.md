# Native projective measurement instruments and exact signed joint branch registration

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 033 · Version 1.0 · 16 December 2026

**Status:** Exact algebraic measurement-instrument construction conditional on quadratic registration. AI-assisted preparation. Not peer reviewed; no physical collapse experiment.

## Abstract

The division-free projective representation of preprint 032 permits an exact postselection calculus using signed pair comparatives rather than normalized projection matrices. Each observation yields two golden-integer branch vectors, each carrying a norm numerator and a shared normalization denominator. Sequential commuting observations give exactly the same branch in either order. The instrument is repeatable on a nonzero registered branch, and summing over unobserved outcomes gives the appropriate marginal weights. We reconstruct the complete four-setting joint response of the prepared golden entangled state, including all sixteen outcomes, without an imported singlet correlation formula or intermediate scalar division. The physical outcome-selection rule and coherent measurement mechanism remain open.

## 1. Signed comparative branch operators

Use the projective state v in A^8 of preprint 032 with N=v^T v>0. Let A be a symmetric involution in the logical representation that commutes with the shared phase structure. Examples are X_d,Z_d,X_r,Z_r. For alpha=±1 define

$$
M_\alpha=I+\alpha A,\qquad v_\alpha=M_\alpha v.
$$

These are twice the ordinary orthogonal spectral projectors P_alpha=(I+alpha A)/2. They are signed native comparison operators on the logical registers. The proposed branch data are the exact vector v_alpha, its squared norm N_alpha, and its outcome sign. The quadratic observation assigns the conditional weight

$$
p_\alpha=\frac{N_\alpha}{4N}.
$$

The ratio can remain an exact pair of integer-golden numbers. No division is necessary to form the branch vectors or the numerator and denominator.

**Theorem 1 (instrument identities).** The branch operators satisfy M_+ M_-=0, M_alpha²=2M_alpha, and N_++N_-=4N. A branch of zero norm is impossible under the stated response rule. A nonzero selected branch is an eigenvector of A of eigenvalue alpha; a second observation of A assigns weight one to the same sign, zero to its opposite.

Proof: expand with A²=I and A^T=A. The two squared norms sum to v^T(4I)v. Since A M_alpha=alpha M_alpha, repeatability follows directly. QED.

This construction does not specify the physical event selecting one of the branches. It provides both possible conditional states and their exact weights under the declared quadratic rule. Keeping both branches as a direct-sum tagged record is not the same as physically selecting either one.

## 2. Independent observations and joint registration

Let A and B act on the two logical bits respectively, so AB=BA. Define

$$
v_{\alpha\beta}=(I+\alpha A)(I+\beta B)v.
$$

**Theorem 2.** The two possible sequential orders give identical integer-golden branch vectors, and the joint weight is

$$
p_{\alpha\beta}=\frac{\|v_{\alpha\beta}\|^2}{16N}.
$$

For a nonzero first branch v_alpha, this equals the product of p_alpha and the second conditional probability. The formula also applies directly to zero first branches without dividing by zero. The joint weights sum to one and their marginals equal the single-observation weights.

Proof: commuting the two factors proves the branch equality. Apply Theorem 1 to each first branch to get sum_beta ||v_alpha,beta||²=4||v_alpha||²; then sum over alpha. Conditional multiplication cancels the first-branch norm when it is nonzero. Since the factors commute, the symmetric calculation yields the other marginal. QED.

The marginal identity is the algebraic no-signalling property in this specified model. It does not demonstrate physical independent setting choices or spatial separation. The phase label remains a shared complex-encoding resource, not a third logical observer.

## 3. Complete response of the native golden state

Use the exact prepared projective vector of 032:

$$
s=(1,\tau,\tau,-1)^T,\qquad \tau=2-\phi,\qquad N=6\tau.
$$

All coefficients are real (the imaginary phase positions are zero). Use the setting order ZZ, ZX, XZ, XX on d and r. The local marginals are one-half because the normalized coefficient matrix B_tau has reduced matrices I/2.

Define c=(2phi-1)/3. Direct application of the logical observable products gives correlations (c,2/3,2/3,-c). The full joint outcome table, in sign order (++,+-,-+,--), is

| Settings | ++ | +- | -+ | -- |
|---|---|---|---|---|
| ZZ | (1+c)/4 | (1-c)/4 | (1-c)/4 | (1+c)/4 |
| ZX | 5/12 | 1/12 | 1/12 | 5/12 |
| XZ | 5/12 | 1/12 | 1/12 | 5/12 |
| XX | (1-c)/4 | (1+c)/4 | (1+c)/4 | (1-c)/4 |

For an entirely quotient-deferred read, the exact integer-golden squared branch numerators are as follows, all with the same denominator 16N=192-96phi:

| Settings | ++ | +- | -+ | -- |
|---|---|---|---|---|
| ZZ | 16 | 80-48phi | 80-48phi | 16 |
| ZX | 80-40phi | 16-8phi | 16-8phi | 80-40phi |
| XZ | 80-40phi | 16-8phi | 16-8phi | 80-40phi |
| XX | 80-48phi | 16 | 16 | 80-48phi |

All entries are nonnegative in the physical embedding; every row sums to the denominator. For example, the ZZ same-sign branch (++) has vector 4|00>, so its norm numerator is 16. The remaining entries follow by the same signed comparison identities and are independently evaluated by the companion program.

The resulting CHSH combination is exactly

$$
S=\frac{64\phi}{192-96\phi}
=\frac{4\phi+2}{3}=2.824045318333\ldots.
$$

Thus the earlier witness of 025 is recovered from a prepared projective vector and explicit sequential branch operations. No conventional singlet correlation is supplied. The quadratic norm rule remains a stated assumption, not derived empirical frequencies.

## 4. Selective records and coherence

The signed branches are deliberately separated mathematical alternatives. The original state can be reconstructed before any selected outcome is discarded because v_++v_-=2v. Losing one branch is not an invertible operation on an arbitrary state. If branch records are retained but independently rescaled, recombination must restore the relative scalar factors and phases. A common norm ledger cannot recover omitted branch information.

This is consistent with the December 13 signed diamond-read research: a signed cancellation can be constructed as the difference of actual registrations; a bare permutation of a single nonnegative seed does not itself manufacture a coherent cancellation. The present instrument requires coherent comparative gathering before selection, not just separately reading classical outcome labels.

No new mechanism of spontaneous collapse, physical nonlocality or quantum advantage follows from these identities. The preparation and registration model remains an explicit algebraic interface. Chronological contact qualification, causal selection, physical detector calibration and experimentally grounded probabilities are separate tasks.

## 5. Fresh verification

The companion [verification program](Quantum_Verification/verify_032_033.js), freshly executed on 16 December 2026, constructs the exact projective state from one seed and independently generates all sixteen joint branch vectors. It verifies both observation orders, both repeatability identities per branch, four normalization identities, sixteen marginal equalities and the exact CHSH numerator 64phi. No branch of this particular state and four-setting family has zero weight. The general theorem covers zero-weight branches without conditional division.

All checks use BigInt golden pairs. The software does not sample physical events or execute an FPGA quantum experiment.

Related: [020 — contextuality](020_Native_Contextuality_and_Exact_Parity_Certificate.md), [025 — joint registration](025_Golden_Joint_Registration_and_Exact_CHSH_Witness.md), [029 — normalized preparation](029_Coherent_Preparation_of_Golden_Entangled_State.md), [032 — projective control](032_Division_Free_Projective_Quantum_Control.md).
