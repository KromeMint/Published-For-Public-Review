# Weighted native phase trees: exact recursive contraction and the failure of binary cut rank

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 058 · Version 1.0 · 16 December 2026

**Status:** Exact structured weighted-state algorithm and rank proofs. AI-assisted preparation; not peer reviewed.

## 1. Weighted relationship instead of binary sign

Let z=(15+8i)/17, the native relative phase ratio of 047 (its inverse appears in 050). It has infinite order: z+z^-1=30/17 is a rational noninteger and cannot be the algebraic integer produced by a root of unity.

Assign z to the joint binary condition x_i=x_j=1 on an edge. This is a controlled diagonal logical operation, an additional assumed selector in the comparative gate model. Exact synthesis of this controlled gate from a finite word in the unconditional phase and Hadamard gates is not asserted.

For a graph with m edges define

$$\psi(x)=2^{-n/2}z^{\sum_{ij\in E}x_ix_j}.$$

Every amplitude has the same magnitude. A common numerator representation uses W(1,1)=15+8i and W(a,b)=17 otherwise. Its squared norm is 2^n 17^(2m); no square root or quotient is needed for numerator evaluation.

## 2. Exact tree read

For a tree choose a root and direct its edges outward. For each node i and bit b let M_i(b) be its signed subtree sum with that bit fixed. For a linear signed read mask l,

$$\boxed{M_i(b)=(-1)^{\ell_i b}\prod_{j\text{ child of }i}[W(b,0)M_j(0)+W(b,1)M_j(1)].}$$

At a leaf M_i(b)=(-1)^(l_i b). The complete numerator is M_root(0)+M_root(1).

Proof: conditioning on the parent bit separates the child subtrees; each child bit is summed with its connecting edge weight. Induction from leaves proves the identity. Independent tree components multiply. The normalized overlap with the all-positive state carrying sign l is the numerator divided by 2^n 17^m. The message formula also works with arbitrary complex edge tables and vertex weights, including products of conjugated and shifted edge factors for Pauli expectation numerators. This follows by the same conditional separation; the fresh tests focus on signed overlap.

Each edge contributes a constant number of arithmetic operations, so a tree uses O(n) Gaussian integer operations, with growing coefficient widths. The recursive description uses a graph and subtree messages, not an amplitude array. Cyclic graphs generally require additional boundary indices. This is standard tree factor contraction applied to the native phase, not a new general tensor-network algorithm.

## 3. Binary cut rank fails for general weighted phases

Preprint 055 proves rank 2^r for binary quadratic signs, with r the binary cross-adjacency rank. Here are exact weighted positive and negative controls.

For k matching edges crossing a cut, the cross coefficient matrix is a tensor product of k copies of

$$W_z=\begin{pmatrix}1&1\\1&z\end{pmatrix}.$$

Since det W_z=z-1 is nonzero, its rank is 2^k. The normalized two-factor state's squared Schmidt coefficients are (1±|1+z|/2)/2=(1±4/sqrt(17))/2. They are unequal: this phase produces nonzero but nonmaximal entanglement on each edge. Ordering matching endpoints adjacently gives maximum sequential rank two.

For a complete bipartite cross graph with a left vertices and b right vertices, coefficient entries are z^(|u||v|). Rows and columns depend only on Hamming weights. Rank is exactly min(a,b)+1: distinct powers 1,z,...,z^min(a,b) yield a nonsingular square Vandermonde minor of that size, and there are at most a+1 distinct rows and b+1 distinct columns. Infinite order proves the distinctness, not a numerical rank threshold.

The same nonempty complete bipartite graph has binary cross-adjacency rank one and Schmidt rank two when z=-1. In the infinite-order weighted case, rank increases with the number of vertices. For equal sides of 64 vertices each it is 65 rather than two. This is an exact derived rank, not a materialized 2^64-by-2^64 matrix. A weight-index recursion remains compact in this highly symmetric example.

## 4. Fresh verification

The [exact checker](Quantum_Verification/verify_057_058.js) generates rooted trees on one through nine vertices with four deterministic parent patterns per size, comparing four linear read masks per pattern against explicit endpoint enumeration: 144 comparisons (patterns or masks can coincide at small size). It contracts path trees at 16,32,64,128 factors, checks agreement upon reversal of vertex ordering, and evaluates an all-ones signed read.

| Factors | Edges | Largest component magnitude bits, unsigned numerator | Signed numerator bits |
|---:|---:|---:|---:|
|16|15|77|57|
|32|31|157|119|
|64|63|318|244|
|128|127|641|492|

The integers are exact; widths exclude sign and metadata. The checker also verifies z^j != 1 for j=1,...,64 by cross multiplication. Infinite order and the rank formula for all sizes are analytical. Large cases do not generate amplitude populations.

## 5. Boundary

Symbolic relationships do not supply arbitrary independently writable amplitudes or automatically inherit the protected independent-bank code of 054. The mask-span limited character reads of 057, tree-limited weighted contraction here, and the increase in rank under infinite-order weights give separate resource contracts. The next step is to study non-diagonal gate insertions, elimination order and exact intermediate boundary growth. Neither algorithm establishes unrestricted universal gate closure, physical coherent memory or hardware speedup.

Related: [047](047_Contact_Comparative_Invariant_Phase_Gate.md), [054](054_Independent_Bank_Logical_Scaleout.md), [055](055_Recursive_Signed_Comparative_Strings_and_Cut_Rank.md), [057](057_Infinite_Order_Parity_Phase_Strings.md).
