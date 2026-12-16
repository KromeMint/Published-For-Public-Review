# Dynamic Memory IV — Commuting native memory and process, with forward-only lazy acceleration

**Robert Aaron Lee Stewart**  
Prime Framework / String Mathematics / Icosian Arithmetic Machine  
Public-review preprint 072 · 16 December 2026

**Status:** Exact integration theorem and executed modular software benchmark. AI-assisted; not peer reviewed. No physical timing, total silicon allocation, or general acceleration guarantee is asserted.

## 1. The integration target

The first three installments establish native type selection and moment process (069), independent recursive parent/child payloads in the 5x3x2 chart (070), and write-aware live comparative acquisition (071). Here combine those mechanisms without adding an independent backing payload or repeatedly advancing every retained coefficient merely because a common process has evolved.

Reuse the 16-component native moment submodule s=(m,A0,A1,A2) of 069 and the matched-block operator F=B tensor L, with

B=[[1,0,0,0],[1,1,0,0],[1,1,1,0],[0,0,1,1]],

L=[[0,0,-1,-1],[0,0,-1,-2],[1,1,0,1],[1,2,1,1]].

The independent payload at each prefix is now one such moment vector. The full thirty-way recursive chart of 070 is extended componentwise to these vectors. This is a stated common-process model: all nodes share the same F and time parameter. Different per-node processes, variable seam operators, unknown inputs and nonadditive couplings are not silently assumed to commute. The geometry and direction chart are inherited from 070; this checker does not regenerate the full 600-cell.

## 2. Memory chart and process commute

Let M be an additive coefficient module and let E be the integral 5x3x2 encoding of 070 on a tree of n independent nodes. E and its inverse are integer linear. Thus on n vector payloads, E tensor I acts on the spatial chart index while I tensor F acts on the moment index.

**Theorem 1 (native chart/process commutation).**

$$(E\otimes I)(I\otimes F)=(I\otimes F)(E\otimes I)=E\otimes F.$$

The first identity follows from the mixed-product rule or directly from applying F to every integer linear combination of the moment payloads. For k matched blocks, replace F by F^k. Consequently the chart itself is a legitimate resident representation of the process: it need not decode the whole logical field, apply F, then encode again. This result holds over arbitrary additive modules where the given integer operators act. QED.

In particular a parent residual evolves by the same operator as an independent parent:

$$F(P_v-\sum_w P_w)=F(P_v)-\sum_w F(P_w).$$

Family totals, antipodal pair totals and signed anchors obey the same rule. The selected parent or child read remains the depth-bounded division-free reconstruction of 070.

## 3. Forward-only deferred advancement

Retain each chart vector z_i together with its last materialized matched-block time tau_i. At a requested time t >= tau_i its current mathematical value is

$$c_i(t)=F^{t-\tau_i}z_i.$$

A chart delta e applied at t replaces the pair by (c_i(t)+e,t). A read computes c_i(t) without requiring a writeback. No stored injection history, full logical backing array, reverse evolution, or search for an original logical address is required by this operational representation. A chronological counter/epoch is required in this implementation; the timestamp is process-age metadata, not a native proof of phase-only identity. Intrinsic direction selection and actual chronological seams remain separate. In particular this is indexed software, not a new physical RAM-free port.

**Theorem 2 (lazy equivalence).** Given the same ordered known deltas and common autonomous F between event boundaries, the deferred representation equals eager evolution of the complete chart at every requested boundary.

Proof: initially z_i is the opening chart and tau_i=0. For an interval with no delta at i, the semigroup identity F^a F^b=F^(a+b) ensures that the stored pair yields the eager value at every later time. A delta updates the eager value exactly and resets the reference time. Induct on the ordered events separately for every chart coordinate. Apply Theorem 1 and the inverse chart to obtain the same logical field as eager evolution. QED.

A node delta still changes at most five chart vectors (070). Each of those vectors advances independently to the current event time and then accepts its signed delta. The other stored pairs need no write merely to account for elapsed common evolution. Reads traverse selected lineages, advancing only the chart vectors needed for that read. Concurrent additive batches retain the order-independent final value if all deltas occur at the same boundary; sequential intermediate observations are not atomic.

The exact forward formula of 069 gives F^k via L^k and the terminating moment factors k, binom(k+1,2), binom(k,2), binom(k+1,3). The integer factors are reduced into the coefficient domain, with no division of arbitrary payloads. Repeated squaring requires O(log k) fixed-size matrix products. At k=0 no transport is needed and k=1 uses the direct signed step. A write therefore touches at most five resident vector slots with O(log k) forward arithmetic per touched slot; a read at depth d involves O(d+1) chart accesses and at most O((d+1) log(1+K)) arithmetic for maximum relevant gap K, with fixed vector dimension. This is not a hardware throughput claim.

## 4. Observation evolution and live writes

For any fixed integer linear spatial observation row A (one independent node, its immediate child sum, or a prescribed comparative), the sixteen-component observation commutes with the common process:

$$A(Fs)=F(As).$$

After sampling r=A s(t0), retain r and its time. In the absence of further writes its current value is F^(t-t0)r. At a known write delta at t, add A delta to the advanced observation. The same invariant as 071 now includes process evolution as well as live writes. Induction on sample, time advance and delta establishes that every acquired observation equals the current observation of the actual field. No historical replay is necessary. A full invertible observation basis can recover the complete final field; the present test acquires a selected subset only, and independently checks the full recursive field at completion. It does not claim to implement the complete 1320-row diamond schedule of 071 inside the recursive tree.

For an immediate-child sum, A delta is delta precisely when the written node is one of those children. For a single-node read it is delta precisely when the node is the target. The checker scans the small acquisition list on each write; a sparse reverse-incidence index as in 071 could remove this scan at its own metadata cost. No such optimization is credited here.

## 5. Executed experiment and resource ledger

The [standalone verifier](Dynamic_Memory_Verification/verify_072.js) executes exact modular arithmetic over 2,30,65521 (ordinary integers remain exactly representable at the tested widths: a four-term matrix dot product is below 2^35, and the binomial terms are computed using BigInt before reducing). It initializes every logical node independently from a deterministic seed, encodes the resident chart, and advances an explicit eager reference by one direct native step per node per matched block. No dense logical array is used by the deferred evaluator after initialization; the eager oracle is retained solely for validation.

Sparse cases: depth two, 931 independently populated 16-component nodes, 256 blocks, four mass-component write requests every eighth block (including root and internal-parent events). Acquire 32 individual-node and eight immediate-child-sum observations at staggered times. Read selected nodes throughout, and decode every node at the final boundary. Dense control: depth one, 31 nodes, 64 blocks, write every node and read every node at every block, with 32 staggered observations. The dense case is smaller deliberately to expose the cost of eager access, not a matched hardware throughput comparison.

### Sparse cases including final full decode and observation flush

| Modulus | Eager node-block steps | Chart forward-jump calls | Zero-gap calls | One-gap direct steps | 4x4 matrix products | 4-vector products |
|---:|---:|---:|---:|---:|---:|---:|
|2|238336|5371|1213|3|33439|16620|
|30|238336|5389|1152|3|35636|16936|
|65521|238336|5366|1214|3|34149|16596|

The total forward-jump calls include the observation advances, reads and prewrite advances. Zero gaps do no process arithmetic; one gaps use direct steps; longer gaps incur the listed matrix products, matrix-vector products and moment scales. Matrix products are not unit-cost equivalents of a direct signed block. The counts are not measured speedup or energy. For modulus 30, the online phase before final decode/flush uses 819 jump calls, 4726 matrix products, 2800 matrix-vector products and 16800 moment scalar multiplications. The final full-field read is explicitly counted rather than hidden. No caching of powers or of read results is assumed.

### Dense negative control

In every dense run there are 1984 eager node-block steps and 14802 total deferred calls (including final flush), of which 11610 have zero gap and 3192 are one-gap direct steps. The longer-gap acceleration is never used. Additional reconstruction and observation work remains. Thus this deferred implementation has more direct process steps than the eager reference in the dense regime; the theorem of equivalence is not a universal acceleration theorem. A practical scheduler may choose an eager mode when access density is high. No adaptive policy is implemented here.

### Resident representation

| Resource | Sparse depth 2 | Dense depth 1 |
|---|---:|---:|
| Independent moment coefficients |14896|496|
| Actual packed Uint16 chart bytes |29792|992|
| Actual Uint32 chart timestamp bytes |3724|124|
| Chart plus timestamp bytes |33516|1116|
| Acquired vector slots |40|32|
| Observation coefficient bytes if packed as Uint16 |1280|1024|
| Observation timestamp bytes if packed as Uint32 |160|128|

The first two array byte counts are actually queried. The observation counts are packing estimates, not actual JavaScript allocation (the observations use ordinary arrays and objects). The chart timestamp storage is additional overhead, not extra independent payload. Geometry, loop metadata, local arrays, modular arithmetic scratch, source code and the independent oracle are excluded. No physical RAM-free claim follows.

Across all six runs: 720960 eager node-block reference steps, 6336 write requests, 101760 local scalar checks, 46176 final full-field scalar checks and 3456 final acquired-observation scalar checks. All assertions passed. The [full result log](Dynamic_Memory_Verification/verify_072_results.json) separates online counts from final acquisition costs.

## 6. Consequence and remaining boundary

This shows a common native process acting directly on recursively expanded information, with bounded local writes, depth-bounded access, and live observation correction. It gives a specific acceleration mechanism: process advancement is demanded by access, not by enumeration of all resident nodes at every matched block. The efficiency depends on the gap and access pattern; it cannot be inferred simply from the recursive population size. This is a conventional deferred-evaluation algorithm applied to the author's native chart and moment operators, not a claim that deferred evaluation itself is newly discovered.

The next installment must qualify different clocks, signed contacts and co-resident interactions; those are not covered by a common F. In particular a seam that changes the process operator or mixes nodes must be processed at the event, or represented by a separately proved intertwining relation. We have not demonstrated silicon latency, arbitrary process-independent host sharing, atomic simultaneous writes or full native phase-only age recovery. IAM Compute remains unchanged.

Provenance: [069](069_Dynamic_Memory_I_Where_Equals_What_and_Forward_Acceleration.md), [070](070_Dynamic_Memory_II_Native_Recursive_Expansion_and_Parent_Access.md), [071](071_Dynamic_Memory_III_Intrinsic_Phase_and_Live_Acquisition.md), and the original [Where = What research](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-08/IAM_Where_Equals_What.md) and [native recursive coexistence](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-14/IAM_NATIVE_532_RECURSIVE_COEXISTENCE.md).
