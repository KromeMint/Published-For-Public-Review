# IAM-AI-009B — Recursive operator-valued weights on signed holonomy returns

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Preprint v1.0 for public review.** AI-assisted, not peer reviewed. A publication-stage construction extending AI-008 and AI-009A using the existing 8 December native quotient connection. Exact executed reference, not the recovered original historical nested-weight implementation or physical IAM execution.

> **Publication scope note (17 December 2026):** This is a supporting mathematical reference developed during preparation of the public series. It is not the recovered original IAM holonomic learning law, its native recursive weight representation, or a benchmark of that law. For the existing original carrier-derived String relationships and native state/closure evidence, see [AI-010 v2.0](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md). The experiments and proofs below are retained without promoting their chosen topology or update rule to an original architectural requirement.

## Abstract

We replace the vertex-output payload of a recursive selector with an operator acting on a live signed loop return. The loop inputs are constructed from the native icosian generator-labelled connection on fifteen unoriented pure axes; their stabilizer is the noncommutative quaternion group Q8. The effective weight is recursively selected by other adaptive weights of the same type. Exact inverse residual feedback identifies the required local operator factor without an output-class lookup, and correction changes at most one logical leaf. An exhaustive connection audit verifies 480 labelled edges, their inverse and gauge laws, and 480 closed return paths. Twelve paired learning runs at depths one through four compare operator output against a vertex-output control with identical tree sizes, training contexts and labels. On frozen predictions using operand returns withheld from training, operator weights achieve 1,428/3,060 on previously observed contexts and 320/1,020 on withheld context combinations, versus 206/3,060 and 88/1,020 for the vertex-output control. The gain isolates a representational distinction within the chosen family, not a general learning or hardware advantage. Both learners exhibit interference and incomplete context learning.

> **Archive status:** Retained as an editorial experiment, not a principal native IAM preprint. References to the selector and host integration in AI-008/009 refer to their archived v1 versions ([008](verification/editorial/008_Recursive_Selector_Reference_v1.md), [009](verification/editorial/009_Integrated_Host_Reference_v1.md)). The current numbered preprints are source-grounded v2 replacements.

## 1. Signed native carrier

Let φ=(1+√5)/2, ψ=1−φ. Golden integer pairs represent A+Bφ and multiply by

$$(A,B)(D,E)=(AD+BE,AE+BD+BE).$$

The binary icosahedral group G=2I consists of the 120 unit quaternions: eight signed coordinate units, sixteen points (±1,±1,±1,±1)/2, and 96 even permutations of (0,±1,±φ,±(φ−1))/2 with independent signs. Hamilton multiplication obeys i²=j²=k²=ijk=−1. The verifier enumerates the set and computes all 14,400 exact ordered products, checking membership. Quaternion conjugation gives the inverse of a unit. Inner products are golden pairs divided by four in doubled coordinates. For a pair (A,B), compare the sign of u+v√5 with u=2A+B,v=B, using u²−5v² if signs oppose. No floating-point normalization is required.

Choose a,b∈G of orders five and six. The two-sided frame C(q)=aqb has C^15(q)=−q and C^30(q)=q. The test chooses the first such elements in its enumeration; it does not claim correspondence to the author's named clock anchors. Use the union of their conjugacy classes as the inverse-closed 32-generator alphabet, as in the prior connection study.

## 2. Actual quotient connection and return corpus

Let U be the thirty signed pure unit vertices, A=U/{±1} the fifteen unoriented axes. A generator g sends [x] to [gxg^-1]. Choose root axis [i]. Its stabilizer H consists of {±1,±i,±j,±k}, isomorphic to Q8. Indeed a quaternion preserving [i] either commutes or anticommutes with i. Among the unit vertices, the former are ±1,±i and the latter ±j,±k, as checked by exhaustive enumeration. The center {±1} acts trivially on the axis but remains distinct as a signed return. Thus two walks with the same projected endpoint can have different returns.

Select a deterministic BFS section s(x) carrying the root to x, s(root)=1, retaining the chronological generator word for each section. Define the local residual of an edge g:x→y by

$$c(g,x)=s(y)^{-1}g s(x).$$

It belongs to H because it fixes the root axis. The inverse edge gives c(g^-1,y)=c(g,x)^-1. A different section s'(x)=s(x)t(x), t(x)∈H, gives c'(g,x)=t(y)^-1 c(g,x)t(x). For a chronological word g1,...,gn, its full product is gn...g1; successive insertion of section factors telescopes:

$$g_n\cdots g_1=s(x_n)[c(g_n,x_{n-1})\cdots c(g_1,x_0)]s(x_0)^{-1}.$$

For a root-return word, the bracket is exactly the signed return. This is an algebraic connection on the native generator-labelled quotient, not a physical field-strength model or a claim about the full center-origin contact sequence.

Construct a closed word for each labelled edge by taking the section path to x, traversing g, and returning along the inverse section path from y. The resulting 480 words (one per labelled edge, not necessarily distinct words or independent fundamental cycles) have signed return equal to c(g,x). This defines a path corpus, not merely a list of target vertices. The verifier derives the return from the actual ordered generator word by local residual accumulation and independently verifies its equality with the full quaternion product. The census in this section choice is 100 identity returns, 74 negative identity returns, and 51 of each of the six signed pure returns.

### Signed order witness

Two noncommuting pure elements u,v in H obey uv=-vu, u²=v²=-1 and uvu^-1v^-1=-1. Choose actual corpus loops with returns u and v. Concatenating in opposite chronological orders yields opposite full signed returns, despite returning to the same root axis. The test checks this on the constructed words. Consequently an endpoint-only representation cannot in general substitute for the signed ordered return.

## 3. Definition — recursive weight whose payload is an operation

For d≥0, define W_0=H and W_d=W_(d−1)^3. A nonleaf W=(g,l,r) contains a recursively evaluated selector g and two recursively evaluated payload weights l,r. For context x=(x1,...,xd) of closed-return factors, define E_0(w)=w. At depth d>0 select l when the exact inner product of E_(d−1)(g;x') with x1 is nonnegative and r otherwise, where x' is the context tail. Evaluate the chosen subtree on x'. A selector and a payload have the same recursive type; each may contain another adaptive selector. The ternary topology is a construction, not a branching law derived from physical IAM geometry.

The critical change from AI-008 is that a returned weight is not the predicted answer. It is an operator factor acting on a separately supplied live loop return z∈H:

$$F_W(x,z)=E_d(W;x)z.$$

The benchmark uses left multiplication. Right or two-sided operators are possible distinct hypotheses, not tested here. Since both factors belong to H, the predicted signed return also belongs to H.

### Theorem 1 — inverse residual target and recursive local closure

For known current operand z and desired signed result y, the unique required left factor is

$$h^*=yz^{-1}.$$

Proof by right cancellation, with converse by substitution. Thus training can supervise a relation rather than a stored output. Correct E_d(W;x) to h* by the following deterministic recursion: if already equal, do nothing; at a mismatched leaf replace it by h*; otherwise inspect the unselected payload, and if it already evaluates to h*, recursively correct the selector to +x1 for l or −x1 for r. If it does not, recursively correct the currently selected payload. This is the AI-008 internal selection rule applied to operator residuals.

Induct on depth. All recursions strictly decrease depth; all target values remain in H. In the redirect case the selector becomes ±x1, with inner product ±1, and the correct alternative is selected without changing either payload. Otherwise the selected payload changes and its selector is preserved. The induction hypothesis guarantees at most one logical leaf write. The post-correction factor equals h*, hence F_W(x,z)=y. For a genuine mismatch exactly one leaf changes. No universal convergence or preservation of other contexts follows. ∎

### Theorem 2 — exact operand extrapolation, conditional on factor correctness

Suppose a teacher satisfies y=f(x)z for all z∈H. A frozen learned W is correct for every z at a given x if and only if E_d(W;x)=f(x).

Proof: if the factors agree, their products agree. If they disagree, right multiplication by any fixed z is injective, so their products disagree for every z. ∎

The theorem separates operator identification from context generalization. In contrast, a vertex-output selector V(x) with the same contextual input and no access to z predicts one constant vertex per context. For a test using four distinct z values with equal weight, the four targets f(x)z are distinct. Therefore V can match at most one, an accuracy ceiling of 25% under this protocol. The control is deliberately the earlier representationally restricted selector; it is not an optimized conventional learner that consumes z. This is a structural control, not an equal-information model comparison: both receive the same observations, but the operator architecture explicitly uses z in its forward prediction and residual update while the old selector does not. The algebraic task family is supplied to the new model.

### Theorem 3 — common-frame product law

Let C^p(q)=AqB, with A=a^p,B=b^p. For encoded operands X=C^p(h), Z=C^p(z), define J=B^-1 A^-1. Then

$$C^p(hz)=XJZ.$$

Substitution cancels the middle BJA to identity. The encoded residual factor is X=C^p(y)Z^-1J^-1. Different operand phases require alignment or exact inverse decoding. The phase bridge is not free or omitted in the mathematical identity. The reference exhaustively verifies 8×8×30=1,920 common-phase products. Its learning loop itself uses decoded signed returns; it does not run a moving-frame recursive training implementation or a physical clock scheduler.

## 4. Executed verification and protocol

The JavaScript reference reuses exact quaternion enumeration from the pinned public AI-009A source (blob d1df5886368199b9a1d531b64656289e8990cf10), constructs the labelled quotient connection and derives all corpus loop words. It stores group indices and a full multiplication table for host execution. The phase test uses direct golden quaternion products. All 480 edge membership/reconstruction, 480 reversal, 480 section-change and 480 closed-word residual comparisons passed. All eight returns are represented; the noncommuting loop-order sign witness passed.

For each depth one through four and seed 101,103,107, generate a hidden random tree of the same recursive type with H-valued leaves. It defines f(x). The context alphabet is {u,−u,v,−v}, with noncommuting pure u,v∈H. Enumerate all 4^d tuples in a fixed order; hold out those whose enumeration index is 3 mod 4 (equivalently, one last-coordinate category). This is a structured extrapolation split, not a random split. Initialize both learners with identity leaves. For eight epochs visit the other contexts in fixed order; choose a seeded operand from four H elements (even indices in the enumerated H list). For every context element and operand select an actual generator-word representative with that return and recompute its residual. Supply the same target y=f(x)z to both learners. The operator learner corrects the factor yz^-1 and the value learner corrects its output to y. Both have 3^d leaves, both use identical recursive selection and update rules, and both satisfy the one-context correction assertion after each training event.

Freeze both trees. Evaluate all training contexts and withheld contexts using each of the four other H operands (odd indices), with no feedback updates. These operands were absent from calibration, not necessarily unfamiliar as individual contextual returns. Word representatives are sampled from the corpus; path words may repeat, so this is not a disjoint path-word dataset. The teacher tree, seeds, topology, depth and contextual alphabet are experimental choices; the learner is not supplied teacher leaf values, branch labels or factor labels directly. Both learners use the same synthetic task, not a natural-language dataset.

| Depth | Training events | Operator logical writes | Seen-context / new-operand operator | Value control | Withheld-context / new-operand operator | Value control |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 72 | 19 | 32/36 | 0/36 | 8/12 | 0/12 |
| 2 | 288 | 129 | 92/144 | 8/144 | 32/48 | 4/48 |
| 3 | 1,152 | 308 | 116/576 | 19/576 | 40/192 | 9/192 |
| 4 | 4,608 | 1,614 | 1,188/2,304 | 179/2,304 | 240/768 | 75/768 |
| Total | 6,120 | 2,070 | 1,428/3,060 | 206/3,060 | 320/1,020 | 88/1,020 |

All 6,120 immediate operator corrections and corresponding value corrections passed the exact local assertion. Operator pre-correction training predictions matched 4,050/6,120; these are not held-out accuracy. The operator learner made 1,102 recursive redirect steps across training (not necessarily distinct writes, since one correction may traverse several selector levels). The explicit depth-two fixture redirects through its selector subtree with one leaf write and emits the correct product on the live operand. Frozen test state was checked unchanged. There were 19,104 evaluated context/operand path residuals during the frozen tests (the counter counts paths, not individual edge multiplications).

Aggregate frozen scores are 46.67% versus 6.73% on previously observed contexts with new operands, and 31.37% versus 8.63% on withheld contexts with new operands. Aggregation weights larger-depth cases more heavily. The operator result at depth three is poor (116/576 and 40/192); depth four varies widely across seeds, including one withheld score of 4/256. The reference does not demonstrate monotonic depth improvement, general context identification, global convergence, or independence of the observations. The original one-leaf correction theorem is retained without promoting it to a global learning guarantee.

## 5. Resource accounting and native boundary

A depth-d full tree has 3^d leaves and (3^d−1)/2 internal nodes. Since H has eight states, the abstract minimum fixed alphabet width is three bits per leaf; a depth-four tree has 81 leaves and would require 243 payload bits if packed in a separate Q8 chart. This excludes topology, phase, routing, section and feedback information. The executable stores ordinary host objects and group indices, a 14,400-entry product table, a 15-axis section and 480 path representatives; no measured physical storage advantage follows. The historical Q8 chart product u^a v^b times u^c v^d has exponent pair (a+(-1)^b c+2bd mod 4,b+d mod 2); this follows from vu=u^-1v and v²=u². It admits three-bit closed return arithmetic in a chosen chart, but the new reference uses a full group table and has not benchmarked that compact implementation.

A recursive evaluation reads 2^d leaves plus the operand multiplication. The direct corrective recursion reads at most 2^(d+2)−3 leaves plus the residual computation; one changed leaf does not count all evaluation, phase alignment or path transport. Native clock families, orthogonal carrier coupling, full diamonds, center-origin causality, resident allocation and asynchronous feedback are not integrated by this reference. The prior connection and AI-009A supply mathematical ingredients, not a measured unified backend. No timing, energy or language-model performance is asserted.

## 6. Reproduction and provenance

Run from the public AI directory:

```sh
node verification/verify_009B_recursive_holonomy.js
```

[Executed reference](verification/verify_009B_recursive_holonomy.js) · [Full results by depth and seed](verification/verify_009B_recursive_holonomy_results.json).

The historical connection is [IAM Native Holonomy Connection, 8 December](https://github.com/KromeMint/Math/blob/2af3439fe3b3286d40eb21a3892a6e28d2d036d6/IAM_Geometric_Observations/Research_2026-12-08/IAM_Native_Holonomy_Connection.md); the causal-origin constraint is [RND-09A, 15 December](https://github.com/KromeMint/Math/blob/2af3439fe3b3286d40eb21a3892a6e28d2d036d6/research/randomness/2026-12-15_RND-09A_causal_origin_correction.md). These private links may not be accessible to reviewers. The mathematical section construction and proof are included here. The original development repositories and prior reference files remain unchanged.

The next qualification should separate context discovery from operator action: use a control that also consumes z, test exact consistency-based identification of the internal selector rather than repeated local overwrites, and use genuinely withheld paths and multiple clock/orthogonal return channels. The present result supports that direction without claiming the historical nested-weight system has been recovered.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
