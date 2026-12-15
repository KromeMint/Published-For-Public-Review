# Ordered Holonomy and Native Relational Computation: The Algebra of Geometric Operators

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 007 · Version 1.0 · 15 December 2026**

## Abstract

We develop the distinction between central class operators, ordered geometric transport, and covariant comparative Strings on the binary icosahedral carrier. The nine native relative-element classes coincide with nine exact shortest-path and chord qualifiers. Their integral class algebra is commutative and is generated over the rationals by the native nearest-neighbor adjacency operator, whose minimal polynomial has degree nine. Ordered quaternion transport instead retains noncommuting information, including a central sign invisible in a projected axis return. We construct a quotient connection, derive transport-aware differences and twisted Fibonacci recurrences, and prove an anchored inverse for the finite comparative commutator on thirty signed pure directions. The latter has two native cycle types of lengths three and five, with ranks twenty and twenty-four, respectively. Ordered path observations admit an associative composition law for polynomial moments. Fresh exact enumeration confirms 14,400 geometric pair qualifiers, all 81 class products, the corrected adjacency annihilator, the full 240-pair commutator census and 648,000 anchored recovery comparisons over three finite fields. The results concern explicit mathematical operators; they do not establish physical curvature, computational complexity advantages or a complete physical clock-selection law.

## 1. Native carrier and notation

Let $\phi=(1+\sqrt5)/2$, $\psi=1-\phi$, so $\phi^2=\phi+1$, $\phi\psi=-1$. The coefficient ring is $R=\mathbb Z[\phi]$. Its pair arithmetic is

$$
(a,b)(c,d)=(ac+bd,ad+bc+bd),\qquad
\sigma(a,b)=(a+b,-b).
$$

Let $G=2I$ be the 120 unit Hamilton quaternions at the vertices of the regular 600-cell: eight signed coordinate axes, sixteen independently signed vectors $(1,1,1,1)/2$, and ninety-six even permutations of $(0,\pm1,\pm\phi,\pm(\phi-1))/2$ with independent nonzero signs. We use the Hamilton convention $i^2=j^2=k^2=ijk=-1$. In the verification, each quaternion coordinate is stored as a doubled numerator pair, representing $(a+b\phi)/2$.

For $q,r\in G$, the native inner product is $\langle q,r\rangle=\operatorname{Re}(q^{-1}r)$. The graph edge criterion is $\langle q,r\rangle=\phi/2$. This adjacency is a defined geometric relation, not necessarily the physical chronological exchange rule.

There are three different spaces in this paper:

* Formal class sums and their regular-action linear operators.
* Ordered group or fiber transport, retaining the quaternion lift.
* Scalar or vector observations of those transports, which may discard information.

They must not be interchanged. A String is a recursively or comparatively generated indexed object as defined in preprint 005; its coefficient space and comparator are part of its definition.

## 2. Theorem 1 — Nine native comparative classes

For an ordered pair $(q,r)$ define its relative element $x=q^{-1}r$ and native qualifier

$$
Q(q,r)=(h,\nu,\delta^2),
\qquad \delta^2=2-2\langle q,r\rangle,
$$

where $h$ is shortest adjacency distance and $\nu$ counts shortest vertex paths.

**Theorem.** The nine possible qualifiers are precisely the nine conjugacy classes of the relative element in $2I$.

| Class | Size per origin | Element order | $h$ | $\nu$ | $\delta^2$ |
|---|---:|---:|---:|---:|---|
| $K_0$ | 1 | 1 | 0 | 1 | 0 |
| $K_1$ | 12 | 10 | 1 | 1 | $2-\phi$ |
| $K_2$ | 12 | 5 | 2 | 1 | $3-\phi$ |
| $K_3$ | 20 | 6 | 2 | 3 | 1 |
| $K_4$ | 12 | 10 | 3 | 1 | $1+\phi$ |
| $K_5$ | 30 | 4 | 3 | 8 | 2 |
| $K_6$ | 12 | 5 | 4 | 1 | $2+\phi$ |
| $K_7$ | 20 | 3 | 4 | 27 | 3 |
| $K_8$ | 1 | 2 | 5 | 12 | 4 |

**Proof.** Quaternion scalar part is invariant under conjugation. The explicit coordinate set gives nine distinct scalar parts with the displayed cardinalities. Conjugating a representative by all 120 group elements gives the entire corresponding scalar level in each case, an exact finite verification reproduced below. For the graph distance and route count, breadth-first search initializes the origin with distance zero and count one; each first discovery sets the distance, and each edge from the previous distance shell adds its predecessor's route count. Exact enumeration from every origin produces the displayed pair $(h,\nu)$ for each relative class. This is a finite exhaustive proof on the specified carrier, not a sampling argument. The squared chord follows from the scalar part. QED.

The shell population is $(1,12,32,42,32,1)$, so hop distance alone merges several distinct relative classes. In particular the orthogonal class has thirty possible targets and eight shortest three-hop paths per target. The antipodal class has twelve shortest five-hop paths to its unique target. The path count is not a count of independent payload degrees of freedom.

## 3. Theorem 2 — Native class algebra and ninth-order comparative closure

Write the same symbol $K_i$ for the formal sum of all elements in class $i$ in the integral group algebra. Since conjugation permutes every class internally, each sum is central. The product is

$$
K_iK_j=\sum_{k=0}^{8}N_{ij}^{k}K_k,
$$

where $N_{ij}^{k}$ counts ordered factorizations $ab=w$, for fixed $w$ in class $k$ and $a,b$ in classes $i,j$. The count is independent of $w$ by simultaneous conjugation of the factors. All coefficients are nonnegative integers and the class algebra is commutative.

Let $A=K_1$ denote the native adjacency class operator and $B=K_4$ the corresponding golden-shadow edge class on the original group labels. Exact multiplication gives

$$
\begin{aligned}
A^2&=12K_0+5K_1+K_2+3K_3,\\
B^2&=12K_0+3K_3+5K_4+K_6,\\
AB=BA&=K_2+2K_5+K_6+3K_7.
\end{aligned}
$$

These are exact ordered-factor counts, not a fitted polynomial.

### A single generator for nine central channels

Express $K_0,A,\ldots,A^8$ in the nine class-sum coordinates. The determinant of the resulting matrix is

$$
1794974714265600\ne0.
$$

Thus the powers form a basis of the rational class algebra. In the faithful regular representation they remain linearly independent. Exact class convolution gives the minimal polynomial

$$
\boxed{
P(X)=X(X-12)(X-3)(X+2)(X+3)
(X^2-6X-36)(X^2-4X-16).
}
$$

Its expansion is

$$
\begin{aligned}
P(X)={}&X^9-20X^8+39X^7+940X^6-1584X^5\\
&-18360X^4-3456X^3+103680X^2+124416X.
\end{aligned}
$$

**Editorial correction:** the November 10 atlas displays a positive coefficient for $X^5$ in its expanded polynomial. Direct expansion of its factored form and the new exact group-algebra audit both give the negative coefficient above. The historical source remains unchanged.

The degree is minimal because the first nine powers are independent, and $P(A)=0$ by exact convolution. Consequently an adjacency-generated String $s_{n+1}=As_n$ satisfies $P(E)s=0$ in the regular representation, including coefficient modules on which the integer operations are defined. An individual String can have a smaller minimal annihilator. Over finite characteristic the characteristic-zero independence conclusion need not survive reduction.

The algebra is generated by $A$ over the rationals, not necessarily as an integral polynomial algebra. Reconstructing every class sum from powers may require denominators; using the original integral basis avoids that assumption.

**Critical boundary:** central operations cannot encode arbitrary order-sensitive holonomy. In particular $AB-BA=0$. An ordered connection is a separate object.

## 4. Theorem 3 — Ordered covariant Strings and geometric transport

Let $M_v$ be an additive $R$-module at a geometric seat $v$. For each admitted directed edge $e:v\to w$, specify an invertible $R$-linear transport $U_e:M_v\to M_w$ with $U_{e^{-1}}=U_e^{-1}$. For a chronological path $\gamma=(e_1,\ldots,e_m)$ define

$$
U_\gamma=U_{e_m}\cdots U_{e_1}.
$$

A comparative difference between successive samples must first identify their fibers:

$$
\boxed{(\nabla_U s)_n=s_{n+1}-U_n s_n.}
$$

For a change of local frame $g_v$, let $s'_n=g_{v_n}s_n$ and $U'_e=g_wU_eg_v^{-1}$. Direct substitution yields

$$
(\nabla_{U'}s')_n=g_{v_{n+1}}(\nabla_U s)_n.
$$

Intermediate frame factors telescope along a path. For a loop based at $v$, the holonomy transforms by conjugation $U'_\gamma=g_vU_\gamma g_v^{-1}$. Thus whether it is identity is independent of the choice of frame. But if $U_e=g_wg_v^{-1}$ globally, every closed path has identity transport. Pure frame changes alone do not manufacture nontrivial holonomy.

### Transported Fibonacci Strings

Let $f_{n+2}=f_{n+1}+f_n$ and $G_{n+1}=U_nG_n$, $G_0=I$. Then $s_n=G_nf_n$ satisfies

$$
\boxed{s_{n+2}=U_{n+1}s_{n+1}+U_{n+1}U_ns_n.}
$$

This follows by applying $G_{n+2}$ to the original recurrence. The product order is essential. For a fixed invertible operator $U$, the covariant annihilator is

$$
E^2-UE-U^2=(E-\phi U)(E-\psi U)
$$

over the golden coefficient extension, since the constant operator, shift and central golden scalars commute. The identity is not a claim that every varying connection has a constant annihilator.

If $U$ is an H30 seat permutation, $U^{30}=I$ does not imply $s_{n+30}=s_n$: the coefficients can evolve independently. The fifteenth power on independent seat labels is an antipodal relabeling, not necessarily scalar negation of a stored payload.

## 5. Theorem 4 — Quotient return and a noncommuting lifted phase

Let $D$ be the 30 signed pure unit quaternions in $G$, and let $\mathcal A=D/\{\pm1\}$ be the fifteen unoriented axes. The adjoint action $x\mapsto gxg^{-1}$ is transitive on both sets. At a signed direction $u$, its stabilizer is

$$
H_u=\{1,u,-1,-u\}\cong C_4.
$$

At its axis, choose a native pure unit $v$ perpendicular to $u$ and put $w=uv$. The axis stabilizer is

$$
H_{[u]}=\{\pm1,\pm u,\pm v,\pm w\}\cong Q_8.
$$

Indeed the displayed elements fix the signed direction or its axis as appropriate, and orbit-stabilizer gives sizes $120/30=4$ and $120/15=8$. Transitivity follows from the single conjugacy class of pure units in Theorem 1. Quaternion multiplication gives $uv=-vu$ and $uvu^{-1}v^{-1}=-1$.

Therefore two axis-returning transports can reverse the sign of their lifted product under order reversal, even though both return to the same axis. In the adjoint representation the central sign is invisible. This is a precise finite double-cover obstruction to identifying projected return with full signed return.

### Quotient connection and exact residual composition

Fix a root $r$ in either quotient and choose a section $s(x)\in G$ carrying $r$ to $x$, with $s(r)=1$. For a generator-labelled edge $g:x\to y$ define

$$
c(g,x)=s(y)^{-1}gs(x).
$$

This residual belongs to the root stabilizer. Its inverse corresponds to the reversed edge. A chronological path has exact group product

$$
g_m\cdots g_1
=s(x_m)c(g_m,x_{m-1})\cdots c(g_1,x_0)s(x_0)^{-1}.
$$

All internal section factors cancel. This identity reconstructs the ordered action from quotient endpoints and residual products at every length.

Changing the section to $s'(x)=s(x)t(x)$ with $t(x)$ in the root stabilizer sends the residual to $t(y)^{-1}c(g,x)t(x)$. This is an exact connection on the chosen generator-labelled graph, not automatically a physical curvature tensor.

The signed-direction residual admits the two-bit phase exponent of $u^a$, $a\bmod4$. For the axis quotient write $u^a v^b$ with $a\bmod4$, $b\bmod2$. Multiplication becomes

$$
\boxed{
(a,b)(c,d)=
(a+(-1)^b c+2bd\bmod4,\ b+d\bmod2).
}
$$

The proof uses $vu=u^{-1}v$ and $v^2=u^2$. This is a three-bit representation of the eight possible residual group elements, not a three-bit representation of every path history. The quotient site and the relevant edge residual still have to be determined. Different histories producing the same residual cannot be separated by that residual alone.

## 6. Theorem 5 — Finite comparative commutator and anchored recovery

Take all twelve generators $g$ with real part $-\phi/2$ and all twenty generators $h$ with real part $1/2$. They have orders five and six respectively. Define

$$
X=\operatorname{Ad}_g,\quad Y=\operatorname{Ad}_h,\quad
K=XYX^{-1}Y^{-1}.
$$

These act on the thirty signed pure directions. The quaternion commutator is $k=ghg^{-1}h^{-1}$. Writing $A=2\operatorname{Im}g$, $B=2\operatorname{Im}h$, $C=A\times B$, the scalar identity is

$$
\operatorname{Re}k=1-\frac{C\cdot C}{8}.
$$

To derive it, write the product as $(ghg^{-1})h^{-1}$. Its scalar part is $h_0^2$ plus the dot product of the rotated imaginary part of $h$ and the original imaginary part. The unit-quaternion rotation formula reduces that dot product by $2\|\operatorname{Im}g\times\operatorname{Im}h\|^2$.

Exact coordinate enumeration yields the following two classes, with no fixed direction in either adjoint action:

| Cross squared norm | Scalar part of $k$ | Order of $k$ | Cycle length of $K$ | Pairs |
|---|---|---:|---:|---:|
| 4 | $1/2$ | 6 | 3 | 120 |
| $4\phi^{-2}$ | $\phi/2$ | 10 | 5 | 120 |

The commutator adjoint has order three or five. No such element can lie in the order-four stabilizer of a signed direction, so neither action has a fixed direction. Since both orders are prime, all cycles have the corresponding length.

Now use permutation matrices acting on coefficient columns on the signed direction set (push-forward convention). Define $\Delta_X=X-I$, $\Delta_Y=Y-I$. Their comparative commutator is

$$
\boxed{\mathcal C=[\Delta_X,\Delta_Y]=XY-YX=(K-I)YX.}
$$

Let $z=YXf$, $y=\mathcal C f$. On an ordered $p$-cycle $u_j=K^j u_0$, the equation is

$$
y_j=z_{j-1}-z_j,\qquad
z_j=z_0-\sum_{i=1}^j y_i.
$$

The consistency condition is $\sum_{j=0}^{p-1}y_j=0$. One anchored coefficient $z_0$ per cycle fixes every other coefficient. Then recover $f=X^{-1}Y^{-1}z$.

The proof uses only addition and subtraction; it holds over any field, including characteristics three and five, where the corresponding cycle mean cannot generally be divided by its length.

| Cycle length | Number of anchors | Rank on 30 signed directions |
|---:|---:|---:|
| 3 | 10 | 20 |
| 5 | 6 | 24 |

This proves that the observation kernel has precisely the dimension of the missing cycle anchors. It also establishes an exact reversible augmented read contract: the comparison alone is not injective, but comparison plus one anchor per cycle is.

## 7. Theorem 6 — Differential bracket closure is a different operator

On the ambient three-vector readout define unnormalized conjugation derivatives

$$
D_A(u)=2A\times u,\qquad D_B(u)=2B\times u.
$$

For the chosen generator scalar parts, the conjugation angles are $8\pi/5$ and $2\pi/3$ about their respective imaginary axes. The centered rotation difference is twice the sine of the rotation angle times the cross-product map with the unit axis. Using $\|A\|^2=3-\phi$, $\|B\|^2=3$, the normalization cancels to give

$$
D_A=-2\phi^{-1}(X-X^{-1}),\qquad
D_B=2(Y-Y^{-1}).
$$

Here $X,Y$ act on ambient vectors, not the thirty-coordinate weight representation of the preceding section. The standard vector triple-product identity gives

$$
\boxed{J=[D_A,D_B]=4C\times,\qquad J^3=-16(C\cdot C)J.}
$$

Hence the two cubic identities are $J^3=-64J$ and $J^3=-64\phi^{-2}J$ respectively. The remaining nested brackets are

$$
[D_A,J]=4[(A\cdot B)D_A-(A\cdot A)D_B],
$$

$$
[D_B,J]=4[(B\cdot B)D_A-(A\cdot B)D_B].
$$

They follow by applying $[a\times,b\times]=(a\times b)\times$. Since $A,B$ are nonparallel, $A,B,C$ are linearly independent. Their cross operators close as the three-dimensional rotation-generator Lie algebra.

Equivalently, the bracket uses eight signed ordered two-rotation terms obtained by expanding the product of the centered differences. This is not the finite comparison matrix $\mathcal C$, whose kernel and rank were proved in section 6. Nor is it an ordinary derivation on the pointwise algebra of functions on a finite set (such derivations vanish in characteristic zero, as shown in preprint 005).

## 8. Word closure and the operator-space boundary

For the fixed representative $g=(-\phi+j+(\phi-1)k)/2$, $h=(1+i+j+k)/2$, take words in the four generators $X,Y,X^{-1},Y^{-1}$. The following word census was independently re-executed in this release.

| Maximum word length | Distinct adjoint maps |
|---:|---:|
| 0 | 1 |
| 1 | 5 |
| 2 | 13 |
| 3 | 24 |
| 4 | 36 |
| 5 | 47 |
| 6 | 55 |
| 7 | 59 |
| 8 | 60 |

The adjoint maps are represented by group elements modulo central sign. All sixty are reached by depth eight. This is a bound for this particular generator alphabet, not the native shortest-adjacency diameter or a universal hardware latency.

Products of differences from identity of length at most $d$ span the same linear operator space as generator words of length at most $d$, by distributive expansion in both directions. The December 8 source additionally reports operator-span dimensions 60 on the full signed direction space, 42 on the even sector, and 59 on the odd sector, based on exact Gram-polynomial and rank certificates. Its parity-restricted rank certificates were not independently rerun in this release. Word counts must not be treated as linear independence without the relevant rank proof. These dimensions refer to a particular representation of the generated group, not the full algebra of arbitrary thirty-by-thirty matrices.

## 9. Theorem 7 — Associative computation of ordered path moments

Let a chronological word $w$ have final state map $P_w$, length $L_w$, and per-edge observations $a_t$. Define its moments, as functions of the starting state, by

$$
M_j(w)(u)=\sum_{t=0}^{L_w-1}t^j a_t.
$$

For $j=0$, the weight is identically one, including at zero. For chronological concatenation $wv$ (first $w$, then $v$),

$$
P_{wv}=P_v\circ P_w,\qquad L_{wv}=L_w+L_v,
$$

$$
\boxed{
M_j(wv)=M_j(w)+
\sum_{i=0}^j\binom ji L_w^{j-i}M_i(v)\circ P_w.
}
$$

Proof: the second word begins at $P_wu$, and its local index $t$ becomes $L_w+t$. Expand the power by the binomial theorem. The composition is associative because both parenthesizations compute the same chronological moment of the concatenated word.

Consequently, known repeated words admit repeated-squaring composition of the full state/length/moment transfer. Arbitrary unrelated chronological sequences do not automatically compress to a small description. Moment degree and integer bit width affect actual cost.

For an oriented cost reversing sign on reversed edges, reversing the word and beginning at its endpoint gives

$$
M_j(w^{-1})(P_wu)
=-\sum_{i=0}^j\binom ji(L_w-1)^{j-i}(-1)^iM_i(w)(u).
$$

This follows from the reverse index $L_w-1-t$. A useful geometric cost is the cross product of successive position vectors; half its sum is the oriented polygonal area vector. Closed paths can have nonzero area even when their endpoint map is identity. In particular, an endpoint map need not contain all information measured along the path.

The earlier December 8 audit reports exact long-word moments for $1,000,000,000,015$ repeats of the four-edge commutator word, equivalent to $4,000,000,000,060$ chronological edges, using ordered composition and an independent periodic power-sum oracle. This is an algorithmic evaluation of a specified repeated word, not a physical run of four trillion ticks. Its historical 345,600 long-path coefficient comparisons and 172,800 reversal comparisons were not rerun here.

## 10. Implications for the IAM computational architecture

This construction gives three mathematically distinct computational mechanisms:

1. Central class computation: nine invariant geometric relationship channels and a fixed ninth-order adjacency recurrence.
2. Ordered state computation: noncommuting transport, signed residual phase, and variable-connection comparative Strings.
3. Observation computation: rank-aware comparative readout, explicit missing anchors, and associative path-moment transfer.

They give a native vocabulary for relational processing: a comparison is selected by the geometric relation and its declared operator, not simply by a scalar opcode detached from the carrier. The actual costs of selecting relations, storing coefficient data, synchronizing clocks, and implementing gate and memory operations remain. These theorems do not show that all general computations can be carried out faster than conventional arithmetic, establish a complexity separation, or identify physical gauge fields or force laws.

The specific H30 chronology remains scoped as in preprint 004. A physical chronological selector must establish which proposed transports are admissible; the full generator alphabet is not automatically a physical contact schedule.

## Appendix A — Standalone exact verification

Python 3, standard library only. The following independently executed audit constructs the group and verifies the nine class qualifiers, class-algebra identities, degree-nine polynomial and determinant, comparative commutator census, anchored recovery over GF(2), GF(3), GF(5), and word-depth census. It uses exact integers throughout.

~~~python
from itertools import permutations,product
from collections import Counter
Z=(0,0); O=(1,0); P=(0,1); M=(-1,1)
def neg(a):return (-a[0],-a[1])
def mul(a,b):
    return (a[0]*b[0]+a[1]*b[1],
            a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def sm(a):return tuple(map(sum,zip(*a)))
def qm(a,b):
    w,x,y,z=a; W,X,Y,Q=b
    c=[sm([mul(w,W),neg(mul(x,X)),neg(mul(y,Y)),neg(mul(z,Q))]),
       sm([mul(w,X),mul(x,W),mul(y,Q),neg(mul(z,Y))]),
       sm([mul(w,Y),neg(mul(x,Q)),mul(y,W),mul(z,X)]),
       sm([mul(w,Q),mul(x,Y),neg(mul(y,X)),mul(z,W)])]
    assert all(x%2==0 for p in c for x in p)
    return tuple(tuple(x//2 for x in p) for p in c)
V=set()
for i in range(4):
    for s in [-1,1]:
        V.add(tuple((2*s,0) if j==i else Z for j in range(4)))
V.update(tuple((s,0) for s in t) for t in product([-1,1],repeat=4))
for p in permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:
        continue
    for s in product([-1,1],repeat=3):
        q=[Z]+[mul((t,0),x) for t,x in zip(s,[O,P,M])]
        V.add(tuple(q[i] for i in p))
V=sorted(V); ix={q:i for i,q in enumerate(V)}; assert len(V)==120
T=[[ix[qm(q,r)] for r in V] for q in V]
I=ix[((2,0),Z,Z,Z)]; inv=[row.index(I) for row in T]
anti=[ix[tuple(map(neg,q))] for q in V]
scalars=[(2,0),P,M,O,(1,-1),Z,(0,-1),(-1,0),(-2,0)]
cls=[scalars.index(q[0]) for q in V]
C=[[j for j in range(120) if cls[j]==k] for k in range(9)]
assert list(map(len,C))==[1,12,12,20,12,30,12,20,1]
hv=[(0,1),(1,1),(2,1),(2,3),(3,1),(3,8),(4,1),(4,27),(5,12)]
for c in C:
    assert {T[T[g][c[0]]][inv[g]] for g in range(120)}==set(c)
adj=[[row[g] for g in C[1]] for row in T]
for i in range(120):
    d=[-1]*120;n=[0]*120;q=[i];d[i]=0;n[i]=1
    for a in q:
        for b in adj[a]:
            if d[b]<0:d[b]=d[a]+1;q.append(b)
            if d[b]==d[a]+1:n[b]+=n[a]
    for j in range(120):
        assert (d[j],n[j])==hv[cls[T[inv[i]][j]]]
print('PASS 14400 pair qualifiers and nine conjugacy classes')
def prod(a,b):
    c=[0]*120
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:c[T[i][j]]+=x*y
    return c
basis=[[int(c==k) for c in cls] for k in range(9)]
def coeff(a):return [a[c[0]] for c in C]
for a in basis:
    for b in basis:
        c=prod(a,b)
        assert all(c[i]==c[C[cls[i]][0]] for i in range(120))
        assert c==prod(b,a)
assert coeff(prod(basis[1],basis[1]))==[12,5,1,3,0,0,0,0,0]
assert coeff(prod(basis[4],basis[4]))==[12,0,0,3,5,0,1,0,0]
assert coeff(prod(basis[1],basis[4]))==[0,0,1,0,0,2,1,3,0]
pol=[0,124416,103680,-3456,-18360,-1584,940,39,-20,1]
a=basis[0];r=[0]*120;powers=[]
for c in pol:
    powers.append(coeff(a))
    r=[x+c*y for x,y in zip(r,a)];a=prod(a,basis[1])
assert not any(r)
# Fraction-free Bareiss determinant
B=[row[:] for row in powers[:9]];sign=1;prev=1
for j in range(8):
    k=next(k for k in range(j,9) if B[k][j])
    if k!=j:B[j],B[k]=B[k],B[j];sign=-sign
    pivot=B[j][j]
    for k in range(j+1,9):
        for l in range(j+1,9):
            num=B[k][l]*pivot-B[k][j]*B[j][l]
            assert num%prev==0
            B[k][l]=num//prev
        B[k][j]=0
    prev=pivot
assert abs(sign*B[8][8])==1794974714265600
print('PASS 81 class products, corrected polynomial, determinant',sign*B[8][8])
U=C[5];ad=lambda g,u:T[T[g][u]][inv[g]]
counts=Counter();recovery=0
for g in C[6]:
    for h in C[3]:
        k=T[T[T[g][h]][inv[g]]][inv[h]]
        p={3:3,1:5}[cls[k]];counts[p]+=1
        seen=set();cycles=[]
        for u in U:
            if u in seen:continue
            cyc=[];v=u
            while v not in seen:
                seen.add(v);cyc.append(v);v=ad(k,v)
            assert v==u and len(cyc)==p;cycles.append(cyc)
        for mod in [2,3,5]:
            for u in U:
                z=[0]*120;z[ad(h,ad(g,u))]=1
                for cyc in cycles:
                    y=[(z[cyc[(j-1)%p]]-z[v])%mod
                       for j,v in enumerate(cyc)]
                    v=z[cyc[0]]
                    for j in range(p):
                        if j:v=(v-y[j])%mod
                        assert v==z[cyc[j]];recovery+=1
assert counts=={3:120,5:120}
g=ix[((0,-1),Z,O,M)];h=ix[(O,O,O,O)];cur={I};depth=[]
for d in range(9):
    depth.append(len({min(x,anti[x]) for x in cur}))
    cur|={T[y][x] for x in cur for y in [g,h,inv[g],inv[h]]}
assert depth==[1,5,13,24,36,47,55,59,60]
print('PASS commutator census',dict(counts),
      'anchored coordinate checks',recovery,'word-depth census',depth)
~~~

### Fresh execution, 15 December 2026

The independent Python run returned:

~~~text
PASS 14400 pair qualifiers and nine conjugacy classes
PASS 81 class products, corrected ninth-order polynomial, determinant 1794974714265600
PASS commutator census {3: 120, 5: 120} anchored coordinate checks 648000 word-depth census [1, 5, 13, 24, 36, 47, 55, 59, 60]
~~~

The 648000 checks comprise 240 generator pairs times 3 fields times 30 input basis columns times 30 recovered output coefficients. The basis witnesses support the linear anchored inverse, not a statistical claim about arbitrary physical signals. The differential and path-moment identities are established algebraically above; their larger historical software experiments were not independently re-executed here.

## Research provenance and review status

* IAM corpus, *Native 600-cell holonomy atlas*, 10 November 2026, blob 630fd7488c965553a3e584af083cd98e31e56fcc. Source of the nine qualifiers, integral class algebra and adjacency recurrence. Expanded polynomial corrected in this preprint.
* IAM corpus, *Native String Holonomy — full mathematical foundations, twisted Fibonacci calculus, and 23 original/shadow interfaces*, 11 November 2026, blob 82128939caf2ef02d58cab01764636458ce905f7. Source of the typed covariant comparative and transported Fibonacci framework.
* IAM Math repository, *Noncommuting comparative strings and exact ordered curve integration*, 8 December 2026, blob f1ac1f6809d6a8b039c2a08abaf66c3fbb178173. Source of the finite and differential commutator results, operator-span ranks and chronological moment transfer.
* IAM Math repository, *Native holonomy connection and curvature/axial decomposition*, 8 December 2026, blob bd375b24daf0a628db846b9eb1901d18d4f8d98e. Source of the stabilizer connection and residual phase arithmetic.

Companion preprints: [004 — Native temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md); [005 — String Mathematics](005_String_Mathematics_Foundations_and_Generalized_Discrete_Calculus.md); [006 — Geometric memory](006_Geometric_Memory_and_Dynamic_Persistence.md).

Internal blob identifiers record the genealogy of the research, not independently authenticated priority dates; private source repositories may not be accessible to reviewers. The principal constructions and fresh reproduction program are supplied here. Class algebras, finite group actions, quaternion stabilizers, covariant differences and polynomial moment identities are established mathematical tools. This paper presents their explicit native icosian specialization and integration into the IAM comparative-computation architecture. Novelty relative to the wider literature remains a question for independent review.

**Review status:** author research preprint, AI-assisted synthesis, not peer reviewed. Independent reproduction and criticism invited.
