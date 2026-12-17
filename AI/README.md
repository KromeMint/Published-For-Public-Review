# IAM AI — public-review preprint series

Robert Aaron Lee Stewart · Prime Framework / IAM  
Series inaugurated 17 December 2026.

The AI research series documents the native geometric carrier, continuously evolving contextual state, learning and model lifecycle of the IAM. Each numbered preprint is independently readable: definitions, premises, explicit proofs, executable evidence where available, accounting, negative controls and scope boundaries. The series is separate from the physics corpus and from general compute milestones. Publication order follows mathematical dependencies, not necessarily original discovery dates.

## Released preprints and supporting references

| ID | Preprint | Evidence |
|---|---|---|
| IAM-AI-001 | [Continuous causal computation on the 600-cell carrier](001_Continuous_Causal_Computation.md) | Exact signed closure, causal factorization, bounded transport; 120,000 recorded output comparisons |
| IAM-AI-002 | [Exact moving-frame rolling context on the 600-cell](002_Moving_Frame_Rolling_Context.md) | Exact comparative recovery and phase consistency; 40,960 recorded stage events and 3,600 forward phase comparisons |
| IAM-AI-003 | [Causally versioned online learning on the moving IAM carrier](003_Causally_Versioned_Online_Learning.md) | Exact phase-aligned scoring and update equivariance, feedback confluence and bounded queue; 40,120 recorded feature checks |
| IAM-AI-004 | [Distributed local geometric learning and exact score propagation](004_Distributed_Local_Geometric_Learning.md) | Local score and update invariants, bounded feedback, additive interaction obstruction; 12,060 recorded feature checks and 3,000 matched predictions |
| IAM-AI-005 | [Native interaction features and exact operator learning on the 600-cell](005_Native_Interaction_and_Operator_Learning.md) | Collision-fiber sufficiency, 7,200 two-sided operators, relative identification and exact sparse evidence; recorded interaction and specialist replay |
| IAM-AI-006 | [Bounded orientation, golden weight closure and complementary adaptive banks](006_Bounded_Orientation_and_Weight_Closure.md) | Dual-embedding coefficient bounds, finite orientation orbits, additive bank collapse and matched-capacity controls; 79,872 recorded decisions |
| IAM-AI-007 | [Resident model inheritance, adaptation and bounded child-model lifecycle](007_Resident_AI_and_Child_Model_Lifecycle.md) | Inheritance, isolation, generation safety, resident control and pool recovery; four historical acceptance logs and newly executed standalone reference |
| IAM-AI-008 | [Recursive nested adaptive weights and contextual geometric selection](008_Recursive_Nested_Adaptive_Weights.md) | New finite-depth recursive selector-weight construction; closure, one-leaf correction, phase consistency and interference control; 72,600 logical leaf-state checks |
| IAM-AI-009 | [Continuous AI architecture: causal interfaces, recursive adaptation and resident lifecycle](009_Integrated_Continuous_AI_Architecture.md) | New exact host integration reference; 2,700 feature checks, 720 cross-schedule output comparisons, 34,560 leaf-state comparisons, and stale-generation feedback rejection; adverse predictive result preserved |
| IAM-AI-009A | [Ordered transport residual re-audit of synthetic prediction](009A_Ordered_Transport_Residual_Reaudit.md) | Same-stream 172/180; 170/170 after identification; 720 hidden pair/factor cases and 23,040 frozen held-out predictions, within supplied noiseless family |
| IAM-AI-009B | [Recursive operator-valued weights on signed holonomy returns](009B_Recursive_Operator_Weights_and_Signed_Holonomy.md) | Exact quotient connection, Q8 signed returns, recursive inverse-residual adaptation, 6,120 training events and 4,080 frozen paired tests; incomplete context learning disclosed |
| IAM-AI-010 | [Native relational closure and the evidence for co-resident learning (v2.0)](010_Exact_Weight_Closure_and_Matched_AI_Benchmarks.md) | Original String carrier bridge, relationship-specific identities, clock/payload distinction, phase confluence and nested registration covariance; historical native benchmarks, not conventional training counts |

The verification directory contains original pinned development sources and explicitly identified new mathematical references. Publication-date proofs are assembled from the recorded constructions. Historical backend and numerical optimization runs were not generally rerun; AI-007 through AI-010 contain newly executed standalone references, including the AI-009 original-selector rerun and AI-010 v1 historical independent fixed-grid replication.

## Publication status — native scope revision

All ten numbered documents and two supplements have been released. The series is under author-directed nativity review; release count is not certification of the original complete native AI mechanism. AI-010 v2.0 now presents the recovered original String comparative and carrier closure proofs and their actual benchmark records. Conventional training results are retained solely as historical comparisons in verification/training and earlier Git history. The full native recursive adaptive law and its matched training benchmark remain unqualified in this public series.

**Reading distinction:** AI-001–002 specify scoped transport and context models; AI-003–006 include historical host learning/score/operator controls; AI-007 qualifies bounded resident toy-model operations. AI-008, 009, 009A and 009B contain publication-stage mathematical reference constructions, not recovered original native learning architecture. AI-010 v2.0 is the source-grounded native comparative foundation and evidence synthesis. None of the host controls or publication-stage references should be treated as the defining IAM training procedure.

Recursive weight-within-weight research is an explicit author-directed publication requirement as of 17 December 2026. AI-008 supplies a new finite-depth mathematical reference and executed checks, not a recovered historical nested-weight implementation or resident backend integration. The original detailed mechanism was not located in accessible records; a later paper or revision may supplement the lineage. The distinction from additive bank stacking remains essential.

New papers may be inserted or divided as evidence demands. Earlier work and negative results are to be preserved, not overwritten to fit the publication narrative.

## Reproduction

Run from this directory using Python 3:

```sh
python3 verification/iam_stream_fifo_v02.py
python3 verification/iam_stream_context_v03.py
python3 verification/iam_stream_integrated_v07.py
python3 verification/iam_stream_local_v08.py
# AI-005 requires NumPy:
python3 verification/iam_stream_interaction_v09.py
python3 verification/iam_stream_recall_v18.py
python3 verification/iam_stream_compose_v19.py
# AI-006 also requires NumPy:
python3 verification/iam_stream_bounded_v14.py
python3 verification/iam_stream_rotate_v15.py
python3 verification/iam_stream_complement_v16.py
# AI-007 independent mathematical reference:
node verification/resident/verify_007_reference.js
# AI-008 independent mathematical reference:
node verification/verify_008_nested_weights.js
# AI-009 exact host integration reference:
node verification/verify_009_integrated_reference.js
node verification/verify_009_holonomic_reaudit.js
node verification/verify_009B_recursive_holonomy.js
# AI-010 v2.0: original native String carrier source and progression (pytest required for first command)
python3 -m pytest verification/native/Compiler/test_string_carrier_bridge.py -q
python3 verification/native/records/IAM_canonical_clock_strings.py
# Historical arithmetic comparison only:
node verification/training/verify_010_golden_grid.js
```

AI-001 through AI-004 use the Python standard library; AI-005 and AI-006 additionally require NumPy. AI-010 historical numerical controls require NumPy; the historical independent fixed-grid reference requires Node.js. AI-010 v2 includes the original native String bridge and progression source; their historical results were not rerun in this revision. The listed streaming programs and AI-007/008/009/010 mathematical references need no development repository. AI-007's original resident backend fixtures additionally require the private frozen M2 checkpoint, which is not included in this release. The papers identify the source revisions and distinguish previous results from new mathematical exposition. None of these releases is a silicon AI benchmark or a claim of language-model capability.

## Review and rights

All papers are preprints for public review, not peer-reviewed results. AI-assisted preparation is disclosed. Prior source dates and Git identifiers document the recorded lineage; they do not themselves establish priority over all external literature. All rights reserved; public visibility is not a grant of permission to reuse or train on the material. No original development repository has been changed in making this release.
