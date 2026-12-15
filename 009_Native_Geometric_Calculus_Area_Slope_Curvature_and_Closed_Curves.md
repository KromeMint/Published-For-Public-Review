# Native Geometric Calculus: Exact Area, Slope, Curvature and Closed-Curve Integration

**Robert Aaron Lee Stewart**  
Prime Framework / Icosian Arithmetic Machine (IAM)  
**Public-review preprint 009 · Version 1.0 · 15 December 2026**

## Abstract

We develop geometric calculus through declared String lineages and their exact comparison operators. For polynomial trajectories the nilpotent forward difference gives a finite logarithm representing the derivative and a finite integration operator with rational coefficients. Together these evaluate oriented swept-area bivectors exactly, including asymmetric, piecewise and self-intersecting curves when the boundary convention is specified. For the representative native H30 quaternion clock, an explicitly chosen continuous phase lift produces two rotation planes with frequencies 17 and 7. Antisymmetry reduces the area-integrand spectrum to five frequencies; a seven-observation native quadrature and a two-endpoint primitive follow. For fixed invertible linear deformations, curvature squared is reconstructed from nine speed observations and thirteen wedge-norm observations, including two fractional ticks that resolve integer-tick aliases. A denominator-cleared Root String hierarchy extends the construction to validated local polynomial differential equations and certified length bounds. Fresh finite-field checks reproduce the polynomial and spectral identities. The established mathematical tools are distinguished from their particular implementation on the IAM carrier. Neither arbitrary continuous interpolation from finite samples nor physical field dynamics is claimed.

## 1. Mathematical setting and the three kinds of calculus

Let $\phi=(1+\sqrt5)/2$, $\psi=1-\phi$ and $R=\mathbb Z[\phi]$. The exact golden pair arithmetic and String definitions are those of preprint 005. Write $E$ for the shift of the independent sample index and $\Delta=E-I$.

Three distinct objects must be identified before a calculation:

1. **Discrete comparative calculus:** differences and sums on the declared indexed String.
2. **Polynomial calculus:** exact differentiation and integration of a polynomial model determined by its full comparative boundary column.
3. **Phase-lifted calculus:** continuous differentiation and integration on a declared lift of native quaternion transport.

The distinction matters because an arbitrary finite sequence cannot determine a unique continuous function. The difference of two interpolants can vanish at every sample and have a nonzero derivative at those samples. Every exact continuous calculation below specifies its function class or its governing equation.

All polynomial denominators are explicit. Results with rational golden coefficients belong to $\mathbb Q(\phi)$; they need not be golden integers. Trigonometric or algebraic phase evaluations may require a larger coefficient field. Exact symbolic expressions and certified enclosures are different output contracts.

## 2. Theorem 1 — Finite logarithmic derivative and Base String area

Let $p(x)$ be a polynomial of degree at most $d$ over a characteristic-zero field. Normalize a panel by $x=a+ht$, with $h\ne0$, and define $f(t)=p(a+ht)$. On this polynomial space the forward shift is $Ef(t)=f(t+1)$, and $\Delta^{d+1}=0$.

**Theorem.** The exact derivative with respect to normalized $t$ is the finite comparative operator

$$
\boxed{\mathscr D=\log(E)=\sum_{k=1}^{d}\frac{(-1)^{k+1}}{k}\Delta^k.}
$$

**Proof.** The ordinary polynomial derivative $D_t$ is nilpotent, so Taylor's formula gives $E=\exp(D_t)$ as a finite operator sum. The formal logarithm and exponential are inverse under composition in the nilpotent algebra. Therefore $D_t=\log(I+\Delta)$. No convergence assumption is required. QED.

In particular, the physical coordinate slope is $p'(a)=h^{-1}(\mathscr D f)(0)$.

Newton's finite expansion gives

$$
f(t)=\sum_{k=0}^{d}\binom tk\Delta^k f(0).
$$

Define rational weights $w_k=\int_0^1\binom tk\,dt$. Their formal generating series follows by integrating the generalized binomial series coefficientwise:

$$
W(z)=\sum_{k\ge0}w_kz^k
=\int_0^1(1+z)^t\,dt=\frac{z}{\log(1+z)}.
$$

The expression is interpreted as a formal series with constant term one; the quotient cancels the common factor $z$. Coefficient multiplication gives

$$
w_0=1,\qquad
w_n=-\sum_{k=1}^{n}\frac{(-1)^k}{k+1}w_{n-k}.
$$

The first weights are $1,1/2,-1/12,1/24,-19/720,3/160,-863/60480$. Thus the exact signed panel integral is

$$
\boxed{\int_a^{a+h}p(x)\,dx=h\sum_{k=0}^dw_k\Delta^kf(0).}
$$

A finite number of terms suffices because the polynomial lineage terminates. One zero observed difference at a single sample is not evidence of this degree bound. When propagating samples, the comparative column itself uses the addition-only update of preprint 005; initial products and rational evaluation weights are separate costs.

For $f(t)=t^3$, the comparative column is $(0,1,6,6)$. The derivative at zero is $1-3+2=0$; the panel integral is $1/2-6/12+6/24=1/4$. This distinguishes the true derivative from the first comparative value one.

For an explicitly parametrized curve $(x(t),y(t))$, its slope $dy/dx=y'(t)/x'(t)$ is defined where $x'(t)\ne0$. At a vertical tangent use the velocity vector rather than forcing a finite scalar slope.

## 3. Theorem 2 — Exact swept-area calculus for declared trajectories

For a piecewise continuously differentiable curve $\gamma:[a,b]\to\mathbb R^m$, define the area bivector

$$
\boxed{\mathcal B(\gamma)=\frac12\int_a^b\gamma\wedge\gamma'\,dt.}
$$

In a coordinate plane $(x,y)$ the component is $\mathcal B_{xy}=\frac12\int(x\,dy-y\,dx)$. Integration by parts gives

$$
\int_a^b y\,dx=\frac{[xy]_a^b}{2}-\mathcal B_{xy}.
$$

For a closed path the endpoint term vanishes. A simple positively oriented planar boundary has its ordinary enclosed area as $\mathcal B_{xy}$; self-intersecting paths instead give winding-weighted signed area. Unsigned lobe area, union area, and a spanning surface area in four dimensions are different quantities.

If $\gamma(t)$ is polynomial of degree $d\ge1$ on a normalized unit panel, then $\gamma\wedge\mathscr D\gamma$ has degree at most $2d-2$: its possible highest term, of degree $2d-1$, is a scalar multiple of the leading vector wedged with itself, which is zero. Consequently the finite Base String operator of section 2 gives

$$
\boxed{\mathcal B=\frac12
[W(\Delta)(\gamma\wedge\log(E)\gamma)](0).}
$$

The logarithm terminates at degree $d$ on the trajectory; the integration weights terminate at degree $2d-2$ on the product. A constant curve gives zero. This formula requires no limiting polygonal approximation.

For an independent power-basis expression $\gamma(t)=\sum_jc_jt^j$,

$$
\mathcal B[a,b]=\frac12
\sum_{k\ge0,\ l\ge1}
\frac{l}{k+l}(c_k\wedge c_l)(b^{k+l}-a^{k+l}).
$$

This follows by termwise polynomial integration and provides a separate comparison calculation.

### Composition, orientation and deformations

Concatenated paths with matching endpoints have additive area bivectors. Reversing a path negates its area. A fixed linear map $L$ gives $\mathcal B(L\gamma)=(\Lambda^2L)\mathcal B(\gamma)$. A translation by $c$ changes the open-path area by $c\wedge(\gamma(b)-\gamma(a))/2$, zero for closed paths.

In particular, scalar multiplication by a golden scale $\lambda=\phi^k>0$ multiplies the area by $\lambda^2$. This is geometric scale covariance, not a physical conservation postulate.

If an open curve is closed by a straight chord from $\gamma(b)$ to $\gamma(a)$, add $\gamma(b)\wedge\gamma(a)/2$. The resulting area is translation invariant. For a discontinuity a connector must be declared; there is no unique filled region specified by the two limiting points alone. Disjoint closed components can be summed without inserting artificial connecting paths.

### Exact examples

| Declared curve | Oriented or unsigned area as specified |
|---|---|
| Asymmetric closed boundary: upper $y=t(1-t)(1+\phi t)$, lower $y=-t(1-t)/2$, $x=t$, $0\le t\le1$, counterclockwise traversal | $1/4+\phi/12$ |
| Cubic graph $y=t(t-1/2)(t-1)$ on $[0,1]$ | Signed integral zero; total absolute lobe area $1/32$ |
| Bow-tie polygon $(0,0),(2,2),(0,2),(2,0)$ | Signed area zero; two lobe areas sum to 2 |
| Two disjoint positively oriented unit squares | Area 2; opposite orientations would cancel |

For the asymmetric boundary, the upper-minus-lower height integral is $(3/2)\int_0^1t(1-t)\,dt+\phi\int_0^1t^2(1-t)\,dt=1/4+\phi/12$. For the crossing cubic, the sign change at $1/2$ makes the two integrals opposite; each absolute integral is $1/64$. These examples distinguish genuine asymmetric integration from an assumption of symmetry.

## 4. Theorem 3 — Exact harmonic and elliptical area

Let a finite harmonic curve be

$$
\gamma(\theta)=c+\sum_{k>0}(u_k\cos k\theta+v_k\sin k\theta).
$$

Orthogonality over a full period cancels all cross-frequency terms. The two terms within the same frequency give $k u_k\wedge v_k$. Therefore

$$
\boxed{\mathcal B[0,2\pi]=\pi\sum_{k>0}k\,u_k\wedge v_k.}
$$

This includes nonsymmetric harmonic curves, not merely circles and ellipses.

An ellipse is the one-frequency case $\gamma=c+u\cos\theta+v\sin\theta$. Its open-arc formula is

$$
\mathcal B[\alpha,\beta]=\frac12
[c\wedge(\gamma(\beta)-\gamma(\alpha))+(\beta-\alpha)u\wedge v].
$$

For semiaxes $a,b$ in orthogonal directions its positive full planar area is $\pi ab$. For the golden eccentric family $a=\phi^k$, $b=\phi^{-k}$, the area remains exactly $\pi$ for every integer $k$ even though its perimeter and curvature change. A fixed shear acts through the exterior map, so in a plane signed area scales by the determinant of the shear/scale transformation.

For general finite harmonic curves, put $z=e^{i\theta}$ and $\gamma=\sum_kc_kz^k$ with conjugate-symmetric coefficients. Set $b_m=\sum_{k+l=m}l(c_k\wedge c_l)$. Then

$$
\boxed{\mathcal B[\alpha,\beta]=
\frac{i}{2}b_0(\beta-\alpha)+
\frac12\sum_{m\ne0}\frac{b_m}{m}(z_\beta^m-z_\alpha^m).}
$$

This follows by direct integration of each mode. For rational phase angles, algebraic terms may be represented in a cyclotomic field with the unwrapped angular interval retained separately. No approximation to $\pi$ is required for symbolic area.

Examples: $x=\cos\theta+(\phi/5)\cos2\theta$, $y=\sin\theta+(1/5)\sin2\theta$ has signed area $\pi(1+2\phi/25)$; the cardioid $x=2\cos\theta-\cos2\theta$, $y=2\sin\theta-\sin2\theta$ has area $6\pi$; $x=\sin\theta$, $y=\sin2\theta$ has signed area zero although its lobes are nonzero.

## 5. Theorem 4 — Native two-plane continuous phase lift and sampling boundary

Let $G=2I$ denote the 120 unit icosians. The representative native clock is

$$
T(q)=g_5qg_6,\quad
g_5=(-\phi+j+(\phi-1)k)/2,\quad
g_6=(1+i+j+k)/2.
$$

As proved in preprint 004, $T^{15}=-I$ and $T^{30}=I$. Write $A=2\operatorname{Im}g_5$, $B=2\operatorname{Im}g_6$, and $\rho_A^2=3-\phi$, $\rho_B^2=3$. Define pure unit axes $a=A/\rho_A$, $b=B/\rho_B$.

We select the following **particular continuous lift**, not the unique interpolation of the discrete clock:

$$
q(\theta)=\exp(12\theta a)q_0\exp(5\theta b),\qquad
\theta=2\pi t/30.
$$

At integer tick $t=n$ this is $T^n(q_0)$, because the two quaternion generator angles are $4\pi/5$ and $\pi/3$. The generator in $\theta$ is $H=12L_a+5R_b$, where left and right actions commute. Their squares are $-I$.

The symmetric involution $K=L_aR_b$ has complementary rank-two eigenspaces. On $K=-I$, the two complex structures agree and the rotation frequency is 17. On $K=+I$, they oppose and the frequency is 7. Put $P_{17}=(I-K)/2$, $P_7=(I+K)/2$. With radii $r=\|P_{17}q_0\|$, $s=\|P_7q_0\|$, and adapted orthonormal bases,

$$
q(\theta)=r(e_1\cos17\theta+e_2\sin17\theta)
+s(e_3\cos7\theta+e_4\sin7\theta).
$$

Here $r^2+s^2=1$. The earlier native comparative classification gives $\langle q_0,Aq_0B\rangle$ equal to one of $\pm\phi,\pm(2-\phi)$, so its absolute value is strictly less than $\sqrt{9-3\phi}$. Therefore both radii are positive on the four native clock orbits. A fixed linear deformation $\gamma=Lq$ is admitted throughout the next sections; when curvature is considered, $L$ is invertible.

### Frequency census and aliasing

For homogeneous degree $d$ coordinate observations the possible continuous frequencies are

$$
\mathcal F_d=\{17u+7v:|u|+|v|\le d,\ u+v\equiv d\pmod2\}.
$$

This follows by expanding products of $d$ linear modes $\pm17,\pm7$. Conversely each frequency in the set is realized by a complex monomial in the adapted coordinate eigenbasis because both planes have nonzero radii.

For $d\le11$ the pairs are distinct as frequencies: a nonzero equality would require a difference that is a nonzero multiple of $(7,-17)$ of Manhattan length at least 24, whereas the difference of two admitted pairs has length at most $2d$. The number of admitted pairs is $(d+1)^2$ (sum the concentric parity shells). At $d=12$ the first collisions occur.

Integer ticks reduce frequencies modulo 30. The continuous cubic frequencies 21 and 51 therefore alias, although their derivatives differ. The function $e^{51i\theta}-e^{21i\theta}$ is a nonzero continuous cubic-mode combination with zero native samples. No algorithm using only those samples can uniquely recover its continuous derivative.

Fresh exact mode census:

| Degree | Continuous modes | Native integer-tick modes | Smallest alias-free uniform grid containing native ticks |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 30 |
| 1 | 4 | 4 | 30 |
| 2 | 9 | 9 | 30 |
| 3 | 16 | 12 | 60 |
| 4 | 25 | 15 | 60 |
| 5 | 36 | 15 | 180 |
| 6 | 49 | 15 | 210 |
| 7 | 64 | 15 | 210 |
| 8 | 81 | 15 | 210 |
| 9 | 100 | 15 | 240 |
| 10 | 121 | 15 | 360 |
| 11 | 144 | 15 | 360 |
| 12 | 161 | 15 | 390 |

The last column minimizes only grids of size $30M$, by checking distinct residues modulo $30M$. It does not give an absolute minimum number of arbitrary sample positions. This is a precise representation limit, not a failure of the native signed state return.

## 6. Theorem 5 — Seven-observation native area and two-endpoint integration

With $\gamma=Lq$ and derivative taken in $\theta$, let $F=\gamma\wedge\gamma'$. The same-eigenmode wedge terms vanish. Sums of distinct linear frequencies are exactly in the set

$$
W=\{0,\pm10,\pm24\}.
$$

Hence the area integrand needs only five continuous modes, although a general quadratic observation has nine.

On the continuous lift let $E$ advance the phase by $2\pi/30$ (one tick). Define

$$
C_3=(I+E^5+E^{10})/3,\qquad
C_5=(I+E^3+E^6+E^9+E^{12})/5.
$$

The first average kills the $\pm10$ modes and preserves the $\pm24$ modes; the second does the opposite. Thus $F_0=(C_3+C_5-I)F$ is exactly the constant coefficient. This follows from summing roots of unity.

**Closed-area theorem.**

$$
\boxed{\mathcal B[0,2\pi]=\pi(C_3+C_5-I)F.}
$$

The right side may be evaluated at any reference phase, including tick zero. Only seven distinct samples of the integrand are required: ticks $0,3,5,6,9,10,12$. The coefficient at zero is $-7/15$; at the other two three-cycle samples it is $1/3$; at the other four five-cycle samples it is $1/5$. This is an exact signed quadrature for the specified integrand, not a seven-point polygon approximation, and not a claim of globally minimal sample count.

The closed formula in the adapted planes is

$$
\mathcal B=\pi[17r^2(Le_1\wedge Le_2)+7s^2(Le_3\wedge Le_4)].
$$

### Open intervals and endpoint primitives

The centered shift differences separate the two nonconstant mode pairs. Define

$$
G=-\frac{(E^5-E^{-5})F}{20\sin(10\pi/3)}
  -\frac{(E^3-E^{-3})F}{48\sin(24\pi/5)}.
$$

At frequency $f$, a centered shift of $k$ ticks has multiplier $2i\sin(2\pi kf/30)$. The step-five difference kills $\pm24$, and the step-three difference kills $\pm10$. The surviving multipliers in $G$ equal $1/(if)$, so $G'=F-F_0$.

Therefore the exact continuous area over an arbitrary unwrapped phase interval is

$$
\boxed{\mathcal B[\alpha,\beta]=
\frac12[F_0(\beta-\alpha)+G(\beta)-G(\alpha)].}
$$

The phase length cannot be discarded: equal endpoint phases can differ by complete turns and therefore by a nonzero mean area contribution. The shift evaluations in this formula use the chosen continuous lift; fractional endpoint phases are not automatically native vertex reads.

There is also a direct adjoint construction. For the undeformed unit curve put $U=qB\bar q$, $V=\bar qAq$, and $C=A\cdot U=B\cdot V$. The six linear contractions of $F=q\wedge Hq$ with left/right imaginary quaternion generators are the two three-vectors

$$
F_L=12A/\rho_A+5U/\rho_B,\qquad
F_R=5B/\rho_B+12V/\rho_A.
$$

They determine $F$: the six coordinate skew operators of left and right multiplication form an orthogonal basis of the real skew-operator space, with squared bivector-coordinate row norm two. Thus the inverse contraction matrix is half its transpose.

Since $U'=24A\times U/\rho_A$ and $V'=-10B\times V/\rho_B$, their constant projections and periodic primitives are

$$
\begin{aligned}
(F_0)_L&=12A/\rho_A+5CA/(\rho_A^2\rho_B),\\
(F_0)_R&=5B/\rho_B+12CB/(\rho_B^2\rho_A),\\
G_L&=-5(A\times U)/(24\rho_A\rho_B),\\
G_R&=12(B\times V)/(10\rho_A\rho_B).
\end{aligned}
$$

The vector triple-product identity differentiates these primitives to the corresponding nonconstant parts. Apply the inverse contraction map and then $\Lambda^2L$ for a deformed curve. This version evaluates native endpoints by exact golden adjoints and explicit algebraic scale factors. It does not require a stored trajectory or numerical quadrature.

## 7. Theorem 6 — Exact curvature reconstruction and the two missing phase observations

For a regular curve $\gamma=Lq$, put $v=\gamma'=LHq$, $a_2=\gamma''=LH^2q$. In Euclidean dimension four,

$$
S=v\cdot v,\quad N=\|v\wedge a_2\|^2
=S(a_2\cdot a_2)-(v\cdot a_2)^2,
$$

$$
\boxed{\kappa^2=N/S^3.}
$$

This is the usual curvature identity from differentiating the unit tangent. Because $L$ is invertible and the two frequencies are nonzero, $S>0$ on the real curve. Curvature is not asserted where speed vanishes, or by dividing by an isotropic speed in a residue field.

The squared speed $S$ has frequencies in

$$
\{0,\pm10,\pm14,\pm24,\pm34\}.
$$

All nine are distinct modulo 30, hence nine consecutive native observations determine their coefficients by a Vandermonde system.

The wedge $v\wedge a_2$ has frequencies in $W=\{0,\pm10,\pm24\}$, again because same-eigenmode terms vanish. Its squared norm therefore has support in

$$
W+W=\{0,\pm10,\pm14,\pm20,\pm24,\pm34,\pm48\}.
$$

There are thirteen possible frequencies but only eleven distinct residues modulo 30: the collisions are $(10,-20)$ and $(-10,20)$. Eleven consecutive integer ticks determine the folded coefficients. The remaining two independent ambiguities are resolved at ticks $1/2$ and $3/2$.

To see this explicitly, let $z=e^{2\pi i/60}$. Assign each folded pair initially to its frequency $\pm10$. At odd half-tick index $k$ the correction is $-2(c_{-20}z^{10k}+c_{20}z^{-10k})$, since $z^{30k}=-1$. Taking $k=1,3$ gives a two-by-two system with determinant $4(z^{-20}-z^{20})=4(z^{10}-z^{-10})\ne0$. Thus

$$
\boxed{\{0,1,\ldots,10,1/2,3/2\}}
$$

uniquely determines an arbitrary element of the thirteen-mode numerator space. The first nine samples also suffice for $S$. This is optimal for arbitrary scalar functions in that thirteen-dimensional linear space, not necessarily for the smaller nonlinear family generated by a known deformation and anchor.

The numerator and denominator are reconstructed separately; $\kappa^2$ itself need not have finite Fourier support.

For the undeformed two-plane curve the speed and acceleration are orthogonal and constant in norm:

$$
\kappa^2=\frac{17^4r^2+7^4s^2}{(17^2r^2+7^2s^2)^2}.
$$

For an aligned elliptic deformation

$$
\gamma=(2r\cos17\theta,r\sin17\theta,\phi s\cos7\theta,s\sin7\theta),
$$

the values at $\theta=0$ and $\theta=\pi/2$ are respectively

$$
\frac{4\cdot17^4r^2+\phi^2 7^4s^2}{(17^2r^2+7^2s^2)^2},
\qquad
\frac{17^4r^2+7^4s^2}{(4\cdot17^2r^2+\phi^2 7^2s^2)^2}.
$$

The first is strictly larger, since both radii are positive and $\phi>1$. This proves variable curvature under a fixed deformation without finite-difference approximations to derivatives.

## 8. Theorem 7 — Root String differential equations and certified geometric observables

Consider an autonomous polynomial vector field $X'=F(X)$ with golden integer coefficients. Time-dependent polynomial fields can be made autonomous by adjoining a clock with derivative one. For a physical step $h>0$, normalize $u=t/h$. At a golden center $x$, define derivative jets $J_0=x$ and

$$
J_{k+1}=h[F(J)]_k,\qquad
(AB)_k=\sum_{j=0}^k\binom kjA_jB_{k-j}.
$$

The product is the ordinary Leibniz derivative rule, applied to each polynomial monomial. All jets are in the golden ring for golden $h,x$. With truncation order $n$ and factorial Root denominator $D=n!$,

$$
P(u)=H(u)/D,\qquad H(u)=\sum_{k=0}^n(D/k!)J_ku^k.
$$

All coefficients of $H$ are golden integers. The finite polynomial is not assumed to equal the exact solution.

### Existence and residual certificate

On an infinity-norm box of radius $R$ about $x$, obtain bounds $B\ge\sup\|F\|_\infty$ and $L\ge\sup\|DF\|_\infty$ by the triangle inequality on monomials and their derivatives. If the initial state is within $\delta$ of $x$ and

$$
\delta+hB\le R,\qquad hL<1,
$$

the Picard map sends paths in the box into themselves and is a contraction. Thus a unique solution exists there throughout $u\in[0,1]$ for each admitted initial state.

Independently require the sum of absolute nonconstant coefficients of each component of $H$ to be at most $DR$. This ensures $P$ lies in the same box. If $m=\max(1,\deg F)$, the polynomial residual numerator is

$$
R_{\rm num}=D^m(P'-hF(P)).
$$

It has golden coefficients, and the jet recurrence makes its first $n$ coefficients vanish. Let $\eta$ bound the maximum component sum of absolute coefficients at orders at least $n$. Then integration gives

$$
\sup_{0\le u\le1}\left\|\int_0^u(P'-hF(P))\,ds\right\|_\infty
\le\frac{\eta}{(n+1)D^m}.
$$

Subtract the two integral equations for the exact and approximate trajectories, apply the box Lipschitz bound, and solve the resulting inequality. The uniform error certificate is

$$
\boxed{\|X-P\|_\infty\le
\frac{\delta+\eta/((n+1)D^m)}{1-hL}.}
$$

All tests must hold on each admitted step; failure to certify a step is not proof of nonexistence. Successive steps must propagate the prior error radius and rounding error.

For native numerical realization, outward rounding onto a golden grid $\phi^{-p}\mathbb Z$ can be done by comparing candidate products with numerator bounds. This is exact comparison-based quotient bracketing, not an assertion that general division has vanished or that every result is a golden integer.

### Geometric measurements in the same hierarchy

Let $\gamma$ be selected coordinates of $X$. Augment the polynomial field with

$$
\mathcal E'=\sum_i F_i(X)^2,\qquad
W_{ij}'=X_iF_j(X)-X_jF_i(X).
$$

The new accumulators have polynomial governing fields and enter the same derivative and residual hierarchy. Start local accumulators at zero, and sum the certified increments over successive panels. The oriented area components are $W_{ij}/2$.

For a physical interval of width $h$, chord $c=\gamma(t+h)-\gamma(t)$, and energy $\mathcal E=\int_t^{t+h}\|\gamma'\|^2\,dt$, the true traversal length satisfies

$$
\boxed{\|c\|\le\ell\le\sqrt{h\mathcal E}.}
$$

The lower bound is the integral triangle inequality; the upper is Cauchy–Schwarz. If velocity is $M$-Lipschitz, the exact variance identity gives

$$
h\mathcal E-\|c\|^2=
\frac12\int_t^{t+h}\int_t^{t+h}\|v(u)-v(w)\|^2\,du\,dw
\le M^2h^4/12.
$$

Thus the width of the ideal length enclosure is at most $Mh^2/\sqrt{12}$, and at most $M^2h^3/(24v_0)$ if $\|c\|\ge v_0h>0$. Endpoint and accumulator uncertainty must be added in actual implementations. No nonzero-speed assumption is necessary for the basic length enclosure.

For curvature of a general polynomial-field trajectory, its velocity is the selected $F(X)$ and acceleration the selected $DF(X)F(X)$. The wedge formula of section 7 applies where speed is nonzero. If a certified box includes zero speed, curvature division must be deferred or the bound refined.

These validated numerical methods are constructive extensions of String calculus, not finite exact symbolic solutions of every nonlinear differential equation.

## 9. Elliptic perimeter: a distinct convergent mean String

For ordered positive semiaxes $a\ge b>0$, start

$$
A_0=a,\quad B_0=b,\quad W_0=(a^2+b^2)/2,
$$

and advance

$$
A_{j+1}=(A_j+B_j)/2,\quad B_{j+1}=\sqrt{A_jB_j},\quad
W_{j+1}=W_j-2^j[(A_j-B_j)/2]^2.
$$

The classical arithmetic-geometric mean identity for the complete elliptic integral of the second kind gives

$$
P_{\rm ellipse}=2\pi W_\infty/M,\qquad M=\lim A_j=\lim B_j.
$$

This uses the established AGM theorem, not a newly proved elliptic integral identity; see NIST DLMF 19.8.6 and 19.22.9 (https://dlmf.nist.gov/19.8.E6 and https://dlmf.nist.gov/19.22.E9), as cited in the original corpus.

Let $d_j=A_j-B_j$. Direct algebra yields

$$
d_{j+1}=\frac{d_j^2}{2(\sqrt{A_j}+\sqrt{B_j})^2}\le d_j/2.
$$

Each successive weighted correction is at most half its predecessor. The tail of $W_j$ is thus bounded by $2^{j-1}d_j^2$. Since $B_j\le M\le A_j$,

$$
\frac{2\pi\max(0,W_j-2^{j-1}d_j^2)}{A_j}
\le P_{\rm ellipse}\le\frac{2\pi W_j}{B_j}.
$$

These bounds converge for fixed positive axes and can be outward-rounded in the native golden grid. At $b=0$ the limiting traversal length is $4a$, from the direct bounds $4a\le P\le4(a+b)$; a circle gives $2\pi a$. The perimeter is an enclosed real quantity, not generally a finite golden expression. Inverse-angle and $\pi$ constructors are separate research components. Their mathematical foundations will be treated in a separate paper.

## 10. Exactness, applications and limits

The constructions combine polynomial String termination, spectral separation, native group transport and explicitly certified real evaluation. They allow exact symbolic signed areas for declared polynomial and harmonic curves, exact slopes for polynomial classes, short spectral reconstruction of a specified native curvature, and convergent certified approximations for more general admitted trajectories.

They do not identify every continuous function from a finite number of points. They do not equate signed area with the area of an arbitrary self-intersecting union or surface. They do not turn geometric curvature into physical gravitational curvature without an additional physical theory. The representative clock lift is not a proof of the full changing-orientation IAM chronology. No FPGA performance or novel universal integration algorithm is asserted.

The finite-field analogue of polynomial calculus is scoped in preprint 008: formal integration requires invertible denominators (in particular the degree bound $d\le p-2$ suffices). Residue-field evaluation is valuable for exact algebraic verification, but no positive metric or ordinary real Riemann integral is inferred from it.

## Appendix A — Fresh reproducible verification

The following Node.js program is dependency-free. Its first component checks the polynomial derivative, panel integral and doubled area bivectors modulo 1009 for deterministic four-dimensional polynomial families through degree twelve, using independent monomial-basis formulas. The tests are exact finite-field comparisons, not independent full characteristic-zero numerical solutions; the general statements follow from the proofs above. It also enumerates the mode sets and minimal aligned grids. The second component certifies the evaluation-matrix ranks modulo 181 at a primitive sixtieth root and tests the seven-sample constant projection on its five basis modes. The distinct-root and half-tick arguments in the paper give the corresponding complex-space proofs.

~~~js
function ok(x){if(!x)throw Error("assert")}
{
const p=1009,mod=x=>(x%p+p)%p;
function pow(a,n){
  let r=1;
  while(n){if(n%2)r=mod(r*a);a=mod(a*a);n=Math.floor(n/2)}
  return r;
}
const inv=x=>{ok(mod(x)!==0);return pow(mod(x),p-2)};
function evalp(c,x){return c.reduceRight((s,a)=>mod(s*x+a),0)}
function diffs(v){
  let a=v.slice(),d=[];
  while(a.length){d.push(a[0]);a=a.slice(1).map((x,i)=>mod(x-a[i]))}
  return d;
}
const w=[1];
for(let n=1;n<=24;n++){
  let s=0;
  for(let k=1;k<=n;k++)s=mod(s+(-1)**k*w[n-k]*inv(k+1));
  w.push(mod(-s));
}
let slopes=0,panels=0,bivectors=0;
for(let d=0;d<=12;d++)for(let trial=0;trial<12;trial++){
  const c=Array.from({length:4},(_,i)=>
    Array.from({length:d+1},(_,j)=>
      mod((trial+3)*(j+1)**3+(i+1)*17*j+13*i*i+trial*trial)));
  const dd=c.map(a=>a.slice(1).map((x,i)=>mod((i+1)*x)));
  for(let i=0;i<4;i++){
    const D=diffs(Array.from({length:d+1},(_,j)=>evalp(c[i],j)));
    let s=0;
    for(let k=1;k<=d;k++)s=mod(s+(-1)**(k+1)*D[k]*inv(k));
    ok(s===evalp(dd[i],0));slopes++;
    ok(D.reduce((z,x,k)=>mod(z+x*w[k]),0)===
       c[i].reduce((z,x,k)=>mod(z+x*inv(k+1)),0));panels++;
  }
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
    const n=Math.max(0,2*d-2);
    const v=Array.from({length:n+1},(_,t)=>
      mod(evalp(c[i],t)*evalp(dd[j],t)-evalp(c[j],t)*evalp(dd[i],t)));
    const D=diffs(v);let s=0;
    for(let k=0;k<=d;k++)for(let l=1;l<=d;l++)
      s=mod(s+l*(c[i][k]*c[j][l]-c[j][k]*c[i][l])*inv(k+l));
    ok(D.reduce((z,x,k)=>mod(z+x*w[k]),0)===s);bivectors++;
  }
}
const spectrum=[-17,-7,7,17];let F=new Set([0]);const census=[];
for(let d=0;d<=12;d++){
  const fs=[...F],fold=new Set(fs.map(x=>(x%30+30)%30));
  let m=1;
  while(new Set(fs.map(x=>(x%(30*m)+30*m)%(30*m))).size!==fs.length)m++;
  census.push([d,F.size,fold.size,30*m]);
  F=new Set(fs.flatMap(x=>spectrum.map(y=>x+y)));
}
ok(census[3][1]===16&&census[3][2]===12&&census[12][1]===161);
const W=[0,-10,10,-24,24];
const N=[...new Set(W.flatMap(x=>W.map(y=>x+y)))];
ok(N.length===13&&new Set(N.map(x=>(x%30+30)%30)).size===11);
console.log({slopes,panels,bivectors,census,N:N.sort((a,b)=>a-b)});
}
{
const p=181,mod=x=>(x%p+p)%p;
function pow(a,n){
  n=(n%180+180)%180;let r=1;
  while(n){if(n%2)r=mod(r*a);a=mod(a*a);n=Math.floor(n/2)}
  return r;
}
let g=2;
while([2,3,5].some(q=>pow(g,180/q)===1))g++;
const z=pow(g,3);
function rank(A){
  A=A.map(r=>r.slice());let k=0;
  for(let j=0;j<A[0].length;j++){
    let r=A.findIndex((r,i)=>i>=k&&r[j]!==0);if(r<0)continue;
    [A[k],A[r]]=[A[r],A[k]];
    let inv=pow(A[k][j],179);A[k]=A[k].map(x=>mod(x*inv));
    for(let i=k+1;i<A.length;i++){
      let x=A[i][j];A[i]=A[i].map((v,l)=>mod(v-x*A[k][l]));
    }
    k++;
  }
  return k;
}
const S=[0,-10,10,-14,14,-24,24,-34,34],W=[0,-10,10,-24,24];
const N=[...new Set(W.flatMap(x=>W.map(y=>x+y)))];
const samples=Array.from({length:11},(_,i)=>2*i).concat([1,3]);
const rS=rank(Array.from({length:9},(_,i)=>S.map(f=>pow(z,2*i*f))));
const rN=rank(samples.map(t=>N.map(f=>pow(z,t*f))));
const rTick=rank(Array.from({length:30},(_,i)=>N.map(f=>pow(z,2*i*f))));
ok(rS===9&&rN===13&&rTick===11);
let area=0,primitive=0;
for(const f of W){
  const q=mod([0,5,10].reduce((s,t)=>s+pow(z,2*t*f),0)*pow(3,179)
    +[0,3,6,9,12].reduce((s,t)=>s+pow(z,2*t*f),0)*pow(5,179)-1);
  ok(q===Number(f===0));area++;
  if(f!==0){
    const killed=f%10===0?pow(z,6*f)-pow(z,-6*f):
                          pow(z,10*f)-pow(z,-10*f);
    ok(mod(killed)===0);primitive++;
  }
}
console.log({g,z,rS,rN,rTick,area,primitive});
}
~~~

### Fresh execution record — 15 December 2026

Two isolated JavaScript executions of the equivalent component calculations gave:

| Verification | Result |
|---|---:|
| Polynomial slope comparisons in GF(1009) | 624 |
| Panel integral comparisons in GF(1009) | 624 |
| Doubled bivector component comparisons in GF(1009) | 936 |
| Homogeneous frequency census | Degrees 0–12, PASS |
| Squared-speed evaluation rank | 9 |
| Numerator evaluation rank at integer ticks | 11 |
| Numerator evaluation rank with fractional ticks | 13 |
| Seven-observation area rule basis-mode checks in GF(181) | 5 |
| Centered-shift mode annihilation checks in GF(181) | 4 |

The second run used primitive generator 2 in GF(181), with sixtieth root 8. All assertions passed. The fresh tests do not re-execute the full native coordinate trajectories, ODE enclosure software or AGM stream implementation. Those are distinct earlier studies. The code here does not depend on private repositories.

## Research provenance and historical evidence

* IAM internal corpus, *Exact area: Base Strings and native h30 clock*, 8 December 2026, blob b9c29f34aa2b02e4b4261d0fab899cd312d28936. Source of the finite area operator and clock primitive.
* IAM internal corpus, *Exact curve-area and route-comparison solver*, 8 December 2026, blob 7295e8f0010c73542c47a0f0a00369af3bbaed01. Source of polynomial, harmonic, asymmetric and piecewise boundary identities. Historical report: 104 polynomial trajectories, 520 additional geometric identities, nine extreme ellipse ratios and 36 open-arc checks.
* IAM Math repository, *Continuous elliptic transport: phase lifts, exact curvature and seven-observation area*, 8 December 2026, blob f1d59ebf82229d597ab27021838267f0a58ef4e0. Source of the frequency, curvature and quadrature constructions.
* IAM Math repository, *Native String calculus — antidifferences, endpoint integration and phase-bearing roots*, 8 December 2026, blob 61b91de7105ba46f81bbe7c2cbfafa53b31018ca. Source of the direct adjoint endpoint primitive; historical report includes 51,840 phase component checks and 518,400 interval cases in two cyclotomic residue fields.
* IAM Math repository, *Native Root String differential equations*, 10 December 2026, blob 07fa08c8c695640f5338bead7900ba731087a9af. Source of the denominator-cleared jet and validated residual construction.
* IAM Math repository, *Native differential geometry*, 10 December 2026, blob 042dd4ae7a0e4c71a6c25f93270798a6b77abe13. Source of augmented geometric accumulators and certified length.
* IAM Math repository, *Native inverse angles and elliptical perimeter*, 10 December 2026, blob 0f6d9b39dd94406fd8d383af560d23a102ce290d. Source of native AGM enclosures.
* Companion public preprints: [003 — Scalar-invariant golden fold](003_Scalar_Invariant_Golden_Fold_and_Information_Preservation.md); [004 — Native temporal geometry](004_Native_Temporal_Geometry_Clock_Families_and_Spinor_Closure.md); [005 — String Mathematics](005_String_Mathematics_Foundations_and_Generalized_Discrete_Calculus.md); [007 — Ordered holonomy](007_Ordered_Holonomy_and_Native_Relational_Computation.md); [008 — Golden prime structures](008_Golden_Conjugate_Arithmetic_Prime_Structures_and_Finite_Field_Calculus.md).

The historical counts are attributed to internal reports and were not newly reproduced in full. Source hashes record the research genealogy, not independently authenticated priority dates. Some source repositories may remain private. The mathematical results, principal assumptions and fresh independent verification are included here. Finite-difference interpolation, the formal shift logarithm, exterior area, Fourier integration, curvature, Taylor/Picard residual validation and the AGM are established mathematics. The subject of this paper is their explicit comparative construction, golden coefficient implementation and native icosian spectral specialization. A systematic novelty comparison with the wider literature remains open.

**Review status:** author research preprint, AI-assisted synthesis, not peer reviewed. Independent mathematical reproduction and criticism invited.
