# Recursive diamond locality — 2026-12-13

Continuation of IAM_FIRST_REGISTRATION_BRANCH_CONDITIONING.md. Fresh executed iam_recursive_diamond_locality.py, imports existing iam_all_pair_diamond_audit.py and paired_fold_audit.py. All 120 identity-rooted endpoint cases; both GF(2) and GF(3). Earlier exact covariance transfers results to all roots and fixed H30 phases. No earlier source modified. Scope shortest native-edge DAGs, independent additive directed-edge labels.

## Local comparisons generate all shorter branching diamonds

For any two vertices u,v of a diamond separated by k chronological slices, enumerate every directed u-to-v subpath; take differences of their edge-incidence rows. These local contrasts can be embedded into full source-to-sink path differences by adding a common prefix and suffix. Hence they lie in the full route contrast space. Conversely the full path differences occur when k is the diamond depth. Incrementally span all local contrasts by increasing k. Exact rank:
- branching depth 2 (20 endpoints per root): rank 2 already at span 2.
- branching depth 3 (30 endpoints): 8 span-two contrast rows, rank 7; no additional dimensions at span 3.
- branching depth 4 (20 endpoints): 28 span-two contrast rows, rank 22; no additional dimensions at spans 3,4.
- antipodal depth 5 (one endpoint): no nontrivial comparisons at spans 2,3,4; rank 11 first at span 5.
Unique-route diamonds have zero rank. This is an exact difference in comparative locality: the three- and four-tick branching diamonds admit a basis of two-tick reconvergent route comparisons. Antipodal paths remain distinct until their endpoint. No physical two-tick gate or zero-cost access is asserted.

Constructed basis from original local comparisons in increasing span, modular elimination to express every full path contrast as a combination of basis observations. 24,992 scalar reconstruction checks using 16 random edge-label vectors per branching case per field; all pass. This is a constructive local read, with offline basis extraction, not a native hardware write or free storage.

## The shared two-dimensional recursive core

For each of the 20 four-step branching endpoints at identity, take its three rich first choices, each a three-step suffix diamond with rank seven. Every pair of suffixes shares six vertices and seven edges, cycle-space intersection rank two (computed by rank of combined path rows). The triple intersection has five vertices, six edges, cycle rank two; exact additional check: common chronological populations at original depths 0..4 are (0,0,1,3,1). Each pair intersection contains the same triple core plus exactly one extra edge. Thus the common comparison space C has dimension 2 and is precisely the two-tick three-path diamond at the final two transitions. Pairwise intersection equals C. The pooled suffix rank is 17, so the three quotient subspaces by C form a direct sum: 17-2=3*(7-2)=15. This follows from quotient dimensions and spanning rank, not pairwise intersections alone.

Thus the exact dimension accounting is 22 = 5 initial contrasts + 2 common suffix contrasts + 3*5 additional suffix contrasts. The choice of complementary basis is not canonical. Each rich suffix contributes five additional independent directions relative to the shared core; the core may not be counted three times. No independent physical memory capacities inferred. All assertions passed, including both field ranks. Existing source unchanged.

## Reproduction
Run OPENBLAS_NUM_THREADS=1 python iam_recursive_diamond_locality.py alongside the prior audit dependencies. Raw output:
```
depth, full contrast rank, cumulative rank by local comparison span 2..depth, raw comparisons by span : root count
(0, 0, (), ()) : 1
(1, 0, (), ()) : 12
(2, 0, (0,), (0,)) : 12
(2, 2, (2,), (2,)) : 20
(3, 0, (0, 0), (0, 0)) : 12
(3, 7, (7, 7), (8, 7)) : 30
(4, 0, (0, 0, 0), (0, 0, 0)) : 12
(4, 22, (22, 22, 22), (28, 42, 26)) : 20
(5, 11, (0, 0, 0, 11), (0, 0, 0, 11)) : 1
rich four-step suffix overlaps (pair shared vertices, edges, intersection rank; triple vertices, edges, rank; pooled rank)
(((6, 7, 2), (6, 7, 2), (6, 7, 2)), 5, 6, 2, 17) : 20
exact route contrast reconstruction checks 24992 PASS
```
Additional independent intersection check on 20 cases verified common slice counts (0,0,1,3,1) and one extra edge per pair. Next test actual eligible local compare/write gates and conservation of the shared core during concurrent branch changes. Vertex-derived edge gradients telescope, so independent edge contrast information is conditional on the stated edge-field model. No new physical alpha, full atlas, arbitrary-tick physical access, or hardware capacity conclusion.