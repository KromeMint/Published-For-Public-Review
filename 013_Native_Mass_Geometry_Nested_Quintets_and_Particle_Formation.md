# Native Mass Geometry: Nested Quintets, Spectral Structure and Particle Formation

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 013 · Version 1.0 · 15 December 2026**

## Abstract

The proposed matter and temporal-quintet geometry of the Prime Framework is examined through the binary icosahedral carrier and its 60-ray quotient. We derive the nested binary tetrahedral, quaternion and dicyclic subgroup incidences; the 450 orthogonal ray interfaces, 75 quaternion frames and 300 triangular crossings; and the exact 25-dimensional quintet sector of the projective orthogonality graph. Six five-dimensional dicyclic comparison channels form a tight fusion frame, with principal-angle cosines 1/5 and an explicit inverse after the loss of any one channel. A phase-alignment theorem shows why nominally distinct observations may collapse into fewer independent channels. Golden-conjugate spectral invariants give dimensionless mass-register values, including the exact equality of the two triplet values and a vanishing quintet invariant. Tensor-character counting establishes the first quintet occurrence at fourth order in the fundamental spinor representation. We distinguish this algebraic formation criterion, geometric seating and conditional phase confinement from measured masses, physical binding and particle-production dynamics. Fresh exact finite-group tests verify 900 subgroup coset intersections, 540 cross-coset incidences, 15 isoclinic projector identities, six five-channel inverses and all 63 nonempty channel-subset ranks.

## 1. Scope and native mathematical objects

Let φ=(1+√5)/2 and ψ=1−φ, with φ²=φ+1, φψ=−1. Golden conjugation σ interchanges φ and ψ in Q(φ). The native geometric carrier G=2I is the group of 120 unit Hamilton quaternions at the vertices of the regular 600-cell, constructed as in publications 002–012. Its center is Z={1,−1}. The quotient G/Z is isomorphic to the alternating group A5 of even permutations of five symbols.

Write [q]={q,−q} for the ray represented by q. On functions of the signed carrier, the antipodal operator S f(q)=f(−q) has a 60-dimensional even and a 60-dimensional odd sector in characteristic zero.

Three operators must remain distinct:

* The nearest-neighbor averaging P=A600/12, a noninvertible linear operator on 120 signed vertices.
* The orthogonality adjacency B on 60 projective rays.
* The representative arithmetic clock C(q)=a q b of publication 004, a reversible signed permutation with C^15(q)=−q and C^30(q)=q.

The original physical one-hop causal field law is a fourth object, not identified with any of these by an equality of terminology.

Source scope: this paper follows the November 11 nested-quintet synthesis and the historical F15/R26/R40 definitions cited therein. The later full revision-7 field-equations manuscript has not been independently reconstructed here. The historical Forward and original authorial definitions remain authoritative within the research program. The term mass register below denotes a specified dimensionless spectral invariant; no SI mass calibration or mass-energy equivalence is assumed.

## 2. Theorem 1 — Nested subgroup incidence and the 450 interfaces

In A5 there are five point stabilizers A4, each of order 12, containing a normal Klein four group V4. Their inverse images in G are binary tetrahedral groups 2T of order 24 and quaternion groups Q8 of order eight respectively.

There are 24 five-cycles in A5, and four nonidentity elements in each cyclic subgroup of order five. Thus there are six distinct C5 subgroups. Each normalizer has order 60/6=10, is dihedral, and lifts to a dicyclic group Dic5 of order 20 in G. In a suitable presentation,

$$
a^{10}=1,\qquad x^2=a^5=-1,\qquad xax^{-1}=a^{-1}.
$$

The central quotient is D5 of order ten; Dic5 itself is not dihedral.

Each D5 acts transitively on the five natural symbols because it contains a five-cycle. Its stabilizer of a symbol has order two by orbit-stabilizer. Thus every point-stabilizer A4 intersects every D5 in precisely a C2 subgroup. Its spinor preimage is C4, contained in the corresponding Q8 and Dic5.

For arbitrary left cosets of an A4 and a D5, their intersection, if nonempty, is a coset of the corresponding intersection subgroup. For fixed orientations, the five A4 cosets and six D5 cosets partition A5 separately. Their thirty pairwise intersections partition the 60 group elements, and each has at most two elements; therefore all thirty have exactly two. Lifting gives four signed vertices per intersection.

Across all orientations there are 25 binary tetrahedral coset supports, 36 dicyclic coset supports, and 900 intersections. The distinct C4 interfaces number 450, each occurring twice.

### Orthogonal ray graph

For unit quaternions p,q, Re(p^-1 q)=0 exactly when p^-1 q is a pure unit, which squares to −1. Its projective image is an involution. Conversely a nonidentity projective involution lifts to an order-four quaternion: the only order-two unit quaternion is −1. Thus projective orthogonality is precisely the Cayley graph of A5 with its fifteen involutions.

Each ray has fifteen neighbors, giving 60·15/2=450 undirected edges. The two rays of an edge lift to the four signed elements of a C4 left coset.

A triangle containing the identity has two nonidentity involutions u,v for which u^-1v is an involution. Therefore u,v commute and generate a V4 subgroup. The fourth clique vertex is uv. Every involution in A5 fixes a unique symbol, and every commuting pair of distinct involutions belongs to its unique V4. Consequently every edge belongs to one K4 and every triangle extends uniquely to that K4. There are five V4 subgroups with fifteen cosets each, hence

$$
\boxed{75\ {\rm quaternion\ frames},\qquad 300\ {\rm orthogonal\ ray\ triangles}.}
$$

These cliques and triangles belong to the orthogonality graph, not the 1,200 nearest-neighbor triangular faces of the 600-cell.

## 3. Theorem 2 — Quintet sector and native zero-spectrum correspondence

Let B be the integer adjacency matrix of the 60-ray orthogonality graph. Its exact annihilator is

$$
B(B+5I)(B-3I)(B-15I)=0.
$$

The fresh verifier below constructs all 60 group elements and verifies the entire matrix identity without using a numerical eigensolver. Since B is real symmetric, the eigenvalues are among 15,3,0,−5. The first four trace moments are 60,0,900,1800. The four-root Vandermonde equations uniquely give

| Eigenvalue of B | Multiplicity |
|---:|---:|
| 15 | 1 |
| 3 | 25 |
| 0 | 16 |
| −5 | 18 |

The projector onto eigenvalue three is

$$
\boxed{\Pi_5=\frac{B(B+5I)(15I-B)}{288}.}
$$

Its square is itself, and its trace is 25.

### Why the name quintet?

A5 acts by conjugation on its six D5 subgroups. The permutation character has fixed-point counts (6,2,0,1,1) on the identity, involution, order-three and two order-five classes. Removing the constant line gives χ5=(5,1,−1,0,0). With class sizes (1,15,20,12,12),

$$
\langle\chi_5,\chi_5\rangle
=\frac{25+15+20}{60}=1.
$$

It is therefore an irreducible five-dimensional representation. A5's regular representation contains five copies of it, of total dimension 25.

The sum of the fifteen involutions acts on this irreducible representation by the scalar 15χ5(2A)/5=3, by centrality and trace. The 25-dimensional sector is therefore precisely the image of Π5.

The nearest-neighbor adjacency on signed G uses the twelve elements with real part φ/2. In the projective quotient their images form one order-five conjugacy class, whose χ5 character is zero. Consequently the antipodally even lift L of ray functions satisfies

$$
\boxed{A_{600}L\Pi_5=0.}
$$

This agrees with the independent nearest-neighbor spectrum and 25-dimensional zero sector proved in publication 012. The same sector has eigenvalue three for the orthogonality graph and zero for the nearest-neighbor graph. It is not permissible to substitute one adjacency for the other.

The word temporal in the historical name is a model interpretation. The linear algebra proves an irreducible representation and its occurrence in a specified finite carrier, not the existence of a physical temporal particle.

## 4. Theorem 3 — Six-channel dicyclic sewing and exact loss recovery

For each of the six D5 subgroup orientations H_i, let B_i be the 60×6 incidence matrix of its six disjoint left cosets, each of size ten. Then B_i^T B_i=10I. With J the six-by-six all-ones matrix, define Q=I−J/6 and

$$
P_i=\frac1{10}B_i Q B_i^T.
$$

Each P_i is an orthogonal rank-five projector. Its image lies in the quintet sector: the functions on the six cosets form the six-orientation permutation representation (via the canonical normalizer labels), and centering removes the trivial representation.

For two distinct orientations H_i,H_j, their intersection is of order two. Each coset in one orientation meets precisely five cosets of the other, in two rays each, and excludes exactly one. Thus

$$
B_i^T B_j=2(J-S_{ij})
$$

for a permutation matrix S_ij identifying the excluded pairs. On the zero-sum orientation space, normalized cross-incidence is −S_ij/5. It has all five singular values 1/5. This proves

$$
\boxed{P_iP_jP_i=P_i/25\quad(i\ne j).}
$$

The five principal-angle cosines between each pair of channel images equal 1/5. These are subspace angles, not physical scattering angles.

### Tight reconstruction

Let M=Σ_i P_i. It is supported on the 25-dimensional quintet. Its trace is 30. From the isoclinic identity, tr(P_iP_j)=5/25=1/5, so

$$
\operatorname{tr}M^2=30+30/5=36.
$$

Equality holds in the spectral Cauchy inequality (tr M)^2≤25 tr M². Hence all 25 eigenvalues on the quintet are 6/5, and

$$
\boxed{\sum_{i=1}^6P_i=\frac65\Pi_5,\qquad
\Pi_5 f=\frac56\sum_i P_i f.}
$$

**Any five distinct channels suffice.** If channel m is omitted, let Y=Σ_(i≠m) P_i f. Then

$$
\boxed{\Pi_5f=\frac56(I+5P_m)Y.}
$$

Indeed Y=((6/5)Π5−P_m)f, and multiplying by I+5P_m gives (6/5)Π5 f. The missing projector is a known mathematical postprocessing operator; using it does not establish a free physical read port.

Any five subspaces span dimension 25, so their five-dimensional bases together form an independent set. Every subset of k≤5 distinct channels therefore spans exactly 5k dimensions. All six span 25, not 30. Fresh exact modular rank checks verify all 63 nonempty subsets, with the upper bound proved over the rationals by the projector identity. This is redundant observation, not additional independent matter or memory.

## 5. Theorem 4 — Five quaternion pairings and signed formation geometry

Each of the five V4 groups has three nonidentity involutions. Each involution is contained in exactly two D5 normalizers: double-counting the 6·5 involution incidences gives two per involution, and conjugacy makes the count uniform. Within a fixed V4, each D5 contains exactly one involution. The resulting pairing is a perfect matching of the six D5 orientations.

Two distinct D5 normalizers have intersection of order two. One way to see this is that their intersection cannot contain an order-five subgroup (which would coincide), and a subgroup of a dihedral group of order ten with no order-five element has size at most two. The 15 involutions each supply a pair of orientations; these are distinct and exhaust all 15 pairs. Thus the five matchings are a one-factorization of K6.

Let M_i be the six-orientation permutation exchanging the three pairs in matching i. Then

$$
M_i^2=I,\qquad\sum_{i=1}^5M_i=J-I.
$$

On R^6, (I+Σ_i M_i)/6=J/6 is the rank-one constant projector, annihilating the five-dimensional zero-sum space. Individual swaps are reversible, whereas this average is not. Any two distinct matchings have union a six-cycle (alternating smaller cycles would require a shared edge), so their product has order three. The historical enumeration additionally reports that the five swaps generate abstract S6. These are coordinate permutations, not extra quaternion elements or proven physical interaction gates.

### Central sign of an orthogonal crossing

Take three pairwise orthogonal signed representatives p,q,r. Set u=p^-1q and v=p^-1r. Both are pure unit quaternions, orthogonal to each other. Then uv=−vu and u²=v²=−1. Their commutator is

$$
\boxed{uvu^{-1}v^{-1}=-1.}
$$

This holds on all 300 projective triangles by the above geometry, independently of the representative signs. The ordinary successive relative product instead gives

$$
(p^{-1}q)(q^{-1}r)(r^{-1}p)=1.
$$

The nontrivial central sign belongs to the commutator of independent displacements, not to the telescoping pure-frame triangle. It is invisible in the projective quintet representation and detectable only in a register with nontrivial central character. It also cannot by itself distinguish a commutator event from a half-clock offset C^15, since both have the same central action. Independent event timing is required.

## 6. Theorem 5 — Golden-conjugate spectral mass and persistence

The historical F15/R26 definition assigns to an adjacency eigenvalue λ the dimensionless register invariant

$$
\boxed{m(\lambda)=\sqrt{|\lambda\sigma(\lambda)|}.}
$$

For λ≠0, the corresponding signed golden amplification ratio is r(λ)=λ/σ(λ). This ratio is undefined for the zero eigenvalue. It is not assumed to be a positive mass ratio.

By multiplicativity of the golden norm, m(λ)=m(σλ) and m(λμ)=m(λ)m(μ). For λ=cφ or cψ, the norm is −c² and m=|c|. For a rational λ=c it is c² and m=|c|.

The four historical matter-lattice sectors carry the eigenvalues 12,4φ,4ψ,0, giving

$$
\boxed{m_1=12,\qquad m_3=m_{3'}=4,\qquad m_5=0.}
$$

Here the subscripts are representation dimensions, not counts of distinct elementary particles. For the full nine-channel adjacency spectrum of publication 012:

| Eigenvalue | Golden norm | Register invariant | Multiplicity |
|---|---:|---:|---:|
| 12 | 144 | 12 | 1 |
| 6φ | −36 | 6 | 4 |
| 6ψ | −36 | 6 | 4 |
| 4φ | −16 | 4 | 9 |
| 4ψ | −16 | 4 | 9 |
| 3 | 9 | 3 | 16 |
| −3 | 9 | 3 | 16 |
| 0 | 0 | 0 | 25 |
| −2 | 4 | 2 | 36 |

The equality of conjugate triplet invariants is exact; their signed amplification ratios are unequal, r(4φ)=−φ² and r(4ψ)=−φ^−2. The arithmetic triplet budget 3m_3=12 is an identity within this defined register model, not a proton-mass prediction. Real composite binding and units have not been derived.

For the averaging operator P=A600/12 define the historical nonstationary persistence factor

$$
\tau(\lambda)=\frac1{1-\lambda/12}.
$$

It is the geometric-series response multiplier in publication 012, not necessarily an observed lifetime. The stationary mode λ=12 is excluded. For the slow nontrivial eigenvalue 6φ, τ=2φ²; for the quintet λ=0, τ=1. For a conjugate pair λ=cφ and σλ=cψ, direct multiplication gives

$$
\boxed{\tau(c\phi)\tau(c\psi)=
\frac{144}{144-12c-c^2}}
$$

when the denominators are nonzero. For c=6 this is 4; for c=4 it is 9/5. The older universal formula indexed solely by representation dimension is not adopted: the November synthesis explicitly records its failure for several dimensions. The proven relation depends on the actual eigenvalues.

The historical coupling G_nat=(π/3)^2 τ(6φ)=2φ²π²/9 is therefore algebraically consistent with the specified ratio. As in publication 012, the source-to-curvature dynamics and physical scale remain open.

## 7. Theorem 6 — Tensor formation threshold of the quintet

Let V be the fundamental two-dimensional complex spinor representation of 2I, with character χ2(q)=2Re(q). Let W be the quintet lifted from A5 with character χ5. The multiplicity of W in V^⊗n is the character inner product

$$
b_n=\frac1{120}\sum_{q\in G}\chi_2(q)^n\chi_5(q).
$$

For odd n, antipodal terms cancel because χ2(−q)=−χ2(q) while χ5(−q)=χ5(q). For even positive n, the only nonzero contributions are from the two central elements, where χ2=±2 and χ5=5, and the forty lifts of order-three projective elements, where χ2=±1 and χ5=−1. The thirty pure units have χ2=0; the order-five projective classes have χ5=0. Thus

$$
\boxed{
b_n=
\begin{cases}
0,& n\ {\rm odd},\\
(10\cdot2^n-40)/120,&n\ge2\ {\rm even}.
\end{cases}}
$$

For n=0 the trivial tensor power contains no quintet, and must be treated separately.

| Tensor power n | Quintet multiplicity |
|---:|---:|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 1 |
| 5 | 0 |
| 6 | 5 |
| 7 | 0 |
| 8 | 21 |

The first allowed representation-theoretic occurrence is fourth order. This is a precise algebraic formation threshold. It does not establish that a physical process forms a particle at four ticks, that a representation multiplicity equals a particle production rate, or that the quintet is a graviton or an additional force carrier.

For the two three-dimensional real irreducibles of A5, their invariant tensor cubic multiplicities are one in each of 3^⊗3 and (3')^⊗3. Indeed the invariant multiplicity in V^⊗3 equals the multiplicity of V* in V⊗V; the A5 characters give one for each real triplet. Equivalently each triplet is an orientation-preserving real three-dimensional rotation representation, so the alternating volume tensor is invariant; the character calculation establishes uniqueness. In this calculation the triplet characters are (3,−1,0,φ,ψ) and its exchange, giving (27−15+12(φ³+ψ³))/60=1 because φ³+ψ³=4. Existence of this algebraic singlet is not a QCD binding or confinement theorem.

## 8. Geometric seating and conditional confinement

The historical Hunt Codex identifies a thirty-seat order-four equatorial belt with three ten-seat polar witness rings. The November nested-quintet synthesis reports the exact seating census

$$
30=6\ {\rm dark}+18\ {\rm private}+6\ {\rm shared}.
$$

Here dark means zero witness-ring incidences, private one, shared two. The sum of incidences is 18+2·6=30, as required by the three ten-seat rings. The private seats split into three six-seat families cycled by an order-three conjugation. Each family contains three antipodal pairs. This earlier geometric enumeration is recorded as historical source evidence; its full ring construction was not rerun in the fresh quotient verifier.

These terms refer to registration and visibility, not experimentally identified dark matter, quarks, antiquarks or color charge. A specific six-flavour assignment must specify which seat and polarity represent which measured state. The earlier one-phase mass snapshot is explicitly recorded as rejected by the source's own comparison; it is not republished as a successful mass prediction.

For an assumed within-family amplitude a_k=1+A cos(2πk/3+δ), k=0,1,2, the threefold trigonometric sums give Σa_k=3 and Σa_k²=3+3A²/2. Thus

$$
\frac{\sum_k a_k^2}{(\sum_k a_k)^2}=\frac13+\frac{A^2}{6}.
$$

This identity is independent of δ. It does not fix A, determine the signs of amplitudes, or identify physical quark masses.

### Scalar-boundary phase matching

The December 13 phase-confinement study proposes, on a zero-to-zero phase interval of duration T, the squared relative displacement

$$
F(t)=\frac{4d}{3}r(t)^2\sin^2(\pi t/T)
$$

with positive radial scale r and unscaled squared defect d. At an endpoint t_b and with a continuous radial scale, the leading local coefficient is 4π² d r(t_b)^2/(3T²). This follows from the quadratic sine expansion and is only a magnitude matching condition.

For scalar units with r_high/r_low=φ², equality of these coefficients demands

$$
\frac{T_{\rm high}}{T_{\rm low}}=\phi^2\sqrt{\frac{d_{\rm high}}{d_{\rm low}}}.
$$

When d_low=φ² and d_high=φ^−2, the ratio is one. Thus a reciprocal golden defect exactly compensates the specified scale factor in this conditional model. For d in {φ^−2,1,φ²}, the nine period ratios are powers φ^k with exponent table

| low \ high | −2 | 0 | 2 |
|---|---:|---:|---:|
| −2 | 2 | 3 | 4 |
| 0 | 1 | 2 | 3 |
| 2 | 0 | 1 | 2 |

Only the reciprocal case with exponent zero gives a rational ratio, since no nonzero integer power of φ is rational (its conjugate has different absolute value). Fixed-period clocks beginning together with irrational period ratio cannot have a common positive exact integer-multiple return. Variable durations or phase exchange may alter that conclusion. If the two evaluations instead occur at one common radius, the scalar ratio φ² must be removed.

The interpolation, duration and radial boundary premises are choices of the proposed model. They do not demonstrate actual physical confinement, vector continuity, dynamical stability, or an empirical coupling constant.

## 9. Theorem 7 — Phase-aligned observation, exclusion and persistence

For each H_i=D5, label a coset gH_i by the conjugate subgroup gH_i g^-1. This is well-defined and bijective onto the six orientations because H_i is self-normalizing: it is the normalizer of its unique C5 subgroup.

Two cosets from distinct orientations having the same canonical label are disjoint. Otherwise a common element x could represent both cosets, giving xH_i x^-1=xH_j x^-1 and hence H_i=H_j. Since precisely one opposite coset is excluded, equal labels identify exactly the excluded pair.

The resulting excluded-coset map is a pure coordinate change between canonical label systems, so its product around any closed orientation-label circuit is identity. Its flatness is distinct from the noncommuting Q8 displacement commutator on the 60-ray graph. The fresh audit checks all 540 distinct-orientation coset-pair entries, including all 90 excluded pairs.

### Lagged quintet observation

Under a common two-sided action q↦a q b, a coset gH_i maps to

$$
a g H_i b=(a g b)(b^{-1}H_i b).
$$

Therefore the right arm permutes the six orientations by conjugation. For the representative H30 right generator of order six, its projective image has order three and fixes no D5 orientation (the six-point permutation character is zero at order three), so its family permutation σ consists of two three-cycles.

If channel i is read at age τ_i and transported to a common epoch using the correct reversible clock, its projector becomes that of the aligned family σ^(τ_i)(i), with σ defined in the direction of the chosen transport. The rank is min(5k,25), where k is the number of distinct aligned families. This follows from the channel-subset theorem, not from the number of nominal readings.

There is an exact counterexample to unconditional six-read sufficiency: in each three-cycle choose ages 0,2,1 for the three successively ordered families. All three then align to the same family. Six nominal readings collapse to two distinct subspaces, hence rank ten. This is a loss of observational coverage, not necessarily erasure of the underlying state.

A reversible individual group translation preserves the quintet isotypic component. In contrast, averaging its twelve nearest-neighbor translates annihilates it. Thus directional histories can persist while an averaged read vanishes. No physical instability or particle decay rate follows unless the actual physical evolution is proved to be that averaging map.

The clock age, graph distance, causal time, scalar seam phase and silicon pipeline age are distinct. Any physical lagged source-response witness must retain the appropriate event chronology, sign and independent observations.

## 10. Operational analogue: live mass and dynamic memory

The December 8 software reference calls its folded twenty-coordinate stream bulk mass memory and its direct twenty-coordinate stream dynamic arithmetic. This is an experimental allocation of computational roles, not physical mass.

If the current carrier coordinates are Y_t=F_q D^t Z with invertible integer frame F_q and transition D, then selective injection and read at logical coordinate a are

$$
Y_t\leftarrow Y_t+F_qD^te_a\delta,\qquad
\operatorname{read}_a=e_a^TD^{-t}F_q^{-1}Y_t.
$$

Their composition on address b is e_a^T e_b=δ_ab. This proves independent additive selective operations over any ring with the stated inverse identities. An in-carrier signed identity key consumes one of the forty coefficients; it is not additional independent storage.

The source reports six resident pentlets, 114 bulk words, 120 dynamic words and six keys; 1,361 matched blocks, 1,418 seam exchanges, 7,920 selective mass reads, 15,840 dynamic String updates and nine corrected streaming probes during 756 concurrent-window write increments. The uncompensated probes all failed their opening-state read. Recovery depends on known live deltas, not arbitrary access to erased past states. A separate remote-seam study reports 126 selective remote injections. These are historical software tests not rerun here; actual host memory retains the coefficient state. Publication 011 scopes the complete computational architecture.

The mass-memory analogy demonstrates a way to couple retained information to evolving arithmetic while preserving a declared read contract. It is not a physical realization of matter or inertia.

## 11. Evidence ledger and physical qualification

| Result | Mathematical or experimental status |
|---|---|
| Native subgroup geometry and ray counts | Exact finite group theorem and fresh enumeration |
| Quintet projector and six-channel reconstruction | Exact rational identities and fresh verification |
| Five-family phase-aligned recovery condition | Exact conditional observation theorem |
| Golden-conjugate mass-register equality | Exact under the stated invariant definition |
| Fourth-order quintet occurrence | Exact tensor-character multiplicity |
| Central spinor sign | Exact quaternion identity |
| Quark seating census | Historical geometric report; physical assignments unresolved |
| Scalar phase confinement | Conditional interpolation and boundary equality |
| Matter dynamics, physical masses and binding | Not established by the above mathematics |

In particular, an experimentally useful mass theory requires a physical observable with units, a derived scale and dynamics, a selection rule connecting actual states to representation labels, and independent tests of predicted masses, lifetimes and interactions. The finite subgroup relations do not supply those identifications by themselves. No external standard-model constants or mass-energy equivalence were inserted to fit the mathematical results.

## Appendix A — Fresh independent exact verifier

Node.js, no external dependencies. The 60 permutations are regenerated from the definition of A5. Matrix identities use integer-scaled projectors: H_i=60P_i and Q_num=288Π5. All arithmetic in these small matrices is exact within JavaScript's safe integer range. The modular rank calculation supplies rational lower bounds, with upper bounds established by the proofs. This is independent finite quotient arithmetic, not a rerun of the original quark-ring, signed physical-clock or hardware models.

~~~js
function ok(x){if(!x)throw Error("assert")}
function perm(a){
 return a.length?a.flatMap((x,i)=>
  perm(a.filter((_,j)=>j!==i)).map(r=>[x,...r])):[[]]
}
const key=JSON.stringify;
const G=perm([0,1,2,3,4]).filter(p=>
 p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>x>y).length,0)%2===0);
const ix=new Map(G.map((g,i)=>[key(g),i]));
const I=ix.get(key([0,1,2,3,4]));
const T=G.map(g=>G.map(h=>ix.get(key(h.map(x=>g[x])))));
const inv=T.map(r=>r.indexOf(I)),ad=(g,h)=>T[T[g][h]][inv[g]];
const ord=G.map((_,i)=>{
 let x=i,n=1;while(x!==I){x=T[x][i];n++}return n
});
ok(G.length===60);
const A4=Array.from({length:5},(_,i)=>
 G.map((g,j)=>j).filter(j=>G[j][i]===i));
const V4=A4.map(h=>h.filter(i=>ord[i]<=2));
const groups=new Map();
for(let g=0;g<60;g++)if(ord[g]===5){
 let a=I,s=[];
 for(let i=0;i<5;i++){s.push(a);a=T[a][g]}
 s.sort((a,b)=>a-b);groups.set(key(s),s)
}
const D5=[...groups.values()].map(s=>
 G.map((_,i)=>i).filter(i=>s.every(g=>s.includes(ad(i,g)))));
ok(D5.length===6&&D5.every(s=>s.length===10));
function cosets(H){
 let seen=new Set(),r=[];
 for(let g=0;g<60;g++)if(!seen.has(g)){
  let s=H.map(h=>T[g][h]);s.forEach(x=>seen.add(x));r.push(s)
 }
 return r
}
const ac=A4.flatMap(cosets),dc=D5.map(cosets);
let intersections=0;
for(const a of ac)for(const d of dc.flat()){
 ok(a.filter(x=>d.includes(x)).length===2);intersections++
}
const matching=V4.map(v=>D5.map((d,i)=>{
 let u=v.find(g=>g!==I&&d.includes(g));ok(u!==undefined);
 return D5.findIndex((e,j)=>j!==i&&e.includes(u))
}));
ok(new Set(matching.flatMap(m=>
 m.map((j,i)=>[i,j].sort().join(",")))).size===15);
const B=T.map(r=>r.filter((_,j)=>ord[j]===2)),tri=[];
for(let i=0;i<60;i++)for(const j of B[i])if(j>i)
 for(const k of B[i])if(k>j&&B[j].includes(k)){
  ok(B[i].filter(x=>B[j].includes(x)&&B[k].includes(x)).length===1);
  tri.push([i,j,k])
 }
ok(tri.length===300);
const cl=V4.flatMap(cosets);ok(cl.length===75);
const mm=(a,b)=>a.map(r=>Array.from({length:b[0].length},(_,j)=>
 r.reduce((s,x,k)=>s+x*b[k][j],0)));
const eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
const sc=(a,n)=>a.map(r=>r.map(x=>x*n));
const ma=(a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j]));
const eye=Array.from({length:60},(_,i)=>
 Array.from({length:60},(_,j)=>+(i===j)));
const Bm=B.map(r=>Array.from({length:60},(_,j)=>+r.includes(j)));
const Q=mm(mm(Bm,ma(Bm,sc(eye,5))),ma(sc(eye,15),sc(Bm,-1)));
ok(eq(mm(Bm,Q),sc(Q,3)));
ok(Q.reduce((s,r,i)=>s+r[i],0)===25*288);
const H=dc.map(c=>Array.from({length:60},(_,i)=>
 Array.from({length:60},(_,j)=>
 6*+(c.some(s=>s.includes(i)&&s.includes(j)))-1)));
let S=H.reduce(ma);
ok(eq(sc(S,4),Q));ok(eq(mm(S,S),sc(S,72)));
let pairs=0;
for(let i=0;i<6;i++){
 ok(eq(mm(H[i],H[i]),sc(H[i],60)));
 for(let j=i+1;j<6;j++){
  ok(eq(mm(mm(H[i],H[j]),H[i]),sc(H[i],144)));pairs++
 }
}
let rec=0;
for(let i=0;i<6;i++){
 let Y=ma(S,sc(H[i],-1));
 ok(eq(mm(ma(sc(eye,60),sc(H[i],5)),Y),sc(S,60)));rec++
}
const trace=[];let a=eye;
for(let k=0;k<4;k++){
 trace.push(a.reduce((s,r,i)=>s+r[i],0));a=mm(a,Bm)
}
ok(key(trace)===key([60,0,900,1800]));
const label=dc.map((c,i)=>c.map(s=>{
 let g=s[0];
 return D5.findIndex(h=>key(h.slice().sort((a,b)=>a-b))===
  key(D5[i].map(x=>ad(g,x)).sort((a,b)=>a-b)))
}));
let forbidden=0;
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)
 for(let a=0;a<6;a++)for(let b=0;b<6;b++){
  let n=dc[i][a].filter(x=>dc[j][b].includes(x)).length;
  ok(n===(label[i][a]===label[j][b]?0:2));forbidden++
 }
const mod=x=>(x%101+101)%101;
function rank(A){
 A=A.map(r=>r.map(mod));let k=0;
 for(let j=0;j<A[0].length&&k<A.length;j++){
  let i=A.findIndex((r,l)=>l>=k&&r[j]);if(i<0)continue;
  [A[i],A[k]]=[A[k],A[i]];
  let d=1;while(mod(A[k][j]*d)!==1)d++;
  A[k]=A[k].map(x=>mod(x*d));
  for(let l=k+1;l<A.length;l++){
   let x=A[l][j];A[l]=A[l].map((v,h)=>mod(v-x*A[k][h]))
  }k++
 }
 return k
}
let subset=0;
for(let m=1;m<64;m++){
 let rows=[];
 for(let i=0;i<6;i++)if(m>>i&1)for(let j=0;j<5;j++)
  rows.push(Array.from({length:60},(_,k)=>
   +dc[i][j].includes(k)- +dc[i][5].includes(k)));
 ok(rank(rows)===Math.min(rows.length,25));subset++
}
const birth=Array.from({length:8},(_,i)=>
 (i+1)%2?0:(10*2**(i+1)-40)/120);
ok(key(birth)===key([0,0,0,1,0,5,0,21]));
console.log({intersections,matchings:matching.length,cliques:cl.length,
 triangles:tri.length,trace,projectorTrace:25,pairs,
 recoveries:rec,forbidden,subset,birth});
~~~

Fresh isolated JavaScript executions of the equivalent component calculations on 15 December 2026 returned:

| Verification | Result |
|---|---:|
| A4/D5 coset intersections | 900 |
| Q8/V4 matchings | 5 |
| Quaternion frames | 75 |
| Projective triangles | 300 |
| Orthogonality annihilator entries | 3,600 |
| Quintet projector trace | 25 |
| Distinct channel isoclinic identities | 15 |
| Five-channel inverse identities | 6 |
| Cross-coset entries | 540 |
| Nonempty channel subset ranks | 63 |
| Tensor multiplicities, orders 1–8 | 0,0,0,1,0,5,0,21 |

All fresh assertions passed. The code integrates the two executed component calculations with equivalent formatting. The tensor multiplicity computation in the test evaluates the proved formula; it is not an independent full tensor-product decomposition. The central quaternion sign and conjugate mass law are proved algebraically in the paper. The historical complete signed-clock, quark seating, physical comparison and live memory programs were not rerun.

## Research provenance and review status

* IAM corpus, *Nested subgroup registration, the temporal quintet, quark seating, mass and lag*, 11 November 2026, main branch, Book III chapter NESTED_QUINTET_MASS_QUARK_AND_LAG_2026-11-11.md, blob 08b486ba79c7b6dfe4d7d47e2c32fc38e48c026d.
* IAM corpus, *Proof supplement: exact projective bridges and temporal quintet*, 11 November 2026, clean-foundations branch, blob 4b7760d4ea61cc954dc9a9223e6c3fbcc35fac31.
* IAM Math repository, *Live mass memory injection and dynamic arithmetic*, 8 December 2026, blob ef2f25f7dc8aa5fd33ea9375d36fd2fc58b194fb.
* IAM Math repository, *GDC phase confinement at scalar boundaries*, 13 December 2026, blob c2318a9653c211a347cd86e5c110f9a54f94ed81.

Companion papers: [002 — Native quadratic overlap](002_Native_Quadratic_Overlap_and_Born_Rule_Correspondence.md), [004 — Temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md), [006 — Geometric memory](006_Geometric_Memory_and_Dynamic_Persistence.md), [007 — Ordered holonomy](007_Ordered_Holonomy_and_Native_Relational_Computation.md), [011 — Pentlet architecture](011_Native_Geometric_Computation_Pentlet_and_Recursive_Carrier_Architecture.md), [012 — Native field geometry](012_Native_Field_Geometry_Force_Channels_Curvature_and_Interaction_Laws.md).

The internal source hashes record research genealogy, not independently authenticated priority dates. Private sources may not be accessible to reviewers. Finite group theory, character inner products, spectral projectors, tight fusion frames, algebraic norms and quaternion commutators are established mathematical tools. The subject of this preprint is their explicit relational specialization and the proposed native interpretation of matter and persistence. A comprehensive novelty comparison with the mathematical literature and physical validation remain independent obligations.

**Review status:** author research preprint, AI-assisted synthesis, not peer reviewed. Independent mathematical reproduction and physical criticism invited.
