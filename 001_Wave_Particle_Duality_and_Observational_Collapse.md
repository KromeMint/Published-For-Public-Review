# Wave–particle duality and observational collapse in the Icosian Arithmetic Machine

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public research preprint 001 • Version 1.0 • 15 December 2026

**Status:** Exact finite-geometric theorems and a conditional physical interpretation; submitted for open mathematical and scientific review. AI-assisted synthesis and verification of the author's research records. No peer review or experimental validation is claimed.

## Abstract

We distinguish three structures on the 120-vertex 600-cell: localized projective registration, signed collective geometric evolution, and the observation used to compare them. The projective endpoint identifies opposite unit icosians, whereas an ordered collective observation preserves their sign. An exact rank-eight projector constructed from the native and golden-conjugate coordinate frames gives equal-weight coherent responses of 4/15 or 0 for two histories arriving at the same projective endpoint with equal or opposite signed endpoints; separately tagged histories give 2/15 in either case. Native order-30 transport also supplies signed periodic comparative waveforms whose quadratic readouts are insensitive to the half-period sign reversal. A separate selective-registration construction exhibits an underlying nonzero ring state with zero collective axis read and an independently selectable local temporal read. These results prove that interference-like cancellation and selective localization can be properties of observations without requiring the underlying mathematical state to cease to exist. Identification of these observations with physical detectors, probabilities and unique quantum outcomes is a further hypothesis, not a consequence of the finite geometry alone.

## 1. Motivation and scope

The author's observation hypothesis distinguishes the source, the carried relationship, and its registration by an observer. In this formulation, "collapse" has a precise operational meaning: a read may lose distinctions preserved by transport. The particle and wave descriptions may therefore represent different aspects of the same carried geometry, rather than requiring two independently specified objects.

The mathematical results below do not assume a physical wavefunction collapse postulate, an external oscillator, a fitted fine-structure constant, or a physical measurement probability. The word particle denotes localized registration, and wave denotes a signed collective comparative in the model, unless discussing established physics. The mathematical results are not claimed to be a new proof of the standard quantum measurement postulate.

## 2. Native carrier and scalar-preserving fold

Let \(\varphi=(1+\sqrt5)/2\), \(\psi=1-\varphi\), with \(\varphi^2=\varphi+1\), \(\varphi^{-1}=\varphi-1\). Work in the golden ring \(\mathbb Z[\varphi]\) and its field of fractions \(\mathbb Q(\varphi)\). Golden conjugation \(\sigma\) sends \(\varphi\) to \(\psi\) and fixes rational coefficients.

The carrier \(Q=2I\) consists of 120 norm-one Hamilton quaternions, represented in real coordinates as:

- 8 signed coordinate axes;
- 16 vertices \((\pm1,\pm1,\pm1,\pm1)/2\);
- 96 even permutations of \((0,\pm1,\pm\varphi,\pm(\varphi-1))/2\), with independent signs.

The dot product is \(q\cdot r=\operatorname{Re}(\bar q r)\). Nearest edges satisfy \(q\cdot r=\varphi/2\); their length is \(1/\varphi\) because \(2-\varphi=\varphi^{-2}\). A directed unit edge is \(u=\varphi(r-q)\); at scale \(s>0\) its displacement is \((s/\varphi)u\). Antipodal displacement has length \(2s\).

The historical preserving-fold ledger uses a common unit direction \(P_n\) for opposite-polarity arms:

\[
C_+(s,n)=s\varphi P_n,\qquad
B_-(s\varphi^2,n)=-s\varphi P_n.
\]

Their squared magnitudes are equal, although the squared scale-center ratio is \(\varphi^4\). The prograde sewing chart is \((x',y')=(\varphi^2 y,\varphi(x+y))\), of determinant \(-\varphi^3\), a unit of the golden ring. Thus neither a scalar-band change nor an unsigned closure entails the destruction of a signed state. This chart alone does not establish chronological eligibility for arbitrary seam words.

## 3. Observation-collapse theorem (finite state)

Let \(x\) be a complete carried state, \(T\) an invertible native transport on a state space, and \(O\) a linear observation. Define \(y(t)=O T^t x\).

**Theorem 1 (observational equivalence).** At a fixed tick, \(O x=O x'\) if and only if \(x-x'\in\ker O\). A nonzero state can give a zero observation; if \(\ker O\) is invariant under \(T\), it remains invisible to that observation at every tick. Invertibility of \(T\) ensures that a nonzero initial state never becomes the zero carried state.

**Proof.** By linearity, \(O x-O x'=O(x-x')\). Kernel invariance gives \(OT^t v=0\) for \(v\in\ker O\) and all nonnegative integer \(t\); invertibility gives \(T^t v\ne0\) for \(v\ne0\). For a changing or incomplete observation sequence the indistinguishable differences are instead in the intersection of the transported kernels. QED.

The conclusion is about observability, not an assertion that all physical measurements leave their source unchanged.

## 4. Localized endpoint versus collective signed state

Let \(e_q\) denote the independent standard coordinate vector labelled by \(q\) in \(\mathbb R^{120}\). Define the projective registration map by \(R e_q=f_{[q]}\), where \([q]=\{q,-q\}\) labels one of 60 antipodal rays. Then \(R e_q=R e_{-q}\). In particular, \(e_q-e_{-q}\in\ker R\), even though this difference is nonzero. The two signed endpoints must not be identified in the underlying state space.

Define the 120-by-8 matrix \(M\) whose row at \(q\) is \((q,\sigma(q))\). Both components have unit norm, with conjugation applied coordinatewise. They are paired views of the same group element, not 14,400 independent pairs.

**Theorem 2 (native paired geometric projector).** \(M^T M=30 I_8\), hence
\[
E=MM^T/30,\qquad E^2=E=E^T,\quad \operatorname{rank}E=8.
\]
The kernel is explicitly
\[
E_{qr}=(q\cdot r+\sigma(q)\cdot\sigma(r))/30.
\]
Furthermore \(E e_{-q}=-E e_q\) and \(\|E e_q\|^2=1/15\).

**Proof.** Independent sign symmetries cancel all cross-coordinate products. In each native four-coordinate frame, a diagonal sum is \(2+4+6(1+\varphi^2+(\varphi-1)^2)=30\). The conjugate sum is identical by golden conjugation. For the cross-frame block, each diagonal sum is \(2+4+6(1+\varphi\psi+(\varphi-1)(\psi-1))=0\); off-diagonal terms cancel by signs. Therefore \(M^T M=30I_8\). Multiplication proves idempotence, symmetry and rank. Since row \(M_{-q}=-M_q\), antipodal columns have opposite signs. The squared column norm equals \(E_{qq}\) by idempotence, which is \((1+1)/30=1/15\). QED.

This construction is a positive-definite Euclidean projection on the coefficient space. The projected geometric columns are not 120 independent orthogonal states. The rank-four single-frame projector and rank-eight paired projector are different objects.

### 4.1 Ordered six-station derivation of the same projector

This paired projection also has a native ordered-core expression. There are ten cyclic order-six subgroups of \(2I\), and 200 distinct six-vertex left cosets \(qH\). In each ordered coset \(q h^j\), \(j=0,\ldots,5\), let \(L_{jk}=w_{(j-k)\bmod6}\), where \(w=(2,1,-1,-2,-1,1)\). Then \(L/6\) is the real Fourier projector on the two first harmonics: its entries are \(2\cos(2\pi(j-k)/6)/6\). Both native and conjugate coordinates lie in this harmonic because the generator and its conjugate have real part \(1/2\).

Let \(B_+\) be the unsigned vertex-coset incidence matrix, \(B_-\) the alternating signed incidence, and \(S\) the antipodal permutation. Summing the embedded ordered \(L\) over all cosets gives
\[
K=30(I-S)-B_-B_-^T.
\]
Indeed a vertex is in ten cosets, and any two distinct non-antipodal vertices share at most one such coset; evaluating \(w\) at their relative cyclic position yields the stated entries. Antipodal vertices share ten cosets. The prior exact audit obtained eigenvalues \(0,30,40,60\) of multiplicities \(60,16,36,8\), respectively, using integer matrix identities and traces. The polynomial projector
\[
E=K(K-30I)(K-40I)/36000
\]
selects the 60-eigenspace. Since each local \(L\) acts as 6 on the paired coordinates and there are ten cores through each vertex, \(KM=60M\). The eight independent columns exhaust this eigenspace; hence this is the same \(E\) as Theorem 2. The unordered and alternating collective reads both annihilate it: \(B_+^T M=B_-^T M=0\), since the two order-three triangles each sum to zero, with or without golden conjugation. Ordered registration recovers a sector hidden from these aggregate observations.

## 5. Theorem of signed endpoint interference

Let two distinct histories reach \(q\) and \(\epsilon q\), \(\epsilon\in\{+1,-1\}\). Local projective registration reports the same ray. Assume equal unit input weights, coherent addition of the projected vectors, and a squared-norm response.

**Theorem 3.** The response with common registration is
\[
I_{\rm common}(\epsilon)=\|E e_q+E e_{\epsilon q}\|^2
=\frac{(1+\epsilon)^2}{15}.
\]
If the paths are retained in two orthogonal record channels, the response is
\[
I_{\rm tagged}(\epsilon)=\|E e_q\|^2+\|E e_{\epsilon q}\|^2=2/15.
\]

**Proof.** Apply Theorem 2 and the orthogonal direct-sum norm. The interference term is \(2\epsilon/15\), and its absence in the tagged case follows from zero inner product between record channels. QED.

| Relative signed endpoints | Common read | Orthogonally tagged read |
|---|---:|---:|
| Same | 4/15 | 2/15 |
| Opposite | 0 | 2/15 |

These are unnormalized squared responses for two unit input weights, not detection probabilities. Normalizing a two-route input by \(1/\sqrt2\) scales all these responses by one half and leaves the contrast unchanged.

A useful explicit example is given by two distinct order-six core generators \(h,k\). The paths \(hhh\) and \(kkk\) both terminate at \(-1\) because \(h^3=k^3=-1\); the prior audit also enumerated equal-length words arriving at opposite signed endpoints from distinct first cores. These positive operation words are not necessarily physically eligible chronological seams.

**Partial distinction (mathematical extension).** Let \(d_1,d_2\) be unit real or complex record vectors, and set \(\gamma=\langle d_1,d_2\rangle\). In the tensor product with the complexification of the projected space, an equal-weight sum of the two endpoint vectors tagged by \(d_1,d_2\) has squared norm \((2+2\epsilon\operatorname{Re}\gamma)/15\). This follows by direct expansion of the norm. Orthogonal records give the tagged limit; identical records give the common limit. This extension is ordinary inner-product algebra and is not claimed as a novel general complementarity law. Its IAM-specific content is the exact geometric projector, endpoint sign and response scale.

## 6. Native temporal wave

Choose \(g,h\in2I\) of exact orders five and six, respectively, and define \(T(q)=gqh\). Left and right multiplication commute and are orthogonal on the real quaternion space. Since \(g^{15}=1\), \(h^{15}=-1\), we have
\[
T^{15}=-I,\qquad T^{30}=I.
\]
Thus every linear signed comparative of a transported vector reverses sign at tick 15, while a quadratic magnitude repeats after 15 (or a divisor). This is an exact clock identity, not a fitted wave.

For the fixed relative orientation \(a\) (a projective fivefold rotation), let \(\delta_a(u)=a u a^{-1}-u\) and \(H=C_Q(a)\), the ten-element centralizer. Define
\[
W(t)=\frac1{10}\sum_{u\in H}\|\delta_a(T^t u)\|^2,
\quad
C(t)=\frac1{10}\sum_{u\in H}\delta_a(Tu)\cdot\delta_a(T^t u),
\]
\[
G(\ell)=\frac1{120}\sum_{u\in Q}\delta_a(u)\cdot\delta_a(T^\ell u).
\]
These use a fixed initial cohort, not a newly selected cohort at each tick.

**Theorem 4.** \(W(t+15)=W(t)\), \(C(t+15)=-C(t)\) and \(G(\ell+15)=-G(\ell)\). The full one-time aggregate over all \(Q\) of any function of \(T^t u\) is constant in \(t\), because \(T\) permutes \(Q\). This does not force the two-time correlation \(G\) to be constant.

**Proof.** \(\delta_a\) is real-linear and \(T^{15}=-I\). Substitute and apply bilinearity. Permutation invariance establishes the final statement. QED.

The signed linear frequencies follow from the two commuting quaternion rotation angles \(\theta_L\pm\theta_R\), where \(\theta_L=2\pi/5\) or \(4\pi/5\), and \(\theta_R=\pi/3\). In the 30-tick Fourier convention the possible positive bins are (1,11) or (7,13). Reversal at tick 15 follows also from these odd bins.

The December 13 audit reported all 11,520 orientation/clock configurations (24 orientations × 480 clocks): 1,920 had quadratic cohort minimum period 3; 9,600 had period 15; the signed \(C\) had minimum period 30 in all cases. Numerical Fourier inspection confirmed the analytic signed support. These are previously reported finite tests, not newly executed in this publication. Physical displacement gives an additional squared factor \((s/\varphi)^2\). No identification with optical wavelength or electromagnetic radiation is proved.

## 7. Selective localization with preserved collective state

There is a second, independent observation-collapse result using the shortest-path diamonds. Define graph adjacency by \(q\cdot r=\varphi/2\). The shortest antipodal diamond consists of the union of the six cyclic order-ten subgroup cosets \(qH_i\). Each contributes two five-edge paths to the opposite pole, with only the two poles shared across the six rings. The previously enumerated breadth-first layer counts are \(1,12,12,12,12,1\). Thus the diamond has 50 vertices, 60 forward edges and 12 shortest paths, not counting same-layer graph edges.

On the 60 projective axes there are 72 distinct decagon rings, each incident to five axes, six rings through each axis. Let \(X\) be their 60-by-72 zero-one incidence matrix, and \(D\) the 60-by-60 diamond membership matrix. Counting common rings gives \(XX^T=D+5I\). The exact enumeration reported the spectrum of \(D\) as \(-5,1,5,25\) with multiplicities \(16,25,18,1\). Hence \(X\) has rank 44 and nullity 28. (An earlier note inferred rank 60 incorrectly; the later exact audit corrected it.)

Put \(A=X^TX\). The nonzero eigenvalues are 6,10,30. Therefore
\[
P=(6I-A)(10I-A)(30I-A)/1800
\]
is the orthogonal projector onto \(\ker X\), by evaluation of the polynomial on each eigenspace. Its trace is 28. Transitivity of two-sided group actions on the cosets makes every diagonal entry equal, so \(P_{jj}=28/72=7/18\).

**Theorem 5 (selective ring registration).** For any selected ring \(j\) there exists a nonzero signed ring field \(r\) with \(Xr=0\), but \(r_j=1\).

**Proof.** Choose \(r=(18/7)Pe_j\). Then \(Xr=0\) and \(e_j^Tr=1\). The selected scalar read has rank one on the 28-dimensional kernel, leaving 27 invisible independent dimensions. QED.

This does not mean every other ring coordinate vanishes; a single nonzero ring coordinate cannot lie in \(\ker X\). Similarly an isolated nonzero axis cannot arise from ring weights alone: the left null projector has diagonal \(16/60=4/15\), so no coordinate basis vector belongs to the range of \(X\). A different observation, \(D\) acting on signed even vertex weights, can register exactly one diamond total via \(D^{-1} e_j\), since \(D\) is invertible. The two constructions must not be conflated.

**Theorem 6 (conditional temporal localization).** Native \(T(q)=gqh\) induces a ring permutation \(U\) because it sends \(qH_i\) to \((gqh)(h^{-1}H_i h)\). The corresponding axis permutation intertwines \(X\) and \(U\), so \(\ker X\) is invariant and \(P\) commutes with \(U\). Let \(J\) select distinct rings along the inverse temporal orbit of the observed ring. If \(B=J^TPJ\) is invertible, every real signed sample vector \(z\) on that orbit is realizable while all collective axis totals remain zero.

**Proof.** Set \(r=PJ B^{-1} z\). Then \(Xr=0\) and \(J^Tr=z\). Invariance gives \(XU^t r=0\) for every tick, whereas the selected temporal read follows \(z\). Choose a coordinate vector \(z=e_k\) for a single nonzero registered phase per orbit. QED.

The prior exact audit checked all 480 distinct orbit sets, covering 34,560 clock-ring histories. It reported full rank for every \(B\): 5,760 histories of period 3 and 28,800 of period 15. Residual invisible dimensions were respectively 25 and 13. This is a constructed existence result, not a demonstration of spontaneous selection by the fold. The pulse repeats on its original orbit, not a new clock schedule.

## 8. Interpretation and physical test obligations

The three mathematical readouts are not interchangeable: projective endpoint \(R\), coherent signed projector \(E\), and tagged direct-sum read. A localized ray label does not establish a detector click, and a lost comparative does not establish a physical state reduction. The ring construction provides an additional explicit example of selective visibility, not a dynamical derivation of the two-path model.

The standard quantum literature already contains which-way interference/visibility tradeoffs and decoherence (references below). The inner-product cancellation is not novel in isolation. The distinctive research question here is whether the specified finite icosian geometry, native order-30 phase transport, signed lift and ordered-core comparisons supply a physically realized mechanism of registration.

For physical validation, the model must independently specify:

1. Preparation, transport and detector interaction in native variables, including actual chronological eligibility of seam histories.
2. Which operational procedure realizes the coherent read, which realizes distinguishable records, and how degrees of partial distinction are controlled.
3. A normalized outcome law including all detector outcomes, not only a selected squared response. The single-frame invariant metric yields squared overlaps for geometric projections but finite-context normalization alone does not uniquely imply Born probabilities: a prior exact audit of 60 rays and 75 orthogonal tetrads gives incidence rank 42, permitting strictly positive nonquadratic frame functions.
4. A physical mapping from native clock ticks and scale to experimentally measured time, phase and spatial coordinates; predictions should include uncertainty and conditions under which the model differs from established quantum mechanics.
5. A treatment of individual outcomes, entanglement, contextuality and no-signalling consistent with experimental constraints.

Until these are satisfied, the result is a finite mathematical model of interference-like readout and observational concealment. It neither proves objective physical collapse nor excludes it. The observer need not be a conscious human for the mathematical model; it is the specified readout operation.

## 9. Standalone exact verification

The following Python 3 program (standard library only) regenerates the 120 doubled golden-coordinate vertices and the paired projector using integer arithmetic. If \(q=(a_i+b_i\varphi)/2\), the sum of the two conjugate dot products is the rational trace of the golden-pair numerator divided by four. Thus \(E=N/120\), where \(N\) is the integer matrix computed below. This validates Theorems 2 and 3 without private source access. It does not rerun the historical orbit and incidence enumerations in sections 6–7.

~~~python
from itertools import permutations, product

def even(p):
    return sum(p[i] > p[j] for i in range(4)
               for j in range(i+1, 4)) % 2 == 0

V = []
for i in range(4):
    for s in (-1, 1):
        V.append(tuple((2*s if j == i else 0, 0)
                       for j in range(4)))
for signs in product((-1, 1), repeat=4):
    V.append(tuple((s, 0) for s in signs))
for p in permutations(range(4)):
    if even(p):
        for a, b, c in product((-1, 1), repeat=3):
            v = ((0, 0), (a, 0), (0, b), (-c, c))
            V.append(tuple(v[i] for i in p))
assert len(V) == len(set(V)) == 120

def dot_trace(q, r):
    # Trace of sum of doubled golden-coordinate products.
    A = B = 0
    for (a,b), (c,d) in zip(q,r):
        A += a*c + b*d
        B += a*d + b*c + b*d
    return 2*A + B

N = [[dot_trace(q,r) for r in V] for q in V]
index = {q:i for i,q in enumerate(V)}
for i, q in enumerate(V):
    j = index[tuple((-a,-b) for a,b in q)]
    assert N[i][i] == 8
    assert all(N[j][k] == -N[i][k] for k in range(120))
    for k in range(120):
        assert N[i][k] == N[k][i]
        assert sum(N[i][l]*N[l][k] for l in range(120)) == 120*N[i][k]
    for sign in (-1,1):
        j = i if sign == 1 else index[tuple((-a,-b) for a,b in q)]
        # Responses multiplied by 120^2.
        common = sum((N[k][i]+N[k][j])**2 for k in range(120))
        tagged = sum(N[k][i]**2+N[k][j]**2 for k in range(120))
        assert common == 120*8*(1+sign)**2
        assert tagged == 120*16
assert sum(N[i][i] for i in range(120)) == 960
print("PASS: 120 vertices; exact rank-8 projector; antipodal sign; 4/15, 0, 2/15")
~~~

**Fresh verification at publication:** an independent JavaScript integer implementation enumerated all 120 unique vertices, checked all 14,400 entries of \(N^2=120N\), verified the antipodal column identities and the diagonal numerator 8, with trace numerator 960. The resulting response numerators over 120 are 32, 0, 16. The printed Python reproduction above is supplied as an equivalent independent-reader check; it was not itself executed during preparation. The historical orbit, coset spectrum and ring census results are reported from prior audits, not a claim of fresh reruns. Their mathematical proof dependencies are indicated above; fuller public reproduction of those enumerations is desirable.

## 10. Provenance and references

Author's research records, originally dated 13 December 2026, in the Math repository under IAM_Geometric_Observations/Research_2026-12-13. Git blob identifiers are provided for provenance, not as claims that private repositories are accessible to reviewers:

- IAM_LOCAL_VS_COLLECTIVE_HELIX_FOLD.md — 0a7aae223ba3b0f816183046a613ecf5c51fd89a.
- IAM_PAIRED_GEOMETRY_ORDERED_FOLD_ISOLATION.md — d51902f4c29e3abcacbed826cad18389c6316136.
- IAM_THIRD_COMPARATIVE_AND_SIGNED_INTERFERENCE.md — 50839af4ab8b95871d153a5e6961cadc2aa0f6eb.
- IAM_DIAMOND_CLOSURE_SIGNED_LAG_WAVE.md — 4ddf0294d0b81ceefaa6e5ee55f2d2c6dc30e769.
- IAM_DIAMOND_DECAGON_RESOLUTION.md — 018e821c5d25e8c1dc42cd19dff9da18f5165a9d (ring-rank inference superseded by next record).
- IAM_CONCEALMENT_AND_SELECTIVE_RING_OBSERVABILITY.md — a96bc343300592cb40513d3400f6d337bcf23caa.
- Robert Aaron Lee Stewart, *Observation Collapse and Selective Geometric Registration*, 13 December 2026, standalone research checkpoint.
- Native Icosian Hilbert Construction and Finite-Context Quadratic Overlap, clean-foundations reconstruction 16 November 2026, Book 4, blob a375f9139f1b262c1b65d3a41e4137661a593402; source genealogy traces to 14 September 2026.

External context (not used as axioms in the finite construction):

- B.-G. Englert, “Fringe Visibility and Which-Way Information: An Inequality,” Physical Review Letters 77, 2154–2157 (1996). https://doi.org/10.1103/PhysRevLett.77.2154
- W. H. Zurek, “Decoherence, einselection, and the quantum origins of the classical,” Reviews of Modern Physics 75, 715 (2003). https://doi.org/10.1103/RevModPhys.75.715

## Conclusion

The exact results establish that localized projective identity can coexist with signed collective differences, that a native ordered projection can retain those differences and exhibit interference-like cancellation, and that a nonzero reversible carried state can admit a selectively localized observation. These are mathematically distinct aspects of a single geometric carrier. Their proposed physical interpretation is a research hypothesis open to scrutiny. The public review target is the finite derivation and its prospective measurement bridge, not an asserted experimental solution of quantum measurement.
