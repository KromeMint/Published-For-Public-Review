# Native quadratic overlap and the Born-rule correspondence in the Icosian Arithmetic Machine

**Robert Aaron Lee Stewart**  
**Public-review preprint 002 · Version 1.0 · 15 December 2026**  
Prime Framework / Icosian Arithmetic Machine (IAM)

## Abstract

We construct a quadratic measurement quantity directly from the 120 unit quaternions of the binary icosahedral group, identified with the vertices of the regular 600-cell. The normalized symmetric invariant metric is unique under left carrier multiplication. The vertex synthesis operator satisfies the exact tight-frame identity $FF^{\mathsf T}=30I_4$, giving a rank-four orthogonal projector in the 120-label representation. Once a rank-one geometric registration operator is specified, its squared response follows from the metric without a separately fitted exponent or probability parameter. The 14,400 ordered carrier pairs realize nine signed overlaps and five distinct squared overlaps in $\mathbb Q(\phi)$. The quadratic response is normalized on all 75 orthogonal tetrads of the 60 antipodal rays. We also prove a boundary: the finite-context incidence matrix has rank 42, allowing an 18-dimensional affine space of normalized assignments, while normalized real quadratic assignments form a nine-dimensional affine subspace. An explicit strictly positive nonquadratic assignment is furnished and checked by exact arithmetic. The identification of geometric response with observed quantum probability is stated separately as a physical correspondence, not as a consequence of finite-group closure alone.

**Keywords:** icosians, 600-cell, golden arithmetic, tight frame, quantum measurement, Born rule, antipodal rays, finite frame functions.

## 1. Scope and origin

The IAM employs the finite unit-icosian carrier as a native geometric substrate. This paper isolates the mathematical results needed for its measurement interface. It does not require adoption of the wider IAM physical ontology, temporal clock dynamics, or an external physical constant.

The historical corpus records quadratic-overlap work on 27 June 2026 and the adoption of the term Born on 5 July 2026. The 1 November 2026 non-injection record distinguishes the algebraic response from the physical probability identification; the 16 November clean-foundations reconstruction supplies the exact frame and finite-context analysis. These are internal research-provenance statements, not independently verified dates of priority over earlier literature. Absence of a name in an earlier document does not by itself establish logical independence from all quantum assumptions. The present proof can be read and checked without the historical claim.

The contribution here is the explicit IAM construction, its typed representation boundary, exact response alphabet, and a finite-context counterexample. Standard orthogonal projection, Parseval's identity, the 600-cell configuration and the quantum probability rule are established mathematical or physical concepts, not claimed as newly discovered in this paper.

## 2. Native carrier and exact arithmetic

Let

$$
\phi=\frac{1+\sqrt5}{2},\qquad \phi^2=\phi+1,\qquad \phi^{-1}=\phi-1.
$$

Use Hamilton quaternions with $i^2=j^2=k^2=ijk=-1$. The real coordinates are $(w,x,y,z)$. The carrier $V$ is the following union of disjoint coordinate families:

* Eight signed coordinate unit vectors.
* Sixteen vectors $(\pm1,\pm1,\pm1,\pm1)/2$, independently signed.
* Ninety-six vectors obtained by even coordinate permutations of $(0,\pm1,\pm\phi,\pm(\phi-1))/2$, independently signing the three nonzero coordinates.

These are the standard 600-cell unit vertices, forming the binary icosahedral group $2I$ under Hamilton multiplication. We use this classical identification as the carrier premise. The proofs of the frame and finite-context assertions below use only the explicit coordinates; they do not require a numerical group-closure computation.

All coordinates have the form $(a+b\phi)/2$ with integers $a,b$. Multiplication of numerator pairs is exact:

$$
(a,b)(c,d)=(ac+bd,\ ad+bc+bd).
$$

Addition is componentwise. No floating-point tolerance is required to test overlap, antipodal identity or orthogonality.

The eight and sixteen families have norm one by inspection. For the ninety-six family,

$$
1+\phi^2+(\phi-1)^2=4,
$$

so each vector has squared norm one. There are $8+16+12\cdot8=120$ distinct vertices.

## 3. Theorem 1 — Unique normalized symmetric invariant metric

Define

$$
g(p,q)=\operatorname{Re}(\bar p q)=p^{\mathsf T}q.
$$

For every $a\in V$, unit left multiplication $L_a:p\mapsto ap$ preserves $g$.

**Theorem.** Among real symmetric bilinear forms $B$ invariant under all left actions of $2I$, the condition $B(1,1)=1$ forces $B=g$.

**Proof.** Since $\overline{ap}=\bar p\bar a$ and $\bar a a=1$,

$$
g(ap,aq)=\operatorname{Re}(\bar p\bar a a q)=g(p,q).
$$

Represent a real bilinear form by $B(p,q)=g(p,Tq)$ with $T$ real-linear. Invariance implies $T L_a=L_a T$. Since $i,j$ belong to the carrier, $T$ commutes with left multiplication by $i,j$, hence by $k$ and every quaternion by real linearity. Write $h=T(1)$. Then

$$
T(q)=T(L_q1)=L_qT(1)=qh.
$$

Thus the full invariant real-bilinear family is four-dimensional, parameterized by $h\in\mathbb H$. The adjoint of right multiplication by $h$ is right multiplication by $\bar h$. Symmetry requires $h=\bar h$, so $h$ is real. Normalization at the identity sets $h=1$. This proves the claim. QED.

The three imaginary directions in the unrestricted invariant-form family are alternating. Omitting the word symmetric would make the uniqueness assertion false. The metric theorem fixes geometry, not by itself a probability functional.

## 4. Theorem 2 — Native tight frame and its exact projection

Introduce an independent coordinate label $e_q$ for every vertex. Let

$$
F:\mathbb R^{120}\to\mathbb R^4,\qquad Fe_q=q,
\qquad G=F^{\mathsf T}F.
$$

**Theorem.**

$$
FF^{\mathsf T}=30I_4,\qquad G^2=30G,
\qquad P_{\rm geom}=\frac{G}{30}.
$$

$P_{\rm geom}$ is an orthogonal projector of rank four and nullity 116.

**Proof.** In every coordinate family, independent sign reversal makes the sum of each off-diagonal coordinate product zero. For each fixed coordinate the eight axis vectors contribute 2 to the diagonal; the sixteen cube vertices contribute 4. In the ninety-six family each of the four underlying magnitudes appears 24 times in a fixed coordinate, so the diagonal contribution is

$$
\frac{24}{4}\left[0+1+\phi^2+(\phi-1)^2\right]=24.
$$

The total is $2+4+24=30$, proving the frame identity. Consequently

$$
G^2=F^{\mathsf T}(FF^{\mathsf T})F=30G.
$$

$G$ is symmetric and positive semidefinite, and $FF^{\mathsf T}$ is nonsingular. Therefore $P_{\rm geom}^2=P_{\rm geom}=P_{\rm geom}^{\mathsf T}$, $\operatorname{rank}F=4$, and rank-nullity gives 116. QED.

The isometric embedding

$$
W=\frac{F^{\mathsf T}}{\sqrt{30}},\qquad W^{\mathsf T}W=I_4,\qquad WW^{\mathsf T}=P_{\rm geom}
$$

maps each carrier vertex to a unit coherent representative $Wq$. In particular,

$$
\langle Wp,Wq\rangle=g(p,q).
$$

The scale is fixed by the exact frame sum, not fitted from data. The independent label states $e_p,e_q$ have the delta inner product instead. The raw Gram matrix is not a positive-definite metric on all 120 independent labels: $F(e_q+e_{-q})=0$ is an explicit counterexample. Complexification of the independent label space gives an ordinary complex Hilbert space and a four-dimensional coherent subspace. No claim is made that linear combinations must remain individual group vertices.

This rank-four coherent projector is not the distinct ring/history projector considered in preprint 001.

## 5. Theorem 3 — Compatibility with carrier transport

For $a,b\in V$ define $T(q)=aqb$ and the label permutation $\Pi e_q=e_{aqb}$. Multiplicative closure makes $\Pi$ well-defined. Quaternion norm multiplicativity and real linearity make $T$ orthogonal. On the independent labels,

$$
F\Pi=TF.
$$

Transposing and using orthogonality gives $\Pi W=WT$. Consequently both $\operatorname{im}W$ and $\ker F$ are invariant under this action, and $\Pi P_{\rm geom}=P_{\rm geom}\Pi$. The actions become unitary after complexification. This is a representation theorem; it does not identify the abstract two-sided action with a specific physical IAM clock or measurement dynamics.

## 6. Theorem 4 — Quadratic geometric registration

For a unit carrier vertex $v$, define the orthogonal rank-one registration

$$
E_v(u)=v\,g(v,u).
$$

It follows directly that $E_v^2=E_v=E_v^{\mathsf T}$ and $E_{-v}=E_v$.

**Theorem.** The squared geometric norm of the registered component is

$$
\boxed{Q(u,v)=g(u,E_vu)=\|E_vu\|^2=g(u,v)^2.}
$$

**Proof.** Substitution gives $g(u,E_vu)=g(u,v)g(v,u)=g(u,v)^2$. Also

$$
g(E_vu,E_vu)=g(v,u)^2g(v,v)=g(v,u)^2.
$$

Since $g(v,v)=1$, both expressions coincide. Under the embedding the equivalent response is $\langle Wu,WE_vW^{\mathsf T}Wu\rangle$. QED.

For complex vectors and a Hermitian extension of the metric, the corresponding identity is $|\langle v,u\rangle|^2$. The registration operator and squared-norm response are the explicitly declared mathematical choices. The theorem proves the resulting quadratic form; it does not derive those choices uniquely from the carrier axioms.

The distinction between the signed amplitude $g(u,v)$ and the quadratic response is essential: an antipodal change reverses the amplitude, while leaving the individual squared response unchanged. This is compatible with selective-registration and interference analysis in preprint 001. It does not imply that arbitrary antipodal histories are dynamically interchangeable.

## 7. Theorem 5 — Exact native overlap alphabet and multiplicities

For unit carrier pairs, left invariance and group closure give

$$
g(p,q)=\operatorname{Re}(p^{-1}q).
$$

Reading the real-coordinate values and frequencies from the three coordinate families therefore determines the full ordered-pair census. For each fixed $p$, $q\mapsto p^{-1}q$ is a bijection. There is one each of the real parts $-1,1$, 30 zero real parts, 20 each of $\pm1/2$, and 12 each of $\pm\phi/2$ and $\pm(\phi-1)/2$.

The nine signed values are

$$
\left\{-1,-\frac{\phi}{2},-\frac12,-\frac{\phi-1}{2},0,
\frac{\phi-1}{2},\frac12,\frac{\phi}{2},1\right\}.
$$

Since $\phi^2=\phi+1$ and $(\phi-1)^2=2-\phi$, the squared alphabet is exactly

$$
\boxed{\left\{0,\frac{2-\phi}{4},\frac14,\frac{\phi+1}{4},1\right\}.}
$$

| Squared overlap | Ordered vertex pairs |
|---|---:|
| $0$ | 3,600 |
| $(2-\phi)/4$ | 2,880 |
| $1/4$ | 4,800 |
| $(\phi+1)/4$ | 2,880 |
| $1$ | 240 |
| Total | 14,400 |

The count includes coincident and antipodal pairs. The alphabet applies to unit carrier vertices; arbitrary superpositions in the coherent Hilbert space can yield other response values. These five values are not a claim that all physical quantum probabilities are quantized.

## 8. Theorem 6 — Complete finite-context normalization

Identify antipodal vertices as rays $[v]=\{v,-v\}$. There are 60 rays. Define a context as an unordered set of four mutually orthogonal rays. Exact enumeration gives 75 contexts (the known 600-cell ray/basis configuration).

For each context choose unit representatives $v_1,\ldots,v_4$. They form an orthonormal basis of $\mathbb R^4$.

**Theorem.** For any unit $u\in\mathbb R^4$ and every native context,

$$
\sum_{i=1}^4 E_{v_i}=I_4,\qquad
\sum_{i=1}^4 Q(u,v_i)=1,\qquad Q(u,v_i)\ge0.
$$

**Proof.** Expansion in the orthonormal basis gives $u=\sum_i v_i g(v_i,u)$. Taking the inner product with $u$ proves Parseval's identity, and each squared summand is nonnegative. QED.

This statement is stronger than a finite test for the 120 vertices: it applies to arbitrary unit real vectors, with the analogous complex statement following from Hermitian orthonormality. The accompanying enumeration independently checks all $120\cdot75=9,000$ original vertex-context cases exactly.

A second normalization follows from Theorem 2:

$$
\sum_{v\in V}Q(u,v)=30
$$

for unit $u$. The 120 projectors are not one orthonormal measurement; each native tetrad individually has unit sum. If a measurement with all 120 effects is desired mathematically, the effects $E_v/30$ sum to identity, but identification with a physical detector is separate.

## 9. Theorem 7 — Finite-context normalization does not force the Born rule

Let $A$ be the $75\times60$ integer incidence matrix with $A_{tr}=1$ when ray $r$ belongs to context $t$, and zero otherwise. A normalized finite frame assignment satisfies

$$
Af=\mathbf 1,\qquad f\ge0.
$$

The constant assignment $f_0=\tfrac14\mathbf 1$ is strictly positive. Exact rational elimination gives $\operatorname{rank}A=42$ (Appendix A). Hence the affine solution space has dimension $60-42=18$. Since $f_0$ is strictly positive, imposing nonnegativity does not reduce its affine dimension.

Real symmetric quadratic forms have ten independent entries. Restriction to the ray set is injective: the four coordinate axes determine the diagonal coefficients, while the sixteen sign-cube vertices determine the six off-diagonal coefficients by the independent sign characters $s_i s_j$. More explicitly, if $M$ vanishes on all axes and cube rays, then $M_{ii}=0$ and

$$
0=\frac12\sum_{i<j}M_{ij}s_i s_j
$$

for every $s\in\{-1,1\}^4$. Multiplying by $s_k s_l$ and averaging over all signs isolates $M_{kl}/2$, so $M=0$.

For any context, $\sum_i v_i^{\mathsf T}Mv_i=\operatorname{tr}M$. Thus the normalized real quadratic assignments have trace one and form a nine-dimensional affine subspace. There are strictly positive finite-context assignments outside it. The following witness makes this boundary explicit.

### A compact exact counterexample

Represent each doubled coordinate by its integer pair $(a,b)$, order vertices lexicographically by their four pairs, and retain the lexicographically smaller member of each antipodal pair. Index the resulting sorted 60 rays from zero.

Define a vector $w$ by setting

* $w_r=+1$ for $r\in\{6,9,10,16,23,29,39,40\}$;
* $w_r=-1$ for $r\in\{5,11,12,15,24,30,37,38\}$;
* $w_r=0$ otherwise.

The explicit enumeration in Appendix A verifies $Aw=0$. The witness vanishes on every axis and sign-cube ray (indices $0,1,2,3,4,17,18,19,20,45,58,59$) but is not identically zero.

Set

$$
f_r=\frac14+\frac18w_r.
$$

Then $f_r\in\{1/8,1/4,3/8\}$ and $Af=\mathbf1$. Suppose $f_r=v_r^{\mathsf T}Mv_r$ for some real symmetric matrix $M$. Then $w_r=8v_r^{\mathsf T}(M-I_4/4)v_r$. Since $w$ vanishes on the axes and cube, the injectivity argument above forces $M=I_4/4$, contradicting the nonzero entries of $w$. QED.

The same obstruction applies to Hermitian quadratic assignments restricted to these real rays: their real symmetric parts determine the real-ray values. This result is a counterexample to uniqueness from the 75 finite-context equations only, not a counterexample to Gleason's theorem, whose hypotheses include all relevant orthogonal subspaces. Nor is it a counterexample to the observed Born rule.

## 10. Physical interpretation, limitations and review questions

In conventional quantum mechanics the Born rule associates a projector with the probability given by its expectation in the state. The native response derived here has precisely that mathematical form for the specified registration. We propose the correspondence

$$
\Pr([v]\mid u,\text{specified context})\ \longleftrightarrow\ Q(u,v).
$$

It is a physical hypothesis that the native state and registration describe the preparation and detector under investigation. It requires an operational map from native states to preparations, measurement settings to contexts, and registered responses to frequencies. The algebra does not identify those maps, supply an outcome-selection mechanism, or prove the physical correspondence.

The distinction matters for publication:

* The unique symmetric metric, frame identity, equivariance, quadratic projection response and contextual normalization are mathematical results with stated premises.
* The finite-context counterexample shows that nonnegativity and the 75 normalization equations alone cannot supply uniqueness of a probability law.
* No result here claims a solution to the physical measurement problem, proof of the full Born rule without measurement assumptions, or empirical confirmation of the IAM.
* This paper concerns a four-dimensional coherent subspace. It does not select the complex field uniquely, recover arbitrary physical degrees of freedom, or derive the complete clock-to-detector dynamics.

A direct test of the correspondence would require specifying how to prepare native directions and implement their complete tetrad measurements. The five overlap values and associated frequency patterns then provide exact targets, but agreement alone would not distinguish this construction from ordinary quantum projection. A discriminating experiment would require an additional IAM prediction that differs from the established theory. No such prediction is claimed here.

## Appendix A. Standalone exact verification

The following Python 3 program uses only the standard library and rational arithmetic. Coordinates are doubled numerator pairs; dot products have denominator four and squared overlaps denominator sixteen. Ray indexing is exactly the ordering specified in section 9. The program reproduces the principal numerical assertions and checks the explicit witness.

~~~python
from itertools import product, permutations
from collections import Counter
from fractions import Fraction

Z = (0, 0)

def mul(x, y):
    a, b = x
    c, d = y
    return a*c+b*d, a*d+b*c+b*d

def neg(x):
    return -x[0], -x[1]

def dot(u, v):
    return tuple(map(sum, zip(*(mul(a,b) for a,b in zip(u,v)))))

def opposite(u):
    return tuple(map(neg, u))

def rank(rows):
    m = [list(map(Fraction, row)) for row in rows]
    r = 0
    for j in range(len(m[0])):
        k = next((k for k in range(r,len(m)) if m[k][j]), None)
        if k is None:
            continue
        m[k], m[r] = m[r], m[k]
        t = m[r][j]
        m[r] = [x/t for x in m[r]]
        for k in range(r+1, len(m)):
            t = m[k][j]
            if t:
                m[k] = [a-t*b for a,b in zip(m[k],m[r])]
        r += 1
        if r == len(m):
            break
    return r

V = set()
for i in range(4):
    for s in (-1,1):
        V.add(tuple((2*s,0) if j==i else Z for j in range(4)))
V.update(tuple((s,0) for s in signs)
         for signs in product((-1,1), repeat=4))
base = [Z,(1,0),(0,1),(-1,1)]
for p in permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4)
           for j in range(i+1,4)) % 2:
        continue
    for signs in product((-1,1), repeat=3):
        a = [Z]+[tuple(s*t for t in x)
                 for s,x in zip(signs,base[1:])]
        V.add(tuple(a[j] for j in p))
V = sorted(V)
assert len(V)==120
assert all(dot(v,v)==(4,0) for v in V)
assert set(map(opposite,V))==set(V)

frame = [[tuple(map(sum,zip(*(mul(v[i],v[j]) for v in V))))
          for j in range(4)] for i in range(4)]
assert frame==[[(120,0) if i==j else Z
                for j in range(4)] for i in range(4)]
print("PASS exact frame: FF^T = 30 I4")

D = Counter(dot(u,v) for u in V for v in V)
assert D=={(-4,0):120, (4,0):120, Z:3600,
           (-2,0):2400, (2,0):2400,
           (0,-2):1440, (0,2):1440,
           (-2,2):1440, (2,-2):1440}
Q = Counter()
for d,n in D.items():
    Q[mul(d,d)] += n
assert Q=={Z:3600,(8,-4):2880,(4,0):4800,
           (4,4):2880,(16,0):240}
print("PASS 14400 ordered overlaps; nine signed, five squared")

R = [v for v in V if v<opposite(v)]
assert len(R)==60
N = [{j for j,w in enumerate(R) if dot(v,w)==Z} for v in R]
T = [(a,b,c,d) for a in range(60)
     for b in sorted(N[a]) if a<b
     for c in sorted(N[a]&N[b]) if b<c
     for d in sorted(N[a]&N[b]&N[c]) if c<d]
assert len(T)==len(set(T))==75
for u in V:
    for t in T:
        s = tuple(map(sum,zip(*(mul(dot(u,R[i]),dot(u,R[i]))
                                for i in t))))
        assert s==(16,0)
print("PASS 60 rays; 75 contexts; 9000 Parseval cases")

A = [[int(i in t) for i in range(60)] for t in T]
assert rank(A)==42
print("PASS incidence rank 42; affine dimension 18")

plus = {6,9,10,16,23,29,39,40}
minus = {5,11,12,15,24,30,37,38}
w = [int(i in plus)-int(i in minus) for i in range(60)]
assert any(w)
assert all(sum(w[i] for i in t)==0 for t in T)
I = [i for i,v in enumerate(R) if all(x[1]==0 for x in v)]
assert I==[0,1,2,3,4,17,18,19,20,45,58,59]
assert all(w[i]==0 for i in I)
f = [Fraction(1,4)+Fraction(x,8) for x in w]
assert min(f)==Fraction(1,8) and max(f)==Fraction(3,8)
assert all(sum(f[i] for i in t)==1 for t in T)
print("PASS explicit strictly positive nonquadratic witness")
~~~

### Verification record

On 15 December 2026 an independent Python audit constructed all vertices by integer-pair arithmetic, reproduced the frame and full overlap histograms, enumerated the 75 contexts, checked 9,000 Parseval cases, and obtained rank 42 using exact rational matrix operations. It also generated the compact integer null vector above by imposing vanishing on the axis and cube rays. The printed 16 nonzero entries and extrema were checked against the incidence matrix. Appendix A is a standalone standard-library adaptation of that audit. The proofs of the invariant metric and transport intertwining are algebraic; the complete historical transport audit was not rerun for this release.

## References and research provenance

1. Stewart, R. A. L. (2026). *Wave–Particle Duality and Observational Collapse in the Icosian Arithmetic Machine*. Public-review preprint 001. [Companion publication](001_Wave_Particle_Duality_and_Observational_Collapse.md).
2. IAM internal research, *Native icosian Hilbert construction and finite-context quadratic overlap*, clean-foundations reconstruction, 16 November 2026. Source blob a375f9139f1b262c1b65d3a41e4137661a593402. Historical exact-frame verification blob cfd522898846318669ed9d764f09f5de9e9f78c6; exact-context verification blob 137ef76ffe209baae20cccbaeb5c90dbaaf47d34. These identifiers record internal provenance; the source repositories may not be publicly accessible.
3. IAM internal provenance, *NON-INJECTION RECORD — the Born rule was named, not assumed*, 1 November 2026, source blob 3c806c3fa558e8b4ea92cf2ae841ad550cd52660. The earlier dates reported in this record were not independently authenticated in this release.
4. Gleason, A. M. (1957). Measures on the closed subspaces of a Hilbert space. *Journal of Mathematics and Mechanics*, 6, 885–893. [Article](https://mathweb.ucsd.edu/~nwallach/gleasonq.pdf).
5. Waegell, M., Aravind, P. K., Megill, N. D., & Pavičić, M. (2011). Parity proofs of the Bell–Kochen–Specker theorem based on the 600-cell. *Foundations of Physics*, 41, 883–904. [DOI: 10.1007/s10701-011-9534-7](https://doi.org/10.1007/s10701-011-9534-7). Cited for the established 600-cell context configuration; the present positive-frame-function question is distinct from the binary coloring question.

**Review status:** author research preprint, not peer reviewed. Independent mathematical scrutiny and reproduction are invited. The finite-context proof and physical correspondence should be assessed separately.
