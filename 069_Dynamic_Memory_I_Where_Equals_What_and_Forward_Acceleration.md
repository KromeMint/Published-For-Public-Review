# Dynamic Memory I — Where = What: intrinsic geometric type, controllable moments, and forward acceleration

**Robert Aaron Lee Stewart**  
Prime Framework / String Mathematics / Icosian Arithmetic Machine  
Public-review preprint 069 · 16 December 2026

**Status:** Proof synthesis and fresh exact modular verification; AI-assisted, not peer reviewed. First installment of the dedicated dynamic-memory series. This is a mathematical reference implementation, not a new physical capacity or silicon throughput claim.

## 1. The architectural starting point

The original [Where = What research, 8 December 2026](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-08/IAM_Where_Equals_What.md) makes a distinction that must survive every later implementation: select the present geometric type of information rather than reconstruct a historical logical word address. The native type is its signed geometric relationship, not a claim that identical positions encode arbitrary unrelated payloads without retained state. Earlier papers 006 and 011 set out geometric memory and recursive carriers. Papers 061–064 establish the independent transit quotient and its moving reference. Paper 068 operates directly on a recursive parent-residual chart.

There are three different questions: (i) which current geometric relationship is being observed; (ii) which independent coefficients are retained; (iii) which process does forward evolution perform on those coefficients. The distinction between these is essential to expansion. Additional derived observations are not extra independent memory.

The earlier [native phase-address proof](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-10/IAM_Native_Geometric_Phase_Addressing.md) distinguishes the four H30 clocks by a golden inner-product invariant and reconstructs phase from the fivefold, threefold and signed antipodal comparisons. The formula n0=(6f+10t) mod 15 and the antipodal sign determine the signed phase, without a 120-vertex address table. That proof applies to exact native poses and a specified reference chart, not arbitrary unknown histories. We retain its scope rather than re-derive it.

## 2. Geometric type is a covariant observable

Reuse the established current-frame matched-block transport

X_U -> L X_U U^T,  X_V -> L X_V V_B^T.

Here L is the four-coordinate signed transport, X_U and X_V are 4-by-5 coefficient arrays and the right matrices are the original direct and folded comparisons. The folded covector mu=(-1,-1,0,1,1)^T satisfies V_B^T mu=mu. Thus m=X_V mu is a four-vector selected by its geometric type, and its evolution is m'=Lm. It is covariant, not a fixed laboratory scalar.

For the direct chain take the original primitive shapes

a=(-1,0,1,1,0)^T,
b=(2,-1,1,-1,-1)^T,
c=(1,-1,0,0,0)^T,

with Ua=a+b, Ub=b+c, Uc=c, as established in the source research. In X_U=A0 a^T+A1 b^T+A2 c^T, the three covectors

a*=(-1,-1,0,0,-1), b*=(0,0,0,0,-1), c*=(0,-1,0,0,1)

satisfy the exact Kronecker pairing with the three shapes. Therefore the current geometric relationships select A0,A1,A2 without historical-address inversion, and this read is valid over every additive integer coefficient module. The read assumes the specified direct submodule; arbitrary other modes may alias it. For the folded read the unit response v=(0,0,0,0,1)^T satisfies mu^T v=1.

The four vector types together comprise sixteen independently controllable observable scalars per modeled carrier, not forty plus sixteen. The sixteen are projections/submodule coordinates of the existing forty, not newly created capacity.

## 3. Memory and process share the forward transformation

The earlier what=where coupled update with pre-block injection x is

m'=L(m+x),
A0'=L(A0+m+x),
A1'=L(A1+A0+m+x),
A2'=L(A2+A1).

This is a precise example of resident information participating in computation. The process state advances with the memory, using the same geometric frame. No input history is required to evaluate the next state. The coupling itself is part of the established mathematical model; physical availability and chronological seam qualification are separate.

Write s=(m,A0,A1,A2), B=[[1,0,0,0],[1,1,0,0],[1,1,1,0],[0,0,1,1]]. For a gap of k matched blocks with no further injection, the full action is (B tensor L)^k. Because the two factors act on different indices, this equals B^k tensor L^k.

**Forward gap theorem.** For every nonnegative integer k the exact updated state is

$$
\begin{aligned}
m_k&=L^k m,\\
A_{0,k}&=L^k(A_0+km),\\
A_{1,k}&=L^k(A_1+kA_0+\binom{k+1}{2}m),\\
A_{2,k}&=L^k(A_2+kA_1+\binom{k}{2}A_0+\binom{k+1}{3}m).
\end{aligned}
$$

Proof: B=I+N with N^4=0. Expand B^k=I+kN+binom(k,2)N²+binom(k,3)N³, or induct directly using Pascal addition. Applying L^k to each vector commutes with the scalar moment transform. This proves the formulas, including k=0. The binomial coefficients are integers computed from the known gap, not divisions of payload values in the coefficient ring. Consequently the formulas work in binary, ternary, even composite rings and arbitrary integer modules supporting the given L action. QED.

This is String Mathematics termination on the native moment chain: the fourth difference of the co-moving unforced process is zero. The carrier's nontrivial L evolution has not been discarded. It is applied once per event interval using a forward power. Repeated squaring takes O(log k) four-by-four matrix products and four matrix-vector products, with a constant number of matrix workspaces. The reference uses no table of historical states. Integer coefficient bit-width can grow without bound in the exact nonmodular case; the operation count alone is not a bit-complexity or timing guarantee.

An injection at the opening of an interval modifies m before the jump. Any intervening injection, seam coupling, observer side effect or changed operator must split the interval or be explicitly incorporated; the jump is not a license to bypass unknown causal events. An event scheduler must provide the gap. This is not a proof of faster physical time or autonomous discovery of unknown event times.

## 4. Pulse control is the inverse relationship

In the common terminal frame, four consecutive injections p1,p2,p3,p4 with respective remaining horizons 1,2,3,4 produce the four moment vectors

m=p1+p2+p3+p4,
A0=p1+2p2+3p3+4p4,
A1=p1+3p2+6p3+10p4,
A2=p2+4p3+10p4.

Let u=A0-m and v=A1-m. Direct signed differences recover

p4=A2+3u-2v,
p3=v-2u-3p4,
p2=u-2p3-3p4,
p1=m-p2-p3-p4.

Substitution gives the target exactly. Thus the four-horizon matrix is unimodular, and target selection needs no payload division even in characteristics two, three and five. This is an explicit inverse of the earlier pulse-control theorem, not an independent extra memory allocation. To realize actual earlier-chart injections, use the established finite-horizon frame compensation L^(-h) in pulse design; this does not require reverse elapsed-time access in the running memory. The fresh pulse battery checks the terminal-frame algebra, not a physical injection gate.

## 5. Fresh verification and acceleration accounting

The accompanying [verifier](Dynamic_Memory_Verification/verify_069.js) uses L and V_B from the existing 500k persistence reference. It independently checks the folded fixed covector and all nine dual-shape pairings. It inherits the direct chain action from the earlier what=where proof; it does not independently regenerate the full pentlet or U. For each of five moduli, an explicit reference advances all 500000 matched blocks, with the same deterministic vector injections as the event-separated calculation. At every event boundary the sixteen moments and all sixteen reconstructed geometric-type reads are compared. The compact evaluator retains sixteen moment scalars plus temporary matrices, not independent full history arrays; the explicit step reference and reconstructed geometry serve as verification. Long waits are additionally checked against an independently exponentiated full sixteen-dimensional operator.

| Coefficient domain | Explicit reference blocks | Event intervals | 4x4 products for event gaps | 4-vector products for event gaps |
|---|---:|---:|---:|---:|
| mod 2 |500000|124|2164|496|
| mod 3 |500000|113|2008|452|
| mod 5 |500000|122|2172|488|
| mod 2^64 |500000|128|2233|512|
| mod (2^256-189) |500000|126|2176|504|
| Total |2500000|613|10753|2452|

The explicit reference uses four L-vector operations per block (ten million in total). The event method also incurs the matrix products and moment arithmetic shown above. These are algorithmic operation counts, not equal-cost operations or measured speedup. The gap count reduction is approximately 4078:1 for the chosen sparse events. It is not a general acceleration factor when every block has an event.

Fresh checks: 9808 moment comparisons, 9808 shape-read comparisons, 720 long-horizon scalar comparisons (including 10^12 and 2^63-1 matched blocks), 5120 pulse-control scalar comparisons. All passed. A preliminary pulse inverse expression was corrected by signed elimination before publication; the released checker uses the corrected formula. Results are retained in the [JSON log](Dynamic_Memory_Verification/verify_069_results.json). No timing or energy measurement is claimed.

## 6. Dynamic-memory publication program

I — Geometric type and forward process (this paper).
II — Native recursive expansion: prefix lineage, endpoint collisions, independent parent residuals, scalar hosting and exact capacity accounting. Distinguish address space, live retained payload and derived observables.
III — Direct geometric selection and concurrent memory operations: native phase selection, moving-frame writes, cross-diamond interference and isolation contracts.
IV — Process acceleration: compose native string termination, scalar width, parent collective reads and event-separated propagation; test dense and sparse negative controls.
V — Multi-carrier co-residency and chronological qualification: actual seam enable, sign lineage, fault detection, and shared compute/read resources.

These are planned publication subjects, not already proven implementation claims. The series will reuse the archived proofs and cite their original dates, test integration rather than repeatedly rename the same result, and identify conditional physical assumptions. No modification to IAM Compute or its quantum branch is made.

## Provenance

- [Where = What, 8 December](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-08/IAM_Where_Equals_What.md) (blob 11cfbf2643cf994e851805bc18cebfdcdf5c0a4d).
- [Native phase addressing, 10 December](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-10/IAM_Native_Geometric_Phase_Addressing.md) (blob 1b84047c1a4ff92181c6c44df1fd4445949a968f).
- [500k persistence audit, 12 December](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-12/IAM_500K_Memory_Persistence.md) (blob 84277b6bec05ccdd364cd698220814533018f59f).
- [Pascal clock-covariant memory, 13 December](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-13/IAM_PASCAL_CLOCK_COVARIANT_MEMORY.md) (blob 6d37d75f1c2a77ca372ee95b0c8b0e43773ae298).
- [Interstation lineage phase read, 15 December](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-15/IAM_INTERSTATION_LINEAGE_PHASE_READ.md) (blob f1d3272a12174b0564787361781a22a6c06acb61).
- [061](061_Integral_Native_Diamond_Transit_Quotient.md), [062](062_Comoving_Transit_Coordinates_and_H30_Winding.md), [063](063_Native_H30_Comparative_Module_Decomposition.md), [068](068_Integrated_Native_Parent_Residual_Temporal_Read.md).
