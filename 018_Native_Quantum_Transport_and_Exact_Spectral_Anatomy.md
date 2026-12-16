# Native quantum transport and the exact spectral anatomy of the IAM carrier

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 018 · Version 1.0 · 16 December 2026

**Status:** Exact finite-geometric results, with conditional quantum correspondence. AI-assisted preparation from the author's research records; not peer reviewed.

## Abstract

The 600-cell carrier admits a signed thirty-tick evolution which is orthogonal on the native quaternion fiber and a permutation on the 120 independent carrier labels. These are different representations of one geometric action. We establish its four free thirty-cycles, the exact even/odd spectral multiplicities, the native and golden-conjugate rotation planes, the polynomial annihilators for linear and quadratic observations, and a spectral obstruction to reconstructing all signed label information from the paired geometric frame. The result supplies a finite Hilbert-space realization with reversible dynamics, and explains why a quadratic observation may recur before the underlying signed carrier. No physical probability law, physical Hamiltonian or universal quantum-computing capability is inferred.

## 1. Carrier and clock

Write phi=(1+sqrt(5))/2, psi=1-phi. The 120 elements Q of the binary icosahedral group 2I are the unit quaternions formed by the eight signed axes, sixteen half-unit sign vectors and ninety-six independently signed even permutations of (0,1,phi,phi-1)/2. The native golden arithmetic uses phi²=phi+1. Hamilton multiplication is used.

Fix

$$
g=(-\phi,0,1,\phi-1)/2,\qquad h=(1,1,1,1)/2,
\qquad T(q)=gqh.
$$

These are carrier vertices of exact orders five and six. Indeed their real parts are cos(4π/5) and cos(π/3); quaternion powers give g⁵=1 and h³=-1, h⁶=1. Left and right multiplication commute. Unit multiplication preserves the Euclidean quaternion norm.

Consequently T¹⁵=-I and T³⁰=I on the quaternion fiber. The sign is a carried distinction, not a change in scalar norm.

**Theorem 1 (free clock).** Every orbit of T on Q has length thirty, so the carrier consists of exactly four thirty-cycles for this fixed clock.

**Proof.** If T^k(q)=q, then g^k=q h^{-k} q^{-1}. The common element has order dividing both five and six, hence is the identity. Therefore 5|k and 6|k. Conversely 30|k suffices. There are 120/30=4 orbits. This proof does not claim that four alternative clock choices are the same as these four orbits.

## 2. Three distinct representations

The quaternion fiber is V=R⁴ with its invariant symmetric metric. The independent-label space is L=R^Q, of dimension 120, with basis e_q and Euclidean coefficient metric. Let U e_q=e_{T(q)}. The synthesis map F:L→V is F e_q=q. It obeys FU=TF.

Complexification of L gives a finite complete inner-product space and a unitary U. This is an explicit mathematical state-space realization, not a deduction that physical states must be arbitrary complex coefficient vectors. In particular the Gram matrix FᵀF is rank four, not a positive-definite metric on all 120 independent labels. These two spaces must not be identified.

As in preprints 001 and 002, append the coordinatewise golden-conjugate frame to obtain M, with row (q, sigma(q)). The synthesis Mᵀ maps to V⊕V^sigma; MᵀM=30 I₈. Thus E=MMᵀ/30 is an orthogonal rank-eight projection. Under the label permutation the image and kernel of E are invariant, since

$$
M^\mathsf T U=(T\oplus T^\sigma)M^\mathsf T.
$$

Here T^sigma is the same clock with conjugated golden coefficients; it too is orthogonal. Therefore EU=UE. All constructions up to this point are over the native real golden field; complex roots below merely resolve the real rotation planes.

## 3. Exact clock spectrum

Let zeta be a primitive thirtieth root of unity. Each thirty-cycle supplies every character once. Equivalently, on the complexified label space

$$
P_j=\frac1{30}\sum_{k=0}^{29}\zeta^{-jk}U^k,
\quad j=0,\ldots,29.
$$

Summing finite geometric series proves P_j P_l=delta_{jl} P_j, sum P_j=I and U P_j=zeta^j P_j. Since the four cycles are independent, rank P_j=4 for each j.

The antipodal permutation is S=U¹⁵. It has eigenvalue (-1)^j on P_j. The even and odd spaces both have dimension sixty. The projective endpoint read e_q→f_[q] annihilates the whole odd space and is injective on the even space.

For the native fiber, left and right multiplication can be reduced by independent unit-quaternion changes of coordinates to axes along a common imaginary unit. Its two real rotation planes have angles alpha+beta and alpha-beta with alpha=4π/5 and beta=π/3. For example the plane span(1,i) receives the sum, and span(j,k) the difference, since j i=-i j. The native bins are ±7 and ±13 modulo thirty.

Golden conjugation changes the real part of g to -psi/2=cos(2π/5), and leaves the real part of h unchanged. Its bins are ±1 and ±11. All eight bins are distinct and odd. This resolves the paired frame without choosing an external physical oscillator.

| Sector | Complex dimension | Fourier bins |
|---|---:|---|
| Independent labels | 120 | all 30, multiplicity 4 |
| Antipodal even | 60 | even bins, multiplicity 4 |
| Antipodal odd | 60 | odd bins, multiplicity 4 |
| Native frame | 4 | ±7, ±13 |
| Golden-conjugate frame | 4 | ±1, ±11 |
| Paired frame E | 8 | union of the preceding two |
| Odd sector invisible to E | 52 | multiplicity 3 at the eight selected bins; 4 at the other seven odd bins |

**Theorem 2 (persistent spectral blindness).** The paired frame cannot distinguish a 112-dimensional subspace of label differences, including 52 dimensions of signed odd information, even if all thirty ticks of the same clock are observed.

**Proof.** Rank E=8, EU=UE, so the common kernel of E U^k for all ticks is exactly ker E (the k=0 read is included). The eight nonzero frame characters are odd. Subtract their multiplicities from the regular spectrum. The even sector is wholly in ker E. QED.

This is stronger than merely counting one-time measurements. A new observation that is not confined to the same invariant sector is needed to expose these hidden differences; waiting longer under this fixed clock cannot do it.

## 4. Linear and quadratic comparative strings

Use the shift operator D, so D a_n=a_(n+1). The native rotation planes give the characteristic and minimal polynomial

$$
p_1(x)=x^4+\phi x^3+\phi x^2+\phi x+1.
$$

To verify, multiply the factors x²-2cos(alpha+beta)x+1 and x²-2cos(alpha-beta)x+1. Their middle coefficient is 2+4(cos²alpha-sin²beta)=phi; the adjacent coefficients are -4cos(alpha)cos(beta)=phi. The four distinct roots establish minimality. Every linear native observation along T satisfies p_1(D)a=0. The conjugate sector satisfies the polynomial with psi substituted.

A quadratic observation has the form f_n=B(T^n q,T^n q) for a fixed real symmetric bilinear form B. The symmetric-square eigencharacters are sums of the native characters ±7, ±13. The distinct bins are 0, ±4, ±6, ±10, ±14, with bin zero repeated twice in the ten-dimensional representation. This gives the exact minimal polynomial

$$
p_2(x)=(x^3-1)(x^6+\phi x^3+1)
=x^9+(\phi-1)x^6+(1-\phi)x^3-1.
$$

Indeed the first factor selects 0, ±10, and cubing the other six eigenvalues gives the two roots with sum -phi and product one. All nine roots are distinct. Thus p_2(D)f=0 on every quadratic read. For the comparative string b=(D³-I)f, cancellation is not assumed: apply the remaining polynomial directly to obtain

$$
b_{n+6}=-\phi b_{n+3}-b_n.
$$

This is a native second-order recurrence within each of the three tick phases. Both recurrences reverse because their polynomials are reciprocal up to sign and their constant coefficients are units. All signed linear observations reverse at fifteen ticks, whereas every quadratic observation returns by fifteen ticks (possibly earlier). Nonlinear readouts of quadratic quantities do not automatically satisfy the same polynomial.

## 5. Quantum correspondence and physical boundary

The construction establishes a reversible finite-dimensional unitary realization, signed coherence sectors, exact spectral selection, and quadratic invariants without a fitted frequency or scale. These are useful components of the IAM quantum structure. It does not establish that a particular physical particle occupies L, that a detector implements E, or that probabilities follow from the choice of the complexification. A physical energy law needs a time and energy calibration as well as a choice of generator; the logarithm of a finite unitary is not unique. A finite periodic permutation alone is not evidence of quantum computational advantage.

The spectral projectors above are ordinary finite Fourier projectors. The IAM-specific content is the actual clock, its golden pair of frame spectra, its native comparative recurrences and the exact hidden-sector census. No novelty is claimed for general cyclic representation theory.

## 6. Reproduction and provenance

The author's 8 December 2026 research note "IAM: exact geometric transport, curvature and signed quantum-style readouts" records an exact doubled-golden-coordinate audit: 480 linear recurrence entries, 1,200 quadratic entries, 1,680 reverse recurrence entries and 1,200 third-tick comparative entries passed. These are prior recorded software results, not newly executed physical experiments. The additional spectral census and persistent-blindness theorem above follow from Theorems 1–2 and finite Fourier sums, without requiring that audit.

A minimal independent check: enumerate the three coordinate families; build g,h and T with Hamilton multiplication using integer golden pairs; walk from each unused vertex until it returns; require four cycles of length thirty; evaluate p_1(T) on the four coordinate basis vectors and p_2(Sym²T) on the ten symmetric-coordinate basis vectors. Use exact rational golden pairs when halving is necessary. Verify U¹⁵ maps each label to its antipode. The analytic proofs supply expected outputs even without the historical code.

Public cross-references: [001 — observation collapse](001_Wave_Particle_Duality_and_Observational_Collapse.md), [002 — quadratic overlap](002_Native_Quadratic_Overlap_and_Born_Rule_Correspondence.md), [004 — temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md).

## Conclusion

A thirty-tick signed state is not equivalent to its fifteen-tick quadratic registration. The two paired golden frames select eight exact signed characters from the full carrier; the remaining signed information is not eliminated by evolution, but hidden from this observation. This is an exact mathematical distinction between carrier, transport and observation on which subsequent quantum-interface work can build.
