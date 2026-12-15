# The Scalar-Invariant Golden Fold and the Preservation of Geometric Information

**Robert Aaron Lee Stewart**  
**Prime Framework / Icosian Arithmetic Machine — Public-review preprint 003**  
**15 December 2026 · Version 1.0**

## Abstract

A scalar-labelled fold is constructed from native 600-cell directions and a forward fivefold phase selector. Two complementary golden differences provide an invertible transformation over the golden integer ring. Across adjoining scalar bands, the upper arm of a C-state coincides in magnitude and axis with the oppositely signed lower arm of a B-state. The accompanying two-vector seam map has unit determinant up to a golden unit and therefore preserves the full input pair, not merely its boundary projection. The sequence of shared boundaries obeys an exact second-order recurrence with radial multiplier $\phi^2$ and angular increment $72^\circ$. Its direction repeats after five matched blocks although its scale does not. We supply explicit proofs, a standalone exact-arithmetic audit, and the distinction between preservation of a declared geometric state and preservation of an arbitrary physical or computational payload. The construction requires neither numerical normalization nor reversed chronological steps.

## 1. Definitions and scope

Set $\phi=(1+\sqrt5)/2$, $\phi^2=\phi+1$, and $\phi^{-1}=\phi-1$. Let $R=\mathbb Z[\phi]$. Multiplication is exact on coefficient pairs:

$$
(a+b\phi)(c+d\phi)=(ac+bd)+(ad+bc+bd)\phi.
$$

Both $\phi$ and $-\phi$ are units. A scalar rung is a positive real $s$ multiplying native vectors; it is not itself a time coordinate. Scale covariance means an identity remains valid under simultaneous multiplication of its vectors by any positive scalar. It does not mean that physical lengths stay constant.

The carrier $V$ is the 120 unit quaternions of the regular 600-cell: eight signed coordinate axes, sixteen independently signed half-unit cube vertices, and ninety-six even permutations of $(0,\pm1,\pm\phi,\pm\phi^{-1})/2$, with independent signs. Use Hamilton quaternion multiplication and the real inner product $p\cdot q=\operatorname{Re}(\bar p q)$. Its pure direction set $D=\{q\in V:\operatorname{Re}q=0\}$ has 30 signed vectors.

Take a carrier element $g$ with real part $\phi/2$. There are twelve such elements. Conjugation $T(q)=gqg^{-1}$ acts on pure quaternions by a rotation through $72^\circ$ about $\operatorname{Im}g$. For each such $g$ select a pure direction $A_0$ satisfying $A_0\cdot T(A_0)=\phi/2$. Define $A_n=T^n A_0$, with phase $n$ modulo five. Exact enumeration (Appendix A) gives ten signed starts per rotation, representing two antipodal five-cycles. The full signed census is 120, or 60 modulo antipodal sign.

Define the native tracks

$$
O_n=A_n-\phi A_{n+1},\qquad
P_n=\phi(A_{n+1}-A_n).
$$

Here $P_n$ is a direction vector, not a projection operator. The same letter in other publications may denote a different typed object. The forward phase states are

$$
\begin{aligned}
A_n^{\rm state}&=(A_n,A_{n+1}),\\
C_n^{\rm state}&=(-A_n,O_n),\\
B_n^{\rm state}&=(O_n,-A_{n+1}).
\end{aligned}
$$

The folded phase successor follows $C_n\to B_n\to C_{n+1}$. The A track advances one index per matched two-step block. This paper defines and verifies this finite selector on the stated track family; it does not identify it with every IAM clock, arbitrary group transport, or elapsed physical time.

## 2. Theorem 1 — The two-arm fold is reversible over golden integers

For any ordered vector pair $(x,y)$ in a real vector space, define

$$
u=x-\phi y,\qquad v=x-\phi^{-1}y.
$$

Then

$$
\boxed{y=v-u,\qquad x=\phi v-\phi^{-1}u.}
$$

**Proof.** Subtraction gives $v-u=(\phi-\phi^{-1})y=y$. Substituting in either arm gives the stated expression for $x$. The matrix

$$
H=\begin{pmatrix}1&-\phi\\1&-\phi^{-1}\end{pmatrix}
$$

has determinant $\phi-\phi^{-1}=1$. Its inverse therefore has entries in $R$. In particular, the identity applies to vectors with coordinates in $R$, to doubled-coordinate representations, and to real scalar multiples. No norm division is required. QED.

One arm alone is not generally injective: the pairs $(x,y)$ and $(x+\phi z,y+z)$ have the same first arm for any $z$. Information preservation here concerns the ordered **two-arm** transformation, not an arbitrary single-arm observation.

## 3. Theorem 2 — Native fivefold track closure and exact phase lag

For each admitted direct track, $O_n,P_n$ are unit vectors. Indeed,

$$
\|O_n\|^2=1+\phi^2-2\phi(\phi/2)=1,
$$

and

$$
\|P_n\|^2=\phi^2(2-\phi)=1.
$$

Because the axial component of $A_{n+1}$ equals that of $A_n$, $P_n$ lies in the plane perpendicular to $\operatorname{Im}g$. Exact coordinate enumeration establishes the stronger finite-carrier fact: for each of twelve rotations, the six five-element tracks

$$
A,\ -A,\ O,\ -O,\ P,\ -P
$$

are disjoint and exhaust the 30 signed directions of $D$.

There is also an exact lag identity

$$
\boxed{O_{n+3}=A_{n+1}-\phi A_n.}
$$

**Proof.** Write $A_n=h+z_n$ for its axial and planar parts. The rotation on the planar part has characteristic polynomial $X^2-\phi^{-1}X+1$. It follows that $T^2+T^{-2}=-\phi I$ there. With $T^5=I$, $T^3=T^{-2}$ and $T^4=T^{-1}$, the identity

$$
T^3-\phi T^4=T-\phi I
$$

holds on that plane: use $T^{-2}=-\phi I-T^2$ and $T^{-1}=\phi^{-1}I-T$ and then $T^2=\phi^{-1}T-I$. On the axis both sides equal $(1-\phi)I$. Apply the identity to $A_n$. QED.

This yields the complete signed fold table at scale $s$:

| State | First arm $u$ | Complementary arm $v$ |
|---|---|---|
| $A_n$ | $sO_n$ | $-s\phi^{-1}O_{n+3}$ |
| $C_n$ | $s\phi P_n$ | $sO_{n+3}$ |
| $B_n$ | $sA_n$ | $-s\phi^{-1}P_n$ |

Each entry follows by inserting the state pair into Theorem 1 and using $\phi^2=\phi+1$. For example, the C first arm is $-sA_n-\phi sO_n=s\phi^2(A_{n+1}-A_n)=s\phi P_n$. Its complementary arm is $s(A_{n+1}-\phi A_n)$. The B complementary arm is $s(A_n-A_{n+1})=-s\phi^{-1}P_n$. Both signs and golden scale factors must be retained.

## 4. Theorem 3 — Scalar-invariant boundary sewing

At a band with center scale $s$, define the doubled lower, center and upper magnitudes as

$$
2s\phi^{-1},\quad 2s,\quad 2s\phi.
$$

If the upper boundary of this band is identified with the lower boundary of the adjoining band $s'$, then

$$
2s\phi=2s'\phi^{-1}\quad\Longrightarrow\quad s'=\phi^2s.
$$

This is a necessary and sufficient scale relation for the stated boundary matching, not a law forcing physical radii to change.

At matched phase $n$, the C first arm and B complementary arm are

$$
u_C(s,n)=s\phi P_n,\qquad
v_B(s',n)=-s'\phi^{-1}P_n.
$$

Therefore

$$
\boxed{v_B(\phi^2s,n)=-u_C(s,n).}
$$

Their magnitudes and projective axes agree, and their signed representatives are antipodes. The sign is part of the information and is not erased or interpreted as reversed time.

Because both sides are linear in $s$, the identity holds at every positive scale. The band operation advances the declared selector:

$$
C_n(s)\longrightarrow B_n(\phi^2s)
\longrightarrow C_{n+1}(\phi^2s).
$$

The first arrow identifies the boundary arms, not the raw ordered vectors themselves. The second arrow is the ordinary forward native phase step at the adjoining scale, sharing $-s\phi^2A_{n+1}$. No inverse phase step is used.

## 5. Theorem 4 — Preserving seam map and full pair reconstruction

Write the initial C-state pair as $x=-sA_n$, $y=sO_n$. The sewn B-state is $(x',y')=(s\phi^2O_n,-s\phi^2A_{n+1})$. Since $x+y=-s\phi A_{n+1}$,

$$
\boxed{x'=\phi^2y,\qquad y'=\phi(x+y).}
$$

The transformation matrix

$$
M=\begin{pmatrix}0&\phi^2\\\phi&\phi\end{pmatrix}
$$

has determinant $-\phi^3$, a unit of $R$. Its inverse is explicitly

$$
y=\phi^{-2}x',\qquad x=\phi^{-1}y'-\phi^{-2}x'.
$$

The signed seam is preserved in the following precise sense:

$$
x'-\phi^{-1}y'=-(x-\phi y).
$$

In arm coordinates $(u,v)=H(x,y)$, the seam becomes

$$
\boxed{(u',v')=(\phi u-\phi^3v,-u).}
$$

**Proof.** Substitute the inverse in Theorem 1 into $M$, followed by $H$. The resulting arm matrix is $HMH^{-1}=\left(\begin{smallmatrix}\phi&-\phi^3\\-1&0\end{smallmatrix}\right)$, again of determinant $-\phi^3$. Recover the old arms by $u=-v'$ and $v=\phi^{-3}(\phi u-u')$. QED.

Thus the specified seam preserves the full pair with the second arm carrying the remainder of the transformation. Inverses are algebraic reconstruction maps, not a license to run the physical clock backward. This result is stronger than equality of one boundary magnitude, but narrower than a universal assertion about the evolution of every payload in the IAM.

Repeated seam application at arbitrary scales does not accumulate rounding error in exact arithmetic. Finite-width realizations still require a representation and an overflow policy; invertibility over $R$ does not imply bounded storage for unbounded scalar depth.

## 6. Theorem 5 — Equatorial boundary recurrence and scale-independent angular closure

Index successive matched blocks by $n\ge0$, with starting scale $s$. The C representative of each shared boundary is

$$
Q_n=s\phi^{2n+1}P_n.
$$

Then

$$
Q_{n+1}=\phi^2 TQ_n.
$$

The vector $P_n$ lies in the equatorial plane, where $T$ has angular advance $72^\circ$ and $2\cos72^\circ=\phi^{-1}$. The similarity $\phi^2 T$ has trace $\phi$ and determinant $\phi^4$ on that plane. Cayley–Hamilton gives

$$
\boxed{Q_{n+2}=\phi Q_{n+1}-\phi^4Q_n.}
$$

Equivalently, the boundary is a second-order native golden String with characteristic polynomial $X^2-\phi X+\phi^4$. The recurrence is minimal over the reals for a nonzero boundary vector because successive directions are not collinear.

Since $T^5=I$,

$$
\boxed{Q_{n+5}=\phi^{10}Q_n.}
$$

The angular phase returns exactly after five matched blocks (ten selector steps); the point does not return to its original radius. Confusing phase closure with full-state closure would destroy the distinction between angular and scalar information.

## 7. Corollary — Discrete chord and curvature scaling

Let $d_n=Q_{n+1}-Q_n$. The same similarity gives $d_{n+1}=\phi^2Td_n$ and hence $\|d_{n+1}\|=\phi^2\|d_n\|$. The directed turn from one chord to the next remains $72^\circ$; the turning angle per chord length scales by $\phi^{-2}$. The signed planar area product of consecutive radius vectors scales by $\phi^4$. These are statements about discrete geometry, not a unique continuous curvature or physical trajectory.

This boundary is a discrete golden similarity spiral, specifically with radial multiplier $\phi^2$ per $72^\circ$. It is not the conventional golden spiral defined by a multiplier $\phi$ per quarter-turn. A smooth interpolation is optional and is not used in the proof.

## 8. Relation to the native edge and preserving reachability

A separate result in the December 13 corpus considers the native adjacent vertices $q,r$ with $q\cdot r=\phi/2$. At scale $s$ their chord has length

$$
\ell=s\sqrt{2-\phi}=s/\phi.
$$

The maximal antipodal chord is $2s$, so $\ell/(2s)=1/(2\phi)$. The finite native graph, with these nearest-neighbor edges, is unchanged under any positive scalar multiple. This is another exact example of relational invariance. It should not be conflated with the C/B chronological selector or with a measured causal horizon. The earlier corpus also examined Galois-conjugate edges, reachability, and candidate coupling relationships; the physical identifications and coupling law remain outside this preprint.

## 9. Information-preservation boundary

The word preserving has a precise meaning in this paper: the declared two-coordinate transformation admits an exact inverse, including its golden magnitude and polarity. It does not claim a single registered arm contains both input arms, or that an arbitrary state representation is closed under the map. In particular, an earlier radial-codec audit found that homogeneous scale multiplication can move a constrained coefficient payload outside its fixed unscaled chart. That is not a contradiction: invertibility on the ambient pair and closure of a separately constrained payload are different requirements. The moving chart or equivalent scale information must be retained and the aggregate map proved separately.

The construction does not establish a physical radial force, gravity law, spacetime curvature, universal memory density, or empirical quantum prediction. Its contribution is an exact native seam and recurrence with explicit prerequisites. Standard quaternion rotations, unimodular matrices and similarity recurrences are established mathematical tools; the particular signed C/B sewing and its interpretation are the IAM construction under review.

## Appendix A — Standalone exact verification

Python 3, standard library only. Every vector is represented by four doubled golden-integer coefficient pairs. Quaternion multiplication includes the exact factor of two required by this representation. The script checks the full signed census, the six-track partitions, all signed A/B/C arm cases, exact seam inversion, recurrence, and five-block direction returns over 65 scalar rungs.

~~~python
from itertools import product, permutations

Z=(0,0); ONE=(1,0); PHI=(0,1); INV=(-1,1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b):
    return (a[0]*b[0]+a[1]*b[1],
            a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def sm(xs):
    r=Z
    for x in xs: r=add(r,x)
    return r
def va(a,b): return tuple(map(add,a,b))
def vn(a): return tuple(map(neg,a))
def vs(a,b): return va(a,vn(b))
def sc(k,a): return tuple(mul(k,x) for x in a)
def dot(a,b): return sm(mul(x,y) for x,y in zip(a,b))
def half(a):
    assert all(x%2==0 for x in a)
    return tuple(x//2 for x in a)
def qm(a,b):
    w,x,y,z=a; W,X,Y,Zz=b
    return tuple(map(half,(
        sm([mul(w,W),neg(mul(x,X)),neg(mul(y,Y)),neg(mul(z,Zz))]),
        sm([mul(w,X),mul(x,W),mul(y,Zz),neg(mul(z,Y))]),
        sm([mul(w,Y),neg(mul(x,Zz)),mul(y,W),mul(z,X)]),
        sm([mul(w,Zz),mul(x,Y),neg(mul(y,X)),mul(z,W)]))))
def conj(a): return (a[0],*map(neg,a[1:]))
def powphi(n):
    a=ONE
    for _ in range(abs(n)): a=mul(a,PHI if n>=0 else INV)
    return a

V=set()
for i in range(4):
    for s in (-1,1):
        V.add(tuple((2*s,0) if j==i else Z for j in range(4)))
V.update(tuple((s,0) for s in t)
         for t in product((-1,1),repeat=4))
for p in permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4)
           for j in range(i+1,4))%2: continue
    for signs in product((-1,1),repeat=3):
        a=[Z]+[mul((s,0),x)
               for s,x in zip(signs,[ONE,PHI,INV])]
        V.add(tuple(a[j] for j in p))
assert len(V)==120 and all(dot(v,v)==(4,0) for v in V)
D={v for v in V if v[0]==Z}
R={v for v in V if v[0]==PHI}
assert len(D)==30 and len(R)==12

counts=[0]*6
for g in sorted(R):
    def T(v): return qm(qm(g,v),conj(g))
    starts=sorted(a for a in D if dot(a,T(a))==(0,2))
    assert len(starts)==10
    A=[starts[0]]
    for n in range(4): A.append(T(A[-1]))
    assert T(A[-1])==A[0]
    O=[vs(a,sc(PHI,T(a))) for a in A]
    P=[sc(PHI,vs(T(a),a)) for a in A]
    tracks=[A,list(map(vn,A)),O,list(map(vn,O)),P,list(map(vn,P))]
    assert set(sum(tracks,[]))==D and len(set(sum(tracks,[])))==30
    counts[0]+=1
    for a in starts:
        b=T(a); o=vs(a,sc(PHI,b)); p=sc(PHI,vs(b,a)); o3=o
        for _ in range(3): o3=T(o3)
        assert o3==vs(b,sc(PHI,a))
        assert dot(p,g)==Z
        for x,y,u,v in [(a,b,o,vn(sc(INV,o3))),
                         (vn(a),o,sc(PHI,p),o3),
                         (o,vn(b),a,vn(sc(INV,p)))]:
            assert vs(x,sc(PHI,y))==u and vs(x,sc(INV,y))==v
            assert vs(v,u)==y
            assert vs(sc(PHI,v),sc(INV,u))==x
            counts[1]+=1
        for k in range(-32,33):
            s=powphi(k); x=sc(s,vn(a)); y=sc(s,o)
            xp=sc(powphi(2),y); yp=sc(PHI,va(x,y))
            assert xp==sc(powphi(k+2),o)
            assert yp==sc(powphi(k+2),vn(b))
            assert vs(xp,sc(INV,yp))==vn(vs(x,sc(PHI,y)))
            assert sc(powphi(-2),xp)==y
            assert vs(sc(INV,yp),sc(powphi(-2),xp))==x
            counts[2]+=1
            Q=sc(powphi(k+1),p)
            Q1=sc(powphi(k+3),T(p))
            Q2=sc(powphi(k+5),T(T(p)))
            assert Q2==vs(sc(PHI,Q1),sc(powphi(4),Q))
            counts[3]+=1
            t=p
            for _ in range(5): t=T(t)
            assert sc(powphi(k+11),t)==sc(powphi(10),Q)
            counts[4]+=1
        counts[5]+=1
assert counts==[12,360,7800,7800,7800,120]
print("PASS partitions, arms, seams, recurrences, returns, signed starts:",
      counts)
~~~

**Verification record, 15 December 2026:** A fresh independent exact-arithmetic execution reproduced the count vector $[12,360,7800,7800,7800,120]$. The published script is the same calculation with formatting and equivalent simplifications of two assertions. The finite check supplements the homogeneous algebraic proof, which has no scalar-depth cutoff. Historical 64-block replay and root payload tests are recorded separately below, not claimed as newly executed today.

## Research provenance and earlier verification

* Stewart, R. A. L., *IAM — Scalar-invariant golden fold and the equatorial boundary String*, 8 December 2026. Internal Math repository, IAM_Geometric_Observations/Research_2026-12-08/IAM_Scalar_Invariant_Fold_Sewing.md, source blob f5a185cf288496f9f074bc74fb2e8a1ee2d69cb6. Governing source for the scalar-band correction, two-arm table, signed seam, and recurrence. Its historical report records 180 histories of 64 blocks, 11,520 scaled sewing checks, 11,160 recurrence/curvature checks and 10,620 five-block returns, together with 120 directed-root checks. Those complete historical runs were not repeated in this release.
* Stewart, R. A. L., *Preserving fold: reachability and wrapped phase*, 13 December 2026, source blob c909cdc36c39801475ff11a987f81f1e220c2e4a.
* Stewart, R. A. L., *Native edge and maximum chord: preserving fold*, 13 December 2026, source blob 9573c3f057af4da7caac1c21d4cc29be37bd5d31.
* Stewart, R. A. L., *Radial seam codec and full path memory*, 13 December 2026, source blob 65b3e87069e250036fe49c51486d2fa5a0336e95. Source for the warning about constrained aggregate payloads and moving charts.
* Companion public preprints: [001 — Wave–particle duality and observational collapse](001_Wave_Particle_Duality_and_Observational_Collapse.md); [002 — Native quadratic overlap and Born-rule correspondence](002_Native_Quadratic_Overlap_and_Born_Rule_Correspondence.md).

Internal source identifiers document the research genealogy, not externally authenticated priority dates. The original repositories may remain private; the definitions, principal proofs and verification needed to examine this paper are included here.

**Review status:** research preprint, not peer reviewed. Independent exact reproduction and criticism are invited.
