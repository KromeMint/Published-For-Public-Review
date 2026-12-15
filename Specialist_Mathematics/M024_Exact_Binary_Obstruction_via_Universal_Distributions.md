# Exact binary obstruction via the ordinary distribution and its two-primary layers

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M024 · 15 December 2026 · Version 1.0

## Abstract

We prove the integral conjecture posed in M023. For the comparative period signature kernel K_m and its elementary complementary/odd-prime distribution sublattice D_m, the finite quotient is (Z/2Z)^(2^(omega(m)-1)-1), for every integer m>=2. The proof identifies the half-translation quotient before imposing oddness with a direct sum of the odd-level universal ordinary distribution and successive relative distributions at the prime two. The relevant torsion is then exactly the degree-zero Tate cohomology for negation, with one trivial summand removed. Kubert's established cohomology calculations and inclusion theorems give the rank and exponent. This is a finite-level integral comparison, not a new proof of Kubert's theorem. In particular every saturated relation multiplier can be evaluated from elementary identities using at most one positive square root. A fresh exact bit-matrix calculation verifies 307 indices, including m=30030 with six distinct prime factors; eight additional integer Smith computations confirm the small-level exponent. The universal statement follows from the proof, not extrapolation.

## 1. Definitions and previous results

Fix m>=2, N=2m, and write m=2^a q with q odd. Denote the number of distinct prime factors of m by omega(m), and Euler's totient by totient(m). Let A_n=(1/n)Z/Z. Let E_m=Z^(m-1) with basis e_r, 1<=r<m.

The binary residue-signature matrix is S(t,r)=1 if the least residue of tr modulo N is below m, and zero otherwise, for t a unit modulo N. Residues zero and m are excluded by the column range. Put K_m=ker_Z S. M022 proves its rank is m-1-totient(N)/2 and that every vector in K_m gives a positive algebraic monomial in the periods

    I_(m,r) = integral from 0 to 1 of x^(r-1)/sqrt(1-x^(2m)) dx.

Define D_m by the elementary relations from M023:
* e_r-e_(m-r), 1<=r<m/2;
* for odd primes p|m, b=m/p, k=(p-1)/2, and 1<=r<b,

    d_(p,r) = sum_(j=0)^k e_(r+2bj)
              - sum_(j=k+1)^(p-1) e_(r+2bj-m) - e_(pr).

The corresponding period multipliers are cot(pi r/(2m)) and sqrt(p), respectively. M023 proves D_m subset K_m and Sat(D_m)=K_m. Hence K_m/D_m is precisely the torsion subgroup of E_m/D_m. The remaining question is its exact finite group structure.

## 2. The classical input

Write U(n) for the finite-level universal ordinary distribution: the free abelian group on symbols [x], x in A_n, modulo

    [z] = sum_(p x=z, x in A_n) [x], z in p A_n,

for every prime p dividing n. We use the established finite-level freeness and inclusion theorem: U(n) is free abelian of rank totient(n), and U(d) -> U(n) for d|n is an inclusion with free cokernel. The finite-level presentation and this theorem are stated in Anderson and Ouyang (2003), section 3.2, which credits Kubert.

The involution c acts by [x] -> [-x]. For a lattice L with involution c, write

    T^0(L) = ker(1-c)/(1+c)L,
    T^1(L) = ker(1+c)/(1-c)L.

These are the even and odd Tate cohomology groups of the two-element group. Both are killed by two. Their degrees are taken modulo two, and they have the standard long exact sequence for short exact sequences of involution modules.

We use three results from D. S. Kubert, The Z/2Z cohomology of the universal ordinary distribution, Bulletin de la S.M.F. 107 (1979), 203-224, DOI 10.24033/bsmf.1892:

1. Proposition 2.10 and Theorem 2.16: for n>1 odd or divisible by four, both T^i(U(n)) have F_2 dimension 2^(omega(n)-1), and the action of the unit group is trivial. For n=1, U(1)=Z[0] with c=1, so the dimensions in degrees zero and one are 1 and 0.
2. Proposition 3.2: if d is an admissible divisor of n (gcd(d,n/d)=1), with levels odd or divisible by four, the inclusion induces injections on both degrees of Tate cohomology. This includes d=1; alternatively the split origin summand directly proves this case.
3. Proposition 3.3: inclusions of levels with the same prime support induce isomorphisms on both degrees when there is no transition from 2 exactly dividing the lower level to 4 dividing the upper level. We use only lower levels divisible by four.

These are external established results. We supply the exact comparison with our comparative quotient below rather than claim that an observed Smith pattern alone establishes the theorem.

## 3. The half-translation module

Let W_N be the free abelian group on A_N modulo the following two families of relations:

    [x+1/2] = -[x],
    [z] = sum_(p x=z) [x]  for odd primes p|q and z in p A_N.

Negation c descends to W_N, since negation commutes with half-translation and with multiplication by odd primes. Multiplication by any unit of N also preserves these relations.

We claim an integral isomorphism

    E_m/D_m = W_N / ((1+c)W_N + Z[0]).

Indeed, kill [0] (and hence [1/2]) and impose [−x]=−[x]. The remaining generators can be represented by [r/N] for 1<=r<m. Combining the two sign rules yields [(m-r)/N]=[r/N], exactly the complementary generators. For z=pr/N with 1<=r<m/p, the odd-prime distribution has p preimages (r+2bj)/N, j=0,...,p-1, where b=m/p. Folding upper-half labels by the half-translation rule gives precisely d_(p,r)=0. At z=0 the relation is automatic because nonzero preimages pair with their negatives, while [0] cancels. At z=1/2 the relation is its half-translate because p is odd. All other target residues follow from these or from negation and half-translation. Thus there are no extra distribution relations, and the two presentations give inverse maps. This argument is integral; it does not divide by two.

### 3.1. Layer decomposition

Use the canonical additive primary decomposition A_N=A_(2^(a+1)) direct sum A_q. Write a symbol as [t,y] with t two-primary and y odd-primary. Half-translation changes only t, and its pair lies in the same exact-order layer if t has order >=4. The two t values 0 and 1/2 form a single layer. Multiplication and preimage formation by odd p preserve these layers, since multiplication by p is invertible on the two-primary group.

It follows directly from the generator-and-relation presentation that W_N is the direct sum of the layer W_0 (t=0 or 1/2) and W_v for 2<=v<=a+1 (t of exact order 2^v). No relation links different layers. Each is stable under c and the unit group.

On W_0 the half-translation rule eliminates [1/2,y] in favor of -[0,y]. The remaining presentation is exactly U(q), because the odd-prime preimage equations are precisely those on A_q. This gives W_0=U(q) equivariantly.

For each v>=2 we have the integral comparison

    W_v = U(2^v q) / U(2^(v-1) q).

To prove it, present the relative ordinary distribution by killing every symbol whose two-primary component has order at most 2^(v-1). The surviving symbols have two-primary order 2^v. The odd-prime relations preserve this exact-order layer and are the same as in W_v. In a distribution equation for p=2, the target belongs to the lower level. If its two-primary order is less than 2^(v-1), both preimages are also in the lower level and the equation vanishes. If its two-primary order is exactly 2^(v-1), both preimages have order 2^v, differ by 1/2, and have the same odd-primary component (multiplication by two is invertible on A_q). The equation is exactly the half-translation relation. Conversely every surviving half-translation pair occurs as the two preimages of its doubled symbol. This proves the isomorphism by matching the complete presentations. Negation and unit multiplication commute with the maps.

For v=2 the denominator U(2q) can be identified with U(q). Indeed the two-distribution equation at a symbol with two-primary component zero expresses

    [1/2,y] = [0,2y] - [0,y].

The odd-prime equations on these eliminated symbols follow from those on [0,y], since multiplication by two permutes the odd-primary labels and commutes with the odd-prime transfers. Equivalently the established U(q) inclusion is onto here by this generator identity. Thus U(2q)=U(q) by its natural inclusion.

Altogether,

    W_N = U(q) direct sum
          (direct sum over v=2,...,a+1 of U(2^v q)/U(2^(v-1)q)).

The direct sum is empty when a=0. Each summand is free abelian by the ordinary distribution inclusion theorem. This verifies the freeness needed in the next step. The formula does not assert an integral splitting of each ordinary distribution inclusion; it is a splitting of the different half-translation layers.

## 4. From cohomology to the obstruction

### 4.1. Torsion of the odd quotient

For any free abelian lattice L with involution c,

    torsion(L/(1+c)L) = T^0(L).

Proof: the saturation of (1+c)L inside L is L^c. Every element of (1+c)L is invariant, and if x is invariant then 2x=(1+c)x belongs to that image. Conversely, if a nonzero integer multiple of x belongs to the invariant lattice, torsion-freeness implies x itself is invariant. Therefore the torsion subgroup is exactly L^c/(1+c)L. In particular its exponent divides two. QED.

In W_0=U(q), the origin [0] is a direct summand as an involution module, by the homomorphism [y] -> 1 if y=0, 0 otherwise. This is well-defined: a nonzero target has no zero preimage, while the zero target has exactly one zero preimage. It is invariant under negation and all units and sends [0] to one. Thus W_N=Z[0] direct sum L for a unit- and negation-stable free lattice L. The origin contributes exactly one F_2 dimension to T^0(W_N), and killing it removes precisely that summand, not an unknown combination of torsion classes.

Using section 3 and the saturation theorem of M023, we conclude

    K_m/D_m = torsion(E_m/D_m) = T^0(L),

    dim_F2 T^0(L) = dim_F2 T^0(W_N) - 1.

### 4.2. Exact cohomology dimension

If m is odd, q=m>1 and W_N=U(m). The dimension is immediately 2^(omega(m)-1).

If m is even, consider the first relative layer U(4q)/U(q). The inclusion U(q)->U(4q) induces injections in both Tate degrees by Kubert's admissible-divisor theorem, since gcd(q,4)=1 (also for q=1 by the origin splitting). Its Tate long exact sequence therefore gives, in degree zero, the short exact sequence

    0 -> T^0(U(q)) -> T^0(U(4q))
      -> T^0(U(4q)/U(q)) -> 0.

To see surjectivity at the last displayed term, the next connecting map lands in T^1(U(q)), whose map to T^1(U(4q)) is injective. For every subsequent layer v>=3, Kubert's same-prime-support inclusion theorem makes the maps isomorphisms in both degrees. The corresponding relative layer has vanishing Tate cohomology, again by the exact sequence.

It follows that the dimension of T^0(W_N) is the sum of the dimensions of T^0(U(q)) and T^0(U(4q)/U(q)), hence exactly the dimension of T^0(U(4q)). This includes q=1, where the first relative layer contributes zero in degree zero. Since omega(4q)=omega(m), the result is 2^(omega(m)-1).

Combining the cases and subtracting the origin gives the theorem:

    K_m/D_m ≅ (Z/2Z)^(2^(omega(m)-1)-1)   for every m>=2.

This proves the conjecture of M023, using the explicit integral module identification and the established external cohomology theorems.

The isomorphism specifies the abstract group, not a canonical choice of its basis. The same argument also shows that the natural action of the units modulo N on this obstruction is trivial: the ordinary distribution cohomology actions are trivial by Kubert, the first relative degree-zero group is an equivariant quotient of the corresponding ordinary cohomology, the later relative groups vanish, and the origin splits equivariantly. The action on E_m/D_m here is the one induced by multiplying labels in W_N and folding by the two sign rules; this is not a permutation action on the original positive periods without signs.

## 5. Exact Smith structure and constructive multiplier consequence

Let k=m-1-totient(2m)/2, and t=2^(omega(m)-1)-1. Every integer generator matrix for D_m has k nonzero Smith factors, of which k-t equal one and t equal two. This follows since K_m is saturated and its quotient by D_m has precisely the stated finite structure. All remaining ambient coordinates form the free quotient of rank totient(2m)/2.

In particular 2K_m subset D_m. For any n in K_m, there exist integer coefficients a_j expressing 2n as an integer linear combination of the elementary generators d_j (including the complementary ones). Such coefficients can be computed by Smith or Hermite reduction with unimodular transformations. Let alpha_j be the exact positive algebraic multiplier of d_j. Then

    product_r I_(m,r)^(n_r) = sqrt(product_j alpha_j^(a_j)).

The square root is the positive real one and is determined uniquely. If n is already in D_m, no such additional root is required. This is a uniform improvement over M023's arbitrary denominator-clearing exponent. It bounds the additional extraction step, not the algebraic degree of all the elementary multipliers, the running time of a basis algorithm, or the number of operations to construct a product.

For prime powers the obstruction rank is zero. For two distinct primes it is one; for three, three; for four, seven; for five, fifteen; for six, thirty-one. It depends only on distinct prime support, not the exponents in the prime factorization. The exponent-two result does not assert that no further multiplicative algebraic relations exist outside K_m; the conjectural converse discussed in M022 remains separate.

## 6. Fresh exact computational audit

The following program was executed on 15 December 2026. The mod-two computation uses Python integers as packed binary rows and exact XOR elimination. For each index it compares the rational rank k established in M023 to the rank modulo two. The difference counts Smith factors divisible by two; this calculation alone cannot establish their exponents or exclude odd factors. The proof above establishes both. An independent small integer Smith audit confirms the exact nonunit factors at eight indices.

~~~python
from sympy import factorint, totient, Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def relations(m):
    for r in range(1,(m+1)//2):
        yield [r],[m-r]
    for p in factorint(m):
        if p==2:continue
        b=m//p;k=p//2
        for r in range(1,b):
            yield [r+2*b*j for j in range(k+1)], [
                r+2*b*j-m for j in range(k+1,p)]+[p*r]

def rank2(m):
    piv={};n=0
    for a,b in relations(m):
        row=0
        for r in a+b:row^=1<<(r-1)
        n+=1
        while row:
            i=row.bit_length()-1
            if i in piv:row^=piv[i]
            else:piv[i]=row;break
    return len(piv),n

cases=list(range(2,301))+[385,420,945,1155,2310,4620,15015,30030]
for m in cases:
    r,n=rank2(m)
    k=m-1-int(totient(2*m))//2
    t=2**(len(factorint(m))-1)-1
    assert k-r==t
    if m>=385:print(m,k,r,t,n)
print('mod2 cases',len(cases))

for m in [6,12,15,30,42,60,105,210]:
    R=[]
    for plus,minus in relations(m):
        v=[0]*(m-1)
        for r in plus:v[r-1]+=1
        for r in minus:v[r-1]-=1
        R.append(v)
    D=smith_normal_form(Matrix(R),domain=ZZ)
    ds=[abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
    assert len(ds)==m-1-int(totient(2*m))//2
    assert [x for x in ds if x>1]==[2]*(2**(len(factorint(m))-1)-1)
print('Smith cases',8)
~~~

The executed script placed the two complementary labels on the same side of the yielded lists in the binary-only routine, where sign is irrelevant; the integer Smith routine used their correct difference. The unified code above has the same binary rows and the same integer generator matrix.

Executed results:

| m | rational generator rank k | binary rank | difference t | generated rows |
|---:|---:|---:|---:|---:|
| 385 | 264 | 261 | 3 | 356 |
| 420 | 323 | 316 | 7 | 490 |
| 945 | 728 | 725 | 3 | 1108 |
| 1155 | 914 | 907 | 7 | 1459 |
| 2310 | 1829 | 1814 | 15 | 2922 |
| 4620 | 3659 | 3644 | 15 | 5849 |
| 15015 | 12134 | 12119 | 15 | 20175 |
| 30030 | 24269 | 24238 | 31 | 40355 |

All 307 mod-two cases and eight integer Smith cases passed. In particular 30030=2*3*5*7*11*13 is a six-prime index. No full integer Smith reduction at that largest index was performed. Its exact exponent and absence of odd torsion follow from the theorem, not the binary experiment. No runtime or hardware performance claim is made.

## 7. Sources, contribution and boundaries

* D. S. Kubert, The Z/2Z cohomology of the universal ordinary distribution, Bulletin de la Société Mathématique de France 107 (1979), 203-224. https://doi.org/10.24033/bsmf.1892 . Proposition 2.10, Theorem 2.16 (pp. 210-211), Propositions 3.2 and 3.3 (pp. 212-213). The original theorem and the inclusion statements were consulted, including page images of pp. 210-211.
* D. S. Kubert, The universal ordinary distribution, Bulletin de la Société Mathématique de France 107 (1979), 179-202. https://doi.org/10.24033/bsmf.1891 . Established ordinary distribution theory.
* G. W. Anderson and Y. Ouyang, A note on cyclotomic Euler systems and the double complex method, Canadian Journal of Mathematics (2003), section 3.2, pp. 678-679. https://doi.org/10.4153/CJM-2003-028-5 . Finite-level presentation, freeness and saturated inclusions.
* Prime Framework M022, Signed residue rank and multiplicative period relations; M023, Saturation of prime distribution relations in the comparative period hierarchy. M023 blob 63939528c1feb1995c6e5688ce054d8ca62a357b. https://github.com/KromeMint/Published-For-Public-Review .

The classical cohomology rank and exponent are Kubert's prior results. Our contribution is the explicit finite-level half-translation comparison for the specific comparative lattice and the resulting Smith and multiplier classification. Priority of that specialized comparison is unconfirmed; the targeted literature search is not exhaustive. No new general universal-distribution cohomology theorem or proof of the Rohrlich conjecture is claimed. This is an AI-assisted standalone mathematical preprint, not peer reviewed.
