# Golden-weighted joint registration and an exact CHSH witness on native IAM phase channels

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 025 · Version 1.0 · 16 December 2026

**Status:** Exact algebraic correlation witness with explicit coherent-state and quadratic-readout assumptions. AI-assisted preparation. Not peer reviewed; no physical Bell experiment claimed.

## Abstract

The orthogonal-clock bit and antipodal phase bit of preprint 024 give two commuting algebraic observation channels on a four-label sector of the 600-cell. With an explicitly specified golden-weighted coherent coefficient state, their four native-pair/address joint registrations yield the exact CHSH value (4 phi+2)/3 = 2.8240453183, approximately 99.845% of the quantum bound. Unlike preprint 021's conditional native-axis calculation, this witness does not assume a singlet correlation formula. The joint weights follow directly from coherent pair projections and the squared coefficient norm. Both marginal independence and normalization are verified exactly. Coherent state preparation, physical probabilities, spacelike separation and the chronological implementation of these observations remain additional obligations.

## 1. Observation channels

Fix a reference q in the address sector W of preprint 024. Its ordered independent labels are

$$
(q,-q,Oq,-Oq).
$$

They correspond to (d,e)=(0,0),(0,1),(1,0),(1,1). Let X_d flip d by native orthogonal exchange O and X_e flip e by native antipodal advance T¹⁵. The diagonal Z_d,Z_e compare their respective binary address polarities. The X and Z operations here are on independent coefficient labels, not on the original four quaternion coordinates.

The local setting choices are A_0=Z_d, A_1=X_d, B_0=Z_e, B_1=X_e. All cross-channel pairs commute; neither channel's own two choices commute.

## 2. Native golden state and joint response

Set

$$
\tau=\phi^{-2}=2-\phi,\qquad
s=(1,\tau,\tau,-1)^T,\qquad N=s^T s=2(1+\tau^2).
$$

The signs and weights are exact golden coefficients. The state is a declared coherent superposition of four independent labels, not a single quaternion or a state whose physical preparation has already been demonstrated. We choose tau to use an existing golden scalar close to the real optimal weight; no claim is made that the source naturally selects this state.

For a setting pair x,y and outcome signs alpha,beta define

$$
P_{\alpha\beta}^{xy}=\tfrac14(I+\alpha A_x)(I+\beta B_y),
\qquad p_{\alpha\beta}^{xy}=\frac{\|P_{\alpha\beta}^{xy}s\|^2}{N}.
$$

The weights are normalized and nonnegative because the projectors form an orthogonal resolution. Crucially, no singlet dot-product correlation is assumed. The squared response is the specified coefficient-space observation rule, not a derived physical frequency law. All calculations use unnormalized golden vectors followed by a ratio of squared norms, rather than importing an arbitrary normalized amplitude as a new carrier vertex.

**Theorem 1 (marginal independence).** The first marginal is ||(I+alpha A_x)s||²/(4N), independent of y; the second is ||(I+beta B_y)s||²/(4N), independent of x.

Proof: sum the two orthogonal outcome projectors over the other sign and use P²=P. The result uses cross-channel commutation and the additive norm-squared response. This is an algebraic no-signalling identity within the declared observation model, not a demonstration of physical locality. QED.

The same argument gives the correlation E_xy=s^T A_x B_y s/N.

## 3. Exact CHSH theorem

Direct application of the native-pair flips and address signs yields

$$
E_{00}=\frac{1-\tau^2}{1+\tau^2},\quad
E_{01}=E_{10}=\frac{2\tau}{1+\tau^2},\quad
E_{11}=-\frac{1-\tau^2}{1+\tau^2}.
$$

**Theorem 2.** For the specified state and setting pairs,

$$
S=E_{00}+E_{01}+E_{10}-E_{11}
=\frac{2(1-\tau^2+2\tau)}{1+\tau^2}
=\boxed{\frac{4\phi+2}{3}}.
$$

Proof: tau²-3tau+1=0, so the denominator is 3tau and the inner numerator is 2-tau. Since 1/tau=phi²=phi+1, simplification gives the stated expression. Its value is 2.824045318333193, strictly above 2 and strictly below 2 sqrt(2): S=2sqrt(5)/? Use 4phi+2=4+2sqrt(5); square gives 36+16sqrt(5), which is less than 72 because sqrt(5)<9/4. QED.

For comparison, maximizing 2(1-r²+2r)/(1+r²) over real r gives r=sqrt(2)-1 and S=2sqrt(2), by differentiation or the eigenvalues of the corresponding 2×2 real symmetric form. The selected native golden weight achieves about 99.845% of that ceiling with no fitted continuous angle. This is not a global optimization over all possible golden-weighted states, nor a claim of novel general CHSH algebra.

The state is nonseparable in the declared d/e factorization: its coefficient matrix [[1,tau],[tau,-1]] has determinant -(1+tau²), and after normalization its concurrence is exactly one. The choice of golden weight fixes its orientation relative to the two fixed local observation bases.

## 4. What was removed, what remains

The earlier native-axis witness of preprint 021 assumes the usual singlet correlation E(a,b)=-a·b. The present witness instead obtains all four correlations from a shared coefficient state and four explicit joint projections. It also replaces the earlier four-coordinate tensor encoding with the native orthogonal-exchange/phase-parity label factorization of preprint 024. These are material changes in model specification, not evidence that the earlier common-rotation obstruction has been disproved.

Still required for a physical account: demonstrate a native preparation mechanism for s (or another specified state), the coherent pair registration operation for X, causal availability of both independently selected observations, and empirical identification of the weights with detector outcomes. The standard CHSH bound of two applies to local hidden-variable models under their usual assumptions; the finite algebra alone does not establish that those physical assumptions are realized. Classical evaluation of this formula is not quantum hardware, physical Bell nonlocality or quantum computational advantage.

## 5. Reproduction

Run node Quantum_Verification/verify_024_025.js. Exact integer-golden arithmetic checks the geometry, independent actions, cross-channel commutation, all four joint weight normalizations, sixteen marginal equalities, and the CHSH identity after clearing denominators. The fresh local JavaScript execution returned:

- 120 vertices and 120 unique addresses;
- 480 independent digit-action checks;
- 16 cross-channel basis-vector commutation checks;
- 16 marginal checks;
- norm N = 12-6phi;
- CHSH numerator = 4phi;
- exact identity 3 numerator = (2+4phi)N.

Only the decimal display evaluates sqrt(5). No random sampling, external axes or singlet correlation formula enter the certificate.

Related papers: [021 — composite-state geometry](021_Composite_State_Geometry_and_Native_Axis_CHSH.md), [023 — common-rotation obstruction](023_Native_Joint_Registration_and_Measurement_Setting_Obstruction.md), [024 — native phase subsystems](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md).
