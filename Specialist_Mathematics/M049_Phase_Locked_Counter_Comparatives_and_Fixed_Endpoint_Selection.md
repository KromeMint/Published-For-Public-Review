# Phase-locked counter-comparatives: one-depth three-prime selection with fixed endpoints

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M049 · 19 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

[M048](M048_Antipodal_Projective_Periods_and_Two_Orientation_Minimality.md) proved that a single fixed order-$(3,10,3)$ comparative word cannot realize arbitrary uniform nonnegative 11-, 13- and 29-primary valuations while keeping guard primes 31 and 59 clear. In that family two distinct endpoint choices are necessary. We now extend the word by one counter-directed middle comparative on the **same native order-ten clock**. Because its fifth power is the central antipode, the clock has five conjugation phases. A reverse depth of one tick normally and two ticks precisely when the forward depth is divisible by five is sufficient. All four comparator positions and both physical endpoint orientations remain fixed; the only freely selected positive integer is the forward depth $r$. The resulting deterministic one-parameter family realizes all nonnegative uniform valuation triples at the three targets while keeping all sixteen other primes from 7 through 79 clear. Its actual fixed-output transfer retains the same 46 input readouts as M046–M048. The counter-directed normal form explains exactly how the obstruction is escaped, and shows that two reverse-depth phase classes are minimal within this forward/inverse middle family. This is a phase-conditioned comparative word, not a counterexample to the M048 three-comparator obstruction.

## 1. Native fixed carrier

Work on the regular action of $G=2I\cong SL(2,5)$ with the standard lexicographically sorted determinant-one matrix labels of M042 onward. Let $P_g$ denote the left-regular permutation and $D_g=P_g-I$ the integral comparative. Fix the input, forward middle, counter-directed middle, and output positions
$$
 a=\begin{pmatrix}3&1\\2&1\end{pmatrix},\qquad
 b=\begin{pmatrix}4&0\\2&4\end{pmatrix},\qquad
 b^{-1}=\begin{pmatrix}4&0\\3&4\end{pmatrix},\qquad
 c=\begin{pmatrix}0&2\\2&4\end{pmatrix}.
$$
All group entries are modulo five. Their sorted carrier indices are respectively
$$
 (77,97,98,9),
$$
and their exact golden quaternion enumeration labels are $(20,89,96,12)$, zero based. The orders are $(3,10,10,3)$. There is only one shared middle axis with two counter-directed comparatives; this is not a claim of four independent axes.

For positive integer forward depth $r$, define the native phase-locked reverse depth
$$
 \boxed{s(r)=1+\mathbf1_{5\mid r}}.
$$
The predicate is intrinsic to the forward clock because the fifth power of $b$ is the central antipode $z$ and the image of $b$ in $G/\{1,z\}$ has order five. Equivalently, the extra reverse tick is taken exactly when $b^r\in\{1,z\}$. The word under study is
$$
 \boxed{W(r)=D_cD_{b^{-1}}^{\,s(r)}D_b^rD_a,\qquad r\ge1.}
$$
No selector chooses $a,b,b^{-1}$ or $c$. No free second depth is required: the reverse depth is determined by $r$ alone.

## 2. Counter-directed normal form

The exact identity
$$
 D_{b^{-1}}=-P_b^{-1}D_b
$$
holds over the integers. Both terms are polynomials in the same permutation and therefore commute. For arbitrary positive forward and reverse depths $r,s$,
$$
 \begin{aligned}
 W(r,s)&=D_cD_{b^{-1}}^sD_b^rD_a\\
 &=(-1)^sD_cP_b^{-s}D_b^{r+s}D_a\\
 &=(-1)^sP_b^{-s}D_{c_s}D_b^{r+s}D_a,
 \qquad c_s=b^s c b^{-s}.
 \end{aligned}
$$
The last line uses $D_cP_b^{-s}=P_b^{-s}D_{b^s c b^{-s}}$. Thus the original four-factor word and an effective three-factor word at **total depth** $n=r+s$ differ only by an invertible signed output permutation. This proves equality of integer and all local Smith spectra, equality of kernels over any coefficient ring, and equality of ambiguity fibers for correspondingly transformed outputs. It also gives an exact normal form for any interleaving of forward and reverse comparative repetitions on this axis, because their factors commute.

As $b^5=z$ is central,
$$
 c_{s+5}=c_s.
$$
Therefore at fixed total depth the five reverse phase classes exhaust the possible effective endpoint resources of any such counter-directed word. Changes of reverse depth by a multiple of five only introduce an invertible signed central output permutation. The additional freedom is a finite phase, not an independent unbounded local Smith parameter.

The fixed endpoint $c=9$ was chosen so that its first two positive conjugation phases have the effective endpoints
$$
 \begin{array}{c|c|c}
 s&c_s\text{ (sorted label)}&\text{golden label}\\\hline
 1&107&11\\
 2&81&4
 \end{array}
$$
with matrices $c_1=(4,2,2,0)$ and $c_2=(3,2,1,1)$ in row-major notation. The second is the inverse of the order-three subgroup representative 39 studied in M048. The phases are adjacent, so only one or two inverse-comparative repetitions are necessary.

## 3. One-parameter guarded selection theorem

Set $\mathcal P=\{11,13,29\}$ and let the guard set contain every other prime from 7 through 79:
$$
 \mathcal Q=\{7,17,19,23,31,37,41,43,47,53,59,61,67,71,73,79\}.
$$
Retain the M048 shortened common stride
$$
 L=8312159520.
$$
It is divisible by five and by all three ordinary target augmentation periods $10,1680,280$, and coprime to every target prime. For a guard $q$, rank only depends on the central-projective period $\rho_q$, as proved in M048.

For a desired valuation triple $(e_{11},e_{13},e_{29})\in\mathbb Z_{\ge0}^3$, let its mode be the three indicators of positivity. The following eight exact phase certificates select a **forward base** $r_0$, and then use only the forward depth $r=r_0+Lt$, $t\ge0$:

| Mode | Forward base $r_0$ | $s(r_0)$ | Total base $n_0=r_0+s$ | Effective endpoint | Defects $h=(h_{11},h_{13},h_{29})$ | First lift digits |
|---|---:|---:|---:|---:|---|---|
|000|1|1|2|107|(0,0,0)|(—, —, —)|
|001|120|2|122|81|(0,0,4)|(—, —, 5)|
|010|71|1|72|107|(0,4,0)|(—, 4, —)|
|011|50|2|52|81|(0,6,4)|(—, 10, 12)|
|100|36|1|37|107|(4,0,0)|(1, —, —)|
|101|409|1|410|107|(4,0,4)|(6, —, 23)|
|110|98|1|99|107|(4,4,0)|(2, 3, —)|
|111|9|1|10|107|(4,6,4)|(9, 5, 22)|

Notice that exactly the two forward bases 120 and 50 are zero modulo five. Because $5\mid L$, every depth in each phase has the correct **automatic** reverse tick count. In particular, the all-clear word has forward depth 1 and reverse depth 1, with no special exception to positivity or to the phase rule.

**Theorem.** For every nonnegative integer triple $(e_{11},e_{13},e_{29})$, the fixed family $W(r)$ contains a word having rational rank 80. Its finite local Smith valuations at a target $p$ are all zero if $e_p=0$, and otherwise they are $0^{[80-h_p]},e_p^{[h_p]}$, where the multiplicities $h_p$ are taken from the appropriate mode table. At each of the sixteen guard primes the 80 finite valuations are all zero. The full word has forty free entries. Only the forward depth $r$ is selected.

**Proof.** Select the base row. Both the reverse count and effective endpoint remain fixed throughout $r_0+Lt$, because $L$ is divisible by five. The total comparator depth in the normal form is $n_0+Lt$. Consequently the rank and Smith data of the actual four-factor word equal those of the effective three-factor word throughout the phase. The base ranks in the table are verified directly for the actual word. At each of the twelve active mode–prime pairs, use the root-zero input quotient and corresponding effective output quotient to calculate the M045 Schur complement and right symmetry actions. The intertwiner equations have rank $h_p^2-1$ and the normalized derivative has rank $h_p$. The complete matrices, pivots, induced actions and derivative certificates are stored in the audit results. These establish the hypotheses of the all-precision lifting lemma, so the active nonunit valuations in the phase are exactly
$$
 1+v_p(t-\theta_p),
$$
where $\theta_p\in\mathbb Z_p$ is the unique compatible root from M045. Its first digit is displayed in the table, and the first twelve digits at every active pair are verified by exact computation.

For desired $e_p>0$, require $t$ to agree with the first $e_p-1$ digits of $\theta_p$ and choose a different digit at position $e_p-1$. Specifically use the stopping digit zero unless the corresponding root digit is zero, in which case use one. This determines a class $t\bmod p^{e_p}$ with valuation exactly $e_p$. If $e_p=0$ require $t\equiv0\bmod p$. The three prime-power moduli are pairwise coprime. The Chinese remainder theorem gives a single least nonnegative representative $t$ satisfying them all:
$$
 0\le t<11^{\max(1,e_{11})}13^{\max(1,e_{13})}29^{\max(1,e_{29})}.
$$
The forward depth $r=r_0+Lt$ is therefore positive. No separate reverse-depth selection remains to be made.

It remains to verify guard preservation. By the projective period argument of M048, guard $q$ depends on $t$ modulo $\rho_q/\gcd(\rho_q,L)$. This residual period is one for ten guards, 11 for $23,43,67$, 13 for $53,79$, and 29 for 59. In each active pair the first root digit is nonzero. Thus the first digit of the selected $t$ is zero for inactive targets or valuation one, and the table's first root digit for all higher valuations. Every corresponding prefix possibility is tested at every guard using the actual four-comparator word (and compared against its normal form). The 152 guard-prefix checks all give full rank, proving preservation for arbitrarily many higher digits. Guard 31, with residual period one, guarantees rational rank 80 throughout every phase. This completes the proof. QED.

The mode table is a finite certificate and a prescription for choosing the forward depth from the desired exponents. It is not runtime selection of a geometric endpoint. The reverse count is an intrinsic deterministic function of forward-clock phase.

## 4. Minimality of reverse phases and relation to M048

M048 proved no single fixed $(3,10,3)$ word covers every prescribed triple even with only guards 31 and 59. For any fixed choice of $a,b,c$ of the stated orders, if the reverse depths $s$ lie in just **one** residue class modulo five, all resulting effective endpoints $c_s$ are identical. The normal form reduces every resulting word to a single fixed $(3,10,3)$ word and a signed output permutation. Its total positive depths are only a subset of the depths of that three-factor word. M048 therefore implies that a single reverse phase class cannot cover our full target and guard task.

The construction above uses exactly two reverse phase classes, realized by the adjacent positive depths 1 and 2. Hence two phase classes are necessary and sufficient within this fixed-direction/inverse-direction middle word family. The previous two-orientation minimum is not contradicted; its required finite orientation resource is supplied internally by the counter-directed phase rather than by an endpoint switch. The new family has one freely selected integer but a phase-dependent middle exponent, not three fixed comparators with one unrestricted power.

## 5. Fixed input and output recovery

For both phases, the genuine output orientation is now always $c=9$. Hence use its same forty output cycles at every depth, and use the same forty input root values for $a=77$. The effective normal form has a different final comparator depending on the phase, but its output permutation is not needed to perform recovery from the actual word.

The shared six additional input positions (zero-based nonroot coordinates $74,\ldots,79$) are again the sorted carrier nodes $(96,94,85,101,90,116)$ and golden labels $(85,39,53,38,73,7)$. Appending their root-subtracted coordinate measurements to the actual fixed-output transfer gives full column rank modulo every active target. This is verified directly for all twelve active phases. The normal form preserves the input kernel, so the same restriction remains injective on the residual kernel throughout the corresponding guarded progression. Over each prime power, choose the unit 80-row minor of the augmented transfer and solve exactly. At targets with no defect, and at guards, the forty input root values suffice without extra anchors. Since certain active modes have defect six, six extra independent scalar-coordinate measurements are necessary for a universal scheme of this type.

For a known factorization of a composite modulus into target and guard prime powers, the root-anchored ambiguity fiber is the direct CRT product of the effective local kernels. At precision $p^k$ in an active target phase,
$$
 \delta x=p^{\max(0,k-e_p)}
 \begin{pmatrix}-A^{-1}B\\I_{h_p}\end{pmatrix}\alpha,\qquad
 \alpha\in(\mathbb Z/p^{\min(e_p,k)}\mathbb Z)^{h_p}
$$
in the effective pivot order. This is the exact M046–M047 elimination parameterization, whose kernel is also the actual word's kernel because the normal form differs only by a signed permutation on output. The number of root-anchored indistinguishable inputs in a local output fiber is $p^{h_p\min(k,e_p)}$. Modifications at each active prime can thus be chosen independently while vanishing at the guards. The recovery audit works directly with $W(r)$ at the **fixed final orientation**, without relabeling its output to an effective endpoint.

## 6. Exact tests

The direct evaluator first applies the actual forward cyclic polynomial, then exactly one or two inverse-comparative differences according to the phase predicate, and finally the fixed output difference. It does not calculate the actual word by substituting the normal form. Tests compare the two independent evaluations, including thirty literal integer matrix identities without modular truncation.

The full audit records 1,465 operations across categories, including:

- 12 exact residual symmetry/derivative certificates, 144 successive lifting steps and 12 fixed-output shared-anchor certificates;
- 39 grid and high-depth schedules plus two composite schedules, 123 direct native target rank or Smith checks, 656 direct guard ranks and 152 guard-prefix tests;
- 147 direct modular comparisons with the independent normal form (including exact golden-coordinate comparisons), 24 golden direct target checks, and 24 golden-coordinate recoveries using the same fixed output orientation;
- eight complete CRT vector round trips and kernel-write trials across the two reverse phases, 32 local fixed-output recoveries and 20 independently injected active local kernel components.

Both reverse phases are tested at exponent twelve. For example:

| Desired exponents (11,13,29) | Forward depth $r$ | Reverse depth |
|---|---:|---:|
|(12,12,12)|125127694435503433284917137473086852682536903860784169|1|
|(0,12,12)|176337370553291549287624318423824902499890|2|

Every guard remains clear. The large forward integers are exact depth certificates, not performance figures.

The two composite examples use modulus $11^4 13^4 29^5 59^2=29856449641483820069$ with triples $(2,3,4)$ and $(0,3,4)$ respectively. The actual fixed-output word preserves each independently combined local kernel component, and all full 120-state input vectors were recovered from the output and input anchors. The mathematics is exact for every depth from the finite certificates and lifting arguments; the tests are reproducible checks, not the basis for an extrapolated claim.

## 7. Scope and reproduction

The new result establishes a fixed geometric four-comparator construction with one forward depth and a native five-phase reverse rule. It does not establish arbitrary prime selection beyond the stated three targets, nor clearance outside the sixteen named guards, and does not imply that the large depths are fast to execute. The distinction between a fixed geometric word and a fixed three-factor exponent law is essential.

From the verification directory with Python 3, NumPy and SymPy:

    OPENBLAS_NUM_THREADS=1 python m049_audit.py > m049_audit_results.json

Prior verification modules are unmodified. [Audit source](verification/m049_audit.py) · [Exact certificates](verification/m049_audit_results.json).

