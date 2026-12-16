# Integral native diamond-transit quotient and division-free comparative recovery

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 061 · Version 1.0 · 16 December 2026

**Status:** Exact finite geometric and integer-linear certificate, with a conditional resident-edge storage model. AI-assisted preparation; not peer reviewed.

## 1. Return to the actual carrier

Preprints 059–060 derive signed relationship propagation and exact termination for a specified logical read. The next question is where independent comparative information can reside. We return to the 600-cell shortest-edge transit field, rather than add another abstract amplitude-memory architecture.

The author's [global cross-diamond interference record](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_GLOBAL_CROSS_DIAMOND_INTERFERENCE.md) establishes rank 1320 over GF(2) and GF(3) for the 4800 two-step path comparisons on the shared 1440 directed edge symbols. Its kernel consists of vertex gradients and common edge increments. The [selective recursive branch write record](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_SELECTIVE_RECURSIVE_BRANCH_WRITE.md) gives fifteen local independent writes for specified four-step diamonds, but the global record shows those writes affect other diamonds. We must not count their local ranks as additional independent memory.

Here we strengthen the global finite-field result to an integral, division-free recovery certificate valid over every additive abelian coefficient group, including integers, golden integers and arbitrary finite residue rings. No extra edge, physical clock or address carrier is introduced.

## 2. Geometric comparative operator

Let Q be the 120 unit-icosian vertices. Two vertices are nearest neighbors if their dot product equals phi/2. There are 12 neighbors per vertex, 720 undirected edges and 1440 directed edges. Treat the latter as independent additive edge labels x_ij in a coefficient group M. This is the same conditional edge-register model as the earlier work, not a proof of 1440 independently writable hardware registers.

For every ordered pair i,j at graph distance two choose one common neighbor k0 as a reference. For each other common neighbor k read

$$D_{i,k,j}=x_{ik}+x_{kj}-x_{ik_0}-x_{k_0j}.$$

There are exactly 4800 such comparisons in the enumeration used here. Denote their integer matrix by D.

For any vertex potential h and common increment c, define

$$g_{ij}=h_j-h_i+c.$$

Every comparison of equal-length paths with equal endpoints annihilates g: the vertex terms telescope and the common increment contributes the same multiple of c to both paths. Thus gradient plus constant is invisible not only to D but to all shortest-route comparisons.

## 3. A gauge that uses neither division by two nor division by three

Select a native triangle r,a,b, and a directed rooted spanning tree containing r→a and a→b, with every edge directed outward. Let s_v be the sum of the edge labels from r to v along this tree, and let d_v be its length.

The two native closed walks r→a→r and r→a→b→r have sums

$$u_2=s_a+x_{ar},\qquad u_3=s_b+x_{br}.$$

Define

$$c=u_3-u_2,\qquad h_v=s_v-d_vc,$$

and the normalized edge field

$$y_{ij}=x_{ij}-c-h_j+h_i.$$

This uses only signed additions and multiplication by an integer (repeated addition in M). It satisfies y=0 on all 119 outward tree edges, and y_br=y_ar because the difference of those two normalized loop sums is u3-u2-c=0.

Conversely, if a field is a gradient plus a common increment and satisfies these 120 gauge conditions, then its normalized field is zero: the two- and three-step loop difference equals the common increment, so the equality of the remaining closing edges forces that increment to vanish; tree connectivity then forces its gradient to vanish. Equivalently the normalization fixes every field already satisfying the conditions. Every edge field therefore has a unique representative modulo gradients and constant in this gauge.

There are 1320 independent additive coordinates in this representative: omit the 119 tree edges and one of the two equal closing edges. This result does not require a field, division, or an assumption about characteristic.

## 4. Integral comparative completeness

**Theorem.** For the native 600-cell directed-edge field, the 4800 two-step shortest-route comparisons recover the entire 1320-coordinate normalized field over every additive abelian group M. In fact a particular subset of 1320 original comparisons suffices, with a signed integer recovery map. The kernel of D over M consists exactly of gradients plus common edge increments.

Proof. The geometric and triangular certificate below is reproducible by the companion program. Enumerate the 120 doubled vertices as the eight signed coordinate axes (nonzero coordinate ±2), the sixteen independent signed unit-coordinate vectors, and the ninety-six even permutations of (0,±1,±phi,±(phi-1)), using the fixed loop order in the program. Use ascending vertex indices for neighbors and directed edges. The triangle obtained is (0,72,76), in this enumeration only; the choice is not canonical.

Substitute the gauge constraints into all 4800 original comparison rows: drop the 119 zero columns and identify the two closing-edge columns. In increasing original row order, reduce each candidate by previously selected pivot rows, always at its smallest remaining column. Accept a new pivot only when its coefficient is +1 or -1, and make it +1 by a sign change. Discard a candidate if its first new coefficient is not a unit. The exact finite certificate produces 1320 distinct unit pivots covering all free columns. In particular 48 candidate reductions with nonunit leading coefficients are skipped; none is divided by that coefficient.

Order the resulting pivot rows by leading column. They form an upper triangular integer matrix with diagonal all ones. Every accepted row arose from a distinct original comparison by integer additions of previously selected rows and a possible sign change. Thus the square matrix of the selected original comparisons in the gauge coordinates has determinant ±1. Its inverse is an integer matrix, and the recorded triangular solve works over any additive abelian group M, including groups with torsion. For arbitrary input x, D x = D y by the gauge construction. If D x=0, the invertible triangular solve gives y=0, so x is a gradient plus common increment. Conversely every such field is annihilated by D. QED.

This is a finite certificate rather than a classification proof for all possible graphs. The exact unit pivots are generated from the native vertex geometry, not from a preloaded comparison matrix or assumed finite-field rank. The result strengthens rank 1320 in two prime fields to an integral split quotient: no hidden divisibility obstruction remains in any modulus. It also proves all other shortest-route comparative rows are integer combinations of the selected two-step rows, by applying the integral decoder and then their original path formula.

## 5. Resident coordinates and local update boundary

In the chosen gauge an increment of a free coordinate is a one-edge update, except for the shared closing-edge coordinate, which uses two edges with equal increments. All 1320 such coordinate increments are independent in the comparative quotient; their sum is an arbitrary normalized field. No other geometric edges have to be changed merely to retain the chosen gauge.

This is an exact additive storage interface on the existing shared directed-edge field. A signed integer or golden-integer logical coefficient can be assigned to a free coordinate; a pair of free real-coefficient coordinates can encode a Gaussian coefficient if an independent pairing and access convention are supplied. At most 660 such pairs fit if each real coordinate is counted once. This is dimensional bookkeeping, not a measured complex memory capacity, physical address selector or proof of simultaneous writes. One may instead assign complex-valued edge labels, but that doubles the underlying real coefficient resources.

Coordinate independence is not isolation of the original diamond observations. In the selected read basis, a unit coordinate increment affects between one and fifteen original comparisons. Other comparisons generally change too. The exact inverse decodes the joint changes; one must not treat each affected diamond as another independent stored value.

The selected rows have four original edge incidences apiece. The generated triangular recovery has 19898 nonzero pivot entries (including pivots) and 24605 forward elimination operations on the scalar readings. These are static decoder metadata and operation counts for this certificate, not live coefficient memory or physical tick latency. The decoder does use indexed workspace. An actual native chronological read and write schedule and access to retained transit values are still required to eliminate external bookkeeping. The proof does not convert the earlier algebraic branch writer into a physically qualified port.

## 6. Executed verification

The [exact verifier](Quantum_Verification/verify_061.js) generates the golden vertex family, nearest-neighbor edges, two-step comparisons, spanning tree and integral certificate from scratch. It checks the 1320 unit pivots and performs twenty full reconstructions (four signed integer fields at each of 1, 8, 32, 128 and 512 bits). It compares all 4800 original reads with those of the reconstructed representative, for 96000 exact comparative checks, and verifies equality with the separately computed gauge representative on all coordinates (26400 free-coordinate values). The largest elimination coefficient observed during matrix construction was 33. Matrix arithmetic uses exact safe integers with an overflow guard; payload arithmetic uses BigInt. All assertions passed in the fresh 16 December 2026 execution.

The previous two-field rank result is recovered as a consequence, with arbitrary modulus now covered analytically. No hardware read port, physical measurement, quantum speedup, scalar seam eligibility, or new independent holonomy capacity has been established. The next step is to derive geometry-eligible schedules for the quotient coordinate updates and test whether the live comparative term masks and their signed coefficients can actually be carried together without host-managed addressing.

Related: [059](059_Native_Nondiagonal_Comparative_Read.md), [060](060_Comparative_Termination_and_Live_Relation_Rank.md), and the historical Math records linked above.
