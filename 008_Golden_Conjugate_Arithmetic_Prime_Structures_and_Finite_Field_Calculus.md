# Golden Conjugate Arithmetic, Native Prime Structures and Finite-Field Calculus

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 008 · Version 1.0 · 15 December 2026**

## Abstract

The golden integer shift induces a projective permutation over each prime field. Its signed determinant with the initial direction is exactly the Fibonacci String multiplied by the golden norm. This gives a common return period for every nonfixed direction, with zero, one or two fixed directions according to the arithmetic type of the prime. The resulting orbit identity recovers the prime from the period, orbit population and fixed-direction excess. The golden norm-one curve supplies a second finite geometric representation, with a constant signed chord determinant and an exact modular area. An independent finite certificate on all 7,140 unordered pairs of the native 600-cell shows that its 120 signed vertices remain distinct in every odd residue characteristic, including the ramified prime five. Consequently the specified H30 clock descends without loss of its four signed cycles. We distinguish finite-difference calculus from formal polynomial differentiation in positive characteristic and derive the exact degree range for polynomial integration. A fresh audit reproduces the first-200-prime census, 45 norm-one curve populations and all pairwise carrier norm certificates. These results concern exact algebraic structure, not a demonstrated general-purpose factoring speedup, physical geometry over finite fields, or a new cryptographic attack.

## 1. Native golden scalar arithmetic

Let

$$
\phi^2=\phi+1,\qquad \psi=1-\phi,\qquad \phi\psi=-1,
$$

where the real embedding takes $\phi=(1+\sqrt5)/2$. The native coefficient ring is $R=\mathbb Z[\phi]$. A pair $(a,b)$ represents $a+b\phi$ and obeys

$$
(a,b)(c,d)=(ac+bd,ad+bc+bd),
$$

$$
\sigma(a,b)=(a+b,-b),\qquad N_G(a,b)=a^2+ab-b^2.
$$

Golden conjugation $\sigma$ exchanges $\phi$ and $\psi$; the norm is the product of the two conjugates. The norm is multiplicative, and an element is a unit of $R$ exactly when its norm is $\pm1$.

Multiplication by $\phi$ is the integer-lane shift

$$
T(a,b)=(b,a+b),\qquad T^{-1}(a,b)=(b-a,a).
$$

Its determinant is $-1$. The operation is reversible over every residue ring, since its inverse has integer coefficients.

## 2. Theorem 1 — The golden norm is the directional comparative

Let $F_0=0$, $F_1=1$, $F_{n+2}=F_{n+1}+F_n$. The integer matrix $T$ satisfies $T^2=T+I$, hence induction gives

$$
T^n=F_{n-1}I+F_nT \quad(n\ge1).
$$

For $v=(a,b)$ and $w=(c,d)$ define the signed directional comparative

$$
D(v,w)=ad-bc.
$$

Then $D(v,Tv)=a(a+b)-b^2=N_G(v)$. Since $D$ is alternating and bilinear,

$$
\boxed{D(v,T^nv)=F_nN_G(v).}
$$

More generally, for $j\ge i$,

$$
D(T^iv,T^jv)=(-1)^iF_{j-i}N_G(v).
$$

Indeed simultaneous application of $T^i$ multiplies a two-vector determinant by $(-1)^i$. This proves both identities over the integers and therefore over every residue ring. The norm is a signed comparative of adjacent golden states, not a separately inserted real metric.

## 3. Theorem 2 — Three arithmetic types of golden prime reduction

For a known rational prime $p$, define the reduced algebra

$$
A_p=\mathbb F_p[X]/(X^2-X-1).
$$

Write $\phi$ for the image of $X$. The golden operations of section 1 descend identically. There are three cases:

| Prime type | Condition | Reduced algebra |
|---|---|---|
| Split | $p\equiv1,4\pmod5$ | $\mathbb F_p\times\mathbb F_p$ |
| Inert | $p\equiv2,3\pmod5$ | $\mathbb F_{p^2}$ |
| Ramified | $p=5$ | $\mathbb F_5[\varepsilon]/(\varepsilon^2)$, $\phi=3+\varepsilon$ |

**Proof.** For $p\ne5$, choose a primitive fifth root of unity $\zeta$ in an algebraic closure. Then $s=\zeta+\zeta^{-1}$ satisfies $s^2+s-1=0$, so $1+s$ satisfies the golden quadratic. Frobenius fixes $s$ exactly when $\zeta^p$ equals $\zeta$ or $\zeta^{-1}$, the two roots of $X^2-sX+1$. Thus the golden quadratic splits precisely when $p\equiv\pm1\pmod5$. Its roots are distinct because its discriminant is 5. Otherwise it is irreducible of degree two. At $p=5$, it is $(X-3)^2$. The descriptions of the quotient algebras follow. QED.

In the inert field the golden conjugation is the nontrivial Frobenius $x\mapsto x^p$. In the split algebra it exchanges the two coordinate projections. At the ramified prime it reverses the nilpotent coordinate.

A nonzero element need not be invertible in the split or ramified algebra. The inverse formula

$$
x^{-1}=\sigma(x)/N_G(x)
$$

applies precisely when its norm is a unit in the base field. The scalar arithmetic works at $p=2$, but the half-coordinate icosian carrier of section 7 requires odd characteristic.

### Scalar prime norm representations

The ring $R$ is Euclidean for $|N_G|$. Given a fraction in its fraction field, round its two rational coefficients to integers. The errors $u,v$ have absolute values at most $1/2$, so

$$
|u^2+uv-v^2|\le3/4<1.
$$

Multiplying the rounded error by the divisor yields a remainder of smaller absolute norm. Thus every ideal is principal.

A root $r$ of the golden polynomial modulo $p$ gives an evaluation map $R\to\mathbb F_p$ with kernel of additive index $p$. A principal generator $\alpha$ of this kernel satisfies $|N_G(\alpha)|=p$, since the determinant of multiplication by $\alpha$ is its norm. Conversely, if $|N_G(a+b\phi)|=p$, then $b\ne0$ modulo $p$ (otherwise both coefficients vanish and the norm is divisible by $p^2$); the residue $-a/b$ is a golden root. Hence a prime norm is possible exactly for split primes and five. Multiplication by $\phi$ can change its norm sign.

For example,

$$
5=(2+\phi)(3-\phi),\qquad
11=(3+\phi)(4-\phi).
$$

In an inert field, a zero norm implies both coefficients vanish modulo $p$. Consequently the exponent of an inert prime in a nonzero integer norm is even, by repeatedly removing the common factor from both coefficients. In particular $a^2+a-1=N_G(a+\phi)$ has no inert prime divisor. This restricts its prime divisors but does not imply its values are prime.

## 4. Theorem 3 — Uniform native prime-direction return

Consider the projective line $\mathbb P^1(\mathbb F_p)$ of nonzero pairs modulo common nonzero scalar. It has $p+1$ directions, represented by $[1:r]$ and the single direction $\infty=[0:1]$.

The golden shift acts by

$$
r\longmapsto (1+r)/r,\quad
0\longmapsto\infty,\quad\infty\longmapsto1.
$$

Its fixed finite directions satisfy $r^2-r-1=0$. Equivalently their norm vanishes. Let $f$ be the number of fixed directions and $\epsilon=f-1$. By Theorem 2,

$$
\epsilon(p)=
\begin{cases}
-1,&p\equiv2,3\pmod5,\\
0,&p=5,\\
+1,&p\equiv1,4\pmod5.
\end{cases}
$$

Define the Fibonacci rank of apparition $L=\rho(p)$ as the first positive index for which $F_L=0$ in $\mathbb F_p$. It exists because $T$ is invertible in a finite matrix group. The matrix identity in Theorem 1 implies $T^n$ is scalar exactly when $F_n=0$; these indices are precisely multiples of $\rho(p)$, since scalar powers form a subgroup of the cyclic group generated by $T$.

**Theorem.** Every nonfixed direction has minimum return period $L$.

**Proof.** A nonfixed direction $v$ has $N_G(v)\ne0$ in the field. By Theorem 1, the direction returns precisely when

$$
D(v,T^nv)=F_nN_G(v)=0.
$$

Since the norm is nonzero, this is equivalent to $F_n=0$. The first such positive index is $L$, independent of the direction. QED.

If $K$ counts nonfixed orbits, not individual projective addresses, the census gives

$$
\boxed{p+1=f+KL,\qquad p=KL+\epsilon.}
$$

Thus the native fixed-direction classification produces the exact relationships

* Inert: $p=KL-1$.
* Split: $p=KL+1$.
* Ramified: $p=5$, $f=1$, $K=1$, $L=5$.

The rank divides $p-\epsilon(p)$ for $p\ne5$. The exception at five is not an empirical irregularity: it is forced by the repeated golden root. The identity is a structural reconstruction from a complete orbit census, not a claim that such a census can be obtained efficiently for unknown large factors.

### Signed state versus directional state

At first projective return,

$$
T^L=sI,\qquad s=F_{L-1}\pmod p,\qquad s^2=(-1)^L.
$$

If $M$ is the full matrix order, then $M=L\operatorname{ord}(s)$ and $M/L$ is one of 1, 2, 4. For odd $p$ and odd $L$, the multiplier has order four; for even $L$ it has order one or two. This is the scalar analogue of the importance of retaining signed state in preprint 004. The projective periods here are prime-dependent and are not generally the IAM's local H30 clock period.

### Prime families

Define the finite family $\mathcal P_L=\{p\text{ prime}:\rho(p)=L\}$. Each prime belongs to exactly one family, and for $L\ge2$,

$$
p\in\mathcal P_L
\iff p\mid F_L
\text{ and }p\nmid F_{L/q}\text{ for every prime }q\mid L.
$$

This is the elementary order test applied to the cyclic scalar-return subgroup. Each family is finite because $F_L$ is a fixed nonzero integer. Different primes may share a rank, and the fixed-direction sign may differ within the same family. Necessary congruence conditions on $p$ do not by themselves certify primality.

## 5. Theorem 4 — Golden norm-one curve and modular oriented area

For odd $p\ne5$, define the norm-one curve

$$
G_p=\{a+b\phi\in A_p:N_G(a,b)=1\}.
$$

In the split case it is the multiplicative group of pairs $(x,x^{-1})$, of order $p-1$. In the inert case it is the kernel of the field norm $x\mapsto x^{p+1}$ in the cyclic group $\mathbb F_{p^2}^{\times}$, of order $p+1$. Both are cyclic; the group size is

$$
M=p-\epsilon(p).
$$

At $p=5$ the full ramified algebra has ten norm-one units. Indeed the units with norm one have scalar residue $\pm1$ and arbitrary nilpotent coordinate; their group is the direct product of cyclic groups of orders two and five, hence cyclic of order ten.

Choose a generator $g=a+b\phi$ and write $v_j$ for the coefficient pair of $g^j$, starting at $(1,0)$. The matrix of multiplication by $g$ is

$$
\begin{pmatrix}a&b\\b&a+b\end{pmatrix}
$$

and has determinant one. Thus for the entire closed traversal

$$
D(v_j,v_{j+1})=D(v_0,v_1)=b.
$$

Define the algebraic oriented shoelace area $\mathcal A$ of this declared polygon by half the sum of these determinants. Since $p$ is odd,

$$
\boxed{2\mathcal A=Mb=-\epsilon(p)b\quad\text{in }\mathbb F_p,\quad p\ne5.}
$$

At $p=5$ the complete traversal gives zero area residue because $M=10=0$ in the field.

This is a modular signed area, not a positive Euclidean measure; it depends on the prescribed traversal. It is an exact relation between a finite-field geometric String and its arithmetic type, not an improved algorithm for computing a quadratic character.

## 6. Theorem 5 — Bounded golden lift of integer Strings

Use the Fibonacci digit convention $F_2=1,F_3=2,\ldots$. Every nonnegative integer $N$ has a unique finite representation

$$
N=\sum_{i\ge2}d_iF_i,\qquad d_i\in\{0,1\},\quad d_id_{i+1}=0.
$$

This is the classical Zeckendorf representation. For completeness, greedy subtraction of the largest $F_k\le N$ leaves a remainder less than $F_{k-1}$, giving existence with no adjacent digits. For uniqueness, the largest allowed nonconsecutive sum below index $k$ is $F_k-1$ by induction. The largest differing digit between two words therefore cannot be cancelled by the smaller ones.

Lift this word to a golden element

$$
Z_N=\sum d_i\phi^i=A_N+N\phi,
$$

using $\phi^i=F_{i-1}+F_i\phi$. Its conjugate satisfies the exact bounds

$$
-\phi^{-2}<\sigma(Z_N)=A_N+N\psi<\phi^{-1}.
$$

The lower bound is the sum of the infinite negative odd powers beginning at index three, and the upper bound the sum of the infinite positive even powers beginning at index two. Every finite word lies strictly between these bounds. The interval has width one. Consequently

$$
A_N=\left\lfloor\frac{N+1}{\phi}\right\rfloor
$$

because the allowed integer interval is $(N/\phi-\phi^{-2},(N+1)/\phi)$ and the upper endpoint is irrational for $N\ge0$.

The lifted coordinate $N$ is retained exactly, with bounded conjugate. This does not make the lift multiplicative: in general $Z_{mn}\ne Z_m Z_n$. The construction is an integer representation, not an inversion oracle or evidence of a faster integer factorization method.

## 7. Theorem 6 — Native icosian carrier is preserved in every odd residue characteristic

Let $V$ denote the 120 unit quaternions at the vertices of the regular 600-cell:

* Eight signed coordinate axes.
* Sixteen independently signed vectors $(1,1,1,1)/2$.
* Ninety-six even permutations of $(0,\pm1,\pm\phi,\pm(\phi-1))/2$ with independent nonzero signs.

For distinct $q,r\in V$, set $d_i=2(q_i-r_i)\in R$ for the four coordinates. The finite exhaustive certificate in Appendix A gives the distribution of

$$
g(q,r)=\gcd_i|N_G(d_i)|.
$$

| Norm gcd | Unordered pairs |
|---:|---:|
| 1 | 6,656 |
| 4 | 480 |
| 16 | 4 |
| Total | 7,140 |

**Theorem.** The 120 vertices remain pairwise distinct under every odd-characteristic residue-field realization of the golden ring, including either split projection and the residue projection at the ramified prime five.

**Proof.** Suppose two reduced vertices coincide. Since two is invertible, every doubled coordinate difference maps to zero. Its norm is the product $d_i\sigma(d_i)$, an ordinary integer. This product then maps to zero regardless of the value of the second factor, so each norm is divisible by the residue characteristic. The gcd certificate would have an odd prime divisor. None does. Contradiction. QED.

The certificate is an exhaustive proof for the explicitly defined finite coordinate set. It is not an extrapolation from testing finitely many prime moduli.

In particular, quaternion multiplication and the two-sided representative clock of preprint 004,

$$
C(q)=g_5qg_6,\quad
g_5=(-\phi+j+(\phi-1)k)/2,\quad
g_6=(1+i+j+k)/2,
$$

reduce over these fields using only powers of two as denominators. Carrier injectivity preserves its 120 distinct states, four 30-point cycles, and antipodal half-return:

$$
C^{15}(q)=-q,\qquad C^{30}(q)=q.
$$

No shorter signed period can appear, because the reduction intertwines the permutations bijectively. This is a preservation theorem about the specified finite clock; it is not a claim that an arbitrary finite-field quaternion algebra has a positive metric, or that the full changing-orientation IAM atlas is reconstructed.

The representative clock's golden recurrence also reduces identically:

$$
P(E)=E^4+\phi E^3+\phi E^2+\phi E+1.
$$

Its four-tap antidifference from preprint 005 remains valid, since $P(1)=\phi^4$ is a unit in every reduced golden algebra. No real square root, floating-point normalization or field ordering is required.

## 8. Theorem 7 — Finite-field comparative calculus and the integration obstruction

Let $p$ be prime and $f(t)$ a formal polynomial over a field of characteristic $p$. The forward difference $\Delta=E-I$, where $E f(t)=f(t+1)$, obeys the same binomial and shifted-product identities as in preprint 005. These are integer-coefficient operator identities and remain true upon reduction.

For degree $d<p$, the Newton basis polynomials

$$
\binom tj=\frac{t(t-1)\cdots(t-j+1)}{j!},\qquad 0\le j\le d,
$$

are defined because $j!$ is invertible. Their forward differences are the preceding basis polynomials, so the boundary coefficient formula reconstructs $f$ exactly within that degree class.

For $d\le p-2$, the formal monomial primitive

$$
I_f(t)=\sum_{k=0}^d \frac{a_k}{k+1}t^{k+1},
\qquad f(t)=\sum_{k=0}^d a_kt^k,
$$

is defined and satisfies $I_f'=f$. The Newton-basis representation yields the same primitive up to an additive constant, because all the necessary denominators are invertible. Discrete antidifferences are also obtained by raising Newton indices one level in this range.

The degree restriction is essential. The formal derivative of $t^p$ is zero, even though $t^p$ is nonconstant as a formal polynomial. The monomial $t^{p-1}$ has no formal polynomial primitive: only a $t^p$ term could produce the required exponent, and its derivative is zero. In general the image of formal differentiation consists exactly of polynomials whose coefficients at exponents $kp-1$, $k\ge1$, vanish. This follows term by term.

Moreover, $t^p=t$ as a sampled function on $\mathbb F_p$, but not as a formal polynomial. Thus a derivative of a chosen polynomial representative is not intrinsically a derivative of an arbitrary finite sampled function. These are distinct types of mathematical data. No ordinary Riemann area or positive ordering is inferred from finite-field operations.

## 9. Fresh census and implications

The first 200 rational primes extend from 2 through 1223. Fresh exact enumeration gives:

| Type | Primes | Fixed directions per prime |
|---|---:|---:|
| Inert | 105 | 0 |
| Split | 94 | 2 |
| Ramified | 1 | 1 |

There are 111,787 projective directions in total, partitioned into 850 orbits including fixed points. The following sample illustrates the native relation.

| $p$ | $f$ | $L$ | $K$ | Relation |
|---:|---:|---:|---:|---|
| 2 | 0 | 3 | 1 | $3-1$ |
| 3 | 0 | 4 | 1 | $4-1$ |
| 5 | 1 | 5 | 1 | $5$ |
| 7 | 0 | 8 | 1 | $8-1$ |
| 11 | 2 | 10 | 1 | $10+1$ |
| 13 | 0 | 7 | 2 | $2(7)-1$ |
| 17 | 0 | 9 | 2 | $2(9)-1$ |
| 19 | 2 | 18 | 1 | $18+1$ |
| 23 | 0 | 24 | 1 | $24-1$ |
| 29 | 2 | 14 | 2 | $2(14)+1$ |
| 31 | 2 | 30 | 1 | $30+1$ |

The exact identities hold for every prime by the proofs, not only the first 200. The converse problem of recovering unknown prime factors efficiently is not established by this census. A uniform period or absence of fixed directions is not in itself a primality criterion for arbitrary composite moduli. This paper deliberately separates the established field geometry from prospective factorization algorithms.

### Earlier application benchmark: packed prime-sieve memory

The December 14 research records a conventional segmented Eratosthenes workload executed on a recursive IAM H3 resident representation. The host supplied the base primes and strike schedule; the IAM representation stored and updated the tags. The source reports exact agreement with an independent direct-byte sieve:

| Inclusive limit | Prime count | IAM marking time | Direct byte initialization and marking |
|---:|---:|---:|---:|
| 1,000,000 | 78,498 | 0.012670 s | 0.000614 s |
| 100,000,000 | 5,761,455 | 1.438616 s | 0.082868 s |
| 1,000,000,000 | 50,847,534 | 11.554017 s | 1.839642 s |

The billion-range reference allocated 250,907,424 resident bytes, against 1,000,000,001 bytes for the direct-byte control. A conventional packed bit sieve would use approximately 125 MB and was not timed. The IAM marking time was approximately 6.28 times slower than the byte reference on the reported run. Thus the result is evidence of successful operation of the resident representation, not a demonstrated performance advantage, autonomous native prime generation or silicon timing result. These historical benchmarks were not rerun for this release.

## Appendix A — Standalone exact verification

The following Node.js script requires no external packages. It reproduces the freshly executed finite census, curve traversal and carrier certificate. Number arithmetic here is restricted to small exact integers; no real approximation to the golden ratio is evaluated. The projective orbit census uses modular inverse tables for the audit, not an asserted table-free large-prime algorithm.

~~~js
function ok(x){if(!x)throw Error("assert")}
const mod=(a,p)=>((a%p)+p)%p;
const primes=[];
for(let p=2;primes.length<200;p++)
  if(!primes.some(q=>q*q<=p&&p%q===0))primes.push(p);
let pts=0,orbits=0,split=0,inert=0,ramified=0,conic=0,areas=0;
for(const p of primes){
  const inv=Array(p).fill(0);inv[1]=1;
  for(let i=2;i<p;i++)inv[i]=mod(-Math.floor(p/i)*inv[p%i],p);
  const T=r=>r===p?1:r===0?p:mod((1+r)*inv[r],p);
  let a=0,b=1,L=0;
  do{[a,b]=[b,(a+b)%p];L++}while(a!==0);
  let f=0,K=0;const seen=new Set();
  for(let r=0;r<=p;r++)if(!seen.has(r)){
    let j=r,n=0;
    do{ok(!seen.has(j));seen.add(j);j=T(j);n++}while(j!==r);
    if(n===1)f++;else{ok(n===L);K++}
    orbits++;
  }
  ok(p===K*L+f-1);
  ok(f===(p===5?1:[1,4].includes(p%5)?2:0));
  pts+=seen.size;
  if(f===2)split++;else if(f===0)inert++;else ramified++;
  if(p>2&&p<=199){
    const G=[];
    for(let a=0;a<p;a++)for(let b=0;b<p;b++)
      if(mod(a*a+a*b-b*b,p)===1)G.push([a,b]);
    const count=G.length;ok(count===(p===5?10:p-(f-1)));conic++;
    const mul=(x,y)=>[
      mod(x[0]*y[0]+x[1]*y[1],p),
      mod(x[0]*y[1]+x[1]*y[0]+x[1]*y[1],p)];
    let gen;
    for(const g of G){
      let x=[1,0],n=0;
      do{x=mul(x,g);n++}while(x[0]!==1||x[1]!==0);
      if(n===count){gen=g;break}
    }
    ok(gen!==undefined);
    let x=[1,0],s=0;
    for(let n=0;n<count;n++){
      const y=mul(x,gen),d=mod(x[0]*y[1]-x[1]*y[0],p);
      ok(d===gen[1]);s=mod(s+d,p);x=y;areas++;
    }
    ok(s===mod(count*gen[1],p));
  }
}
ok(primes.at(-1)===1223&&pts===111787&&orbits===850);
ok(split===94&&inert===105&&ramified===1&&conic===45&&areas===4234);
console.log({pts,orbits,split,inert,ramified,conic,areas});
const Z=[0,0],O=[1,0],P=[0,1],M=[-1,1],key=JSON.stringify;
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
    const q=[Z,...[O,P,M].map((x,j)=>x.map(t=>(m>>j&1)?t:-t))];
    V.push(p.map(i=>q[i]));
  }
}
ok(new Set(V.map(key)).size===120);
function gcd(a,b){
  a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;
}
const hist={};
for(let i=0;i<120;i++)for(let j=0;j<i;j++){
  let g=0;
  for(let k=0;k<4;k++){
    const a=V[i][k][0]-V[j][k][0],b=V[i][k][1]-V[j][k][1];
    g=gcd(g,a*a+a*b-b*b);
  }
  hist[g]=(hist[g]??0)+1;
}
ok(key(hist)===key({1:6656,4:480,16:4}));
let embeddings=0,vertices=0;
for(const p of primes.filter(p=>p>2&&p<=199)){
  const roots=Array.from({length:p},(_,r)=>r)
    .filter(r=>mod(r*r-r-1,p)===0);
  const maps=roots.length?
    roots.map(r=>v=>v.map(([a,b])=>mod(a+b*r,p))):
    [v=>v.map(([a,b])=>[mod(a,p),mod(b,p)])];
  for(const f of maps){
    ok(new Set(V.map(v=>key(f(v)))).size===120);
    embeddings++;vertices+=120;
  }
}
ok(embeddings===65&&vertices===7800);
console.log({hist,embeddings,vertices});
~~~

### Fresh verification record — 15 December 2026

Two independent isolated JavaScript executions of the equivalent component calculations returned:

~~~text
primes: 200, largest: 1223
directions: 111787, orbits: 850
split: 94, inert: 105, ramified: 1
norm-one curves: 45, determinant comparisons: 4234
norm gcd census: {1: 6656, 4: 480, 16: 4}
residue-field realizations: 65
reduced vertex cases: 7800
~~~

All fresh assertions passed. The 7,140-pair certificate, rather than the finite list of reduction examples, proves universal odd-characteristic injectivity. The full historical clock, chord-diamond, continuous integration and large sieve workloads were not re-executed. The bounded golden lift and the integration degree boundary are proved algebraically in the body.

## References and research provenance

* Stewart, R. A. L., *Prime Framework — Native Golden Prime Walks and Prime Families*, 7 December 2026. Math repository, PRIME_WALKS_AND_GOLDEN_CLOSURE.md, blob 7569b730e604535f101c2d8f58d84c9965383685.
* IAM internal corpus, *Prime words, golden norm rays, and the h30 winding fold*, 8 December 2026, blob ba5b92a2bd2343cfbc72cf0b0ed3863d118d3e1f.
* IAM internal corpus, *Exact prime-field curves and native clock reduction*, 8 December 2026, blob 952a50d642a1747067632820a1b24bea0679e3b6.
* Math repository, *IAM H3 packed recursive memory prime sieve benchmark*, 14 December 2026, blob a409c9024601a6a130c7b9e34ebb0a935b3f8d71.
* Companion preprints: [004 — Native temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md); [005 — String Mathematics](005_String_Mathematics_Foundations_and_Generalized_Discrete_Calculus.md); [006 — Geometric memory](006_Geometric_Memory_and_Dynamic_Persistence.md); [007 — Ordered holonomy](007_Ordered_Holonomy_and_Native_Relational_Computation.md).

Fibonacci ranks of apparition, finite-field splitting, Zeckendorf representations, algebraic norms, projective actions and characteristic-dependent differentiation are established mathematical concepts. This preprint presents their explicit relational combination and native icosian reduction in the Prime Framework. A comprehensive priority or novelty comparison against the mathematical literature has not been undertaken. Internal source identifiers document research genealogy; they are not independently authenticated priority dates, and the source repositories may remain private. The principal proofs and finite reproduction code are available within this publication.

**Review status:** author research preprint, AI-assisted synthesis, not peer reviewed. Independent reproduction and criticism invited.
