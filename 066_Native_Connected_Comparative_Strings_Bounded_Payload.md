# Native connected comparative strings: bounded-payload entanglement across former pair boundaries

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 066 · 16 December 2026

**Status:** Exact structured-state proofs and bounded-precision software benchmark. AI-assisted preparation; not peer reviewed. No physical quantum advantage, fabricated processor, or general efficient universal simulation is claimed.

## 1. Advance beyond independent pairs

Paper 065 retained 64 independent two-factor states in a 1 KiB packed coefficient payload. This does not connect the pairs. Here connect all factors into one native signed comparative chain and retain local non-diagonal and infinite-order phase transformations without materializing the full amplitude population.

The native gates from 047,050,053 are K=(1+i)(X+Z)/2, CX, and U=diag(1,(15-8i)/17). The controlled sign operation CZ is exactly K_target^dagger CX K_target, since the common phase of K cancels and H X H=Z for the normalized real Hadamard H. The independent numerator test checks the identity on all four basis seeds, with common multiplier four. Thus no new controlled phase selector is assumed.

Prepare the signed chain G_n with normalized coefficients

$$G_n(x)=2^{-n/2}(-1)^{\sum_{j=1}^{n-1}x_jx_{j+1}}.$$

In the abstract gate model it is prepared by K on every factor (the common phase is irrelevant) and CZ on each adjacent pair. In particular the odd edges may be inserted first to make separate pairs, and the even edges then bridge them into a connected chain. The benchmark generates this chain by its signed formula, not by a simulated physical seam or a complete sequence of controlled exchanges at large n. The bridge identity is independently verified. No need to retain a separate edge list for this fixed topology.

For arbitrary words of local K and U, retain one local complex 2-by-2 matrix A_j per factor. The complete logical state is (tensor_j A_j)G_n, with exact normalization when the local matrices are unitary. A new local gate left-multiplies only one local matrix. These are existing native arithmetic operations applied to an existing signed string; the factorized description is a standard graph-state/tensor contraction representation, not an asserted new general quantum simulation algorithm.

## 2. Entanglement across all partitions

For a nontrivial bipartition L,R, the connected path has at least one cross edge. Let C be the binary cross-adjacency matrix, with rank r>=1. The coefficient matrix, up to row and column signs, is (-1)^(x_L^T C x_R) times the common normalized magnitude. Character orthogonality gives 2^r nonzero equal squared Schmidt coefficients 2^-r: rows indexed by the same C^T x_L coincide, and distinct characters are orthogonal. This recovers the result of 055. Exact local K and U preserve this spectrum across every cut. Hence the ideal state is genuinely multipartite entangled, not a product of smaller entangled groups. On the alternating odd-even cut for even n the cross matrix is triangular bidiagonal up to order, with diagonal ones, so r=n/2 and Schmidt rank is 2^(n/2). Contiguous single-edge cuts instead have r=1. High entanglement across one ordering does not forbid compact representation in another.

Any normalized product vector across any bipartition has squared overlap with this ideal state at most 1/2 by its largest squared Schmidt coefficient. A convex mixture of such vectors across arbitrary cuts has the same bound by linearity. Thus the computed normalized squared overlap exceeding 1/2 also certifies genuine multipartite entanglement of the mathematically represented rounded pure state. This statement does not certify physical nonlocality or a hardware quantum state.

## 3. Exact recursive read of overlap

Let A_j,B_j be possibly unnormalized local matrices. For bits a,b define w_j(a,b)=sum_c conjugate(A_j[c,a]) B_j[c,b]. Dropping the common graph normalization, the inner product of the two transformed strings is the signed sum over two binary strings, with local factors w and adjacent signs (-1)^(aa'+bb'). Define four comparative messages by

$$M_1(a,b)=w_1(a,b),$$
$$M_{j+1}(c,d)=w_{j+1}(c,d)\sum_{a,b}(-1)^{ac+bd}M_j(a,b).$$

Summing M_n gives the unnormalized inner product. Proof: condition on the last pair of bits and sum over the preceding pair. Induction gives exactly the stated double sum. The factor 2^-n is common and cancels in normalized squared overlap. Norms are obtained by using the same state on both sides. The recursion uses four complex live messages, with growing exact integer width; the verification code also retains local reference matrices. It is not a measured constant-byte read, and it does not materialize a large amplitude vector.

## 4. Bounded resident coefficient contract

Store eight signed 16-bit components per local matrix, scale 2^14. One packed array then occupies 16n bytes, plus control and any scratch. Fixed path topology is implicit in the formula, with no stored arbitrary adjacency. The implemented shared update routine uses sums, signed phase exchange, and rounding of the integer divisions by 2 and 17. The ideal local gate is unitary, so per-step Frobenius error is at most sqrt(2)/2^14, since each of eight components rounds by at most half a scale unit. Previous error is preserved in norm by left multiplication. After t local steps the Frobenius error is at most t sqrt(2)/2^14. For t<=32, signed 16-bit storage is sufficient, and 23(2^14+32 sqrt(2)) bounds the numerator magnitude, within signed 20-bit range. These widths concern local updates; no full fixed-width contraction or synthesized timing is asserted.

## 5. Executed benchmark

The [exact verification program](Quantum_Verification/verify_066.js) builds the fixed signed chain by formula, executes 32 pseudorandom local gate applications per factor in the large battery, with no stored gate history, and checks each update against the Gaussian BigInt numerator oracle. It verifies column norms and orthogonality for each final exact matrix. It evaluates exact normalized squared overlap by the four-message recurrence. For 21 small instances (2–8 factors, three each, 12 local steps per factor) it compares all three inner products against explicit independent dense expansion (63 comparisons). All 16 basis-output entries of the controlled-sign bridge identity are checked. Total rounded-step bounds checked: 17132. Peak stored magnitude 16384; peak numerator magnitude 278506. All assertions passed on 16 December 2026.

| Factors | Local gate applications | Packed coefficient payload | Global normalized squared overlap |
|---:|---:|---:|---:|
|16|512|256 bytes|0.9999996697920939|
|32|1024|512 bytes|0.9999991680273257|
|64|2048|1024 bytes|0.9999986857310091|
|128|4096|2048 bytes|0.9999973365710544|
|256|8192|4096 bytes|0.9999948530705066|

The 128-factor ideal odd-even cut has Schmidt rank 2^64; the 256-factor ideal odd-even cut has rank 2^128. This is analytic and does not enumerate those singular values. The normalized squared overlaps are rounded decimal presentations of exact BigInt ratios. The large read has no dense amplitude oracle; its exact recursive contraction is cross-checked on the small cases. In the 256-factor case the exact overlap squared numerator uses 49308 bits; verification storage and integer work are excluded from the reported coefficient array bytes. Total process memory is not four KiB.

## 6. Deliberate boundary

The chain's entangling structure is fixed before local dressing. A general entangling operation inserted after arbitrary local non-diagonal operations need not preserve this representation. One cannot replace the arbitrary-state storage requirements of the parallel compute branch by this workload's 16n-byte formula. An extension must track changes of cut rank or some other certified compressibility parameter as new inter-factor operations occur. Neither co-resident physical execution, native chronological edge writes, nor full bounded-width observation hardware is verified. Only the public-review repository is changed. This paper tests the compact connected-state proposition rather than claiming that all quantum workloads fit in a few KiB.

Related: [055](055_Recursive_Signed_Comparative_Strings_and_Cut_Rank.md), [058](058_Weighted_Phase_Tree_Read_and_Cut_Rank.md), [059](059_Native_Nondiagonal_Comparative_Read.md), [065](065_Shared_Native_Arithmetic_One_KiB_Structured_Benchmark.md).
