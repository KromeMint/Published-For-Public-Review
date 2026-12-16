# Dynamic Memory V — Independently clocked recursive carriers and signed contact transactions

**Robert Aaron Lee Stewart**  
Prime Framework / String Mathematics / Icosian Arithmetic Machine  
Public-review preprint 073 · 16 December 2026

**Status:** Mathematical integration theorem and executed software reference. AI-assisted; not peer reviewed. Conditional contact model, not a physical seam-enable proof, hardware throughput benchmark or new physical storage-density result.

## 1. Native foundation and the precise extension

The preceding installments establish intrinsic type and forward process (069), independent recursive parent/child information (070), phase-selected live acquisition (071), and common-process commutation with recursive chart encoding (072).

The original [Where = What](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-08/IAM_Where_Equals_What.md) distinguishes signed folded mass and direct dynamic moment modes, and proposes signed cross-seam copying from the contracted mass into the destination direct a-mode. The [Q8 recursive residual contact audit](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-14/IAM_Q8_RECURSIVE_RESIDUAL_CONTACT.md) proves correspondence of ordered histories at conditional contacts in a placed native/conjugate odd-shell chart, with 240*6^d common histories at depth d. Its actual depth-three software audit reported 186480 pair swaps across three events. This paper does not regenerate that odd-shell placement, 36-family assignment, or full seam interface.

We extend the recursive moment chart to multiple independently advancing banks. In the test, each bank has one root and a complete depth-two native 30-way tree (931 nodes). Each node holds one independently populated 16-component moment vector. Three banks run at deliberately selected model rates 1,2,3 matched blocks per global scheduling unit. These are test rates, not measurements or recovered hardware clock ratios. At two externally supplied contact boundaries, 495 and 990, the first two banks exchange selected signed payloads and then both send directed mass contributions to the third. These boundary labels are motivated by the archived signed recurrence; neither the rates nor the negative relative exchange sign are derived from that recurrence. In particular common antipodal reversal of both banks does not imply a relative minus sign. We deliberately test an imposed relative sign to expose sign loss.

## 2. Independent clock theorem

Let E be the integral recursive chart from 070 and F=B tensor L the 16-dimensional native moment process from 069. In bank b, let k_b(t) be its nondecreasing local matched-block count. Between contact or write events the field advances by I tensor F^(k_b(t')-k_b(t)). Since E acts on the spatial index only, its componentwise extension commutes with every such bank-local advance. Therefore retain each chart vector z_bi at its own previous count k_b(tau_bi). Its current value at t is

$$c_{bi}(t)=F^{k_b(t)-k_b(\tau_{bi})}z_{bi}.$$

No global clock equality is needed. The proof of 072 applies separately to every bank. A contact is an ordered event, not part of an unforced gap. Materialize the selected participating vectors at their actual local counts, compute the prescribed contact deltas, and apply them through the existing recursive chart. This retains the exact eager field at every event boundary by induction: the local semigroup gives the correct opening values and the integral chart maps the logical deltas exactly.

The reference uses global scheduling timestamps and known rates, not a native counter-free age decoder. Between events it does not need to enumerate every stored node. A seam that changes a bank's rate or process requires an explicit boundary or another proved propagation law.

## 3. Signed exchange and simultaneous additive contacts

For a pair of selected moment vectors a,b expressed in a compatible chart, define the model exchange (a,b)->(s b,s a), where s=+1 or -1 is the relative signed contact convention. The corresponding deltas are (s b-a,s a-b). Both must be computed from the opening pair before either update. The exchange is its own inverse. Each logical delta affects at most five chart vectors by 070, independently of depth. This is a mathematical paired transaction, not an atomic bus protocol.

For the folded-to-direct type coupling let C(m,A0,A1,A2)=(0,m,0,0). This is the moment-coordinate version of adding the contracted folded source to the destination a-mode in the original research. For a prescribed frame map R on the four-vector, replace m by Rm; the test specializes to R=sI. When two known additive contacts contribute d1,d2 to the same destination, retain the same opening source snapshots and apply d1+d2. The order of addition is immaterial. More generally any finite prescribed set of additive edge contributions with frozen sources gives delta_v=sum incoming contributions, and E maps the sum to exactly the sum of its chart deltas. Multiple writes to a shared chart residual do not by themselves create a conflict in the final value. Actual intermediate observations or finite-width overflow can still require transaction control. Two overlapping replacement swaps need not commute; e.g. (12)(23) and (23)(12) are distinct permutations of three independently populated values. They must be ordered or given a separately defined joint map. This test uses disjoint pair exchanges followed by additive contributions to a third bank; the two stages are intentionally ordered.

A contact cannot generally be moved through an unequal clock interval. For signed exchange, commuting with bank-local evolution would require equal powers of F on the two exchanged spaces. For the directed coupling it would require F_B^q C=C F_A^p. Even with the same one-block process this C is not an intertwiner: on a pure mass input, F C produces A0 and A1 contributions while C F produces only A0. The distinction is exact over the tested residue domains. Hence a scheduler cannot treat contact as an arbitrary commuting adjustment to a deferred interval. The test includes unequal-rate negative controls comparing Fv and F²v for 120 generated vectors per domain.

## 4. Common ordered histories

The verifier regenerates the 120 doubled golden quaternions and the 5x3x2 partition from 070. The six rational pure directions are the signed coordinate axes; they are fixed by golden conjugation. Starting at the common reference root, words in these six directions give identical ordered local histories in the native and conjugate description. There are 1+6+36=43 common prefixes through depth two. This is the local one-root specialization of the earlier correspondence, not the full 240-root odd-shell field. The test uses the same chart index for each shared prefix in all three banks, and a supplied signed frame relation at contact. It does not reconstruct absolute placed seam geometry or a chronological enable.

## 5. Executed benchmark

The standalone checker reuses 070's exact geometry and chart construction, and 069/072's forward formula, with one typed coefficient array per moment component and a shared timestamp per chart vector within each bank. All independent values are populated initially. The eager oracle advances every node for every local block, applies the signed exchange by direct assignment, and updates the directed destination moments independently. The deferred evaluator obtains opening vectors via recursive lineage reads and applies chart deltas. All three fields are fully decoded at initialization and after both contact boundaries. The sign-ignored control counts selected negative exchanges whose opening source differs from its negation. In binary the sign necessarily aliases; that is not a failure of the signed model. The clock control compares one versus two matched steps on the same opening vector.

| Modulus | Eager node-block steps | Signed exchanges | Directed contributions | Full decoded scalar checks | Sign-ignored discrepancies |
|---:|---:|---:|---:|---:|---:|
|2|5530140|86|172|134064|0|
|3|5530140|86|172|134064|43|
|5|5530140|86|172|134064|43|
|30|5530140|86|172|134064|43|

Totals: 22120560 eager reference node-block steps, 344 signed exchanges, 688 directed contributions, 372 external mass write requests, 536256 full-field scalar comparisons, 5504 scalar positions checked for additive order-independence, 480 unequal-clock discrepancies and 129 sign-ignored discrepancies. All positive assertions passed. The counter called conflictChecks counts scalar positions, each checked by the merged-update and order-independence predicates; it is not a physical conflict-rate measurement.

Each run has 2793 independent moment vectors, 44688 independently retained scalar components, 44688 bytes of actual uint8 coefficient arrays and 11172 bytes of actual uint32 timestamp arrays. The byte counts are derived from the allocated dimensions and element widths. These are per-run payload and age metadata, not total host memory. The verifier retains explicit eager reference arrays separately; geometry tables, objects, arithmetic scratch and execution code are excluded. The three rates and contact events are deterministic experiment choices. Full result counts include final audits and the clock-control forward calls, so no speedup is inferred from comparing their unlike costs.

[Executed verifier](Dynamic_Memory_Verification/verify_073.js) and [full JSON results](Dynamic_Memory_Verification/verify_073_results.json).

## 6. What is established and what is not

The integrated series now provides an exact conditional co-resident computational model: native type selection, expandable independent prefix information, bounded chart writes, forward deferred processing, live acquisition, and explicitly ordered signed interactions between differently advancing banks. It separates process state, identity of the chosen relationship, and actual independently retained coefficients. It does not require a common rate for every bank.

The remaining decisive physical qualification is to derive the actual available contact events, signed frame transport and conflicts from the native clock/helix/seam state, rather than supply them. The [interstation phase proof](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-15/IAM_INTERSTATION_LINEAGE_PHASE_READ.md) recovers phase modulo 330 and conditional B/C phase modulo 990 with retained station lineage, and gives a counterexample to bare pose/center sufficiency. Preserve that negative control. Neither this publication nor the earlier conditional contact theorem establishes physical chronology, shared-port bandwidth, measured silicon acceleration, or unrestricted storage density. The next work can target counter-free bounded age recovery with an explicit alias analysis and resource-accounted native contact enable.

Provenance: [069](069_Dynamic_Memory_I_Where_Equals_What_and_Forward_Acceleration.md), [070](070_Dynamic_Memory_II_Native_Recursive_Expansion_and_Parent_Access.md), [071](071_Dynamic_Memory_III_Intrinsic_Phase_and_Live_Acquisition.md), [072](072_Dynamic_Memory_IV_Commuting_Memory_and_Process_Acceleration.md), original Where = What (blob 11cfbf2643cf994e851805bc18cebfdcdf5c0a4d), Q8 recursive residual contact (blob b6388ee0147763d819e3e4ea5ae49fd805e39991), interstation phase read (blob f1d3272a12174b0564787361781a22a6c06acb61). IAM Compute remains unchanged.
