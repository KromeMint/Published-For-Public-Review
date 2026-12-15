# The Prime Framework: Foundational Axioms, Mathematical Architecture and the Six Bridges

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 017 · Version 1.0 · 15 December 2026**

**Culminating synthesis and reader's entry point to publications 001–016**

## Abstract

The Prime Framework is an author-defined research program in which scalar invariance, comparative Strings, golden arithmetic and binary icosahedral geometry provide a common mathematical language for information, computation and proposed physical structure. This paper unifies the first sixteen public-review publications without confusing their distinct mathematical domains. We state the original foundational commitments, reproduce the central algebraic constructions, give a proof-dependency register, and develop the six connecting mechanisms of the seven-book program. A new exact cross-domain certificate identifies the original and golden-conjugate coordinate frames as orthogonal four-dimensional eigenspaces of the same native adjacency; their combined eight-dimensional signed projection is simultaneously compatible with antipodal registration, geometric observation and the exact nine-class resolvent. All 30,784 fresh cross-checks pass in exact golden arithmetic. This is a concrete joint result linking the mathematical, information-lattice, field and observation papers. It is not a claim that their physical interpretations have been proved. The framework's finite mathematical substrate, proposed constitutive identifications, negative results, software evidence and remaining physical bridge obligations are recorded separately. This synthesis is an invitation to reproduce, criticize and extend a body of work, rather than a declaration of a completed theory of nature.

## 1. Purpose and authorial orientation

The central research question is whether mathematical information can be generated, retained and transformed by relationships inherent in a geometry, rather than treating geometry exclusively as a readout of independently specified scalar operations. The Prime Framework investigates that question through recursive and comparative Strings, the golden number ring, and the 120-vertex binary icosahedral carrier.

The guiding principle is **scalar invariance**: a geometrically similar construction should preserve its declared relationships and information when moved between scales. This is a foundational research commitment; it does not imply that every numerical quantity is invariant. Length, area and other homogeneous quantities have explicit scale weights. The physical hypothesis is that related mechanisms may underlie time, space, fields and matter. The mathematical question is which parts of that hypothesis can actually be derived.

The author has organized the corpus into seven subject books and six mathematical bridges. A bridge must do more than note a resemblance between formulas: it must specify an object, its domain, a mapping, the properties preserved, and the assumptions required to reach the next domain. The publications released here are a public selection from that larger research program, not exhaustive replacements for the seven books.

No result in the native mathematical construction below uses mass–energy equivalence as an input. Mathematical tools used in the papers (finite groups, algebraic number fields, linear algebra, difference operators, Fourier analysis, differential equations and representation theory) are identified openly. The classical mechanical and cosmological comparators in publications 015 and 016 have their own explicit premises; they do not enter upstream native proofs.

## 2. Foundational commitments and their exact scope

The historical Proof Ladder V7, Forward and Epistemology specify the following authorial axioms and elementary bridge commitments. The wording here is a mathematical synopsis, not a replacement for the original versioned manuscripts.

| ID | Foundational commitment | Role in the present synthesis |
|---|---|---|
| A1 | Derive from declared mathematical premises without importing a physical result as an unacknowledged input; do not assume mass–energy equivalence. | Admissibility and provenance discipline. |
| A2 | Information propagation is restricted to nearest adjacency of overlap φ/2; one propagative tick is one adjacency transfer; apply and agree precede arbitration, which precedes transport. | Locality and chronological ordering. |
| A3 | Two independent within-observer roles and one external arbiter; threefold servicing structure. | Observer architecture and explicitly chosen generation/registration roles. |
| A4 | Self-similar scaling, no privileged absolute scale, finite-dimensional observer algebra, ascent by multiplication by φ. | Golden-unit scaling and invariance of declared relationships. |
| A5 | Noncollinearity of three registrations. | Nondegenerate carrier configuration. |
| L0 | A finite carrier of unit observer-states closed under registration. | Declared carrier-domain commitment. |
| L1 | A squared comparative/Dirac operator has a connection contribution in a specified geometric model. | Requires a defined operator and transport; physical interpretation is not implicit. |
| L2/L2′ | The two within-directions are modeled as orthogonal within a single coefficient space rather than an independent tensor product. | Orthogonal-vector quadrature; the amplitude identification is additional. |
| L3/L3′ | Division-algebra observer and left-multiplication registration. | Quaternion algebra and action, under the corresponding algebraic premises. |

### Axiom discipline

The foundational documents historically argue for the selection of the quaternionic observer and the regular H4 carrier. This synthesis takes the specified quaternionic 600-cell as its explicit mathematical object. It does not claim a new derivation of uniqueness from the prose axioms alone. A rigorous uniqueness argument must fix the class of competitors (e.g. finite regular full-dimensional spherical polytopes or specified reflection groups), the regularity and unit-group conditions, and the meaning of scale invariance.

For example, any three distinct points on a Euclidean unit sphere cannot lie on one straight line, so A5 by itself does not characterize the 600-cell. Likewise an irrational dilation cannot preserve a finite nonzero set pointwise as a set; a scale family of similar copies is different from an automorphism of one finite carrier. The division-algebra classification requires its standard algebraic hypotheses, not merely an injective linear operator. We therefore retain the historical motivation and state precisely the domain in which the downstream results are proved.

The local one-hop propagative tick of A2 is not automatically the arithmetic H30 clock. Their coexistence requires an explicit scheduler or bridge between them. Similarly the logical apply/agree/arbitrate order is an architectural rule; the physical origin of a time arrow or handedness requires more than the choice of an ordering convention.

The historical elementary L-clauses are distinct from the six subject-book bridges developed in section 10. The historical B1 Scale-Link proposal is a frontier input, not silently adopted here.

## 3. The common mathematical language

### 3.1 Golden arithmetic

Let φ=(1+√5)/2 and ψ=1−φ. Then

$$
\phi^2=\phi+1,\quad \phi+\psi=1,\quad \phi\psi=-1.
$$

Represent a golden integer a+bφ by (a,b), where a,b are ordinary integers. Its arithmetic is

$$
(a,b)+(c,d)=(a+c,b+d),
$$

$$
(a,b)(c,d)=(ac+bd,ad+bc+bd).
$$

Multiplication by φ and φ⁻¹ is the reversible addition/subtraction pair transformation

$$
\boxed{T(a,b)=(b,a+b),\qquad T^{-1}(a,b)=(b-a,a).}
$$

Golden conjugation and norm are

$$
\sigma(a,b)=(a+b,-b),\qquad
N_G(a,b)=a^2+ab-b^2.
$$

They are distinct from arithmetic inversion, quaternion inversion and the central spinor sign. The norm is multiplicative. A golden integer is a unit precisely when its norm is ±1, since its inverse is σ(x)/N_G(x).

For the directional determinant D(v,w)=v₁w₂−v₂w₁, the shift satisfies T²=T+I. If F_n is the Fibonacci sequence with F₀=0,F₁=1, induction yields T^n=F_(n−1)I+F_nT for n≥1. Therefore

$$
\boxed{D(v,T^nv)=F_nN_G(v).}
$$

This relationship provides a direct bridge from the golden recurrence to modular directional return. For a rational prime p, the golden quadratic has zero, one or two roots over F_p according as p is inert, ramified or split (p≡2,3 mod5; p=5; p≡1,4 mod5). On the projective line, every nonfixed golden-shift orbit has the same period L, the first positive n with F_n≡0 mod p, because the above determinant vanishes exactly at those indices for a direction of nonzero norm. If K counts nonfixed orbits and f fixed directions, then

$$
\boxed{p=KL+f-1.}
$$

This is an exact prime-direction census identity, not an efficient unknown-factor inversion theorem. Publication 008 establishes the associated norm-one curves and the universal odd-characteristic injectivity of the specified icosian carrier.

### 3.2 String Mathematics

A Prime String specifies an indexed generator P_n; a Base String specifies a function of that generator. Its comparative Strings are formed by a declared comparison, including successive differences. For the arithmetic index P_n=n and polynomial Base String B(n)=n^d, define

$$
S_k(n)=\Delta^kB(n),\qquad \Delta f(n)=f(n+1)-f(n).
$$

Every difference reduces the polynomial degree by one and multiplies its leading coefficient by the former degree. Thus the d-th Root String is the constant d!, the next Terminator String is zero, and all subsequent Ghost Strings remain zero. More generally a degree-d polynomial is determined by its comparative boundary column:

$$
p(n)=\sum_{k=0}^d\binom nk\Delta^kp(0).
$$

The identity follows from the shift E=I+Δ, whose integer powers expand binomially. A state of all d+1 boundary values propagates by the triangular rule v'_k=v_k+v_(k+1), with final component fixed. Reverse propagation uses subtraction in descending order. The resulting evolution is reversible on its declared coefficient module. This does not erase the cost of initialization or make arbitrary finite sample data polynomial.

Products of k Fibonacci-recurrence Strings have the common annihilator

$$
C_k(X)=\prod_{j=0}^k(X-\phi^{k-j}\psi^j).
$$

One proof extends scalars so each factor String is a linear combination of φ^n and ψ^n with coefficients in the relevant module. Distributing an ordered product yields terms of the indicated frequencies; central scalar coefficients preserve the order of all noncommuting coefficient factors. The elementary symmetric coefficients of these conjugate-paired roots are rational integers. The polynomial annihilator therefore also has an integral operator proof by symmetric-power expansion, as supplied in publication 005, which does not require dividing by √5 in a residue field.

Polynomial envelopes, covariant differences and ordered quaternion Strings extend this comparative language beyond scalar sequences. The choice of comparator matters: ordinary difference, ordered group residual and transported difference are different types of operation.

### 3.3 Continuous constructions and their limits

On a polynomial space of degree at most d, the derivative D is nilpotent, and the Taylor shift satisfies E=exp(D). Hence the finite identity

$$
D=\log(I+\Delta)=\sum_{k=1}^d(-1)^{k+1}\Delta^k/k
$$

follows by formal inversion of nilpotent series. The exact normalized panel integral uses

$$
W(z)=\frac{z}{\log(1+z)},\qquad
\int_0^1p(t)dt=[W(\Delta)p](0).
$$

The latter identity follows by integrating the Newton expansion; W is interpreted formally after canceling z. For a polynomial trajectory γ, the area bivector is

$$
\mathcal B=\frac12\int\gamma\wedge\gamma'\,dt.
$$

Antisymmetry cancels the leading same-vector term, so a degree-d trajectory gives an integrand of degree at most 2d−2. These finite operator identities give exact area and slope for the declared function class. Arbitrary continuous interpolants of finite samples are not uniquely determined. Publication 009 supplies the distinct phase-lifted, harmonic and validated ODE constructions.

The exact angle of a native nearest-neighbor decagon is π/5 and its half-chord sine is (φ−1)/2, giving

$$
\pi=10\arcsin((\phi-1)/2).
$$

The factorial Root Strings give

$$
e=\sum_{n=0}^\infty 1/n!.
$$

These constructors identify and compute transcendental real numbers through convergent expressions. They do not make π or e finite elements of Q(φ). Publication 010 develops certified golden carries and comparison arithmetic, and preserves the distinction between finite-depth field invariance and a proof of joint algebraic independence.

## 4. Geometric carrier and scalar invariance

The explicit unit-quaternion set G consists of:

* Eight signed coordinate axes.
* Sixteen independent sign choices of (1,1,1,1)/2.
* Ninety-six even permutations of (0,±1,±φ,±(φ−1))/2, with independent signs on the three nonzero entries.

These are the 120 vertices of the regular 600-cell and form the binary icosahedral group 2I under Hamilton multiplication. All four coordinates have norm-squared sum one. Group closure can be verified exactly by multiplying all 14,400 ordered pairs using doubled golden numerators. The central quotient G/{±1} is A5.

The native inner product is

$$
g(q,r)=\operatorname{Re}(q^{-1}r).
$$

The nine scalar levels are 1, φ/2, (φ−1)/2, 1/2, (1−φ)/2, 0, −φ/2, −1/2, −1. The squared chord is 2−2g. Nearest-neighbor overlap φ/2 gives the regular adjacency of degree twelve, 720 edges, 1,200 triangular faces and 600 tetrahedra. The cellulation has Euler characteristic 120−720+1200−600=0. The graph diameter is five and its shell population is (1,12,32,42,32,1).

For s>0, map q↦sq. The inner product of unnormalized points scales as s², squared chords likewise, and normalized overlap stays invariant. Thus the separation class is independent of the scalar scale if the comparison is normalized by the known scale, or equivalently expressed as an equality of homogeneous quantities. This is scale covariance, not a procedure for discarding a payload's scalar magnitude.

### The preserving fold

For two golden coefficient vectors x,y, define u=x−φy and v=x−φ⁻¹y. Since φ−φ⁻¹=1, the inverse is

$$
\boxed{y=v-u,\qquad x=\phi v-\phi^{-1}u.}
$$

The transformation has unit determinant and loses no information if both arms are retained. A single arm is not generally invertible. The scalar-boundary seam of publication 003 has a reversible pair map

$$
(x,y)\mapsto(\phi^2y,\phi(x+y)).
$$

Its inverse is y=φ⁻²x′ and x=φ⁻¹y′−φ⁻²x′. This is a golden-unit coordinate transition. Its suitability at a chronological seam requires the declared track and boundary constraints; arbitrary payloads need not lie in that constrained seam domain.

The original/shadow distinction is indispensable. Field conjugation σ sends the golden-coordinate family of G to its mirror, exchanging the φ and φ−1 coordinate slots up to signs. Only the 24 rational Hurwitz units lie in both copies. An odd coordinate permutation restores the carrier as a set; it need not preserve quaternion multiplication. Neither σ nor this set-restoring map is the central antipode or a within-carrier inverse.

## 5. Time, propagation and information

Let a=(−φ+j+(φ−1)k)/2 and b=(1+i+j+k)/2. Their orders are five and six. For the reference two-sided clock C(q)=aqb,

$$
C^n(q)=a^nqb^n,\qquad C^{15}(q)=-q,\quad C^{30}(q)=q.
$$

If C^n(q)=q, conjugacy implies a^n and b^−n have equal order dividing both five and six. They are identity; thirty divides n. Thus every signed vertex has period thirty, giving four disjoint clock orbits of thirty states. Projective period is fifteen by the same argument modulo the center. The Chinese remainder coordinate n≡6f+25h mod30 separates f=n mod5 and h=n mod6, since six is one mod5 and 25 is one mod6. It does not establish a universal 1080-tick scheduler.

The characteristic polynomial of the reference four-dimensional linear map is X⁴+φX³+φX²+φX+1. Its two rotation frequencies under the specified continuous lift are 17 and 7 on the thirty-phase grid. These provide a comparative recurrence and phase-bearing plane decomposition, not a unique physical interpolation of the finite clock.

The A2 propagative model instead obeys a causal support law: a state updated by dependencies only on itself and its neighbors at each step cannot depend after n steps on sites more than n hops away. This follows by induction and the graph triangle inequality. With waiting allowed, every site is reachable in at most five steps. This is a finite propagation cone; it is neither a physical permanent horizon nor the arithmetic clock period.

### Ordered transport and observation

Let each directed admitted edge e carry an invertible map U_e of its source fiber to its destination fiber. For a chronological path (e₁,...,e_m),

$$
U_\gamma=U_{e_m}\cdots U_{e_1},\qquad
(\nabla_U s)_n=s_{n+1}-U_ns_n.
$$

If a local frame changes by g_v, the edge map transforms as U'_e=g_dest U_e g_source⁻¹. The transported difference transforms by g_dest, by direct cancellation. With G_(n+1)=U_nG_n and a Fibonacci String f_n, the transported String s_n=G_nf_n obeys

$$
s_{n+2}=U_{n+1}s_{n+1}+U_{n+1}U_ns_n.
$$

This is an ordered, coordinate-covariant comparative law. When the factors do not commute their chronological order cannot be dropped.

An observation map O need not be injective. The observation-equivalence relation is

$$
Ox=Oy\quad\Longleftrightarrow\quad x-y\in\ker O
$$

for a linear O. A nonzero hidden component can persist under invertible evolution if its kernel is invariant. Conversely a noninvertible update may destroy information. These are mathematically distinct mechanisms; neither is automatically a physical collapse of a wave function.

## 6. New joint theorem — Coordinate frames, spectral response and signed observation

This section provides a fresh bridge certificate across publications 001, 002, 007, 012 and 015. All coordinate calculations can be reproduced directly from the 120-element list in section 4.

Define the real matrix Q of shape 120×4 by taking the unit quaternion coordinates as rows. Let Qσ have the coordinatewise golden-conjugate rows. Set M=[Q Qσ], a 120×8 real matrix. Let A be the native nearest-neighbor adjacency, P=A/12, and J the all-ones matrix.

**Theorem 1 (joint frame and response).** The following identities hold:

$$
M^TM=30I_8,\qquad AQ=6\phi Q,\qquad AQ_\sigma=6\psi Q_\sigma,
$$

$$
\boxed{E=\frac1{30}MM^T,\qquad E^2=E,\qquad \operatorname{rank}E=8.}
$$

If S is the antipodal permutation then SE=ES=−E. The two rank-four projectors

$$
E_+=QQ^T/30,\qquad E_-=Q_\sigma Q_\sigma^T/30
$$

are orthogonal, sum to E, and are the spectral projectors onto 6φ and 6ψ respectively. The mean-zero Green operator K=(I−P)^+ satisfies

$$
\boxed{KE=EK=2\phi^2E_++2\phi^{-2}E_-.}
$$

In particular the original and golden-conjugate coordinate modes are distinct nonstationary spectral channels of a common exact field operator. Their contraction factors are φ/2 and ψ/2; the latter is negative, hence reverses sign each averaging step.

**Proof.** Coordinate sign symmetry cancels off-diagonal products in each four-coordinate block. Each block has total squared norm 120 and all four coordinates have equal squared sums, giving Q^TQ=Qσ^TQσ=30I. For the mixed block, independent sign changes cancel terms in different coordinates. The sum of q_i σ(q_i) over the four coordinates of a rational unit is one. For each of the other 96 units it is (1−1−1)/4=−1/4, so the sum over all vertices is 24−96/4=0. Coordinate symmetry gives each diagonal mixed entry zero. Thus the eight columns are orthogonal with squared norm thirty.

At identity, the twelve neighbors have scalar part φ/2 and their imaginary parts sum to zero by sign symmetry. Their quaternion sum is 6φ. At q the neighbors are q times these twelve units, so their sum is 6φ q. Taking coordinatewise field conjugation gives the second eigenrelation, with exactly the same integer adjacency. The rank and projector identities follow immediately. The antipodal relation follows since both coordinate frames are odd under q↦−q.

The nine-root adjacency spectrum proved in publication 012 assigns multiplicity four to each of 6φ and 6ψ, so the rank-four frames exhaust those eigenspaces. On their images, (I−P) acts by 1−φ/2 and 1−ψ/2. Their reciprocals are respectively 2φ² and 2φ⁻². Hence the stated Green identity follows by restriction. QED.

### Integral realization

Let Q_d=2Q, Qσ_d=2Qσ and M_d=[Q_d Qσ_d]. Every entry is a golden integer. The matrix N=M_dM_d^T is rational integral because it is the sum of a golden matrix and its field conjugate. Then

$$
\boxed{N^2=120N,\quad E=N/120.}
$$

The fresh audit verifies all 14,400 entries of this equality, all 14,400 antipodal comparisons, both eight-column adjacency and resolvent actions, and the full eight-column Gram matrix.

The signed response to a vertex is E e_q. Its norm squared is E_qq=8/120=1/15. Because E e_(−q)=−E e_q, equal signed weights at antipodal endpoints cancel and opposite signed weights add. More generally, for equal-magnitude input coefficients at the same or opposite endpoints the squared norms follow by bilinearity. This is the exact finite interference mechanism of publication 001. Identifying such a squared norm with an outcome probability requires a normalized operational measurement rule.

The ray-registration map R e_q=f_[q] is even and annihilates every odd vector. Thus RE=0. The eight-dimensional frame subspace is entirely invisible to this ray-sum read while remaining recoverable by a suitable signed frame observation. This gives a concrete example of information retained in an underlying state but discarded by a particular observation.

### Separate quadratic overlap

The original rank-four frame alone gives the normalized metric projector E_+=QQ^T/30. For a unit direction v in R⁴ the rank-one projection of u has squared length g(v,u)². The full 75-context finite normalization of publication 002 has rank 42 on 60 ray coefficients, leaving an 18-dimensional affine space. Therefore even exact normalization on the finite orthogonal contexts does not force the quadratic rule uniquely. The physical Born-rule interpretation needs more than the finite-context sum law.

The joint theorem connects the finite geometry, frame observation and spectral response without importing a physical measurement postulate. It does not identify the sign of a coordinate conjugate with a physical antiparticle, nor promote a relaxation eigenvalue to a measured mass.

## 7. Fields, conservation and matter: what the common geometry establishes

The nearest-neighbor normalized walk P is bistochastic. Its spectrum has adjacency eigenvalues

$$
12,\ 6\phi,\ 6\psi,\ 4\phi,\ 4\psi,\ 3,\ -3,\ 0,\ -2
$$

with respective multiplicities 1,4,4,9,9,16,16,25,36. The common exact spectral gap is

$$
\gamma=1-\phi/2=1/(2\phi^2).
$$

For a mean-zero vector x, spectral decomposition gives ||P^n x||≤(φ/2)^n||x||. This is an averaging contraction, not an identity of reversible C-clock evolution. The stationary mean-zero response K has the nine rational class values with common denominator 12,600 listed in publication 015. Symmetry yields reciprocity and its nonnegative spectrum gives a nonnegative response quadratic form x^TKx/2. A physical source and force law require an additional identification.

A canonical edge map U_pq=qp⁻¹ gives proper chronological holonomy equal to identity around any closed path by cancellation. The forward-index development, which multiplies the same factors in the opposite chronological order, instead gives the nontrivial triangle and pentagonal-link principal angles 2π/5 and 2π/3 in the specified convention. These are exact distinct observables; they are not by themselves a nonflat physical connection. A genuine connection with independent edge defects has reversible links and obeys transported nonabelian Bianchi identities, as constructed in publication 012.

Let ∂₁ be the oriented edge incidence map, taking an edge to terminal vertex minus initial vertex. For a connected 120-vertex graph its image is the mean-zero space (paths from any chosen root span it), so rank ∂₁=119 and the divergence-free circulation space has dimension 720−119=601. If an evolution obeys ρ′−ρ=−∂₁J then total density is conserved. This is an exact conditional conservation identity. It does not supply the constitutive current J or establish physical charge.

### Nested quintets

The projective carrier A5 has five point stabilizers A4 with Klein-four subgroups and six order-five subgroup normalizers D5. Their lifts to 2I have orders 24,8 and 20 respectively. Orthogonal ray adjacency is multiplication by the fifteen involutions of A5; it has 450 edges, 75 quaternion frames and 300 orthogonal triangles.

For its 60-ray adjacency B, the exact quintet projector is

$$
\Pi_5=B(B+5I)(15I-B)/288.
$$

It has rank 25. The six centered dicyclic coset projectors P_i each have rank five and satisfy P_iP_jP_i=P_i/25 when i≠j. Thus the sum is (6/5)Π₅: its trace is 30, its squared trace norm is 36, and Cauchy–Schwarz is sharp on dimension 25. Any five distinct channels recover the quintet by the explicit inverse of publication 013, provided they are transported to a common epoch without collapsing into duplicate orientations.

The historical mass-register definition m(λ)=√|λσ(λ)| gives values (12,4,4,0) on the designated matter sectors (1,3,3′,5). The equality of conjugate values is an algebraic norm identity, not a measured particle-mass derivation. In the fundamental two-dimensional spinor tensor powers the quintet multiplicity is zero at odd order and (2^n−4)/12 for even n≥2. This follows by summing the character inner product: the central pair contributes 10·2^n, the forty lifts of projective order-three elements contribute −40, and the other classes contribute zero. The first occurrence is fourth order. A representation-theoretic occurrence is not a particle creation event.

The original corpus also discusses Weyl clock/shift color/flavour gradings, left-fundamental su(2), fractional hypercharge, wall registers, rotor threads and channel anatomy. They are part of the historical proof ladder, not independently recertified merely by the foregoing quintet theorem. In particular a three-dimensional Weyl pair can be defined by D e_j=ω^j e_j and S e_j=e_(j+1 mod3), ω³=1, giving DS=ωSD directly. This is a noncommuting operator algebra. Its identification with a physical gauge sector requires a physical state and interaction map, rather than merely equality of algebra names.

## 8. Native computation and the operational carrier

The pentlet is the declared geometry-bearing computational carrier. A complete logical state retains the geometric relation, clock phase, sign, scalar band, frame, independent payload and any required lineage information. Some of these can be encoded together by proven inverses. The geometry itself is not a free store of arbitrarily many independent values.

As one exact example, let U be the set of thirty signed pure unit quaternions. Starting at q, the ordered histories (q,qu₁,...,qu₁⋯u_d) with u_i∈U are in bijection with U^d: relative differences recover each u_i. There are 30^d histories per base, but many share the same final vertex. Distinguishing their independent values requires retained lineage or equivalent state.

The thirty directions partition into five conjugate quaternion families of six directions, each with three antipodal axes. For child values x_ijk indexed by the five families, three axes and two signs, retain the grand total S, four family totals F_i, two axis totals per family A_ij and one sign value per axis. These are 1+4+10+15=30 coefficients. Recover the omitted family by subtraction from S, the omitted axis by subtraction from its family, and the omitted sign by subtraction from its axis. The coordinate transform is invertible over any additive abelian group and changes at most four coordinates on an isolated leaf update.

Independent parent values can be retained by residuals

$$
R_v=P_v-\sum_{w\text{ child of }v}P_w.
$$

Reconstruction is the telescoping subtree sum. For a change δ_v at each logical node,

$$
\boxed{\Delta R_v=\delta_v-\sum_w\delta_w.}
$$

An isolated leaf update therefore changes at most four child-chart coefficients and one parent residual. This proves a local write contract, not constant-time arbitrary subtree reads. Hardware storage, finite word width, simultaneous write arbitration and observation throughput must be accounted for.

The 216-plate architecture is a two-bank target of 36 up/orthogonal/down triplets per bank. The packed full-width software experiment reported approximately 7.24 billion resident ternary symbols under a conditional contact atlas, using approximately 1.816 GB of explicitly allocated storage. Its aggregate logical port rate is not physical clock frequency. The 36-family assignment, actual chronological contact selector and full hardware qualification remain separate tasks. The public architecture paper 011 specifies the measured host evidence and the unresolved implementation assumptions.

## 9. From quantum registration to geometry of motion

The native decagon continuation q_(n+2)=φq_(n+1)−q_n follows from the quadratic equation of the relative nearest-neighbor unit u. Its ten-step return and five-step antipode are exact. The 1,440 directed nearest edges decompose into 144 oriented decagons (72 unoriented), with six circles through each vertex. The 2,556 unordered plane pairs comprise 900 intersecting pairs and 1,656 disjoint Hopf-linked pairs. This is a finite circulation geometry, not an identified atomic orbital.

The generation amplitude law a_k=1+A cos(2πk/3+δ) has Σa_k=3 and Σa_k²=3+3A²/2. Its quadrature ratio is 1/3+A²/6. Choosing A=√2 gives 2/3 when amplitudes are nonnegative and squared amplitudes are identified with relative mass. Orthogonal witnesses can construct the magnitude √2, but the amplitude identification and mass mapping remain premises. A one-particle antipode is not exchange of two particles; an exclusion rule requires an independently justified state symmetry.

For a supplied Newtonian central force, a bound ellipse has the counter-rotating representation

$$
z(E)=\frac a2[(u+d)+\sqrt{1-e^2}(u-d)]-ae,\quad
u=e^{iE},\ d=e^{-iE}.
$$

It obeys the classical equation with the stipulated nonuniform physical time n(t−t₀)=E−e sin E−M₀ and n²=μ/a³. The paired geometry alone does not derive the inverse-square force. Publication 015 establishes the corresponding conservation laws, Jacobi three-body reduction and exact finite native response, with their domains separated.

For a declared two-coordinate Lorentz-like representation, reciprocal scale hops U′=φ^nU,V′=φ^−nV preserve UV=T²−X². This gives the exact boost subgroup

$$
\Gamma_n=(\phi^n+\phi^{-n})/2,\quad
S_n=(\phi^n-\phi^{-n})/2,\quad \Gamma_n^2-S_n^2=1.
$$

The signed golden conjugate ψ^n is not the positive inverse channel for odd n. Positive sums of forward and reciprocal channels yield a well-defined aggregate slope in (−1,1), corresponding to the relativistic center-of-momentum formula under the declared weight identification. A map from native observer events to physical spacetime, including a noncompact observer group and limiting propagation law, remains necessary. A compact finite quaternion rotation is not that noncompact boost action by itself.

## 10. The seven books and the six mathematical bridges

The seven books are the author-defined subject organization, with full proofs reproduced in each materially relevant book as the internal corpus evolves. This public synthesis gives a compact interface and dependency register; it is not a substitute for the full standalone bridge manuscripts.

| Book | Subject | Principal public-review coverage |
|---|---|---|
| I | Mathematics and Geometry | 003, 005, 007–010 |
| II | Information Lattice | 001–004, 006–007, 011 |
| III | Forces and Fields | 007, 012, 013, 015 |
| IV | Quantum Structure | 001–002, 004, 013–014 |
| V | Atomic and Material Physics | 013–014 |
| VI | General Physics | 009, 012, 015 |
| VII | Relativity and Astrophysics | 004, 015–016 |

### Bridge I — Mathematics → Information Lattice

**Source:** golden integers, quaternion group, ordered Strings and differences.  
**Mapping:** represent registrations as q∈G, transform by declared group actions, retain the coefficient module and phase, compare relative states.  
**Preserved mathematics:** invertible golden shift, exact metric, signed period, ordered transport and observation equivalence. The formulas in sections 3–6 establish these properties directly.  
**Boundary:** universal chronological contact selection and physical observer identification are not obtained from algebraic closure alone.

### Bridge II — Information Lattice → Forces and Fields

**Source:** the registered finite carrier, adjacency, time-indexed states, and an independently specified source.  
**Mapping:** form P=A/12, mean-zero response K=(I−P)^+, incidence current J and connection U on edges. The theorem of section 6 proves the exact action of K on both native coordinate frames.  
**Preserved mathematics:** mean-zero solvability, reciprocity, relaxation and conditional continuity; proper ordered holonomy is flat for pure frame differences.  
**Boundary:** the proposed centered density-curvature equation is not a constitutive derivation of a physical force. Publication 012 gives an explicit finite-angle obstruction for unrestricted sources, as well as a Bianchi-consistent defect example.

### Bridge III — Forces and Fields → Quantum Structure

**Source:** geometric transport, spectral field modes, signed registration and normalized overlaps.  
**Mapping:** project onto geometric frame images and onto the signed/even sectors, use ordered relative states and rank-one overlap operators. The joint theorem gives KE=EK, explicitly connecting field response and signed observation.  
**Preserved mathematics:** invariant subspaces, frame normalization, antipodal interference, quintet recovery, noncommuting comparative brackets.  
**Boundary:** neither finite-context normalization nor field-mode selection uniquely supplies the Born probability law or measurement dynamics. No physical outcome mechanism follows from a noninjective read alone.

### Bridge IV — Quantum Structure → Atomic and Material Physics

**Source:** finite signed and projective states, representation sectors and circulation cycles.  
**Mapping:** generate native decagons, use their cyclic character basis and the declared threefold amplitude model; if a multiparticle model is adopted, specify its exchange projector separately.  
**Preserved mathematics:** signed phase return, exact cyclic spectra, geometric link census, amplitude quadrature, conditional golden boundary matching.  
**Boundary:** an atomic Hamiltonian, physical energy and length scales, particle assignments, selection rules, spin-statistics and binding dynamics have not been derived.

### Bridge V — Atomic and Material Physics → General Physics

**Source:** local degrees of freedom, geometry and explicitly stated interactions.  
**Mapping candidate:** define coarse-grained state variables and conserved currents; use the comparative differential calculus for trajectories and the finite response as a proposed field component. In a stipulated classical model the Jacobi transformation and paired orbit equations yield exact macroscopic identities.  
**Preserved mathematics:** algebraic conservation under the specified dynamics and coordinate transformations; certified local approximations under stated residual bounds.  
**Boundary:** the actual derivation of Newtonian or material constitutive dynamics from native microscopic states is missing. A successful classical computation is evidence of representation capability, not proof of emergence.

### Bridge VI — General Physics → Relativity and Astrophysics

**Source:** geometrical scale relationships, causal support, orbital dynamics and signed phase.  
**Mapping candidate:** reciprocal scale actions on a declared indefinite two-coordinate form; positive aggregate channels; finite graph propagation; standing-lag spectral response and conditional cosmological observables.  
**Preserved mathematics:** boost quadratic invariant and composition, causal reachability, convergence and the historical cross-lock between phase correction and primordial amplitude given the model identification.  
**Boundary:** an event/observer metric and continuum-limit map, physical gravitational coupling, astronomical transport and independent cosmological likelihood remain required. The historical scalar-clock expansion reading was rejected and is not restored by this synthesis.

**Bridge rule:** a downstream result may depend only on the proved upstream identity plus its explicitly declared new assumptions. A mathematical bridge can be partially developed without the corresponding physical bridge being complete.

## 11. Public theorem and proof-dependency register

The numbers below are stable public-publication references, distinct from the historical R1–R40 Proof Ladder and F-equation numbering. T means the numbered theorem within the corresponding public paper; 001 uses its section-level finite observation, interference and clock/ring results. Dependencies in this table identify mathematical prerequisites, not merely chronology of publication. Definitions and historical premises are not counted as fresh theorems.

| Public ID | Core result register | Main dependencies and scope |
|---|---|---|
| 001 | Observation kernel; signed rank-eight frame; equal endpoint interference; temporal and ring observability | Linear observation, carrier, frame; physical collapse conditional |
| 002 T1–T7 | Invariant metric; rank-four tight frame; equivariance; quadratic registration; overlap census; context normalization; nonuniqueness | Carrier action and real inner product |
| 003 T1–T5 | Golden arm inverse; fivefold tracks; seam scaling; pair reconstruction; equatorial recurrence | Golden ring and native unit tracks |
| 004 T1–T6 | Signed/projective clock; orbit census; CRT/service; bivectors; quartic; phase decoding | Group closure, left/right action |
| 005 T1–T7 | Root/Terminator; Newton reconstruction; golden shift; ordered products; polynomial envelopes; comparative products; antidifference | Declared Strings and coefficient domains |
| 006 T1–T5 | Geometric selector; orthogonal history spaces; addressing/transport; read/write exchange; delayed recovery | 003–005, observation inverse |
| 007 T1–T7 | Relative class algebra; ninth-order closure; covariant Strings; quotient lift; anchored commutator; Lie bracket; path moments | Carrier, 004, 005, ordered products |
| 008 T1–T7 | Norm determinant; prime splitting; uniform projective period; norm-one curves; bounded lift; odd-characteristic carrier; finite-field calculus | 005, golden ring, 004 for clock reduction |
| 009 T1–T7 | Shift logarithm; area bivector; harmonic area; continuous lift; seven-read area; curvature reconstruction; Root-jet ODE | 004, 005, 007, declared lift |
| 010 T1–T7 | Pentagonal π; factorial e; inverse-angle certificate; golden carry; comparison arithmetic; harmonic bridge; finite-carry transcendence degree | 003, 005, 009, convergent real constructions |
| 011 T1–T5 | Pentlet exchange; observation completion; recursive geometry; child codec; parent residuals | 003–007; declared contact model |
| 012 T1–T7 | Registration; spectral gap; zero sector/conservation; development vs holonomy; lag; defect/Bianchi; coupling obstruction | 002, 004, 007; field interpretation conditional |
| 013 T1–T7 | Nested subgroups; quintet; fusion frame; pairings; mass register; tensor threshold; lagged observation | 002, 004, 007, 012 |
| 014 T1–T6 | Decagon continuation; links; amplitude; cyclic modes; exclusion boundary; phase matching | 003, 004, 013; physical assignments conditional |
| 015 T1–T6 | Rational resolvent; ellipse arms; phase field; Kepler invariants; Jacobi dynamics; variational closure | 004, 009, 012; stipulated classical law for T2–T6 |
| 016 T1–T6 | Golden boosts; aggregation; conjugation distinction; causal support; persistence; cosmological cross-lock | 004, 008, 012, 014–015; cosmological identifications conditional |
| 017 T1 | Joint original/conjugate frame, spectral projector and response | 001, 002, 007, 012, 015; fresh exact certificate |

This is a register of the public series as published, not a claim that every theorem has undergone external peer review. The historical R-ladder contains additional results, including wall structure, registers, rotor wiring, thread signatures and coupling anatomy. The historical F labels vary by revision. This synthesis does not renumber them, silently substitute the V3 field equations for revision 7, or assert that all R1–R40 and F1–F29 have been independently recertified. The earlier V7 ladder and Forward/Epistemology transcriptions were inspected; the complete later governing Forward V2 P.1–P.10 and revision-7 equations were not audited in this publication workflow.

## 12. Research integrity: what would disprove or qualify a result?

The authorial native-only discipline requires distinguishing a derivation from an identification. A finite exhaustive certificate is subject to exact reproducibility on the declared set, including the coordinate convention, ring, update order and full domain. A conditional theorem must expose its extra premises at each use. A model-to-observation match is not a deduction of the model. A definition is not a prediction.

The public series preserves the following examples of critical controls:

* The finite-context Born normalization has nonquadratic positive solutions. The missing uniqueness hypothesis is not concealed.
* The central class algebra commutes; ordered quaternion transport generally does not. The historical adjacency polynomial transcription error was corrected in 007.
* Fixed-width storage and independent data capacity are not created by the existence of geometric addresses. The full hardware/contact qualification is outstanding.
* Proper pure-frame holonomy is flat; forward-index development is a different ordered read. The proposed unrestricted curvature law has a finite-angle and range obstruction.
* The historical directed decagon-link census requires reconciliation with the exact plane-pair count, and the proposed fine-structure formula failed its historical comparison.
* The historical orbital fits are not predictions on unseen trajectories; some precision-matched implementations were worse than their numerical baseline.
* The inverse-versus-Galois boost cross-map fails on the actual carrier. Historical scalar-clock cosmology was rejected; no observational likelihood was rerun to overturn that result.

These are not reasons to discard the exact mathematics. They delimit the next research questions. A reproducible counterexample to an exact identity would require correction of that identity and every downstream proof that consumes it. A failed physical identification need not invalidate the native geometric construction on which it was based.

No comprehensive novelty or priority audit against the entire mathematical literature is claimed. Familiar mathematics is used transparently and source provenance is recorded. The contribution under review is the specific comparative constructions, their native integration, the operational semantics and the stated research hypotheses, rather than ownership of established group theory, calculus or classical mechanics.

## 13. Fresh cross-domain verifier

The program below is self-contained Node.js, with no dependencies. It constructs the 120 doubled-coordinate vertices, the eight-column original/shadow frame, the exact adjacency and the nine-class integer resolvent numerator from publication 015. It verifies the identities of section 6 in integer golden-pair arithmetic. No floating-point evaluation of φ occurs. Integer magnitudes in this test are within JavaScript's safe integer range.

~~~js
const z=[0,0],o=[1,0],phi=[0,1],key=JSON.stringify;
const add=([a,b],[c,d])=>[a+c,b+d];
const neg=([a,b])=>[-a,-b];
const mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d];
const sig=([a,b])=>[a+b,-b];
const sum=a=>a.reduce(add,z);
const dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i])));
function ok(x){if(!x)throw Error("assert")}
function perm(a){
 return a.length?a.flatMap((x,i)=>
 perm(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]]
}
const V=[];
for(let i=0;i<4;i++)for(const s of [-1,1])
 V.push(Array.from({length:4},(_,j)=>i===j?[2*s,0]:z));
for(let m=0;m<16;m++)
 V.push(Array.from({length:4},(_,j)=>[(m>>j&1)?1:-1,0]));
for(const p of perm([0,1,2,3])){
 if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>x>y).length,0)%2)
  continue;
 for(let m=0;m<8;m++){
  const q=[z,...[o,phi,[-1,1]].map((x,j)=>(m>>j&1)?x:neg(x))];
  V.push(p.map(i=>q[i]));
 }
}
const Q=V.map(v=>v.concat(v.map(sig)));
const ix=new Map(V.map((v,i)=>[key(v),i]));ok(ix.size===120);
const A=V.map(v=>V.map((w,i)=>key(dot(v,w))===key([0,2])?i:-1)
 .filter(i=>i>=0));
let frame=0,eigen=0;
for(let i=0;i<8;i++)for(let j=0;j<8;j++){
 ok(key(sum(Q.map(v=>mul(v[i],v[j]))))===key([i===j?120:0,0]));
 frame++;
}
for(let i=0;i<120;i++)for(let j=0;j<8;j++){
 ok(key(sum(A[i].map(k=>Q[k][j])))===
    key(mul(j<4?[0,6]:[6,-6],Q[i][j])));
 eigen++;
}
const N=Q.map(v=>Q.map(w=>dot(v,w)));
ok(N.every(r=>r.every(x=>x[1]===0)));
const n=N.map(r=>r.map(x=>x[0]));let project=0,anti=0;
for(let i=0;i<120;i++)for(let j=0;j<120;j++){
 ok(n[i].reduce((s,x,k)=>s+x*n[k][j],0)===120*n[i][j]);
 project++;
 ok(n[ix.get(key(V[i].map(neg)))][j]===-n[i][j]);anti++;
}
const c=[14804,2309,64,511,-736,-420,-1091,-889,-1196];
const vals=[[4,0],[0,2],[-2,2],[2,0],[2,-2],z,[0,-2],[-2,0],[-4,0]];
const K=V.map(v=>V.map(w=>c[vals.findIndex(x=>key(x)===key(dot(v,w)))]));
let green=0;
for(let i=0;i<120;i++)for(let j=0;j<8;j++){
 const s=sum(K[i].map((k,l)=>mul([k,0],Q[l][j])));
 ok(key(mul(j<4?[2,-1]:[1,1],s))===key(mul([25200,0],Q[i][j])));
 green++;
}
console.log({frame,eigen,project,anti,green,
 total:frame+eigen+project+anti+green});
~~~

Fresh isolated JavaScript execution of the equivalent code on 15 December 2026 returned:

~~~text
frame: 64
eigen: 960
project: 14400
anti: 14400
green: 960
total: 30784
~~~

All counted assertions passed after correcting a parenthesis typo in the first attempted script. Additional set-size and integrality guards are not included in the count. The appendix is the formatted equivalent of the successfully executed code, not a separate execution of the published Markdown. These are exact finite comparisons, not independent physical experiments. They validate the joint frame/adjacency/resolvent relationship, not all sixteen earlier papers or all six physical bridges. Earlier large historical experiments are not rerun in this synthesis.

## 14. Consolidated public bibliography

The following are the sixteen individual public-review publications already present in the public repository before this release. Their Git blob hashes identify the exact text inspected for the register.

| No. | Publication | Git blob |
|---|---|---|
| 001 | [Wave–Particle Duality and Observational Collapse](001_Wave_Particle_Duality_and_Observational_Collapse.md) | d621897751e368c3eadec00847da395c60973367 |
| 002 | [Native Quadratic Overlap and Born-Rule Correspondence](002_Native_Quadratic_Overlap_and_Born_Rule_Correspondence.md) | 5523011ea1ce3b5877d81f3b8b9c506c2dc40ec1 |
| 003 | [Scalar-Invariant Golden Fold and Information Preservation](003_Scalar_Invariant_Golden_Fold_and_Information_Preservation.md) | fa088641b1227c54ac7494b95e2c91dda61b8011 |
| 004 | [Native Temporal Geometry, Clock Families and Spinor Closure](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md) | 79b17f5923da7f4efa339e3926e2157277ed3c53 |
| 005 | [String Mathematics Foundations and Generalized Discrete Calculus](005_String_Mathematics_Foundations_and_Generalized_Discrete_Calculus.md) | 7cc63e583d617cb24ecf225d5bf24df8c8535a3e |
| 006 | [Geometric Memory and Dynamic Persistence](006_Geometric_Memory_and_Dynamic_Persistence.md) | ba5062f82c7f365149f727a507cb62e9a3fcaa4a |
| 007 | [Ordered Holonomy and Native Relational Computation](007_Ordered_Holonomy_and_Native_Relational_Computation.md) | cc7ece8d995191e74db131007aaf9c54e300dbbf |
| 008 | [Golden Conjugate Arithmetic, Prime Structures and Finite-Field Calculus](008_Golden_Conjugate_Arithmetic_Prime_Structures_and_Finite_Field_Calculus.md) | 006164da30f5a4c0a02b3809b9aaea8c32d9c60a |
| 009 | [Native Geometric Calculus](009_Native_Geometric_Calculus_Area_Slope_Curvature_and_Closed_Curves.md) | ee0368077822175f434b66261c35181bdfd70112 |
| 010 | [Golden Geometric Closure of π and e](010_Native_Transcendental_Mathematics_Golden_Geometric_Closure_of_Pi_and_e.md) | eb16423e71861a09f46a12ca24228984eaeca000 |
| 011 | [Native Geometric Computation and the Pentlet](011_Native_Geometric_Computation_Pentlet_and_Recursive_Carrier_Architecture.md) | fde3a7b4c9086ee2813e35ad253a8c5c993d11d6 |
| 012 | [Native Field Geometry](012_Native_Field_Geometry_Force_Channels_Curvature_and_Interaction_Laws.md) | 18c5247174f9c1e737b0a1476c7292083fa04d4c |
| 013 | [Native Mass Geometry and Nested Quintets](013_Native_Mass_Geometry_Nested_Quintets_and_Particle_Formation.md) | f9e23127d01e495e0970b74931189c670e5d372d |
| 014 | [Native Atomic Geometry](014_Native_Atomic_Geometry_Electron_Registration_and_Geometric_Quantization.md) | 962ef46d0bda547a28e7cddc81a4c96ae182cde8 |
| 015 | [Native General Physics](015_Native_General_Physics_Geometric_Dynamics_and_Conservation.md) | 07bc644c781443946307598fbab49ce79b62687b |
| 016 | [Native Relativity and Astrophysics](016_Native_Relativity_and_Astrophysics_Temporal_Geometry_and_Cosmology.md) | c2f6de88037a7ea01b8a4a3dd6317c54b5c33bf9 |

Historical source genealogy, retrieved from the IAM clean-foundations branch:

| Source | Git blob |
|---|---|
| Forward — Orientation, Claims and Sector Overview (extracted historical transcription) | 8de0c456c98918b31e577d055d160cc70c806620 |
| Epistemology — Warrant, Path, Demarcation and Falsification (historical transcription) | 99f58931256f27a284eb90fb6b84849ee3e0ea38 |
| V7 Proof Ladder (historical transcription) | 6e8f80d88957fb5d28a0c7e4f21281a593e5c6e6 |
| Seven Books and Six Bridges editorial structure | e80d18c158284aa453f614aaf3d395d692755c43 |

The internal source documents remain unchanged. Extracted transcriptions are reading aids rather than replacements for the authoritative original files. Git blob identities preserve content identity; without additional evidence they do not independently establish original invention dates or priority.

## 15. Conclusion

The Prime Framework, as presented in this public series, is one mathematical research architecture with multiple connected domains. Its core is not merely the golden ratio, the 600-cell, or the polynomial difference table considered separately. It is the explicit use of a comparative language and golden coefficient arithmetic on declared geometric relations, with signed chronology, reversible transport, information-preserving coordinates and separately defined observation.

The sixteen preceding papers contain the detailed constructions. This seventeenth provides their common foundations, a joint theorem and exact certificate, the six bridge contracts, and a stable public route into the work. The central mathematical challenge for further research is to turn each proposed bridge into a complete derivation without substituting similarity of terminology for an actual operator or limit. The central physical challenge is to establish independent, falsifiable predictions from those derivations.

The public series is therefore complete as an initial review corpus, not as a claim that mathematics or physics has reached completion. The work is offered for independent reproduction, examination, correction and extension.

**Review status:** author research preprint; AI-assisted synthesis and verification; not peer reviewed. No physical validation, comprehensive originality audit or completed six-bridge proof is claimed.
