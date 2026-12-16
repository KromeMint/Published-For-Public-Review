# Dynamic Memory III — Intrinsic phase selection and live comparative acquisition

**Robert Aaron Lee Stewart**  
Prime Framework / String Mathematics / Icosian Arithmetic Machine  
Public-review preprint 071 · 16 December 2026

**Status:** Integral moving-frame and concurrent-write acquisition theorem with executed modular verification. AI-assisted; not peer reviewed. Mathematical model, not a physical port, atomic hardware transaction, or throughput measurement.

## 1. Where = What while the carrier moves

Publication 069 established type-defined information and forward process; 070 established independent recursive parent/child access. Here return to the actual native transit field, rather than multiply independent storage by counting overlapping diamonds.

The exact 600-cell has 120 vertices, 1440 directed nearest-neighbor edges and 4800 two-step shortest-path comparative rows. The integral certificate of 061 gives 1320 independent quotient coordinates and a particular basis of 1320 original reads. Its invisible submodule consists precisely of vertex gradients and common edge increments. The moving gauge of 062 obeys N_t U^t=U^t N_0, where U is pushforward by the native H30 clock. No new edge or amplitude memory is assumed.

The earlier [native geometric phase-address proof](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-10/IAM_Native_Geometric_Phase_Addressing.md) gives the signed relative phase from two adjoint comparisons, modulo five and three, followed by the antipodal lift. The program reuses its exact decoder with an integer golden-ring implementation. A current exact pose and its reference are inputs. The decoder recovers phase modulo thirty, not the absolute elapsed epoch or hidden write history.

## 2. Concurrent acquisition theorem

Let A be the 1320 by 1320 unimodular matrix of selected original diamond comparisons in the 061 gauge, and y the current co-moving coordinate vector. At phase t, read row A_j on the geometrically transported path pair. Since transport moves both the gauge and observation, its value is A_j y(t); a known phase is sufficient to select its support. This is the identity of the present ordered geometric relationship, rather than a claim that its endpoint alone contains every payload.

Acquire the rows in any order, at possibly distinct moments. Keep each acquired scalar r_j and mark whether the row has been acquired. For an intervening known additive write delta in co-moving coordinates, update just the acquired scalars by

$$r_j\leftarrow r_j+A_j\delta.$$

New samples are taken from the current field; they do not receive retrospective corrections. Once every row has been acquired, the acquired vector equals A y_final, hence the integral decoder recovers y_final.

**Proof.** The invariant for every acquired j is r_j=A_j y at the current event boundary. Acquisition sets the invariant directly. For a write y'=y+delta, linearity gives A_j y'=A_j y+A_j delta, establishing it at the next boundary. Transport changes only the current geometric representative, not the co-moving coordinates. Induction over any finite interleaving proves the invariant. At completion A is integrally invertible by 061, including over arbitrary additive coefficient groups. QED.

No event history is required for this online final-snapshot correction. The correction ledger is the partially acquired read vector itself, not an additional historical payload. One must still account for its 1320 scalar slots when simultaneously retaining the source field, an acquisition mask, a known reference, and static incidence/decode metadata. This theorem does not recover an opening snapshot when writes are unknown, nor does it grant a physical read or write port. It assumes known write deltas and logically ordered event boundaries.

## 3. Local writes, overlap and cancellation

Each unit gauge-coordinate write is represented by one directed edge, except the paired closing-edge coordinate which uses two equal writes. Under the moving frame each support is transported by the decoded phase. Batch updates combine by coordinate addition; exact cancellation requires no resident edge change. For acquired read j, the change is the sum of its incidences on the changed gauge coordinates. Thus overlapping diamond observations are not isolated memories. They change together according to their shared edge relationships. The algorithm uses reverse incidence lists generated from the original rows, so only affected acquired rows are updated, with no scan over the entire read vector.

The selected basis has at most fifteen incidences per gauge coordinate (061). The number of nonzero coefficients in a row can only decrease under gauge substitution. Therefore a batch with s distinct nonzero gauge-coordinate deltas requires at most 15s acquired-scalar corrections, regardless of the acquisition order. This is a sparse-update bound, not a claim of atomic concurrent hardware or independent writes to every diamond observation.

An arbitrary gradient plus constant can be added to the raw directed-edge field without changing any comparative row. This is an exact negative control for claims that every edge or path contrast is independently observable. Such a write is invisible in this quotient, but may be observable to an additional absolute anchor interface.

## 4. Executed integration

The standalone program combines the unchanged golden geometry and integral row selection from 061, native clock construction from 063, and the 10 December relative phase decoder. It verifies all 3600 ordered same-clock phase comparisons. For each of five residue domains (2,3,5,30,2^64), run four acquisition epochs. Each epoch contains 30 phases, acquiring 44 *distinct selected basis rows* per phase in shuffled order. This is a mathematical batch schedule chosen for the test, not a derived native chronological contact schedule or a clock-equivariant 44-port hardware implementation.

After each acquisition batch, issue six additive write requests, including an equal-and-opposite pair, the paired closing-edge coordinate and random gauge targets. Merge by coordinate. Correct acquired reads immediately. Every fifth phase add an arbitrary invisible gradient plus common increment to the separately maintained raw field. The raw reference is actually transported edge by edge. The normalized working reference remains co-moving. Samples are evaluated from the raw field at transported path supports; their values are compared to the co-moving reference. The decoder receives only the acquired scalars, not the reference payload. The current witness pose drives write support selection; an independent phase counter is used only for checks and reference transport. No historical event list is replayed.

| Fresh verification | Count |
|---|---:|
| Relative phase comparisons | 3600 |
| Complete acquisition epochs | 20 |
| Native phase checks | 600 |
| Moving selected row samples | 26400 |
| Additive write requests | 3600 |
| Resident directed-edge updates | 2379 |
| Sparse corrections of already acquired scalars | 4843 |
| Final gauge coordinate comparisons (including constrained edges) | 28800 |
| Final original diamond comparisons | 96000 |
| Invisible gauge controls | 120 |
| Uncorrected acquisition failures (negative controls) | 20 of 20 |

All corrected acquisitions and all assertions passed. Every uncorrected acquisition differs from the final field in the tested epochs; this is not an assertion that every possible uncorrected schedule fails. The 64-bit field and all read computations use exact BigInt modular arithmetic. The program uses host-indexed arrays, generated permutation maps and generated sparse decode metadata. Full raw and normalized reference fields exist for verification. No direct silicon timing, memory-density, fault-tolerant atomicity, or physical seam qualification is claimed.

## 5. Architectural significance and boundary

Memory does not need to stop moving merely to make a mathematical snapshot of its current comparative information. Known live writes can be folded into the observations as acquisition proceeds. The theorem also makes explicit where the information resides: in retained independent comparative degrees, selected by present geometric relationships, and not in an unbounded collection of overlapping diamond names.

The 1320 samples over 30 phases give 44 samples per batch on average in this particular schedule. This does not prove the same 44 fixed co-moving rows would suffice under a rigid cyclic observation port, nor does it guarantee 44 simultaneously available physical reads. The next acceleration work should combine this write-aware read contract with the established event-separated process and recursive lineage selection, accounting for observation workspace, control, and actual eligible contact schedules.

Provenance: [061](061_Integral_Native_Diamond_Transit_Quotient.md), [062](062_Comoving_Transit_Coordinates_and_H30_Winding.md), [063](063_Native_H30_Comparative_Module_Decomposition.md), [069](069_Dynamic_Memory_I_Where_Equals_What_and_Forward_Acceleration.md), [070](070_Dynamic_Memory_II_Native_Recursive_Expansion_and_Parent_Access.md), [original phase decoder](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-10/golden_native_phase_address.js). Executed [verifier](Dynamic_Memory_Verification/verify_071.js) and [results](Dynamic_Memory_Verification/verify_071_results.json). IAM Compute remains unchanged.
