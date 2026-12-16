# Native factorized orbit accumulation and the protected write boundary

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 052 · Version 1.0 · 16 December 2026

**Status:** Exact coefficient-space accumulation identities and conditional implementation specification. AI-assisted preparation; not peer reviewed.

## 1. Native accumulation

Preprint 050 reduced a collective equivariant gate to orbit sums, logical mixing and uniform redistribution. Here we factor the orbit sum using the independent native residue actions of 024. The earlier Math record [IAM_Dynamic_Carrier_Memory](https://github.com/KromeMint/Math/blob/main/IAM_Geometric_Observations/Research_2026-12-08/IAM_Dynamic_Carrier_Memory.md) distinguishes live carrier payload from reference arrays, historical observations and verification bookkeeping. We preserve that distinction: the following is a factorized coefficient operation, not a demonstrated in-carrier accumulator.

On each sixty-position orbit of L=C30×C2, let F=T^6, G=T^10, E=T^15, and O denote the independent fivefold, threefold, signed binary and orthogonal binary permutations. They commute and have respective orders 5,3,2,2. Their independent product action is free and transitive on the orbit. In the multibank convention the signed bit is a station coordinate, not the logical complex phase.

For an arbitrary real coefficient vector x on one orbit define seven successive vector additions:

$$
a=x+Fx,\quad b=a+F^2a,\quad c=b+F^4x,
$$
$$
d=c+Gc,\quad e=d+G^2c,\quad f=e+Ee,\quad g=f+Of.
$$

Expansion shows c=(I+F+F²+F³+F⁴)x, e=(I+G+G²)c, f=(I+E)e, g=(I+O)f. The combined operator is

$$
\boxed{\mathcal A=\sum_{h\in L}U_h=\mathbf1\mathbf1^T.}
$$

Each group element occurs once by independence of the residues. The output is the orbit sum at every position. This is seven whole-orbit addition operations with translated operands, not seven scalar additions, seven physical ticks, or a proof of minimum circuit cost. Retaining x and c at the indicated reuse points requires live operand access. Every factor is a polynomial in commuting native permutations. No scalar division or dense sixty-by-sixty matrix is required.

## 2. Protection of uniform intermediates

Each intermediate linear map commutes with the full independent displacement group, bank by bank. On an invariant input x=v·1 the seven successive output values are respectively 2v,4v,5v,10v,15v,30v,60v, identically at all sixty positions.

Thus if the inputs and retained operands are invariant, arbitrary independent group shifts of any of those operands do not alter the computed result at whole-operation boundaries. This is stronger than covariance of a nonuniform input, where slipping distinct operands differently can change the result. A proof of coherent whole-orbit additions is needed for the result to extend inside an implementation. The proof does not grant the simultaneous writes or contacts needed by the arithmetic.

In particular the factorization realizes CC^T separately on each orbit, with C the uniform encoding matrix of 050. The normalized projector is CC^T/60; its numerator can be retained homogeneously. An already invariant field has only one real value per orbit, so materializing all sixty copies during every arithmetic operation is mathematically redundant. It does not follow that the physical permutation-protected distributed field can be replaced by a single unprotected scalar register.

## 3. Logical mixing and publication boundary

Suppose independently writable banks expose a coherent orbit-valued interface and an operation M_L on the orbit coefficients. The ambient operator

$$
\mathcal M=I-P+C M_L C^T/60,\qquad P=CC^T/60
$$

commutes with all independent displacements and acts as M_L on the invariant logical subspace, identity on the complement. For orthogonal M_L it is orthogonal. On invariant inputs, gather, logical mixing and redistribution can be evaluated as scalar lineage operations if the interface provides simultaneous logical coefficient access. For arbitrary input the complement term must be retained; simply broadcasting the orbit mean is a projection, not a reversible gate.

One possible implementation contract is a shadow field for the next complete uniform result and a globally qualified atomic selection of the new logical field. It is sufficient at the abstract operation boundary only if both the old and new fields are invariant before selection. A partially written shadow field is not automatically invariant and must not be assumed immune to slips. A sparse update of the active field has the obstruction of 046. Atomic commit, independent operand access, coherent mixing and actual chronological availability remain unproved. No additional native memory capacity is counted for these proposed resources.

## 4. Fresh verification

The [exact checker](Quantum_Verification/verify_052_054.js) constructs all sixty residue positions; checks all 3,600 entries of the sum operator via sixty basis inputs; checks all seven intermediate maps against the four shift generators on each basis input (1,680 comparisons); and checks the seven uniform multipliers on four integer test inputs (28 comparisons). All passed in fresh JavaScript execution on 16 December 2026. The operator proof applies to arbitrary real coefficients. These are not hardware timing or live dynamic-memory tests.

Related: [024](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md), [046](046_Five_Window_Contact_Gates_and_Protection_Obstruction.md), [050](050_Equivariant_Logical_Gates_and_Complete_Contact_Cover.md).
