# Native infinite-order parity phase strings and rank-limited exact observation

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 057 · Version 1.0 · 16 December 2026

**Status:** Exact structured-state arithmetic and finite verification. AI-assisted preparation; not peer reviewed. No physical quantum memory or speedup is claimed.

## 1. Beyond the signed quadratic family

Preprints 055–056 describe amplitudes by a Boolean quadratic signed string q(x), x in F2^n. Let A be its symmetric zero-diagonal adjacency matrix, and let q(0)=c. The infinite-order contact phase of 047 has numerator 4I+iZ and squared norm multiplier 17. For a nonzero binary mask s define the parity operator Z^s and phase numerator B_s=4I+iZ^s. Its logical action can be obtained abstractly by computing parity into a selected participating bit by controlled exchanges, applying the phase and undoing the exchanges. Physical coherent access remains unproved.

For k masks s_j, including repetitions, the amplitude numerator is

$$f(x)=(-1)^{q(x)}\prod_{j=1}^k(4+i(-1)^{s_j^Tx}).$$

Its squared norm is exactly 2^n 17^k because every factor has squared magnitude 17. The representation needs quadratic relation data and the mask list, not an explicit amplitude array. It is a strict extension of the signed family, not closure under arbitrary alternating non-diagonal and phase gates. Arithmetic lies in the Gaussian integer subring of the integer golden complex ring. The phase is derived from the contact ratio of 047, not introduced as a fitted angle.

## 2. Exact comparative read

Use the convention X^u Z^v (Z first). Its expectation numerator is sum_x conjugate(f(x+u)) (-1)^(v^Tx) f(x). The quadratic sign comparison is

$$q(x+u)+q(x)=q(u)+q(0)+(Au)^Tx.$$

A mask with s_j^T u=0 contributes the constant 17. A mask with s_j^T u=1 contributes

$$(4+i(-1)^{s_j^Tx})^2=15+8i(-1)^{s_j^Tx}.$$

Let J(u) be the list of active (flipped) masks, of length h, and w=v+Au. Define T by expanding

$$\prod_{s\in J(u)}(15+8i\chi_s)=\sum_t T(t)\chi_t,\qquad \chi_s(x)=(-1)^{s^Tx}.$$

Initialize T(0)=1; each active phase updates it by

$$\boxed{T_{\rm new}(t)=15T(t)+8iT(t+s).}$$

All mask sums are XOR. Missing entries are zero, and both contributions read the old table. Character orthogonality now gives

$$\boxed{\langle X^u Z^v\rangle=(-1)^{q(u)+q(0)}T(w)/17^h.}$$

This includes complex expectations of non-Hermitian Pauli products. For a Hermitian Pauli string multiply by i once per Y factor, using Y=iXZ. Spectral weights follow under the declared quadratic read of 033; physical selection of outcomes is not derived.

## 3. Rank, not phase count alone

Let r be the binary rank of the active mask span. The support of T lies in that span, hence at most 2^r entries are needed and the recurrence uses O(h 2^r) Gaussian integer operations plus mask bookkeeping. If w lies outside the span the expectation is zero. Repeated masks do not introduce independent binary directions. In particular 512 active masks drawn cyclically from four independent masks use sixteen table addresses. The common denominator 17^512 still has thousands of bits. A generic mask collection can have r=n, so efficient unrestricted universal simulation does not follow.

The result is a character expansion of a structured diagonal phase circuit. The specific comparative coefficients 15 and 8i, scale lineage and rank-sensitive read are derived here for the previous contact gate; no novelty over general Fourier or quantum simulation mathematics is claimed.

## 4. Fresh verification

The [exact checker](Quantum_Verification/verify_057_058.js) constructs path-graph signed strings on one through five bits, six phase-list lengths (zero through five) per size and varying linear signs. It compares every pair of Pauli masks against explicit amplitude enumeration using Gaussian BigInt numerators: 8,184 comparisons. Maximum table size was 32.

For 16,32,64,128 logical factors it separately constructs four independent two-bit masks repeated to form 64,128,256,512 active phases. It checks sixteen table addresses and the exact sum of their values, (15+8i)^h. A Pauli X mask on the first four endpoints flips all four directions. At h=512 the real part of the sum has 2,093 magnitude bits. These large tests exercise the recurrence, not an enumeration of all Pauli observables or amplitudes.

Physical coherent execution, arbitrary independent amplitude capacity and general non-diagonal circuits remain outside the verified contract.

Related: [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [053](053_Exact_Phase_Height_and_Bounded_Width_Arithmetic.md), [055](055_Recursive_Signed_Comparative_Strings_and_Cut_Rank.md), [056](056_Recursive_Quadratic_Read_and_Pauli_Registration.md), [058](058_Weighted_Phase_Tree_Read_and_Cut_Rank.md).
