# Dual adjoint registration, native complex structures and spinor reconstruction in the IAM

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 019 · Version 1.0 · 16 December 2026

**Status:** Exact quaternion identities and finite-carrier reconstruction; conditional correspondence with quantum state geometry. AI-assisted preparation from the author's research records. Not peer reviewed.

## Abstract

The native order-five/order-six clock of the Icosian Arithmetic Machine induces two complementary adjoint observations. One recurs in five ticks and the other in three, while their joint observation has the fifteen-tick projective return. We prove that the joint read reconstructs the full rotation and all ten quadratic spinor coordinates on the 120-vertex carrier, leaving precisely its antipodal sign unresolved. Each of the two clock axes also supplies a compatible complex structure and its own squared complex overlap, with an exact cross-multiplied expression in the original quaternion coordinates. These results separate signed propagation, projective registration and choice of complex observation, and give a falsifiable boundary on a proposed native quantum interface.

## 1. Native setup

Use the 120 unit icosians Q=2I and the clock T(q)=gqh with

$$
g=(-\phi,0,1,\phi-1)/2,\qquad h=(1,1,1,1)/2,
\quad \phi^2=\phi+1.
$$

Let A=Im(g), B=Im(h). Quaternion conjugation is denoted by a bar; golden field conjugation is a different operation. Imaginary quaternions are identified with R³, with usual dot and cross products from quaternion multiplication: xy=-x·y+x×y. No length normalization is used in the primary formulas.

Define the two registered directions

$$
u(q)=q B\bar q,\qquad v(q)=\bar q A q.
$$

They retain the actual native axis norms. In the original coordinates A²_norm=(3-phi)/4 and B²_norm=3/4.

## 2. Complementary clock theorem

**Theorem 1.** Under one tick,

$$
u(Tq)=g u(q)\bar g,\qquad v(Tq)=\bar h v(q)h.
$$

Each u orbit has exact period five, each v orbit exact period three, and the joint read exact period fifteen on Q. The signed carrier itself has period thirty.

**Proof.** The identities follow by substitution, since h commutes with B and g commutes with A. The first adjoint action is a rotation of order five about A; the second a rotation of order three about B. Their only possible shorter period, because five and three are prime, is one. A fixed direction in either would imply q B qbar parallel to A, or equivalently qbar A q parallel to B. This would force g to commute with q h qbar. Commuting elements of orders five and six have product of order thirty: if the product to the k-th power is one, the two powers lie in cyclic groups with coprime orders and are both one. But 2I has no element of order thirty. This last fact follows directly from the scalar-coordinate alphabet ±1, ±phi/2, ±1/2, ±(phi-1)/2, 0, yielding element orders 1,2,3,4,5,6,10. Thus neither read is fixed, and lcm(5,3)=15. The signed return is Theorem 1 of preprint 018.

These are properties of this fixed clock on its own carrier; a general quaternion outside Q can align the two axes and is not covered by the exact-period claim.

## 3. Exact joint reconstruction

Write R_q(x)=q x qbar on imaginary quaternions. The two registers supply three correspondences:

$$
R_q B=u,\qquad R_q v=A,\qquad
R_q(B\times v)=u\times A.
$$

The third follows because unit quaternion conjugation is a proper orthogonal rotation. As proved above, B and v are not parallel for any q in Q. Hence the matrix with columns B,v,B×v is invertible, with determinant ||B×v||².

**Theorem 2.** The pair (u,v) determines the full rotation by

$$
R_q=[u\; A\; u\times A][B\; v\; B\times v]^{-1}.
$$

It determines exactly the antipodal ray {q,-q}, and no additional sign distinction is possible from these registers.

**Proof.** The displayed linear relation holds on a basis, hence determines R_q. If R_p=R_q then qbar p commutes with every imaginary quaternion, so is real and has unit norm, hence equals ±1. Conversely changing q to -q leaves both registers unchanged. Thus the 120 vertices give exactly sixty joint classes of size two. QED.

Writing q=(q₀,q₁,q₂,q₃), all ten independent quadratic coordinates follow without any square root or sign convention:

$$
4q_0^2=1+\operatorname{tr}R_q,\qquad
4q_i^2=1+2(R_q)_{ii}-\operatorname{tr}R_q,
$$

$$
4q_iq_j=(R_q)_{ij}+(R_q)_{ji}\quad (1\le i<j\le3),
$$

$$
4q_0q_i=(R_q)_{kj}-(R_q)_{jk}\quad ((i,j,k)\text{ cyclic}).
$$

These follow by expanding q x qbar in Hamilton coordinates. They reconstruct the rank-one tensor qqᵀ, with trace one. In this precise sense the two adjoint observations are jointly complete for a pure projective quaternion state on Q. They do not reconstruct arbitrary mixed states from a single pair, or arbitrary 120-label amplitudes.

## 4. Two native complex structures

For a nonzero imaginary quaternion B define J_R q=qB/||B||. Likewise J_L q=Aq/||A||. These are real-linear, orthogonal, skew-adjoint operators squaring to -I, and both commute with the synchronized T. They commute with each other because left and right actions commute. Their distinction is essential: J_R and J_L are not interchangeable measurements in one fixed chosen complex structure. For this choice of axes the normalized imaginary units belong to a real extension if their lengths are not in the golden field; the unnormalized identities below avoid that extension.

With J=J_R or J_L, a compatible Hermitian form on V=R⁴ viewed as a two-dimensional complex space is

$$
H_J(q,r)=q\cdot r+i(Jq)\cdot r.
$$

Our convention is conjugate-linear in the first variable, linear in the second. This follows from skew-adjointness and J²=-I. The squared norm H_J(q,q) is the native norm squared, and T is unitary for both choices separately.

For unit q,r, put d=q·r and e=(qB)·r. Then

$$
2(\|B\|^2d^2+e^2)=\|B\|^2+u(q)\cdot u(r).
$$

**Proof.** Set s=qbar r=s₀+w with w imaginary. Then d=s₀ and e=B·w. Dot-product invariance gives u(q)·u(r)=B·R_s B. Expanding the quaternion rotation yields (2s₀²-1)||B||²+2(w·B)², proving the identity. Replacing right by left multiplication and using r qbar proves the analogous expression with A and v; reversal of the relative rotation does not change its quadratic dot response.

Dividing by 2||B||² (or 2||A||²) gives

$$
|H_{J_R}(q,r)|^2=\frac{1+u(q)\cdot u(r)/\|B\|^2}{2},
$$

and the left counterpart with v. This is the algebraic form of a squared complex overlap on the associated two-state sphere. No empirical probability assumption appears in the identity. Selection of a physical measurement, an actual tensor product for composite systems and an outcome-frequency law are separate obligations.

## 5. Complementary information and sign

Synchronized transport preserves both signed comparisons d and e because T is orthogonal and commutes with the corresponding multiplication. Negating just one input negates H_J, but leaves its squared magnitude unchanged. The original real metric also gives

$$
\|q+r\|^2-\|q-r\|^2=4(q\cdot r).
$$

Relative sign is therefore accessible to a coherent comparative even when the two separate projective registrations discard it. These are exact statements about signed input records; they do not require two physically coexisting trajectories. They also do not imply that an absolute sign is detectable by a projective observation.

The two complex structures arise from different handed operations and remain compatible with the same clock. The combined projective registration recovers a larger state description than either sphere alone, but this is not a proof of bipartite entanglement. The carrier is one quaternion fiber, not an independently specified tensor product of two qubits.

## 6. Golden arithmetic and residue boundary

In doubled imaginary coordinates the previously recorded exact census of ||(2B)×(2v)||² on Q is 4 on sixty vertices and 8-4phi on sixty. Its two field norms are both 16 since 8-4phi=4phi^{-2} and phi is a unit. Thus the reconstruction determinant in actual coordinates is respectively 1/4 or phi^{-2}/4, and is a unit in Z[phi,1/2]. Conditional on a valid native reduction of the coordinate and Hamilton identities, the reciprocal basis therefore remains defined in every odd characteristic, including the nonreduced golden quotient at five. This is an algebraic statement, not an order or positivity structure over finite fields.

In contrast the divided complex-overlap expression may fail where an axis norm is zero or noninvertible (e.g. three for B and five for A). The cross-multiplied polynomial identity remains valid. Reconstruction and divided measurement readout must not be confused.

## 7. Reproducibility and status

The author's 8 December 2026 exact geometric-quantum transport audit reports the following previously executed software checks:

| Check | Passed |
|---|---:|
| Adjoint transport | 240/240 |
| Squared overlap, both axes | 28,800/28,800 |
| Signed relative transport, both axes | 28,800/28,800 |
| Antipodal/interference comparison | 14,400/14,400 |
| Joint rotation-basis reconstruction | 360/360 |
| Joint quadratic-tensor reconstruction | 1,200/1,200 |
| Full golden quotient rings, odd prime characteristics | 20/20 |
| Residue field realizations | 29/29 |

The historical standalone implementation is identified as iam_quantum_geometry.py in the research record. These are not newly run tests or physical measurements. To reproduce the identities independently, enumerate the explicit 120 coordinate vectors of preprint 002, compute u and v with exact rational golden pairs, tally the joint register, evaluate the determinant and reconstruct R, and for every ordered pair check the cross-multiplied overlap on both axes. A negative control is to set v parallel to B: the reconstruction matrix becomes singular. A second control is to negate a single q: all quadratic reads agree, while its signed overlap with itself changes from +1 to -1.

## 8. Relation to the quantum programme

The mathematical mechanism is now explicit: thirty-tick signed transport → complementary five- and three-tick adjoint observations → complete fifteen-tick projective registration → conditional squared complex measurement. The unresolved physical bridge is how a source selects and couples a registration channel to a detector, how chronological seam eligibility constrains coherent histories, and how outcome statistics are obtained. The established finite mathematics should be independently testable without presuming that bridge.

Related public preprints: [001 — wave/particle observation](001_Wave_Particle_Duality_and_Observational_Collapse.md), [002 — quadratic overlap and finite-context boundary](002_Native_Quadratic_Overlap_and_Born_Rule_Correspondence.md), [018 — spectral anatomy](018_Native_Quantum_Transport_and_Exact_Spectral_Anatomy.md).
