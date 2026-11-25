# The logarithmic coupling coefficient of the actual compact regulator

Status: candidate C09 closure on the native four-corner route, submitted
for independent scope review. The claim is the complete **one-loop
logarithmic coefficient** and its finite-step matching prescription.
It is not a bound on the higher-loop or nonperturbative remainder. In
particular it does not assert that the first exact three-to-one step
changes the inverse squared coupling by the logarithm alone.

## 1. Which coupling and which limits

Use the four-corner action of `../../../plaquette_rotations.md`, the
full Majorana weight of `../../../fermion_refinement.md`, its unit-cell
proper-time subtraction, and the edge-product/fine-spinor block of
`../../../physical_gluino_block.md`. No field or source coefficient is
removed. Background fields below are a device for defining the local
gauge coefficient of this action, not a replacement measure.

At one loop define the inverse squared renormalized coupling by the
coefficient of the gauge-invariant local term

\[
 S_{\rm YM}(A)=\frac12\|F_A\|^2
             =\frac14\int F^i_{\mu\nu}F_i^{\mu\nu}.
\]

The subtraction uses nonzero external physical momentum at a fixed
scale \(\mu\), with the auxiliary infrared prescription specified
below. The background two-point coefficient determines this
local term; background gauge covariance fixes its three- and four-field
completion. The four-corner symmetry excludes an independent
hypercubic dimension-four quadratic curvature tensor.

The assertion is

\[
 \left[g_R(\mu)^{-2}-g_a^{-2}\right]_{\text{one loop}}
 =-\frac{6}{(4\pi)^2}\log\frac1{a^2\mu^2}
   +c_{\rm native}+r_a,
 \qquad \lim_{a\downarrow0}r_a=0.                         \tag{1}
\]

Here \(a\) is the original gauge spacing. The finite number
\(c_{\rm native}\) is fixed by the stated momentum subtraction and
the regulator; it is not asserted to vanish. The brackets select the
one-loop coefficient, rather than assert an asymptotic estimate on the
full interacting physical measure. The external momenta, physical
subtraction point and finite insertion order are held fixed in (1).

This is a perturbative renormalization statement. The actual compact
conditional integral has an ordinary weak-coupling expansion at each
fixed lattice and sufficiently small prescribed coarse field; the
proof and its exact one-loop term are in `compact_fiber_laplace.md`.
That result supplies the bridge to the actual integral. Its remainder
is not claimed uniform in the number of sites.

### Infrared prescription and periodic zero modes

The actual full massless periodic gauge integral does not have an
ordinary Gaussian expansion around a single flat configuration.
Constant gauge and holonomy variables have nonquadratic interactions,
and the massless Majorana vacuum factor vanishes at the identity.
Nonzero external momentum alone does not remove the zero term from a
finite torus loop sum.

To define the ultraviolet coefficient, give the background-covariant
gauge and ghost **quadratic fluctuation operators** a positive
physical squared mass \(m^2\), and give the Dirac fluctuation a
positive physical mass \(m\). In dimensionless fine units these are
\(a^2m^2\) and \(am\). Every mode, including each constant mode,
is retained. The mass is an auxiliary prescription for the loop
coefficient, not an addition to the physical action or a proposed
soft-mass trajectory. The pinning quadratic form transforms
covariantly with the background. If coordinates are changed for
blocking, transform that full quadratic form too; do not replace
its induced coarse form by an unrelated infrared prescription.

One may first take the thermodynamic limit of these regulated
coefficient sums. Positive mass makes the sums converge to the
Brillouin integrals used below. At fixed physical torus, Poisson
summation gives the same local ultraviolet logarithm. In the
curvature-square integrand, five loop-momentum derivatives have an
integrable bound independent of \(a\): their ultraviolet degree is
minus five and the mass bounds the infrared denominators. The
smooth-symbol estimates of Section 2 give this bound also outside
a small momentum ball. Integration by parts in a nonzero winding
term therefore bounds it by a constant times
\((1+|\ell n|)^{-5}\), where \(\ell n\) is its physical winding
vector. The sum of these bounds over nonzero integer four-vectors
is finite. Each differentiated integral has a finite continuum
limit, so dominated convergence shows that the entire nonzero
winding sum has a finite limit and no ultraviolet logarithm.
Boundary terms cancel by periodicity on the Brillouin torus.
These contributions, including the holonomy response, are finite
volume-dependent infrared functions and are not called regulator
matching constants here. The common finite continuum
background response, including this infrared dependence if working
on a torus, is subtracted in defining (1).

The local curvature-square logarithm is independent of \(m\).
For gauge and ghost resolvents, changing the squared mass inserts
two additional inverse powers of large loop momentum by the exact
resolvent identity. After extracting the curvature-square term the
resulting integral has negative ultraviolet degree. For the Dirac
square the heat factor is multiplied by \(e^{-m^2t}\); the
curvature-dependent constant heat coefficient is unchanged. The
mass-dependent changes to the other subtractions are vacuum terms.
Thus the coefficient of the logarithm is exactly the same before
and after the massless endpoint. This statement does not assert
that the full infrared finite part has a massless limit.

For the **actual fine fiber** no infrared prescription is necessary:
its constrained gauge Hessian and its lifted Dirac operator already
have gaps. At fixed scale ratio three, their complete local response
coefficients are continuous when the auxiliary pin is removed. For
example the fine gauge inverse difference is bounded by a constant
times \(a^2m^2\) by the resolvent identity and the constrained gap.
The same statement for its fixed-order local vertices follows by
their exponential kernel sums. This proves that removing the pin
in the fine matching coefficient recovers the actual massless
compact-fiber coefficient in (8). No zero mode is discarded, and
no ordinary Gaussian asymptotic for the full massless torus
partition function is claimed.

## 2. Why a one-loop lattice theorem applies to this gauge action

The logarithmic integral theorem used here is Adams and Lee,
[arXiv:0709.0781](https://arxiv.org/abs/0709.0781), Sections II–IV and
Appendix A. It permits smooth numerator and denominator functions;
it does not require the action to have a finite number of lattice
neighbors. After the lower Taylor terms have been subtracted, its
one-loop logarithmic coefficient equals that of the continuum
integrand. Its hypotheses include a finite polynomial continuum
limit, a positive denominator without additional real zeros, and
infrared convergence at the chosen external momenta. These conditions
must be checked for the present action, rather than inferred from the
word “universality.”

### Smooth vertices through the required orders

At the identity, the polar reconstruction, finite path products and
spectral contour used in Craig's connection are real analytic in a
fixed neighborhood of the link logarithms. Their spatial support is
bounded. Differentiation of either covariant convolution in
`../../../gauge_block.md` inserts link variations along its paths.
At any fixed field order this adds only a polynomial in path length.
The exponential convolution bounds absorb this polynomial.
Consequently the two-, three- and four-gauge-field vertices have
absolutely summable Fourier kernels with every fixed displacement
moment. Their Fourier functions are smooth on the entire Brillouin
torus, and analytic on a smaller strip. The constants do not depend on
the period when a fixed Taylor order is considered.

Their continuum leading terms are the Yang–Mills vertices. This can
be checked without assuming that equality of free Hessians determines
the interacting vertices. Apply the local reconstruction expansion in
`../../../smooth_gauge_force.md` to a finite linear combination of
smooth connections with independent scalar parameters. Differentiating
the local contour and transport formulas three or four times retains
their uniform bounds and their affine reproduction property. More
explicitly, complexify only these finitely many scalar parameters on
a fixed small polydisc. The local matrix contour remains separated;
the real action has its analytic extension by the same invariant
bilinear contractions. Along a transport, the complex extension costs
at most an exponential in the path length times the link-field
radius. Reducing that radius preserves the existing exponential
kernel margin. The radial sampling and affine reproduction estimates
therefore retain their \(Ca^2\) integrated bound uniformly on a
smaller parameter polydisc. Cauchy's formula, followed by
polarization, gives this bound for each mixed derivative through
order four. Thus Taylor's formula commutes with the stated classical
limit. The
four-corner average commutes with these derivatives and has the same
continuum limit. In dimensionless momenta, the resulting estimates are

\[
\begin{aligned}
 \|H_g(k)-H_{\rm YM}(k)\|&\le C|k|^3,\\
 \|V_3(k_1,k_2,k_3)-V_{3,\rm YM}(k_1,k_2,k_3)\|
   &\le C\Big(\sum_{j=1}^3|k_j|\Big)^2,\\
 \|V_4(k_1,k_2,k_3,k_4)-V_{4,\rm YM}\|
   &\le C\sum_{j=1}^4|k_j| .                         \tag{2}
\end{aligned}
\]

These inequalities are needed only in a fixed small momentum ball.
Here \(V_3,V_4\) denote the complete vertices, with all gauge and color
indices; they are not selected contractions. The phase convention for
link base points changes only the remainders in (2). Formula (2)
follows equivalently by polarizing the local Taylor expansion and
using its bounded Fourier derivatives. Lower-degree terms vanish:
their nonzero coefficient would contradict the classical limit on
one of the polarized smooth test fields.

The exact vacuum Hessian is the one in `../../../gauge_block.md`.
Its only real zero for nonzero momentum is the gauge line. Adding the
ordinary lattice background Feynman gauge fixes that line. In an
orthonormal decomposition into it and its complement, the gauge-fixed
symbol has a strictly positive eigenvalue on every nonzero real
momentum; near zero it equals \(|k|^2\) times the identity plus a
matrix bounded by \(C|k|^3\). Compactness gives

\[
 c\sum_\mu4\sin^2(k_\mu/2)\,\mathbf1
 \ \le H_{g,\mathrm{fixed}}(k)
 \ \le C\sum_\mu4\sin^2(k_\mu/2)\,\mathbf1 .       \tag{3}
\]

The gauge-fixed propagator can be written using its adjugate divided
by its positive determinant. This is precisely a smooth scalar
denominator of the type required by the one-loop theorem; at the
origin its continuum denominator is \((k^2)^4\). The ghost denominator
is the lattice scalar Laplacian. Its only real zero is again the
origin. The background ghost vertices follow by differentiating the
actual finite gauge transformation and have the continuum limits
of the covariant scalar Laplacian.

### Subtractions and the Ward identities

The following argument uses the infinite-volume, infrared-regulated
Brillouin integrals for the local coefficient. On a finite torus a
gauge-invariant nonlocal holonomy potential can have a nonzero
constant-background response. That finite winding contribution is
retained in the infrared part described in Section 1; its constant
Taylor term is not asserted to vanish.

Only the complete background response is used. The variation of the
compact Haar measure, the gauge constraint Jacobian and the ghost
factor are included before applying background gauge covariance.
Gauge covariance forbids a background gauge mass. The signed
coordinate symmetries exclude the first-order momentum term. Thus
the constant and first Taylor terms of the complete two-background
integral have zero integral. Subtract these terms from its integrand.
With common positive denominators, the remaining numerator starts
at second order in the external momentum and has logarithmic lattice
degree zero. Higher external-momentum Taylor terms have negative
lattice degree. The positive auxiliary physical mass from Section 1
makes the finite-volume zero modes and the continuum infrared
integrals well defined. The logarithmic Taylor term may equivalently
use the auxiliary denominator mass in Adams and Lee. The
curvature-square coefficient is independent of these masses by the
resolvent argument in Section 1.

Equations (2)–(3), smooth periodicity, and these subtractions verify
the hypotheses of that theorem for the gauge and ghost contribution.
No assertion that a general stationary continuum block is the
specified compact block enters this argument. The local background
gauge identities used here are the changes of variables of the actual
gauge-invariant action; the background-field method is described in
[Lüscher and Weisz, hep-lat/9504006](https://arxiv.org/abs/hep-lat/9504006).
Their all-orders renormalization theorem is not imported as a
nonperturbative theorem for this regulator.

## 3. The full logarithmic coefficient, with signs and subtraction point

Use the full adjoint spinor, the charge-conjugation pairing and the
Pauli metric of the repository. On a smooth background the continuum
gauge, ghost and squared Dirac operators have endomorphisms whose
integrated fourth heat coefficients are

| Factor | Heat coefficient multiplying \((4\pi)^{-2}\int\operatorname{tr}_{\rm ad}\Omega_{\mu\nu}\Omega^{\mu\nu}\) | Weight in the effective action |
|---|---:|---:|
| Gauge vector | \(-5/3\) | \(1/2\) |
| Complex ghost pair | \(1/12\) | \(-1\) |
| Full four-component Dirac square | \(-2/3\) | \(-1/4\) |

The Clifford and vector traces giving this table are computed in
`../../../joint_one_loop.md`, with heat-coefficient convention
[Vassilevich, equation (4.28)](https://arxiv.org/abs/hep-th/0306138).
The gauge-plus-ghost sum is

\[
 -\frac56-\frac1{12}=-\frac{11}{12}.
\]

Since \(\operatorname{tr}_{\rm ad}\Omega_{\mu\nu}\Omega^{\mu\nu}
=-2F^i_{\mu\nu}F_i^{\mu\nu}\), the resulting gauge contribution
to the coefficient of \(S_{\rm YM}\) is

\[
 -\frac{22}{3(4\pi)^2}\log\frac1{a^2\mu^2}.       \tag{4}
\]

For the gluino, the actual factor is the continuum Majorana heat
weight at the original **cell** subtraction point. It must not be
replaced by a bare site determinant. The exact factorization is

\[
 \mathcal W(\not D)
 =\mathcal W(L_f)\frac{\operatorname{Pf}(CD)}
                         {\operatorname{Pf}(2C)} .    \tag{5}
\]

The finite-rank term defining \(L_f\) does not change the fourth heat
coefficient. Moving the heat subtraction point from \(a^2\) to
\(\mu^{-2}\), with the mass endpoint taken in the same units, gives
the exact relative logarithmic contribution

\[
 +\frac{4}{3(4\pi)^2}\log\frac1{a^2\mu^2}\,
 S_{\rm YM}(A).                                     \tag{6}
\]

The coefficient and the sampling error follow from
`../../../smooth_gluino_force.md`, Section 4. For a fixed smooth
background family that error is bounded by a constant times
\(a^2[1+\log(1/a)]\). The kernel case is handled by the positive-mass
bordered source prescription before taking the endpoint; zero-mode
saturation is not replaced by a primed determinant without its
source factors. The ultraviolet coefficient in (6) is independent
of the auxiliary positive mass. The complete physical Pfaffian in
(5) is restored when the retained spinors are integrated.

Adding (4) and (6) gives

\[
 -\frac{22}{3}+\frac43=-6,
 \qquad
 \mu\frac{\mathrm d g_R}{\mathrm d\mu}
 \Big|_{\text{one loop}}
 =-\frac{6g_R^3}{(4\pi)^2}.                         \tag{7}
\]

The two parts use one and the same original gauge spacing. Moving
the fermion heat subtraction point without the compensating local
gauge counterterm would change the definition in (1).

## 4. What the exact three-to-one integral matches

At fixed volume, let the last fine link on each coarse edge have its
prescribed coarse value and fix the root-identity forest. In all
remaining link logarithms, the actual conditional integral has the
one-loop background term

\[
 \frac12\log\det H_{\rm fiber}
 -\log J_{\rm Haar}
 -\log\mathcal W(L_f),                              \tag{8}
\]

evaluated at its constrained classical minimum. The full retained
spinor quadratic form, all its source borders and all higher
coefficients are carried with it. Formula (8), including its
background-dependent Haar factor, is proved in
`compact_fiber_laplace.md`. It is the actual compact-fiber term, not
the fine determinant of a different smooth stationary block.

To combine it with the remaining coarse Gaussian, use local
coordinates consisting of the coarse links and the forest's free
fine links. At a stationary point the determinant of the complete
quadratic form equals the determinant of its fine block times the
determinant of its Schur complement. The change-of-coordinate
Jacobian appears in the original density and cancels the same
Jacobian in the transformed Hessian determinant. If background
sources are used, transform those sources as well before taking the
Hessian. These are finite-dimensional Gaussian identities; they do
not assume equality of the original and blocked actions. Equation
(5) supplies the parallel exact identity for the Majorana factor.

The actual **stationary coarse action** also satisfies the one-loop
integral hypotheses at this fixed scale ratio. Here is the check,
which is additional to the determinant identity. The forest's free
gauge Hessian has a volume-independent positive lower bound at the
vacuum. Its exponentially decaying matrix kernel therefore has an
exponentially decaying inverse: conjugate by a small exponential
spatial weight and use the inverse resolvent identity. Its Schur
complement is consequently a smooth periodic Fourier kernel, with
no real zero other than the residual coarse gauge line and the
physical zero at momentum zero. A further zero would produce a
non-gauge zero of the original fine quadratic form. The classical
three- and four-field coefficients are obtained by implicit
differentiation of the constrained minimum; each is a finite sum
of the original vertices and these gapped fine inverses. They have
the same exponential locality at their fixed orders.

The coarse link logarithm is the sum of three fine link
logarithms; it is a connection integrated over a link of length
\(3a\). Its zero-alias Fourier contribution has factor \(3\),
while the change from normalized fine to coarse Fourier bases
has factor \(3^{-2}\). The fine transverse inverse at momentum
\(p/3\) has leading term \(9/p^2\). Thus its coarse covariance
has exactly unit residue:

\[
 3^{-4}\,3^2\,\frac9{p^2}=\frac1{p^2}.
\]

All other aliases are analytic near zero for this fixed block.
This fixes the leading coarse Yang–Mills coefficient in coarse
units. Exact coarse gauge covariance and the four-corner symmetries
then fix the dimension-four three- and four-field completion.
The implicit-derivative bounds give the analogue of (2) for its
higher Taylor terms. This calculation uses the actual line-sum
constraint and makes no identification with a cell average.

For the retained Majorana field, the vacuum operator is the exact
\(D=2-\frac43BL_f^{-1}B^\dagger\). Its kernel is identified with
the original continuum Dirac kernel; hence the free periodic
Fourier symbol has no additional zero. The gap of \(L_f\) gives
smooth local coefficients and their gauge derivatives. The exact
covariance \(D^{-1}=\frac12+\frac13B\not D_f^{-1}B^\dagger\)
gives unit Dirac residue in coarse units. Its nonconstant aliases
are regular. Its squared symbol is a positive smooth denominator
away from the physical zero, and its leading gauge vertices are
the covariant Dirac ones by the same reconstruction and block
identities. Thus the complete remaining coarse gauge, ghost and
Majorana diagrams satisfy the same logarithmic integral theorem.
The induced positive infrared form is kept during this argument
as described in Section 1.

Therefore the logarithmic coefficient of the **complete background
response**, including the remaining coarse fluctuations, is (7)
in either order of integration. To express the local coefficient
assigned to one block in a conventional momentum subtraction, retain
the two finite scheme constants. If \(c_{\rm coarse}\) is the
finite constant for the actual stationary coarse quadratic and
interaction vertices in that same prescription, the matching is

\[
 \left[g_{3a}^{-2}-g_a^{-2}\right]_{\text{one loop}}
 =-\frac6{(4\pi)^2}\log9
   +c_{\rm native}-c_{\rm coarse}.                  \tag{9}
\]

The finite constant in (9) is also specified directly by (8): expand
it to its complete local curvature-square coefficient, retaining
the original proper-time subtraction and the Haar term. Equivalently
subtract (4)–(6) from the complete background two-point momentum
integrals and take their finite limit. Adams and Lee's theorem
proves finiteness of that remainder. No numerical value for this
finite matching constant is asserted here. Its value is not the
universal logarithmic coefficient requested in C09.

The first stationary coarse gauge kernel is generally different from
the original matched kernel. In particular (9) is **not** an
assertion that the actual first step has no finite matching term.

## 5. Relevant and marginal parameters on this route

With the exact four-corner coordinate symmetries and gauge symmetry,
the dimension-at-most-four gauge-invariant bulk parameters are the
vacuum normalization, the gauge kinetic coefficient, the gluino
kinetic normalization, a scalar/pseudoscalar gluino mass, and the
topological angle. Fermion parity excludes an odd number of gluinos;
there is no gauge-invariant operator linear in the adjoint curvature.

The exact anomaly leaves the discrete axial transformation with
angle \(\pi/2\). An ordinary added scalar or pseudoscalar **bare
mass in the original physical continuum-gluino factor** changes
sign and would violate this chosen Ward law. This statement must
not be applied to the scalar quadratic coefficient of the blocked
\(\chi\) action. That coefficient is nonzero at order \(g^2\)
on the vacuum fiber, as proved in
`../../../physical_block_fluctuations.md`, Section 4. The complete
blocked axial law relates it to higher fermion terms and source
contacts. They cannot be omitted when interpreting a physical
mass. Determining the renormalized critical mass and its compatible
trajectory remains in C13 and B08; no point for either is claimed.
The
orientation-reversing coordinate symmetry at zero component theta
angles excludes the pseudoscalar curvature term. Gauge and gluino
kinetic terms can have independent finite and logarithmic
normalizations: supersymmetry has not yet been proved for the
quantum measure. The vacuum term is extensive and must be extracted
in later normalization estimates. Four-gluino terms have engineering
dimension six and remain in the exact density; this power counting
does not bound their nonperturbative coefficients.

## 6. Limits of the candidate closure

1. Equation (1) is a statement about the one-loop coefficient. It
   does not control the full measure at \(g^2=K/\log N\).
2. The ordinary asymptotic expansion proving (8) is at fixed finite
   lattice. It has no volume-uniform remainder in this note.
3. The two finite constants in (9) need not agree. Setting them equal
   would require an additional fixed-point or matched-scheme result.
4. Repeated thin-edge products have an ultraviolet covariance growth
   proved in `thin_edge_covariance.md`. At every fixed blocking factor
   this changes analytic higher-derivative terms, not the small-momentum
   gauge residue or (7). Its growth obstructs an unexamined uniform
   induction and must be addressed in C15–C17.
5. The candidate is for the native four-corner route. The original
   action has extra allowed marginal tensor structures and needs its
   own parameter classification. No Wilson-route points are imported.

Independent review should decide whether the literal C09 requirement
is met by the actual compact logarithm, the exact finite-step formula
and its stated finite matching prescription. C07, C11, C12, C16 and
C17 remain separate obligations.
