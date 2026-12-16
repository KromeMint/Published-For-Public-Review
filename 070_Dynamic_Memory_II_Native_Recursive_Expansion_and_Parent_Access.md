# Dynamic Memory II — Native recursive expansion and depth-bounded parent access

**Robert Aaron Lee Stewart**  
Prime Framework / String Mathematics / Icosian Arithmetic Machine  
Public-review preprint 070 · 16 December 2026

**Status:** Exact geometric and additive chart theorems, with fresh executed modular software verification. AI-assisted; not peer reviewed. Second installment of the dynamic-memory series. No new physical storage density, arbitrary independent payload without retained state, or measured silicon throughput is asserted.

## 1. Expansion begins with native relationships

The [December 14 native 5x3x2 recursive coexistence research](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-14/IAM_NATIVE_532_RECURSIVE_COEXISTENCE.md) established that the thirty signed pure unit icosian directions partition into five families of three antipodal axes, that conjugation preserves this partition, and that hierarchical additive charts recover every child with at most four coefficient-vector updates per child write. It also established independent parents via residuals. Its archived depth-three benchmark reported 33,517,200 jointly retained thirty-state symbols across 1200 starting sites, with 100,551,600 full decoded comparisons. Those were explicit model allocations, not physical memory produced from geometry alone.

The remaining read bottleneck in that representation is that a parent payload can require summing its descendants. This installment integrates the parent residuals with the native child charts so that the parent is read by descending its lineage, never traversing its subtree. It requires no additional independent payload and no second retained parent cache.

## 2. Native pure-direction hierarchy and lineage

Use doubled quaternion coordinates in the golden ring as in 063; exact Hamilton multiplication divides the doubled-coordinate product by two. The executable regenerates the 120 vertices, extracts the thirty purely imaginary vertices, and pairs antipodes to obtain fifteen axes. Each axis is orthogonal to exactly two other axes, forming a triple. The five triples partition the axes. Together with the identity and its negative, the six signed pure units in each triple form Q8: for two orthogonal unit pure quaternions u,v, uv is a unit pure direction perpendicular to both, and the three-axis closure is certified by the native quaternion product. These Q8 groups are the pure-direction parts of the five H24 families in the archived research; this checker regenerates the partition, not the full H24 atlas.

A history at root q has ordered directions (u1,...,ud) and endpoint q u1 ... ud. The depth-d history population is 30^d. Endpoint multiplicities are not uniform in general; exact counts from the native product are:

| Depth | Histories | Endpoints | Multiplicity : endpoint count |
|---:|---:|---:|---|
|1|30|30|1:30|
|2|900|120|4:30, 6:40, 10:48, 30:2|
|3|27000|120|120:2, 200:48, 216:40, 284:30|

For example (u,-u) always returns to the root, for all thirty choices of u. These histories have the same endpoint and depth but different ordered relational identities. A root, depth or scalar band, and endpoint cannot distinguish them by themselves.

Under any two-sided native transport q -> g q h, the relative directions transform by u -> h^-1 u h. Proof: (g q h)(h^-1 u h)=g q u h, and induction over the ordered word gives the result for every prefix. Conjugation preserves signs, orthogonality and the five-family structure. The test checks all 120 conjugations on all thirty directions. The current moving chart retains the accumulated direction permutation; the program does not infer it from the present endpoint alone.

The [December 12 scalar hosting result](https://github.com/KromeMint/Math/blob/main/research/IAM_RECURSIVE_SUBSTRATE_2026-12-12.md) established the scale-copy group law (sq) star (sr)=s^-1(sq)(sr)=s(qr), with s=phi^(2m). A scale copy inherits the group action. This mathematical copy does not by itself provide additional independent writable state. If depth fixes the band, the same label must not be counted twice. The separate 625-way digit-placement construction is not the 30-way pure-direction prefix tree.

## 3. Depth-bounded access theorem

Let P_v be the independent payload at every node v of a finite complete 30-child prefix tree through depth d, over any additive abelian coefficient group. Define the existing parent residual R_v=P_v-sum_{w child of v} P_w for each nonleaf. In the previous representation, recovering P_v from residuals and leaves can require a subtree sum.

The integrated chart instead retains:

- the root payload P_root;
- at every nonleaf v, its residual R_v;
- four of the five family totals of its immediate child payloads;
- two of the three pair totals in each family, ten in all;
- one signed anchor in each antipodal pair, fifteen in all.

Each nonleaf therefore has 1+4+10+15=30 retained coordinates. The child total is not separately stored: T_v=P_v-R_v.

To read a selected child w, first obtain T_v. Its family total F is either retained, or T_v minus the four other family totals. Its pair total A is either retained, or F minus the two other pair totals of that family. Its signed value is either the retained anchor S or A-S. This is a division-free reconstruction of that selected child. Repeating down an ordered lineage of length k requires O(k) local additive read stages. A parent at any depth costs only its prefix length, regardless of the number of descendants below it.

**Theorem.** The chart is an integral bijection on all independent payloads, including independent parents. It uses exactly the original number of coefficients.

Proof. Encoding is the stated set of integer sums and residuals. Begin decoding at the retained root. At each nonleaf, its decoded P_v and retained R_v supply the total; successively recover the omitted family, pair and sign values by subtraction. Thus all thirty child payloads are uniquely recovered. Induction recovers the entire tree. Conversely arbitrary chart values define payloads by this procedure and reproduce every retained chart value under encoding. For I internal nodes, a full tree has 1+30I nodes (one root and thirty children per internal node). The chart holds exactly 1+30I coordinates. QED.

This is an alternative invertible arrangement of the established residuals and family charts. It does not assume that a derived collective sum is an additional independent degree of freedom. The root and residuals are retained alongside partial immediate-child totals, not duplicated with a full leaf backing store.

## 4. Local independent writes and concurrent deltas

A delta to a nonroot P_v modifies the immediate parent's residual by -delta, and modifies the retained family total, pair total and signed anchor of v when the corresponding coordinate is retained. At most four coordinates are changed in that parent block. If v is a nonleaf, also add delta to R_v. This fifth update preserves its own child total P_v-R_v. For a root delta update the root and, if nonleaf, its residual.

Every unrelated P remains unchanged: the local child chart is precisely the encode of the updated sibling vector, and the updated node's child total remains constant, so every descendant decodes as before. All ancestor payloads remain unchanged as well. This proves a maximum of four coefficient updates per leaf, five per nonroot internal node and two at the root, independently of depth. For a batch of deltas the chart update is the sum of these individual updates. The residual identity is Delta R_v=delta_v-sum_{w child of v}delta_w. The final result is order-independent in an additive group, even for parent and child changes together. This is not a guarantee of physical atomicity if an observer interrupts a sequence of chart writes.

The program uses a flat breadth-first serialization of the chart and an explicit moving direction permutation. It does not hold a separate operational array of original payloads. Its test oracle does retain a materialized independent field and actually permutes it on each transport. The same geometric group action drives both routes, and the test validates chart addressing and payload equality, not an independent derivation of chronological seam eligibility.

## 5. Capacity, expansion and cost

For R starting sites and d further native direction levels:

$$N_{\rm leaf}=R\,30^d,\qquad N_{\rm all}=R\sum_{k=0}^d30^k.$$

The first is a leaf-only field; the second includes independently writable parents. Both require their indicated independent coefficient population. The chart does not allocate extra slots for derived child totals. For one root, depth 0,1,2,3 holds 1,31,931,27931 independent coefficients respectively, conditional on explicit retention. At 120 starting sites depth three gives 3,351,720; the historical 1200-starting-site odd-shell field gives 33,517,200. A 30-state alphabet has information content N log2(30) bits when every assignment is allowed, and ordinary fixed five-bit packing needs ceil(5N/8) bytes. A uint8 implementation uses N bytes. These are payload figures, not total process or FPGA allocation.

For a full child-carrier hosting model with b independently resident child carriers per parent and depth h, the carrier count is C sum_{j=0}^h b^j; multiply by the independent coefficient count of each carrier only if all these fields really coexist. The [original calculator specification](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-14/IAM_FULL_RECURSIVE_MEMORY_CALCULATOR_SPEC.md) distinguishes these cases and protection overhead. A small group generator is a compact description of the geometry, not an information-theoretic substitute for arbitrarily chosen independent payloads.

The improvement here is in access complexity, not compression of arbitrary payloads: the prior residual read scales with the size of a subtree, while the new read scales with prefix depth. For example a root of a depth-three tree formerly might require summing 27931 residual/leaf coefficients, while its payload here is a retained root coordinate; a depth-one parent costs one local child reconstruction rather than a 931-node subtree sum. Actual access latency, bandwidth, total resource cost and physical support are not measured.

## 6. Fresh executed verification

The [standalone verifier](Dynamic_Memory_Verification/verify_070.js) reuses the exact golden geometry from 063. It verifies 3600 native direction/partition comparisons, computes the exact endpoint multiplicity census, and tests the integrated chart at depths two and three across moduli 2,3,5,30. Every case has 256 batches of dependent-neighbor and unrelated writes, 16 randomly selected two-sided native transports, five complete current-field comparisons (including initialization), and sampled local reads. Batches are executed sequentially; the simultaneous-delta result is algebraic. All eight field runs pass.

| Verification | Completed |
|---|---:|
| Full-field decoded scalar comparisons | 577240 |
| Local scalar comparisons | 22603 |
| Write events | 6219 |
| Write batches | 2048 |
| Native two-sided transport events | 128 |
| Chart coefficient updates | 20666 |
| Same-endpoint lineage isolation and transport comparisons | 28800 |
| Maximum observed coefficient write fan-out | 5 |

The explicit collision battery assigns and repeatedly changes payloads on the thirty histories (u,-u) in a depth-three field, independently of their descendants, checks all thirty decoded values after each write, and checks their moving-chart indices under every conjugation. This tests retention within the explicitly populated chart, not independent physical hosting at each coincident endpoint. All assertions passed on 16 December 2026. [Full JSON results](Dynamic_Memory_Verification/verify_070_results.json).

## 7. What = Where and the next boundary

The ordered relationship tells the reader which current geometric lineage to follow. The retained signed comparative chart supplies the independent values. A parent can be both an independent payload and the source of its child collective without a separate subtree scan. This is a concrete resource-accounted mechanism for recursive expansion and acceleration of access.

Actual scalar seam/contact availability remains a distinct requirement. The [Q8 common ordered-history contact research](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-14/IAM_Q8_RECURSIVE_RESIDUAL_CONTACT.md) established conditional correspondence for shared native/conjugate histories with 240*6^d matching histories at depth d in its odd-shell placement chart. That result is not equivalent to arbitrary simultaneous physical writes across the full prefix population. The next installment should use the original phase selector, comparative gauge and interference proofs to delimit intrinsic moving-frame access and concurrent operations without assuming such a port.

Provenance: [069](069_Dynamic_Memory_I_Where_Equals_What_and_Forward_Acceleration.md), [native 5x3x2 coexistence](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-14/IAM_NATIVE_532_RECURSIVE_COEXISTENCE.md) (blob c2e852b02560614c74bb46b21a4b4b05fbc0be95), [scalar hosting](https://github.com/KromeMint/Math/blob/main/research/IAM_RECURSIVE_SUBSTRATE_2026-12-12.md) (blob be4be9480aa3d4b4a877965c70905b33dd9cd2fc), [full census](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_FULL_MEMORY_AND_NESTED_GROUP_CENSUS.md) (blob 4865828e38984022b33b7c94f7ddec68cd0c9043), [Q8 contact](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-14/IAM_Q8_RECURSIVE_RESIDUAL_CONTACT.md) (blob b6388ee0147763d819e3e4ea5ae49fd805e39991). IAM Compute and its quantum branch are unchanged.
