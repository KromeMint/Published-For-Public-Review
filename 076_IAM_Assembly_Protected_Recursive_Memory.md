# IAM assembly checkpoint 076 — Protected recursive memory in the coupled carrier

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed integrated software model; AI-assisted, not peer reviewed. Extends 075 rather than deriving new foundational mathematics.

## Reuse and scope
The [original joint correction audit](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_JOINT_NATIVE_CORRECTION_AND_DOUBLE_FAULT.md), [live SECDED qualification](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_CONTROL_ANCHOR_AND_LIVE_SECDED_QUALIFICATION.md) and [atomic epoch qualification](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_ATOMIC_EPOCH_QUALIFICATION.md) already establish the 10+7 joint-symbol protection and postimage redo model. The original native check-row Python sources were not present in the retrieved Math tree; their exact parity matrix is not reproduced here. For this integration only, use a standard systematic 10+7 adapter: first five parity rows use all ten weight-three binary columns of length five; two additional rows are (j+1) mod 2 and (j+1) mod 3. Exhaustively check the joint mod-30 syndrome map rather than assume it matches the original native chart. This is a substitute ECC adapter, not a claim of a new native geometric check mechanism or replacement of the original odd-shell construction.

Every recursive chart vector in 075 is now retained in two protected 17-symbol rows, containing sixteen moment coefficients, two base-30 digits of age modulo 180 and two zero padding symbols. No unprotected operational chart or separate age array is retained after initialization. The registration, transit and oriented fields remain unprotected in this checkpoint. The same historical AB route, selected roots, 180 ticks and interaction events are preserved. The oracle remains separate.

## Fault and transaction contracts
The systematic check matrix is [A|-I]. A syndrome lookup maps a unique nonzero single-symbol syndrome to location and delta. Every two-coordinate nonzero error pattern is enumerated to verify nonzero syndrome outside the single-error map. The same model allows correction of one corruption or detection of two per 17-symbol block, not arbitrary larger faults. The decoder scrubs all touched blocks on read. At each 30-tick audit boundary inject 100 singles and 100 doubles into distinct random blocks (including check symbols), then scan all protected blocks without supplying the error locations to the scrub routine. Rejected blocks are restored by trusted pre-fault replay provided by the test harness, not reconstructed from a double-error syndrome. Age and padding are protected alongside the data; location and journal/control state are not protected.

A recursive node write calculates all affected chart-vector absolute postimages before any resident data overwrite. The modeled journal stores the complete postimage set; simulated interruptions before journal creation (trusted resend), after journal creation, torn first row, partial set and complete data before journal clearance are followed by recovery. Repeated recovery after clear is a no-op. This is an in-memory serialized transaction model; it assumes atomic journal creation/clear and trusted resend, has no real restart or concurrent-reader test, and does not make the whole registration/transit/edge/moment interaction atomic. Journal postimage corruption, actual durable storage, control epoch and physical ports remain unqualified.

## Results
| Measure | Count |
|---|---:|
| singleSyndromes | 493 |
| doubleSyndromes | 114376 |
| scans | 1409486 |
| corrected | 600 |
| rejected | 600 |
| trustedRestores | 600 |
| transactions | 15768 |
| interruptions | 13108 |
| redo | 10460 |
| repeatedRecovery | 15768 |
| postimageChecks | 1551726 |
| preJournalResends | 2648 |
| checkSymbolFaults | 727 |
| protectedBytes | 594864 |
| peakJournalBytes | 190 |
| Coupled cross-field events | 15768 |
| Full scalar and moment comparisons | 7765632 |
| Cross-field processing comparisons | 252288 |

All assertions passed. The same 1,109,376 independent coefficients are retained. Protected chart allocation is 594864 bytes; other resident coefficient arrays are 829440 bytes, giving 1424304 actual typed-array bytes, excluding code, route and geometry, lookup, journal object overhead, temporaries and oracle. Peak serialized journal postimage/address estimate 190 bytes (four address bytes per vector), not measured host allocation. The padding and finite-age fields are not independent payload. Counts are software comparisons, not measured hardware speed or memory density.

## Remaining assembly gates
The archived protected odd-shell collective geometry is not integrated: the substitute adapter protects the existing recursive comparative chart only. Next recover original code artifacts or their exact documented check-row matrices and integrate the odd-shell field and scalar/chronological contacts without substituting another geometry. Extend protection to the other resident fields and qualify protected control and full transaction boundaries. Math and IAM Compute remain unchanged.

[Executable](Dynamic_Memory_Verification/verify_076_protected.js) · [Results](Dynamic_Memory_Verification/verify_076_protected_results.json) · [Baseline 075](075_IAM_Integrated_Dynamic_Memory_Assembly_Checkpoint.md)
