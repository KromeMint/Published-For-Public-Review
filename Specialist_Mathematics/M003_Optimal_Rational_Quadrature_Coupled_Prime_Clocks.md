# Optimal rational quadrature for coupled prime-period comparative clocks

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M003 · 15 December 2026 · Version 1.0

## Abstract

A native two-plane icosian clock yields a swept-area integrand supported on two prime-period Fourier channels. We prove an exact minimum support theorem for rational quadrature on such channels: for distinct primes p,q the minimum is p+q−1, even allowing negative rational weights. We construct an attaining positive rule using the merged comparative boundary Strings of the two periods. More generally a matrix with uniform marginals on m and n independent labels needs exactly m+n−gcd(m,n) nonzero entries. Every minimal rational rule for distinct prime periods is determined by a spanning tree, with integer-scaled edge weights recovered by a leaf subtraction rule. For the native threefold/fivefold case we enumerate all 2,025 optimal supports on the 15-phase quotient; 360 carry strictly positive weights. This is a constructive specialization of cyclotomic and transportation-polytope mathematics to sparse geometric integration, not a claim of priority for the established support-graph theory.

## 1. Native area String and its frequency support

The regular 600-cell has a representative two-sided quaternion clock whose declared continuous lift rotates two orthogonal planes with frequencies 17 and 7 in phase θ=2πt/30. A linearly deformed curve has the form

$$
\gamma(\theta)=a\cos17\theta+b\sin17\theta+c\cos7\theta+d\sin7\theta
$$

for fixed vectors a,b,c,d in a real vector space. The swept-area bivector integrand is F=γ∧γ′. In a complex exponential expansion, the derivative multiplies frequency f by if. Wedges of a mode with itself vanish. The sums of distinct frequencies from {−17,−7,7,17} therefore give exactly the possible set

$$W=\{0,\pm10,\pm24\}.$$

This is a support bound for all fixed deformations, not a claim that every coefficient is nonzero for each individual curve. The closed swept area is π times the constant Fourier coefficient. At integer ticks t the two nonconstant channels have exact periods three and five respectively. The integrand is periodic on the 15-tick quotient even though the underlying signed carrier period is thirty. We seek a linear rule that extracts the constant coefficient for every function in this declared five-mode space. A particular curve with extra constraints can need fewer samples.

## 2. Exact quadrature and marginal equivalence

Let p,q be distinct primes. On the cyclic clock Z/(pq), consider the function space spanned over C by 1, exp(±2πit/p), exp(±2πit/q); redundant characters when p=2 are harmless. A quadrature is a list of rational weights w_t, whose sum is one, that annihilates both nonconstant characters and hence their conjugates.

By the Chinese remainder theorem, t corresponds uniquely to the pair (i,j)=(t mod p,t mod q). Arrange w_t in a p by q matrix W. Define row sums R_i and column sums C_j.

**Theorem 1.** A rational quadrature is exact on the stated function space if and only if R_i=1/p and C_j=1/q for every i,j.

Proof. Let ζ be a primitive p-th root. The row marginal polynomial R(Z)=Σ_i R_i Z^i has rational coefficients and degree at most p−1. If R(ζ)=0 then the irreducible polynomial Φ_p(Z)=1+Z+...+Z^(p−1) divides R. Thus R is a scalar multiple of Φ_p. Its value at one is one, so every coefficient is 1/p. The same argument proves uniform column margins. Conversely uniform margins cancel the nontrivial characters by the geometric-series identity. QED.

This argument specifically uses rational weights. For arbitrary real or golden-algebraic weights the cyclotomic minimal polynomial over their field can be smaller. No global minimum for unrestricted real weights is asserted here.

## 3. Sharp comparative support theorem

**Theorem 2.** Let W be any real m by n matrix with row sums 1/m and column sums 1/n. Negative entries are permitted. The minimum number of nonzero entries is

$$
\boxed{m+n-\gcd(m,n).}
$$

Proof (lower bound). Form its bipartite support graph with one vertex per row and column and an edge for every nonzero entry. Every vertex has an edge. A connected component containing a rows and b columns must have total row weight equal total column weight: a/m=b/n. Put d=gcd(m,n). The coprime integers m/d and n/d imply a is a positive multiple of m/d and b a positive multiple of n/d. Therefore at most d components exist. A graph on m+n vertices with at most d components has at least m+n−d edges. Signs do not affect this counting argument.

Proof (construction). Take the two boundary Strings i n, i=0,...,m, and j m, j=0,...,n, in the common interval [0,mn]. Merge their distinct entries in increasing order. Each consecutive interval lies in exactly one row cell [in,(i+1)n] and one column cell [jm,(j+1)m], ignoring endpoints of zero measure. Assign its integer length to that pair and divide by mn. The weights are positive; row totals are n/(mn)=1/m, column totals m/(mn)=1/n. There are exactly d+1 common boundary points including the two endpoints, hence (m+1)+(n+1)−(d+1)−1=m+n−d intervals. Each nonempty overlap is a single interval, so no pair is counted twice. This attains the lower bound. QED.

The merged-boundary construction is the uniform-marginal interval coupling (equivalently a northwest-corner transportation construction). Its presentation as a comparative String is an explicit constructive implementation, not a claim that interval coupling is new. The theorem is valid on independent row and column labels, regardless of coprimality. For the original single cyclic clock with the two residue labels, coprimality is essential to unrestricted CRT access to all pairs.

**Corollary.** For the rational-weight prime-period quadrature, precisely p+q−1 distinct phase samples are necessary and sufficient. The optimum can always be attained by positive rational weights, with denominators dividing pq.

## 4. Classification of optimal supports

For distinct primes p,q every feasible support graph is connected by the preceding component argument. An optimal support therefore has p+q−1 edges and is a spanning tree of K_(p,q). Conversely on any such tree there is a unique real solution with uniform margins.

To prove existence and uniqueness, multiply weights by pq so every row has prescribed total q and every column prescribed total p. At a leaf, its only edge weight is forced by its residual total. Subtract this weight from its neighbor's residual total and delete the leaf. Continue until one vertex remains. The last residual is zero by conservation of the difference of total row and column demands. All weights are integers at this scale. No edge weight can be zero: its removal would split the tree into components each satisfying a/p=b/q, impossible for a proper nonempty component. Some trees nevertheless give negative weights.

More explicitly, cutting an edge splits the tree. On the component containing its row endpoint, let a,b be the numbers of row and column vertices. The signed scaled edge weight is qa−pb, by subtracting the sum of the column equations from the sum of the row equations on that component. This is never zero. Consequently positivity is equivalent to qa>pb for every such oriented cut. This gives a direct combinatorial criterion and an exact leaf-only reconstruction.

There are p^(q−1)q^(p−1) labeled spanning trees of the complete bipartite graph, by the standard matrix-tree theorem. Thus there are exactly that many minimum signed supports, each with one rational rule. The positive rules form a subset; no general closed count of that subset is asserted.

## 5. Native optimal positive area rule

For p=3,q=5 the merged boundary Strings on [0,15] give the following rule (tick indices reduced modulo fifteen).

| Tick | Integer numerator over 15 |
|---:|---:|
| 0 | 3 |
| 1 | 1 |
| 6 | 2 |
| 7 | 3 |
| 8 | 2 |
| 13 | 1 |
| 14 | 3 |

The numerator totals are five in each residue modulo three and three in each residue modulo five. The frequency +24 has order five on the thirty-point clock, and multiplication of its residue index by four permutes the five characters. The frequency +10 has order three. Hence the rule is exact for W={0,±10,±24}, including the bivector integrand of section 1.

$$
\boxed{\mathcal B=\frac{\pi}{15}
[3F(0)+F(1)+2F(6)+3F(7)+2F(8)+F(13)+3F(14)]}
$$

Here F(t) denotes the derivative in θ evaluated at θ=2πt/30, not the derivative in tick t. For any shifted reference tick the same coefficients remain exact because the nonconstant modes acquire only unit complex multipliers. This replaces the earlier seven-point signed rule by a positive rule with the same optimal rational observation count. Since weights sum to one, the error in its constant-mode estimate is at most the maximum individual observation error in any norm (triangle inequality). No guarantee on integration of unmodeled frequencies or an arbitrary continuous curve is implied.

Exhaustive enumeration of the binom(15,7)=6,435 candidate supports finds 2,025 spanning trees, exactly 360 strictly positive and 1,665 signed with at least one negative weight. These counts use labeled phase positions on the 15-tick quotient, not equivalence classes under rotation, and each feasible support determines a unique rule.

## 6. Reproducible exact tests

The following dependency-free Node.js script reproduces the merged boundary checks for every m,n between 2 and 50 and the exhaustive native support census. It uses integers only; the exact Fourier cancellation follows from the uniform marginal proof rather than numerical cosine evaluation.

~~~js
function ok(x){if(!x)throw Error("assert")}
function gcd(a,b){return b?gcd(b,a%b):a}
let checks=0,example=[];
for(let m=2;m<=50;m++)for(let n=2;n<=50;n++){
 let i=0,j=0,edges=[];
 while(i<m&&j<n){
  let end=Math.min((i+1)*n,(j+1)*m);
  let w=end-Math.max(i*n,j*m);ok(w>0);
  edges.push([i,j,w]);
  if((i+1)*n===end)i++;
  if((j+1)*m===end)j++;
 }
 let r=Array(m).fill(0),c=Array(n).fill(0);
 for(let [i,j,w] of edges){r[i]+=w;c[j]+=w}
 ok(edges.length===m+n-gcd(m,n));
 ok(r.every(x=>x===n)&&c.every(x=>x===m));checks++;
 if(m===3&&n===5)example=edges.map(([i,j,w])=>
  [Array.from({length:15},(_,k)=>k).find(k=>k%3===i&&k%5===j),w])
  .sort((a,b)=>a[0]-b[0]);
}
let count=0,tree=0,pos=0,negative=0,zeros=0;
const all=Array.from({length:15},(_,k)=>[k%3,3+k%5]);
function go(start,arr){
 if(arr.length===7){
  count++;
  let d=Array(8).fill(0),r=[5,5,5,-3,-3,-3,-3,-3];
  let edges=arr.map(k=>all[k]),active=Array(7).fill(true),weights=[];
  for(let [a,b] of edges){d[a]++;d[b]++}
  for(let i=0;i<7;i++){
   let v=d.findIndex(x=>x===1);if(v<0)return;
   let e=edges.findIndex(([a,b],j)=>active[j]&&(a===v||b===v));
   let [a,b]=edges[e],w=v===a?r[a]:-r[b];
   weights.push(w);r[a]-=w;r[b]+=w;d[a]--;d[b]--;active[e]=false;
  }
  if(r.some(Boolean))return;
  tree++;
  if(weights.some(x=>x===0))zeros++;
  else if(weights.every(x=>x>0))pos++;else negative++;
  return;
 }
 for(let k=start;k<=15-(7-arr.length);k++)go(k+1,[...arr,k]);
}
go(0,[]);
ok(checks===2401&&count===6435&&tree===2025&&pos===360
   &&negative===1665&&zeros===0);
console.log({checks,example,count,tree,pos,negative,zeros});
~~~

Fresh equivalent component executions on 15 December 2026 returned 2,401 passing uniform-marginal constructions, the displayed seven weights, and the exhaustive support census above. The exact optimality theorems hold for all the stated dimensions, not just the tested range.

## References and novelty positioning

* N. Hähnle, S. Klee and V. Pilaud, Obstructions to weak decomposability for simplicial polytopes, https://www.ub.edu/comb/vincentpilaud/documents/publications/HahnleKleePilaud_DecomposabilityTransportationPolytopes_PAMS.pdf . Established transportation support-graph characterization.
* Tropical medians by transportation, Mathematical Programming, https://doi.org/10.1007/s10107-023-01996-8 . Uniform (central) transportation polytopes and integral vertex structure.
* Prime Framework preprints 004 and 009, https://github.com/KromeMint/Published-For-Public-Review . Source of the native two-plane lift, swept-area integrand and earlier seven-observation formula.

The individual ingredients (cyclotomic irreducibility, uniform marginal coupling, tree support, matrix-tree theorem) are established. The specific synthesis gives an optimality certificate, positive rule and complete minimum-support census for the native sparse area problem, plus the general rational clock formulation. No comprehensive priority claim is made. AI-assisted synthesis and exact verification; not peer reviewed.
