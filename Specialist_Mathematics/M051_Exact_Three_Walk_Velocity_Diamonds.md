# Exact three-walk velocity diamonds and six-tick native rest-frame holonomy

**Robert Aaron Lee Stewart — String Mathematics / Prime Framework**  
M051 · 19 December 2026 · Version 1.1

Editorial correction: renumbered from the inadvertently reused M038 identifier. The existing numbered M038 is unrelated and is unchanged.

## Abstract

M037 proved fixed-tick Lorentz density but its four-tick commutator fixed a moving timelike line rather than the original rest vector. Here we construct an exact return to the original rest four-velocity using six native ticks, without compensation or a continuously adjustable generator. Three different three-tick walks reach the same velocity while carrying different orientations. Their common endpoint is obtained in closed golden arithmetic. Exhaustion of reduced words through length three establishes exactly twenty such three-way velocity diamonds, corresponding to the dual dodecahedral directions, with sixty unordered path pairings and no shorter nonidentity rest-return word. Each pairing has the same infinite-order rotational eigenangle. Thus even the subgroup of native words that EXACTLY fix the original rest four-velocity is dense in its spatial rotation group. The construction is discrete and uses the reciprocal golden dual-clock action of M035 throughout.

## 1. Native definitions

Use phi^2=phi+1, r=2phi-1, L=phi+2=phi r. The twelve allowed p are (0,±1,±phi), (±phi,0,±1), (±1,±phi,0). As in M035–M037, the reciprocal scalar clock U->phi U, V->phi^(-1)V gives

    B_p(T,y) = (r T/2+p·y/2,
                y+(r/2-1)p(p·y)/L+p T/(2L)),

where physical coordinates x=sqrt(L)y. B_-p=B_p^(-1) and the preserved form is T^2-L y·y. Let e0=(1,0,0,0). Word order throughout this note is execution order: [p,p,q] acts as B_q B_p^2. Signed directions denote inverse transformations, not negative elapsed time. No additional operators are added to the alphabet.

A velocity diamond is an equivalence class of distinct same-length words with the same image of e0. A nontrivial diamond additionally requires distinct full frame transformations. This is a diamond in velocity space, not a claim that the corresponding trajectories meet at the same spacetime event.

## 2. Closed construction of a triple diamond

If p·q/L=-1/r, then

    B_p^2 e0=(3/2, r p/(2L)),

because (phi^2+phi^(-2))/2=3/2 and (phi^2-phi^(-2))/2=r/2. Substitution in the third tick gives the exact identity

    B_q B_p^2 e0 = ((3r-1)/4, (phi^(-1)p+phi^(-2)q)/2).

For example the three following pairs satisfy the required dot product:

    p_A=(-phi,0,-1), q_A=(phi,0,-1)
    p_B=(0,-1,-phi), q_B=(-1,phi,0)
    p_C=(0,1,-phi), q_C=(-1,-phi,0)

and for each pair the endpoint reduces to

    w = (-1+3phi/2, (phi-2)/2, 0, -1/2).

This equality is direct using phi^-1=phi-1, phi^-2=2-phi and phi^2=phi+1. In particular the three paths have identical final four-velocity. This is not equality of their Lorentz matrices.

Let A=B_qA B_pA^2 and B=B_qB B_pB^2. The six-tick word R=B^(-1) A fixes e0 exactly. Its full matrix is diag(1,R3), where

    R3 = (1/50) [
        [ 4+27phi, -35+20phi,  3-11phi],
        [-21+16phi, 25+15phi, 28-13phi],
        [-23+23phi,    -5phi,-11+36phi]
    ].

This matrix is obtained by multiplying the six native matrices; the provided integer-pair implementation computes it independently. Because R preserves T^2-L y·y and fixes e0, R3 is an ordinary proper spatial rotation. It is not identity. In execution order the word is

    [p_A,p_A,q_A,-q_B,-p_B,-p_B].

No extra compensation, fractional tick or imported angular magnitude is present.

## 3. Infinite-order rest-frame memory

Let theta be the rotation angle of R3 up to orientation. The exact rotation trace is

    z = tr(R3)-1 = 2 cos(theta) = (-16+39phi)/25.

Equivalently u=25z satisfies u^2-7u-1889=0, so the primitive irreducible integer polynomial of z is

    625 z^2 - 175 z - 1889 = 0.

Irreducibility follows from the nonzero phi coefficient and irrationality of phi; the polynomial is primitive and nonmonic. Hence z is not an algebraic integer, whereas the trace of a finite-order planar rotation is a sum of roots of unity and is an algebraic integer. Thus R has infinite order, and theta is an irrational multiple of 2 pi. The magnitude is approximately 19.598452742593 degrees.

Repeating the six-tick word leaves the original rest velocity invariant at every word boundary while the orientation winds densely around its axis. The residue is not a drift in terminal velocity. This supplies a concrete instance of orientation memory retained across a closed native velocity path.

## 4. Complete short-word classification and minimality

For the following finite classification, a reduced word means it has no adjacent p,-p inverse pair. Such pairs can be deleted without changing the product. At depth k>=1 the reduced word count is 12*11^(k-1). We enumerate all depths zero through three using only integer golden pairs. To make the enumeration reproducible without division or tolerances, represent 10 B_p as the integer-pair matrix

    [(5r), 5 p^T]
    [(3-phi)p, 10I+(r-2)(3-phi)pp^T].

The actual matrix of a length-k word is the product of these matrices divided by 10^k. For endpoint comparison between different lengths multiply its integer numerator by 10^(3-k). The common denominator is 1000, and equality is pairwise equality of all eight integer coefficients. The algorithm is:

    current = [(e0, empty_word)]
    for k = 0,1,2,3:
        group each (v,word) by 10^(3-k)*v
        extend by every direction not inverse to the last one,
          multiplying v by the integer matrix 10 B_p

The resulting complete census is

| Reduced word length | Words | Distinct endpoints |
|---:|---:|---:|
|0|1|1|
|1|12|12|
|2|132|132|
|3|1452|1412|

No endpoint occurs at more than one depth. Among depth-three endpoints, 1392 are singletons and exactly 20 are triples. All 60 paths participating in triples have the form [p,p,q]. For all 20 triples, T=-1+3phi/2, and the vectors 2phi y are exactly the 20 dodecahedral vertices in the convention dual to the twelve fivefold directions:

    (±1,±1,±1),
    (0,±phi,±phi^-1),
    (±phi^-1,0,±phi),
    (±phi,±phi^-1,0).

Thus the position of the shared velocity endpoints is the dual geometry, not a postulated second direction alphabet. Their radius and temporal component are fixed by the native ticks.

Each triple contains three unordered path pairings. Multiplication of the six signed generators for all 60 pairings verifies that they fix e0 and share z=(-16+39phi)/25; all are nonidentity and of infinite order. Reversing a pairing inverts its rotation. The count is a count of pairings, not a claim that every rotation matrix is distinct.

Minimality: Suppose some nonidentity native word of length at most five fixes e0. Delete all adjacent inverse pairs. Split the remaining word into a prefix of length at most two and a suffix of length at most three (split shorter words so both parts satisfy these bounds). The prefix and inverse suffix must send e0 to the same endpoint. Both are reduced words. The exhaustive classification has no collision between different depths and none among length-two-or-shorter words. Consequently the only possible endpoint equality here is equality of the identical prefix and inverse suffix words. Their full product is identity, contrary to hypothesis. A nonidentity return of length six has just been constructed, so six is minimal. This is an exhaustive finite proof for the stated alphabet, not a finite-time inference about longer words.

## 5. Exact-rest subgroup density

Let G0 be the subgroup of all native words fixing e0 exactly. Section 3 places an infinite-order pure rotation R in G0. For any spatial symmetry S of the direction set, conjugation sends a word in the alphabet to another word in the same alphabet, and preserves e0. Hence SRS^-1 lies in G0 even if S itself is not a native word.

The proper spatial symmetries include the three coordinate half-turns and cyclic permutations of the coordinate axes. They cannot all preserve any particular unoriented line: a line invariant under all three half-turns must be a coordinate axis, whereas the cyclic permutation moves each coordinate axis to another one. Some S therefore moves R's rotation axis to a nonparallel one.

The closure of G0 contains the two full rotation circles generated by R and SRS^-1 (infinite-order circle density). Their infinitesimal generators and cross-product bracket span all of so(3). The closed subgroup theorem and connectedness of SO(3) then imply

    closure(G0)=SO(3).

This strictly strengthens the approximability statement of M037: every physical orientation is approximable by words that have **zero terminal velocity error exactly**, rather than by words that approximate both velocity and orientation. The dynamical path between boundaries is not stationary. This result also does not assert exact realization of every target orientation or closed spatial displacement.

## 6. Physical interpretation and scope

The same final velocity can retain different transported orientations. The native dual geometry makes this unavoidable even at the first nontrivial rest-frame return depth. A velocity-only readout hides a continuously accumulable frame variable, so three routes can be physically distinguishable in frame orientation even when their terminal four-velocity is exactly the same. In a relativistic implementation this is flat-spacetime Thomas-Wigner orientation transport. No curvature, external field or compensation is needed for this kinematic effect.

The twenty dual directions and three paths per direction arose from the fixed native alphabet, not from fitting physical constants. The result concerns the specified selectable boost operation; it is not yet a derivation of particle dynamics, a proof of a physical measurement, or an identification of these velocity diamonds with every existing IAM clock diamond. Relating the word scheduling and elapsed proper-time allocation to existing geometric-memory hardware is a further step. The algebra and minimal-length classification are reproducible using [m051_return.py](verification/m051_return.py) (standard library only). Numerical trigonometry occurs only in reporting the displayed angle.

## 7. Prior work and status

M035, Joint clock sectors, mixed comparative ranks, and golden Lorentz duality; M036, Golden boost holonomy and icosahedral rotational nonclosure; [M037, Golden generator groups: elliptic comparatives, exact Lorentz density and denominator growth](https://github.com/KromeMint/Published-For-Public-Review/blob/main/Specialist_Mathematics/M037_Golden_Generator_Groups_and_Lorentz_Density.md); [direct golden-vector proof supplement](supplements/Supplement_to_M037_Native_Golden_Vector_Proof.md). The present construction closes the exact rest-return question left open in M037. The specialized results are not asserted to establish historical priority. AI-assisted mathematical preprint for independent review, not peer reviewed.
