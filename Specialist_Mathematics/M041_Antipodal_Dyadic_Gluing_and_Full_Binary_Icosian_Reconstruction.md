# Antipodal dyadic gluing and full binary icosian comparative reconstruction

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M041 · 18 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M040](M040_Weighted_Forest_Higher_Noncommutative_Comparatives.md) classifies stacked registered higher comparisons for arbitrary finite permutation actions at primes for which every channel order has valuation at most one. The binary icosahedral group has order-four elements, preventing direct application at the dyadic prime. Here we resolve this obstruction using its common antipodal involution. The two antipodal sectors have different exact depth ladders: linear depth on the even sector and half-depth on the odd sector. Their integral coordinates are linked by a single parity condition, not a direct integral splitting. A weighted signed contraction gives diagonal coordinates for the separate row lattices; two binary rank corrections recover the genuine joined row lattice and its placement in the original integral ambient space. The resultant formula computes every dyadic Smith exponent at arbitrary, independently specified depths without forming large difference powers. Together with M040 at odd primes, this completes integral Smith classification and modular recovery for stacks of individually iterated registered comparative channels in every finite permutation representation of the binary icosahedral group.

## 1. Problem and scope

Let $P_g f(v)=f(g^{-1}v)$ be the push-forward permutation matrix on a finite set $X$ of $N$ states; let $D_g=P_g-I$. As in [M007](M007_Joint_Noncommutative_Comparative_Strings.md), registration of an ordered commutator $D_xD_y-D_yD_x$ by $P_{yx}^{-1}$ gives $D_{x^{-1}y^{-1}xy}$. We study the vertical stack $M=(D_{g_i}^{r_i})_i$ with independent depths $r_i\ge1$. The effective permutations need not commute. This article does not concern powers of the raw, unregistered commutator or arbitrary mixed products of different operators.

Over characteristic zero each $P_{g_i}$ is semisimple, so the kernel of every $D_{g_i}^{r_i}$ is that of $D_{g_i}$. The joint invariant functions are constants on the joint orbits. Consequently the rational rank is $N-c$, where $c$ is the number of orbits of the generated subgroup; the integral Smith list has $N-c$ nonzero factors and $c$ zero entries.

Single periodic prime-power actions are covered by [M038](M038_Complete_Prime_Power_Comparative_Obstruction_Classification.md). The new problem is the coupled, potentially noncommuting stack on the full binary group. We first prove a dyadic theorem for a broader class of actions.

**Hypotheses.** Work over $R=\mathbb Z_2$. There is a common fixed-point-free permutation involution $J$ commuting with all channels. Each channel's dyadic power part is either the identity, $J$, or a permutation $u$ with $u^2=J$. Odd-order power parts are unrestricted, provided they commute with $J$.

## 2. Reduction of composite orders at 2

Write $g=uh$ with commuting power factors, $u$ of order a power of two and $h$ of odd order $m$. Section 2 of M040 proves
$$
 \operatorname{row}_R D_g^r=
 \operatorname{row}_R D_h+\operatorname{row}_R D_u^r.
$$

For completeness, averaging the powers of $P_h$ gives an idempotent $E=m^{-1}\sum_{j=0}^{m-1}P_h^j$. On its invariant summand $P_g=P_u$. On the complementary summand $P_h^{\operatorname{ord}u}-I$ is invertible modulo 2, since the exponent is coprime to $m$ and the only fixed vector in that summand is zero. The identity $D_g^{\operatorname{ord}u}\equiv P_h^{\operatorname{ord}u}-I\bmod 2$ makes $D_g$ invertible there. Both sides of the row-module identity therefore contain the entire complementary summand and have the same invariant-summand image. This proves equality for every positive depth.

Use the reduced stack consisting of odd channels $D_h$ at depth one and dyadic channels $D_u^r$. Trivial parts can be dropped. We retain the original state coordinate system throughout.

## 3. Antipodal coordinates and exact depth ladders

Pair the states as $(v_j,Jv_j)$, $j=1,\ldots,m_0$, with $N=2m_0$. For a row $(a,b)$ in the original pair coordinates define the integral map
$$
 S(a,b)=(a+b,a-b)\in E'=R^{m_0}\oplus R^{m_0}.
$$

Its image is precisely the lattice
$$
 H=\{(x,y)\in E':x\equiv y\bmod2\},\qquad
 [E':H]=2^{m_0}.
$$

The inverse on $H$ is $((x+y)/2,(x-y)/2)$. Thus $S$ is an isomorphism of the original ambient module onto $H$, not onto $E'$. Over $R$, treating the sectors as independent without correcting their shared parity loses integral information.

Every permutation commuting with $J$ acts on the first sector by an ordinary permutation $P_+$, and on the second by a signed permutation $P_-$. This follows by tracking the destination pair and whether a representative maps to the chosen representative or its antipode. In these coordinates $J$ acts as $(I,-I)$. Use $T_\pm=P_\pm-I$.

For a dyadic part $u$ with $u^2=J$ we have $P_+^2=I$ and $P_-^2=-I$. Consequently
$$
 T_+^2=-2T_+,\qquad T_-^2=-2P_-.
$$

For any positive depth $r$, write $a=\lfloor r/2\rfloor$, $b=r\bmod2$. Iteration gives the two **exact** depth ladders
$$
 \boxed{T_+^r=(-2)^{r-1}T_+,\qquad
 T_-^r=(-2)^a P_-^a T_-^b.}
$$

For $u=J$, the even sector is zero and the odd sector is $(-2)^r I$. For odd first-order channels, the sectors simply have differences $T_\pm$. The signed permutation $P_-$ has period dividing four in the order-four case, so the residual $P_-^a T_-^b$ uses only the exponent $a\bmod4$ and depth $b\in\{0,1\}$.

The signed sector matrices here are for row action (equivalently use the inverse state permutation to locate an image of a row basis vector). All formulas hold regardless of that labeling choice, provided both sectors use the same original action.

## 4. Two separate row lattices and their coupling

Let $L'=S(\operatorname{row}_R M)\subset H$. From the reduced channels form $F_+$ and $F_-$, the sums of the separate sector row images, and let $F=F_+\oplus F_-\subset E'$. In particular, for each order-four channel the separate lattices are generated by
$$
 2^{r-1}\operatorname{row}_R T_+, \qquad
 2^{\lfloor r/2\rfloor}\operatorname{row}_R T_-^{r\bmod2}.
$$

The unit signed permutation in the second formula can be omitted for the separate row lattice, but must be retained for the joint residue packet. The $J$ channel contributes $2^r R^{m_0}$ to the odd lattice and nothing to the even lattice. Odd channels contribute ordinary signed or unsigned incidence rows at weight zero.

**Coupling lemma.**
$$
 \boxed{2F\subseteq L'\subseteq F,\qquad L'\subseteq H.}
$$

The inclusion $L'\subseteq F$ is direct from projection. For any sector row $x$ of a channel, there is a preimage in that sector, and the pair consisting of twice this preimage and zero in the other sector belongs to $H$. Dispatch it through the corresponding reduced channel to obtain $(2x,0)$ or $(0,2x)$ in $L'$. Summing over channels proves $2F\subseteq L'$. The last inclusion follows from $L'=S(\operatorname{row}_R M)$.

The separate lattices are therefore a useful intermediate module, but are not in general the joined comparative lattice. The first correction is the binary subspace $W=L'/2F$ in $F/2F$; the second is the ambient parity constraint of Section 3.

## 5. Weighted signed contraction theorem

Each sector generator can be expressed as $2^w z$, where $z$ is either a signed incidence row $\pm e_i\pm e_j$ for distinct coordinates, or a signed singleton $\pm e_i$. A repeated endpoint with equal signs is $2e_i$ and is treated as a singleton with weight increased by one; opposite signs give zero. These descriptions follow from Section 3: even and odd first differences are signed edges; the residual $P_-^aT_-^b$ is signed edges for $b=1$ and singletons for $b=0$.

**Claim.** For any finite weighted signed-edge and singleton family, an integral unimodular basis $a_1,\ldots,a_N$ of the ambient module can be constructed in which the generated $R$-module is
$$
 F=\bigoplus_{j=1}^{d} R\,2^{w_j}a_j,\qquad
 0\le w_1\le\cdots\le w_d.
$$

**Proof by contraction.** Choose a remaining nonzero normalized generator of minimum weight $w$. Its primitive support is either a singleton or two signed coordinates; one coefficient equals $\pm1$. Use its primitive row as a basis element $a$, eliminate one of its support coordinates, and keep the remaining coordinate basis vectors. This is a unimodular basis change. The coefficient of $a$ in another scaled generator of weight $q\ge w$ is divisible by $2^q$ and hence by $2^w$. Subtract an integral multiple of the selected scaled row to make that coefficient zero. The remaining primitive row is obtained by signed identification of one coordinate with the other, or by deleting a coordinate for a singleton. It is again a signed edge, a singleton, zero, or $\pm 2e_i$. Normalize the latter by increasing its weight by one. All remaining weights stay at least $w$. Repeat, completing with unused coordinate basis elements when the generators are exhausted. The elementary changes prove the direct-sum expression and nondecreasing weights. This procedure is the signed analogue of a weighted forest, with unequal-sign cycles and singleton pins supplying additional directions rather than being discarded.

Apply it to the separate sector families (the order of their interleaving is immaterial), obtaining $d=N-c$ finite basis directions and $c$ free directions. Rank agrees because $2F\subseteq L'\subseteq F$ and $S$ is invertible over $\mathbb Q_2$. No large power of 2 is needed to perform the contraction: only integer weights, endpoints, and signs are manipulated.

## 6. Residue packets for the genuine lattice

Write $f_j=2^{w_j}a_j$ for the diagonal basis of $F$. The space $F/2F$ has basis given by their reductions; write $W$ in these coordinates. To construct $W$, use one row packet per original antipodal pair for each reduced channel.

A representative's original unit row transforms by $S$ to $(e_i,e_i)$, with the antipode giving $(e_i,-e_i)$. The resulting two split rows differ by twice an element of $F$, so one suffices modulo $2F$. Construct each packet from the two sector rows derived in Section 3, using the same representative for both; retaining $P_-^a$ in the order-four packet is essential. Overall signs of the scale factors can be discarded modulo $2F$, since changing the sign of either sector row changes the packet by twice an element of $F$.

For a bounded primitive row $z$ scaled by $2^q$, its coordinates in the basis $a_j$ are found by the same signed eliminations of Section 5. If $z=\sum_j t_j a_j$, the coordinate relative to $f_j$ is $2^{q-w_j}t_j$. It is integral since $2^qz\in F$. Its reduction modulo 2 uses only the sign, valuation and divisibility of the small coefficient $t_j$ and the comparison of $q,w_j$. No large integer $2^q$ is formed. The coupled residues of both sector rows of each packet span $W$ exactly by the coupling lemma.

## 7. Exact dyadic length and Smith theorem

For every $j=1,\ldots,d$ denote the parity label of $a_j$ by
$$
 h_j=Q(a_j)\in\mathbb F_2^{m_0},\qquad
 Q(x,y)=(x-y)\bmod2.
$$

For integer $k\ge0$ put $I_{<k}=\{j:w_j<k\}$ and $I_{=k}=\{j:w_j=k\}$. Define the first rank and the permitted residue subspace
$$
 \rho(k)=\dim\operatorname{pr}_{I_{<k}}W,\qquad
 W_k=\{v\in W:v_j=0\ \forall j\in I_{<k}\}.
$$

Define the second rank
$$
 \gamma(k)=\dim_{\mathbb F_2}\left(
 \operatorname{span}\{h_j:j\in I_{<k}\}+
 \left\{\sum_{j\in I_{=k}}v_j h_j:v\in W_k\right\}
 \right).
$$

**Theorem (antipodal dyadic gluing).** The exact length of the original row cokernel after reduction modulo $2^k$ is
$$
 \boxed{\ell(k)=kc+\sum_{j=1}^d\min(k,w_j)
 +|I_{<k}|-\rho(k)-\gamma(k).}
$$

Here $\ell(0)=0$. If $v$ ranges over the $d$ finite Smith valuations (including zeros), then
$$
 \ell(k)=kc+\sum_v \min(k,v).
$$

Hence the multiplicity of each positive valuation $t$ is
$$
 2\ell(t)-\ell(t-1)-\ell(t+1).
$$

The remaining finite valuations are zero and there are $c$ free Smith entries. Positive valuations can occur only in the set
$$
 \boxed{\{w_j-1,w_j,w_j+1:1\le j\le d\}\cap\mathbb Z_{>0}.}
$$

**Proof.** First work in $E'$. The quotient by $F+2^kE'$ has length $kc+\sum_j\min(k,w_j)$. The additional quotient $F/(L'+(F\cap2^kE'))$ is a vector space over $\mathbb F_2$, since $2F\subseteq L'$. The image of $F\cap2^kE'$ in $F/2F$ is the coordinate span of weights at least $k$. Projecting $W$ onto the complementary coordinates gives rank $\rho(k)$. Thus
$$
 \ell_{E'}(k)=\operatorname{length}(E'/(L'+2^kE'))
 =kc+\sum_j\min(k,w_j)+|I_{<k}|-\rho(k).
$$

Now $H=\ker Q$. The surjection $E'/(L'+2^kH)\to E'/(L'+2^kE')$ has kernel isomorphic to
$$
 2^kE'/((L'\cap2^kE')+2^kH).
$$

After dividing by $2^k$, its length is $m_0$ minus the rank of the image of $2^{-k}(L'\cap2^kE')$ under $Q$. Subtracting $\operatorname{length}(E'/H)=m_0$ gives
$$
 \operatorname{length}(H/(L'+2^kH))
 =\ell_{E'}(k)-\dim Q(2^{-k}(L'\cap2^kE')).
$$

For an element of $L'\cap2^kE'$, its coefficient of $f_j$ must be divisible by $2^{k-w_j}$ when $w_j<k$. Thus its residue in $W$ has zero low-weight coordinates and belongs to $W_k$. Conversely any residue in $W_k$ lifts to a row of $L'\cap2^kE'$: adjust the even coefficients on low-weight coordinates by elements of $2F$. After division by $2^k$, the low-weight coordinates can be freely specified modulo 2 by adding suitable elements of $2F$; coordinates of weight exactly $k$ give the indicated projection of $W_k$; higher weights vanish modulo 2. The image under $Q$ is therefore precisely the space defining $\gamma(k)$. The formula for $\ell(k)$ follows, since $S$ identifies the original row quotient with the one in $H$. It also holds for $k=0$: $L'\subset H$ forces the parity correction to be zero there.

The second difference of $\min(k,v)$ is supported at $k=v$ with the stated multiplicity, while the free linear term contributes zero. In the length formula the minimum and low-weight rank terms change only when thresholds cross weights. Between weights, the equality layer is empty and $\gamma(k)$ is the rank of a constant low-weight span. Therefore at a positive integer $t$ not within distance one of any weight, all non-affine terms are constant at $t-1,t,t+1$, and the minimum terms are affine there. The second difference vanishes. This proves the support bound. In particular the calculation needs at most $3d$ candidate positive valuations, rather than iterating up to the largest prescribed depth.

## 8. Completion for the binary icosahedral group

The 120-element binary icosahedral group $2I$, equivalently $SL(2,5)$, has element order census
| Order | 1 | 2 | 3 | 4 | 5 | 6 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Elements | 1 | 1 | 20 | 30 | 24 | 20 | 24 |

The only involution is central $-1$. Each order-four element squares to it. The order-six and order-ten elements have dyadic part $-1$. Thus every permutation action in which the antipodal center acts freely satisfies the hypotheses. For a general finite permutation action, partition the state set into the fixed points of the central involution and their complement. Both are invariant under every channel. On the fixed set the action factors through $A_5$ and M040 covers the dyadic prime; on the complement apply M041. Merge the primary exponent multisets with free directions. At primes 3 and 5 every group order has prime valuation at most one, so apply M040 directly. At other primes no torsion occurs by M040's prime-to-order compression. Sort the nonzero-factor valuation lists at 2, 3 and 5 and multiply aligned prime powers, appending the free zero entries. This proves a complete integral Smith algorithm for any stack of positive-depth registered comparisons in any finite permutation representation of $2I$.

For a consistent measurement modulo $2^k$, the number of compatible states is $2^{\ell(k)}$: in a Smith basis each finite valuation contributes $2^{\min(k,v)}$ choices and each free direction contributes $2^k$. As in M040, the minimum number of extra linear scalar anchors is $c+\#\{v>0\}$; appending unit coordinate readouts on nonpivot columns of the original stack modulo 2 attains that number. The same assertion holds locally at the odd primes.

## 9. Native examples and exact checks

On the regular 120-state action, choose the following three elements of $SL(2,5)$, written as row-major matrices modulo 5:
$$
 x=\begin{pmatrix}0&1\\4&0\end{pmatrix},\quad
 y=\begin{pmatrix}0&2\\2&0\end{pmatrix},\quad
 z=\begin{pmatrix}0&1\\4&1\end{pmatrix}.
$$

Their orders are 4, 4, 6 and $x,y$ do not commute. The joint orbit is all 120 states. The following lists are dyadic valuations, not the full integral factors (the odd primes are treated separately).

| Depths $(r_x,r_y,r_z)$ | Finite valuation histogram (valuation : multiplicity) | Free entries |
|---|---|---:|
| $(7,12,5)$ | $0:80,\ 2:19,\ 3:1,\ 7:19$ | 1 |
| $(1000000001,1000000002,1000000003)$ | $0:80,\ 499999999:19,\ 500000000:1,\ 1000000001:19$ | 1 |

The first row is checked against direct higher-power dyadic Smith elimination. The second is a theorem-based exact prediction using only bounded residue packets and integer depth weights, not a direct construction of billionth powers. It needs just 8 candidate positive valuations in the supplied implementation (24 length evaluations, including repeated evaluations). The rank remains 119 and the number of dyadic scalar anchors is 40, even at the very large depth assignment.

For contrast, a single order-four channel on the regular action has 30 disjoint 4-cycles. At even depth $r=2a$ with $a\ge1$, its dyadic finite valuations are $a-1$ with multiplicity 60 and $2a$ with multiplicity 30. At odd depth $r=2a+1$ with $a\ge1$, they are $a-1,a,2a+1$ with multiplicity 30 each; depth one gives 90 unit factors. Each case has 30 free directions. These small-depth checks are consistent with the single-channel prime-power classification M038; the new contribution lies in the *joint* gluing theorem, not the already known single-cycle result.

## 10. Reproduction and audit

The [verification](verification/m041_audit.py) reuses the exact permutation and Smith routines from the published M040 audit. It implements signed contraction, construction of both rank corrections, and direct modular Smith elimination of the original higher power stack. It enumerates $SL(2,5)$ exactly, verifying the census and common square of the order-four elements. Separately, it constructs the golden-coordinate 600-cell quaternion vertices as numerator pairs in $\mathbb Z[\phi]$ divided by 2, with $\phi^2=\phi+1$. The 8 coordinate axes, 16 signed half-coordinate vertices and 96 even permutations of the remaining signed golden coordinates are multiplied with Hamilton's quaternion product; exact lookup verifies closure, the element-order census and the antipodal involution. This supplies a second labeling of the regular carrier and independent native-coordinate audit cases.

The [recorded audit output](verification/m041_audit_results.json) contains the exact check counts and example histograms:

| Check family | Count |
|---|---:|
| All native order-four elements, single-channel depths 1–12 | 360 |
| All unordered pairs of distinct order-four cyclic subgroups (varying depths) | 105 |
| Mixed native stacks (including even composite orders) | 75 |
| General antipodally paired signed-action stacks | 180 |
| Native coset dyadic stacks | 16 |
| Independently computed integer Smith checks, smaller signed actions | 90 |
| Independently computed full integral Smith comparisons, native coset actions (M040 + M041) | 16 |
| Golden-quaternion 120-state mixed stacks | 30 |
| Direct check of the exhibited 120-state example | 1 |
| **Total counted checks** | **873** |

All assertions passed. The finite audit validates the implementation; arbitrary-depth and arbitrary-family validity follows from the proof. The billion-depth result is not counted as a direct Smith comparison. The code computes valuations compactly and does not materialize their potentially billion-bit prime powers.

Run from the repository root:

    python Specialist_Mathematics/verification/m041_audit.py
    python Specialist_Mathematics/verification/m041_audit.py --sympy

The first mode uses the standard library, alongside the already published M040 verifier. SymPy supplies the optional independent integer Smith calculations; the recorded output is from that mode.

## 11. Relationship to earlier results and limitations

This resolves the order-four obstruction explicitly left open in M040. It retains the native antipodal phase and its integral parity rather than silently dividing by two. The two rank corrections are essential: the joined residue $W$ captures correlation of sector rows, and $\gamma(k)$ restores the correct ambient lattice. The formulation is for stacks of registered individually iterated finite permutation differences; it does not yet cover arbitrary alternating products of distinct higher comparisons, actions with noncentral or inequivalent dyadic squares, or general actions of groups with higher prime-power orders. It makes no claim of physics, complexity-class separation or literature-wide priority.

Standard background: [binary icosahedral group / SL(2,5) data](https://people.maths.bris.ac.uk/~matyd/GroupNames/97/SL%282%2C5%29.html), [finite subgroups of SL(2,C)](https://www.math.clemson.edu/~macaule/classes/s25_math4120/slides/math4120_slides_chapter02_h.pdf), and [integer Smith form](https://www.matem.unam.mx/~omar/mathX27/smith-form.html). The weighted signed contraction and parity-correction proofs are given above directly.
