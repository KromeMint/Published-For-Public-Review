# IAM-AI-007 — Resident model inheritance, adaptation and bounded child-model lifecycle

Robert Aaron Lee Stewart · Prime Framework / IAM · 17 December 2026

**Version 1.0 — Preprint for public review.** AI-assisted, not peer reviewed. Exact model and lifecycle proofs, previously executed M2 software acceptance records, and a newly executed standalone mathematical reference. The physical backend is not public in this release. No autonomous agent, unrestricted self-reproduction, full-network training or silicon AI implementation is asserted.

**Native-scope clarification (17 December 2026).** The recorded M2 lifecycle and classifier acceptance qualify the stated resident software interface. The fixed-feature classifier, supplied labels and output-head update are a control, not the native holonomic weight evolution. See [AI-008](008_Recursive_Nested_Adaptive_Weights.md), [AI-009](009_Integrated_Continuous_AI_Architecture.md) and [AI-010](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md) for the original native foundations and the remaining qualification boundary.

## Abstract

We distinguish a model whose parameters and arithmetic reside in IAM dynamic compute from a model whose allocation, instruction sequence and lifecycle control are themselves resident. Using a fixed exact rational-golden classifier fixture, we prove inheritance of the model function, isolation under disjoint-slot operations, generation-tagged stale-handle rejection, and nonmutation on bounded pool exhaustion. Four previously executed M2 milestones progressively move allocation metadata and a bounded lifecycle program into resident words. The first three recorded tests reproduce AND-to-OR-to-XOR and AND-to-NAND adaptation with 35 output-head updates and three inherited parameter copies of thirteen words each. A separate pool test verifies rejection and recovery at a four-model limit. A standalone reference executed for this publication reproduces the exact classifier training counts and abstract lifecycle assertions, independently of the proprietary backend. The work demonstrates a bounded resident-software lifecycle, not autonomous model-generated goals or executable reproduction.

## 1. Carrier, rational golden arithmetic and resident contract

Let φ=(1+√5)/2, satisfying φ²=φ+1, and ψ=1−φ. A rational golden value is A+Bφ with A,B rational. Addition is componentwise and multiplication is

$$(A,B)(D,E)=(AD+BE,AE+BD+BE).$$

Equality follows from irrationality of φ: two such expressions are equal if and only if both rational coefficients agree. For exact ordering, the sign of A+Bφ equals the sign of u+v√5, where u=2A+B and v=B. Clear positive denominators; for opposite nonzero signs compare u² with 5v² and use the sign of u times the sign of their difference. Zero or same-sign cases are immediate. The toy fixture below uses only the rational subfield B=0; exact rational operation is a special case of the native arithmetic, not an independent test of irrational coefficients.

The IAM geometric carrier is the 120 unit quaternions of the regular 600-cell, forming the binary icosahedral group G=2I. For fixed a,b of orders five and six, respectively, the documented two-sided tick C(q)=aqb satisfies C^p(q)=a^pqb^p, C^15(q)=−q, C^30(q)=q by associativity, a^5=1 and b³=−1. These identities explain the reversible carrier context; they do not by themselves prove a resident word-address mechanism for the larger M2 field.

The frozen M2 software checkpoint exposes 1,440 logical rational-golden word registrations, and co-moving frame reads and scatter writes at a specified contact cursor. In the lifecycle proofs take the following interface contract as premises:

1. A valid registration read returns its current logical value; a write changes that logical word and preserves other independently registered words.
2. Exact arithmetic and comparison operate on the logical words, within the supported representational range.
3. Contact movement preserves the logical contents of live registrations when read through the correct frame, except for explicit application writes.
4. The lifecycle runs serially at instruction or command boundaries; operations complete successfully unless a specified failure branch is taken.

The original M2 tests supply experimental evidence for particular uses of this contract. This paper does not rederive the complete physical geometry, independently qualify every word registration or prove arbitrary concurrent access. It does not identify a logical word with a new independent physical bit or infer memory density from the size of the packed field.

## 2. Exact model fixture

Each model reserves 24 rational-golden words, including thirteen parameters. The first nine are the three fixed two-input ReLU weights and biases. The last four parameter words form the adaptive output head. For input (x,y), define

$$h_1=\max(0,x),\quad h_2=\max(0,y),\quad h_3=\max(0,x+y-1).$$

Let F=(h₁,h₂,h₃,1). For head w=(w₁,w₂,w₃,w₄), the score is s=w·F and the emitted class is 1 when s>0, otherwise 0. The initial head is (0,0,1,−1/2), so the model computes AND on the four binary inputs in lexicographic order (0,0),(0,1),(1,0),(1,1). The fixture's fixed hidden design is supplied, not learned.

For supplied binary label t and emitted prediction z, a mistake updates

$$w'=w+\frac{t-z}{2}F.$$

The three hidden units remain fixed. Each training epoch visits the four samples in the stated order; training returns on the first error-free epoch, with a hard limit of forty epochs. This is an exact output-head perceptron, not backpropagation or full-network training.

For a mistaken sample with t=1,z=0, the score increases by ||F||²/2. For t=0,z=1 it decreases by ||F||²/2. This follows by substituting the update in the score. It improves the signed margin of that particular sample, not necessarily all samples simultaneously. Since F is integral on binary inputs, the doubled head W=2w is integral throughout: W'=W+(t−z)F. This is an exact addition-only update in doubled coordinates. The reference below uses integer arithmetic rather than the resident rational backend.

### Theorem 1 — inherited function and exact fixture acceptance

If a child copies all thirteen parameter values of a parent, then for every input in the supported exact arithmetic domain the child's function equals that of the parent until a parameter changes.

**Proof.** Each hidden activation is a deterministic expression in the same input and the corresponding three inherited parameters. Identical values yield identical activations by the arithmetic contract. The output score and its strict sign decision are then identical by equality of all four head parameters. ∎

The four final doubled heads and their truth tables are:

| Model | Doubled head W | Outputs in sample order |
|---|---|---|
| AND | (0,0,2,−1) | 0,0,0,1 |
| OR | (1,1,2,0) | 0,1,1,1 |
| XOR | (1,1,−3,0) | 0,1,1,0 |
| NAND | (−1,−1,−2,3) | 1,1,1,0 |

Direct substitution proves each table. The exact finite recurrence, starting OR from AND, XOR from the trained OR, and NAND from AND, gives respectively 3,10,6 epochs and 3,20,12 mistakes. The standalone executable included in Section 8 evaluates every sample/update in order and asserts these counts. This is finite verification of the specific training lineage, not a theorem of convergence for arbitrary initial models, labels or inputs.

## 3. Slot model and generation-tagged lineage

A handle is (b,g), where b is the first registration of a 24-word slot and g is its generation identifier. In the internal lifecycle milestone, the pool consists of four disjoint intervals

$$I_k=\{1152+24k,\ldots,1175+24k\},\qquad k=0,1,2,3.$$

Offsets 0–12 are model parameters; 13–19 are inputs, activations, score and scratch; 20 is zero; 21 is the fixed half-step training constant; 22 and 23 are occupancy and generation. Registration 1149 holds the shared monotone generation sequence. In the earlier external fixture, allocation metadata and generation are maintained on the host and the slot search covers a larger interface interval. The four-slot limit is specifically the later internal/policy fixture, not the maximum capacity of IAM.

A valid handle selects an aligned slot in range, with occupied status and matching generation. Allocation selects the first unoccupied slot, clears it, copies the thirteen parameters from a validated parent or installs the root fixture, sets the half-step constant, advances the generation sequence, records that generation and marks occupied. Release validates the handle and clears its entire slot. In the tested serial implementation the host has temporary handles and counters even where the authoritative metadata is resident.

### Theorem 2 — inheritance and isolation under disjoint writes

In a serial execution satisfying the registration contract, allocating or training a model in a disjoint free slot cannot change the parameters of another live model. Releasing a model cannot erase any other live slot.

**Proof.** For a valid distinct live pair, the intervals I_k are disjoint. Birth reads parent parameters but writes only the newly allocated interval and the shared generation registration, which lies outside all slots. Training reads or writes only the selected slot's parameters and working words. Release clears only the selected interval. Thus no such operation writes another live slot's parameter locations. By the noninterference premise, those parameters remain unchanged. Contact movement preserves their logical values by the contract. Induction over the sequence of successful serial operations proves the invariant. ∎

This theorem does not establish hardware isolation, protection from malformed arbitrary opcodes, or simultaneous-write safety. It also does not require a child to retain its parent: after a successful copy, its parameter words are distinct from the parent's. The recorded XOR grandchild remains valid after the OR parent is released.

### Theorem 3 — generation safety and bounded reclamation

Assume the generation counter advances without wrap, overflow or reuse while old handles remain relevant. A handle for a released model cannot become valid again merely because its slot is reused.

**Proof.** Between release and reuse, occupancy is false, so validation fails. On reuse the newly allocated generation differs from the released generation by monotonicity. The handle's generation comparison fails even though the slot address matches. Subsequent reuse also differs under the same assumption. ∎

There are finitely many representable resident generations, so indefinite execution requires a separate wrap/retirement policy. The theorem applies to the tested bounded lifetime. Clearing a slot makes it reusable in the logical allocator; the final packed identity scan is evidence of explicit cleanup in the tested state, not a secure-erasure guarantee for all physical copies or backups.

### Theorem 4 — mismatch-gated birth and pool-exhaustion nonmutation

For a supplied finite task truth table, evaluate the current model on every sample (or stop at the first mismatch). If the table matches, return the same handle and do not allocate. If there is a mismatch, request a free slot. This implements conditional birth with respect to a supplied task, not autonomous selection of goals.

**Proof.** In the no-mismatch branch the allocation primitive is not invoked. In the mismatch branch birth is attempted exactly when a counterexample to the current model's task agreement has been found. This is a finite decision over the supplied samples; matching them says nothing about unseen inputs. ∎

For the bounded allocator, assume a valid parent and a full four-slot pool. The first-fit search reads each occupancy word, finds no free slot and raises the designated pool-full condition before any slot, generation or birth-counter mutation. The recovery wrapper catches only that condition, leaves the destination handle unchanged and writes status 1 to a separate flag word. On a later explicit release, a retry may allocate the newly free slot, returning status 0. 

**Proof.** The full condition occurs before clearing, copying, incrementing the generation or committing a birth. Thus the pool words, authoritative generation, destination handle and allocation counters are unchanged by the failed attempt; the separately designated status word is intentionally changed. With an explicitly released slot and no intervening allocation, the subsequent first-fit search finds a free interval. Under the successful-operation premises birth completes and sets a fresh generation, so Theorem 3 rejects the old handle. ∎

This is failure-before-mutation for the specified full-pool branch, not a transactional rollback theorem for exceptions in the middle of successful allocation. The tested wrapper has no automatic eviction or unbounded retries; other exceptions fail-stop. Read counters or test-oracle metadata need not remain unchanged.

## 4. Distinguishing resident state from resident control

The historical experiments form three distinct implementation levels and a bounded recovery extension:

**Level A — host-managed lifecycle.** A Python harness issues commands to the unchanged R6 backend. Parameters, activations, exact arithmetic and training writes reside in the existing field. Host supplies addresses, allocation metadata, loops, inputs and labels; an independent scalar oracle checks results.

**Level B — internal mismatch-gated allocation.** A C++ process directly invokes the R6 backend. Occupancy, generation and model words reside in the frame registrations. The mismatch request, allocation, training and release are compiled primitives called by the process's supplied test sequence. No external Python spawn/train commands are needed, but the control is still compiled host code.

**Level C — resident lifecycle bytecode.** A bootstrap writes 39 four-word instructions into registrations 800–955, sixteen task labels into 600–615, five two-word handle registers into 620–629, resident program counter 640 and mismatch flag 641. A limited host interpreter fetches through the co-moving read interface, increments the resident PC and dispatches compiled primitives. A resident JZ instruction branches on the mismatch word; MOVE, BIRTH, TRAIN, VERIFY, DROP, STALE and REUSE exercise the fixed lifecycle. The interpreter caps execution at 100 instructions and training at forty epochs. Explicit cleanup is harness code. The program is supplied by bootstrap, not generated by the models.

The **pool recovery extension** substitutes a fixed 23-instruction program and a TRY_BIRTH primitive. Its separate resident flag distinguishes rejection from success and drives a recovery branch. This is a bounded test of resident resource status, not an unrestricted resource manager.

### Theorem 5 — conditional control at a matched resident program cut

Let a resident program be a finite sequence of trusted instructions with deterministic primitive semantics, resident PC, flags and operands, and a fixed execution budget. Under the registration contract, its logical instruction trace is identical to an abstract interpreter on those same logical words, for the same supplied inputs and prescribed contact operations.

**Proof.** Induct over completed instructions. The resident PC reads as the abstract PC and selects the same logical opcode and operands. The primitive deterministically produces the same logical writes; a conditional branch reads the same logical flag and sets the same next PC. Contact movement preserves logical contents by premise. Therefore the next instruction cut agrees. Terminate at HALT or the specified instruction-budget or fail-stop condition. ∎

This is a conditional refinement proof of the trusted serial interpreter. It does not prove arbitrary program termination or independent physical control; the host interpreter and compiled primitives remain essential. The forty-epoch and hundred-instruction caps bound loops in this fixture. No general executable reproduction, model-authored program, model-generated task labels or simultaneous autonomous execution was tested.

## 5. Recorded M2 acceptance: training and isolation

The four prior source records are dated 15 December 2026. The frozen integrated M2 bundle is identified by SHA256 a767f9f611a9e005649edc701f15b4aaf6bf391c05ef74a36025dd10db6c327c. The three training experiments use the same prescribed lineage, rather than independent generalization datasets.

| Event | Contact cursor | Result |
|---|---:|---|
| Root initialized | 0 | AND |
| Child inherits root, trains OR | 5 | 3 epochs, 3 updates |
| Grandchild inherits OR, trains XOR | 10 | 10 epochs, 20 updates |
| Release OR | 10 | Clear slot |
| Reuse released slot; inherit AND, train NAND | 10 | 6 epochs, 12 updates |
| Return and verify remaining models | 0 | AND, XOR, NAND preserved |
| Explicit cleanup | 0 | Full packed identity scan |

The internal and resident-policy runs also test the no-birth branch for an already satisfied AND task. The recorded training totals are four births including the root, three inheritance events of thirteen parameters (39 copies), and 35 output-head updates. Peak live models were three during these training fixtures. The initial and internal tests verify model parameters and selected outputs; the initial external test additionally checks two fractional inputs per verification. The resident policy test checks truth-table outputs and lifecycle assertions, not an exhaustive repeat of every parameter snapshot.

| Recorded measure | Host-managed | Internal | Resident bytecode |
|---|---:|---:|---:|
| Model checks (different definitions) | 532 | 165 | 44 |
| Inherited copies | 39 | 39 | 39 |
| Training updates | 35 | 35 | 35 |
| Forward / inverse contact events | 10 / 10 | 10 / 10 | 10 / 10 |
| Counted logical contact port updates | 60,357,813,120 | 60,357,813,120 | 60,357,813,120 |
| Frame reads | 5,500,038 | 4,602,438 | 5,426,982 |
| Scatter deltas | 7,404 | 5,064 | 6,238 |
| Recorded wall seconds | 9.59 | 5.34 | 5.72 |
| Recorded maximum RSS (KiB) | 1,792,604 | 1,792,760 | 1,792,500 |
| Final nonidentity bytes | 0 | 0 | 0 |

The policy loaded 156 instruction words and fetched 37 of the 39 instructions, with one taken and three untaken adaptation branches. Mismatch counts for AND, OR, XOR and NAND were 0,2,1,4. The logs record successful exits and full cleanup. These different harnesses do not support a like-for-like speedup comparison. Port updates are counted logical contact operations (including identity behavior), not measured physical instructions, processor cycles or FLOPs. RSS and wall time are host software measurements, not silicon measurements.

## 6. Recorded four-slot exhaustion and recovery acceptance

The separate resource-recovery experiment fills the four-slot pool with the already qualified AND fixture, so no training updates occur. It tests a fifth allocation attempt, verifies nonmutation, releases a preselected slot, retries successfully, tests stale-handle rejection, returns to cursor zero and clears the occupied slots and program metadata.

| Recorded measure | Result |
|---|---:|
| Instructions loaded / fetched | 23 / 22 |
| Total births including replacement | 5 |
| Inherited parameter copies | 52 |
| Full-pool responses / successful retries | 1 / 1 |
| Grouped nonmutation assertions | 99 |
| Model-output checks | 32 |
| Training updates | 0 |
| Forward / inverse events | 5 / 5 |
| Counted logical port updates | 30,192,333,120 |
| Frame reads / scatter deltas | 2,390,304 / 1,828 |
| Final nonidentity bytes | 0 |
| Recorded wall seconds / max RSS KiB | 3.03 / 1,792,760 |

The 99 grouped nonmutation assertions comprise 96 pool words and three grouped checks for counters, generation and destination handle. The flag intentionally changes. One branch is taken and one untaken. The test demonstrates recovery from this one specified exhausted condition with a known release, not automatic eviction, arbitrary allocation policy or expanded capacity.

## 7. Resource accounting and what residency means

The pre-existing field occupies 1,816,473,600 packed bytes in the recorded backend, which is scanned for its identity byte pattern after explicit cleanup. A model reservation is 24 words ×192 trits per word =4,608 trits. Three co-resident models reserve 72 words =13,824 trits, and the four-slot internal pool reserves 96 words =18,432 trits. These are reserved logical word capacities within the already existing field, not additional physical RAM allocated or a measured compression ratio. Thirteen of the 24 words are parameters; the other words serve working state, constants and (in the internal version) metadata.

The policy also retains 156 instruction words, sixteen task-label words, ten handle words, PC and mismatch flag (two words) and one shared generation word, in addition to the four-slot pool. The program, labels and handle regions are disjoint from the pool. Model snapshots retained by verification, compiled code, frame metadata, host scratch and packed field storage are not eliminated. The resident arithmetic/parameter mechanism and the bounded lifecycle are demonstrated only within the specified serial software interface. The resource bounds do not assert that a model can reproduce its executable, operate outside the supplied instruction budget or choose an independent task.

## 8. Standalone exact reference executed for publication

The public [verify_007_reference.js](verification/resident/verify_007_reference.js) requires only Node.js. It implements the doubled-integer head recurrence, copies heads into four abstract disjoint slots, validates generation handles, checks the no-birth branch, trains the three children, verifies unaffected models, fills the pool, checks failure nonmutation, explicitly releases/retries and clears all slots. It was executed for this publication and returned the exact heads and training counts in Section 2. The [recorded JSON](verification/resident/verify_007_reference_results.json) contains its output.

```sh
node verification/resident/verify_007_reference.js
```

This independent reference is intentionally small: it verifies the mathematical toy and abstract lifecycle, not the M2 frame machinery, full thirteen-parameter physical copying, resident bytecode interpreter, contact motion or packed identity scan. Those historical results come from the following original sources and logs.

## 9. Original evidence and reproduction boundary

The following public files are unchanged copies from the development revision 4c5f2bbfedc9bfa5a1459fc5406247c46b74c800. They preserve the source and actual recorded log, including the original checks.

| Milestone | Source | Recorded log |
|---|---|---|
| Host-managed child model | [child_model.py](verification/resident/CHILD_MODEL/child_model.py) | [acceptance.log](verification/resident/CHILD_MODEL/acceptance.log) |
| Internal child | [internal_child.cpp](verification/resident/INTERNAL_CHILD/internal_child.cpp) | [acceptance.log](verification/resident/INTERNAL_CHILD/acceptance.log) |
| Resident policy | [resident_policy.cpp](verification/resident/RESIDENT_POLICY/resident_policy.cpp) | [acceptance.log](verification/resident/RESIDENT_POLICY/acceptance.log) |
| Pool recovery | [build_recovery.py](verification/resident/POOL_RECOVERY/build_recovery.py) | [acceptance.log](verification/resident/POOL_RECOVERY/acceptance.log) |

Source blob identifiers, respectively: a1089ed903f55bf4fd9ba3e826dcbec8294007b3, 13c182d7d673b334821a98ada184bb272b32b4c5, 0c9513e8b5077080e8b53a10df6c2ea4f89b180e, aadf39959e0f86c29c14cdf1013b1087b04d0fe0. Log blobs, respectively: aad6f04a5588fdfb26485e0a29522827c4489671, 43b71001ac02c6a25b157b43c8ecf7e598ff4997, c5a659c37ca57495da3108273688b80355505aef, ca28f33245e2986ade5cf2d8f20da1f30914575d.

Historical provenance: [external lifecycle](https://github.com/KromeMint/icosian-lattice-computer/commit/91d0542702df3f9f379f04e49a903cc106b7e814), [internal lifecycle](https://github.com/KromeMint/icosian-lattice-computer/commit/8106deb9e3abcdef3b85b076b171a11ddb23b3e7), [resident policy](https://github.com/KromeMint/icosian-lattice-computer/commit/e183483ca2a31904b5e46a3b869d055c365c312a), [pool recovery](https://github.com/KromeMint/icosian-lattice-computer/commit/4c5f2bbfedc9bfa5a1459fc5406247c46b74c800), and [frozen M2 integrated checkpoint record](https://github.com/KromeMint/icosian-lattice-computer/commit/b79c4c34acec1291584663063d81c707a9471b39). These links identify a private development repository and may not be accessible to public reviewers.

Full backend reproduction requires the proprietary frozen integrated checkpoint (archive hash in Section 5), its generated R6 backend and M1 packed-field dependencies, a little-endian AVX2 machine, C++17 g++, OpenMP, Python 3 and sufficient memory. The bundle itself is not deposited in the public series. The original C++ fixtures use generated header prefixes from the frozen R6 and internal child sources; the recovery generator pins the resident policy blob and generates its bounded derivative. The full M2 runtime was not independently rerun for publication. The publication therefore offers a self-contained mathematical argument and independently runnable reference, but **not a self-contained public reproduction of the entire resident backend**. Reviewers should not infer otherwise from the source copies or acceptance logs.

## 10. Conclusion

A resident model can inherit a finite parameter state, adapt its own output head, retain isolation from other logical slots, and be reclaimed under a bounded lifecycle protocol. The original M2 software experiments distinguish host management, resident metadata and resident instruction/control state, and qualify a fixed-pool failure/recovery branch. The mathematics states exactly which interface properties these conclusions depend on. None establishes unrestricted autonomous replication, full-network learning, arbitrary parallel execution or physical AI efficiency.

The next publication addresses recursively nested adaptive weights. A child inheriting a model is not the same mathematical operation as a weight containing an internally adapting weight state; both deserve separate definitions, proof obligations and evidence.

All rights reserved. Public review does not grant a license for reuse, training, or redistribution.
