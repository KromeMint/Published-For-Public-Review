# IAM-AI-010 — Native relational closure and the evidence for co-resident learning

Robert Aaron Lee Stewart · Prime Framework / String Mathematics / IAM  
17 December 2026 · Version 2.0, revised preprint for public review

**Scope.** This revision supersedes the earlier benchmark exposition. It is a source-grounded treatment of the native mathematical operations and their measured reference behavior, not a proposed replacement learner. AI-assisted preparation; not peer reviewed. Conventional gradient, Gauss–Newton and conjugate-gradient experiments are historical comparison material only. They are not the IAM holonomic learning rule or a measurement of its training performance.

## Abstract

The IAM associates information with the geometric relationships of a signed 600-cell carrier. Its native computational semantics combine phase-directed traversal, exact golden arithmetic, String Mathematics comparatives, reversible transport, and distinguishable registration and holonomy states. We derive the finite String relationship operator on the four 30-state clock loops, show why its identity is relationship-specific, prove that reversible carrier motion alone cannot create a new balance, and distinguish the return of clock geometry from the closure of evolving payload. We give exact phase-confluence and co-moving child-field identities and reproduce the recorded scope of the existing native benchmark results: 57,600 phase-factorization cases; 51,606 child-phase comparisons in the canonical String progression study; and 500,000-tick persistence runs in each of two nested-field alphabets. These are separate finite mathematical and software results. They are not evidence of a fully integrated adaptive learner. The original complete recursive holonomic training law and its matched training-performance record have not been recovered from the accessible material for this revision. No new artificial learning architecture or synthetic training experiment is introduced.

## 1. The native object

Let φ=(1+√5)/2 and ψ=1−φ. The golden recursion φ²=φ+1 gives exact coefficient arithmetic

$$(a,b)+(c,d)=(a+c,b+d),\qquad (a,b)(c,d)=(ac+bd,ad+bc+bd).$$

The pair (a,b) represents a+bφ in Q(φ). Its field conjugate has pair (a+b,−b), and its norm is a²+ab−b². Both embeddings obey the golden recursion. These exact identities supply the value arithmetic; they do not by themselves determine the computation's geometry or adaptive rule.

The carrier G is the binary icosahedral group 2I, the 120 unit quaternions of the regular 600-cell. Its standard coordinate set consists of the eight signed coordinate units, the sixteen points (±1,±1,±1,±1)/2 and the 96 even permutations of (0,±1,±φ,±(φ−1))/2 with independent signs. Quaternion multiplication is Hamilton multiplication, with i²=j²=k²=ijk=−1. Quaternion conjugation is inversion on G; it is distinct from the golden field conjugation.

With generators a,b of orders five and six respectively, the canonical transport is

$$C(q)=aqb,\qquad C^p(q)=a^pqb^p.$$

Since the only nonidentity element of order two among the unit quaternions is −1, b³=−1. Thus C^15(q)=−q and C^30(q)=q. If C^p(q)=q, then q^-1 a^p q=b^-p; the order of this element divides both five and six, hence it is 1. Therefore p is divisible by 30. Each vertex has an orbit of exactly 30 states and the 120 vertices form four disjoint clock orbits for this choice of transport.

The carrier supplies the relations through which registered states interact. It is not simply an arithmetic unit attached to a conventional model. The native distinction is between a location, a payload carried on that location, and the relationship that is realized when the relevant states meet. A deterministic phase address can encode structural relations without repeatedly storing them, but cannot create new independent variable information without additional state.

The chronological premise is that activation originates at the center (tick one) and propagates through eligible causal relations. The center is not assumed to be a vertex of G. A global permutation used in a software or RTL control is not automatically the physical chronology of the IAM. All subsequent clock exponents and comparison counts are algebraic indices or reported software events, not unqualified elapsed physical ticks.

## 2. String Mathematics on the carrier

The existing Prime Framework compiler bridge defines the native comparison using the String relationship, exact golden value arithmetic, and the generated carrier permutation. This is not the same as applying C to a single scalar-valued quaternion. It is the push-forward of a field over the carrier positions.

For a finite String W=(W_0,...,W_(N−1)), with 1≤N≤30, select a clock orbit (q_0,...,q_29) satisfying C(q_k)=q_(k+1 mod 30). Register W_j at q_(-j mod 30). Let E denote the push-forward of the scalar field along C, so (EW)(Cq)=W(q). A single forward carrier route brings W_(j+1) to the location holding W_j for each j from zero through N−2.

Let M_j be the projector selecting the finite validity domain at lineage depth j. Its length is max(N−j,0). The original bridge implements the tuned comparison

$$h_r^{(j)}=M_{j+1}(E-rI)M_j.$$

The relationship r is a golden value in the existing String language; it is not a fitted gradient or optimizer state.

**Theorem 1 — finite comparative propagation.** For every valid child index k, the carrier-derived child is W_(k+1)−rW_k. The valid child has length N−1. Repetition produces the ordinary finite tuned String lineage.

**Proof.** The reverse placement makes the unique predecessor of q_(-k) equal to q_(-(k+1)), hence the routed value at q_(-k) is W_(k+1). The local operation subtracts rW_k. The output projector admits precisely the locations for k=0,...,N−2. This excludes the physical cyclic closing edge even when the parent fills all 30 positions. Reapply the same proof to the shorter child. Disjoint clock orbits have disjoint support, so this operation on four Strings does not mix their payloads. ∎

The explicit child boundary is essential: when all 30 input positions are valid, intersection of the input and shifted validity bits alone would admit the wraparound. The existing bridge uses the known child length in addition to checking the two participating validities. A finite mask must not be replaced by a bare cyclic permutation.

For the untuned difference Δ=E−I on valid adjacent pairs, the degree-n polynomial String W_k=k^n reaches a constant nth child n!. This follows because one difference lowers degree by one and multiplies the leading coefficient by the old degree; induction gives n!. One further difference vanishes. A nontrivial polynomial Root and its identity child are distinct observations.

For a tuned geometric String W_k=w_0 r^k, the first valid tuned child is identically zero, since W_(k+1)=rW_k. More generally for W_k=r^k P(k),

$$(E-rI)W_k=r^{k+1}\Delta P(k).$$

Induction gives the corresponding higher children on their shrinking domains. This is why the tuned String can retain the geometric common ratio and simultaneously resolve the polynomial comparative lineage.

## 3. Closure belongs to the relationship

The original String carrier bridge specifies multiple comparison families. An identity observation has meaning only relative to the selected family and its domain.

| Relationship applied to adjacent a,b | Identity | Equality certified |
|---|---|---|
| b−a | 0 | b=a |
| a+b | 0 | b=−a |
| b/a, a≠0 | 1 | b=a |
| ab | 1 | b=a^-1 |
| b−ra | 0 | b=ra |

Each row follows directly by cancellation or inversion. Multiplicative identity is not additive zero; an inactive location is not a valid identity observation. Ratio is partial when its denominator vanishes, and product reconstruction from an anchor is partial at a zero anchor. The original bridge refuses these inadmissible inversions.

A finite row containing only one term cannot establish a common adjacent relation; all finite lineages can exhaust to a singleton whether or not their underlying continuation terminates. The reference therefore requires at least two valid entries to certify a constant or identity row. A valid finite equality is not automatically a global eigenvector condition on the closed 30-cycle, nor proof of an infinite continuation.

**Theorem 2 — relational reconstruction.** A valid finite parent is uniquely determined by its first anchor and its entire ordered child row for difference, sum, ratio, product (nonzero required anchors), or tuned comparison (known r). For child values d_k, reconstruct successive parents using respectively b=a+d_k, b=d_k−a, b=d_k a, b=d_k/a, or b=d_k+ra. Induction gives uniqueness and exact recovery on the stated domains. ∎

This is a native information relationship: the child is comparative information and the anchor fixes its parent lineage. It does not mean that all parent information has disappeared or that arbitrary data can be compressed losslessly into the Root alone.

The historical regression checks the cubic Root and Terminator, a geometric ratio Root and multiplicative identity, alternating sum and reciprocating product lineages, all four independent clock loops, reconstruction, mixed lengths, full-loop boundary rejection, and wrong-tuning rejection. The φ-power String closes exactly on all 29 valid relations with tuning φ; tuning 1 fails the nontrivial control. These are existing Prime Framework source tests, not an invented AI training benchmark.

## 4. The transport/closure distinction

**Theorem 3 — reversible motion cannot alone manufacture balance.** Extend C(q)=aqb to the real or golden quaternion space. It is invertible with inverse C^-1(q)=a^-1qb^-1. Therefore

$$C^p(q)=0\quad\Longleftrightarrow\quad q=0$$

for every integral p.

**Proof.** Apply the inverse to either side. Zero maps to zero under a linear quaternion multiplication map. ∎

This is the necessary negative result already recorded in the original additive-ledger carrier bridge. A transported zero is a persistent certificate, not a new solved state. A nonzero carried ledger cannot be transformed to zero by merely transporting it. The finite String relationship in Section 2 is an explicit interaction of adjacent states and is a different operation from bare transport. Any actual learning claim must similarly specify the native adaptive interaction, its eligible causal conditions, and the readout that certifies its closure. Substituting a conventional solve or externally prescribed gradient update does not satisfy that requirement.

The mathematical fact that C^30=I also does not imply that a changing resident payload returns after 30 steps. The pre-existing canonical-clock String progression record provides the exact distinction.

Let c_j=Δ^jP(0), 0≤j≤d, denote the child coefficients of a polynomial String. Let N shift child index, N(c)_j=c_(j+1), with c_(d+1)=0. The same C acts linearly on every child, so CN=NC. Define the existing joint progression operator T=C(I+N).

**Theorem 4 — clocked String progression.** For every integer k,

$$T^k c_j=C^{k\bmod30}\sum_{r=0}^{d-j}\binom{k}{r}c_{j+r}.$$

**Proof.** Since N^(d+1)=0, the binomial expansion of (I+N)^k truncates. For negative k, the finite alternating series gives the inverse of I+N and the generalized binomial coefficients give its integral powers. Commutation with C factors the joint power. The clock has period 30. ∎

At k=15 the geometric factor is negative identity while the String coefficients undergo Pascal translation; at k=30 the geometric factor is identity while the String coefficients generally continue to change. This is an exact native mechanism for progressive state transformation and inverse reconstruction. It is not a proof that a particular adaptive network weight has converged.

## 5. Causal cuts and independent clock factors

Let L(q)=aq and R(q)=qb. Associativity implies LR=RL; the same claim does not apply to arbitrary left actions or arbitrary right actions.

**Theorem 5 — phase-factor confluence.** From a known seed q, any interleaving containing i left and j right events ends at a^i q b^j. The 30 states indexed by (i mod 5,j mod 6) are distinct.

**Proof.** Move commuting left and right actions past each other to collect their powers. For equality of two resulting states, cancel to obtain q^-1 a^(i−i')q=b^(j'−j). Coprime orders force identity, so the two residues agree. ∎

Thus a completed cut with fixed event counts is independent of the interleaving for these commuting actions. A fixed total event count alone does not specify the state; the distribution between the two actions matters. Noncommuting same-side actions yield different opposite-order products, and therefore require the actual native ordering relation or further qualification.

The existing 15 December asynchronous-phase study records 24 order-five generators, 20 order-six generators and 120 seeds, for 57,600 cases. It verifies the distinct phase grid and signed/full returns, and distinguishes the 480 noncommuting ordered order-five pairs from the 96 commuting ones. This is an exact local factorization study following center-origin activation, not a derivation of the complete center-to-carrier event graph.

The signed quotient-path connection in the earlier IAM research gives another necessary observation. If s(x) carries a root to the quotient state x and g sends x to y, define c(g,x)=s(y)^-1 g s(x). These residuals telescope in chronological order; a root-return word retains the ordered product of residuals. On the unoriented pure-axis quotient the stabilizer is Q8, whose noncommuting pure returns u,v satisfy uv=−vu. Opposite chronological orders may therefore return to the same projected position with opposite signs. Endpoint equality alone is not closure of the complete signed history.

## 6. Co-resident state and nested relational registration

The existing 12 December memory-process separation distinguishes three contracts.

A fixed registered field R(q) remains attached to q under a write-free tick. A moving probe at C^p(q) reads the field at that location. A transit field instead satisfies M'(Cq)=M(q), so a moving probe retains its transported payload. An inter-holonomy transfer G_s between source and destination representations preserves the payload only under the appropriate inverse and decoder, with intertwining relation A_dest G_s=G_s A_source. Signed path history can be a separate observation where a projected endpoint is insufficient. These are distinct state contracts; their names alone do not imply mutually independent physical capacity.

The existing nested vertex-lane construction defines S={u∈G:Re(u)=φ/2}, the twelve nearest relative directions. Each directed nearest edge is uniquely (q,qu), since u=q^-1(qu). An edge field x therefore admits twelve child fields f_u(q)=x(q,qu) indexed by the actual relative direction.

**Theorem 6 — child registration covariance.** Under C(q)=aqb, the directed pair (q,qu) becomes (C(q),C(q)R_b(u)), where R_b(u)=b^-1ub. This preserves the edge domain and gives a bijection of all 1,440 directed edge registrations.

**Proof.** C(qu)=aqub=(aqb)(b^-1ub). Conjugation by b preserves the real part of u and permutes G, hence permutes S. C is a bijection of G. Their joint action is a bijection. ∎

Each relative-direction child can carry a 120-vertex field in the parent edge space. This is a native nested registration mechanism, not the arbitrary ternary tree of the earlier publication-stage selector experiment. It provides a source-grounded mathematical basis for assigning recursive relational information, without identifying such storage with the complete adaptive weight-within-weight law. Twelve child fields in one 1,440-symbol parent use the existing 1,440 independent symbols; geometry does not turn them into additional independent symbols without additional variable state.

The historical study checks covariance for all 480 admissible order-five/order-six clock pairs on all 1,440 locations. One representative clock was then exercised for 500,000 ticks in each of binary and ternary packed fields, simultaneously populating twelve children and distinguishing two selected same-endpoint paths by their first relative directions. That distinction is an observed instance of ancestry-sensitive selection, not a universal full-history code.

## 7. Native benchmark record

The following are the previously executed native mathematical/software cases, with their original scope. They are not measurements of an optimizer or counts converted into AI training speed.

| Existing source experiment | Recorded result | Qualified object |
|---|---:|---|
| String carrier bridge | Exact φ closure on 29 adjacent relations; wrong tuning rejected; four loops and finite boundaries tested | Finite carrier-derived relationships |
| Canonical clock String progression (10 Dec) | 90 trajectories, 51,606 child-phase comparisons | Exact joint clock/payload evolution |
| Same progression | 1,080 inverse; 1,080 composition; 81,216 lane-range checks | Reversibility and finite coefficient bounds |
| Asynchronous phase confluence (15 Dec) | 57,600 generator-pair/seed cases | Commuting left/right completed cuts |
| Nested vertex lanes (13 Dec) | 480 clock pairs × 1,440 locations; 500,000 ticks per alphabet | Native edge/child covariance and software persistence |
| Nested vertex lanes, each alphabet | 73,440 checks; 2,004 random writes; 501 alias-isolation checks | Retained child registration in the packed parent |
| Registered and transit fields (12 Dec) | 500,000 ticks; 60,360 checks per read contract | Distinct fixed and transported information |
| Registered/transit wrong-read control | 18,746 mismatches | Incorrect read convention detected |

The canonical String progression record also compares 1,080 single dense reference matrix ticks with 36 exact full-clock jumps at degrees 2, 8 and 24, using 128-bit-magnitude initial coefficients. All final children matched the direct 1,080-step jump. Recorded three-repeat median host times in milliseconds were 42.246 versus 1.697, 139.330 versus 7.399, and 377.686 versus 46.545 respectively. These are endpoint-only comparisons of two specified Python implementations (24.891×, 18.831×, 8.114×). They exclude matrix initialization and do not establish a free native jump, a physical speed ratio, an optimized baseline, or a task needing every intermediate output.

The nested-field binary model uses 1,440 packed bits; the ternary implementation uses 2,880 bits with two bits per trit. Both explicitly retain all parent payload symbols. Fixed chart tables, phase, and temporary host operations are separate costs. No multiplication of these independent benchmark results is justified to obtain AI capacity or throughput.

The preceding AI-001–007 papers preserve mathematical components, host streaming learning experiments and resident toy-model tests with their stated assumptions. AI-008, AI-009, AI-009A and AI-009B also contain explicitly publication-stage reference constructions; none recovers or substitutes for the original complete recursive holonomic adaptive law. In particular, the original selector's 0/180 result is not a failure of the IAM native learner. The ordered residual controls and their subsequent recursive variant remain evidence only for those supplied finite hypothesis families and their tested contexts. A preprint must not silently promote a newly chosen topology or teacher to part of the original architecture.

## 8. Benchmark standard and remaining scope

A native training benchmark must begin from the actual resident geometric weight state, native comparative/holonomy interaction and permitted causal schedule, rather than choosing a conventional training algorithm and mapping it onto golden arithmetic. It must specify the complete evolving state, including the distinction between registration, transit, signed return and recursive lineage; the actual adaptation operation and the relation it certifies; and the native observation or closure condition. Quantitative measures should follow those mechanisms: valid causal contacts, actual comparative operations, signed closure, independently retained states, correct decoded outputs, and the resources required to produce them. A matched external reference can evaluate the same result without redefining the native operation. Physical performance requires actual implementation timing, power and data movement.

The original full native adaptive transition law, including recursively nested geometric weights, and the matching complete native training benchmark have not been located and verified in the accessible original research during this revision. It would be incorrect to invent a replacement rule merely to fill that publication gap. This preprint therefore establishes native mathematical foundations and existing component evidence, not end-to-end AI training performance, a language-model result, or universal convergence. This limitation is explicit rather than concealed by conventional optimization statistics.

## 9. Original sources and reproduction

The original Prime Framework String carrier bridge, additive-ledger negative control, implementation, regression, golden-language dependencies and generated carrier oracle are preserved byte-for-byte in [verification/native](verification/native/). They originate at KromeMint/prime-framework revision a65aea5c22b612206a6420219cc8fea464816a69:

- [String carrier bridge](verification/native/Compiler/STRING_CARRIER_BRIDGE.md) (blob f2d9563a5d998006fcab21a07ee2236d5dd357e9).
- [Additive-ledger transport control](verification/native/Compiler/CARRIER_BRIDGE.md) (blob cbeb8120be94a9900dda00cf4ce86fcedbf17029).
- [Original bridge implementation](verification/native/Compiler/string_carrier_bridge.py), [regression](verification/native/Compiler/test_string_carrier_bridge.py), and [carrier oracle](verification/native/Architecture/Emulation/generated/carrier_oracle.json).

The native mathematical records originate at KromeMint/Math revision 2af3439fe3b3286d40eb21a3892a6e28d2d036d6:

- [Canonical-clock String progression](verification/native/records/IAM_CANONICAL_CLOCK_STRINGS_2026-12-10.md), [original verifier](verification/native/records/IAM_canonical_clock_strings.py), [recorded output](verification/native/records/IAM_canonical_clock_strings_results.txt).
- [Center-origin correction](verification/native/records/2026-12-15_RND-09A_causal_origin_correction.md) and [asynchronous phase confluence](verification/native/records/2026-12-15_RND-10_asynchronous_phase_confluence.md).
- [Nested vertex lane persistence](verification/native/records/IAM_NESTED_VERTEX_LANE_PERSISTENCE.md) and [memory-process separation](verification/native/records/IAM_MEMORY_PROCESS_SEPARATION.md).

The historical bridge regression and canonical progression can be invoked from the public AI directory with Python 3 and pytest:

```sh
python3 -m pytest verification/native/Compiler/test_string_carrier_bridge.py -q
python3 verification/native/records/IAM_canonical_clock_strings.py
```

The original source dependencies are included. These historical runs were not newly rerun in preparing version 2.0; the result counts are explicitly sourced to their original records. Some archived notes describe additional executables and logs from prior sessions that are not included, so those particular recorded experiments are not claimed to be fully independently reproducible from this directory alone.

**Historical comparison material.** The earlier benchmark exposition remains in Git history at [version 1.0](https://github.com/KromeMint/Published-For-Public-Review/blob/bd417ffb02cde74d3842db32c804d860b1aa0ba3/AI/010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md). Its unchanged original numerical training sources, dated milestone and independently executed fixed-grid reference are retained in [verification/training](verification/training/). Those exact arithmetic and conventional numerical comparison fixtures are not native adaptive training evidence; their counts are not headline IAM AI performance measurements. Their preservation is for provenance, not their adoption as the native method.

## 10. Conclusion

Native computation in the existing IAM research is expressed through actual carrier relationships, exact comparative String evolution, signed path information, and the applicable resident-state read contract. The finite operator identity, relational reconstruction, phase confluence, clock/payload distinction and nested registration covariance are proved here and supported by the existing source record. They provide foundations for native learning without substituting a gradient optimizer, an externally imposed universal zero, or a newly invented recursive selector for the original learning mechanism.

This revision completes a source-grounded presentation of these established components. It does not assert completion of the missing full native training specification or matched performance qualification. The original development repositories and original historical verification sources are unchanged.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
