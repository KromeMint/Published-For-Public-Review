# Five-window conjugate-contact logical gates and the intermediate protection obstruction

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 046 · Version 1.0 · 16 December 2026

**Status:** Exact algebraic contact-mask schedule in the independently writable two-bank model of 044–045. AI-assisted preparation; not peer reviewed. No physical contact gate is claimed.

## Abstract

We construct an exact five-window logical phase gate on the maximal invariant encoding of preprint 045 using only the rational coincidence masks derived in 044, assuming a signed pair exchange is permitted at a coincidence. A common forward tick between windows moves every coefficient through precisely one active contact. The five-window gate returns the entire state to the invariant subspace, but intermediate states necessarily leave it. For a signed quarter-turn across the banks, the fractional norm outside the protected space is exactly 8/25, 12/25, 12/25, 8/25, and zero after successive windows, independently of the logical input. An explicit independent-slip counterexample shows that final recovery of invariance is not fault tolerance during the gate. A general support obstruction explains why no single sparse contact operation can enact a nontrivial logical gate while preserving the entire maximal invariant space.

## 1. Bank and phase convention

Retain the two independently writable native and conjugate coefficient banks of 044–045, each with 120 real labels (p,d,n), where p,d are binary and n modulo 30. Their forward clocks are intertwined by golden conjugation. Write the four logical real coordinates in the order (p=0 native, p=0 conjugate, p=1 native, p=1 conjugate), interpreting each pair as a complex logical amplitude. This is an explicit alternative complex structure pairing the two independent banks; it is not the old e bit, nor a deterministic conjugate view of the same coefficients.

Let C(v) place each of these four values uniformly over its sixty-position orbit. Then C^T C=60I and the invariant-space projector is P=CC^T/60. The common logical phase structure on each bank pair is J(x,y)=(-y,x).

The corresponding geometric vertices coincide across banks exactly when n mod 5 equals the section residue c(p,d) of 044:

$$c(0,0)=c(1,0)=0,\quad c(0,1)=2,\quad c(1,1)=1.$$

There are six contacts per (p,d) orbit, twelve per p and twenty-four paired contacts total. They cover one fifth of each sixty-position component. Coordinate equality is only a geometric contact candidate; signed scalar arms, coherent availability, synchronization and physical writes have not been established.

## 2. One contact operation

At every contact for logical component p, suppose an available signed pair exchange acts on the corresponding native/conjugate coefficients by R_p=(-1)^p J. At all noncontacts the identity acts. This defines a real signed permutation S_0 of the 240 coefficient labels. It is orthogonal and complex-linear in the declared bank-pair convention. Its signs are chosen to give opposite phase shifts on the two logical amplitudes. We do not infer this gate from equality of vertices alone.

Let W advance both banks by one forward native clock tick, and define S_j=W^-j S_0 W^j. This is the contact operation expressed in the moving initial chart: it acts on a pair with (n+j) mod 5=c(p,d). The negative power is a finite positive complementary word, but the physical schedule below uses only forward W advances.

For j=0,1,2,3,4 these contact masks are pairwise disjoint and cover every corresponding pair. Therefore all five S_j commute, and their product equals the uniform logical quarter-turn R=diag(J,-J) at every station.

## 3. Five-window schedule

**Theorem 1.** The five-stage word (W S_0)^5 acts on the invariant code as C(v)→C(Rv).

Proof. Moving the W factors left gives (W S_0)^5=W^5 S_4 S_3 S_2 S_1 S_0. Each pair is acted on once by the corresponding R_p, so the product sends C(v) to C(Rv). The final W^5 fixes every uniform orbit vector. QED.

Thus a proposed contact gate at the same fixed geometric coincidence mask, followed by one forward tick, can be repeated five times to implement the complete logical operation. This is a finite schedule in the contact-mask model, not proof that each contact is a physically eligible seam. Under the restriction of at most one pair exchange per contact per window, five is also the minimum number of windows needed for this uniform operation on every pair: there are 120 corresponding pairs and only 24 contacts per window. The schedule attains this count.

## 4. Intermediate leakage

Let v≠0 and after k windows remove the common clock permutation from the description. A fraction a=k/5 of each orbit has been acted on by R_p and the rest still carries v. Its orbit mean is

$$v_k=(1-a)v+aRv.$$

The total squared norm remains 60||v||². The invariant projection is C(v_k). As R^T=-R and R^T R=I, the inner product v^T Rv vanishes. Hence

$$
\frac{\|(I-P)x_k\|^2}{\|x_k\|^2}
=1-[(1-a)^2+a^2]
=2a(1-a).
$$

This is exact for every nonzero real logical input. Common clock transport leaves P unchanged, so the same fraction holds in the live chart.

| Completed windows | Fraction of norm squared outside invariant code |
|---:|---:|
|0|0|
|1|8/25|
|2|12/25|
|3|12/25|
|4|8/25|
|5|0|

Here leakage means departure from the four-dimensional invariant subspace, not necessarily departure from the 240-label carrier. By 045 any four-real-dimensional code satisfying the full independent displacement scalar-compression criterion must equal the invariant subspace. Thus an intermediate four-dimensional image of the code with nonzero leakage does not satisfy that full criterion.

**Negative control.** Start with logical v=(1,0,0,0), apply S_0, slip only the conjugate bank by one T tick, then apply S_1,...,S_4 in the initial chart without adjusting the schedule. The resulting orbit sums are (-12,48,0,0), squared norm sixty, and overlap 48 with the ideal C(0,1,0,0) of squared norm sixty. The final invariant projection has squared-norm fraction 2448/3600=17/25, not one; even the projected ray is not the intended logical ray. This is one explicit counterexample, not an exhaustive slip census or a fault probability.

## 5. Sparse support obstruction

**Theorem 2.** Let a linear operation M be identity on at least one output coordinate in each of the four invariant orbits, in the sense that those output rows equal the corresponding identity rows. If M maps the full invariant subspace into itself, then its restriction to that subspace is the identity.

Proof. For input C(v), the untouched output coordinate in orbit j remains v_j. If the output is invariant it has a uniform value w_j on that entire orbit. The untouched coordinate forces w_j=v_j for all four j. Therefore MC(v)=C(v). QED.

The same result applies to a continuous path of local gates whenever at each instant the full transformation has such untouched output coordinates. It does not rule out continuous Hamiltonian control supported on the whole invariant orbit or extra resources. In particular a sparse contact window cannot itself be a nontrivial protected logical gate on this maximal code. Returning to the protected subspace after a complete sweep is different from remaining in it throughout the sweep.

## 6. Verification and scope

The [exact integer checker](Quantum_Verification/verify_046_047.js) constructs all 240 labels and the four masks c(p,d), applies the signed contact operation and both the moving-chart and forward-clock schedules. It checks the five intermediate norm and orbit-sum identities on four real basis inputs and one mixed complex test vector (25 sweep checks), five complete forward-clock schedules, and the explicit independent-slip counterexample. Fresh execution on 16 December 2026 passed. The geometry of the contact masks was independently reconstructed from quaternion coordinates in 044; the new checker reuses that established census.

The assumed gate and the actual physical contact interface remain separate. No hardware timing, coherent port, full scalar seam or physical quantum fault-tolerance claim is made. The next paper gives a different invariant-space comparative using the same masks and an explicitly assumed coherent sum or projected measurement.

Related: [044](044_Conjugate_Inverse_Carrier_Contact_Resources.md), [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md), [047](047_Contact_Comparative_Invariant_Phase_Gate.md).
