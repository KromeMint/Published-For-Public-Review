# IAM assembly checkpoint 077 — All-field protection and coupled-event recovery

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed software assembly extension of 076; AI-assisted, not peer reviewed. Not a physical durability, timing or density result.

## Assembly, not new foundations

Reuse the verified 076 reference and its substitute systematic mod-30 10+7 SECDED adapter. The archived native odd-shell parity-row source remains unavailable in the retrieved Math tree. This checkpoint does not claim to implement that geometry. The entire historical AB route and four interacting fields remain unchanged in logical size and event schedule.

Registration, transit and oriented memory are now retained as protected ten-symbol blocks, replacing the unprotected operational arrays. Recursive moment and age protection is unchanged. Each event stages absolute protected postimages in a sparse read-through overlay, so successive operations see earlier staged effects but resident data is unchanged until commit. Repeated writes to one block merge into its final postimage. Registration pickup, transit addition, signed edge update, moment injection, registration deposition and any commanded quarter rotation form one serialized modeled transaction. Eager verification arrays are independent and used only for validation.

The protected journal serializes the absolute postimages, bank and block identifiers, width flag, entry count and transaction serial in base 30, then applies the existing 10+7 adapter. A single journal-symbol corruption is corrected. A double within one block is rejected before applying data, and a trusted opening command/postimage resend supplies replacement information. A mismatched expected epoch rejects the journal. The test harness retains the prepared entries for that trusted replay and for postimage validation; this is not autonomous recovery of a corrupted journal. Metadata and global phase reference are trusted, not independently fault-protected. The model assumes atomic journal publication and clearing, serialized observation boundaries, and exact route and expected serial. It does not test real persistence, arbitrary torn journal creation, concurrent readers, interruptions during recovery or whole-tick atomicity. The serial is bounded to four base-30 digits in this test, not an unbounded epoch protocol. The journal data and addresses are protected as codewords; protection does not authenticate intentional modifications.

Each 30-tick audit injects 50 singles and 50 doubles into distinct blocks in each scalar class and 100 singles and 100 doubles into distinct moment codewords. The scrub routine scans every protected block. Only the fault harness has trusted pre-fault copies for restoring rejected double errors; no correction of doubles is claimed. Journal fault patterns are independent from these live-field injections. Faults are nonzero mod-30 symbol errors, not arbitrary physical bit bursts.

## Executed result

| Measure | Count |
|---|---:|
| transactions | 15768 |
| interruptions | 13103 |
| preJournalResends | 2657 |
| redo | 13103 |
| repeatRecovery | 15768 |
| postimageChecks | 2364156 |
| peakJournalBytes | 629 |
| scalarBlocks | 82944 |
| allFieldScans | 707616 |
| scalarSingles | 900 |
| scalarDoubles | 900 |
| momentSingles | 600 |
| momentDoubles | 600 |
| epochRejects | 543 |
| journalSingles | 1212 |
| journalDoubles | 856 |
| journalResends | 856 |
| Full scalar and moment comparisons | 7765632 |
| Cross-field process comparisons | 252288 |
| Total syndrome scans (including reads/journal) | 8686438 |
| All independent data coefficients | 1109376 |
| Protected resident typed-array bytes | 2004912 |

All assertions passed. The 1,109,376 independent payload coefficients are unchanged; total resident coefficient arrays now include redundancy and saved age. No unprotected backing array is used by the operational evaluator after initialization. The independent eager arrays are excluded from resident accounting. The peak journal figure is the actual encoded Uint8Array byte length, excluding sparse overlay, prepared postimage arrays, lookup metadata, objects, control, route geometry, execution code and scratch. It is not total RAM usage. No timing advantage is inferred from operation counts.

## Remaining gates

Recover the original protected odd-shell collective artifacts, establish compatible actual scalar seam chronology, and integrate them without substituting another geometry. Qualify durable journal publication/clear, protected independent control and actual physical datapath separately. Math and IAM Compute remain unchanged.

[Executed reference](Dynamic_Memory_Verification/verify_077_all_field.js) · [Results](Dynamic_Memory_Verification/verify_077_all_field_results.json) · [Baseline 076](076_IAM_Assembly_Protected_Recursive_Memory.md)
