# IAM-AI-008 — Native recursive carrier relationships and nested weight-state representation

Robert Aaron Lee Stewart · Prime Framework / String Mathematics / IAM  
17 December 2026 · Version 2.1 · Preprint for public review

**Scope.** This replacement draws on the original December 13–15 mathematical development and the public architecture preprint 011. It establishes the geometric and information-theoretic substrate for nested adaptive weights. It does not assert a completed learning law. The earlier publication-stage ternary selector is not an IAM architectural definition; it is preserved separately as an [editorial experiment](verification/editorial/008_Recursive_Selector_Reference_v1.md). AI-assisted preparation; not peer reviewed.

## Abstract

Native recursive information is expressed through ordered relative directions on the signed 600-cell, not through arbitrary stacked output selectors. Thirty signed pure unit directions form five six-direction families, each containing three antipodal axes. A recursive lineage is a sequence of these directions, not a new geometric vertex at every endpoint. We prove exact phase covariance of the ordered lineage, a division-free hierarchical coordinate transform, independent parent/child state recovery and local write support. The same residual representation applies multiplicatively to a common cyclic H3 chart. Existing diamond-locality records establish a shared two-dimensional terminal core and fifteen selectively writable relative coordinates in a four-tick branching diamond. Reported native software records distinguish independently retained payload, geometric routing and the candidate contact schedule. These results specify constraints that a native nested weight mechanism must satisfy; they do not recover the original complete adaptive evolution of those weights.

## 1. Exact geometry and recursive lineage

Let φ=(1+√5)/2, φ²=φ+1. The pair (a,b) represents a+bφ and has product

$$(a,b)(c,d)=(ac+bd,ad+bc+bd).$$

The binary icosahedral group G=2I consists of the 120 unit Hamilton quaternions of the 600-cell: eight signed coordinate units, sixteen signed half-units and 96 even coordinate permutations of (0,±1,±φ,±(φ−1))/2. Quaternion conjugation gives inverse on this group. The thirty pure units form U={u∈G:Re(u)=0}. Their perpendicular axis triples comprise five disjoint six-element families, each conjugate to {±i,±j,±k}, as enumerated in the original architecture research.

For a base q∈G and ordered directions u_1,...,u_d∈U, define

$$q_0=q,\quad q_j=q_{j-1}u_j.$$

**Theorem 1 — lineage and covariance.** There are 30^d distinct full ordered histories for each base q. For common transport C(x)=axb with unit a,b∈G, the relative directions transform by u_j↦b^-1u_jb.

**Proof.** The full ordered history recovers u_j=q_(j−1)^-1 q_j, proving injectivity. Moreover

$$(a q_{j-1} b)^{-1}(a q_j b)=b^{-1}u_j b.$$

Conjugation preserves pure unit quaternions and their antipodal relation. Thus the transformed history uses the same direction alphabet, with its actual relative directions permuted. ∎

The original prefix census is:

| Depth | Ordered words per base | Distinct endpoints | Endpoint multiplicity : population |
|---:|---:|---:|---|
| 1 | 30 | 30 | 1:30 |
| 2 | 900 | 120 | 4:30, 6:40, 10:48, 30:2 |
| 3 | 27,000 | 120 | 120:2, 200:48, 216:40, 284:30 |

Endpoint equality is not full lineage equality. Independent values associated with coincident endpoint histories require independent retained information or a proved equivalent encoding. No extra physical vertices are created by the count.

## 2. The native 5×3×2 child chart

Index the pure directions by family i∈{0,...,4}, axis j∈{0,1,2}, sign k∈{0,1}. The partition is geometric; anchor order and omitted coordinates are explicit chart conventions. Let x_ijk be values in any additive abelian group. Define

$$A_{ij}=x_{ij0}+x_{ij1},\quad F_i=\sum_j A_{ij},\quad S=\sum_i F_i.$$

Retain S, four F_i, two A_ij per family, and one x_ij0 per axis: exactly 1+4+10+15=30 coordinates.

**Theorem 2 — exact child transform.** This representation is bijective with the thirty independently variable child values over any additive abelian group.

**Proof.** Reconstruct the omitted family by F_4=S−Σ_(i=0)^3 F_i, each omitted axis by A_i2=F_i−A_i0−A_i1, and each omitted sign by x_ij1=A_ij−x_ij0. These formulas recompute the original retained coordinates exactly. They use no division and so remain valid over residue rings, including characteristics 2, 3 and 5. ∎

An isolated child increment changes S, its family if retained, its axis total if retained, and its sign anchor if retained. Thus at most four chart coordinates change. The exact support census is 1 direction touching one coordinate, 7 touching two, 14 touching three and 8 touching four. This is a logical write-support bound, not measured physical latency.

A flat chart of 29 anchor differences and the sum fails when 30c=0 for a nonzero scalar c: adding c to all children is invisible to that chart. The native hierarchical codec avoids this loss. The earlier prefix record also gives a valid flat alternative (sum, anchor, 28 differences) with a less local anchor update.

## 3. Independent parent states, residuals and nested weights

A parent derived as the sum of its children is not an additional independent variable. To allow independent parent values P_v, use the original recursive residual construction:

$$R_v=P_v-\sum_{w\text{ child of }v}P_w.$$

At leaves retain their own values, directly or through the child chart above.

**Theorem 3 — independent recursive state and selective update.** On a finite rooted tree, the map from all independent P_v to residuals and leaf values is bijective. For logical changes δ_v,

$$\Delta R_v=\delta_v-\sum_{w\text{ child of }v}\delta_w.$$

**Proof.** Recover a parent by adding its residual to the recovered child values, beginning at the leaves. Equivalently its value is the sum of all internal residuals and all leaves in its subtree, by cancellation of intermediate values. Subtract the residual definitions before and after a change to obtain the update equation. ∎

Consequently an isolated internal logical change affects at most its residual and its immediate parent's residual. A leaf change affects at most four child-chart coordinates plus its parent's residual. Other independent logical values remain unchanged after decoding. A parent read may need a subtree contraction. The result supplies an exact representation for values nested within values and for their independent changes. It does not say which changes a learning rule should generate.

For a full 30-direction recursive tree of depth d, independent parent-and-leaf values number Σ_(j=0)^d 30^j. If parents are only derived aggregates the number of independent leaf values is 30^d. These are representation dimensions, not physical device capacity.

### Native multiplicative H3 form

In the common oriented cyclic order-three chart H={1,h,h^-1}, define

$$R_v=P_v\left(\prod_w P_w\right)^{-1}.$$

For a logical relative change D_v=P'_vP_v^-1,

$$R'_v=R_vD_v\left(\prod_w D_w\right)^{-1}.$$

**Theorem 4.** This is the multiplicative version of Theorem 3, with the same independent-state and support properties in the common cyclic chart.

**Proof.** H is abelian, and the isomorphism from powers h^k to exponents modulo three transports the additive theorem and its inverse. Alternatively use the defining products directly, commuting factors within H. ∎

This formula is not generally valid for arbitrary noncommuting icosian payloads. Such a generalization requires specified factor order and transported residuals. The original group-valued benchmark explicitly restricts the chart. Identity is a retained state, not absence.

## 4. Native diamond comparative locality

The original research defines a shortest-edge directed acyclic diamond between two native vertices q,r. At chronological slice k, its vertices satisfy d(q,v)=k and d(v,r)=d(q,r)−k. Edges join consecutive slices. For an independent additive directed-edge field, a path total is the sum of its edge labels; a route comparative is a difference of two such totals.

**Theorem 5 — embedding of local contrasts.** Every difference of two subpaths with common endpoints in a shortest-path diamond is also a full route contrast after adding a common admissible prefix and suffix.

**Proof.** Extend both subpaths by the same source-to-start and end-to-destination paths. Both are full shortest paths by the slice conditions. The common contributions cancel, leaving the original contrast. Conversely full route differences are included among comparisons with maximum span. ∎

The source enumerated the exact contrast spaces over GF(2) and GF(3):

| Branching depth | Endpoints per base | Full contrast rank | First span attaining full rank |
|---:|---:|---:|---:|
| 2 | 20 | 2 | 2 |
| 3 | 30 | 7 | 2 |
| 4 | 20 | 22 | 2 |
| 5, antipodal | 1 | 11 | 5 |

For each rich four-step diamond, three rich suffixes have rank seven each and share a two-dimensional comparison core. The pooled suffix rank is seventeen, so after quotienting by the common core their three five-dimensional complements form a direct sum. In detail the quotient dimension is 17−2=15=3(7−2); the sum map from the three quotients is surjective onto that span and has equal source and target dimensions, hence injective. The full rank decomposes as 22=5+2+3×5. These ranks are recorded finite enumerations, not assumed to follow for every unrelated graph.

The subsequent original selective-write study verifies fifteen disjoint edge supports with read/write product identity on all forty root/field schedules. If A denotes the fifteen chosen read rows and D the columns of their write increments, AD=I implies that writing Dδ changes the selected coordinates by precisely δ. Disjoint support permits the logical increments to commute. The pinned core and reference totals are preserved in this test. It does not imply that every other overlapping diamond is unchanged or that all corresponding physical contacts are simultaneously eligible.

## 5. Recorded original evidence

| Dated development record | Recorded result |
|---|---|
| Recursive diamond locality, Dec 13 | 24,992 route-contrast reconstructions |
| Selective recursive branch write, Dec 13 | 16,500 local trials; 40 joint schedules |
| Gauge write optimality, Dec 13 | 2,880 alternate edge checks |
| Native recursive prefix, Dec 14 | 32,400,000 independent explicitly stored 30-state symbols; 100,000 mixed ticks and writes; 97,200,000 full decoded-symbol comparisons |
| H3 group-valued recursive memory, Dec 14 | 8,937,600 resident bytes; 44,688,000 full comparisons; conditional contact schedules |
| Scale-link cascade audit, Dec 15 | 432,000 parent-gate comparisons; candidate signed-return coupling, not an established physical seam |

These are separate historical software results and were not rerun in preparing v2.0. They are not predictive learning accuracy or training time. The large prefix field explicitly stores independent coefficients; the original benchmark reports a uint8 operational array, not information manufactured by routing. The H3 source reports 60 singular configurations among 225 nonempty contact subset pairs, including four among nine antipodally closed configurations. Chronological eligibility and noninterference remain load-bearing requirements. The original record preserves these negative controls.

## 6. Native boundary of the learning claim

The geometric prefix, the collective/residual representation, and the eligible local comparative are original mathematical components of the nested architecture. In particular the weight-state representation should not be replaced by a generic tree of selectors or additive bank stacking and then measured as though that were the original IAM.

What is not established by these sources alone is the complete adaptive law specifying which eligible contact changes which weight-state residual, how the change is generated by its String relationship, how nested interactions are scheduled and how learning closure is recognized. The original architecture document explicitly distinguished the conserved structural kernel from a candidate learned store and left the update rule to the compiler and attribute-preservation specification. Later resident and streaming prototypes demonstrate particular update laws, not the missing original law by implication.

The proper conclusion is an exact native representation and scoped write semantics, not a completed proof of recursive holonomic learning. No replacement learner is introduced in this version.

## 6.1 Original learning-state correspondence and admissible writes

The original architectural account (Part IV.1) proposes a specific correspondence: center injection and shell propagation supply the forward passage; the edge-to-center seam supplies inter-scale connection; reciprocal seam exchange supplies the candidate backward channel; and the conserved 25-kernel is a candidate learned store. Its own qualification is explicit: conservation of the kernel is structurally verified in that account, but its evolution as a learned weight is not. The twelve-scale count of 300 kernel dimensions is a historical architecture-model count, not a new independent-state capacity measurement.

The later TOPO compiler defines 95 writable channels and 25 protected channels per group and restricts placement to twelve cell-center injection ports. It explicitly excludes the protected kernel from ordinary placement. This is an operational distinction, not a new geometric theorem about every implementation. If K denotes a protected logical read and an admissible update U satisfies K(U(s))=K(s) for every state s, any finite composition of such updates preserves K(s) by induction. Therefore ordinary protected placement cannot by itself produce an arbitrary adaptive change of K. A conserved relationship may still constrain an evolving weight representation, but a change to that representation must be specified by the actual native contact law. Neither the residual identity of Section 3 nor a successful selective write determines the law generating that change.

This separates three objects that must not be conflated: the structural conserved quantity, the independent resident state expressed in the recursive chart, and the actual admissible evolution of the learning relationship. The first two are not substitutes for the third. The recovered source does not justify introducing an externally prescribed optimizer or selector to fill the missing operation.

The [original architectural learning correspondence](verification/native/Original_Architecture_Learning_Correspondence.md) and [TOPO placement source](verification/native/Compiler/topo_compile.py) are included as documentary evidence. The source is a historical compiler with floating-complex interference encoding and development dependencies; it is not republished as an exact adaptive learner.

## 7. Provenance

The following public copies reproduce the original dated Math repository records byte-for-byte. Their relative references to original development scripts and logs are historical; the full private execution environments have not been republished here.

- [Native recursive prefix and parent constraint](verification/native/recursive/IAM_RECURSIVE_NATIVE_PREFIX_AND_PARENT_CONSTRAINT.md), commit 9025e04d65c0de7b9fa7d7ad7e0f7163f651232f.
- [H3 contact populations and group memory](verification/native/recursive/IAM_H3_NATIVE_CONTACT_POPULATION_AND_GROUP_MEMORY.md), 1949b896c708926909cb379cd554b98f5aaf3fec.
- [Recursive diamond locality](verification/native/recursive/IAM_RECURSIVE_DIAMOND_LOCALITY.md), 4518125bf92583d451ed743e6db2de8f05bacff6.
- [Selective recursive branch write](verification/native/recursive/IAM_SELECTIVE_RECURSIVE_BRANCH_WRITE.md), 041081155a5558ab0b60d9d8ab26f81361a826f2.
- [Gauge write support optimality](verification/native/recursive/IAM_GAUGE_WRITE_SUPPORT_OPTIMALITY.md), eb19a73586386a514e43b43a6e38731e89114c86.
- [H30 corpus cascade propagation audit](verification/native/recursive/IAM_H30_CORPUS_CASCADE_PROPAGATION_AUDIT.md), 9ad4745c647ac511d81f3d81ede929eeab787ab8.

The separately published [native pentlet and recursive carrier architecture](../011_Native_Geometric_Computation_Pentlet_and_Recursive_Carrier_Architecture.md) provides the original 5×3×2 representation and independent parent theorem in their architectural context. [AI-010](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md) supplies the native finite String comparison and closure foundation.

All rights reserved. Public review does not grant a license for reuse, training or redistribution.
