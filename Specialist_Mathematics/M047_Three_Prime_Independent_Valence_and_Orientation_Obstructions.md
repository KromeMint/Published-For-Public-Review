# Three-prime independent valence and complementary native orientation obstructions

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M047 · 19 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M046](M046_Independent_Prime_Valence_and_Shared_Native_Recovery.md) proved independent arbitrary valuations at 13 and 29, with an additional single-primary 11 gate. We now give a three-target theorem: **every triple of nonnegative integer valuations at 11, 13 and 29 is attainable**, keeping all sixteen other primes between 7 and 79 clear. The construction uses the same initial comparator and middle order-ten comparator for every mode, selecting one of two final order-three orientations. In the jointly active mode, a single fixed word supplies four 11-primary, six 13-primary and four 29-primary directions with independently programmable exact positive valuations. The two endpoints are not interchangeable: the first has an exact first-level obstruction, and the second has an exact second-level obstruction involving guard prime 59. Both obstructions are certified by complete finite residue tests, not failed bounded depth searches. Either orientation uses the same forty input cycle roots and six additional coordinate positions for exact scalar-linear recovery. This is a theorem about native integer comparison words and local Smith invariants, not a claim of computational acceleration or physical storage.

## 1. Carrier and two final orientations

Use the regular action of the binary icosahedral group $2I\cong SL(2,5)$, ordered lexicographically by the four entries of its determinant-one matrices modulo five. As in M045–M046 let $D_g=P_g-I$ for left-regular permutation $P_g$. Fix
$$
 a=\begin{pmatrix}3&1\\2&1\end{pmatrix},\qquad
 b=\begin{pmatrix}4&0\\2&4\end{pmatrix},
$$
and distinguish the two final comparators
$$
 c_0=\begin{pmatrix}4&4\\1&0\end{pmatrix},\qquad
 c_1=\begin{pmatrix}4&2\\2&0\end{pmatrix}.
$$
The two words are $M_i(r)=D_{c_i}D_b^rD_a$, $i=0,1$, $r\ge1$. Their order sequences are both $(3,10,3)$. The sorted carrier indices of $a,b,c_0,c_1$ are respectively $77,97,116,107$; their exact golden quaternion enumeration indices are $20,89,7,11$, zero based.

Both words have an integral $80\times80$ root-zero transfer $T_i(r)$ as in M045. Since $a$ is fixed, their forty input cycle roots and eighty nonroot input coordinates are identical. Output coordinates use the nonroot states of the final comparator's forty cycles, and can differ between the orientations. The full word has forty free directions and the finite Smith factors of $T_i(r)$ if the transfer has rational rank 80. Each orientation remains equivariant under all right regular permutations.

## 2. Finite-precision obstruction principle

Write $d_q$ for the exact period of the augmentation action of $D_b$ modulo $q$ for primes $q>5$. As in M045, the faithful cyclic coordinate certificate is
$$
 (x-1)^{d_q}=1-\frac1{10}\sum_{j=0}^9x^j
 \quad\text{in }\mathbb F_q[x]/(x^{10}-1).
$$
At higher precision, on the middle augmentation over $\mathbb Z_q$, write $D_b^{d_q}=I+qG$. For odd $q$ the binomial theorem gives
$$
 D_b^{d_q q^{k-1}}\equiv I\bmod q^k
$$
on that augmentation, for every $k\ge1$. On the full cycle module the identity is replaced by the augmentation projector. All positive powers kill the constant module; the decomposition is valid because ten is a unit. Therefore
$$
 T_i(r+d_qq^{k-1})\equiv T_i(r)\bmod q^k.
$$
This is a period bound, not necessarily the least period of the transfer.

Consequently, any finite family of constraints on ranks or truncated local Smith data modulo prime powers $q^{k_q}$ is determined by the residue of $r$ modulo
$$
 B=\operatorname{lcm}_{q}(d_qq^{k_q-1}).
$$
The claim follows because any congruence modulo the corresponding period fixes the entire matrix modulo the relevant precision. The least positive representatives $1,\ldots,B$ suffice, including $B$ for residue zero. Thus an empty exact residue intersection is an impossibility theorem for all positive depths for that word. Computational enumeration can use separate periods and generalized CRT to avoid traversing their product. At a fixed active phase the normalized Schur obstruction further reduces the next precision to a linear digit test, even when its intertwiner space has dimension greater than one.

This differs from simply finding no witness in a large unconstrained depth search.

## 3. The two complementary obstructions

### 3.1 Endpoint c0: first-level implication

The three augmentation periods are $d_{11}=10$, $d_{13}=1680$, and $d_{29}=280$. Their lcm is 1680. For $c_0$, the observed profile of rank defects is calculated at every positive representative of each separate period, using exact modular ranks of $T_0$. There are $10+1680+280=1970$ rank certificates. Combining them over the common period gives:

| 11 active | 13 active | 29 active | Residues out of 1680 |
|---|---|---|---:|
| no | no | no | 832 |
| no | no | yes | 88 |
| no | yes | no | 188 |
| no | yes | yes | 68 |
| yes | no | no | 336 |
| yes | no | yes | 92 |
| yes | yes | no | **0** |
| yes | yes | yes | 76 |

"Active" means rank below 80 modulo that prime; the rank criterion is independent of how high the local positive valuations are. Hence whenever $T_0$ has both the 11 and 13 rank defects, it necessarily has the 29 rank defect. In a rational-rank-80 phase this is an implication between the corresponding torsion-prime activations. No depth selection or additional guard test can realize the missing first-level phase through this endpoint.

### 3.2 Endpoint c1: second-level implication

The alternative $c_1$ removes the preceding first-level restriction (the certified phase at base 99 below has 11 and 13 active and 29 clear). But it does not give every guarded higher-precision mode.

Consider $T_1$ subject to 11 clear, 29 active, and **all** its 29-primary nonunit valuations at least two. Use $r=r_0+280t$ with $r_0\in\{1,\ldots,280\}$ and $t\bmod29$. The period bound at $29^2$ is $8120=280\cdot29$. The 11 reduction is fixed by $r_0$ because ten divides 280. The 59 reduction is fixed by $(r_0,t)$ since $d_{59}=580$ divides 8120.

At every base with 11 clear and 29 defect $h>0$, choose a fixed unit pivot block of size $80-h$. With its Schur complement $S$, calculate
$$
 \beta=S(r_0)/29\bmod29,\qquad
 J=\big(S(r_0+280)-S(r_0)\big)/29\bmod29.
$$
The binomial and Schur expansion from M045 gives $S(r_0+280t)/29\equiv\beta+tJ\bmod29$. Every residual invariant has valuation at least two precisely when this entire normalized matrix is zero. Test all 29 digits for each base without assuming the derivative is invertible. The complete list of canceling residues is:

| $r_0$ | $t$ | $r_0$ | $t$ |
|---:|---:|---:|---:|
|12|13|152|27|
|16|13|156|27|
|41|10|181|24|
|44|10|184|24|
|45|10|185|24|
|82|20|222|5|
|86|20|226|5|
|111|17|251|2|
|114|17|254|2|
|115|17|255|2|

In all 20 cases the full residual complement is verified zero modulo $29^2$ and the rank of the transfer modulo 59 is 76, not 80. Exhaustion of the period establishes
$$
 \boxed{\text{11 clear, 29 active with all residual valuations}\ge2
 \ \Longrightarrow\ \text{59 active}}
$$
for endpoint $c_1$. The second-level obstruction is stronger than a mere first-level activation restriction, and is not overcome by later digits. It does not assert the implication for exponents one, or for mixed residual 29 valuations with some equal to one.

Taken together, the two results prove that neither of these individual endpoints alone can provide arbitrary three-primary uniform exponents with all requested guards. They do not rule out a different single fixed word.

## 4. Eight-mode three-prime theorem

Let $\mathcal P=\{11,13,29\}$. Guard all other primes from 7 to 79 inclusive. The common selector step
$$
 L=16624319040
$$
is the lcm of the three target augmentation periods and the target-prime-free parts of the sixteen guard periods (the period table is the same as M046). It is coprime to $11\cdot13\cdot29$. For a desired exponent triple $(e_{11},e_{13},e_{29})\in\mathbb Z_{\ge0}^3$, define its mode as the componentwise indicators of positivity. Select the final orientation and base by the following finite certificate:

| Mode in (11,13,29) order | Endpoint | $r_0$ | Defects $(h_{11},h_{13},h_{29})$ | First lift digits |
|---|---|---:|---|---|
|000|$c_1$|1|(0,0,0)|(—, —, —)|
|001|$c_0$|65|(0,0,4)|(—, —, 14)|
|010|$c_1$|72|(0,4,0)|(—, 2, —)|
|011|$c_0$|20|(0,4,6)|(—, 11, 10)|
|100|$c_1$|37|(4,0,0)|(6, —, —)|
|101|$c_1$|410|(4,0,4)|(3, —, 26)|
|110|$c_1$|99|(4,4,0)|(1, 8, —)|
|111|$c_1$|10|(4,6,4)|(10, 9, 11)|

**Theorem.** For each such triple there is a choice $i,r$ as above for which each target prime $p$ has 80 unit valuations if $e_p=0$, or $80-h_p$ unit valuations and $h_p$ nonunit valuations, all exactly $e_p$, if $e_p>0$. All sixteen guards have 80 unit valuations. The word has rational rank 80 and forty free Smith entries.

**Proof.** At each of the twelve active mode–prime pairs, the transfer's base defect is verified exactly. In the fixed pivot order form kernel and cokernel maps $K,Q$ and compute the induced right-regular actions on the residual spaces as in M045. The system $U H_{\mathrm{in}}-H_{\mathrm{out}}U=0$ for right multipliers $a,b,c_i$ has rank $h_p^2-1$. The normalized Schur derivative for step $L$ has rank $h_p$. The rank certificates, pivot indices, induced actions, and derivative matrices are in the companion result file. These are sufficient hypotheses of the M045 lifting theorem, so at each active prime there is a root $\theta_p\in\mathbb Z_p$ for which every residual valuation is
$$
 1+v_p(s-\theta_p),\quad r=r_0+Ls.
$$
Here $\theta_p$ depends on the chosen mode and prime; its first digit is in the table. In each inactive target the rank stays 80 in the whole phase. Rational rank is fixed at 80 because guard 31 is clear at every base and its period 30 divides $L$.

To prescribe exact positive $e_p$, require $s$ to match the first $e_p-1$ digits of $\theta_p$, and choose the first different digit from the next root digit (zero unless that digit is zero, in which case one). This is a residue equation mod $p^{e_p}$. For an inactive target use $s\equiv0\bmod p$. All three constraints combine by CRT. There is a representative with
$$
 0\le s<11^{\max(1,e_{11})}13^{\max(1,e_{13})}29^{\max(1,e_{29})}.
$$

The guard proof requires only finite prefixes. Among the sixteen guards, ten have period dividing $L$: $7,17,19,31,37,41,47,61,71,73$. Guards $23,43,67$ have residual period 11; $53,79$ have residual period 13; and 59 has residual period 29. The residual period of guard $q$ is $d_q/\gcd(d_q,L)$. Since every listed active first digit is nonzero, the chosen residue $s$ at any active target is zero if $e_p=1$ and its first lift digit if $e_p\ge2$. Inactive target digits are zero. For each row of the table the audit verifies full guard rank at every corresponding allowed prefix (no dependence on untested higher digits is possible). This proves clearance at every depth produced by the selection rule. QED.

In particular, in mode 111 **one fixed word** $D_{c_1}D_b^rD_a$ admits arbitrary independent positive $e_{11},e_{13},e_{29}$, with multiplicities $(4,6,4)$ and all sixteen guards clear. The mode switch is needed for complete nonnegative exponent coverage *within the pair of studied endpoints*. This is not a universal statement about all possible native words.

## 5. Shared input recovery and three-component ambiguity

The input cycle quotient depends only on $a$. Retain the six additional nonroot positions $C=\{74,75,76,77,78,79\}$, the same as M046. These refer to sorted carrier nodes $(96,94,85,101,90,116)$ and golden labels $(85,39,53,38,73,7)$. These six physical input state coordinates and the forty root values are fixed across both endpoints and all modes. (The word output is interpreted in the selected endpoint's output coordinates.)

At every active mode–prime pair, the certificate verifies $\operatorname{rank}(K|_C)=h_p$. Appending restriction to $C$ to the transfer gives full column rank modulo $p$. A unit minor then recovers the root-zero input at every precision. For a guarded or inactive prime the transfer alone has full rank, so only the forty baseline root values are required. At a mode of defect six, six extra independent scalar-coordinate readouts are necessary over the residue field; thus the uniform 46-readout construction is sharp within that model.

At precision $p^k$, the root-anchored kernel of an active phase is
$$
 \delta x=p^{\max(0,k-e_p)}
 \begin{pmatrix}-A^{-1}B\\I_{h_p}\end{pmatrix}\alpha,\qquad
 \alpha\in(\mathbb Z/p^{\min(k,e_p)}\mathbb Z)^{h_p},
$$
in the fixed pivot order. This is exactly the M046 elimination parameterization, now independently realized at three target primes. When a composite modulus is known and factored into target and guard prime powers, CRT combines the kernels and the recovered inputs. The number of root-anchored indistinguishable inputs in each word-output fiber is
$$
 \prod_{p\ {\rm active}} p^{h_p\min(k_p,e_p)}.
$$
This also proves independent local modifications: select arbitrary such kernel components at active primes, zero elsewhere, and combine them by CRT. No ambiguity is thereby introduced in a guarded component. The statement is algebraic and conditional on a known modulus factorization.

## 6. Reproducibility and scope

The finite certificates are generated from the actual native permutation words, not a spectral approximation. The auditor evaluates exact augmentation periods, the complete first-level old-word obstruction census, the full second-level new-word obstruction scan, twelve right symmetry/derivative/shared-anchor certificates, and twelve successive lifting digits at every active mode–prime pair. It evaluates a $3^3$ grid of requested exponents and high-depth mixed and simultaneous exponent-12 cases by direct local Smith or rank checks, verifies all sixteen guards, and independently checks the golden quaternion label realization in all eight modes. Composite round trips and independent kernel injections test the three-primary recovery formula.

The completed audit records 4,216 verification operations across its categories. It includes 40 grid/high-precision schedules plus a composite schedule, 123 direct target Smith/rank checks, 656 direct guard rank checks, 152 guard-prefix certificates, 144 exact lift steps, 24 golden direct checks and 24 golden-coordinate recoveries. At $(e_{11},e_{13},e_{29})=(12,12,12)$ the certified depth is
$$
 r=112008451341697212597933956630340016905169466003676490.
$$
For the simultaneous $(2,3,4)$ triple, use depth $1392225735164149811530$ and modulus $11^4 13^4 29^5 59^2=29856449641483820069$. Six composite full-vector round trips, 24 component recoveries and 18 active component kernel injections pass. Large depths certify the valuation theorem; they are not performance measurements.

Run from the repository's verification directory with Python 3, NumPy and SymPy:

    OPENBLAS_NUM_THREADS=1 python m047_audit.py > m047_audit_results.json

The proof uses finite exact computation for its stated concrete group and prime set; the lifting and period arguments extend to every depth, not just the finitely tested examples. It neither guarantees clearance outside the stated prime range nor establishes arbitrary prime targets or a universally adequate single word.

[Audit source](verification/m047_audit.py) · [Exact certificates](verification/m047_audit_results.json).

