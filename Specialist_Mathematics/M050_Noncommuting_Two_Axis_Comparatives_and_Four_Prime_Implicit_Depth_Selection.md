# Noncommuting two-axis comparatives and four-prime implicit depth selection

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M050 · 19 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M049](M049_Phase_Locked_Counter_Comparatives_and_Fixed_Endpoint_Selection.md) internalized the orientation switch needed by a single-axis prime-selection word. Here we use two genuinely distinct, noncommuting order-ten comparators with two positive integer depths and fixed outer comparators. The fixed word realizes all sixteen activation modes and every uniform nonnegative valuation quadruple at **11, 13, 19 and 29**, keeping the fifteen other primes between 7 and 79 clear. The local mathematical mechanism is a two-variable equivariant Schur lifting theorem: at every active prime, one coordinate serves as an implicit pivot, while the other can have arbitrary higher digits. The zero-obstruction set is a p-adic graph, and the common valuation is one plus the p-adic distance in the pivot direction to that graph. If both clock derivatives are nonzero, the graph's coordinate function is a bijective isometry. This occurs at all four targets in the jointly active phase. Finite first-digit tests preserve the guards, and independent CRT on both depth coordinates combines the four local schedules. The same forty cycle roots and six input-coordinate anchors suffice for exact recovery from the fixed output orientation. All statements concern the native integer word and its local Smith invariants; no claim about physical execution speed or memory capacity is made.

## 1. Fixed two-axis carrier word

Work in the regular 120-state action of $G=2I\cong SL(2,5)$ with the lexicographically sorted determinant-one matrices of M042–M049. Write $P_g$ for the left-regular permutation and $D_g=P_g-I$. Fix
$$
 \begin{aligned}
 a&=\begin{pmatrix}3&1\\2&1\end{pmatrix},&
 b&=\begin{pmatrix}4&0\\2&4\end{pmatrix},\\
 d&=\begin{pmatrix}2&2\\3&1\end{pmatrix},&
 c&=\begin{pmatrix}0&2\\2&4\end{pmatrix}.
 \end{aligned}
$$
All entries are modulo five. Their sorted zero-based labels are $(77,97,58,9)$; their exact golden quaternion labels are $(20,89,98,12)$. Their orders are $(3,10,10,3)$, and both middle generators have the fifth power equal to the central antipode $z$. Their products $bd$ and $db$ have different sorted labels 86 and 64. Also $d\notin\langle b\rangle$. Therefore
$$
 [D_b,D_d]=P_{bd}-P_{db}\ne0 .
$$

Consider the fixed word
$$
 \boxed{M(r,s)=D_cD_d^sD_b^rD_a,\qquad r,s\ge1 .}
$$
There is no switch of a generator, no inverse-axis reduction of the M049 kind, and no assumption that the variable middle factors commute. The order of factors above is fixed.

The quotient by the forty input cycle constants of $a$ and the output restriction to the forty $c$-cycle sum-zero blocks give an integral $80\times80$ transfer $T(r,s)$. The quotient uses the fixed root-zero input representatives and the eighty nonroot output coordinates. These operations are integral equivalences as proved in M045. Whenever $T$ has rational rank 80, the original word has its eighty finite Smith factors and forty free entries. The right regular permutations commute with all four comparatives and induce symmetries on the quotient and output image.

## 2. A two-coordinate equivariant lifting theorem

Fix an odd target prime $p>5$. The ordinary augmentation period $d_p$ of either middle order-ten comparator is as in M045, independent of its orientation. Choose a positive stride $L$ divisible by $d_p$ and a positive base $(r_0,s_0)$. Write
$$
 (r,s)=(r_0+Lx,s_0+Ly),\qquad x,y\in\mathbb Z_{\ge0}.
$$
The reduction of the transfer mod $p$ is now independent of $x,y$. If the base has defect $h>0$, choose a unit pivot block $A$ of size $80-h$ and set
$$
 T=\begin{pmatrix}A&B\\ C&D\end{pmatrix},
 \qquad S=D-CA^{-1}B .
$$
In the reordered pivot coordinates the residual kernel and cokernel maps mod $p$ have forms
$$
 K=\binom{-\bar A^{-1}\bar B}{I_h},\qquad
 Q=\begin{pmatrix}-\bar C\bar A^{-1}&I_h\end{pmatrix}.
$$
For each fixed right symmetry let $H_{\rm in},H_{\rm out}$ denote its corresponding induced maps on the residual spaces.

Define the two normalized Schur derivatives at the base:
$$
 J_x=\frac{S(r_0+L,s_0)-S(r_0,s_0)}p\bmod p,\qquad
 J_y=\frac{S(r_0,s_0+L)-S(r_0,s_0)}p\bmod p .
$$
Assume:
1. The space $\mathcal H$ of matrices satisfying $UH_{\rm in}=H_{\rm out}U$ for the chosen right symmetries is one-dimensional.
2. At least one of $J_x,J_y$ is invertible.
3. The transfer has rational rank 80 throughout the positive-integer base phase.

The third assumption can be replaced by the statement of the lifting theorem for truncated data, even without rational rank; in our constructive phases it holds by a fixed guard prime.

### 2.1 Two-variable derivative at every precision

On the augmentation of either middle ten-cycle, its $L$-th comparative power is $I+pH$ for an integral endomorphism $H$. On the entire cycle module one uses the augmentation projector in place of the identity. Existing positive comparative powers already kill the constant sector. The binomial expansion gives
$$
 (I+pH)^{p^{k-1}u}\equiv I+p^kuH\pmod {p^{k+1}}
$$
for every $k\ge1$ and nonnegative digit $u$. Apply this result separately to the two middle factors. In their fixed product the two first-order contributions add; the mixed term is divisible by $p^{2k}$ and therefore vanishes modulo $p^{k+1}$. No interchange of the two noncommuting factors is needed.

The resulting transfer increments have fixed first-order coefficients modulo $p$ throughout the phase, since both variable factors have fixed reductions on their augmentations. Expanding the inverse unit pivot and the Schur complement to first order yields
$$
 \boxed{S(r+Lp^{k-1}u,s+Lp^{k-1}v)
 \equiv S(r,s)+p^k(uJ_x+vJ_y)\pmod {p^{k+1}}.}
$$
Here the base-defined $J_x,J_y$ are valid at every phase depth.

By exact block elimination, as in M045, whenever $S$ is divisible by $p^k$ the normalized obstruction $S/p^k\bmod p$ lies in $\mathcal H$. Both derivatives also lie in $\mathcal H$ because the symmetry commutes with both middle actions. Let $J$ be an invertible one of these derivatives. Then
$$
 \beta=S/p^k\bmod p=B_kJ,\qquad
 J_x=U J,\quad J_y=V J
$$
for scalars $B_k,U,V$ in $\mathbb F_p$, with at least one of $U,V$ nonzero.

### 2.2 Implicit p-adic graph and exact stopping law

Suppose for definiteness that $U\ne0$, so the $x$ coordinate is the pivot. At a phase where $p^k\mid S$, for any free digit $v$ there is exactly one pivot digit
$$
 u=-U^{-1}(B_k+Vv)\pmod p
$$
that cancels the entire obstruction at the next precision. Every other pivot digit makes the normalized residual block invertible and stops **all** nonunit valuations exactly at $k$. Analogously if $V\ne0$ is chosen as the pivot.

Starting with the defect at precision one, the unique conditional lift yields compatible pivot digits for every prescribed free-coordinate digit sequence. The matrices and Schur complement are continuous in the depth parameters under the $p$-adic period law; equivalently one can define them directly by compatible finite residue classes. There exists a unique $1$-Lipschitz function
$$
 \theta_p:\mathbb Z_p\longrightarrow\mathbb Z_p
$$
such that, when $x$ is the pivot,
$$
 S(r_0+Lx,s_0+Ly)\equiv0\pmod {p^k}
 \quad\Longleftrightarrow\quad
 x\equiv\theta_p(y)\pmod {p^{k-1}}.
$$
The common residual valuation is therefore
$$
 \boxed{1+v_p(x-\theta_p(y)).}
$$
The same law with $x,y$ exchanged holds for a $y$ pivot. For the integer phase, the valuation is finite by rational rank 80: an infinite valuation would make the Schur block exactly zero.

If both $U$ and $V$ are nonzero, the graph coordinate function is a bijective isometry: for two distinct free-coordinate arguments that first differ at digit $j$, the pivot digits agree below $j$ and differ at $j$ by the nonzero scalar $-U^{-1}V$ times the free-digit difference. Thus distances are preserved. Surjectivity and inverse continuity follow by solving the same unique digit relation in the other direction. This strengthens the one-dimensional depth root of M045 to a steerable two-dimensional root graph.

## 3. Finite guard and independent CRT theorem

Let $\mathcal P$ be a set of targets for which each active phase satisfies Section 2, and let $\mathcal Q$ be the desired guards. Suppose $L$ is divisible by the ordinary augmentation periods of all targets. For any guard $q>5$, let $\rho_q$ be its central-projective period from M048. Both middle comparators have the same $\rho_q$ because they act by ten-cycles with fifth power $z$. Advancing either depth by $\rho_q$ multiplies the whole word on its output by a central parity unit modulo $q$. The central unit commutes with all comparators, even though the two middle axes do not commute. Therefore guard rank depends only on each of $x,y$ modulo
$$
 m_q=\rho_q/\gcd(\rho_q,L).
$$

In this construction every $m_q$ is either one or a single target prime. A guard of residual period one needs a rank test only at the base. For the other guards, group them by their residual target prime $p$.

For each active target $p$ certify two pairs of first digits $(x,y)\bmod p$:
- a **stop pair** where the normalized obstruction is invertible, yielding exact valuation one;
- a **lift pair** where the entire normalized obstruction vanishes, enabling arbitrary higher precision.

Every guard in that target's residual group must be clear at both pairs. At an inactive target certify one pair (called its stop pair) where its residual guard group is clear; its own full rank is invariant throughout the phase. First digits may be nonzero even at an inactive target.

For desired exponents $e_p$, choose the certified stop pair when $e_p=0$ or 1 (with the inactive case using its own stop pair). For $e_p\ge2$, begin with the lift pair. At higher digits choose the free-axis digit arbitrarily, use the unique pivot lift through precision $e_p$, and use any nonlifting pivot digit at precision $e_p+1$. More explicitly, the first $e_p-1$ pivot digits are consecutive roots of the normalized obstruction, and the $e_p$-th digit stops the valuation at $e_p$. This produces a pair of residues in both coordinates modulo $p^{\max(1,e_p)}$. Combining each coordinate separately by CRT gives
$$
 0\le x,y<\prod_{p\in\mathcal P}p^{\max(1,e_p)} .
$$
Higher digits cannot affect the guard prefixes. Thus the final pair of actual native depths realizes the exact prescribed target valuations and clears every guard.

The construction has a quantitative extra degree of freedom. For an active exponent $e\ge2$, with one particular certified lift pair fixed, the $e-1$ higher free-axis digits can be chosen arbitrarily and the final pivot stopping digit has $p-1$ choices. There are at least
$$
 p^{e-1}(p-1)
$$
distinct local selector pairs modulo $p^e$ satisfying that first prefix and stopping at $e$. With all four exponents at least two the independent CRT pairs therefore number at least the product of these four quantities modulo the common CRT modulus. This is a count of admissible depth selectors, not an estimate of runtime or device storage.

## 4. Four-prime native certificate

Set
$$
 \mathcal P=(11,13,19,29),\qquad
 \mathcal Q=\{7,17,23,31,37,41,43,47,53,59,61,67,71,73,79\}.
$$
Choose
$$
 L=\operatorname{lcm}\left(\{d_p:p\in\mathcal P\},
              \{\operatorname{free}_{\mathcal P}(\rho_q):q\in\mathcal Q\}\right)
   =437482080 .
$$
Here $\operatorname{free}_{\mathcal P}$ strips all factors of the four targets. This $L$ is coprime to each target and is divisible by their ordinary periods $10,1680,180,280$. The guard residual groups are:
| Residual period | Guards |
|---:|---|
|1|7, 17, 31, 41, 47, 61, 71, 73|
|11|23, 43, 67|
|13|53, 79|
|19|37|
|29|59|

These groups are why finite two-coordinate prefix checks suffice without any higher-digit guard tests. In each phase the fixed guard 31 has full rank, so the rational rank of the transfer remains 80 at every positive integer depth in the phase.

The following sixteen bases, chosen once for the single fixed generator tuple $(77,97,58,9)$, provide all activation patterns. Mode digits and defects are always in the target order $(11,13,19,29)$.

| Mode | Base forward depth $r_0$ | Base second-axis depth $s_0$ | Defects $(h_{11},h_{13},h_{19},h_{29})$ |
|---|---:|---:|---|
|0000|674|1237|(0,0,0,0)|
|0001|1978|1750|(0,0,0,4)|
|0010|1060|1670|(0,0,4,0)|
|0011|878|1820|(0,0,4,4)|
|0100|1553|1059|(0,4,0,0)|
|0101|1207|55|(0,6,0,6)|
|0110|828|885|(0,6,4,0)|
|0111|39|329|(0,6,4,4)|
|1000|217|412|(4,0,0,0)|
|1001|1115|1469|(6,0,0,4)|
|1010|1025|109|(6,0,4,0)|
|1011|971|594|(4,0,4,4)|
|1100|649|1752|(4,4,0,0)|
|1101|1147|140|(4,4,0,4)|
|1110|1109|1000|(4,6,4,0)|
|1111|27286|12768|(4,6,6,4)|

There are exactly 32 active mode–prime pairs. For each, the right action of multipliers $a,b,d,c$ induces the two residual symmetry action systems. The audit vectorizes the equations $U H_{\rm in}-H_{\rm out}U=0$ and certifies rank $h^2-1$. At least one of the two Schur derivatives is rank $h$. These finite certificates, including all pivot rows and columns and action matrices, accompany the proof. Restriction to the six common input anchors has full column rank on every corresponding residual kernel.

The complete selected prefix pairs are below. An entry $(u,v)/(u',v')$ gives stop/lift at that target; a dash after the slash denotes an inactive target. Both positions are coordinate pairs for the two depth parameters. At inactive targets the stop pair simply ensures its guard-group clearance.

| Mode | 11 | 13 | 19 | 29 |
|---|---|---|---|---|
|0000|(0,2)/—|(0,0)/—|(0,1)/—|(0,0)/—|
|0001|(0,0)/—|(0,0)/—|(0,0)/—|(0,1)/(0,0)|
|0010|(0,0)/—|(0,0)/—|(0,2)/(11,0)|(0,0)/—|
|0011|(0,0)/—|(0,0)/—|(0,0)/(0,1)|(0,1)/(13,0)|
|0100|(0,0)/—|(0,0)/(1,0)|(0,0)/—|(0,0)/—|
|0101|(0,0)/—|(0,0)/(8,0)|(0,0)/—|(0,0)/(4,0)|
|0110|(0,0)/—|(0,0)/(9,0)|(0,0)/(14,0)|(0,0)/—|
|0111|(0,0)/—|(0,0)/(3,0)|(0,0)/(4,0)|(0,0)/(27,0)|
|1000|(0,1)/(0,0)|(0,0)/—|(0,0)/—|(0,0)/—|
|1001|(0,0)/(10,0)|(0,0)/—|(0,0)/—|(0,0)/(20,0)|
|1010|(1,0)/(0,0)|(0,0)/—|(0,1)/(10,0)|(0,0)/—|
|1011|(0,0)/(4,0)|(0,0)/—|(0,0)/(14,0)|(0,0)/(19,0)|
|1100|(0,0)/(4,0)|(0,1)/(6,0)|(0,0)/—|(0,0)/—|
|1101|(0,0)/(5,0)|(0,0)/(10,0)|(0,0)/—|(0,0)/(12,0)|
|1110|(0,0)/(0,1)|(0,0)/(6,0)|(0,1)/(0,0)|(0,0)/—|
|1111|(0,0)/(3,0)|(0,0)/(9,0)|(0,0)/(1,0)|(0,0)/(5,0)|

For active pairs these entries are verified using the actual normalized Schur obstruction, not by observing numerical eigenvalues. For every applicable guard the auditor checks the full native word at the specified first-digit pair.

**Four-target theorem.** For any $(e_{11},e_{13},e_{19},e_{29})\in\mathbb Z_{\ge0}^4$, choose the phase by its activation indicators and perform the two-coordinate lift/CRT selection of Section 3. The actual fixed word $M(r,s)$ then has eighty finite local Smith valuations at each prime and forty free entries. At inactive targets and all fifteen guards all eighty finite valuations are zero; at an active target the spectrum is $0^{[80-h_p]},e_p^{[h_p]}$ using that row's defect. This follows from the finite verified hypotheses of Sections 2–3, so exponents are not restricted to the finite test depths. The multiplicities depend on the mode.

## 5. Four isometric root graphs in the jointly active phase

In mode 1111 at base $(27286,12768)$, choose $J=J_x$ at every target. The exact normalized coefficients $(B_1,U,V)$ of the initial obstruction and two derivatives are
| Prime | Residual dimension | $B_1$ | $U$ | $V$ |
|---:|---:|---:|---:|---:|
|11|4|8|1|5|
|13|6|4|1|3|
|19|6|18|1|4|
|29|4|24|1|1|

All derivatives are invertible, and the root slopes mod $p$ are respectively $-5,-3,-4,-1$. The initial canceling lines are
$$
 \begin{aligned}
 8+x+5y&=0\pmod {11},\\
 4+x+3y&=0\pmod {13},\\
 18+x+4y&=0\pmod {19},\\
 24+x+y&=0\pmod {29}.
 \end{aligned}
$$
The four chosen lift prefixes $(3,0),(9,0),(1,0),(5,0)$ lie on these lines, while the stop prefixes $(0,0)$ lie off them. Guard clearance at those pairs is exact.

Thus all four implicit graph functions are bijective p-adic isometries in this one fixed phase, not merely formal derivatives at one precision. Arbitrary higher free-axis digits have unique conditional pivot lifts simultaneously when the two coordinate congruence sets are combined by CRT. The 4, 6, 6 and 4 defects refer to four different local fields; their sum should not be interpreted as a single 20-dimensional residue-field kernel.

## 6. Shared native recovery

The input and output comparators are the same as in M049. Keep the forty input cycle roots and the six additional nonroot positions $74,\ldots,79$, in the fixed input order. These are sorted nodes $(96,94,85,101,90,116)$, golden labels $(85,39,53,38,73,7)$. For all thirty-two active pairs the residual kernel restriction $K|_C$ to these six positions has rank $h$. Therefore appending the six scalar coordinate readouts to the transfer has full column rank over the residue field, and its unit minor remains invertible at every prime-power precision in that phase. This yields exact recovery of every 120-state input using the word output and those 46 total input readouts. Since some defects are six, six extra scalar-linear readouts are necessary in a uniform coordinate scheme of this kind. Inactive targets and guards need only the forty baseline roots.

The root-anchored local ambiguity at modulus $p^k$ can be written
$$
 \delta x=p^{\max(0,k-e_p)}
      \binom{-A^{-1}B}{I_{h_p}}\alpha,\qquad
 \alpha\in(\mathbb Z/p^{\min(e_p,k)}\mathbb Z)^{h_p}
$$
in the current pivot order. The ambiguity size is $p^{h_p\min(e_p,k)}$. Given a known factored composite modulus, independent primary modifications and local recoveries combine by CRT. Applying the six readouts removes all these root-anchored ambiguities. This is an exact algebraic characterization; it assumes known modulus factors and is not a general integer factoring method.

## 7. Audit and reproducibility

The audit applies the actual two middle cyclic comparative powers in order and compares against literal sequential differences at small depths. It directly verifies every phase's target ranks in the full word and in its antipodal parity decomposition, all symmetry and derivative certificates, canonical twelve-digit lifting paths and alternative free-axis paths (with changing higher free digits). It checks local Smith data for the entire four-dimensional exponent grid from zero through two, all fifteen nontrivial activation modes at exponent twelve, and additional mixed large depths. All corresponding guard ranks are tested directly. The exact golden quaternion realization is independently checked at all sixteen modes, with fixed-output recovery trials. Composite round trips introduce independent local kernel writes at the four active primes in one mode and three in another, preserving a guarded component.

The completed computation records 3,268 operations across categories: 64 base full/parity checks, 32 symmetry/two-derivative/anchor certificates (29 have both derivatives invertible), 572 exact lifting steps, 296 prefix guard rank tests, 412 direct target Smith/rank tests and 1,545 direct guard ranks across 100 grid/high-depth schedules, one alternate all-active schedule, and two composite schedules. It also checks 32 alternative free-axis stopping paths by direct Smith reduction, 64 golden direct ranks or Smith reductions and 64 golden-coordinate recoveries. The eight composite round trips include 40 component recoveries and 28 independent primary kernel injections.

In the all-active mode with requested valuations $(12,12,12,12)$, choosing nonzero higher free-axis digits gives the following independently verified pair, with both depth selectors nonzero:
$$
\begin{aligned}
 r&=13223148812127220765803013363507476541086846084793030972503226946806,\\
 s&=3822440213546753889153081275197563714626389151277084345362995005888.
\end{aligned}
$$
The four exact local Smith spectra and every named guard pass. The all-active composite trial also uses nontrivial movement of both axes: the ordered exponent quadruple $(2,3,4,5)$ is attained at $(r,s)=(176152944993535030139374966,66408287701261173104730048)$, with known composite modulus $11^4 13^4 19^5 29^6 59^2=2143898227924024916281894099$. These large depth integers are arithmetic certificates, not timing estimates.

Run from the repository verification directory with Python 3, NumPy and SymPy:

    OPENBLAS_NUM_THREADS=1 python m050_audit.py > m050_audit_results.json

The previous verification modules are unmodified. The finite certificates prove all arbitrary-depth claims with Sections 2–3. Clearance outside the stated guard range, different prime sets, and practical acceleration require separate arguments.

[Audit source](verification/m050_audit.py) · [Exact certificates](verification/m050_audit_results.json).

