# Golden boost holonomy and icosahedral rotational nonclosure

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**
Specialist mathematics preprint M036 · 15 December 2026 · Version 1.0

## Abstract

We extend the exact longitudinal Lorentz realization of M035 to noncollinear boosts directed along the twelve oriented fivefold axes of the icosahedral geometry. The standard spinor polar decomposition gives an exact Wigner rotor after two golden boosts. For distinct nonopposite icosahedral directions the two possible dot products are ±1/sqrt(5). We calculate the exact quadratic traces of the resulting spatial rotations, prove that neither is an algebraic integer, and hence show that each has infinite order. A compensating pure boost closes the rest-velocity loop while leaving this rotation. Repeating such a compensated loop generates a dense circle of orientations; allowing two nonparallel loop axes generates a dense subgroup of SO(3). Nevertheless the vector transformations can be computed exactly in Q(sqrt(5)) in scaled spatial coordinates. These statements use established special-relativistic kinematics; the contribution is the specific golden and icosahedral specialization and its exact nonclosure certificates. The twelve directions are the ordinary fivefold axes, not an identification of these directions with all 120 carrier vertices. An exact symbolic and independent numerical audit is included.

## 1. Conventions and inherited golden kinematics

Put phi=(1+sqrt(5))/2, eta=log(phi), beta=tanh(eta)=1/sqrt(5), gamma=cosh(eta)=sqrt(5)/2. Thus gamma*beta=1/2. M035 obtains this active-boost convention from the null-coordinate scaling U->phi U, V->phi^(-1)V. We now choose oriented spatial unit vectors n and allow standard pure boosts of that rapidity in their directions.

Write a Minkowski vector as a complex quaternion X=T+i x, where T=ct, x is a pure real quaternion, and i is a central complex unit distinct from the three Hamilton quaternion units. For real pure quaternions u,v, the Hamilton product is uv=-u·v+u×v. The dagger operation is complex conjugation followed by quaternion conjugation. Thus X is Hermitian and its quaternion norm is T^2-|x|^2.

Put c0=cosh(eta/2), s0=sinh(eta/2). The Hermitian spinor B(n)=c0+i s0 n has quaternion norm one. The action X->B X B^dagger implements the standard active pure Lorentz boost: along n it mixes T and x_parallel with off-diagonal coefficient sinh(eta), and leaves transverse coordinates fixed. A real unit quaternion R acts by X->R X R^(-1), fixing T and performing the usual spatial rotation. This convention fixes all signs below. The polar decomposition of products of boosts and the Wigner rotation are classical, not claimed as new physics.

## 2. Theorem 1 — Golden two-boost rotor

Let n1,n2 be unit directions, d=n1·n2, and apply B(n1) first and B(n2) second. Define

    t=tanh(eta/2)=phi^(-3)=sqrt(5)-2,
    A=1+t^2 d,
    w=t^2(n1×n2).

Then the polar decomposition of the product is B(n2) B(n1)=H R, where H is the unique positive Hermitian determinant-one spinor, and

    R=(A+w)/sqrt(A^2+w·w).

Proof. Divide the product by the positive scalar c0^2. The result is

    A+w+i t(n1+n2).

This follows from the Hamilton product identity, in particular the reversal of the cross product when multiplying n2 n1. Since A>0, the real quaternion A+w normalizes to R. Its vector part is perpendicular to n1+n2. On multiplication by R^(-1), the real part becomes the positive scalar sqrt(A^2+w·w), and the central-imaginary part remains a pure quaternion since its scalar component is proportional to (n1+n2)·w=0. Hence H is Hermitian with positive scalar part. Its determinant (quaternion norm) is one, implying its two Hermitian eigenvalues are positive reciprocals. This is the positive polar factor. QED.

For nonparallel directions the spatial rotation axis is n1×n2 in the stipulated active convention, and its angle Omega in (0,pi) satisfies

    tan(Omega/2)=t^2 sqrt(1-d^2)/(1+t^2 d),
    2 cos(Omega)=2(A^2-w·w)/(A^2+w·w).

The same formula gives zero angle for parallel or antiparallel directions. Reversing the order of the two boosts inverts R: A is unchanged and w changes sign. This does not assert that the whole boost product is inverted.

Applying the product to the unit rest four-vector gives temporal component

    Gamma=gamma^2(1+beta^2 d)=(5+d)/4.

The positive factor H is the pure boost sending the rest vector to that final four-velocity. Thus applying its inverse after the two initial boosts closes the velocity loop and leaves exactly R. In spacetime this is a three-boost orientation holonomy; it closes the four-velocity, not necessarily the spacetime position. The closing boost generally has a different rapidity from eta and is not claimed to be a single golden tick.

## 3. Theorem 2 — Icosahedral angles have infinite rotational order

Use the twelve vectors

    (0,±1,±phi), (±phi,0,±1), (±1,±phi,0)

divided by sqrt(phi+2). These are the standard oriented vertices of a regular icosahedron, equivalently its six unoriented fivefold axes. They are compatible with the icosahedral rotation geometry of the IAM but are not here identified with the full 600-cell or every carrier clock direction.

Their nonparallel, nonopposite normalized dot products are d=+1/sqrt(5) and d=-1/sqrt(5). Direct substitution into the trace formula of Theorem 1 gives

    d=+1/sqrt(5): z=2 cos(Omega)=(160+378 sqrt(5))/505,
    d=-1/sqrt(5): z=2 cos(Omega)=(240+342 sqrt(5))/505.

The respective primitive irreducible integer polynomials of z are

    505 z^2-320 z-1364,
    505 z^2-480 z-1044.

For comparison at orthogonal directions d=0 the trace is 8 sqrt(5)/9 with primitive irreducible polynomial 81 z^2-320. Each polynomial is obtained by taking the conjugate in Q(sqrt(5)), multiplying, and clearing denominators; irreducibility follows from the nonzero irrational coefficient. None is monic. By the algebraic-integer criterion for primitive minimal polynomials, none of the three traces is an algebraic integer.

If Omega/(2 pi) were rational, exp(i Omega) would be a root of unity and its sum with its inverse, z, would be an algebraic integer. This is impossible. Therefore every such rotation has infinite order, including in its spinor lift. This is an exact obstruction to finite rotational closure, independent of any numerical tolerance. QED.

The angles in degrees (for interpretation only) are about 5.5685070528, 5.8526792222 and 6.3793702084 respectively. For the twelve oriented icosahedral directions there are 144 ordered pairs: 12 identical, 12 opposite, 60 with each of the two nontrivial dot products. Thus 120 ordered pairs give infinite-order holonomies under the stated compensation procedure.

## 4. Corollary — Finite carrier and continuous orientation

For each nontrivial compensated loop in Theorem 2, the rotations obtained by repetition are dense in the circle subgroup about its fixed axis: this is the ordinary density theorem for integer multiples of an irrational angle modulo 2 pi.

The compensated loop family also contains nonparallel axes. For instance, fixing n1 proportional to (0,-1,-phi), take n2 proportional to (-phi,0,-1) and then (phi,0,-1). The two cross products are nonzero and nonparallel. The closed subgroup of SO(3) generated by these loops contains the full circle subgroups about both axes. Their infinitesimal generators and their bracket span so(3), so by the closed subgroup theorem the closed subgroup is all of the connected group SO(3). Thus the compensated holonomy group is dense in SO(3).

In particular a fixed finite rotation group such as A5 (or its binary icosahedral spin cover) cannot contain all of these rotations. The finite direction set can select the boost axes without requiring every accumulated physical orientation to be another member of the finite set.

This is a geometric distinction with practical consequences for any proposed relativistic carrier: a finite selection of boost directions is not the same as a finite set of allowed frame orientations. One must represent accumulated orientations separately, or identify a different physically admissible action or compensation law. The result is not a density proof for the group generated by golden one-tick boosts alone, because the compensating boosts used here are not restricted to one golden tick. Nor is it a claim of chaotic dynamics, observed particle motion, or curvature of spacetime: Wigner rotation already occurs in flat special relativity.

## 5. Theorem 3 — Exact golden-field vector arithmetic

Let K=Q(sqrt(5)) and L=phi+2. Write an icosahedral direction as n=p/sqrt(L), with p one of the twelve unnormalized vectors above. Instead of ordinary Cartesian spatial coordinates x, use x=sqrt(L) y. Then the Minkowski form is T^2-L y·y. A single boost in direction p has matrix in K:

    T'=gamma T+(p·y)/2,
    y'=y+(gamma-1)p(p·y)/L + p T/(2L).

This follows by substitution in the ordinary longitudinal boost, using gamma beta=1/2. All entries lie in K and the matrix preserves diag(1,-L,-L,-L). Products of such matrices remain in K.

For the rotation from Theorem 1 we have d=p1·p2/L and w=t^2(p1×p2)/L, so A,w have entries in K. If [w]_x denotes the cross-product matrix w×, the spatial rotation is

    R_vec=I+2(A[w]_x+[w]_x^2)/(A^2+w·w).

This is the standard quaternion vector-action formula with the normalization squared out. Thus the spatial rotation belongs to SO(3,K), even if the normalized spinor itself requires an additional square root. The scaled-coordinate compensating inverse pure boost also lies in K: for the product's rest image (Gamma,y0), its temporal-spatial blocks are -L y0^T and -y0, its temporal entry Gamma, and its spatial block I+L y0 y0^T/(1+Gamma). This follows from Gamma^2-L y0·y0=1.

Hence every vector transformation in this compensated loop and every finite product of such vector transformations has exact golden-field arithmetic. The density result does not require storing a transcendental angle or approximating trigonometric functions. It also does not imply a uniform fixed-width implementation, since denominators and numerator sizes can grow. The result concerns the field K, not closure inside the smaller integer ring Z[phi] or the set of 120 unit icosians.

## 6. Executed verification

The accompanying Python script m036_audit.py was executed on 15 December 2026. It uses SymPy to verify the three primitive minimal polynomials above and the exact dot-product census over all 144 oriented pairs. It independently constructs ordinary 4x4 boosts in NumPy, computes the product's rest image, and explicitly applies its compensating inverse boost. For every pair it compares the resulting rotation with the quaternion formula, checks the Lorentz metric identity, orthogonality of the compensated transformation, and the rest-image temporal component. The maximum absolute residual across these double-precision checks was 1.7763568394002505e-15. Finally two representative pairs, one of each nontrivial dot product, are tested over exact symbolic golden-field arithmetic using the scaled metric and exact inverse compensation. Both symbolic residual matrices vanish identically, and the rest vector is fixed.

    exact ordered dot census:
      1:12, -sqrt(5)/5:60, sqrt(5)/5:60, -1:12
    primitive polynomial checks: 3/3
    independent numerical matrix checks: 144/144
    exact scaled-coordinate matrix representatives: 2/2

The finite-order obstruction and density theorem are proved algebraically; the numerical audit is supplementary and does not establish irrationality by approximation. No physical measurements, timing or fixed-width hardware audit were performed.

## 7. References and scope

* Prime Framework M035, Joint Clock Sectors, Mixed Comparative Ranks, and Golden Lorentz Duality, blob 0b719a7fd0828260dfba2e88fbcf461e9ccb7638. https://github.com/KromeMint/Published-For-Public-Review .
* Visualization of Thomas–Wigner Rotations, Symmetry 9 (2017), 292, https://doi.org/10.3390/sym9120292 . Established pure-boost composition and closed-velocity-loop rotation.
* Wigner Rotations, Quantum Mechanics, https://qm.qft.org/relativistic-qm/wigner-rotations/ . Standard spinor polar decomposition and half-angle method.
* Standard algebraic-integer criterion and closed Lie subgroup theorem; the elementary trace computations and nonclosure arguments are provided here in full.

The Lorentz and Wigner mechanisms are established physics. The particular golden-step and fivefold-axis specialization, trace certificates, and exact field realization are the contributions of this note. Priority for them is not established by the limited literature check. The selection of a golden rapidity and the identification of physical frame coordinates are model inputs; the resulting transformation and its holonomy are exact special-relativistic consequences, not empirical evidence that the entire IAM implements relativistic dynamics.

Standalone AI-assisted mathematical preprint for independent review, not peer reviewed.
