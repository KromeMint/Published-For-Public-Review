# Geometric Memory: Native Information Retention, Comparative Addressing and Dynamic Persistence

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 006 · Version 1.0 · 15 December 2026**

## Abstract

We develop a geometric memory model on the 120 signed unit icosians of the regular 600-cell. A memory site is selected by a native geometric relation rather than an externally assigned vertex-number table. Three distinct operational contracts are identified: stationary registration, co-moving transit, and reversible transfer between holonomies. The directed orthogonal edge domain is exactly the product of 120 base vertices and 30 pure unit directions; its 3,600 sites admit an exact clock/fiber chart under the representative H30 transport. This produces a 3,720-bit joint logical reference with stationary vertex and moving edge fields. A fresh exact software audit executes 500,000 ticks, 2,004 exchanges and 186,000 readback comparisons. We give proofs of geometric selection, transport covariance, reversible incidence gates, and the conditions under which dynamic state can be reconstructed without retaining its history. We also summarize earlier arrangement, radial-path and signed contact experiments, distinguishing explicit stored payloads from observation rank and conditional recursive capacity. The mathematical model establishes information-preserving operations on declared states, not physical memory density or cost-free storage.

## 1. Native geometry and the meaning of a memory location

Let $\phi=(1+\sqrt5)/2$, $\phi^2=\phi+1$. Let $G=2I$ be the 120 unit Hamilton quaternions forming the regular 600-cell:

* Eight signed coordinate axes.
* Sixteen independent sign choices of $(1,1,1,1)/2$.
* Ninety-six even permutations of $(0,\pm1,\pm\phi,\pm(\phi-1))/2$, with independent signs.

Write $g(q,r)=\operatorname{Re}(\bar q r)$ and use doubled exact golden coordinates $(a+b\phi)/2$. Numerator multiplication is

$$
(a,b)(c,d)=(ac+bd,ad+bc+bd).
$$

The signed vertices form the registration domain. The pure unit direction set $U=\{u\in G:\operatorname{Re}(u)=0\}$ has 30 members. A geometric site is specified by an actual carrier relation, such as a vertex $q$ or the ordered directed edge $(q,qu)$. The coordinates and geometric relationships determine which site is selected. This is the precise sense in which the framework relates where and what: the site's identity is available from its native geometry and not an arbitrary external label. The value written at that site remains a separate variable unless a specified state encoding identifies it with the geometric configuration.

An implementation may use a packed layout, masks or a procedural decoder; these are representations of the geometric domain, not evidence that the physical cost of information storage has disappeared.

## 2. Theorem 1 — Exact geometric point selection

For $q,r\in G$ put $D=4g(q,r)$. By the native overlap census (preprint 002),

$$
D\in\{0,\pm4,\pm2,\pm2\phi,\pm2(\phi-1)\}.
$$

Define

$$
S(D)=\frac{(D+4)D^2(D^2-4)(D^2-4\phi^2)(D^2-4(\phi-1)^2)}{122880}.
$$

**Theorem.** $S(4g(q,r))=\delta_{qr}$.

**Proof.** Every permitted value except $D=4$ is a zero of the numerator. At $D=4$, the first three factors give $8\cdot16\cdot12$. The remaining product is $256-64[\phi^2+(\phi-1)^2]+16\phi^2(\phi-1)^2=80$. Thus the numerator is 122880, and $D=4$ is equivalent to $q=r$ by equality of unit vectors. QED.

A division-free Boolean selector can compare the exact numerator to 122880 or zero on the admitted domain. No such identity is asserted for arbitrary noisy, off-carrier input. The squared zero factor is redundant for interpolation but is retained from the native source construction.

The point selectors form orthogonal idempotents in the pointwise function algebra. A field $m$ can be expressed as

$$
m(q)=\sum_{r\in G}m(r)S(4g(q,r)).
$$

This representation separates the fixed geometry of selection from the independently variable payload coefficients. It is an explicit interpolation construction on the native carrier.

## 3. Theorem 2 — Directed orthogonal memory and independent function spaces

For every ordered orthogonal pair $(q,r)$ in $G$, set $u=\bar q r$. Then $u\in U$ by group closure and the orthogonality condition, and $r=qu$. Conversely every $(q,u)\in G\times U$ defines such an ordered pair. The constructions are inverse.

Hence the native directed orthogonal site space is

$$
\boxed{\mathcal E_\perp\simeq G\times U,\qquad |\mathcal E_\perp|=120\cdot30=3600.}
$$

The point selector on this domain factorizes:

$$
S_{\rm edge}((q,u),(r,v))=S(4g(q,r))S(4g(u,v)).
$$

For a coefficient field $K$, the spaces of independently assignable functions on $G$ and $\mathcal E_\perp$ have dimensions 120 and 3600. This is not constrained to the four-dimensional linear span of the quaternion coordinates: the pointwise function space is a different object from the ambient geometric vector space.

The ordered two-step orthogonal history $(q,qu,quv)$, with $u,v\in U$, has 108000 possible sites. The inverse reads $q$ and the successive relative quaternions, so the count does not merge different histories arriving at the same endpoint. If all three vertices are required to be mutually orthogonal, then $g(u,v)=0$ is additionally required. For any pure $u$ there are four pure $v$ perpendicular to it: conjugation is transitive on the order-four class, and for $u=i$ the four choices are $\pm j,\pm k$ by the explicit pure coordinates. This gives 14400 ordered mutually orthogonal triples, a subset of the 108000 path sites, not an additional disjoint memory field.

These dimensions are independent logical degrees of freedom only when the corresponding coefficients can be independently varied and read. For a finite alphabet of size $s$, a field of $N$ independent symbols has $s^N$ states, requiring at least $N\log_2 s$ information bits. An injective binary fixed-length encoding needs at least the ceiling of that number. Geometry does not remove this counting bound.

## 4. Theorem 3 — Native clock/fiber addressing and transport

Use the representative clock of preprint 004,

$$
T(q)=aqb,\quad a=(-\phi+j+(\phi-1)k)/2,\quad b=(1+i+j+k)/2.
$$

Here $a^5=b^6=1$, $T^{15}=-I$, $T^{30}=I$. The four disjoint H30 vertex orbits can be indexed by the coordinate anchors $-1,-i,-j,-k$ and phase $n\bmod30$. The comparative invariant and direct phase decoder are given in preprint 004; they do not require a stored 120-entry coordinate-address table.

Common transport of the endpoints of an edge acts as

$$
(q,qu)\longmapsto(Tq,T(qu)),\qquad
u'=(Tq)^{-1}T(qu)=b^{-1}ub.
$$

Let $H_3(u)=bub^{-1}$. This cyclically permutes the three imaginary coordinate axes. The 30 signed pure directions admit five disjoint families, each with three phases and two signs:

* The coordinate axes, with representative $i$.
* Four families represented by $(i\pm\phi j\pm(\phi-1)k)/2$.

Every pure direction is uniquely $u=(-1)^eH_3^t r_c$, with $c$ one of five families, $t\bmod3$, and $e\bmod2$. The uniqueness follows from the pure coordinate list: for a nonaxis direction the position of the unique magnitude-one doubled coordinate fixes the phase; its sign fixes polarity; the remaining two signs fix the family. For the axis family, position and sign suffice.

Under common transport $n$ advances to $n+1$ and $t$ to $t-1$. Therefore $j=(t+n)\bmod3$ is a co-moving invariant. With vertex-clock index $c_b$,

$$
\boxed{(c_b,c,e,j,n)\in4\times5\times2\times3\times30}
$$

is a bijective edge chart. Common transport leaves the first four coordinates invariant and increments the last. It organizes the 3600 directed edges into 120 lanes of 30 positions. For a binary field, multiplication by $X$ modulo $X^{30}-1$ rotates each lane by one. This is a logical packed coefficient implementation; the physical cost of its register and routing is not inferred.

An edge also has the geometric quarter-turn

$$
Q(q,r)=(r,-q),\qquad Q^2(q,r)=(-q,-r),\qquad Q^4=I.
$$

Because $T$ is linear and commutes with negation, $TQ=QT$. The order-four orientation is distinct from a sign-blind projected swap. Quarter-turns can move between representative clock orbits, but this alone does not establish their eligibility as chronological physical seams.

## 5. Three different memory processes

### 5.1 Registrative memory

A registered field $R:G\to K$ is stationary during a write-free tick:

$$
R'=R.
$$

A fixed query at $q$ retrieves $R(q)$, whereas a moving probe at $T^nq$ retrieves $R(T^nq)$. The return of the probe after 30 ticks does not imply that the data moved.

### 5.2 Transit memory

A moving field $M$ follows the push-forward rule on its site permutation $P$:

$$
M'(Px)=M(x).
$$

A co-moving probe retains the same payload in the absence of writes. A stationary probe generally sees changing data. For the edge space $P(q,r)=(Tq,Tr)$. For an independently defined dynamic tensor payload, the coefficients themselves may also evolve; then the appropriate inverse and readout contract is needed.

### 5.3 Holonomy-transit memory

An inter-holonomy transfer is a map $J$ from one declared carrier state space to another. If the source and destination update laws are $A_s,A_d$, exact phase covariance requires

$$
\boxed{A_dJ=JA_s.}
$$

If $J$ is invertible, the destination can reconstruct the source state, provided it retains the correct frame, polarity and any required phase or scale metadata. For invertible two-sided quaternion frame maps $J(x)=lxb$ (here the right factor is a general frame factor, not the fixed generator in section 4), the correspondence follows from $a_d l=l a_s$ and $h_s b=b h_d$ for $A_i(x)=a_i xh_i$.

For any finite sequence of such admissible transfers the product of the transfer maps is invertible. This proves preservation of the specified state, not that the route itself is encoded. A closed route can carry a nontrivial signed holonomy, while two routes with identical full action and elapsed time cannot be distinguished from that action alone. An independent history variable or an observation sensitive to differing holonomy is required.

The three processes must not be collapsed into one generic moving register. Their independence as logical fields can be tested; their independent physical realization is a separate engineering question.

## 6. Theorem 4 — Reversible incidence-restricted read/write exchange

For a registered binary symbol $a=R(q)$ and a moving edge symbol $b=M(q,u)$, define pickup and deposition:

$$
P(a,b)=(a,b+a),\qquad D(a,b)=(a+b,b).
$$

Over $\mathbb F_2$ both are involutions, and

$$
\boxed{PDP(a,b)=(b,a).}
$$

**Proof.** Pickup gives $(a,b+a)$; deposition gives $(b,b+a)$; final pickup gives $(b,a)$. The maps act on a specified incident vertex-edge pair. QED.

Disjoint gates commute when their underlying coordinates are disjoint. For arbitrary additive rings, the corresponding elementary shears invert by subtraction; the same three positive shears are not universally a swap in odd characteristic.

Stationary registration and moving transport cannot be assumed to commute with pickup. For example take a one-hot registered field at $q$, zero transit field, and $Tq\ne q$. Pickup at $q$ followed by common transport produces a nonzero transit symbol at the moved edge. Transport first and pickup at the moved edge reads the zero stationary symbol at $Tq$. The two results differ. This is a concrete reason to retain the distinct observation contracts and write chronology.

These gates are software/model constructions. They do not establish actual simultaneous physical ports, seam bandwidth or device-level energy cost.

## 7. Theorem 5 — Dynamic retention without a trajectory log

Let the write-free state evolve by an invertible operator $D$ on a finite-dimensional module. Suppose an observation window has a known linear map $\mathcal O$ with left inverse $\mathcal R$, so $\mathcal R\mathcal O=I$. A delayed observation beginning at step $n$ gives $y=\mathcal O D^n x_0$. Then

$$
\boxed{x_0=D^{-n}\mathcal R y.}
$$

This is immediate by substitution, and needs no stored sequence of past states. It requires the applicable elapsed index, the inverse transition and sufficient observations. Over an integer ring, a unimodular $D$ preserves invertibility under reduction to every residue ring. Its inverse can also be expressed by Cayley–Hamilton as a polynomial in nonnegative powers when the constant characteristic coefficient is a unit.

The December 8 dynamic carrier study reports a 40-coordinate tensor model, six resident packets, and a 48-read observation stack with an integral left inverse. Its recorded tests cover eight delayed recoveries, delays up to 1080 matched blocks, and coefficient widths up to 1,048,576 bits in a residue-ring case. Those results pertain to the specified tensor model with packet identity, polarity and known elapsed index. They are historical software evidence, not a new verification of its full matrix and eligible contact schedule in this release.

For live writes $x_{t+1}=D x_t+w_t$,

$$
x_n=D^n x_0+\sum_{t=0}^{n-1}D^{n-1-t}w_t.
$$

The write contribution must be known, summarized sufficiently or otherwise observable to recover the original opening state. Unknown writes can make distinct histories identical. Thus history-free retention of the current state does not imply arbitrary retrospective recovery of overwritten information.

## 8. Arrangement, radial channels and geometric information rank

### Arrangement

The December 8 arrangement audit reports all $6!=720$ placements of six distinguishable resident markers reachable by its specified contact schedule, with 720 complete reads and 4320 individual marker reads. This alphabet can encode nine whole binary bits, because $512\le720<1024$. The distinction is a property of distinguishable markers and writable arrangements under that schedule; it cannot be added automatically to the payload capacity of arbitrary undistinguished packets.

### Radial coefficient codec

The December 13 radial-path experiment uses three primitive symbols $a,b,c$ represented by four golden coefficients

$$
(X_0,X_1,Y_0,Y_1)=(-a,a-c,b,-c).
$$

They obey $X_0+X_1-Y_1=0$. The independent symbols can be recovered as $a=-X_0$, $b=Y_0$, $c=-Y_1$. Thus there are three independent coordinates, not four.

A simultaneous multiplication of $X$ and $Y$ by $\phi^2$ sends each coefficient pair $(z_0,z_1)$ to $(z_0+z_1,z_0+2z_1)$. The new syndrome $X'_0+X'_1-Y'_1=a-b-c$. Hence the fixed chart is not invariant under this scale action for arbitrary payload. An inverse with known scale and polarity is possible, but the moving chart or equivalent metadata is necessary. The one-arm seam identity of preprint 003 alone does not prove full aggregate compatibility.

### Comparative rank

If an observation is a linear map $C:K^N\to K^m$, its rank gives the dimension of the observable quotient, not additional payload storage. Recovery of every field requires injectivity. Extra anchors can separate its kernel. For example a difference on a connected graph loses constant vertex offsets, which one reference value restores.

The internal December 13 full-memory census reports rank 1320 for a 1440-coordinate nearest-edge field under its specified route comparison operator in binary and ternary fields; appending 120 anchor rows gives rank 1440. A separate 72-ring field is reported fully observable through combined temporal reads. Those rank claims refer to their specific historical comparison matrices and are not rerun here. Neither derived route contrasts nor repeated observations add independent coefficients to the underlying field.

## 9. Reconciled capacity and persistence evidence

The following are distinct reference models, not a sum of proven physical storage capacities.

| Domain or reference | Independent logical symbols | Evidence and scope |
|---|---:|---|
| Fixed registration vertices | 120 | Explicit binary field |
| Directed orthogonal transit edges | 3600 | Explicit binary field |
| Joint registered and orthogonal edge model | 3720 | Co-resident, 500000 ticks |
| Directed nearest-edge field | 1440 | Separate geometric domain and historical comparison audit |
| Antipodal decagon ring field | 72 | Separate historical observation audit |
| Mutually orthogonal ordered triples | 14400 | Geometric site count; subset of ordered paths |
| Ordered two-step orthogonal paths | 108000 | Geometric site count |
| Three-plane radial path model | 324000 | Explicit separate coefficient storage, 500000 ticks |
| Six-carrier signed scalar contact model | 6480000 | Explicit 30-state symbols, 30 ticks under a proposed gate schedule |

The fresh joint audit in Appendix A uses 3720 bits of logical payload (465 bytes if perfectly packed, excluding logic and overhead). This is an abstract packed allocation, not measured physical memory per 600-cell.

The December 12 historical joint audit reports 500000 ticks, 2008 swaps, 502 batches, 251 selected quarter-turn operations and 197160 readback checks. The December 13 radial audit reports 324000 independently populated symbols in each of binary and ternary versions, 500000 ticks each, 33048000 total payload checks and 5010 writes across both runs. Binary information is 324000 bits per binary run; ternary ideal information is $324000\log_2 3$ bits per ternary run (not the same as fixed-width two-bit ternary packing). The reported allocation was 86400 bytes per run in the lane-array implementation, excluding additional overhead. A complete chronological aggregate scalar seam was not executed in that study.

The December 14 historical signed contact audit reports six independently populated carriers with 6480000 GF2/3/5 joint 30-state symbols in completed CRT charts, 180 nonzero writes, 30 proposed signed pair exchanges, 30 ticks and 194400000 full decoded checks. The explicit operational byte array was 6480000 bytes excluding oracle, routing and scratch. These are stored independent symbols, not capacity generated by geometric addressing alone. The study uses a chosen common right generator and a particular scalar contact schedule. It does not establish the original full orientation atlas, general seam eligibility, or a 500000-tick result at that capacity.

These historical figures are attributed to the source notes rather than represented as new executions or independently authenticated hardware measurements.

## 10. Conditional recursive memory model and its information boundary

For a base field of $N$ independent symbols, $b$ independently populated child carriers per parent, and retained levels zero through depth $h$, the conditional count is

$$
M=N\sum_{j=0}^h b^j.
$$

If only leaves retain payload, the count is $Nb^h$ instead. Multiple independent planes multiply the count by their number. This is a counting consequence of the independence premise, not a proof that the geometry realizes that premise. Different prefixes may have the same endpoint and scale; to preserve independent child payloads they must retain distinct operational lineage or another separating state variable.

A single signed vertex has 120 possible states and needs seven bits as a fixed-width index; a single ray needs six. An explicit coordinate list with four bits per doubled scalar symbol would occupy 1920 bits (240 bytes) for 120 vertices, before logic or connectivity. A procedural generator may replace that list, but no hardware resource estimate follows merely from the formula. The explicit field allocation, geometric generator, dynamic control and any oracle or verification memory are distinct costs.

The decisive future experiment is to demonstrate independent payloads at overlapping lineage sites, execute actual eligible cross-scale transfers and overwrite one child without perturbing the other. Such a test must not simply assume a separately indexed backing store as evidence that geometry itself created those independent degrees of freedom.

## Appendix A — Fresh reproducible joint-field verification

The following Node.js program reconstructs the actual golden carrier, independently enumerates orthogonal endpoint pairs by dot product, confirms the product-domain representation, constructs common transport and its 30-position lanes, and tests 500000 successive packed updates. The comparison oracle stores stationary and co-moving values in separate arrays and uses inverse physical-edge permutations, not packed-lane positions. It is verification-only and is not used by the operational field. This particular reference uses a generated permutation layout and deterministic test patterns; the direct geometric decoder of section 4 is a separate earlier construction, not reimplemented by this audit.

~~~js
const Z=[0,0],O=[1,0],P=[0,1],M=[-1,1],key=JSON.stringify;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>a.map(x=>-x);
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],
  a[0]*b[1]+a[1]*b[0]+a[1]*b[1]];
const sum=a=>a.reduce(add,Z);
const dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i])));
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
function perm(a){
  return a.length?a.flatMap((x,i)=>
    perm(a.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]];
}
const V=[];
for(let i=0;i<4;i++)for(const s of [-1,1])
  V.push(Array.from({length:4},(_,j)=>i===j?[2*s,0]:Z));
for(let m=0;m<16;m++)
  V.push(Array.from({length:4},(_,j)=>[(m>>j&1)?1:-1,0]));
for(const p of perm([0,1,2,3])){
  if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>x>y).length,0)%2)
    continue;
  for(let m=0;m<8;m++){
    const q=[Z,...[O,P,M].map((x,j)=>(m>>j&1)?x:neg(x))];
    V.push(p.map(i=>q[i]));
  }
}
const ix=new Map(V.map((q,i)=>[key(q),i]));
ok(ix.size===120);
const U=V.filter(q=>key(q[0])===key(Z));ok(U.length===30);
const a=[[0,-1],Z,O,M],b=[O,O,O,O];
const T=V.map(q=>ix.get(key(qm(qm(a,q),b))));
const edges=[];
for(let i=0;i<120;i++)for(let j=0;j<120;j++)
  if(key(dot(V[i],V[j]))===key(Z))edges.push([i,j]);
const ei=new Map(edges.map((e,i)=>[key(e),i]));
ok(edges.length===3600);
for(let i=0;i<120;i++)for(const u of U)
  ok(ei.has(key([i,ix.get(key(qm(V[i],u)))])));
const E=edges.map(([i,j])=>ei.get(key([T[i],T[j]])));
const pos=Array(3600).fill(-1),order=[];
for(let i=0;i<3600;i++)if(pos[i]<0){
  let j=i;
  for(let n=0;n<30;n++){
    ok(pos[j]<0);pos[j]=order.length;order.push(j);j=E[j];
  }
  ok(j===i);
}
ok(order.length===3600);
let high=0n;
for(let i=29;i<3600;i+=30)high|=1n<<BigInt(i);
const low=((1n<<3600n)-1n)^high;
const shift=x=>((x&low)<<1n)|((x&high)>>29n);
let seed=123456789;
function rand(){
  seed=(Math.imul(seed,1664525)+1013904223)>>>0;
  return seed>>>31;
}
const r=Array.from({length:120},rand),m=Array.from({length:3600},rand);
let R=0n,B=0n;
for(let i=0;i<120;i++)R|=BigInt(r[i])<<BigInt(i);
for(let i=0;i<3600;i++)B|=BigInt(m[i])<<BigInt(pos[i]);
const bit=(x,i)=>Number((x>>BigInt(i))&1n);
let writes=0,checks=0;
const inv=Array(3600);E.forEach((j,i)=>inv[j]=i);
const powers=[Array.from({length:3600},(_,i)=>i)];
for(let n=1;n<30;n++)powers.push(powers[n-1].map(i=>inv[i]));
for(let t=1;t<=500000;t++){
  B=shift(B);
  if(t%997===0){
    for(let k=0;k<4;k++){
      const e=(t*17+k*719)%3600,i=edges[e][0],j=powers[t%30][e];
      const x=bit(R,i),y=bit(B,pos[e]);
      if(x!==y){R^=1n<<BigInt(i);B^=1n<<BigInt(pos[e]);}
      const old=r[i];r[i]=m[j];m[j]=old;writes++;
    }
  }
  if(t%10000===0){
    for(let i=0;i<120;i++){ok(bit(R,i)===r[i]);checks++;}
    for(let e=0;e<3600;e++){
      ok(bit(B,pos[e])===m[powers[t%30][e]]);checks++;
    }
  }
}
console.log({vertices:V.length,edges:edges.length,lanes:order.length/30,
  ticks:500000,writes,checks});
~~~

Fresh isolated JavaScript execution on 15 December 2026 returned:

~~~text
vertices: 120
edges: 3600
lanes: 120
ticks: 500000
writes: 2004
checks: 186000
~~~

All assertions passed. The four exchanges at each injection boundary are executed successively, not claimed to be physical parallel ports. The audit uses a deterministic high-bit pseudorandom pattern and checks 50 full snapshots; it is not exhaustive enumeration of all possible payloads or write schedules. The exact permutation and invertible gate identities give the broader mathematical guarantees under their premises. No silicon execution or historical full signed seam rerun is claimed.

## Research provenance

The primary internal source notes are identified here by Git blob SHA to preserve their genealogy; source repositories may remain private.

| Source (Math repository, IAM Geometric Observations) | Date | Blob |
|---|---|---|
| Dynamic information retention and arrangement-based memory | Dec 8 | b2217062c879c8dcf01d0402fe5015bbd627a396 |
| Native distributed geometric memory | Dec 10 | 363d61f2eab9b6a398ae5ad27c8679c54b33744b |
| Native independent orthogonal fiber addressing | Dec 10 | 6c4eb4173b37b2165f8a3514eead8cadc063009d |
| Memory process separation | Dec 12 | 6672bace8b4d402613eba9acf2ef485b6f2f215c |
| Joint vertex / transit / oriented-edge memory audit | Dec 12 | de748ac51a57f26936114c59e7d594e748d6b27a |
| 500,000 matched-block memory persistence audit | Dec 12 | 84277b6bec05ccdd364cd698220814533018f59f |
| Full memory and nested group census | Dec 13 | 4865828e38984022b33b7c94f7ddec68cd0c9043 |
| Radial seam codec and full path memory | Dec 13 | 65b3e87069e250036fe49c51486d2fa5a0336e95 |
| Signed scalar H30 memory qualification | Dec 14 | f8de76b179304862dea33b71d02c7136c4477730 |
| Full recursive memory calculator specification | Dec 14 | 75fb20e5a1a1e4e1d621b05e9a75d3aa22b1f478 |

Companion public-review preprints: [002 — Native quadratic overlap](002_Native_Quadratic_Overlap_and_Born_Rule_Correspondence.md); [003 — Scalar-invariant golden fold](003_Scalar_Invariant_Golden_Fold_and_Information_Preservation.md); [004 — Native temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md); [005 — String Mathematics](005_String_Mathematics_Foundations_and_Generalized_Discrete_Calculus.md).

Classical finite function spaces, reversible linear maps, permutation transport, information-counting bounds and observability are established mathematics. The research contribution under review is their explicit implementation and typed combination on native icosian geometry, including the geometric selectors, clock/fiber address, and separation of registrative, transit and inter-holonomy memory. Historical source dates are internal provenance, not independently authenticated priority claims. The fresh principal joint-field test is reproducible from this document alone. The larger historical experiments require their respective source implementations for independent replication.

**Review status:** research preprint, not peer reviewed. Mathematical reproduction, capacity accounting, and independent engineering tests are invited.
