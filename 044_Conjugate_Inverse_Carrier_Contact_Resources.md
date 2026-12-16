# Conjugate and inverse carrier transport: contact rank and independent coefficient resources

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
Public-review preprint 044 · Version 1.0 · 16 December 2026

**Status:** Exact geometric transport and resource audit, with a conditional two-bank recovery interface. AI-assisted preparation; not peer reviewed.

## Abstract

The joint displacement bound of preprint 043 requires four independent regular-orbit coefficients to protect a four-real-dimensional logical state. The historical conjugate bank is a natural candidate, but a conjugated geometric view does not by itself supply an independent coefficient bank. We distinguish geometric intertwining, simultaneous equality contacts and independent writable coefficients. For the fixed native clock and orthogonal exchange, the native and naked golden-conjugate carriers have 24 common vertices, six per signed clock orbit. No orthogonal pair is simultaneously in the common vertex set. Inverse transport likewise intertwines the native clock with a positive forward clock in the inverse chart. These are exact geometric relationships, not evidence of additional independent memory or coherent physical transfers.

## 1. Historical source and independent resources

The December 14 Math record IAM_DOUBLED_TRIPLET_CONJUGATE_BANK_V1 explicitly simulated independent native and conjugate plate fields, with reciprocal swaps restricted to coincident ordered histories. It distinguished its independent payload arrays from golden field conjugation, which is involutive and not an extra memory bit. It also did not claim physical scalar seam eligibility. The December 13 concurrent-overlap study established covariance and contact counts for relative inner rotations, a different overlap model from the naked field conjugation considered here.

We retain those distinctions. A second geometric chart indexed by the first chart is not a second independently writable field. If a real coefficient view is a fixed linear function F of the first field x, the combined vector (x,Fx) has real dimension at most that of x. The same holds for any number of such linear views. Permutation relabelings and inverse-coordinate charts on the label coefficients are such views. Golden conjugation on coefficients in Q(phi), if chosen, is rational-linear and not real-linear on arbitrary real coefficients; its two embeddings must not be mistaken for independently selectable arbitrary real fields. The following resource model instead explicitly assigns independent real coefficients to the two geometry banks, consistent with the historical independent-field simulation.

## 2. Forward conjugate and inverse transport

Let Q=2I, g=(-phi,0,1,phi-1)/2 and h=(1,1,1,1)/2, T(q)=gqh. Define the naked conjugate geometry by coordinatewise sigma(phi)=1-phi, and the inverse geometry by iota(q)=q^-1. The exact identities are

$$
\sigma(Tq)=\sigma(g)\sigma(q)\sigma(h),\qquad
\iota(Tq)=h^{-1}\iota(q)g^{-1}.
$$

Thus each chart has a forward clock which is intertwined with the original T. In particular the inverse chart is not reverse chronological evolution: the order of the left and right factors changes and their inverses are used in the new forward operation. Define its orthogonal exchange by conjugating the map O through the corresponding chart. It still commutes with the chart's forward clock and is an involution. Consequently the abstract group L=C30×C2 acts with the same two regular orbits on each separately indexed bank.

This is a statement about label permutations and geometry, not a qualification of a contact gate. For corresponding labels, a coordinatewise equal inverse view occurs only at q=±1, since a unit quaternion equal to its inverse squares to one. As sets the inverse geometry and original Q are identical; equality of corresponding labels is much more restrictive than equality of the sets.

## 3. Exact conjugate contact section

The naked conjugate embedding intersects Q at the 24 rational units H (the binary tetrahedral subgroup). To see this from the three native vertex families, the rational axes and half-unit coordinates give 8+16 vertices. The remaining golden coordinate family is sent to the opposite permutation parity family by conjugation, so none of its vertices coincides with Q. Each of the 24 rational points is fixed by sigma. The order-six h lies in H and the order-five g does not. The five left cosets g^j H are distinct, since no nonidentity power of g lies in H; their total size is 120.

Use the original fixed anchors r0=-1 and r1=-j, and the four orbit anchors a_(p,d)=O^d r_p of 024. At tick n,

$$q=g^n a_{p,d}h^n.$$

Because h belongs to H, q belongs to H if and only if a_(p,d) belongs to g^-n H. The five-coset partition determines one residue f=n mod 5 for each orbit. The exact computed sections are

| Component p | Orthogonal bit d | Rational-contact residue f | Contacts in 30 ticks |
|---|---|---|---:|
| 0 | 0 | 0 | 6 |
| 0 | 1 | 2 | 6 |
| 1 | 0 | 0 | 6 |
| 1 | 1 | 1 | 6 |

These values come from the actual orthogonal involution construction, not arbitrary contact masks. For the fixed n and p, O exchanges d while preserving n. The two corresponding residues differ for both p values, so no q and O(q) are simultaneously rational. In particular an interface requiring both orthogonal partners to be equal across the two banks at one common tick cannot operate under this contact condition.

This is a negative control for a proposed simultaneous contact, not a claim that all sequential transfer or interstation ledger access is impossible. A common coordinate is itself only a geometric contact candidate; directed scalar arms and actual chronological eligibility remain separate. For example, the older rational phase-anchor record requires more than pose coincidence for a literal scalar seam.

## 4. Consequences for the joint-displacement code

Preprint 043 requires at least four regular orbits for a four-real-dimensional code satisfying its real scalar-compression criterion for all L errors. Two independently writable native/conjugate banks with the above corresponding chart actions supply four orbits. Store four real logical coefficients at a common abstract launch address (n,d)=(0,0), one coefficient per bank/component pair. Under the same abstract displacement g0 in both banks, they move to the same abstract station while preserving all four values. The sixty common-displacement error spaces are pairwise orthogonal and exhaust 240 real coordinates. The station syndrome and inverse common word recover the data.

The logical complex structure here is an assigned fixed pairing of those four protected real orbit coefficients, not the e tick bit of the earlier single-bank encoding. The paired fields must be accessible independently and coherently. A shared station read must not distinguish the four individual logical amplitudes. This construction does not prove those conditions are physically available at the restricted geometric contacts of section 3. If one bank is simply a fixed relabeling of the other, the four independent coefficients are not supplied.

The next paper distinguishes this common-displacement model from independently slipping banks.

## 5. Verification and provenance

The companion [checker](Quantum_Verification/verify_044_045.js) reconstructs the four native signed clock orbits using exact doubled golden quaternions. It verifies the 120 labels, the 24 common vertices, all four rational-contact residues, zero simultaneously rational orthogonal pairs, the two corresponding inverse fixed points, and 240 conjugate/inverse clock covariance comparisons. Fresh execution on 16 December 2026 passed these exact checks.

Sources within the author's Math repository: Research_2026-12-13/IAM_CONCURRENT_OVERLAP_CLOCK_REGISTRATION.md; Research_2026-12-14/IAM_DOUBLED_TRIPLET_CONJUGATE_BANK_V1.md; Research_2026-12-14/IAM_DOUBLED_TRIPLET_RATIONAL_PHASE_ANCHOR.md. Earlier independent six-plate simulation is historical software evidence, not a new run in this publication.

Related: [024](024_Native_Quantum_Subsystems_and_Orthogonal_Phase.md), [036](036_Native_Five_Logical_Bit_Address_Block.md), [043](043_Joint_Clock_Orthogonal_Recovery_Bound.md), [045](045_Independent_Bank_Displacements_and_Invariant_Encoding.md).
