# IAM assembly checkpoint 082 — All 216 hosts at recursive depth three

Robert Aaron Lee Stewart · Prime Framework / IAM · 16 December 2026

**Status:** executed software scaling benchmark extending 081. AI-assisted, not peer reviewed. Not FPGA/ASIC resource or timing qualification.

## Full population and actual execution

Expand all 216 existing hosts to depth three, preserving all four other memory classes, signed relative contacts, historical AB transport, and existing protected event transaction contract. Each tree has 27,931 nodes, including 27,000 deepest-level nodes, each independently initialized with 16 mod-30 moment coefficients. Thus 6,033,096 moment vectors contain 96,529,536 recursive coefficients. The other fields retain 1,909,440 independent coefficients. All five classes coexist in actual allocated arrays, not a projected count or alternative configurations. Total 98,438,976 independent coefficients; protected resident arrays 208,371,312 bytes.

Run 30 ticks with a dense commanded event on every host at each tick, including real modeled AB crossings and additional local commands. The latter do not imply new physical seam eligibility. Actual deepest-level writes occur on all 216 hosts. Keep the six exact relative-frame contact gates, existing substitute 10+7 SECDED adapter, modeled interrupted event recovery and full scrub schedule. No change to Math or IAM Compute.

## Reference and audit

The full eager moment sweep becomes costly at this population. The checked run independently retains every point vector in its opening frame, not in the operational residual/family/pair chart. Construct the full 16x16 process powers by repeatedly applying the direct one-block signed step to coordinate basis vectors; confirm the 180-block identity. Reference point reads use this independent matrix power, and additions at time t update opening-frame point values by the inverse power. This is exact because the operator is invertible modulo 30 and common to the model. Signed exchanges use reference opening point values independently. No oracle payload is fed to the operational evaluator. Other four reference fields retain the existing explicit transport and independent updates. This is a point-coordinate matrix-power oracle, NOT a full eager moment sweep.

For efficient initialization use a parent-block streaming encoding, retaining no separate operational point field. At the final full audit, encode the independently retained point values in the same parent-block chart, evaluate each expected chart vector at the actual stored age using direct-step matrix powers, and compare all 96,529,536 scalar components with resident storage. Verify all 12,066,192 recursive parity blocks and age/padding ranges. The bulk encoding routine is shared by initialization and final reference encoding, so this is not a second independently implemented chart encoder. Additionally decode eight selected logical paths per host through the existing independent lineage-read implementation and compare against direct point reference. During events check every selected vector and collective query as before. Full opening audit is omitted; final audit includes all recursive chart components and other four fields. Full parity scan also takes place during scrub. Every actual comparison passed.

Run the same workload separately in resident-only mode without the reference arrays or full reference propagation. Both runs have matching final per-bank pairs of noncryptographic 32-bit rolling fingerprints, covering all 208,371,312 resident bytes across 220 banks, and exactly matching 240 root/clock registration labels. This cross-run comparison is NOT bytewise equality; the checked full coefficient audit is exact. The seed and events are deterministic. The reference still stores full point arrays in checked mode. Resident mode releases transient per-host opening point buffers after initializing each host; garbage collection and peak RAM not measured.

## Executed results

| Measure | Count |
|---|---:|
| Depth-three hosts | 216 |
| Independently populated recursive nodes | 6033096 |
| Recursive coefficients | 96529536 |
| Total independent coefficients | 98438976 |
| Actual deepest-level writes | 2961 |
| Hosts with deepest-level writes | 216 |
| AB crossings | 2628 |
| Additional local commands | 3852 |
| Signed contacts | 30 |
| Protected transactions | 6510 |
| Simulated interruptions | 5419 |
| Recursive chart updates | 21889 |
| Resident selective advancements | 45851 |
| All-field scrub scans | 12257136 |
| Field single faults corrected | 300 |
| Field double faults detected | 300 |
| Journal singles corrected | 500 |
| Journal doubles rejected | 353 |
| Exact full recursive chart component comparisons | 96529536 |
| Recursive parity block checks in full audit | 12066192 |
| Other full field component comparisons | 1909440 |
| Logical moment sample scalar comparisons | 27648 |
| Cross-field moment comparisons | 103680 |

All final assertions passed. Field and journal doubles use trusted replay; this is not autonomous double correction or physical durability. Neither concurrent ports nor actual atlas clock cadence nor original native parity rows are qualified.

## Measured performance and bottleneck

| Timing in ms | Checked | Resident-only |
|---|---:|---:|
| Initialization | 61983 | 62367 |
| Tick loop | 53075 | 20167 |
| Scheduled full scrub | 18277 | 17703 |
| Event/root/contact loop | 2826 | 2463 |
| Full audit | 28809 | 0 |
| Reference propagation | 3163 | 0 |

Resident loop rate 322.80 transactions/s inclusive of scheduled scrub. The event/root/contact portion alone processes 2643.12 transactions per second of that portion, not sustainable full-system throughput. Scrub accounts for 87.78% of resident tick loop. This identifies population-wide protection scans as the bottleneck at this scale, not selective moment access. Initialization and final fingerprinting are outside loop timing. Single executions per mode, no warmup, CPU pinning, repeated trials or hardware timing. No matched smaller-duration comparison claimed.

Protected arrays: recursive 205125264 B; four other classes 3246048 B; total 208371312 B; peak encoded journal 731 B. These exclude reference storage, geometry, metadata, runtime, scratch, and transient buffers; not total process RAM or physical memory generated by geometry. Depth four/five across every host remains untested. Next engineering work is scan scheduling/throughput with unchanged fault-detection contract, not eliminating protection or counting unallocated states as memory.

[Executable](Dynamic_Memory_Verification/verify_082_all_hosts_depth_three.js) · [Results](Dynamic_Memory_Verification/verify_082_all_hosts_depth_three_results.json) · [081](081_IAM_Assembly_Performance_and_Depth_Three.md).
