# Native temporal comparative strings under repeated interleaved entangling operations

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 067 · 16 December 2026

**Status:** Exact structured-circuit mathematical theorem and software experiment. AI-assisted preparation; not peer reviewed. No physical quantum processor, silicon resource measurement, or unrestricted efficient universal simulation is claimed.

## 1. Moving beyond the fixed entanglement structure

Preprint 066 represents a connected signed chain followed by local non-diagonal operations. It does not test new entangling gates after the local transformations. Here the native signed bridge is inserted again after each layer of local operations. The gate vocabulary is unchanged:

K=(1+i)(X+Z)/2, U=diag(1,(15-8i)/17), and CZ=K_target^dagger CX K_target.

The exact bridge identity is proved and verified in 066. Let C be the product of all adjacent CZ gates on an open n-factor chain. In each round t, apply C and then the tensor product of local gates A_jt=U^g_jt K, with g_jt in {0,1,2,3}. Start at the all-positive normalized string. The resulting chronological word alternates entangling layers, non-diagonal Hadamards and generally non-Clifford phase operations. This is not simply a fixed graph followed by local dressing. Each C consists of n-1 commuting bridges; the local round has n K gates and sum g phase gates. The gate counts in the benchmark count CZ as one logical operation, omit initialization, and do not expand CZ into three primitives.

The selected fixed topology and local exponent word are enough to specify the state, not to freely write every amplitude. The exponent word uses one byte per site-round in the program (two bits would suffice for the values alone). This is circuit-description storage, not an independently measured resident quantum-state memory or the memory required to observe it.

## 2. Native temporal relationship recurrence

For one round and one site, represent the exact local gate by the Gaussian integer numerator

A(g)=(1+i) [[17^g,17^g],[(15-8i)^g,-(15-8i)^g]]

with positive common denominator d(g)=2*17^g. The numerator columns are orthogonal and each has squared norm d(g)^2.

For L rounds, let a_j and b_j be two binary temporal strings of length L at site j, describing the computational bits immediately before each successive CZ layer in the bra and ket. The final bits after the last local gate are summed locally against a product observable O=product_j O_j, where O_j is I, X or Z in this experiment.

Write a local weight W_j(a,b) as the product over rounds t=0,...,L-2 of conjugate(A_jt[a_(t+1),a_t]) A_jt[b_(t+1),b_t], times the final factor

sum_(c,d) conjugate(A_j,L-1[c,a_(L-1)]) (O_j)_(c,d) A_j,L-1[d,b_(L-1)].

All A in this expression are the exact numerators. Every pair of adjacent site histories contributes the signed comparative (-1)^(a dot a' + b dot b'). Therefore the complete expectation numerator is obtained with the recursion

$$M_1(a,b)=W_1(a,b),$$
$$M_{j+1}(c,d)=W_{j+1}(c,d)\sum_{a,b}(-1)^{a\cdot c+b\cdot d}M_j(a,b).$$

The numerator is the sum of the last message, with denominator 2^n product_(j,t) d(g_jt)^2.

**Proof.** Expand the chronological amplitude in the intermediate computational bits on each site and round. The product of each controlled sign across every round depends only on neighboring temporal histories. In the doubled expectation expansion these signs multiply, while all local transformations and the terminal read factor are contained in W. Condition on the rightmost history pair and sum the preceding histories by induction. This gives exactly the displayed recurrence. QED.

The signed sum is a binary character transform on 2L bits. It can be evaluated in place by successive sum and difference comparatives, with 2L*4^L Gaussian additions/subtractions per spatial step and 4^L coefficient multiplications. Forming the local weights also takes O(L*4^L) Gaussian operations. Thus the count of scalar arithmetic operations grows linearly in n for fixed L, exponentially in L, with exact coefficient widths not fixed. This is a space-time tensor contraction expressed through the native signed comparative operations, not an assertion of new general tensor-network mathematics.

## 3. A local read needs only its causal strip

For an observable supported on the center factor, the result is unchanged if the circuit is restricted to that factor and L neighboring factors on either side, provided those sites exist. Each local layer preserves support. Conjugation by the full commuting CZ layer extends support by at most one site on either side: a local X acquires neighboring Z factors, while existing Z factors do not spread through CZ. This follows directly from the native controlled-sign conjugation rules. The initial product state lets the identity outside the backward support be discarded. Induction through the L rounds proves the stated strip bound (at an endpoint the strip is clipped). This is a bound for a specified local read, not for arbitrary global observations. The checker independently compares the full temporal contraction of central X against direct amplitude expansion on its 2L+1 site strip. The chosen central-X results are zero in the large battery; these tests are exact cancellations, not evidence of generic nonzero local signals.

## 4. Executed audit and resource accounting

The [verification program](Quantum_Verification/verify_067.js) uses exact Gaussian BigInt arithmetic and a deterministic pseudorandom exponent word. For 48 small circuits (2–7 factors, 1–4 rounds, two words per setting) it compares norm and two Pauli-product reads against an independently expanded forward amplitude calculation: 144 exact comparisons. For 16 large circuits (16,32,64,128 factors; 2–5 rounds) it verifies the norm exactly, checks two Hermitian Pauli-product values lie within [-1,1], and cross-multiplies the central-X result with the direct causal-strip oracle. All assertions passed on 16 December 2026. The second read uses X,Z,I in repeating spatial order; some resulting values are nonzero, others cancel. The large global reads are not independently dense-verified.

The resource measurement deliberately includes the peak coefficient width of the unscaled exact recurrence. The packed-message byte figure sums ceil((magnitude bit-length+1)/8) per real/imaginary component, with at least one byte for zero, for a single observed message vector. It is a computed serialization size, not measured host allocation, and excludes the simultaneous weight vector, temporary arithmetic values, program, and metadata. It includes intermediate complete Walsh transforms, not just post-weight messages. This is neither an information-theoretic lower bound nor a hardware memory measurement; common-scale reduction or a different read algorithm might reduce it.

| Factors | Entangling rounds | Logical operations excluding initialization | Stored exponent word bytes | Message slots | Peak packed message bytes |
|---:|---:|---:|---:|---:|---:|
|128|2|886|256|16|1888|
|128|3|1317|384|64|8848|
|128|4|1718|512|256|96608|
|128|5|2230|640|1024|2202226|

At five rounds every one of the 1024 slots was nonzero at some measured stage simultaneously, with maximum component magnitude width 9211 bits. The 128-factor global product read at that setting rounds to zero at the displayed 12-decimal resolution; the checker retains the exact integer numerator. These resource values reflect the selected circuit words and this particular unscaled algorithm; they are not worst-case or minimum memory bounds. The three-round and deeper exact global-read cases do not fit within a few KiB under this message accounting despite the small description.

## 5. Result and next limit

This explicitly tests repeated chronological interleaving of noncommuting and entangling gates without an amplitude array at large n. It demonstrates that width and observation cost can be separated from logical factor count for bounded temporal depth; it also shows where the naive unscaled comparative recurrence ceases to be a few-KiB global evaluator. An effective implementation must account for coefficient scale and temporal boundary width, not merely gate-description size. The next mathematical target is bounded-width scaled comparative contraction with certified error and observation-specific termination, benchmarked against the exact ratios above. No physical chronological port or independently writable quantum amplitudes have been established. IAM Compute remains untouched.

Related: [059](059_Native_Nondiagonal_Comparative_Read.md), [060](060_Comparative_Termination_and_Live_Relation_Rank.md), [065](065_Shared_Native_Arithmetic_One_KiB_Structured_Benchmark.md), [066](066_Native_Connected_Comparative_Strings_Bounded_Payload.md).
