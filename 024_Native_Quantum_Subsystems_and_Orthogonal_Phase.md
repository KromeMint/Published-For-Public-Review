# Native quantum subsystems from orthogonal clock exchange and signed phase

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 024 · Version 1.0 · 16 December 2026

**Status:** Exact carrier/address theorem and explicit coefficient-space realization. AI-assisted mathematical synthesis from the author's native phase-action research. Not peer reviewed.

## Abstract

Preprints 022–023 identify a local-setting obstruction in a specified tensor encoding of the four quaternion coordinates. We change the representation, not the carrier: independent labels now carry the native orthogonal-clock involution and the antipodal phase action. The order-thirty clock and orthogonal exchange generate a free sixty-element action with two orbits on the 120 signed vertices. A reference choice gives the exact address decomposition 2×2×5×3×2. The orthogonal-clock bit and phase-parity bit provide independent commuting flips and complementary diagonal address observations, yielding two algebraic subsystems with all four joint X/Z setting pairs. This does not identify the independent-label representation with the quaternion fiber, nor prove physical subsystem separation or coherent detector implementation.

## 1. Native starting point

Use the explicit 600-cell Q=2I of preprints 002 and 018. Write phi²=phi+1 and use Hamilton multiplication. Fix

$$
g=(-\phi,0,1,\phi-1)/2,\qquad h=(1,1,1,1)/2,
\qquad T(q)=gqh.
$$

The signed T orbits have length thirty, T¹⁵(q)=-q, and there are four orbits. Let a=j+(phi-1)k and b=i+j+k be unnormalized imaginary axes. Define

$$
v(q)=\bar q a q,\qquad
c(q)=v(q)\times b,\qquad
u(q)=c(q)/\|c(q)\|,\qquad
O(q)=q u(q).
$$

The exact coordinate census gives ||c||²=4 or 4 phi^(-2), so the unit factor is respectively 1/2 or phi/2. No fitted normalization is needed: both factors are fixed golden-ring scalars with denominator two. In doubled-coordinate arithmetic the cross-product numerator is four times the actual cross product.

This is the author's December 10 native orthogonal phase-action construction, not a newly imposed arbitrary exchange. The present paper uses it to construct independent subsystems on label space.

## 2. Orthogonal involution and clock covariance

**Theorem 1.** O maps Q to itself, O²=I, q·O(q)=0, O commutes with T and the antipode, and O exchanges distinct thirty-tick orbits.

**Proof.** Exact enumeration of the explicit coordinate families verifies membership O(q) in Q and the two allowed cross norms for every vertex. Algebraically u is pure unit and perpendicular to both v and b. Conjugation by u reverses v, so v(Oq)=-v(q), u(Oq)=-u(q), and O²(q)=q u(-u)=q. The real part of qbar Oq=u is zero. Since g commutes with a and h with b, v(Tq)=hbar v(q)h and u(Tq)=hbar u(q)h. Thus O(Tq)=T(Oq). Antipodality leaves v and u unchanged and negates Oq.

For the orbit-exchange assertion an exact certificate constructs the four disjoint thirty-cycles from anchors -1, O(-1), -j and O(-j). Their union has 120 distinct labels. This proves O exchanges the two orbit pairs; it does not follow from orthogonality alone. QED.

The two generators define a free action of C30×C2 on Q. No T^n can agree with O on any vertex because O changes its T orbit. There are exactly two orbits of this sixty-element action.

## 3. Native factorized address

Choose the two reference anchors r_0=-1 and r_1=-j. Every vertex has a unique form

$$
q=T^n O^d r_p,\quad p,d\in\{0,1\},\quad 0\le n<30.
$$

Write f=n mod 5, t=n mod 3 and e=n mod 2. The Chinese remainder identity is

$$
n=6f+10t+15e\pmod {30}.
$$

These are independent residues, not a canonical half-cycle sign digit with carry. In the chosen anchor gauge the four operations are

| Native operation | Address change |
|---|---|
| O | d -> d+1 mod 2 |
| T^6 | f -> f+1 mod 5 |
| T^10 | t -> t+1 mod 3 |
| T^15 | e -> e+1 mod 2 |

All other digits are fixed by each row. They commute. The address p distinguishes the two sixty-element components and is unchanged by these four operations. The factorization is relative to this fixed clock and reference anchors, not a universal decomposition of all possible IAM clock selections.

## 4. Two independent binary registration channels

Let L be the real coefficient space with 120 independent orthonormal basis labels e_q, and use its complexification if desired. This is the independent-label representation of preprint 018. The address gives a basis isomorphism

$$
L_{\mathbb C}\cong \mathbb C^2_p\otimes\mathbb C^2_d
\otimes\mathbb C^5_f\otimes\mathbb C^3_t\otimes\mathbb C^2_e.
$$

Fix p,f,t; the four labels indexed by d,e are a four-dimensional invariant subspace W under O and S=T¹⁵. Define X_d and X_e to be the permutation actions of O and S, respectively. Define the signed address comparisons by

$$
Z_d e_{d,e}=(-1)^d e_{d,e},\qquad
Z_e e_{d,e}=(-1)^e e_{d,e}.
$$

Here p,f,t are fixed and suppressed. Each operator is a symmetric orthogonal involution. On each channel XZ=-ZX, while every operator of the d channel commutes with every operator of the e channel. These facts follow immediately from the independent address actions, and are also checked on all four basis vectors in the companion program.

**Theorem 2.** All four joint setting pairs (Z_d,Z_e), (Z_d,X_e), (X_d,Z_e), (X_d,X_e) define simultaneous orthogonal spectral registrations on W.

For a chosen pair A,B the four projectors are

$$
P_{\alpha\beta}=\tfrac14(I+\alpha A)(I+\beta B),
\quad \alpha,\beta\in\{+1,-1\}.
$$

Commutation, the involution identities and the explicit two-bit basis establish four rank-one mutually orthogonal projectors summing to I. Each X register reads the symmetric or antisymmetric comparison of a native pair; each Z register reads its address polarity. In particular X is not obtained merely by permuting a basis label and reading that label. The coherent pair comparison is an explicitly specified observation on coefficient states, not an already established physical detector.

## 5. Representation boundary

This result does not contradict preprints 022–023. Those papers use the four quaternion coordinates as tensor coefficients and restrict a common pre-rotation to two-sided multiplication. Here the four independent labels are q,-q,Oq,-Oq. Under quaternion synthesis F e_q=q, their image has rank two, since Oq is orthogonal to q and opposite labels synthesize to opposite vectors. Thus W must not be collapsed into the original quaternion fiber. O is a geometry-dependent map on vertices; its linear permutation extension to L is not asserted to be a single quaternion-fiber orthogonal matrix.

The construction gives algebraically independent subsystem actions within one label carrier. Spatial separation, physically independent setting choices, arbitrary coherent coefficient-state preparation and detector dynamics are not proved. It also does not show that an arbitrary address flip is a causally eligible seam event on the original clock fabric. Native exchange and chronological contact must remain separately typed.

## 6. Reproduction and provenance

The underlying orthogonal phase operation and CRT actions were recorded on 10 December 2026 in the author's checkpoint on native independent phase arithmetic (repository Math, commit a0d046baacd43241993f21d0a02c19eb0035196a). The present exact checker independently enumerates the golden coordinates, verifies membership, involution, orthogonality, clock covariance, all 120 distinct addresses and all 480 digit-action checks. It also checks the sixteen cross-channel basis-vector commutations and all eight same-channel anticommutations. Fresh JavaScript execution on 16 December 2026 passed those checks. Integer golden pairs are represented by exactly representable small integers throughout.

Run [verify_024_025.js](Quantum_Verification/verify_024_025.js) with Node.js. Its companion paper develops a joint correlation witness using the new registration channels.

Related papers: [018 — spectral anatomy](018_Native_Quantum_Transport_and_Exact_Spectral_Anatomy.md), [019 — adjoint registration](019_Dual_Adjoint_Registration_and_Spinor_Reconstruction.md), [022 — local gate boundary](022_Independent_Subsystem_Actions_and_Local_Gate_Boundary.md), [023 — joint measurement obstruction](023_Native_Joint_Registration_and_Measurement_Setting_Obstruction.md).
