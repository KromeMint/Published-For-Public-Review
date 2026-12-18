# Weighted-forest reconstruction for higher noncommutative comparative Strings

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M040 · 18 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M007](M007_Joint_Noncommutative_Comparative_Strings.md) identifies registered ordered comparisons with differences along effective group commutators; first-order joint recovery is governed by the connected components of an incidence graph. [M039](M039_Mixed_Order_Multistride_Comparative_Reconstruction.md) treats mixed-depth comparisons along commuting cyclic strides. Here we determine the integral obstruction for arbitrarily many, possibly noncommuting, permutation channels and arbitrary positive comparison depths. At a prime $p$, prime-to-$p$ parts compress to an orbit partition. If the $p$-parts have order at most $p$, the remaining row lattice lies between a weighted graph-incidence lattice $F$ and $pF$. A minimum spanning forest and a residue-space rank filtration yield every local Smith exponent: an edge of weight $t$ contributes either $t$ or $t+1$, with multiplicities specified by filtered rank differences. This covers all permutation representations of the icosahedral rotation group $A_5$. For mixed effective order-three/order-five pairs we give an exhaustively audited bounded residue table which determines every Smith factor at unbounded depths.

## 1. Setup and registered comparisons

Let $X$ have $N$ states, $P_g f(v)=f(g^{-1}v)$ for a permutation $g$, and $D_g=P_g-I$. Since $P_xP_y=P_{xy}$,

$$
 C_{x,y}=D_xD_y-D_yD_x=P_{xy}-P_{yx},\qquad
 P_{yx}^{-1}C_{x,y}=D_{x^{-1}y^{-1}xy}.
$$

The registered higher comparative of depth $r$ is $(P_{yx}^{-1}C_{x,y})^r$, not generally $P_{yx}^{-r}C_{x,y}^r$, since the output registration need not commute with the operator.

For arbitrary effective permutations $g_i$ and depths $r_i\ge1$, vertically stack $M=(D_{g_i}^{r_i})_i$. Let $H=\langle g_i\rangle$ have $c$ orbits. Finite-order matrices are semisimple in characteristic zero, so $\ker D_{g_i}^{r_i}=\ker D_{g_i}$ over $\mathbb Q$. The joint kernel consists of constants on the $H$-orbits. The rank of $M$ is $N-c$, and its integral row cokernel is

$$
 \mathbb Z^N/\operatorname{row}_{\mathbb Z}(M)
 \cong \mathbb Z^c\oplus\bigoplus_{j=1}^{N-c}\mathbb Z/d_j\mathbb Z,\quad d_j\mid d_{j+1}.
$$

We calculate the valuations of the nonzero Smith factors $d_j$, including zero valuations of units, at each prime.

## 2. Prime-local compression (arbitrary finite permutation orders)

Work over $R=\mathbb Z_p$, the $p$-adic integers. A permutation $g$ of order $p^a m$, $(p,m)=1$, has commuting power factors $g=u h$, with $u$ of order $p^a$ and $h$ of order $m$ (choose the power exponents by the Chinese remainder theorem). Define

$$
 E=m^{-1}\sum_{j=0}^{m-1}P_h^j.
$$

On row vectors this idempotent splits $R^X$ into complementary summands $R^XE$ and $R^X(I-E)$, stable under $P_g,P_u$. On the first summand $D_g=D_u$. On the second, $P_h-I$ is invertible: modulo $p$, a vector fixed by $P_h$ is fixed by $E$, and so is zero if it belongs to the complementary summand. The same holds for $P_h^{p^a}-I$ since $h^{p^a}$ generates $\langle h\rangle$. Modulo $p$,

$$
 D_g^{p^a}=P_g^{p^a}-I=P_h^{p^a}-I.
$$

Thus $D_g$ is invertible on the complementary summand over $R$, since its reduction is invertible. For every $r\ge1$,

$$
 \boxed{\operatorname{row}_R(D_g^r)=
 \operatorname{row}_R(D_h)+\operatorname{row}_R(D_u^r).}
$$

Both sides contain the entire complementary summand and have the same image of $D_u^r$ on $R^XE$. This holds even when $p^2$ divides the original order.

For the stack, let $m_p$ be the number of joint orbits of the prime-to-$p$ parts $h_i$. Their ordinary edge differences generate the primitive lattice of rows summing to zero within each such orbit: a spanning tree expresses every such difference as an integral path sum. Quotienting maps each original basis vector to that of its orbit label; denote the map by $\pi:R^X\to R^{m_p}$. This removes $N-m_p$ unit Smith factors. Remaining relations are the projected rows $\pi(\operatorname{row}_R(D_{u_i}^{r_i}))$.

This is projection of row vectors, not necessarily a quotient permutation action: the $u_i$ need not preserve the good-orbit partition. Construct rows on $X$ and then project. If $p$ divides none of the permutation orders, $m_p=c$ and there is no $p$-primary torsion.

## 3. Prime-order depth reduction

For the weighted-forest theorem assume every $u_i$ has order $1$ or $p$, i.e. $v_p(\operatorname{ord}(g_i))\le1$. For a nontrivial $u$, put $T=P_u-I$. From $(I+T)^p=I$,

$$
 T^p=p\,U(T)T,\qquad
 U(T)=-\sum_{j=1}^{p-1}\frac{\binom pj}{p}T^{j-1}.
$$

Here $U(T)$ has integral coefficients and constant term $-1$. Modulo $p$, $T^p=0$, so $U(T)$ is invertible modulo $p$ and hence over $R$. For depth $r$ define

$$
 q=\left\lfloor\frac{r-1}{p-1}\right\rfloor,\qquad b=1+((r-1)\bmod(p-1)).
$$

Repeated substitution (all powers commute with $U(T)$) gives

$$
 T^r=p^q U(T)^qT^b,\qquad
 \operatorname{row}_R T^r=p^q\operatorname{row}_R T^b.
$$

For $1\le b\le p-1$,

$$
 p\operatorname{row}_R T=\operatorname{row}_R T^p
 \subseteq\operatorname{row}_R T^b\subseteq\operatorname{row}_R T.
$$

This includes $p=2$, where $b=1$.

Ignore trivial $u_i$. Set $A_i=\pi(\operatorname{row}_R D_{u_i})$, $B_i=\pi(\operatorname{row}_R D_{u_i}^{b_i})$. Then

$$
 F=\sum_i p^{q_i} A_i,\qquad L=\sum_i p^{q_i} B_i,\qquad
 \boxed{pF\subseteq L\subseteq F.}
$$

The inclusion persists under the orbit projection. The entire high-depth obstruction is contained in one residue layer of a weighted incidence lattice.

## 4. Weighted forest coordinates

Make a multigraph on the $m_p$ good-orbit labels: each original state $v$ and nontrivial $u_i$ gives an edge between the labels of $v,u_i^{-1}v$, of weight $q_i$. Omit loops. The graph's components are exactly the $H$-orbits after compression, since $h_i,u_i$ are powers of $g_i$ and together generate the original joint group.

The primitive augmentation lattice $A\subset R^{m_p}$ is the lattice of rows with zero sum on each of these $c$ components. Run Kruskal's greedy forest algorithm: accept edges in nondecreasing weight when they join distinct components. The forest $S$ has $m_p-c$ edges. Root each component, orient forest edges parent to child and write $a_e=e_{\rm child}-e_{\rm parent}$. These form a basis of $A$: the coefficient of $a_e$ in a row is the sum of its coordinates over the subtree below $e$. Add one basis vector per root to complete a basis of $R^{m_p}$.

Write $w_e$ for the weight of $e$. The $f_e=p^{w_e}a_e$ form a basis of $F$: they are independent generator edges; every rejected edge of weight $q$ has a path using previously selected edges of weight at most $q$. Its weighted incidence row is a sum of $f_e$ with integral coefficients $\pm p^{q-w_e}$. This proves generation without simultaneous diagonalization or commuting channels.

## 5. Local Smith exponent theorem

Using the $f_e$ basis identify $F/pF=\mathbb F_p^{S}$ and define $W=L/pF$. For $t\ge0$ let

$$
 m_t=\#\{e:w_e=t\},\quad
 \rho_t=\dim_{\mathbb F_p}\operatorname{pr}_{w_e\le t}W,\quad
 \rho_{-1}=0.
$$


**Theorem.** After the $N-m_p$ unit factors from Section 2, the nonzero local Smith factors have the following valuations contributed by the edges of each weight $t$:

$$
 \boxed{\begin{array}{c|c}
 \text{valuation}&\text{multiplicity}\\ \hline
 t&\rho_t-\rho_{t-1}\\
 t+1&m_t-(\rho_t-\rho_{t-1})
 \end{array}}
$$

There are an additional $c$ zero Smith entries (free directions, not zero valuations).

**Proof.** For integer $k\ge1$ let $\ell_k=\operatorname{length}_R(A/(L+p^kA))$. Since $L\subseteq F$, there is an exact sequence with quotient $A/(F+p^kA)$ and kernel $F/(L+(F\cap p^kA))$. The first term has length $\sum_e\min(k,w_e)$, as $F$ has basis $p^{w_e}a_e$. The second is a vector space over $\mathbb F_p$, since $pF\subseteq L$. The image of $F\cap p^kA$ in $F/pF$ is the span of coordinates with $w_e\ge k$, and the projected image of $L$ on the complementary coordinates has dimension $\rho_{k-1}$. Therefore

$$
 \ell_k=\sum_e\min(k,w_e)+\#\{e:w_e<k\}-\rho_{k-1}.
$$

A factor of valuation $v$ contributes length $\min(k,v)$. The asserted list produces exactly these lengths: increasing $t$ to $t+1$ increases length by one precisely when $k>t$. Differences $\ell_k-\ell_{k-1}$ count valuations at least $k$, uniquely determining the list when its length $m_p-c$ is specified. The multiplicities are nonnegative since adding $m_t$ coordinates can increase projection rank by at most $m_t$. This proves the theorem.

### Bounded residue algorithm

Construct projected rows of $D_{u_i}^{b_i}$, with $b_i\le p-1$, never at the original high depth. For such an unscaled row $z$, its scaled row $p^{q_i}z$ has coordinate relative to $f_e$ equal to $p^{q_i-w_e}$ times the subtree sum of $z$. The unscaled sum vanishes if $w_e>q_i$: $z$ is an integral combination of its channel's ordinary edges, whose paths use only forest weights at most $q_i$. If $w_e<q_i$, the coordinate vanishes modulo $p$. When $w_e=q_i$, it is the subtree sum modulo $p$. Thus the residue rows require only bounded-depth modular arithmetic and comparison of integer weights. Rank the coordinate projections in weight order; total residue rank alone is insufficient when depths differ.

## 6. Integral and modular reconstruction

If every $g_i$ has squarefree order, apply the theorem at each prime dividing any order. Sort each list of $N-c$ valuations nondecreasingly and multiply the corresponding prime powers across lists. The result is the complete integral Smith list (no torsion occurs at other primes). The local theorem applies individually at any prime satisfying its order condition even when the orders are not globally squarefree.

For modulus $p^k$ with nonzero Smith valuations $v_j$, a consistent measurement has exactly

$$
 p^{kc+\sum_{j=1}^{N-c}\min(k,v_j)}
$$

compatible states. The minimum number of additional linear scalar anchors over $\mathbb Z/p^k\mathbb Z$ is $c+\#\{j:v_j>0\}$. Necessity follows by restricting inputs to multiples of $p^{k-1}$: the measurement kernel there includes a vector space of this dimension, and each anchor removes at most one dimension. For sufficiency select pivot columns of $M\bmod p$ and append coordinate measurements on every nonpivot column. The augmented measurement has full column rank modulo $p$; a full-rank minor is a unit modulo $p^k$, giving unique recovery. Choices of singleton anchors may differ across primes. Over the integers, one anchor per joint orbit eliminates the kernel.

## 7. Native icosahedral specialization

The rotation quotient of the binary icosahedral group is $A_5$. Its elements have orders $1,2,3,5$, so the theorem applies to every family of channels in any permutation representation. In M007 the comparisons from one order-five conjugacy class and the order-three class produce precisely 20 effective order-three elements and 12 order-five elements in a single class. The audit regenerates the census, with multiplicities six and ten respectively, by permutation products.

Consider signed directions $A_5/C_2$ (30 states), axes $A_5/V_4$ (15 states), and regular rotations $A_5/\{1\}$ (60 states), where $C_2$ is generated by an involution and $V_4$ is a Klein four stabilizer. Every mixed order-three/order-five pair generates $A_5$. Otherwise a proper subgroup containing both has order 15 or 30 by Lagrange. Order 30 contradicts simplicity of $A_5$; in order 15 both Sylow groups are normal, hence their product is cyclic of order 15, impossible in $A_5$. Thus $c=1$.

At $p=3$ the order-five channel acts freely, giving $m_3=N/5$; at $p=5$ the order-three channel acts freely, giving $m_5=N/3$, since none of the stabilizers contains elements of orders three or five. Only one nontrivial $p$-part remains. Its forest has $m_p-1$ edges of a common weight $q$, so the number $d_{p,b}$ of exponent-$q+1$ factors is the residue rank deficiency; all others have exponent $q$.

| Action | $d_{3,1}$ | $d_{3,2}$ | $d_{5,1}$ | $d_{5,2}$ | $d_{5,3}$ | $d_{5,4}$ |
|---|---:|---:|---:|---:|---:|---:|
| Signed directions, 30 | 0 | 0 | 0 | 0 | 1 | 3 |
| Axes, 15 | 0 | 0 | 0 | 0 | 0 | 1 |
| Regular, 60 | 0 | 0 | 0 | 0 | 3 | 7 |

The table is an exact finite rank calculation (see audit), not extrapolated from high-depth examples. Pair independence follows algebraically as well. Coprime powers of a cyclic generator give the same difference row module at every positive depth, by telescoping each difference as a polynomial multiple of the other and taking powers. There are ten order-three subgroups and six order-five subgroups in $A_5$. Their normalizers have orders 6 and 10 and contain respectively three and five involutions. All fifteen involutions are conjugate, so each belongs to two normalizers of each kind. Thus there are 60 shared involution incidences across 60 pairs; intersections have order dividing 2, hence every pair shares exactly one involution. In $S_5$ the normalizers have orders 12 and 20, isomorphic to $S_3\times S_2$ and $C_5\rtimes C_4$ (the affine normalizer of a five-cycle). Their intersection cannot have order four: any order-four subgroup of the latter is cyclic by Sylow conjugacy, whereas the former has no element of order four. It has order two, so simultaneous conjugation by $S_5$ has an orbit of size $120/2=60$, all pairs. Such conjugations preserve the conjugacy types of the three stabilizers and induce isomorphisms of the permutation actions.

**Reading the table.** For depth $r_p$ on the order-$p$ channel use $q_p=\lfloor(r_p-1)/(p-1)\rfloor,\ b_p=1+((r_p-1)\bmod(p-1))$. There are $N-m_p$ zero valuations, $m_p-1-d_{p,b_p}$ valuations $q_p$, and $d_{p,b_p}$ valuations $q_p+1$, and one free direction. Combine the sorted lists as in Section 6.

For example at $(r_3,r_5)=(7,10)$ the complete Smith multisets are:

| Action | unit factors | factor 25 | factor 675 | zero entries |
|---|---:|---:|---:|---:|
| 15 | 10 | 2 | 2 | 1 |
| 30 | 20 | 4 | 5 | 1 |
| 60 | 40 | 8 | 11 | 1 |

A genuine residue correction occurs at other depths. Signed directions at $(7,8)$ have $q_3=3,\ b_3=1,\ q_5=1,\ b_5=4$. Five nonunit 3-primary factors equal $3^3$; the nonunit 5-primary factors are six 5's and three $5^2$'s. The integral list consists of twenty units, four 5's, two 135's, three 675's, and one zero.

## 8. Verification and reproducibility

The [audit](verification/m040_audit.py) implements bounded-residue forest prediction and separately performs exact modular Smith elimination on the original higher-depth stack. Optional SymPy checks use independent integer Smith normal form. The [recorded output](verification/m040_audit_results.json) reports:

| Check family | Count |
|---|---:|
| Exhaustive mixed effective pair residual ranks | 4,320 |
| Higher-depth native pair prime components (all unordered pairs including repetitions; deterministic varying depths) | 2,304 |
| Native multichannel prime components | 540 |
| General squarefree permutation prime components | 720 |
| Independent integer Smith comparisons | 99 |
| Total counted checks | 7,983 |

All assertions passed. General permutation examples include composite squarefree orders 6, 10, 14, 15 and 21, exercising the prime-local decomposition. Direct modular comparison uses modulus $p^K$, with $K$ above the predicted largest finite valuation, and checks the multiplicity list including free entries. Arbitrary-depth validity follows from Sections 2–6, not extrapolation from finite checks.

Run from the repository root:

    python Specialist_Mathematics/verification/m040_audit.py
    python Specialist_Mathematics/verification/m040_audit.py --sympy

The first mode needs only Python's standard library; the second requires SymPy. The recorded JSON comes from the second mode.

## 9. Scope, antecedents and next obstruction

The weighted forest theorem is proved at primes where permutation orders have valuation at most one. The compression theorem itself allows arbitrary prime powers, but the one-residue correction argument does not yet classify higher prime-power parts (particularly order four in the binary rather than rotation quotient). Nor does it classify raw unregistered powers of commutator operators or arbitrary products of distinct noncommuting higher differences. No claim about physics, runtime speedups or literature-wide priority is made.

Relative to M007 the contribution is depth-dependent integral recovery, not another first-order incidence theorem. Relative to M039 it removes the shared cyclic-stride hypothesis for stacked individually iterated channels subject to the local order hypothesis. Classical background: [Kruskal's algorithm](https://www.math.ualberta.ca/~isaac/math222/f05/kruskal.pdf) and [Smith normal form](https://www.matem.unam.mx/~omar/mathX27/smith-form.html). The arguments above are self-contained apart from standard group, module and Smith facts used explicitly.
