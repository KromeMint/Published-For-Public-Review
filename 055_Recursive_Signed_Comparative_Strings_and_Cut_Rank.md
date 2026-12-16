# Recursive signed comparative strings and exact entanglement-rank boundaries

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 055 · Version 1.0 · 16 December 2026

**Status:** Exact structured coefficient representation and entanglement-rank proof. AI-assisted preparation; not peer reviewed. No physical quantum memory or new general graph-state theorem is claimed.

## 1. Motivation and representation

Preprint 054 established an exponential bank requirement for arbitrary amplitudes under its direct-sum independent-displacement model. The December 13 Math record IAM_SELECTIVE_RECURSIVE_BRANCH_WRITE and December 15 RND-08 recursive-carrier study distinguished shared histories from independently writable information. We now investigate a different, explicitly structured logical state representation. It represents relationships between coefficients instead of assigning a separate invariant bank to each coefficient. It does not repeal the arbitrary-state capacity bound.

Let x=(x_1,...,x_n) be binary logical digits and let A be a symmetric zero-diagonal binary matrix. Define the signed comparative string by the Boolean polynomial

$$q(x)=c+\ell^T x+\sum_{i<j} A_{ij}x_ix_j \pmod 2.$$

Its logical coefficient at x is (-1)^q(x), with common squared norm 2^n. The normalized ray is the familiar graph-state family with optional Z polarities and an irrelevant constant sign. A phase polynomial is stored in at most n(n-1)/2+n+1 binary coefficients; a sparse relation list may cost less. This is a symbolic description of a structured state, not 2^n independently writable amplitudes.

Prepare the all-positive string using the native Hadamard numerator of 026 on each seed factor (with the common scalar/phase tracked). A controlled Z between factors i,j changes A_ij and A_ji by one modulo two. A Z_i changes the linear coefficient. X_i replaces x by x+e_i and updates the linear and constant terms. More generally reversible binary linear substitutions, including CNOT, preserve degree at most two after using x_i²=x_i. These are exact logical update rules for the declared representation; an arbitrary Hadamard or non-Clifford gate need not preserve this class.

## 2. Native comparative derivatives

Define the Boolean comparison D_i q(x)=q(x+e_i)+q(x) modulo two. Then

$$D_i q(x)=\ell_i+\sum_j A_{ij}x_j,\qquad D_jD_i q(x)=A_{ij}\quad(i\ne j).$$

Every third comparison is zero. The first comparison carries a phase response conditioned on the other binary labels; the second isolates their coupling. This is the signed binary specialization of the finite comparative/terminator idea, not a claim that every native geometric diamond already realizes a quantum controlled-phase interaction.

For a split x=(u,v), the recursive string is

$$(-1)^{q(x)}=(-1)^{q_L(u)}(-1)^{q_R(v)}(-1)^{u^T A_{LR}v},$$

where the constant can be assigned to either side. Prefix choices with identical residual linear mask A_LR^T u have identical suffix strings up to an overall sign. The recursive branch therefore needs to retain the residual mask, not the entire prefix.

## 3. Exact cut-rank theorem

**Theorem.** Across the partition L|R, the Schmidt rank of the normalized logical ray is exactly 2^r, where r=rank_GF(2)(A_LR). Equivalently the number of distinct nonzero suffix strings modulo common signs at that cut is 2^r.

Proof. Remove the nonzero row and column signs arising from q_L and q_R. The coefficient matrix then has entries (-1)^{u^T A_LR v}. Its rows are binary characters of v, and exactly 2^r different characters occur because the image of A_LR^T has that cardinality. Distinct characters are orthogonal by summation over all binary v; each has nonzero norm. Row rank over the reals or complexes is thus exactly 2^r. The same rank counts distinct suffix strings up to sign: no two distinct characters differ by a global sign, as they agree at v=0. QED.

Every nonzero Schmidt coefficient is 2^(-r/2), since every character occurs with equal multiplicity. The entanglement entropy of this bipartition is r bits in the usual normalized mathematical model.

For a fixed ordered binary recursion, let r_k be the rank across the prefix of length k. A suffix-sharing layered representation can use at most sum_k 2^r_k distinct signed suffix nodes (plus edge weights); every prefix-level distinct character requires its own node for this particular representation. A sequential tensor factorization likewise needs bond dimension at least 2^r_k at that cut, by elementary matrix rank. These are representation-dependent bounds, not a bound on every symbolic description or physical memory.

## 4. Geometry of ordering

A path graph in natural vertex order has at most one crossing edge at every cut; its maximum rank is one. A matching of n/2 disjoint edges with all first endpoints followed by all second endpoints has a middle cross matrix equal to the identity: maximum rank n/2. Interleaving the endpoints of those very same edges reduces maximum rank to one. The two orderings represent the same abstract matching state under a permutation of factors.

Thus an apparently exponential recursive state can become small by ordering its native dependencies appropriately. Conversely, low polynomial degree alone does not guarantee small sequential bond dimension. The graph polynomial itself remains compact even for the unfavorable matching order.

## 5. Fresh verification

The companion [exact checker](Quantum_Verification/verify_055_056.js) enumerates every undirected simple graph on one through five vertices (1,099 graphs), every prefix cut (6,504 cuts), and compares the actual distinct sign-normalized suffix rows with the predicted binary rank. It also checks 10,650 second-comparative identities on deterministically selected prefixes. All passed.

For n=16,32,64,128, the rank computation gives maximum ranks 1, n/2, 1 for chain, split matching and interleaved matching respectively. At n=128, the split ordering requires 2^64 distinct suffix classes at the middle cut; the interleaved order needs two. These large cases are computed from binary rank, not by materializing 2^128 amplitudes or 2^64 nodes.

This is an exact classical description of a structured family. No efficient general universal gate closure, arbitrary independent coefficient access, physical coherent carrier memory, or chronological realization has been proved. The standard graph-state rank relation is not claimed as new; the contribution here is its explicit signed-comparative formulation, resource distinction, and reproduced exact audit.

Related: [026](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [054](054_Independent_Bank_Logical_Scaleout.md), [056](056_Recursive_Quadratic_Read_and_Pauli_Registration.md).
