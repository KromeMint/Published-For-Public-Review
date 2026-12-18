# 089 — Native shared-diamond contact protection on demand

Robert Aaron Lee Stewart · IAM / Prime Framework · 17 December 2026  
Research certificate, AI-assisted. Exact logical geometry, not a hardware qualification.

## Question

Is the conventional external memory protection sweep a native requirement? Return to the existing nearest-edge diamond transit plane, rather than assume an external patrol or a new RAM bank. The original [all-pair reachability record](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_ALL_PAIR_REACHABILITY_COMPARATIVES.md) establishes shared shortest-route diamonds. [061](061_Integral_Native_Diamond_Transit_Quotient.md) proves their integral comparative quotient has 1320 independent coordinates out of 1440 directed edge labels, with a 120-coordinate gradient/common-increment kernel. These are not new independent storage positions just because they appear in many diamonds. [088](088_IAM_Native_Orthogonal_Comparative_Protection.md) qualified a separate orthogonal direction plane; here we use the native nearest-edge transit field itself.

## Shared-contact theorem

Generate the 120 exact unit icosians with doubled golden coordinates. Adjacency is dot product phi/2 in undoubled coordinates. There are 1440 directed edges. At a branching distance-two endpoint pair a,b, three common neighbors supply the three shortest routes. For each unordered pair of routes, keep the oriented comparison

    C(a,m,n,b) = x(a,m)+x(m,b)-x(a,n)-x(n,b).

There are 2400 such ordered branching endpoint pairs, with three pairwise comparisons each (7200 total; 4800 when choosing only two per diamond as in 061). Each edge participates in 20 of the 7200 comparisons. Their partner edge in the same two-step route takes ten distinct values, each appearing twice. Thus at most ten comparisons through any given edge can have pairwise disjoint other-edge footprints. Exact exhaustive enumeration finds ten for every one of the 1440 edges, attaining this bound. This concerns shared shortest-route comparisons, not all chronological modes of the original diamond atlas.

For a requested edge e whose registered value is x_e, each retained comparison containing it with sign s_e gives an alternative read

    x_e = s_e ( C - sum_{j != e} s_j x_j ).

This uses only signed addition/subtraction. It holds over every additive abelian group; the executed payload uses exact ordered pairs of BigInt coefficients in Z[phi], not a residue or invented golden ternary alphabet. The full 7200 comparisons are a single orbit of left/right unit-icosian translation, so a proper subchart cannot preserve the entire action pointwise as a fixed selection. A chosen chart can be transported covariantly.

## Compact charts

A finite constraint search selects comparisons from the 60 rooted pairwise templates at the identity. Expand the selected templates by every left translation. Constrain each outgoing identity-root edge type to receive the prescribed number of contacts, forbid other-edge overlap between selected contacts, and close the template set under conjugation by the selected H6 right factor. This is a finite choice of address chart, not a new fundamental invariant or a claim that the chosen templates are canonical. The verifier regenerates and validates all selected contacts without the solver. Three charts qualify:

| Contacts per edge | Root templates | Retained comparative symbols | Local read symbols (including registration) | Exact minimum distance | Guaranteed corrected symbol faults |
|---:|---:|---:|---:|---:|---:|
| 2 | 6 | 720 | 9 | 3 | 1 |
| 3 | 9 | 1080 | 13 | 4 | 1 |
| 4 | 12 | 1440 | 17 | 5 | 2 |

All four incidences of each comparison are actual native edges. The general counting lower bound for a chart providing n independent comparison contacts per edge is n*1440/4 retained comparisons; every listed chart attains it within this four-incidence construction. This is not an optimality claim over every possible protection code.

For n disjoint contacts the direct registration plus n reconstructed values are n+1 votes, with disjoint retained symbol footprints for a given target. A fault in one retained symbol can spoil at most one vote. A strict majority therefore recovers the true target from at most floor(n/2) arbitrary symbol faults in its footprint. To prove exact distance, consider two distinct legal edge fields and choose an edge at which they differ. Their direct registrations differ; in each of the n disjoint alternate read footprints at least one retained symbol must also differ, since the reconstructed edge value differs. Distance is at least n+1. A change of only one edge changes exactly n+1 symbols, giving equality. The all-comparisons atlas has ten disjoint alternate votes but requires 7200 independently retained comparative words if every comparison is kept; no need to retain that entire set for the stated two-fault guarantee.

## Ordinary access and clock motion

Four-contact read: one direct registration + four comparative references + twelve distinct other edge registrations = 17 symbols, with no global decode, replay, or unrelated address inspection. To repair on demand and modify the requested edge, recover the thirteen affected edge values against the same pre-transaction snapshot, change the requested registration, then update its four associated comparative words. The union of this larger read/repair footprint is at most 136 symbols (not 17); an error in some other registration can be left in place until that registration is accessed. Atomicity and independent word-level fault domains are assumed. No physical gate, port count, or parallel access latency is inferred.

Use the same representative H30 action T(q)=g q h as 088. The selected charts are left-translation invariant and closed under the right H6 conjugation. Signed comparison transport reverses the comparison when the two route labels interchange. The chosen clock has four 30-tick vertex orbits, 48 30-tick directed-edge orbits and 48 30-tick four-contact comparison-address orbits. A possible *conditional* periodic service arrangement would observe the twelve outgoing edge positions at one selected root in each of the four vertex orbits; every directed edge then passes one chosen gate during a 30-tick cycle. This describes geometric coverage only, not verified gate eligibility, throughput, or a demand that an IAM implementation patrol its memory. Pure demand reads do not promise a deadline for untouched cold faults.

## Executed evidence

The [standalone verifier](Dynamic_Memory_Verification/verify_089_native_diamond_contacts.js) and [raw results](Dynamic_Memory_Verification/verify_089_native_diamond_contacts_results.json) were executed with Node.js using exact golden coefficient pairs.

- All 1440 edge footprints have ten full-atlas disjoint alternate contacts, and all three compact charts have their stated disjointness and degree. 172800 left-translation covariance checks for the four-contact chart.
- 24480 single-position and 195840 double-position tests: every position and pair within all 1440 local 17-symbol footprints, using representative nonzero signed golden changes. General magnitudes follow from the proof.
- 180 clock ticks, 2160 legal demand writes, 259200 control audit checks; 1440 injected two-fault read and repair/write trials on copies of the current dynamic state. The oracle checks the result and is not used by the access decoder.
- Separately, 12 persistent-fault episodes each carry one corrupt edge registration and one corrupt comparative reference through a full 30-tick return in the live state. Across 360 further ticks, 4320 demand reads and 720 writes pass; 24 targeted demand repairs restore the entire live record without replay. The harness deliberately avoids writes to the two damaged words during each retention period, in order to test actual persistence. The terminal full-state comparison is a test audit only.
- Negative control: derive references anew from a corrupt edge field and it becomes a valid alternative state. The geometry alone does not diagnose arbitrary legal payload substitution.

## Meaning for native memory

These comparisons are native relational observations, rather than external SECDED words. If the required comparison values are already independently preserved in the appropriate holonomy-transit state, the logical demand reader needs no dedicated duplicate comparison bank. Otherwise their retention must be accounted for: the two-contact selection requires 720 additional symbols and the four-contact selection 1440, relative to this particular 1440-edge plane. All coefficients are unbounded mathematical golden integers in this test; these are word counts, not measured bytes. The rank of the comparison field itself is at most 1320; redundancy and independent payload capacity must not be conflated.

This result neither establishes that the wider recursive carrier already retains the selected independent reference observations, nor claims they are a particular fraction of physical memory. No external DDR traffic, bandwidth, cold patrol deadline, new RAM bank, or full-carrier protection requirement follows. The next native task is to identify the independently carried comparison registers in the existing holonomy-transit system, including the phase eligibility of the *actual* contacts. Only then can we count incremental physical retention and clock costs.
