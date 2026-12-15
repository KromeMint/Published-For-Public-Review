# Native Relativity and Astrophysics: Temporal Geometry, Scalar Horizons and Cosmological Structure

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 016 · Version 1.0 · 15 December 2026**

## Abstract

We examine the relativity and astrophysics bridge of the Prime Framework by separating signed carrier chronology, finite propagation, golden scaling, observer transformations and cosmological constitutive hypotheses. The golden integer ring supplies an exact discrete Lorentz-like boost subgroup: arithmetic inverse scale yields the hyperbolic invariant and Fibonacci/Lucas rapidity skeleton. Positive two-channel aggregation reproduces the one-dimensional relativistic center-of-momentum velocity formula when its weights are identified with rest-frame momentum-scale weights. We resolve an algebraic ambiguity between arithmetic inverse scale and golden field conjugation: coordinatewise conjugation maps the icosian carrier to its mirror, not to its within-carrier inverse. A fresh exact certificate verifies every coordinate permutation and 1,028 golden boost identities through 256 hops. The one-hop adjacency propagation cone has diameter five; all 120 origins have shell census (1,12,32,42,32,1). This finite propagation theorem is distinguished from the order-thirty arithmetic clock, spectral relaxation and a physical light cone. We reconstruct the historical standing-lag cosmological formulas and retain the rejected scalar-clock expansion hypothesis. Neither a spacetime metric, physical horizon, universal speed, gravitational field equation nor observationally validated cosmology follows from the finite geometry alone.

## 1. Scope and native objects

Let φ=(1+√5)/2 and ψ=1−φ, so φ²=φ+1, φψ=−1 and φ⁻¹=φ−1. Write R=Z[φ], with coefficient pair (a,b) denoting a+bφ. Its arithmetic and conjugation are

$$
(a,b)(c,d)=(ac+bd,ad+bc+bd),\quad
\sigma(a,b)=(a+b,-b),\quad N(a,b)=a^2+ab-b^2.
$$

The carrier G is the group of 120 unit Hamilton quaternions of the regular 600-cell: eight signed coordinate axes, sixteen independent sign choices of (1,1,1,1)/2, and ninety-six even permutations of (0,±1,±φ,±(φ−1))/2. Quaternion inversion of a unit is its Hamilton conjugate. Define g(p,q)=Re(p⁻¹q).

The nearest-neighbor graph has adjacency A with A_pq=1 exactly when g(p,q)=φ/2. The normalized walk is P=A/12. Its stationary distribution is uniform on 120 vertices and its absolute nonstationary contraction factor is r=φ/2. These results and the exact nine-class response kernel are established in preprints 012 and 015.

The representative arithmetic clock is

$$
C(q)=a q b,\qquad
a=(-\phi+j+(\phi-1)k)/2,\qquad b=(1+i+j+k)/2.
$$

The left generator has order five, the right generator order six. Thus C¹⁵(q)=−q and C³⁰(q)=q. Every nonzero quaternion has minimum signed period thirty: if a^n q b^n=q, then a^n and b^−n are conjugate, so their common order divides both five and six. Both are identity, which requires thirty to divide n. The same argument with a possible central sign gives projective period fifteen.

C is a reversible isometry; P is a noninvertible averaging map. Neither is identified silently with the other or with a physical time coordinate.

This paper follows the Book VII and Bridge VI scope, the September/October boost-sector record, the historical F16/F17 equations and the cosmology working-hypothesis sidecar. These are research sources, not independently validated physical laws. The original DOCX cosmology manuscript was not independently compared against the extracted sidecar, and the full later revision-7 field-equation manuscript is not reconstructed in this release. No mass-energy equivalence is invoked.

## 2. Theorem 1 — Golden scale hops and the exact boost subgroup

Define a two-coordinate Lorentz-like space with dimensionless coordinates (T,X) and null coordinates U=T+X, V=T−X. This is a declared mathematical representation, not yet a map from physical IAM events to spacetime. For integer n define

$$
U'= \phi^n U,\qquad V'=\phi^{-n}V.
$$

Since φ is a unit of R, these operations are exact golden coefficient shifts, including negative n. In particular,

$$
UV=T^2-X^2=U'V'.
$$

Put η=ln φ and

$$
\Gamma_n=(\phi^n+\phi^{-n})/2,\qquad
S_n=(\phi^n-\phi^{-n})/2.
$$

Then the corresponding matrix is

$$
B_n=\begin{pmatrix}\Gamma_n&S_n\\S_n&\Gamma_n\end{pmatrix}.
$$

It obeys

$$
\boxed{\Gamma_n^2-S_n^2=1,\quad B_nB_m=B_{n+m},\quad B_n^{-1}=B_{-n}.}
$$

**Proof.** The null-coordinate transformations are diagonal and multiply by reciprocal factors. Their composition adds integer exponents. Returning to (T,X) gives the displayed matrix and the product identity. QED.

The positive timelike cone U>0,V>0 is preserved. Its dimensionless slope is

$$
\beta_n=S_n/\Gamma_n=\tanh(n\eta),\qquad
\Gamma_n=\cosh(n\eta)=1/\sqrt{1-\beta_n^2}.
$$

These are exactly the algebraic formulas of a collinear Lorentz boost of rapidity nη, with the sign convention fixed by the displayed matrix. The discrete subgroup alone does not prove that physical rapidities must be quantized or that a scale rung is a measured boost.

### Fibonacci and Lucas closure

Let F₀=0,F₁=1 and L₀=2,L₁=1, with both sequences following the Fibonacci addition recurrence. Binet's identities follow because φ and ψ solve X²−X−1=0:

$$
F_n=\frac{\phi^n-\psi^n}{\sqrt5},\qquad L_n=\phi^n+\psi^n.
$$

As ψ^n=(−1)^nφ^−n,

| Parity | 2Γ_n | 2S_n |
|---|---|---|
| even | L_n | √5 F_n |
| odd | √5 F_n | L_n |

For the first two nontrivial hops Γ₁=√5/2 and Γ₂=3/2, with β₁=1/√5 and β₂=√5/3. At seven hops 2S₇=L₇=29 exactly. The number 29 is an arithmetic consequence of this recurrence; identifying it with a physical lag clock requires a separate map.

Composition gives the usual dimensionless velocity law

$$
\beta_{n+m}=\frac{\beta_n+\beta_m}{1+\beta_n\beta_m}.
$$

The proof uses only golden powers and reciprocals. Division by a general nonzero denominator is a readout operation; it can be certified by comparisons rather than asserted to disappear.

A single integer-hop trajectory has discrete rapidities and limiting slopes ±1, not a continuum of individual boosts. A continuum of effective slopes may arise through the aggregation model below, or through an independently supplied real-rapidity extension. Those are not the same construction.

## 3. Theorem 2 — Positive two-channel aggregation and the arithmetic-mean boundary

For a finite collection of scale hops n_j and nonnegative weights w_j, not all zero, define the forward and reciprocal channels

$$
F=\sum_j w_j\phi^{n_j},\qquad G=\sum_j w_j\phi^{-n_j}.
$$

Both are positive. Define the aggregate slope

$$
\boxed{\beta_*=\frac{F-G}{F+G}
=\frac{\sum_j w_j S_{n_j}}{\sum_j w_j\Gamma_{n_j}}.}
$$

The second equality follows by adding and subtracting the two channels. In particular,

$$
\beta_*=\frac{\sum_j w_j\Gamma_{n_j}\beta_{n_j}}{\sum_j w_j\Gamma_{n_j}},
$$

so β_* lies between the smallest and largest constituent slopes and has absolute value strictly less than one.

If the weights are identified with positive rest-frame momentum-scale coefficients, the formula is precisely the collinear center-of-momentum slope of a sum of timelike vectors in special relativity. This is an algebraic correspondence with a stated physical identification, not a derivation of that identification or of mass-energy equivalence.

A common integer scale shift k takes (F,G) to (φ^k F,φ^−k G) and therefore transforms β_* by the same composition rule as the individual slopes. The total quadratic invariant is

$$
M_*^2=FG=\sum_jw_j^2+2\sum_{i<j}w_iw_j\cosh((n_i-n_j)\eta).
$$

Thus M_*≥Σw_j, with equality precisely when all positively weighted constituents have the same hop. This is an invariant of the two-channel representation; it is not asserted to be a measured composite mass or binding energy.

The arithmetic mean of constituent rapidities is not in general the effective rapidity of this aggregate. For weights (5,3,2) at hops (0,1,3), the mean-hop prescription gives tanh(0.9η), approximately 0.4079, while the reciprocal braid gives approximately 0.4288. The September record correctly retired the unconditional arithmetic-mean identification.

For any target β in (−1,1), choose two adjacent integer-hop slopes bracketing it. Positive real weights realize β by the displayed convex combination. Rational positive weight ratios approximate those weights arbitrarily closely, and clearing denominators gives integer constituent counts. The possible finite integer-count aggregates are therefore dense in (−1,1), but not equal to every real number there. Density of aggregate slopes is not a proof that every constituent has a continuous physical rapidity.

## 4. Theorem 3 — Golden conjugation is not the arithmetic inverse or spinor sign

For a scalar golden power, the distinction is exact:

$$
\phi^{-n}=(\phi^{-1})^n,\qquad
\sigma(\phi^n)=\psi^n=(-1)^n\phi^{-n}.
$$

For a unit quaternion q, inversion is q⁻¹=q̄. The golden field automorphism σ acts on its four coefficients, not on its imaginary quaternion basis.

**Carrier theorem.** Coordinatewise σ maps the 120-vertex carrier to its opposite-chirality coordinate realization. Their intersection consists of the 24 φ-free Hurwitz units. Applying any odd coordinate permutation after σ maps the image back onto the original carrier; no even coordinate permutation does so.

**Proof.** The axes and sixteen half-unit vertices have rational coordinates and are fixed. In the remaining family, σ exchanges the positions occupied by φ and φ−1 up to signs, since σ(φ)=−(φ−1), σ(φ−1)=−φ. These two distinct magnitudes are exchanged by one transposition. Because the nonzero signs are independent, the transformed family is exactly the odd-permutation family. Distinct absolute coordinate values force the parity of the permutation. The two families are disjoint. Composing with an odd permutation returns the original even family; an even permutation does not. QED.

The fresh verifier checks the 24-element intersection and all 24 possible coordinate permutations. A coordinate permutation restoring the set is not automatically a multiplication-preserving group automorphism; for example swapping two imaginary axes is orientation reversing and reverses the quaternion cross-product term. No such group-automorphism claim is needed for the carrier-set theorem.

The spinor central sign is the action of −1 on a specified representation of 2I. It is not a sign on a scalar field coefficient. In the regular representation, the even and odd antipodal sectors each have dimension sixty, because each of sixty antipodal pairs contributes one symmetric and one antisymmetric basis combination. This also explains why an irrep's even dimension is not sufficient evidence of a spinorial central character: A5 has a four-dimensional vectorial representation.

The October boost audit additionally reports that chirality-corrected Galois transport exchanges the two two-dimensional and two three-dimensional golden-conjugate isotypic sectors rather than supplying a uniform sign within each. That full eigenspace audit was not rerun here. The exact coordinate-set theorem above is independently reproduced.

### Consequence for the boost fork

The alternative channel G_σ=Σw_j ψ^{n_j} is not a positive reciprocal channel for arbitrary constituent populations. A single constituent at n=1 has F=φ, G_σ=ψ<0, giving

$$
\frac{F-G_\sigma}{F+G_\sigma}=\sqrt5>1.
$$

This counterexample rules out the unrestricted signed-conjugate branch as a future-timelike Lorentz-like aggregate slope. For even hops it coincides with the reciprocal channel. A signed Galois channel may still be a distinct algebraic observable; its physical interpretation and causal bounds would need to be supplied separately.

The historical October note left the actual physical boost-generator selection open, while disproving the proposed cross-map between Galois sign and central spinor sign. This paper closes the algebraic positivity condition for the stated boost representation, not the physical identification of the boost generator. The distinction must remain explicit.

## 5. Theorem 4 — Native causal support, finite horizon and clock independence

Let d(p,q) be shortest-path distance on the nearest-neighbor graph. A local one-hop update at a vertex may depend only on its own state and neighboring states at the preceding step. Iteration implies that any dependence on an initial site q at time n is confined to sites p with d(p,q)≤n.

**Proof.** At n=0 a site depends on itself. Suppose all dependencies at step n have distance at most n. At step n+1 the new dependencies lie either at the same site or at a neighbor of a site with such a dependency. The triangle inequality for graph distance increases the bound by at most one. Induction proves the claim. QED.

For the pure adjacency update, (A^n)_pq counts length-n walks from q to p, by induction on n and matrix multiplication. Thus positivity implies d≤n. If waits are allowed, (I+A)^n has positive entry precisely when d≤n: extend a shortest path by waits. For the graph at hand, the fresh verifier also verifies the exact no-wait support through n=5 (at n=1 the origin is excluded; for n≥2 the ball is filled). The proof of the causal bound does not require this extra empirical support property.

The finite carrier has exact shell census

| Hop distance | Population |
|---:|---:|
| 0 | 1 |
| 1 | 12 |
| 2 | 32 |
| 3 | 42 |
| 4 | 32 |
| 5 | 1 |

Every origin has this census. The last site is the antipode; the verifier explicitly checks it. The diameter is five. Therefore the finite causal support reaches the entire connected carrier after five one-hop steps when waits are admitted. This is a finite graph reachability result, not a permanent event horizon. No pair of sites is indefinitely causally disconnected under this rule.

The signed arithmetic clock C is a different map: C¹⁵=−I and C³⁰=I, and the earlier mechanics audit found no tick image to be a nearest neighbor. Hence five causal hops cannot be called five C-ticks without supplying an additional propagation scheduler. The historical cosmology sidecar described a 30-hop sign inversion and a 60-hop return; those numbers are not the representative C-clock's signed period. A different transit operator would need to be specified and proved before that description is adopted.

If a physical spacing ℓ and a physical local-step duration τ were independently assigned, the graph bound would give a maximal path speed ℓ/τ in that assigned path metric. A physically measured invariant limiting speed, isotropic continuum light cone, or observer-independent time dilation requires a map from this discrete causal system to spacetime, not just a unit conversion.

### Scalar horizons are conditional

One possible extension assigns ℓ_j=ℓ₀φ^j and τ_j=τ₀φ^j at rung j. Then ℓ_j/τ_j is constant. This follows from equal-degree scaling, and is not forced by the golden ring alone. For a route traversing an unbounded descending hierarchy with ℓ_j=ℓ₀φ^−j and τ_j=τ₀φ^−j, j≥0, geometric-series sums give finite total assigned length and time. Traversing an ascending hierarchy instead gives divergent sums. Neither construction proves that such infinite routes exist physically or are traversable at their limiting endpoint. A scalar accumulation boundary, finite graph diameter and a relativistic event horizon are three different concepts.

## 6. Theorem 5 — Spectral persistence and the standing-lag cascade

Let P=A/12. The exact spectrum of A is 12,6φ,6ψ,4φ,4ψ,3,−3,0,−2 with multiplicities 1,4,4,9,9,16,16,25,36 respectively. On the mean-zero space, P has spectral norm r=φ/2<1. Therefore

$$
\|P^n x\|_2\le r^n\|x\|_2,\qquad \gamma=1-r=\frac1{2\phi^2}.
$$

This is a sharp inequality for an averaging process, not an equality for every mode or an equation for cosmological photon energy. An invertible carrier permutation preserves the Euclidean norm and cannot itself produce the above strict contraction on a nonzero mean-zero mode.

For positive integer rung k, define the historical survival factor

$$
\boxed{\zeta^{(k)}=\sum_{n=0}^\infty r^{kn}=\frac1{1-r^k}.}
$$

The finite truncation through n=N has exact omitted tail r^{k(N+1)}/(1−r^k). In a linear forced model x_(m+1)=P^k x_m+s with mean-zero s, the stationary response is x_*=(I−P^k)^−1s, and its norm is bounded by ζ^(k)||s||. Equality for a nonzero source along the r-eigenmode follows by summing the scalar recurrence. A generic source is a mixture of spectral modes, so a scalar ζ factor is not its complete response.

The source's tetrahedral deficit and lean are

$$
\epsilon=2\pi-5\arccos(1/3),\qquad \xi=\tfrac12\arccos(1/3).
$$

The identity δ_nat=4π/15−ξ=π/15+ε/10 follows by substitution. The historical F16 standing-lag correction defines

$$
\boxed{\varsigma=\frac{\epsilon}{864\phi^2}\zeta^{(30)},\quad
\delta=\delta_{\rm nat}-\varsigma.}
$$

The denominator 864φ² and the coupling of the deficit to that particular mode are source-model definitions. The geometric-series resummation is exact given those premises; it does not independently derive the injection strength, the physical phase or a stochastic primordial perturbation spectrum.

A useful distinction for anti-collapse arguments: if a permutation C commutes with P, then CP is still a contraction on the mean-zero space, since C is an isometry. Iterating CP cannot sustain a nonzero mean-zero mode when the P factor has a strict spectral gap. In fact this contraction bound does not require commutation. A unit-modulus oscillation requires a sector not subjected to the strictly contracting factor, a forcing mechanism, or a different update. A directed periodic clock alone does not prove persistent probability current in a dissipative physical system.

## 7. Theorem 6 — Cosmological consistency relations and cross-lock

The historical July F17 source proposes the dimensionless quantities

$$
\boxed{\sqrt{A_s}=r\varsigma,\qquad
n_s=1-\frac{2\ln(120/119)}{\ln\phi},\qquad
\Omega_m=\frac13.}
$$

Under these explicit identifications, substitution gives

$$
A_s=\frac{\epsilon^2}{4\cdot864^2\phi^2(1-r^{30})^2}.
$$

Also the phase correction and amplitude satisfy the exact relation

$$
\boxed{\sqrt{A_s}=r(\delta_{\rm nat}-\delta).}
$$

Thus the two quantities share one source-model dose: they cannot be independently tuned within this version without breaking the relation. If δ were measured in the relevant physical construction and δ_nat independently fixed, the model predicts a corresponding amplitude, and conversely. This is a conditional cross-sector prediction, not a proof that either physical observable is identified correctly.

Fresh numerical evaluation of these source formulas gives:

| Quantity | Value |
|---|---:|
| ζ^(30) | 1.0017357313303912 |
| standing lag ς | 0.0000568577044221904 |
| √A_s | 0.0000459988491386996 |
| A_s | 2.11589412208485×10⁻⁹ |
| n_s | 0.9652200996121403 |
| Ω_m | 1/3 |

These readouts use standard floating-point logarithms and trigonometry. They are not independently certified intervals or fresh fits to observational data. The source's historical Planck amplitude comparison and quoted significance levels are not upgraded into present-day observational claims. The definitions of A_s and n_s in physical cosmology require a primordial perturbation field, a pivot scale, and a specified power-spectrum law. The formula for n_s does not by itself construct that field, and the ratio 1/3 does not independently derive an observable matter fraction.

A complete cross-lock test needs independently obtained likelihoods and uncertainty propagation, including any common fitted inputs or selection effects. Numerical proximity of dimensionless ratios is insufficient to infer a causal connection.

## 8. Historical scalar-clock cosmology: original hypothesis and rejection

The working hypothesis proposes that redshift arises from information relaxation rather than metric expansion, that photons propagate on one-hop paths, and that distance is an accumulated shell sum. Its stated shape parameters are p=30/29 and ε_d=1/30, and its proposed relation is H₀t₀=1. Its effective hop parameter obeys

$$
N=\ln(1+z)(1+N/30).
$$

Writing l=ln(1+z), the finite solution is

$$
N=\frac{l}{1-l/30}
$$

on the positive branch 0≤l<30. The original hypothesis uses the continuous approximation

$$
d_L\propto(1+z)\left(\frac{N^{p+1}}{p+1}\right)^{1/2}.
$$

Here the overall dimensional scale is unspecified by the dimensionless expression. The sum over discrete shells and its continuous approximation are not identical. At integer N, for p>0, integral comparison gives

$$
\frac{N^{p+1}}{p+1}\le \sum_{k=1}^N k^p
\le\frac{(N+1)^{p+1}-1}{p+1}.
$$

The approximation has an asymptotic justification for large N, not for arbitrarily small fractional N. A continuous interpolation rule or a calibrated mapping from redshift to actual shell count is required.

### Independent small-redshift diagnostic

For z approaching zero, l=z+O(z²), N=z+O(z²), and the displayed continuous approximation has leading behavior

$$
d_L\propto z^{(p+1)/2}=z^{59/58}.
$$

Thus d_L/z tends to zero rather than a finite positive constant if the approximation is extrapolated literally to z=0 with a fixed nonzero normalization. This differs from a locally linear luminosity-distance law. This is a mathematical consequence of the written approximation, not a new data fit; a different discrete-to-continuous mapping could change the conclusion. The model's original premise that p=30/29, rather than 31/30 or another value, was itself recorded as not fully derived.

### Preserve the historical testing sequence

The earlier working-hypothesis sidecar reports the following Pantheon+ comparison for a source-described sample of 1,580 supernovae. These are historical numbers, with an analytically fitted magnitude offset; the label zero shape parameters does not mean no fitted nuisance offset.

| Earlier model | Reported χ² |
|---|---:|
| Flat coasting | 787.9 |
| Shell-sum power, no differential correction | 703.9 |
| Full scalar-clock shell-sum hypothesis | 698.9 |
| ΛCDM with fitted Ω_m | 694.2 |

The earlier document described the difference of 4.7 as a near-tie, not a decisive win. The later historical V3 F17 transcript explicitly records rejection of the scalar-clock expansion reading (Δχ²=120), while reporting a ΛCDM-form Ω_m=1/3 comparison with Δχ²=0.7. These are two differently documented stages; the precise change of likelihood, model, data treatment or fitting protocol has not been independently reconstructed. They must not be combined into one test or used selectively to assert success.

The later rejection is preserved here. No raw supernova data, covariance matrix, nuisance-model implementation or observational likelihood was rerun for this release. The record does not establish a superior cosmological model or show that metric expansion is absent.

For a flat matter-plus-cosmological-constant comparison with negligible radiation, the conventional comparison distance is

$$
d_L(z)=(1+z)\frac{c}{H_0}\int_0^z
\frac{dz'}{\sqrt{\Omega_m(1+z')^3+1-\Omega_m}}.
$$

This expression is included solely to define the meaning of a ΛCDM-form comparator with Ω_m fixed to one third; it is not derived from the IAM. A fitted magnitude offset absorbs an absolute distance scale, so such a relative-distance comparison alone cannot establish H₀ or the age t₀.

## 9. The relativity bridge: propagation and curvature are separate obligations

The boost subgroup preserves a declared indefinite quadratic form in two coordinates. The actual quaternion carrier's Euclidean norm is positive definite and the carrier rotation is compact and periodic. The integer scale-boost subgroup is noncompact and has arbitrarily large matrix entries. No identification between them as the same linear action follows from the shared golden coefficients.

The proper chronological pure-frame quaternion transporter U_pq=q p⁻¹ is flat around every closed path, because consecutive inverse factors cancel. The noncommuting forward-index development and the defect connection studied in preprint 012 are different operations. In particular, a native finite holonomy angle is not a spacetime Riemann curvature tensor or a Schwarzschild horizon.

To complete Bridge VI, a native physical theory must supply:

1. A space of events and observers, with a defined relationship between signed carrier chronology and their measured durations.
2. A covariant causal propagation law, dimensional calibration, and an explicit map taking scale-boost actions to observer transformations.
3. A connection and source law with the appropriate curvature and consistency identities, independent of a chosen comparison model.
4. A coarse-graining or limiting theorem explaining how the finite carrier gives an astronomical geometry, including horizon definitions and observable light propagation.
5. An independent cosmological perturbation mechanism and reproducible likelihood tests with specified covariance, nuisance parameters, and competing hypotheses.

No general relativistic metric, Einstein-equation analogue, Schwarzschild radius, physical gravitational redshift, cosmological age or dark-energy conclusion is established here. The earlier orbital and three-body computations of preprint 015 are conditional on their force laws, not independent evidence for those missing relativistic bridges.

## Appendix A — Standalone fresh exact verifier

The following dependency-free Node.js program regenerates the carrier, tests the Galois/chirality distinction, verifies the native propagation census and exact walk support, and checks the golden boost identities through hop 256 with arbitrary-width integers. Its final numerical block evaluates the historical consistency formulas, not observational data.

~~~js
const Z=[0,0],O=[1,0],P=[0,1],M=[-1,1],key=JSON.stringify;
const neg=a=>a.map(x=>-x),sigma=([a,b])=>[a+b,-b];
function ok(x){if(!x)throw Error("assert")}
function perm(a){
 return a.length?a.flatMap((x,i)=>
 perm(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]]
}
const ps=perm([0,1,2,3]);
const par=p=>p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>x>y).length,0)%2;
const V=[];
for(let i=0;i<4;i++)for(const s of [-1,1])
 V.push(Array.from({length:4},(_,j)=>i===j?[2*s,0]:Z));
for(let m=0;m<16;m++)
 V.push(Array.from({length:4},(_,j)=>[(m>>j&1)?1:-1,0]));
for(const p of ps){
 if(par(p))continue;
 for(let m=0;m<8;m++){
  const q=[Z,...[O,P,M].map((x,j)=>(m>>j&1)?x:neg(x))];
  V.push(p.map(i=>q[i]));
 }
}
const ix=new Set(V.map(key)),S=V.map(v=>v.map(sigma));
ok(ix.size===120);
let stable=S.filter(v=>ix.has(key(v))).length,odd=0,even=0;
for(const p of ps)
 if(S.every(v=>ix.has(key(p.map(i=>v[i])))))par(p)?odd++:even++;
ok(stable===24&&odd===12&&even===0);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]];
const dot=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add,Z);
const A=V.map(v=>V.map((w,i)=>key(dot(v,w))===key([0,2])?i:-1)
 .filter(i=>i>=0));
let shells=0,reach=0;
for(let i=0;i<120;i++){
 let d=Array(120).fill(-1),q=[i];d[i]=0;
 for(const j of q)for(const k of A[j])if(d[k]<0){d[k]=d[j]+1;q.push(k)}
 ok(key(Array.from({length:6},(_,j)=>d.filter(x=>x===j).length))
    ===key([1,12,32,42,32,1]));
 ok(key(V[d.indexOf(5)])===key(V[i].map(neg)));
 shells++;
 let v=Array.from({length:120},(_,j)=>BigInt(i===j));
 for(let n=0;n<=5;n++){
  ok(v.every((x,j)=>(x>0n)===(d[j]<=n&&(n!==1||d[j]===1))));
  reach+=120;v=A.map(a=>a.reduce((s,j)=>s+v[j],0n));
 }
}
const bm=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d];
const ba=([x,y],[z,w])=>[x+z,y+w],bs=([x,y],[z,w])=>[x-z,y-w];
const eq=(x,y)=>x.every((v,i)=>v===y[i]);
const bn=([x,y])=>x*x+x*y-y*y;
let f=[1n,0n],g=[1n,0n],F=0n,F1=1n,L=2n,L1=1n,checks=0;
for(let n=0;n<=256;n++){
 ok(eq(bm(f,g),[1n,0n])&&bn(f)===(-1n)**BigInt(n));
 const sum=ba(f,g),diff=bs(f,g);
 ok(eq(bs(bm(sum,sum),bm(diff,diff)),[4n,0n]));
 ok(eq(n%2?diff:sum,[L,0n]));
 ok(eq(n%2?sum:diff,[-F,2n*F]));
 checks+=4;
 f=bm(f,[0n,1n]);g=bm(g,[-1n,1n]);
 [F,F1]=[F1,F+F1];[L,L1]=[L1,L+L1];
}
const phi=(1+Math.sqrt(5))/2,r=phi/2,eps=2*Math.PI-5*Math.acos(1/3);
const s=eps/(864*phi**2*(1-r**30)),ns=1-2*Math.log(120/119)/Math.log(phi);
console.log({stable,odd,even,shells,reach,checks,
 s,sqrtAs:r*s,As:(r*s)**2,ns,zeta30:1/(1-r**30)});
~~~

The fresh component calculations on 15 December 2026 produced:

| Verification | Result |
|---|---:|
| Signed carrier vertices in Galois intersection | 24 |
| Odd coordinate permutations restoring the carrier | 12 of 12 |
| Even coordinate permutations restoring the carrier | 0 of 12 |
| Origin shell censuses | 120 |
| Walk-support comparisons, steps 0–5 | 86,400 |
| Golden boost identity groups, hops 0–256 | 1,028 |

All executed component assertions passed. The appendix consolidates the equivalent executed calculations, with explicit zero-step and antipodal checks added. It was not separately executed verbatim in this publication workflow. The boost count refers to four identity groups per hop, not independent physical boosts. The numerical cosmological formula evaluation is distinct from the exact integer tests. Historical isotypic, astronomical and likelihood workloads were not rerun.

## Research provenance

The source identifiers below document the research genealogy, not independently authenticated priority dates. Some source repositories may remain private. The mathematical derivations and fresh verifier are included here so the principal conclusions can be reviewed independently.

| Source | Git blob |
|---|---|
| prime-framework-physics / BOOST-SECTOR_FORK_HAILO_031701Z-SEP-26.md | 4e4769fcf3b08b22cb48437e0c4b61d0f2a21b95 |
| prime-framework-physics / BOOST_FORK_DECIDE_RESULTS.txt | 9fa9a446b1d699da21af6979c7243ba70afa48b6 |
| prime-framework-physics / cosmology hypothesis DOCX extracted sidecar | 985d2f0738136c7d60165d1c2037fb56470e26cd |
| jip-icosian-arithmetic / historical Field Equations V3 transcription, F16–F17 | a7817e76bc35f5cd30dcef4e7f44f0a4257bc9c7 |
| jip-icosian-arithmetic / Book VII scope | b03918ba8ff9774b00d4cd4ac8e04c52dc8b12e2 |
| jip-icosian-arithmetic / Bridge VI scope | 221ba777306f6e3465599d691100677c0dd3f551 |

Companion publications: [003 — Golden fold](003_Scalar_Invariant_Golden_Fold_and_Information_Preservation.md), [004 — Temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md), [008 — Golden conjugate arithmetic](008_Golden_Conjugate_Arithmetic_Prime_Structures_and_Finite_Field_Calculus.md), [010 — Transcendental mathematics](010_Native_Transcendental_Mathematics_Golden_Geometric_Closure_of_Pi_and_e.md), [012 — Native field geometry](012_Native_Field_Geometry_Force_Channels_Curvature_and_Interaction_Laws.md), [013 — Native mass geometry](013_Native_Mass_Geometry_Nested_Quintets_and_Particle_Formation.md), [015 — General physics](015_Native_General_Physics_Geometric_Dynamics_and_Conservation.md).

Hyperbolic rotations, Fibonacci/Lucas identities, positive timelike vector aggregation, finite graph propagation, geometric series and cosmological distance comparisons are established mathematical or physical concepts. The contribution under review is their explicit golden specialization, exact carrier distinction, and the conditional native cosmological cross-lock, together with the boundaries on their identification. The scalar accumulation example and small-redshift diagnostic are supplementary deductions, not attributed to the historical source. A comprehensive literature-priority comparison and independent physical validation remain open.

**Review status:** author research preprint, AI-assisted synthesis, not peer reviewed. Independent mathematical and physical criticism invited. This publication completes the initial public-review traversal of the seven-book subject areas; it does not certify that the complete seven-book corpus or its six bridges have been proved.
