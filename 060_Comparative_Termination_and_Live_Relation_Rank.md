# Comparative termination and exact live relationship rank in noncommuting phase reads

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 060 · Version 1.0 · 16 December 2026

**Status:** Exact observation-specific pruning theorem and integer software verification. AI-assisted preparation; not peer reviewed.

## 1. Terminal comparative

Use the transported phase recurrence of 059. The initial signed quadratic string has adjacency A. Its exact signed read from 056 vanishes unless v=Au. Define the terminal comparative

$$d(u,v)=v+Au \quad\text{over }F_2.$$

This is a linear map on the binary phase-direction masks. A zero comparative is necessary for a nonzero terminal observation. This terminal rule pertains to the specified initial string and observation; it is not an arbitrary-state amplitude deletion.

At a given backward read stage let W be the span of the already processed phase directions and let V be the span of the unprocessed phase directions, including neither the current mask nor the original read unless it happens to lie in that span. Define S=d(V).

**Theorem 1 (exact termination).** A current term with mask w can be discarded if d(w) is outside S.

Proof. All descendants have masks w+z with z in V, because each future step can only leave the mask unchanged or add its own phase direction. Their terminal comparative is d(w)+d(z). If d(w) is outside S no descendant can have zero comparative. Each has exactly zero initial expectation. Linearity permits deletion of the whole term without changing the final observation. QED.

Membership in S is checked by XOR elimination. The test may retain terms that ultimately cancel; it never discards a nonzero contribution under its assumptions. All exact arithmetic coefficients and signed multiplications of 059 are retained for the surviving terms. A canceled coefficient is independently removable.

## 2. Live relation rank

All current terms belong to w_0+W. The ones surviving Theorem 1 belong to its intersection with d^-1(S). If this intersection is nonempty it is an affine translate of W intersect d^-1(S). Therefore its number of elements is

$$
2^\lambda,\qquad
\lambda=\dim W-\dim d(W)+\dim(d(W)\cap S).
$$

Equivalently,

$$\boxed{\lambda=\dim W+\dim S-\dim(d(W)+S).}$$

Proof: the restriction of d to W has kernel of dimension dim W-dim d(W). The preimage of the intersection d(W) intersect S has the displayed dimension by rank-nullity. The affine intersection, when nonempty, has that same dimension. The second formula is the dimension identity for two subspaces. QED.

If the affine intersection is empty, no term can survive. This is a sharper upper bound on the live table population than 2^dim W, and it depends on both the initial comparative and the future phase directions. It is a bound on a particular observation algorithm, not the rank of a quantum state, nor the number of independently writable memory cells.

The verifier uses exact span membership and checks the live bound after every phase step in the reported battery. It computes prefix and suffix ranks by elementary binary elimination; these are metadata operations with their own cost. It is not a hardware latency estimate.

## 3. Full-rank example with one live term

Take the all-positive n-factor string (A=0, ell=0), one phase B_{e_j} on each factor, and the observation X on every factor. The n phase directions are independent, so the unpruned support bound is 2^n. In fact every phase splits each current term into a retained term and a nonzero new Z direction. But no later phase can remove a Z direction whose unique occurrence was already processed. At each step the new direction is outside the remaining comparative span. The termination test discards it immediately. Only the coefficient 15 times the preceding coefficient remains. The exact result is

$$\boxed{\langle X^{\otimes n}\rangle=(15/17)^n.}$$

The live dimension is zero at every processed step despite the complete direction span having rank n. This particular example also admits a simple independent-product evaluation; the result is a check that the native read identifies that structure, not evidence of quantum advantage.

## 4. Executed audit

The companion [verification source](Quantum_Verification/verify_059_060.js) checks the pruned recurrence against the unpruned one and against exact forward coefficient calculations for 768 small circuit observations. The following two large workloads are deliberately different:

| Logical factors | Localized noncommuting phase insertions | Peak live entries | Independent phase directions in product example | Peak live entries, product example |
|---:|---:|---:|---:|---:|
|16|64|15|16|1|
|32|128|15|32|1|
|64|256|15|64|1|
|128|512|15|128|1|

The localized case has transported rank four, not 128; its logical operations are supported on two factors and its other factors are spectators in a disjoint path state. The product case has rank n and no non-diagonal insertions. Both cases are checked against exact reduced or analytical references. The full 128-factor state is not materialized.

The result is an observation-specific comparative termination rule, rather than a claim that high-rank generic noncommuting circuits compress. A different initial string, gate word, or read may require exponentially many live terms. The algorithm does not supply a physically coherent in-carrier branch writer, and no direct dynamic-memory allocation or quantum speedup is claimed.

Related: [055](055_Recursive_Signed_Comparative_Strings_and_Cut_Rank.md), [056](056_Recursive_Quadratic_Read_and_Pauli_Registration.md), [057](057_Infinite_Order_Parity_Phase_Strings.md), [059](059_Native_Nondiagonal_Comparative_Read.md).
