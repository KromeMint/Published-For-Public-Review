# Independent prime valence and shared native recovery

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
Specialist mathematics preprint M046 · 18 December 2026 · Version 1.0  
AI-assisted mathematical development and exact computational audit.

## Abstract

M045 obtained arbitrary 13-primary depth while keeping 29 clear. Here the same fixed native comparative word realizes **every ordered pair of nonnegative 13- and 29-primary valuations**, independently. Four base phases have different residual multiplicities; the active blocks admit one-dimensional equivariant lifting, and the Chinese remainder theorem combines their exact stopping digits. All seventeen other primes between 7 and 79 can be held clear indefinitely under the prescribed depth schedules. A single set of six additional native coordinates, together with forty cycle-root coordinates, recovers the full input over either target local ring and their Chinese-remainder products. An additional 11-primary single-target pilot holds both previous targets and the other sixteen guard primes clear. The proof concerns integer comparative words and exact local Smith invariants; no asymptotic computational acceleration or physical memory claim is made.

## 1. Fixed word and coordinates

Retain the word of [M042](M042_Ordered_Comparative_Words_and_Cycle_Interface_Obstructions.md) and [M045](M045_Guarded_13_Adic_Depth_Lifting_and_Prime_Decoupling.md). In the regular 120-state carrier of $2I\cong SL(2,5)$, let $D_g=P_g-I$ for the left-regular permutation $P_g$. Set
$$
 a=\begin{pmatrix}3&1\\2&1\end{pmatrix},\quad
 b=\begin{pmatrix}4&0\\2&4\end{pmatrix},\quad
 c=\begin{pmatrix}4&4\\1&0\end{pmatrix},\qquad
 M(r)=D_cD_b^rD_a,\quad r\ge1 .
$$
The orders are $(3,10,3)$; the lexicographically sorted determinant-one matrix labels are $(77,97,116)$, and the corresponding exact golden quaternion enumeration labels are $(20,89,7)$, all zero based.

Each of the two outer actions has forty cycles of length three. The input quotient by the forty cycle constants uses root-zero representatives; the output restriction uses nonroot coordinates of the integral cycle-sum-zero image of $D_c$. Take the least sorted state index as each cycle root; order cycles by root and nonroot states in cycle order. This gives the integral $80\times80$ transfer $T(r)$, whose Smith factors are those of the nonfree part of the full word. The forty free directions are always present. Rank 80 modulo any prime ensures rational rank 80. No change of generators is used between phases.

## 2. Independent exact stopping theorem

For a finite target set $\mathcal P$ of odd primes not dividing the middle action order, let $d_p$ be the augmentation period of the middle comparator modulo $p$. Choose $L$ divisible by every $d_p$ and a positive base $r_0$. For each target $p$, assume either:

- **clear:** $T(r_0)$ has full rank modulo $p$; or
- **active:** $T(r_0)$ has defect $h_p>0$ modulo $p$, and satisfies the M045 equivariant lifting hypotheses for $L$ (one-dimensional residual intertwiner space, invertible normalized Schur derivative).

Assume rational rank stays full in this progression. Then for every combination of positive requested exponents $e_p$ for the active primes, and exponent zero for the clear primes, there exists a nonnegative $s$ such that $r=r_0+Ls$ realizes all the prescribed exponents exactly.

**Proof.** For a clear target the reduction stays fixed along the entire phase. For an active target form the Schur complement $S_p(r)=D-CA^{-1}B$ of a fixed unit pivot block of size $80-h_p$. By the M045 lemma there exists a unique $\theta_p\in\mathbb Z_p$ satisfying
$$
 S_p(r_0+Ls)\equiv0\bmod p^k
 \iff s\equiv\theta_p\bmod p^{k-1}.
$$
Indeed, at each depth of precision the normalized obstruction is equivariant, hence is a scalar multiple of the invertible derivative $J_p$. A binomial expansion of the middle augmentation action gives
$$
 S_p(r+Lp^{k-1}t)\equiv S_p(r)+p^ktJ_p\bmod p^{k+1}.
$$
The unique canceling digit extends the lift, and every other digit stops all residual factors exactly at valuation $k$. Thus the active factors have common valuation $1+v_p(s-\theta_p)$.

For $e_p\ge1$, let $t_1,t_2,\ldots$ be the least-significant-first digits of $\theta_p$. Set
$$
 s_p=\sum_{i=1}^{e_p-1} t_i p^{i-1}+u_p p^{e_p-1},
 \qquad u_p\in\{0,\ldots,p-1\}\setminus\{t_{e_p}\}.
$$
Impose $s\equiv s_p\bmod p^{e_p}$. For a clear prime impose $s\equiv0\bmod p$ (a convenient choice, not necessary for its own clearance). The moduli are pairwise coprime. CRT produces a unique least nonnegative representative $s$ below $\prod_{p\in\mathcal P}p^{\max(1,e_p)}$. This proves independent exact stopping, with spectrum at an active prime
$$
 0^{[80-h_p]},\ e_p^{[h_p]},\ \text{40 free entries}.
$$
Here zero denotes unit valuation and brackets denote multiplicity, not an integer Smith factor equal to zero. Clear primes have 80 unit factors and 40 free entries. QED.

### Finite guards

For a guard prime $q$ not in $\mathcal P$, the reduction along the progression depends only on $s\bmod m_q$, where
$$
 m_q=d_q/\gcd(d_q,L).
$$
If $m_q$ divides the squarefree product of the target primes, guard clearance can be established by a finite set of first-digit tests. Choose the stopping digit $u_p=0$ if the next lifting digit is nonzero, and $u_p=1$ otherwise. Provided each active root has nonzero first digit $t_1$, the possible first digits of the selected $s$ are exactly contained in $\{0,t_1\}$ at that active prime, and $\{0\}$ at a clear prime. Test every combination projected onto the prime divisors of $m_q$; if every resulting reduction has rank 80, all scheduled higher lifts preserve clearance. This is a sufficient condition, not a proof of clearance for arbitrary unscheduled depths. Guards with higher prime-power residual periods would require longer prefix checks.

## 3. A four-mode certificate

Take $\mathcal P=\{13,29\}$ and guard every other prime $q$ with $7\le q\le79$. The exact augmentation periods $d_q$ are calculated using the identity
$$
 (x-1)^{d_q}=1-\frac1{10}\sum_{j=0}^9 x^j
 \quad\text{in }\mathbb F_q[x]/(x^{10}-1).
$$
The right hand side is the augmentation projector. Starting from the finite-field order bound, remove prime factors whenever exact cyclic polynomial powering preserves the identity (M045). The certified periods are:

| q | d_q | q | d_q |
|---:|---:|---:|---:|
|7|480|11|10|
|13|1680|17|2880|
|19|180|23|5280|
|29|280|31|30|
|37|13680|41|40|
|43|18480|47|7360|
|53|28080|59|580|
|61|60|67|44880|
|71|70|73|53280|
|79|780|||

Let $L=182867509440$, the lcm of the two target periods and the target-prime-free parts of the guard periods. It is coprime to 13 and 29. Four phases cover every pair of activation indicators:

| 13 active | 29 active | Base $r_0$ | Defect at 13 | Defect at 29 | First digit at 13 | First digit at 29 |
|---|---|---:|---:|---:|---:|---:|
| no | no | 2 | 0 | 0 | — | — |
| yes | no | 1 | 6 | 0 | 4 | — |
| no | yes | 65 | 0 | 4 | — | 25 |
| yes | yes | 20 | 4 | 6 | 1 | 22 |

All active residual symmetry certificates are computed using right multipliers $a,b,c$ commuting with the left comparator word. In the fixed pivot coordinates the residual kernel and cokernel action matrices are $H_{\mathrm{in}},H_{\mathrm{out}}$. Vectorize $U H_{\mathrm{in}}-H_{\mathrm{out}}U=0$ for all three generators. Exact modular elimination gives:

| Base | Prime | Defect $h$ | Rank of intertwiner equations | Rank of $J$ |
|---:|---:|---:|---:|---:|
|1|13|6|35|6|
|65|29|4|15|4|
|20|13|4|15|4|
|20|29|6|35|6|

Thus each intertwiner space has dimension one and each derivative is invertible. The auditor records pivot orders, action matrices, initial normalized obstructions, derivatives, and twelve lifting digits for each active phase. All are calculated from exact permutations and modular elimination. In particular 31 is clear in all four bases and $d_{31}=30$ divides $L$; rational rank is consequently 80 throughout each phase.

For fourteen guards the period divides $L$. The remaining residual periods are $m_{53}=m_{79}=13$ and $m_{59}=29$. The first-digit checks give clearance at every listed pair of residues:
- base 2: zero at both targets;
- base 1: 13 residues 0 or 4, 29 residue 0;
- base 65: 13 residue 0, 29 residues 0 or 25;
- base 20: 13 residues 0 or 1, 29 residues 0 or 22.

Therefore, for arbitrary $e_{13},e_{29}\ge0$, choose the base with the appropriate activation indicators and apply Section 2. There is an exact depth
$$
 1\le r\le r_0+L\big(13^{\max(1,e_{13})}29^{\max(1,e_{29})}-1\big)
$$
at which the indicated active multiplicities have precisely the requested positive valuations, each inactive target is clear, and all seventeen guard primes are clear. This is an infinite family theorem from finite certificates; the multiplicities depend on the mode, and the proof does not claim clearance of primes outside the stated range.

## 4. Shared native readouts and independent ambiguities

Let $C=\{74,75,76,77,78,79\}$ in the nonroot input coordinate order of Section 1. Its physical carrier labels in the sorted group enumeration are $(96,94,85,101,90,116)$; in the golden enumeration they are $(85,39,53,38,73,7)$. These six coordinates are fixed throughout the entire four-mode family.

For every active phase and prime, the base residual kernel has basis
$$
 K=\begin{pmatrix}-\bar A^{-1}\bar B\\I_{h_p}\end{pmatrix}
$$
in its pivot order. The certificate verifies $\operatorname{rank}(K|_C)=h_p$. Let $E_C$ be restriction to those coordinates. Then $\begin{pmatrix}T\\E_C\end{pmatrix}$ has column rank 80 mod $p$. Its unit 80-row minor remains a unit at every precision because the phase's mod-$p$ transfer is fixed. Consequently, given the original word output and the forty cycle-root input values, the same six additional input-coordinate values suffice to recover the entire input modulo every $p^k$ at active targets. The actual nonroot quotient values are obtained by subtracting the corresponding root values. At clear targets and guarded primes the forty baseline roots alone suffice. Six extra readouts are necessary in a mode having defect six if each readout is a scalar linear coordinate over the residue field; the universal 46-readout scheme is sharp in this sense. For defect-four-only mode, the last four nonroot coordinates already suffice.

There is also an exact parameterization without the extra anchors. For an active exponent $e$ and modulus $p^k$, let $V=\binom{-A^{-1}B}{I_h}$ in the fixed pivot order (using arithmetic mod $p^k$). The root-anchored kernel is precisely
$$
 \delta x=p^{\max(0,k-e)} V\alpha,\qquad
 \alpha\in(\mathbb Z/p^{\min(k,e)}\mathbb Z)^h .
$$
This follows by eliminating the unit pivot block and using $S=p^e U$ with $U$ a unit over $\mathbb Z_p$. Free cycle-root values have been fixed. For a known CRT modulus made of target and guard prime powers, the local ambiguities lift independently, so their total number is
$$
 \prod_{\text{active }p}p^{h_p\min(k_p,e_p)}.
$$
The same six readout positions recover the composite input by CRT from local reconstructions. This statement assumes the modulus factorization is given; it does not give a general factorization algorithm.

## 5. Exact experiments

The complete audit, using the exact permutation word rather than real eigenvalue approximations, passed:

- 19 period certificates, 5 symmetry/derivative/shared-anchor certificates (including the pilot), and 60 exact successive lifting steps;
- all 25 exponent pairs in the grid 0 through 4 and seven additional pairs involving higher exponents, for 32 schedules, 64 direct local Smith or rank checks, and 544 scheduled guard rank checks;
- 93 guard-prefix rank certificates across the four modes and pilot;
- 10 direct Smith or rank checks and 9 coordinate recovery trials using the exact golden quaternion carrier;
- 6 composite full-state round trips and kernel-write trials, with 18 local coordinate recoveries and 12 independently injected active local ambiguities.

For example, $e_{13}=e_{29}=12$ is attained at
$$
 r=797930192253139513426926430581463502241620.
$$
Both local spectra and all seventeen guards were checked directly. This deliberately large integer is a certificate of exact simultaneous stopping, not a practical latency measure. For the composite trial take $e_{13}=2,e_{29}=3$, at depth $129369253818309140$, and modulus $13^4 29^5 11^2=70884090117269$. The local ambiguity injections leave the word output unchanged and leave the guarded 11-component unaltered; all six original full vectors were recovered with the shared anchors. Random trial input generation uses a fixed seed for reproducibility; exact algebra, not random sampling, proves the general claims.

## 6. Third-prime pilot and open extension

The same fixed word has an 11-primary gate at base 66 with defect four. For step $L'=16624319040$ (coprime to $11\cdot13\cdot29$), the intertwiner-equation rank is 15, the derivative rank is four, and the first 11-adic lift digit is 3. Fix $s\equiv0\bmod13$ and $s\equiv0\bmod29$ while choosing an exact 11-adic stopping residue by CRT. The periods of 13 and 29 divide $L'$, and both are clear at base 66. All remaining residual guard periods divide $11\cdot13\cdot29$; prefix tests establish clearance for both possible 11 digits (0 or 3) and fixed zero digits at 13 and 29. Thus for every positive desired 11 valuation the four nonunit factors have that exact valuation and all eighteen other primes in the range 7 through 79 remain clear. Direct checks at exponents 1, 2, 3, 6 and 12, with 90 additional guard checks, passed. The same six additional coordinate positions also pass the kernel restriction certificate for the 11-primary pilot.

This extends the collection of single-prime gates. It does **not** yet establish every triple of independent valuations at 11, 13 and 29, nor that an arbitrary prime set admits analogous certificates. Those are distinct research problems. M046's new fully independent result is the two-target four-mode family with finite guard clearance and common readout coordinates.

## Reproduction

From the repository's verification directory, run the following with Python 3, NumPy and SymPy:

    OPENBLAS_NUM_THREADS=1 python m046_audit.py > m046_audit_results.json

The script uses the previously published M040–M045 verification modules and does not alter them. [Audit source](verification/m046_audit.py) · [Exact certificates and results](verification/m046_audit_results.json).

