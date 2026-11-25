# The actual soft-block gauge Hessian on intrinsically curved reconstructions

**24 November 2026. Uniform curved-reference lemma. The complete nonlinear
blocking remains the physical map; this reference does not reset an
interacting output.**

Use the exact staircase reconstruction and the compact loop reference in
[staircase_reconstruction.md](../compact/staircase_reconstruction.md) and
[loop_reference_realization.md](../compact/loop_reference_realization.md).
This note proves a conditional Hessian gap, local analytic bounds and an
explicit force estimate for those actual compact formulas. It does not
assume positivity is preserved by parallel-transporting a free kernel.

## 1. The reference and the retained coordinates

Let \(H_j\) be the complete repeated free gauge kinetic form in
averaged_free_locality.md. Its two-form factor is diagonal in the six
plaquette orientations and has symbols
\[
 K_{j,\mu\nu}(k)=
 \frac{F_\mu(k)^{-1}F_\nu(k)^{-1}}
      {\sum_\rho d_{-,\rho}F_\rho(k)^{-1}d_{+,\rho}},
 \qquad \mu<\nu.
                                                               \tag{1}
\]
The same near-zero cancellation gives \(K_{j,\mu\nu}=r_\mu r_\nu/T\).
The full symbol is periodic and holomorphic on the strip proved there.
With its constants \(\alpha,\delta_0,\delta\), put
\[
 \sigma=\delta/8,
 \qquad M_K=8+\frac{38912}{\alpha^2\delta_0^2}.
\]
Then its infinite-lattice coefficients obey
\[
 |K_{j,\mu\nu}(z)|\le M_K e^{-\sigma|z|_1},
 \qquad
 H_j=\operatorname{curl}^{\dagger}K_j\operatorname{curl}.
                                                               \tag{2}
\]
All integer displacements and all winding transports are used on a torus.
There is no replacement by one shortest torus displacement.

For each plaquette based at \(x\), write
\(f_p=-i(U_p-U_p^{-1})\), a traceless Hermitian matrix on real links;
the real inner product is \(\operatorname{Tr}(f_pf_q)/2\).
Transport the second curvature to the first by the complete chosen
reversal-symmetric path family. The reference action is
\[
 S_j(U)=\frac12\langle f,K_j^{\,U}f\rangle
             +2\sum_p\bigl(1-\operatorname{Tr}U_p/2\bigr)^2.
                                                               \tag{3}
\]
It is a globally defined real compact gauge-invariant function. At \(j=0\)
it is exactly the Wilson gauge action without its factor \(g^{-2}\):
\[
 S_0(U)=4\sum_p(1-\operatorname{Tr}U_p/2).
                                                               \tag{4}
\]
At every flat field its complete Hessian is \(H_j\). At other steps (3)
is a reference: the difference from the actual blocked density remains in
the complete interaction.

Given arbitrary coarse links \(\bar U\), let \(E(\bar U)\) be the exact
staircase reconstruction. All internal links in a three-site cell are the
identity; all 27 boundary links in a given direction are the same coarse
link. Its fine plaquettes are either the identity or the corresponding
coarse plaquette. Every one of the 81 averaging paths equals \(\bar U\).

Fix the actual internal forest by the exact compact Haar change of variables.
Its orbit variables remain in the physical integral. At all 244 nonforest
links per cell use the complete relative coordinates
\[
 U_e=E_e(\bar U)\exp(iu_e^a\sigma^a/2).
                                                               \tag{5}
\]
The repeated spinor index convention is not involved here; \(a\) in (5)
labels the three complete Pauli coordinates. No link direction or color is
removed. Constant root gauge rotations within each cell act unitarily on
these coordinate vectors and preserve the zero variation on forest links.

Use the normalized kernel with \(\kappa=1\), and subtract only its retained
constant value at \(u=0\) when defining the dimensionless conditional action
\[
 \mathcal S_j(u;\bar U)
 =S_j(E(\bar U)e^{iu})
       -g^2\sum_{\text{coarse links}}
       \left[\log K_{3,1,g}(\bar U\mid E(\bar U)e^{iu})
                  -\log\frac{e^{4/g^2}}{Z(4/g^2)}\right].
                                                               \tag{6}
\]
The displayed constant is kept in the full integral. Complex expressions
mean analytic continuation of inverse transports, not complex conjugation
of the link coordinates.

## 2. Explicit coefficient and derivative bounds

For \(m=1,2,3,4\), define the convergent, fully specified lattice sums
\[
 A_m=1000\,3^m\left[
 M_K\sum_{z\in\mathbb Z^4}(2|z|_1+8)^m e^{-\sigma|z|_1/2}
                         +8^m\right],
 \qquad
 s_* =\min\{\sigma/24,1/960\}.
                                                               \tag{7}
\]
These are independent of the step and volume. They can equivalently be
evaluated by expanding \((2|z|_1+8)^m\) and applying
\((q\,d/dq)^\ell\) to \(((1+q)/(1-q))^4\), for
\(0\le\ell\le m\), at \(q=e^{-\sigma/2}\).

The following bounds are absolute Taylor-coefficient bounds at the complex
component radius \(s_*\), with a supremum over all retained compact orbit
parameters. They therefore imply the corresponding pointwise derivative
bounds. For each fixed scalar link coordinate, sum the absolute values over
all other differentiated coordinates. The \(m\)-th derivative of \(S_j\)
has that row sum at most \(A_m\). One may in addition insert the weight
\(e^{\sigma L/8}\) for the length \(L\) of the interaction's complete
closed-path support. In particular, \(A_3\) bounds the Hessian's weighted
first spatial moment and \(A_4\) bounds its second spatial moment.

Here is a direct verification that includes the spatial and analytic losses.
Each summand of the first term in (3) expands into four normalized Wilson
traces. Their total absolute coefficient is \(2|K_j(z)|\), and each word
has length
\[
 L=2|z|_1+8.
\]
Averaging path orders does not increase that coefficient sum. For one
normalized trace, the coefficient majorant on (5) is
\(e^{3Ls_*/2}\). If the first derivative is fixed at one scalar coordinate,
the sum over translates of the number of its appearances is at most \(L\).
Each further derivative has at most \(3L\) scalar choices, with generator
norm \(1/2\). Thus the row sum for the \(m\)-th derivative, including
the six plaquette orientations and all four words, is bounded by
\[
 12M_K\,\frac L2\left(\frac{3L}{2}\right)^{m-1}
       e^{-\sigma|z|_1}e^{3Ls_*/2}e^{\sigma L/8}
\]
before summing over \(z\). Since \(s_*\le\sigma/24\), the last two
exponentials use at most \(3\sigma|z|_1/8+3\sigma/2\).
The remaining decay is at least \(5\sigma/8\), and
\(e^{3\sigma/2}<2\). This is less than the nonlocal part of (7).
The correction in (3) is exactly the local word combination
\(3-4\operatorname{Tr}U_p/2+\operatorname{Tr}(U_p^2)/2\).
Its lengths are four and eight. The same estimate is below the second term
of (7). The same count with one or two factors of endpoint distance is
bounded by replacing \(L^2\) with \(L^3\) or \(L^4\). This proves all
the stated coefficient and moment bounds. All multiple appearances of a
link in a word are counted; winding words are not dropped.

For the finite-support inverse theorem, the background support units must
also be fixed. Matrix endpoints of \(H_0\) are fine nonforest edges, while
its staircase background variables are coarse edges. Embed a coarse edge
at its fine root and include its three-step root path; connect each fine
word occurrence to the relevant cell roots along the actual forest paths.
Each such connector has length at most eight. Counting both endpoints,
one may use the conservative augmented support length
\[
 L_{\rm augmented}\le17L+16.
\]
This support contains every differentiated matrix endpoint and every coarse
background variable on which that atom depends. For a common atom exponent
\(0<\beta\le\sigma/512\),
\(e^{\beta L_{\rm augmented}}\le2e^{\sigma L/8}\).
Thus twice the constants (7), with the displayed augmented supports, are
valid atom bounds for the mixed fine/coarse finite-support inverse lemma.
The preceding real Hessian and spatial-moment estimates remain (7);
the extra factor is explicitly reserved only for this background-support
conversion. The finite-range soft-kernel atoms use the same convention.

At the staircase center, each relative averaged path is a product of
exponentials whose generators are unitary conjugates of the original Pauli
generators. Consequently the complete normalization calculation in
exact_normalization.md applies with exactly the same majorants, even when
the coarse links themselves are far from the identity. Its first derivative
vanishes, and its quadratic term gives the actual path derivative \(B_E\):
\[
 \left\|-g^2\log K+g^2\log\frac{e^{4/g^2}}{Z(4/g^2)}
                         -\frac12|B_Eu|^2\right\|_s
 \le324000s^3+5400g^2s^2,
 \quad 0<s\le1/480,\quad g\le1/4.                \tag{8}
\]
This is an all-degree identity and bound for the actual normalized kernel.
It includes its denominator. A scalar coordinate occurs in at most eight
coarse-edge supports. Therefore the quadratic correction to
\(B_E^{\dagger}B_E\) has scalar row and column sums at most
\[
 86400g^2.                                                     \tag{9}
\]
Each such support has at most 162 sites and endpoint distance at most 11.

For later analytic differentiation, use (8) at \(2s_*\). A third derivative
at radius \(s_*\) costs at most \(48/(2s_*)^3\) times that coefficient
norm. Its support weight \(e^{162\sigma/8}\) is less than two. Thus the
following explicit constant safely bounds the full weighted coefficient
row and column sum of the third derivative of (6):
\[
 B_3=A_3+500000000+\frac{5000000}{s_*}.
                                                               \tag{10}
\]
In particular its Hessian changes by at most
\(B_3\|u-v\|_\infty\) in the corresponding weighted row and column norm
inside the polydisc of radius \(s_*\), provided the straight segment stays
there. No smallness of \(g^{-2}\) was used: (6) is dimensionless.

## 3. A uniform intrinsic curvature domain and the actual Hessian gap

Let
\[
 M_g=2723675232,\qquad C_4=A_4+11000000.
\]
Choose a power of three \(R\ge9\) satisfying
\[
 R^2\ge\pi^2M_g C_4,
 \qquad e^{-\sigma R}\le\frac1{16M_gA_2}.
                                                               \tag{11}
\]
The following explicit conditions are sufficient:
\[
 \begin{aligned}
 \sup_{\bar p}\|\mathbf1-\bar U_{\bar p}\|
      &\le\delta_{\rm c},\qquad
 \delta_{\rm c}\le
      \min\left\{1,\frac1{96M_gR(A_3+1)}\right\},\\
 0<g&\le1/4,\qquad
 g^2\le\frac1{691200M_g}.
 \end{aligned}                                                  \tag{12}
\]
Here \(\delta_{\rm c}\) is a bound on fundamental coarse plaquette
curvature, not on coarse link logarithms. Perform the gap proof first on
the infinite periodic cover. The exact quotient lemma in
[cover_quotient_gap.md](cover_quotient_gap.md) will then pass it to every
finite torus compatible with the actual cell partition, with no minimum
size. Flat holonomies and root rotations are arbitrary.

To prove the cover gap, take a cosine partition on cell coordinates exactly as in
curved_fermion_reference.md, with centers separated by \(R\). A window has
support in \(2R\) cells per coordinate. Surround it by a box of \(4R\)
coarse cells, including its bounding vertices. On this larger box make the
exact coarse axial gauge change from one corner, and extend each root
rotation constantly over its fine cell. Every coarse link in the box then
satisfies
\[
 \|\bar U_e^{\rm local}-\mathbf1\|
                 \le12R\delta_{\rm c}.                       \tag{13}
\]
The based link loop has an exact ordered filling with at most \(12R\)
plaquettes. The bound follows by telescoping their complete unitary
products; it is not an Abelian Stokes approximation. Every fine staircase
link in that box obeys the same bound, and its internal forest stays the
identity.

Compare the Hessian of (3), compressed to the smaller window, with the
infinite-lattice free Hessian on a zero-extended forest-coordinate vector.
For every loop entirely inside the larger box, telescoping its background
factors bounds the derivative difference by its length times
\(12R\delta_{\rm c}\). The word estimate of section 2, with one spare
factor of length, bounds the sum by
\(12R\delta_{\rm c} A_3\). This estimate is directly on the matrix
products; no path of coordinate logarithms between the local background
and the identity is needed.

A loop contributing a derivative inside the smaller window and leaving the
larger one has \(|z|_1\ge2R\). Indeed the geometric padding is at least
\(3R-2\) fine steps, while the diameter of its closed path is at most
\(|z|_1+4\); use \(R\ge9\). Its actual and free derivative tails together
are bounded by \(2A_2e^{-\sigma R}\). All integer displacements in the
cover action are present. The proof uses ordinary cover boxes and does
not classify a short seam-crossing path as a long winding contribution.

In the forest chart, every translated straight path has three links and
crosses exactly one staircase boundary. Its first variation transports
each input through at most one coarse link. Thus \(B_E\) has block row
sum at most three and column sum at most \(1/27\). In the local gauge (13),
\(\|\operatorname{Ad}\bar U-1\|\le2\|\bar U-1\|\) gives
\[
 \|B_E-B_0\|\le\frac23(12R\delta_{\rm c}),
 \qquad
 \|B_E^{\dagger}B_E-B_0^{\dagger}B_0\|
                   \le\frac49(12R\delta_{\rm c}).           \tag{14}
\]
Both \(B\) operator norms are at most \(1/3\). Equation (9) is the
remaining actual normalized-kernel Hessian correction.

The complete free conditional Hessian has gap \(1/M_g\), including on
the infinite lattice, by the same full forest inequality. Therefore
(11)–(14) give the local compressed bound
\[
 \mathcal S_j''(0;\bar U)\big|_{\rm window}
 \ge\left(1-\frac18-\frac18-\frac18\right)\frac1{M_g}
       =\frac5{8M_g}.
                                                               \tag{15}
\]
All basis changes here are fixed unitary changes on the complete link-color
space. They commute with the scalar cosine windows.

The exact localization error kernel for any Hessian matrix is
\[
 \left(\sum_z h_z\mathcal S_j''h_z-\mathcal S_j''\right)(e,e')
 =-\frac12\mathcal S_j''(e,e')
                   \sum_z(h_z(e)-h_z(e'))^2.
\]
The window functions are constant on the cell assigned to the starting
site of an edge. Their squared difference is bounded by
\(\pi^2|x(e)-x(e')|_1^2/(4R^2)\).
The reference second spatial moment is bounded by \(A_4\). For the kernel,
the free part has block row sum \(1/9\), the correction is (9), the range
is 11, and the extra support weight is less than two. For \(g\le1/4\),
the conservative added constant 11000000 bounds both scalar-entry first
and second weighted moments. The entire localization error is consequently
at most
\[
 \frac{\pi^2 C_4}{8R^2}\le\frac1{8M_g}.
\]
Combining this with (15) proves the full cover gap. The reference and
normalized-kernel Hessians have summable first moments by section 2 and
are periodic on a periodically repeated background. Termwise
differentiation of the full word sum shows that the finite Hessian is
exactly their periodized quotient. Equation (5) of cover_quotient_gap.md
therefore passes the same inequality to every finite torus. In both cases,
\[
 \boxed{\mathcal S_j''(0;\bar U)\ge\frac1{2M_g},
       \qquad\|\mathcal S_j''(0;\bar U)^{-1}\|\le2M_g.}
                                                               \tag{16}
\]
This is a full conditional gauge Hessian bound on a nonflat, intrinsically
specified compact background. The original kernel normalization correction
has been included.

## 4. Uniform exponential inverse bounds and the nonlinear force

Set
\[
 \tau=\min\{\sigma/16,(8M_g C_4)^{-1}\}.
                                                               \tag{17}
\]
Exponential distance conjugation changes the Hessian by at most
\(\tau C_4\le1/(8M_g)\). Neumann inversion of (16) gives the conservative
complete block estimate
\[
 \|\mathcal S_j''(0;\bar U)^{-1}(e,e')\|
               \le4M_g e^{-\tau\operatorname{dist}(e,e')}.
                                                               \tag{18}
\]
For example the weighted scalar-entry row and column sum at exponent
\(\tau/2\) is bounded by
\[
 B=48M_g e^\tau
       \left(\frac{1+e^{-\tau/2}}{1-e^{-\tau/2}}\right)^4.
                                                               \tag{19}
\]
The factor accounts for all four edge orientations and three colors;
the harmless endpoint displacement is included in \(e^\tau\).

Let
\[
 S_0(q)=\left(\frac{1+q}{1-q}\right)^4,\qquad
 S_1(q)=\frac{8q(1+q)^3}{(1-q)^5},\qquad
 F=12M_K[S_0(e^{-\sigma})+S_1(e^{-\sigma})]+6.
                                                               \tag{20}
\]
The actual force at the staircase center satisfies
\[
 \boxed{\|\mathcal S_j'(0;\bar U)\|_\infty
                                      \le F\delta_{\rm c}.}   \tag{21}
\]
For (3), \(\|f_p\|\le2\delta_{\rm c}\). A fine link belongs to six
plaquettes, and one scalar derivative of their curvature has norm at most
one. Differentiating the two curvature factors gives
\(12M_K S_0(e^{-\sigma})\delta_{\rm c}\).
Differentiating a connecting adjoint transport has generator norm one;
the translate count is at most \(|z|_1\). It contributes at most
\(12M_K S_1(e^{-\sigma})\delta_{\rm c}^2\).
For the correction in (3), use
\(1-\operatorname{Tr}U_p/2\le\delta_{\rm c}^2/2\) and
\(|\partial(\operatorname{Tr}U_p/2)|\le\delta_{\rm c}/2\);
the six incident plaquettes contribute at most \(6\delta_{\rm c}^3\).
Since \(\delta_{\rm c}\le1\), their sum is (21).
The exact soft kernel has zero first derivative at the center because all
81 paths equal \(\bar U\); the numerator and the determinant of the
quaternion average both have vanishing first derivative. No linear force
from its denominator has been omitted.

Equations (10), (18)–(21) provide explicit inputs for a local analytic
stationary-mean theorem. They also explain why the linear force cannot be
discarded as a perturbation divided by \(g^2\): the controlled quantity
is the dimensionless force, and the mean must actually be solved.

## 5. Scope left for the integration theorem

The new facts proved here are the intrinsic curved Hessian gap, its uniform
decay, the complete complex coefficient bounds and the actual force estimate
for the specific compact reference and normalized kernel. They do not
identify (3) with a later interacting gauge density. The full difference,
all induced Majorana terms, source marks and scalar normalization must stay
in the interaction.

A stationary mean, connected finite-support dependence of its inverse and
of the fermionic reference, and a joint gauge/Grassmann integration estimate
in those norms are still needed to combine this lemma with C11. In
particular pointwise exponential decay alone is not silently substituted
for a connected analytic background representation.
