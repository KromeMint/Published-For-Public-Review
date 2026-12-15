# Faithful golden reduction of the icosian carrier and its finite-field orbit structure

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M004 · 15 December 2026 · Version 1.0

## Abstract

We replace the exhaustive pairwise norm certificate of the native 600-cell by a direct coordinate proof of faithful reduction over every field of odd characteristic admitting the golden quadratic. The argument also proves separation over arbitrary nonzero commutative target rings with two invertible. A constructive quaternion splitting realizes the reduced carrier as a subgroup of SL(2,Fq), without requiring an abstract subgroup-classification argument. We give the necessary and sufficient finite-field condition, identify the minimum residue extension, and classify every orbit on nonzero two-dimensional vectors, including the exceptional stabilizers in characteristics three and five. These results link golden coefficient arithmetic, the signed icosian carrier and its finite-field realizations. The underlying finite subgroup classification is classical; the contribution here is the direct coordinate derivation, ring-level separation and explicit orbit formulas in the framework's conventions.

## 1. Golden arithmetic and carrier

Put R=Z[φ], where φ²=φ+1, and ψ=1−φ. Write a+bφ as the pair (a,b). Multiplication and the unit shift are

(a,b)(c,d)=(ac+bd,ad+bc+bd),  
φ(a,b)=(b,a+b).

The 120 vertices of the regular 600-cell, identified with unit Hamilton quaternions, are:

* Eight signed coordinate axes.
* Sixteen independent sign choices of (1,1,1,1)/2.
* Ninety-six even coordinate permutations of (0,±1,±φ,±(φ−1))/2 with independent nonzero signs.

This is the binary icosahedral group G=2I, abstractly SL(2,F5), with center {±1} and quotient A5. All coordinates belong to R[1/2]. Quaternion multiplication uses i²=j²=k²=ijk=−1.

For any field k of characteristic not two with a root t of T²−T−1, the coefficient substitution φ→t is a ring homomorphism. Applied to the explicit vertices it is compatible with quaternion multiplication. The image consists of norm-one quaternions in the Hamilton quaternion algebra over k. The question is whether the 120 labels remain distinct.

## 2. Direct coordinate separation

**Theorem 1.** Every substitution of a root t of T²−T−1 into a field of characteristic other than two preserves all 120 distinct vertices.

Proof. Work with doubled coordinates, since two is invertible. The axis family has one nonzero coordinate, the half-unit family has four and the golden family has three. The three families cannot intersect after substitution: t and t−1 are units, because t(t−1)=1. Within the axis and half-unit families every sign and support distinction survives.

In the golden family the three squared nonzero magnitudes are

1, t²=t+1, (t−1)²=2−t.

Neither golden square can equal one: that would force t=0 or t=1, contradicting the defining equation. Thus the locations of zero and of signed one are uniquely recoverable from any reduced doubled vertex.

The remaining two positions contain signed t and signed (t−1). When their squares differ, their locations are also recoverable. When their squares coincide, 2t=1, which forces characteristic five after substitution into t²−t−1=0. Even in this exceptional case the locations are determined: once the positions of zero and one are fixed, exactly one of the two orders of the remaining distinct formal labels gives an even permutation of the original four labels. This recovers their formal assignment without relying on unequal magnitudes.

All nonzero magnitudes have distinct positive/negative labels in the sense that a unit cannot equal its own negative when two is invertible. Hence the signs are then uniquely recoverable. This proves injection, including the ramified prime five. QED.

The term squared magnitude in the proof refers only to the coordinate square, not to an ordering or positive metric on k.

**Corollary (arbitrary coefficient rings).** Let B be a nonzero commutative unital ring with two invertible, and let R[1/2]→B be any unital homomorphism. The 120 carrier vertices remain distinct in B^4. Moreover for every pair of different vertices, their four coordinate differences generate the unit ideal of R[1/2].

Proof. If two vertices collide over B, their images collide over any residue field at a maximal ideal of B. Such a field has characteristic other than two, contradicting Theorem 1. For the ideal assertion, if the difference ideal is proper it is contained in a maximal ideal of R[1/2]; reduction there gives the same contradiction. QED.

This is stronger than testing individual finite primes. It also replaces the exhaustive norm-gcd argument of public preprint 008 with a short structural proof. The even permutation restriction is essential at characteristic five.

## 3. Explicit splitting and the finite-field criterion

Let k=Fq, q an odd prime power, and suppose t is a golden root in k. There exist a,b in the prime field with a²+b²=−1: in an odd finite field the sets of squares and of −1 minus squares each contain (p+1)/2 distinct elements, hence intersect.

Define

$$
I=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
J=\begin{pmatrix}a&b\\b&-a\end{pmatrix},\qquad K=IJ.
$$

Then I²=J²=K²=−Id and IJ=−JI. The matrices Id,I,J,K are linearly independent: Id and I span the scalar-plus-skew subspace, while J and K span the symmetric trace-zero subspace because a²+b²=−1 is nonzero. Thus the substitution i→I,j→J,k→K realizes the Hamilton quaternion algebra as the entire matrix algebra M2(k). Direct expansion gives

det(w Id+x I+y J+z K)=w²+x²+y²+z².

By Theorem 1 the reduced carrier embeds faithfully in SL(2,k) and its central sign is −Id.

**Theorem 2.** A faithful two-dimensional special-linear representation of the abstract group 2I over Fq exists exactly when the characteristic is odd and the golden polynomial has a root in Fq.

Proof of sufficiency is the construction above.

For necessity in odd characteristic different from five, a faithful representation sends an element of order five to a matrix of exact order five. Over an algebraic closure its two eigenvalues are λ and λ⁻¹ for a primitive fifth root λ, because the determinant is one and X^5−1 is separable. The trace c=λ+λ⁻¹ lies in Fq and obeys c²+c−1=0, by the fifth-root geometric sum. Thus t=c+1 solves the golden polynomial. In characteristic five the polynomial already has the root three.

In characteristic two the nontrivial central involution of 2I would have to map to a nonidentity unipotent two-by-two matrix. Such a matrix is conjugate to Id plus one nonzero nilpotent Jordan block. Its centralizer in GL2 consists of matrices of the form a Id+b N with a nonzero, an abelian group. Since the involution is central, the whole image would lie in this abelian centralizer, contradicting the nonabelian nature of 2I. QED.

By quadratic reciprocity (5/p)=(p/5) for odd p≠5, the minimum residue extension degree is

* 1 for p≡1 or 4 mod5;
* 2 for p≡2 or 3 mod5;
* 1 for p=5.

For odd characteristic p≠5 the same statement over F_(p^e) means e must be a multiple of that minimum degree. Characteristic two admits no faithful two-dimensional representation even over an algebraic closure.

The subgroup criterion and the exceptional isomorphism at p=5 are classical results. This proof is included because it comes directly from the explicit golden carrier and quaternion arithmetic rather than invoking the full classification of finite subgroups of SL2.

## 4. Exact nonzero-vector orbit theorem

Let H be the faithful image in SL(2,Fq), with q odd and admitting the golden root, and let H act on V=Fq². This two-dimensional matrix module is a particular algebraic realization of the carrier; it is not the 120-vertex permutation module or a physical particle state.

**Lemma.** Every stabilizer of a nonzero vector is a p-group, where p is the characteristic.

Proof. Complete the vector to a basis. A determinant-one matrix fixing the first basis vector has the form [[1,c],[0,1]]. These matrices form an additive unipotent group isomorphic to the additive group of Fq. Every subgroup is therefore a p-group. QED.

**Theorem 3.** The nonzero-vector orbits are completely described as follows.

If p is neither three nor five (and hence p≥7), every nonzero vector has trivial stabilizer and the number of orbits is

$$
N_{120}=(q^2-1)/120.
$$

If p=3, the possible orbit sizes are 40 and 120. There are exactly

$$
N_{40}=(q-1)/4,\qquad
N_{120}=(q-1)(q-9)/120.
$$

If p=5, the possible orbit sizes are 24 and 120. There are exactly

$$
N_{24}=(q-1)/4,\qquad
N_{120}=(q-1)(q-5)/120.
$$

A zero count means that orbit type is absent. In every case the zero vector is one additional singleton orbit.

Proof. The group order is 120=2³·3·5. The stabilizer lemma and Lagrange's theorem imply trivial stabilizers away from characteristics three and five.

At p=3 or five every nontrivial p-subgroup is cyclic of order p. A nonidentity element of order p has minimal polynomial (X−1)², so it fixes exactly one line. Every nonidentity member of the same cyclic subgroup fixes that same line.

Different order-p subgroups cannot fix the same line pointwise: otherwise their generated subgroup would lie in a conjugate of the additive unipotent group and be a p-subgroup of H, which would have to have order at most p. Their distinct fixed lines therefore have disjoint nonzero vectors. A5 has 20 elements of order three and 24 elements of order five, and each such odd-order element has a unique lift of that same order to 2I (the other lift has twice the order). Hence there are ten order-three subgroups and six order-five subgroups in H.

In characteristic three exactly 10(q−1) nonzero vectors have stabilizer order three, while the rest have trivial stabilizers. Divide these counts by orbit sizes 40 and 120 respectively to get the displayed formulas. In characteristic five use 6(q−1) and orbit size 24 in the same argument. QED.

An equivalent statement is that the orbit exceptional locus consists of ten distinct projective directions in characteristic three, six in characteristic five and none in the other admitted odd characteristics. These counts describe pointwise fixed vectors. Setwise projective-line stabilizers can be larger and are not classified by this theorem.

## 5. Smallest fields and representative examples

| Characteristic | Smallest field | Nonzero-vector orbit population |
|---:|---:|---|
| 3 | F9 | 2 orbits of size 40 |
| 5 | F5 | 1 orbit of size 24 |
| 7 | F49 | 20 orbits of size 120 |
| 11 | F11 | 1 orbit of size 120 |
| 13 | F169 | 238 orbits of size 120 |
| 19 | F19 | 3 orbits of size 120 |
| 29 | F29 | 7 orbits of size 120 |

At p=5 the group image equals SL(2,F5), because the latter has order 5(5²−1)=120. At p=3 the smallest admissible field is F9; all 80 nonzero vectors lie on the ten exceptional lines. At p=11 the group acts regularly on the 120 nonzero vectors.

These are exact orbit statements about the given finite linear module, not claims about a universal memory state population. The underlying quaternion carrier itself always has 120 distinct elements, including when the module has a different number of vectors.

## 6. Preservation of the signed arithmetic clock

For the declared native two-sided clock C(q)=u q v, with

u=(−φ+j+(φ−1)k)/2,  
v=(1+i+j+k)/2,

the generator orders are five and six. Theorem 1 ensures that every group relation and every distinction of carrier labels survives any of the allowed reductions. Therefore its exact signed carrier period remains thirty and the half-return remains C^15(q)=−q, with four disjoint signed cycles. A reduced module's vector stabilizers do not shorten this carrier permutation. Distinguishing these two actions is crucial.

The same principle applies to any composition of group permutations and to ordered finite paths when the full path labels are retained. It does not automatically preserve ranks of arbitrary linear combinations, metrics defined by positivity, or the independence of a chosen observation matrix; M001 supplies examples of integral and modular rank changes.

## Appendix: exact computational reproduction

The following dependency-free Node.js script regenerates the doubled vertices and their matrix images over each split residue field or the irreducible quadratic extension for odd primes through 97. Elements of the latter field are encoded by a+p b for a+b t; field operations use t²=t+1. For split fields the second coordinate is always zero. It checks determinants, distinct images, trace-two census, closure on the first five residue realizations, and complete vector orbit partitions for fields of size at most 49.

~~~js
const z=[0,0],o=[1,0],P=[0,1],Q=[-1,1],key=JSON.stringify;
const neg=a=>a.map(x=>-x);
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
 if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>x>y).length,0)%2)continue;
 for(let m=0;m<8;m++){
  const q=[z,...[o,P,Q].map((x,j)=>(m>>j&1)?x:neg(x))];
  V.push(p.map(i=>q[i]));
 }
}
let fields=0,det=0,pairs=0,trace=0,orbitVectors=0,orbits=0,closure=0;
for(const p of [3,5,7,11,13,17,19,23,29,31,37,41,43,47,
 53,59,61,67,71,73,79,83,89,97]){
 const mod=x=>(x%p+p)%p;
 const roots=Array.from({length:p},(_,i)=>i)
 .filter(i=>mod(i*i-i-1)===0);
 for(const root of roots.length?roots:[null]){
  const q=root===null?p*p:p;
  const A=(x,y)=>mod(x%p+y%p)+p*mod(Math.floor(x/p)+Math.floor(y/p));
  const N=x=>mod(-(x%p))+p*mod(-Math.floor(x/p));
  const M=(x,y)=>{
   let a=x%p,b=Math.floor(x/p),c=y%p,d=Math.floor(y/p);
   return mod(a*c+b*d)+p*mod(a*d+b*c+b*d);
  };
  const sub=(x,y)=>A(x,N(y));
  const val=([a,b])=>root===null?mod(a)+p*mod(b):mod(a+b*root);
  let aa,bb;
  for(let a=0;a<p&&aa===undefined;a++)for(let b=0;b<p;b++)
   if(mod(a*a+b*b+1)===0){aa=a;bb=b;break}
  ok(aa!==undefined);const half=(p+1)/2;
  const G=V.map(v=>{
   let [w,x,y,z]=v.map(val),u=A(M(aa,y),M(bb,z));
   let s=sub(M(bb,y),M(aa,z));
   return [A(w,u),A(x,s),sub(s,x),sub(w,u)].map(v=>M(v,half));
  });
  ok(new Set(G.map(key)).size===120);pairs+=7140;fields++;
  let tr2=0;
  for(const [a,b,c,d] of G){
   ok(sub(M(a,d),M(b,c))===1);det++;
   if(A(a,d)===2&&key([a,b,c,d])!==key([1,0,0,1]))tr2++;
   trace++;
  }
  ok(tr2===(p===3?20:p===5?24:0));
  const prod=(g,h)=>[
   A(M(g[0],h[0]),M(g[1],h[2])),A(M(g[0],h[1]),M(g[1],h[3])),
   A(M(g[2],h[0]),M(g[3],h[2])),A(M(g[2],h[1]),M(g[3],h[3]))
  ];
  if(p<=11){
   const set=new Set(G.map(key));
   for(const g of G)for(const h of G){ok(set.has(key(prod(g,h))));closure++}
  }
  if(q<=49){
   let seen=new Set([0]),histo={};
   for(let x=0;x<q;x++)for(let y=0;y<q;y++){
    const k=x*q+y;if(seen.has(k))continue;
    let orb=new Set(G.map(([a,b,c,d])=>
     A(M(a,x),M(b,y))*q+A(M(c,x),M(d,y))));
    ok(orb.size===120||orb.size===120/p);
    for(const k of orb){ok(!seen.has(k));seen.add(k)}
    histo[orb.size]=(histo[orb.size]??0)+1;orbits++;
   }
   ok(seen.size===q*q);
   let special=(p===3||p===5)?(q-1)/4:0;
   ok((histo[120/p]??0)===special);
   ok((histo[120]??0)===(q*q-1-special*120/p)/120);
   orbitVectors+=q*q-1;
  }
 }
}
ok(fields===34&&det===4080&&pairs===242760&&trace===4080
 &&closure===72000&&orbitVectors===10424&&orbits===89);
console.log({fields,det,pairs,trace,closure,orbitVectors,orbits});
~~~

Fresh execution of the equivalent component calculation on 15 December 2026 returned:

fields: 34
det: 4080
pairs: 242760
trace: 4080
closure: 72000
orbitVectors: 10424
orbits: 89

Here the pair count is the number of distinct unordered label pairs certified by the 34 set-cardinality tests; it is not the number of separately executed pairwise equality assertions. The orbit-vector count includes separate split embeddings at the same field size. No floating-point golden ratio was used. The general proofs are independent of this finite range.

## References and positioning

* John Voight, Quaternion Algebras, Graduate Texts in Mathematics 288 (2021), https://doi.org/10.1007/978-3-030-56694-4 . Standard quaternion splitting, unit groups and binary icosahedral arithmetic.
* Prime Framework preprints 004 and 008, https://github.com/KromeMint/Published-For-Public-Review . Signed clock and earlier norm-gcd separation proof.
* The classical Dickson classification of subgroups of finite special/projective linear groups supplies the broader context for the embedding criterion. We do not claim the criterion or the exceptional group isomorphism as new.

The direct coordinate proof explicitly resolves the collision of the two golden squared magnitudes in characteristic five. The orbit census is obtained by an elementary stabilizer argument from the same realization. These are presented as standalone constructive derivations and a specific orbit classification, not as an exclusive originality or priority claim. The prior literature contains substantial related group and representation theory; fuller novelty screening remains appropriate. AI-assisted synthesis and exact verification; not peer reviewed.
