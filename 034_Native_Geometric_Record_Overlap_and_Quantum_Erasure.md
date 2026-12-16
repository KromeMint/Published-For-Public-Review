# Native geometric record overlap, exact visibility spectra and signed quantum erasure

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 034 · Version 1.0 · 16 December 2026

**Status:** Exact finite geometry and conditional coherent-record observation model. AI-assisted preparation; not peer reviewed.

## Abstract

Preprint 001 derived signed endpoint interference and its dependence on a general record overlap. We now replace the unspecified record vectors with actual unit-icosian geometry and its paired golden-conjugate read. The complete 14,400 ordered record pairs have nine signed native overlaps and seven signed paired overlaps. These give five and four distinct visibility magnitudes respectively. A record's even and odd signed comparatives form orthogonal erasure channels, with exact conditional recovery of the full interference contrast, including the limiting cases of orthogonal and antipodal markers. The construction uses independent path labels and a specified quadratic read, and does not imply physical decoherence or autonomous outcome selection.

## 1. Geometry and explicit observation model

Use the 120 unit vertices Q=2I of the 600-cell, the physical real embedding of Z[phi], and coordinatewise golden conjugation sigma(phi)=1-phi. The marker space is either the quaternion real inner-product space or the paired native/conjugate space. In the former case choose unit markers u=q and v=r. In the latter choose u=(q,sigma(q))/sqrt(2), v=(r,sigma(r))/sqrt(2). Their inner products are respectively

$$
\gamma=q\cdot r,\qquad
\gamma_{\rm pair}=\frac{q\cdot r+\sigma(q\cdot r)}2.
$$

The paired metric is a separate declared observation, not an identification of the two sectors as independent physical systems. One may use the unscaled paired vectors and retain their common norm two instead of storing sqrt(2).

Use two independent path labels |0>, |1>. For relative signed endpoint epsilon=±1 define the normalized joint ray represented by |0>u+epsilon|1>v. The branches have equal input weights; the total squared norm before normalization is two. This is a coherent tensor-product record model. No rule of physical path propagation or Born frequency has been derived.

Read the path in its even/odd comparative channels |+>, |->. Direct quadratic calculation yields

$$
p_\pm=\frac{1\pm\epsilon\gamma}{2}.
$$

This is the normalized path instrument, distinct from the unnormalized rank-eight endpoint response of preprint 001, which had the scale 1/15. For that endpoint response the replacement of an arbitrary record overlap by the native value gives I=(2+2 epsilon gamma)/15. The formula with gamma_pair holds for the paired record choice.

For a continuously variable relative phase in the complexification, epsilon is replaced in the cross term by cos(theta). Such a continuous choice is an additional setting; the two signed endpoint values alone attain both extremes. Visibility V=(p_max-p_min)/(p_max+p_min)=|gamma| for either formulation.

## 2. Complete signed visibility census

**Theorem 1.** The following is the full distribution of native and paired record overlaps on ordered Q×Q.

| Native overlap | Ordered pairs at each indicated sign |
|---|---:|
| ±1 | 120 each |
| ±phi/2 | 1440 each |
| ±1/2 | 2400 each |
| ±(phi-1)/2 | 1440 each |
| 0 | 3600 |

The paired distribution is:

| Paired overlap | Ordered pairs at each indicated sign |
|---|---:|
| ±1 | 120 each |
| ±1/2 | 2400 each |
| ±1/4 | 2880 each |
| 0 | 3600 |

Proof. For each fixed q, the bijection r→qbar r reduces the native dot product to the real part of a unit icosian. The coordinate-axis family has scalar ±1 once each and zero six times. The sixteen half-unit vertices contribute scalar ±1/2 eight times each. Among the ninety-six remaining vertices, each of the four magnitudes occupies the real coordinate twenty-four times; the nonzero ones split equally by sign. Thus the per-q counts are 1,12,20,12 per indicated nonzero sign and 30 at zero. Multiply by 120. For the paired census take the golden trace divided by two, identifying phi/2 and -(phi-1)/2 at +1/4, with their negatives at -1/4. Rational entries are fixed. QED.

Accordingly the native visibility alphabet is {0,(phi-1)/2,1/2,phi/2,1}, whereas the paired visibility alphabet is {0,1/4,1/2,1}. Golden conjugation averaging erases the distinction between the two nonrational magnitudes but retains a signed trace. In particular it is not simply a uniform reduction of every possible overlap: it combines two different signed native classes.

## 3. Distinguishability versus interference

For two equiprobable pure markers, define optimal distinguishability D as twice the best binary discrimination success probability minus one, in the declared quadratic measurement model. Then

$$
D^2=1-\gamma^2,\qquad V^2+D^2=1.
$$

Proof. The difference of the rank-one density matrices uu^T-vv^T has support on their at-most-two-dimensional span, trace zero and squared trace 2(1-gamma²). Thus its nonzero eigenvalues are ±sqrt(1-gamma²) when |gamma|<1. The positive spectral projector maximizes the difference of positive-outcome probabilities; this follows by expanding any effect 0≤E≤I in that eigenbasis. The resulting optimal success probability is (1+D)/2. At |gamma|=1 the difference is zero. QED.

This is the usual two-pure-record complementarity relation in a specified measurement model, not a new general quantum law. The IAM-specific prediction within that model is the finite golden census. In particular antipodal records have identical projective rays, D=0, but reverse the sign of the coherent cross term. Signed phase must not be confused with which-path distinguishability.

## 4. Native signed erasure comparatives

For |gamma|<1 the two nonzero marker vectors

$$
m_+=u+v,\qquad m_-=u-v
$$

are orthogonal, with squared norms 2(1+gamma), 2(1-gamma). This uses the same signed sum/difference comparison as preprints 026 and 033. Orthogonality follows from the equal marker norms. The marker state is supported in their span, so projecting onto these two lines is a complete measurement on that support.

**Theorem 2 (conditional erasure).** The marker outcomes + and - have probabilities (1+gamma)/2 and (1-gamma)/2. Conditional on those outcomes, the path states are respectively the rays of |0>+epsilon|1> and |0>-epsilon|1>. Each nonzero conditioned ensemble has full visibility. The unconditioned path response remains p±=(1±epsilon gamma)/2.

Proof. The overlap of u with the unit vector along m_+ equals that of v and has squared magnitude (1+gamma)/2. Along m_- the two overlaps are opposite, with squared magnitude (1-gamma)/2. Substitution into the joint vector gives the asserted path rays and weights. Orthogonality of the outcomes gives the unconditioned sum. At gamma=±1 one comparative vanishes; only the nonzero marker line occurs, and the path already has full contrast. No divide-by-zero branch is required. QED.

The marker projection can be represented by the homogeneous numerator m m^T with denominator m^T m, and its conditional path vector by inner products with m; materialized square roots are unnecessary. The procedure is postselection, not a change in an earlier recorded result or a means to signal between independent physical observers. If the marker outcome is unobserved, the original visibility is recovered.

## 5. Fresh verification

The [exact integer-golden checker](Quantum_Verification/verify_034_035.js) independently generates the three coordinate families of Q and exhausts all 14,400 ordered marker pairs. It reproduces both overlap distributions, verifies orthogonality of the marker sum/difference for every pair and the squared norm identities for both signed path cases (28,800 signed checks). Coordinates are doubled and dot products therefore have denominator four; paired traces have denominator eight. The fresh execution on 16 December 2026 passed these checks without floating-point geometry.

The broader physical obligations remain coherent marking, actual marker comparison availability, causal outcome selection, and identifying squared norms with experimentally observed frequencies. No physical detector or quantum eraser has been implemented in this publication.

Related: [001 — signed endpoint interference](001_Wave_Particle_Duality_and_Observational_Collapse.md), [026 — signed fold Hadamard](026_Native_Hadamard_from_Signed_Fold_Comparatives.md), [033 — projective measurement](033_Native_Projective_Measurement_and_Signed_Joint_Branches.md), [035 — record reuse and recovery](035_Native_Record_Reuse_Revival_and_Information_Recovery.md).
