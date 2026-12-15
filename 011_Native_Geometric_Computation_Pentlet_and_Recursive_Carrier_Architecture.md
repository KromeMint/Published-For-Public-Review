# Native Geometric Computation: The Pentlet, Recursive Carrier Architecture and Operational Semantics

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 011 · Version 1.0 · 15 December 2026**

## Abstract

The Icosian Arithmetic Machine is specified as a typed relational computing architecture on the 120 unit icosians of the regular 600-cell. We distinguish the native carrier, clock, signed frame, scalar band, independent payload, observational interface, and admissible contact. The pentlet reference implements two independent twenty-coordinate tensor streams with invertible matched-block transport and reciprocal frame exchange. A recursive extension organizes ordered orthogonal histories by a native five-family, three-axis, two-sign hierarchy. We prove an integral, reversible child-coordinate transform with maximum write fan-out four, and an independent parent residual representation with maximum leaf-write fan-out five. The corrected structural target is two banks of 36 triplets, or 216 plates. Earlier host experiments materialized 7,239,715,200 independent ternary symbols on a conditional contact atlas, with full restoration after 110 forward and 110 inverse events. A distinct oriented cascade prototype completed 500,000 forward observations. Fresh exact tests independently confirm the direction partition, prefix multiplicities, recursive codec and selective writes. The logical and software results are distinguished from the unresolved original chronological atlas, physical gate implementation, device throughput and physical memory density.

## 1. Architectural definitions and evidence boundary

Let R=Z[φ], where φ²=φ+1 and ψ=1−φ. The golden coordinate pair (a,b) represents a+bφ. Its exact multiplication and golden-unit advance are

$$
(a,b)(c,d)=(ac+bd,ad+bc+bd),\qquad
T_\phi(a,b)=(b,a+b).
$$

The geometric carrier G is the group of 120 unit Hamilton quaternions of the regular 600-cell: eight signed coordinate axes, sixteen independently signed vectors (1,1,1,1)/2, and ninety-six even permutations of (0,±1,±φ,±(φ−1))/2. Each coordinate can be encoded as a doubled golden integer. The quaternion product uses i²=j²=k²=ijk=−1.

Preprints 003–009 establish the scalar-invariant fold, representative H30 clock, String recurrence calculus, geometric memory, relational operators, finite-field reduction and phase-lifted calculus. Those are components of the machine, not evidence that every component has been implemented simultaneously in one device.

For this architectural paper, a **pentlet** denotes the typed operational carrier, not an assertion of a particular transistor count or a synonym for a single memory bit. Its logical state is represented schematically by

$$
\mathcal S=(q,\tau,\varepsilon,s,F,x,\ell),
$$

where q is the geometric registration, τ the declared clock phase, ε the retained polarity, s a scalar-band label, F a frame convention, x an independently retained payload, and ℓ any required lineage or identity metadata. These fields may be represented jointly or derived from one another when a proof permits; the tuple is a specification of information requirements, not a prescription that each field needs a separate register.

The intended computational distinction is that operations are selected and interpreted through geometric relationships. A software implementation may still use conventional arrays, integer indices, processors and memory. The term native means that the stated operation is derived from the carrier, coefficient algebra or declared geometric interface; it does not mean that a CPU simulation has ceased to use a conventional computer.

## 2. Operational semantics: carrier, contact and state

A clock is an explicitly specified permutation of the carrier and a compatible transformation of the payload. For example the two-sided H30 reference is

$$
T(q)=aqb,\quad
a=(-\phi+j+(\phi-1)k)/2,\quad b=(1+i+j+k)/2.
$$

Here ord(a)=5 and ord(b)=6. Theorem 1 of preprint 004 proves T^15(q)=−q and T^30(q)=q, with four 30-state signed orbits. The full historical orientation selector is a separate reconstruction problem.

We distinguish the following reference operations.

| Operation | Mathematical contract |
|---|---|
| REGISTER | Read or update a coefficient associated with a fixed native relation |
| ADVANCE | Advance the declared signed clock and apply its payload transition |
| COMPARE | Evaluate an ordered difference, group residual or other typed observation |
| CONTACT | Test the declared phase, sign, geometry and scalar-band eligibility |
| EXCHANGE | Exchange eligible payloads through reciprocal frame maps |
| RECOVER | Apply a proved observation inverse with the necessary anchors and metadata |
| EXTEND | Add one native pure relative direction to an ordered lineage |
| SELECTIVE WRITE | Change one independent logical value while preserving other values |

These names summarize operational contracts for review; they are not a new binary opcode assignment. A contact predicate must be evaluated on the applicable architecture, and a compatible algebraic frame map does not by itself prove a chronological contact.

The December 8 matched-block model distinguishes direct A motion from the two-step B/C folded motion. The scalar-band bounds [2s/φ,2sφ], A/B/C phase selection and signed seam are those of the source model and preprint 003. Matched-block equivalence is not a claim that one direct move and two folded moves take equal physical time.

## 3. Theorem 1 — Reversible pentlet payload and reciprocal exchange

The December 8 six-plane reference stores two independently seeded 4-by-5 arrays per pentlet. Four scalar coefficients encode two golden planar coefficients; five independent contrasts determine a six-coordinate zero-sum vector by adjoining the negative sum. Each stream therefore has twenty independent integer coordinates. Both streams together have forty, and six resident pentlets have 240. Golden conjugation is derived from the pair and is not another independent payload.

The source B-arrival frame uses a four-coordinate boundary operator

$$
L=\begin{pmatrix}
0&0&-1&-1\\
0&0&-1&-2\\
1&1&0&1\\
1&2&1&1
\end{pmatrix}.
$$

The folded contrast matrix is

$$
V_B=\begin{pmatrix}
2&1&0&0&1\\
0&0&0&0&-1\\
1&0&0&0&0\\
1&-1&-1&-1&-1\\
0&1&1&2&2
\end{pmatrix}.
$$

With the independently derived direct contrast operator U, the reference local matched-block transition is

$$
D_B=\operatorname{diag}(L\otimes U,L\otimes V_B).
$$

The source certifies the invertibility of these integer factors and the frame covariance. In particular L^5=diag(F^10,F^10), with F the two-coordinate Fibonacci matrix and F^10 having rows (34,55) and (55,89). This section reproduces the architectural factorization, not the entire historical geometric construction of U or its decoder certificate.

**General exchange theorem.** Suppose source and destination transitions D_i and D_j admit an invertible frame map E_ji with D_j E_ji=E_ji D_i and E_ij=E_ji^−1. Define the pair exchange

$$
X_{ij}(x_i,x_j)=(E_{ij}x_j,E_{ji}x_i).
$$

Then X_ij²=I and X_ij commutes with the simultaneous matched-block transition diag(D_i,D_j).

**Proof.** Applying the exchange twice gives (E_ij E_ji x_i,E_ji E_ij x_j)=(x_i,x_j). Commutation follows by substituting the two intertwining identities in each component. QED.

The proof works over any ring for which the stated inverse identities hold. Disjoint exchanges commute; overlapping exchanges generally do not. For a changing clock frame, the correct statement uses the time-indexed identity D_j(t)E_ji(t)=E_ji(t+1)D_i(t); a fixed-frame commutation theorem must not be applied silently to varying contacts.

The historical reference constructs E_ji as a polarity product times two repeated contrast relabels, rather than a generic dense 40-by-40 matrix. It reports 3,600 ordered B-frame covariance checks, including 120 seam checks, and 1,980 complete routed payload cases across eleven arithmetic domains. The reference retains packet identity and polarity explicitly. This is preservation of payload under its specified contact schedule, not reconstruction of arbitrary route history from the endpoint alone.

## 4. Theorem 2 — Observation completion and mobile recovery

Let x be a forty-coordinate initial payload. For a window of observation operators W_t and invertible transitions D_t, stack the rows

$$
\mathcal O=
\begin{pmatrix}
W_0\\
W_1D_0\\
W_2D_1D_0\\
\vdots
\end{pmatrix}.
$$

The observed vector is y=Ox. If an integral left inverse J exists, J O=I, then x=Jy over the integers and every residue ring.

**Proof.** This is an identity of integer matrices; reduction preserves products and the identity. For transport through compatible frames, either compose the actual chronological operators or bring the reads into the certified common co-moving frame before constructing O. QED.

For a rectangular integer matrix with forty columns, an integral left inverse exists precisely when the Smith normal form has forty unit diagonal entries. Merely having rank forty over Q is insufficient for universal residue recovery. This follows by applying the unimodular row and column operations of Smith form and considering each resulting diagonal coordinate.

The December 8 B-arrival model reports that four ten-coordinate comparison blocks alone have determinant −72,302,756 and Smith factors 1 repeated 38 times, 2, and 36,151,378. The even factors create a two-dimensional deficiency modulo two. An added single row cannot repair both missing dimensions. The source supplies several completed read profiles:

| Scalar observations | Matched blocks | Reported maximum integer decoder coefficient |
|---:|---:|---:|
| 42 | 4 | 18,850 |
| 44 | 4 | 263 |
| 48 | 4 | 28 |
| 50 | 5 | 57 |
| 56 | 4 | 8 |

These are selected verified profiles, not a proof of globally minimum coefficient height or a measurement of physical read bandwidth. The 48-read profile reconstructs the tagged packet at the first observation, with explicit phase/polarity metadata. The historical source reports 9,900 new mobile decoder recoveries. Its full decoder matrix and route benchmark were not rerun for this preprint.

### Width is not capacity for free

An exact integer left-inverse identity does not depend on coefficient bit width. The source width-stress experiment populated all 240 independent coefficient slots with full-width values. The largest reported successful case used 16,777,216 bits per coefficient: 480 MiB of raw six-pentlet seeds and about 3,632 MiB peak process RSS. It took 24.389 seconds for eight matched-block network transport steps and 3.071 seconds for the separately timed decoder. These are single host measurements. The absence of an algebraic width bound is not an absence of physical storage or computational cost.

## 5. Theorem 3 — Native recursive prefix geometry

Let U_pure={u in G: Re(u)=0}. It contains 30 signed pure unit directions. A length-d ordered orthogonal history based at q is

$$
(q,qu_1,qu_1u_2,\ldots,qu_1\cdots u_d),
\qquad u_i\in U_{\rm pure}.
$$

Every consecutive pair is orthogonal. The mapping from the relative word to its full ordered history is injective, because u_i=q_(i−1)^−1 q_i. Thus there are exactly 30^d histories per fixed base, independent of coincidences of final endpoints.

Under common two-sided transport q↦aqb, every relative direction transforms as u↦b^−1ub. Indeed the left factor cancels in the relative product. Hence the full history is covariant, not just its endpoint.

The fresh enumeration of endpoint multiplicities at a fixed base gives:

| Depth | Ordered words | Distinct endpoints | Multiplicity : number of endpoints |
|---:|---:|---:|---|
| 1 | 30 | 30 | 1 : 30 |
| 2 | 900 | 120 | 4 : 30; 6 : 40; 10 : 48; 30 : 2 |
| 3 | 27,000 | 120 | 120 : 2; 200 : 48; 216 : 40; 284 : 30 |

The large population of histories is not an enlargement of the 120-vertex group. Independent data on coincident endpoint histories require independently retained state distinguishing their lineages.

### Five families, three axes, two signs

The six pure coordinate units form one family {±i,±j,±k}. Conjugating that family by all 120 group elements produces exactly five distinct six-member families partitioning U_pure. Each is the pure-direction subset of a conjugate binary tetrahedral subgroup. Each contains three antipodal pairs. Conjugation permutes families and preserves their pair structure. Appendix A provides the exact finite enumeration, including 600 family covariance comparisons.

The resulting child chart has 5×3×2=30 possibilities. This partition is native. Ordering the five families, selecting which family total to omit, choosing omitted axis totals, and selecting sign anchors are explicit chart conventions. Under transport one may move the chart with the geometry; otherwise those conventions must be transformed as well.

## 6. Theorem 4 — Reversible 5×3×2 child codec

Let x_(i,j,k) be independently variable child values in an additive abelian group, indexed by family i=0..4, axis j=0..2 and sign k=0,1. Define

$$
A_{ij}=x_{ij0}+x_{ij1},\qquad
F_i=\sum_j A_{ij},\qquad S=\sum_iF_i.
$$

Retain precisely these coordinates:

* S (one overall total).
* F_0 through F_3 (four family totals).
* A_i0 and A_i1 for each family (ten axis totals).
* x_ij0 for each axis (fifteen sign anchors).

There are thirty retained coordinates. Recover in descending order:

$$
F_4=S-\sum_{i=0}^3F_i,\quad
A_{i2}=F_i-A_{i0}-A_{i1},\quad
x_{ij1}=A_{ij}-x_{ij0}.
$$

**Theorem.** This is a bijective additive coordinate transform with integer inverse, valid over any additive abelian group. It requires no division by the number of children.

**Proof.** Each omitted coordinate is reconstructed by the defining sum and subtraction. Conversely, starting with any thirty retained coordinates, the reconstruction gives children whose recomputed totals and anchors agree with the supplied coordinates. The two maps are inverses. QED.

Changing one child by a delta changes the overall total, possibly its family total, possibly its axis total, and possibly its sign anchor. Consequently the encoded update touches at most four coordinates. For the stated omission choices, the exact distribution is

| Coordinates touched | Child directions |
|---:|---:|
| 1 | 1 |
| 2 | 7 |
| 3 | 14 |
| 4 | 8 |

This counts coordinate changes for a nonzero delta, not physical writes or latency. The mean is 89/30. It is an improvement in worst-case fan-out over the prior flat anchor/difference representation, not an improvement in all cost metrics.

A tempting alternative, all 29 differences relative to one anchor plus the total, fails in characteristic two, three and five: a uniform change by c leaves every difference unchanged and changes the sum by 30c=0. The hierarchical transform avoids this lost constant mode.

The same construction applies multiplicatively to the cyclic H3 group (order three) by replacing sums with products and subtraction with multiplication by inverses. Identifying powers of one H3 generator with exponents modulo three gives exactly the additive formula above. Noncommutative group variants require a separately declared factor order and inverse formula.

## 7. Theorem 5 — Independent parent residuals and selective writes

A derived parent total is not a second independent payload. If the parent is required to have independent logical value P_v, retain a residual at each nonleaf:

$$
R_v=P_v-\sum_{w\ {\rm child\ of}\ v}P_w.
$$

At leaves retain actual values, possibly through the reversible child codec of section 6.

**Theorem.** The residual representation is bijective, and an isolated write to any logical node changes only its own residual (or leaf chart) and its immediate parent's residual, if present.

**Proof.** Reconstruct any P_v by summing all residuals and all leaf values in its subtree. Each nonroot intermediate value cancels once in the telescoping sum. Conversely the residuals are determined by the logical values. For simultaneous logical changes δ_v,

$$
\boxed{\Delta R_v=\delta_v-\sum_{w\ {\rm child\ of}\ v}\delta_w.}
$$

An isolated internal write therefore adds δ_v to R_v and subtracts it from its parent's residual. At a leaf it updates at most four chart coordinates and its immediate parent's residual. By the inverse identity all other independent logical values remain unchanged. QED.

This gives maximum five-coordinate fan-out for a leaf write, and at most two for an internal write, excluding geometry selection and any other implementation metadata. A parent read may require a subtree sum unless further summaries are retained. The representation trades write locality against read cost; it is not a proof of constant-time arbitrary recursive memory access.

For a regular depth-h tree with branching 30, the number of independent node values, including parents, is

$$
N_h=\sum_{j=0}^h30^j.
$$

At depth three, N_3=27,931. If only leaves are independently retained the count is 27,000 instead. Neither count assumes an entire independent full IAM instance at each child.

## 8. Corrected 108/216-plate structural target

The December 14 architecture baseline defines the 108-plate bank as 36 group families with three roles: U (up), O (orthogonal shadow), D (down). The doubled structural target is

$$
2\times36\times3=216\ {\rm plates},
$$

with 72 plates of each role. At 120 registrations per plate this gives 25,920 plate/vertex labels. The role correspondence, exact 36-family assignment and cross-bank chronological contacts remain derivation obligations. In particular, the target is not the older 216-sheet up/down service-routing model. Its masks and historical routing identities cannot be transferred without proof.

The recursive H3 test uses 1,200 roots per plate in its extended chart, not merely 120 bare vertex registrations. The conditional capacity arithmetic is

| Depth | Symbols per plate | Symbols across 216 independently populated plates |
|---:|---:|---:|
| 0 | 1,200 | 259,200 |
| 1 | 36,000 | 7,776,000 |
| 2 | 1,080,000 | 233,280,000 |
| 3 | 32,400,000 | 6,998,400,000 |
| Total | 33,517,200 | 7,239,715,200 |

A separate native additive 30-state symbol model uses ten chart coordinates per 120 base positions and the same depth populations. Ternary H3 tags and the joint GF(2/3/5) thirty-state alphabet are different arithmetic realizations; a capacity count does not license substituting their gates or bandwidth.

For the ternary reference, ideal information content is N log2(3) bits, about 1,434,334,638 bytes for the full field. Fixed two-bit allocation before alignment is 1,809,928,800 bytes. The reported AVX2 packed implementation allocates 7,008 bytes per 27,931-symbol root row, or 1,816,473,600 resident bytes for all 259,200 roots. Geometry, scheduler, oracle, scratch and other overhead are excluded. Those bytes are actual explicit storage in the host experiment, not storage arising from geometry alone.

## 9. Historical integrated-scale evidence and limitations

The following experiments are separate reference implementations. They were read from the research repository, not re-executed in full for this release.

### Packed depth-three endurance, December 14

The source reports simultaneous residence of all 7,239,715,200 ternary symbols on its conditional atlas, 110 forward events and 110 inverse audit events, and 95,040 forward selective writes (190,080 including audit undo). The final exhaustive decode after inversion and undo agreed with all original seeded values.

| Reported measure | Count or time |
|---|---:|
| Resident packed bytes | 1,816,473,600 |
| Logical port updates, both directions | 663,694,266,240 |
| Sampled forward/inverse oracle comparisons | 18,719,424 |
| Write-row comparisons | 165,910,140 |
| Final full restored-symbol comparisons | 7,239,715,200 |
| Gate-kernel time | 18.9359 s |
| Full run time | 49.7265 s |

The reported ~35.05 billion logical port updates per second is an aggregate host kernel rate, counting identity updates and both directions, not independent arithmetic instructions or physical IAM ticks. Forward verification samples selected rows and oracle columns; exhaustive restoration is not exhaustive independent forward verification at every event. Both paths share the candidate event schedule. Base-tick transport between contact events is not fully materialized at depth three.

The matched packed comparison reports 0.0959401 s encoded versus 0.0951057 s direct for the internal component, and 0.193591 s encoded versus 0.00393699 s direct for the cross component. Thus the internal case was essentially at parity while the cross path was about 49 times slower in that single measurement. The appropriate optimization target is sparse residual and chart updates, not an unsupported architectural speedup claim.

The fault test detects all 1,728 injected/restored single-bit faults using tag validity plus a separately retained group product. Of those, 582 were invalid tags. Four of the six possible single-bit changes to a valid two-bit tag yield another valid tag; 18 of 36 two-symbol substitutions preserve the group product. This is a bounded detection experiment, not an intrinsic correction guarantee. A protected, maintained check value is additional state.

### Oriented cascade endurance, December 15

A different conditional B/C cascade reference exhaustively enumerates 10,164,000 joint phase states and reports a sharp healthy maximum wait of six B/C observations. In that model a single permanently missing return source increases the bound to seven. Those are model-specific omission bounds, not general physical fault tolerance.

Its separate 500,000-observation forward run reports 2,000,000 exact arm comparisons, 203,703 enables, 100,000 parent station transitions and zero assertion discrepancies. The measured endurance loop took 6.820657 seconds on the reported virtual Xeon host. A B/C observation, a parent transition, a base stride and a packed contact update are distinct units. No conversion into an asserted FPGA clock frequency is justified.

### Cross-bank history

The Q8 recursive contact study gives a proposed placed-history chart with 240 shared roots and six shared pure directions per extension. Under the stated pose constraints the common history count at depth d is 240·6^d. The historical depth-three two-field experiment reports 67,034,400 resident thirty-state symbols, 186,480 shared-history pair swaps and 268,137,600 decoded comparisons across three proposed recurrence events. It qualifies that pair of fields, not the full 216-plate target. The original 36-family placement and scalar chronology remain conditional.

## 10. Hardware qualification and open architecture obligations

A complete implementation must demonstrate, separately and together:

1. Recovery of the 36 triplet assignments and the actual signed, scalar and chronological eligibility law, including the relationship between the two banks.
2. Exact contact selection and simultaneous disjoint writes without uncontrolled aliasing, including lineage across coincident endpoints.
3. A resource-accounted arithmetic datapath, memory representation, frame conversion and observation decoder.
4. Independent forward correctness, sustained transport, and fault containment with specified fault model and protected metadata.
5. Reproducible synthesis, placement, timing, power and device-level workload comparisons.

This release does not establish a new FPGA synthesis result, physical power figure, hardware tick rate, or general complexity-class advantage. Two presumed historical hardware-repository main-tree requests did not resolve during preparation; the architecture scope is therefore grounded in the accessible Math and IAM corpus notes rather than an independently verified current RTL checkout. No missing device results are inferred from host timing.

## Appendix A — Fresh exact reproduction

The following dependency-free Node.js script constructs the native group using doubled golden coordinates, enumerates the pure-direction families and prefix endpoint distributions, checks the 5×3×2 codec over the exponent coordinates of H3, and exercises independent residual writes in one complete depth-three root. The direct value array is a verification oracle, not operational backing storage. The operational representation is the residual/child chart array. The test uses generated indexing and deterministic input, not a physical contact schedule.

~~~js
const Z=[0,0],O=[1,0],P=[0,1],M=[-1,1],key=JSON.stringify;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>a.map(x=>-x);
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],
 a[0]*b[1]+a[1]*b[0]+a[1]*b[1]];
const sum=a=>a.reduce(add,Z);
function ok(x){if(!x)throw Error("assert")}
function qm(a,b){
 const [w,x,y,z]=a,[W,X,Y,Q]=b;
 return [
 sum([mul(w,W),neg(mul(x,X)),neg(mul(y,Y)),neg(mul(z,Q))]),
 sum([mul(w,X),mul(x,W),mul(y,Q),neg(mul(z,Y))]),
 sum([mul(w,Y),neg(mul(x,Q)),mul(y,W),mul(z,X)]),
 sum([mul(w,Q),mul(x,Y),neg(mul(y,X)),mul(z,W)])
 ].map(p=>{ok(p.every(x=>x%2===0));return p.map(x=>x/2)});
}
function perm(a){return a.length?a.flatMap((x,i)=>
 perm(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]]}
const V=[];
for(let i=0;i<4;i++)for(const s of [-1,1])
 V.push(Array.from({length:4},(_,j)=>i===j?[2*s,0]:Z));
for(let m=0;m<16;m++)
 V.push(Array.from({length:4},(_,j)=>[(m>>j&1)?1:-1,0]));
for(const p of perm([0,1,2,3])){
 if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>x>y).length,0)%2)continue;
 for(let m=0;m<8;m++){
  const q=[Z,...[O,P,M].map((x,j)=>(m>>j&1)?x:neg(x))];
  V.push(p.map(i=>q[i]));
 }
}
const ix=new Map(V.map((q,i)=>[key(q),i]));
const id=ix.get(key([[2,0],Z,Z,Z]));
const T=V.map(q=>V.map(r=>ix.get(key(qm(q,r)))));
ok(T.every(row=>row.every(x=>x!==undefined)));
const inv=T.map(r=>r.indexOf(id));
const U=V.map((q,i)=>i).filter(i=>key(V[i][0])===key(Z));
const ad=(g,u)=>T[T[g][u]][inv[g]];
const base=U.filter(i=>V[i].every(p=>p[1]===0)),fam=new Map();
for(let g=0;g<120;g++){
 const f=base.map(u=>ad(g,u)).sort((a,b)=>a-b);fam.set(key(f),f);
}
ok(fam.size===5&&new Set([...fam.values()].flat()).size===30);
let cov=0;
for(let g=0;g<120;g++)for(const f of fam.values()){
 ok(fam.has(key(f.map(u=>ad(g,u)).sort((a,b)=>a-b))));cov++;
}
let curr=new Map([[id,1]]),hist=[];
for(let d=1;d<=3;d++){
 let next=new Map();
 for(const [x,n] of curr)for(const u of U){
  const y=T[x][u];next.set(y,(next.get(y)??0)+n);
 }
 let h={};for(const n of next.values())h[n]=(h[n]??0)+1;
 hist.push(h);curr=next;
}
const mod=x=>(x%3+3)%3;
const enc=x=>{
 let f=Array.from({length:5},(_,i)=>
  mod(x.slice(6*i,6*i+6).reduce((a,b)=>a+b,0)));
 let a=Array.from({length:15},(_,i)=>mod(x[2*i]+x[2*i+1]));
 return [mod(f.reduce((a,b)=>a+b,0)),...f.slice(0,4),
  ...a.filter((_,i)=>i%3!==2),...x.filter((_,i)=>i%2===0)];
};
function dec(c){
 let f=c.slice(1,5);f.push(mod(c[0]-f.reduce((a,b)=>a+b,0)));
 let x=[];
 for(let i=0;i<5;i++){
  let a=c.slice(5+2*i,7+2*i);a.push(mod(f[i]-a[0]-a[1]));
  for(let j=0;j<3;j++){let z=c[15+3*i+j];x.push(z,mod(a[j]-z))}
 }
 return x;
}
let impulse=0;const fan={};
for(let i=0;i<30;i++)for(let v=0;v<3;v++){
 let x=Array(30).fill(0);x[i]=v;const c=enc(x);
 ok(key(dec(c))===key(x));impulse++;
 if(v===1){let n=c.filter(Boolean).length;fan[n]=(fan[n]??0)+1}
}
const sizes=[1,30,900,27000],offs=[0,1,31,931],N=27931;
let seed=192836;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%3}
const x=Array.from({length:N},rand),r=x.slice();
for(let d=0;d<3;d++)for(let i=0;i<sizes[d];i++)
 r[offs[d]+i]=mod(x[offs[d]+i]-
 x.slice(offs[d+1]+30*i,offs[d+1]+30*i+30).reduce((a,b)=>a+b,0));
for(let i=0;i<900;i++)
 r.splice(931+30*i,30,...enc(x.slice(931+30*i,961+30*i)));
function read(d,i){
 if(d===3){const s=931+30*Math.floor(i/30);return dec(r.slice(s,s+30))[i%30]}
 let t=r[offs[d]+i];for(let j=0;j<30;j++)t+=read(d+1,30*i+j);
 return mod(t);
}
let writes=0,checks=0,maxFan=0;
for(let t=0;t<1000;t++){
 let d=t%4,i=(seed>>>0)%sizes[d],v=1+rand()%2,j=offs[d]+i;
 x[j]=mod(x[j]+v);let n=1;
 if(d===3){
  let s=931+30*Math.floor(i/30),a=Array(30).fill(0);a[i%30]=v;
  let c=enc(a);n=c.filter(Boolean).length;
  for(let k=0;k<30;k++)r[s+k]=mod(r[s+k]+c[k]);
 }else r[j]=mod(r[j]+v);
 if(d>0){let k=offs[d-1]+Math.floor(i/30);r[k]=mod(r[k]-v);n++}
 maxFan=Math.max(n,maxFan);ok(read(d,i)===x[j]);writes++;
 if(t%100===99)for(let d=0;d<4;d++)for(let i=0;i<sizes[d];i++){
  ok(read(d,i)===x[offs[d]+i]);checks++;
 }
}
console.log({cov,hist,impulse,fan,slots:N,writes,checks,maxFan});
~~~

Fresh execution of the equivalent component calculation on 15 December 2026 returned:

~~~text
family covariance comparisons: 600
endpoint multiplicities:
  depth 1 {1:30}
  depth 2 {4:30,6:40,10:48,30:2}
  depth 3 {120:2,200:48,216:40,284:30}
child impulse cases: 90
fan-out census: {1:1,2:7,3:14,4:8}
independent recursive slots: 27931
selective writes: 1000
full snapshot readback comparisons: 279310
maximum observed write fan-out: 5
~~~

All fresh assertions passed. The impulse checks include zero and both nonzero ternary deltas at each child. The ten full snapshots check all levels against a direct logical oracle. This small fresh audit does not reproduce the 40-coordinate tensor decoder, packed full-width endurance, contact scheduler or hardware integration.

## Research provenance

The following internal Math repository source blobs record the research genealogy. Private source availability and priority dates are not independently authenticated.

| Source | Date | Git blob |
|---|---|---|
| Full pentlet clock exchange and mobile recovery | Dec 8 | 2754e287a97a059df0f5167674172de4d28b0217 |
| Pentlet width stress | Dec 8 | 4e636e0396b915118e83f3bde30975689a0cad01 |
| 216 triplet-native architecture baseline | Dec 14 | c3198f8413b1fffbb11a2f5e54efcaa8ee8d9803 |
| Recursive native prefix and parent constraint | Dec 14 | 19248835f124e39ef0deb386a2e98cf383cef3bc |
| Native 5×3×2 recursive coexistence | Dec 14 | c2e852b02560614c74bb46b21a4b4b05fbc0be95 |
| Q8 recursive residual contact | Dec 14 | b6388ee0147763d819e3e4ea5ae49fd805e39991 |
| H3 full-width packed depth-three benchmark | Dec 14 | 61332d971dc655e72e7926589020882a90393728 |
| H3 packed depth-three endurance and fault benchmark | Dec 14 | 514c80c800b5384de6e358eb756eab3e05102f22 |
| Oriented cascade full-state endurance benchmark | Dec 15 | 29a5678a119e7c8ff8fd17768f9ba5088e7c9ace |

Companion public-review papers: [003 — Golden fold](003_Scalar_Invariant_Golden_Fold_and_Information_Preservation.md), [004 — Temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md), [005 — String Mathematics](005_String_Mathematics_Foundations_and_Generalized_Discrete_Calculus.md), [006 — Geometric memory](006_Geometric_Memory_and_Dynamic_Persistence.md), [007 — Ordered holonomy](007_Ordered_Holonomy_and_Native_Relational_Computation.md).

Integer coordinate transforms, group actions, tensor products, Smith normal form, reversible gates and hierarchical residuals are established mathematical tools. The contribution under review is their explicit native combination and operational specialization on the IAM carrier. The historical software benchmarks require their source packages for independent replication; the fresh recursive test is self-contained here. The complete architecture remains a research program rather than a qualified integrated device.

**Review status:** author research preprint, AI-assisted synthesis, not peer reviewed. Independent mathematical, software and hardware review invited.
