# Optimal write locality under prescribed laminar observations and ordered residual reconstruction

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M006 · 15 December 2026 · Version 1.0

## Abstract

We give sharp update-locality bounds for lossless integral coordinate systems retaining prescribed hierarchical sums. A laminar observation family decomposes the underlying data positions into exclusive atoms. Its incidence matrix has one unit Smith factor per nonempty atom and no other nonzero invariant factors. For independent prescribed observations containing the total, a square unimodular completion attaining the minimum weighted write count and minimum worst-case write fan-out simultaneously is obtained by retaining all but one singleton in each atom. These bounds hold against arbitrary integral linear completions, not just completions by hierarchical indicators. For strictly positive update weights, all minimum-total-write completions have this singleton form up to signs and row permutation, with the untouched representative chosen at maximum weight in each atom. The native 5×3×2 child chart attains the sharp bound of four touched coordinates and 89/30 average fan-out. We also extend the independent-parent residual construction to arbitrary noncommutative groups, giving an exact inverse and two-coordinate local replacement law. The results concern coordinate changes, not machine latency or a general dynamic-data-structure lower bound. Fresh exact tests cover 16,452 laminar-family cases, 16,452 admissible completions, 4,000 ordered residual writes and 320,000 component comparisons.

## 1. Problem and notation

The recursive geometry in public preprint 011 uses independently variable data at the thirty signed child directions of a carrier, indexed by five families, three axes per family and two signs per axis. The earlier construction retains an overall total, selected family totals, selected axis totals and individual anchors. It is invertible by subtraction without division, even over finite abelian groups.

Here we isolate the general mathematical problem from the carrier. Let D be a finite nonempty set of n data positions. A family L of nonempty subsets of D is laminar if any two members are disjoint or one contains the other. We assume D belongs to L. This last condition ensures coverage and represents the mandatory overall total. The data vector x belongs to Z^D, or more generally to an additive abelian group to the power D. Each required observation is the exact sum over one member of L.

Write m=|L|. In the square lossless completion problem, the first m rows of an n by n integer matrix B must be these prescribed indicators. All remaining rows may be arbitrary integer coefficient vectors. Require det B=+1 or -1, so that the inverse is integral and the construction is valid over every additive abelian group. For a unit write at position i, the coordinate fan-out f_i is the number of nonzero entries of column i of B. This is a structural count over Z; reductions can cancel coefficients but do not invalidate an integral inverse. A particular hardware implementation may have additional reads, writes, synchronization or metadata costs.

## 2. Exclusive atoms and integral rank

For A in L, let ch(A) consist of the maximal proper members of L contained in A. Define its exclusive atom by

$$
D_A=A\setminus\bigcup_{C\in\operatorname{ch}(A)} C .
$$

The child sets are disjoint. The exclusive atoms partition D, with empty atoms allowed: each position belongs to a unique smallest member of L and hence belongs to its exclusive atom.

**Theorem 1.** Let X have rows indexed by L and columns by D, with X_(A,i)=1 if i belongs to A and zero otherwise. If r of the exclusive atoms are nonempty, the Smith form of X has r nonzero invariant factors, all equal to one. In particular:

* rank X=r over every field;
* the rows are independent precisely when every exclusive atom is nonempty;
* a square unimodular completion retaining every prescribed row exists precisely when every exclusive atom is nonempty.

**Proof.** Replace each original row 1_A by the difference between it and the sum of its immediate child rows. This is a unimodular row transformation: ordering sets from largest to smallest makes its matrix triangular with diagonal entries one. The resulting row is exactly 1_(D_A). The nonempty atom rows have disjoint nonempty supports. Choose one representative column per nonempty atom. Within that atom subtract its representative column from each remaining column. Each such elementary column operation leaves an identity column and zeros all other columns of that atom. Permuting rows and columns yields an identity block of size r and zeros elsewhere. This proves the Smith statement and rank criterion.

If all m atoms are nonempty, choose one representative in each and append singleton indicators of every nonrepresentative position. There are n-m such singletons. After the same initial row transformation, subtract the appended singleton rows from each atom row to isolate its representative. The completed matrix is integrally equivalent to a permutation matrix and hence unimodular. Conversely an empty atom gives a dependence among the required rows, so no invertible square completion containing all of them exists. QED.

The reduction is the comparative difference of cumulative observations on the containment hierarchy. It is a specialization of laminar incidence and Möbius inversion, both established mathematical subjects.

## 3. Sharp weighted update bound

Assume all exclusive atoms are nonempty. For i in D define the mandatory depth d_i as the number of required sets containing i. All positions in one exclusive atom have identical mandatory columns, and therefore the same depth, denoted d_A for atom D_A.

Let w_i≥0 be any declared write weight; these need not sum to one. Define total weighted fan-out as C(B)=Σ_i w_i f_i.

**Theorem 2.** Among all square unimodular integer completions of the mandatory rows, the exact minimum is

$$
\boxed{
C_{\min}=\sum_{i\in D}w_i d_i+
\sum_{A\in L}\left(\sum_{i\in D_A}w_i-\max_{i\in D_A}w_i\right).
}
$$

The same completion can attain the exact minimum worst-case fan-out

$$
\boxed{
F_{\min}=\max_{A\in L}\left(d_A+\mathbf1_{|D_A|>1}\right).
}
$$

**Proof of lower bounds.** Within an atom all mandatory columns coincide. Two columns in that atom cannot both have zero entries in every appended row, since the completed columns would be identical and the matrix singular. Therefore at most one position per atom can avoid appended coordinates entirely. At least |D_A|-1 positions must each have at least one additional nonzero entry, even if the appended rows use arbitrary integers and span multiple atoms. The minimum possible weighted contribution of these touched positions is the sum of the atom's weights minus its largest weight. The mandatory contribution is fixed. Summing proves the first lower bound.

For any atom of size at least two, some position has at least one appended nonzero, so its fan-out is at least d_A+1. Singleton atoms require at least d_A. Taking the maximum proves the second lower bound.

**Attainment.** Choose a representative of maximum weight in each atom, then append exactly the singleton indicators of all nonrepresentatives. Theorem 1 proves unimodularity. Every representative has fan-out d_A and every other position d_A+1. This meets both bounds simultaneously. QED.

The result is not an unconstrained claim that hierarchical coding beats direct storage. It fixes the observations that must be present as explicit coordinates and minimizes structural write fan-out subject to that constraint.

### Equality classification

If all weights are strictly positive, every completion attaining C_min has exactly one position with no appended entries in each atom, that position has maximum weight, and every other position has exactly one appended nonzero entry.

Indeed equality in the per-atom bound forces these facts: touching all positions has strictly greater weight, and touching any required nonrepresentative twice costs strictly more. There are precisely n-m nonrepresentative columns and n-m appended rows. Since B is invertible, no appended row can vanish identically, so each row has exactly one nonzero entry. After the atom row reduction, the determinant magnitude is the product of the magnitudes of these nonzero entries. Unimodularity forces each to be ±1. Thus, up to row order and signs, every optimum consists of singleton anchors, with the representative a maximum-weight position in its atom. Ties permit multiple optima; zero weights permit additional equality cases.

For uniform weights, total fan-out is exactly Σ_A |A|+n-m at the optimum, and mean fan-out is that expression divided by n. This gives an explicit optimization criterion for any prescribed hierarchy.

## 4. Application to the native thirty-child chart

Take the overall total, four of the five family totals, and two of the three axis totals in each family. These fifteen mandatory rows are laminar. They have fifteen nonempty exclusive atoms, each of size two:

* Eight selected axis pairs inside the four selected families have mandatory depth three.
* Four omitted axis pairs in the selected families, and two selected axis pairs in the omitted family, have depth two.
* The omitted axis pair in the omitted family has depth one.

One sign anchor per pair completes the representation, as in public preprint 011. The total mandatory row support is 30+4×6+10×2=74. The additional support is at least 30−15=15, giving exactly 89 nonzeros at the optimum. The worst case is four and the mean is 89/30. The complete fan-out census is

| Coordinates touched | Child positions |
|---:|---:|
| 1 | 1 |
| 2 | 7 |
| 3 | 14 |
| 4 | 8 |

Thus no square integral lossless linear completion of these fifteen specified observations can improve the worst-case or uniform mean write fan-out. In particular an arbitrary dense linear combination cannot do better than the native anchors under this fixed observation contract.

For a regular hierarchy of mixed branching factors b_1,...,b_h, choose one omitted child per internal node. Retain the root total and all nonomitted child-subtree totals, including leaf totals when selected. This yields exactly n=Π b_j retained coordinates, because the sum of child counts minus one per internal node is n-1. All exclusive atoms are singletons: each selected node has precisely one leaf reached by following omitted children until a leaf, and every other leaf in its subtree lies inside a more immediate selected set. The complete fan-out generating polynomial for leaf positions is

$$
\boxed{z\prod_{j=1}^h[1+(b_j-1)z].}
$$

To see this, the root always contributes one and a path at level j has one omitted choice and b_j-1 selected choices. Multiplying these independent counts gives the polynomial. The maximum is h+1, the uniform mean is 1+Σ_j(1-1/b_j), and the chart for branching 5,3,2 yields z(1+4z)(1+2z)(1+z)=z+7z²+14z³+8z⁴. For this regular choice every root-to-leaf path count is exactly accounted for; no physical memory or entropy gain is implied.

The preceding sharp bound applies to a fixed mandatory subfamily. If required summaries themselves can be changed, a different optimization problem results.

## 5. Ordered noncommutative atom recovery

We now replace the additive group by an arbitrary group H, not necessarily commutative. For a laminar family, choose a total order on the underlying positions in which every member of the family is a contiguous interval. Such an order exists: recursively order the disjoint maximal proper subsets of each set as blocks, and insert the remaining exclusive positions as singleton blocks. Concatenating this ordering from the root gives the required property.

For each mandatory set retain the ordered product of its position values in this fixed order. Retain all but one singleton value in each nonempty exclusive atom as before. All chosen coordinates have the same group alphabet H.

**Theorem 3.** If every exclusive atom is nonempty, this ordered-product chart is a bijection H^n→H^n with an inverse using only multiplication and inversion. An isolated replacement of an original position changes no more than its mandatory depth plus its singleton-anchor indicator coordinates.

**Proof.** In a set A, replace each immediate child interval by the stored product of that interval. Its own stored product becomes an ordered product of known child blocks and known exclusive singleton values, except for the one unknown representative. Hence it has the form L x_i R with L and R known and in their original order. Recover x_i=L^-1 P_A R^-1. This is valid in any group. Decode all such representatives; each uses stored child products, not a commutative rearrangement. The reconstructed products agree with the stored products by induction from smallest sets upward. Conversely encoding the reconstructed positions restores every stored coordinate. This proves the bijection.

An isolated replacement affects precisely the products of the containing sets and its singleton anchor if stored. A changed factor cannot preserve a product in a group when all other factors are unchanged, by cancellation. Thus the declared coordinate fan-out is exact for a genuine replacement. QED.

No simultaneous change is assumed to commute. For a batch, the affected coordinates are contained in the union of the separate supports; cancellations and ordering can affect the actual changes.

## 6. Independent parent residuals over noncommutative groups

Let T be an arbitrary finite rooted tree, with a fixed order of the children at each node. Each node v has an independently chosen group value P_v, including both internal nodes and leaves. Put

$$
C_v=\prod_{w\in\operatorname{ch}(v)}^{\rm ordered}P_w,
\qquad R_v=P_v C_v^{-1},
$$

using the group identity for an empty product.

**Theorem 4.** The residual map (P_v)→(R_v) is a bijection on H^{|T|}. The inverse is

$$
P_v=R_v\prod_{w\in\operatorname{ch}(v)}^{\rm ordered}P_w .
$$

Equivalently P_v is the ordered preorder product of the residuals in the subtree rooted at v. An isolated replacement P_v→P_v δ changes only R_v and, if present, the residual of the immediate parent.

Proof of inverse is induction on subtree height. Expansion of the recursion gives the preorder product, with no need to commute factors. For an isolated write, the child product C_v is unchanged. Hence

$$
\boxed{R'_v=R_v C_v\delta C_v^{-1}.}
$$

At the parent a, write its child product as C_a=L P_v D, where L is the product of the earlier siblings and D that of the later siblings. The parent's own independent value P_a is unchanged. Therefore

$$
R'_a=P_a(LP_v\delta D)^{-1}
=R_a L P_v\delta^{-1}P_v^{-1}L^{-1}.
$$

All other residuals depend only on unchanged values. These formulas preserve the order of every factor and require no commutativity. Conversely the inverse reconstructs exactly the one changed logical value. QED.

For an abelian additive group these identities reduce to R'_v=R_v+δ and R'_a=R_a−δ. The noncommutative conjugations are essential. For example, dropping the factor C_v from the first formula would generally produce the wrong logical value whenever C_v and δ do not commute.

For simultaneous replacements P'_v=P_v δ_v at arbitrary nodes, set δ_v equal to the identity on unchanged nodes. Then the exact batch identity is

$$
R'_v=R_v C_v\delta_v
\left(\prod_{w\in\operatorname{ch}(v)}^{\rm ordered}P_w\delta_w\right)^{-1}.
$$

This follows by substituting the new values directly. The affected support is contained in the changed-node set together with its parents. The number of distinct changed coordinates is at most twice the number of changed logical nodes, and can be lower by shared parents or cancellations. The bound is about coordinate support. Computing the conjugating factors can require subtree reads; no constant-time update or independent payload retention without storage is proved.

If leaf residuals are themselves stored in a local ordered-product chart, a leaf write changes that chart's prescribed fan-out plus at most one parent residual, in agreement with the earlier native bound of five.

## 7. Exact tests and reproducibility

The following standard-library Python reproduction checks the laminar atom construction for every root-containing subfamily of the full binary interval hierarchies on 2, 4 and 8 positions. It enumerates every possible choice of atom representatives for each valid family. It also checks the ordered residual identities in the nonabelian group S3 on four different tree sizes, with deterministic replacements and independent re-encoding and decoding. The mathematical proofs, not the finite tests, establish the general bounds.

~~~python
from itertools import product, permutations
from collections import Counter

families=valid=completions=checks=0
for n in (2,4,8):
    root=set(range(n))
    sets=[set(range(i,i+s)) for s in (1,2,4) if s<n
          for i in range(0,n,s)]
    for mask in range(1<<len(sets)):
        S=[root]+[a for j,a in enumerate(sets) if mask>>j&1]
        families+=1
        A=[s-set().union(*(t for t in S if t<s)) for s in S]
        if any(not a for a in A):continue
        valid+=1
        d=[sum(i in s for s in S) for i in range(n)]
        w=[(i*17+mask*7)%19+1 for i in range(n)]
        lower=sum(sum(w[i] for i in a)-max(w[i] for i in a) for a in A)
        peak=max(d[next(iter(a))]+int(len(a)>1) for a in A)
        x=[(i*11+mask)%7 for i in range(n)]
        totals=[sum(x[i] for i in s)%7 for s in S]
        for keep in product(*[sorted(a) for a in A]):
            completions+=1
            extra=root-set(keep)
            dec={i:x[i] for i in extra}
            for j,s in enumerate(S):
                kids=[k for k,t in enumerate(S) if t<s
                      and not any(t<u<s for u in S)]
                dec[keep[j]]=(totals[j]-sum(totals[k] for k in kids)
                    -sum(dec[i] for i in A[j] if i!=keep[j]))%7
            assert [dec[i] for i in range(n)]==x
            assert sum(w[i] for i in extra)>=lower
            assert max(d[i]+int(i in extra) for i in range(n))==peak
            checks+=1
assert (families,valid,completions,checks)==(16452,4359,16452,16452)

root=set(range(30))
S=[root]+[set(range(6*i,6*i+6)) for i in range(4)]
S += [set(range(6*i+2*j,6*i+2*j+2)) for i in range(5) for j in range(2)]
A=[s-set().union(*(t for t in S if t<s)) for s in S]
keep={max(a) for a in A}
fan=[sum(i in s for s in S)+int(i not in keep) for i in range(30)]
assert Counter(map(len,A))=={2:15}
assert Counter(fan)=={1:1,2:7,3:14,4:8} and sum(fan)==89

G=list(permutations(range(3)))
ix={g:i for i,g in enumerate(G)}
M=[[ix[tuple(g[i] for i in h)] for h in G] for g in G]
iv=[r.index(0) for r in M]
def pr(a):
    z=0
    for x in a:z=M[z][x]
    return z
writes=components=ordered=0
for n in (1,7,31,121):
    par=[-1]+[(i-1)//3 for i in range(1,n)]
    kids=[[j for j in range(1,n) if par[j]==i] for i in range(n)]
    def encode(p):
        return [M[x][iv[pr(p[j] for j in kids[i])]] for i,x in enumerate(p)]
    def decode(r):
        p=r[:]
        for i in reversed(range(n)):p[i]=M[r[i]][pr(p[j] for j in kids[i])]
        return p
    p=[(i*17+n)%6 for i in range(n)]
    r=encode(p)
    for k in range(1000):
        i=(k*17+k//7)%n;d=k%5+1;old=p[i]
        C=pr(p[j] for j in kids[i])
        r[i]=pr([r[i],C,d,iv[C]])
        if par[i]>=0:
            a=par[i];L=pr(p[j] for j in kids[a][:kids[a].index(i)])
            r[a]=pr([r[a],L,old,iv[d],iv[old],iv[L]])
        p[i]=M[old][d]
        assert r==encode(p) and decode(r)==p
        components+=2*n;writes+=1
for a,b,c in product(range(6),repeat=3):
    assert pr([iv[a],pr([a,b,c]),iv[c]])==b
    ordered+=1
assert (writes,components,ordered)==(4000,320000,216)
print(families,valid,completions,checks,Counter(fan),writes,components,ordered)
~~~

Fresh execution of the equivalent JavaScript component calculations on 15 December 2026 returned:

* 16,452 required-family cases, 4,359 valid independent families.
* 16,452 admissible representative completions and reconstruction checks.
* Native thirty-child fan-out histogram {1:1,2:7,3:14,4:8}, total 89.
* 4,000 noncommutative residual replacements and 320,000 component comparisons.
* 216 exhaustive three-factor ordered missing-factor recovery checks.

All assertions passed. The weighted lower-bound check examines the enumerated singleton completions; the lower bound against arbitrary integral linear completions is proved in Theorem 2, not inferred from this enumeration. The Python translation was not separately executed in the initial workflow.

## 8. Literature and positioning

Laminar incidence matrices and their total unimodularity are established; see A. Schrijver, *Combinatorial Optimization: Polyhedra and Efficiency*, chapter 41, including https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-41%3AMatIntersection.pdf . The additive residual is a tree-poset instance of classical Möbius inversion. Dynamic partial sums and update/query trade-offs have a substantial separate literature, for example *Optimal Biweighted Binary Trees and the Complexity of Maintaining Partial Sums*, https://doi.org/10.1137/S0097539795291598 . Those general computational models are not the fixed-coordinate optimization problem studied here.

The internal source is public preprint 011, *Native Geometric Computation: Pentlet and Recursive Carrier Architecture*, blob fde3a7b4c9086ee2813e35ad253a8c5c993d11d6. The new derivation isolates the mandatory-observation completion problem, proves the exact weighted and worst-case fan-out optima and equality classification, and extends the ordered residual to a noncommutative group. A targeted literature search found related standard laminar and partial-sum theory; it does not establish priority for these particular statements. This is a standalone mathematical preprint, AI-assisted synthesis and exact verification, not peer reviewed. No universal computational speed or physical information-density claim is made.
