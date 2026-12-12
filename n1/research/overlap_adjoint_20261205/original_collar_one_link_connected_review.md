# Separate internal AI review: original collar and one-link connected sources

Human operator: Li Botao (李博滔). Reviewer: ChatGPT GPT-6 Astra Pro
`/root/gate_audit`. Author: ChatGPT GPT-6 Astra Pro `/root`.
12 December 2026, Asia/Shanghai. Issue 305, adjoint overlap.
Input main: `46e4833947d6dbacaab3a176084274671ddeb27a`.

**Decision: accept the stated full-support one-link conditional theorem
and its complete-source bound. No completion or grade change.**

This is a separate internal AI analytic review, not external human
refereeing, cross-family grade approval or formal verification. During
drafting I supplied a preliminary independent calculation of the radial
convolution normalization and the lower curvature constant. This review
discloses that interaction and examines the complete final argument,
including the gauge coordinates, determinant, source mixture and scope.
The companion receipt binds the reviewed proof and executed checker.

## 1. Literal convolution, support and curvature

The original bump has radius `2 arcsin(1/480)`. Two open balls of that
radius intersect precisely when their centers are separated by less
than twice the radius. Its positive convolution support is therefore
exactly the one stated in the proof. This is an equality for the
original smooth weight, not a new restriction of its integration.

I derived the radial Haar integral separately. Normalized Haar on the
unit three-sphere gives the prefactor `1/(pi sin theta)` after the
relative polar-angle substitution. Euclidean three-dimensional radial
convolution gives `2 pi/theta` multiplying the same double integral.
Their quotient is `theta/(2 pi^2 sin theta)`. At zero it reproduces
the original normalized integral of the squared bump. On the relevant
support the angular sum is less than pi, so no wrapped interval is
missing.

Both Euclidean Hessian eigenvalues in equation (5) are at least
115200. The comparison of the unsquared denominator to `cos r`, and
`sin r/r >= cos r`, justify this also away from the origin. The
additional negative logarithm of the sinc factor is convex. I checked
the strong-convexity subtraction in equation (6): the residual joint
potential is convex in both integration variables, leaving exactly
the quadratic coefficient 28800 in the marginal variable. Prékopa's
Theorem 6, printed page 342, supplies the marginal step, including
zero extensions on convex supports. I inspected that primary theorem
at the URL in the proof.

The passage back to the three-sphere pays both curvature corrections.
The radial lower bound is 57599. For the tangential directions,
`theta cot theta >= cos theta` and the exact endpoint identity give

\[
57600\cos(4\arcsin(1/480))-1
=57597+1/115200.
\]

The correction terms in equation (7) are nonnegative and below one
by the displayed sine inequalities. Thus 57597 is a valid common
lower bound on the whole positive support. No bounded collar
logarithmic derivative is used.

## 2. Actual fiber coordinates and boundary passage

The original 81-site increasing-coordinate tree has 80 nonroot
frames and includes the two prefix links of each straight coarse
edge. In the fixed-coarse-link disintegration, its last link carries
the prescribed coarse link after the tree change. The remaining
counts are exactly

\[
324-4=320=80+240.
\]

The successive translations have Haar Jacobian one. Root frames stay
fixed; the 80 frame variables remain in the integral. Transforming
all fine fermions and their rows by those real adjoint frames has
Berezin determinant one. The actual tree average becomes constant
with coefficients `1/9`. Thus varying any of the 240 remaining free
links changes the literal fine Wilson operator and leaves `Q`
unchanged. The preserved original source tags can consequently be
held fixed for this conditional calculation. This would not be true
for arbitrary gauge-dependent rows; equation (25) correctly pays
their additional derivatives instead of claiming the same constant.

Each free link occurs once in each of its six incident plaquettes.
With the exterior fixed, each positive support is an isometric small
geodesic ball. Their nonempty intersection is geodesically convex.
Shrinking the radii exhausts this intersection; positive conditional
mass guarantees that all sufficiently small shrinkages are nonempty.
On each inner convex domain the density and its derivatives are
smooth up to the boundary. The integrated Neumann Bochner estimate
has nonnegative boundary second fundamental form, including the
convex approximation at intersections. Passing normalized integrals
to the union proves the stated inequality for smooth tests; its
Dirichlet form closure gives the Sobolev version. This argument does
not require uniform boundedness of derivatives at the original
vanishing boundary.

## 3. Complete lifted determinant and spectral gap

I checked that the two hopping endpoints, both spin eigenspaces and
all adjoint colors are present in equation (11). The complete first
marked trace norm is 16 and the second is 32. The operator-norm bound
four is conservative. The imaginary resolvent representation gives

\[
\|\partial D_m\|\le 2\sqrt2<3,\qquad
\|\partial D_m\|_1\le8\sqrt2<12,
\]
\[
\|\partial^2D_m\|_1
\le16\sqrt2+256/\pi<128.
\]

These bounds use the original full Wilson gap and have no physical
massless inverse. Multiplying by `1-m` can only decrease them in the
declared interval. With `Q` constant, the full Pfaffian derivative is
exactly equation (14), whose bound is 448032. Combining it with all
six gauge Hessians and Ricci curvature two yields

\[
6(57597)+2-448032=-102448.
\]

The rational cosine comparison establishes the claimed gap of at
least `3 beta` for `beta >= 2^16`.

The all-coupling alternative is valid as well. The first logarithmic
Pfaffian derivative is bounded by `156*12/2=936`. Any two points of
the conditional support can be joined inside it with length less
than `2/100`, so the logarithmic oscillation is below 19. The density
comparison costs `exp(19)` once: variance is minimized over constants
and the energy is compared in the opposite direction. No squared
oscillation factor is needed.

## 4. Every fine and retained source degree

Equation (17) agrees with the original plus-sign Gaussian integration
and contains the retained precision, mixed source mean and fine
source contact. The scalar is still `3^(-6 V_c) Pf(CL_m)`. Only its
conditional normalization is canceled; the final physical partition
is not substituted for it.

Accretivity on the original full space and the adjoint argument give
both `||G_m Q^T|| <= sqrt(156)` and `||Q G_m|| <= sqrt(156)`.
The derivative block estimates are consequently 1404, less than
10296, and 73008. Their symmetric block norm is bounded by the
maximum row sum 83304, below `2^17`.

For each complex quadratic coefficient, the three orthonormal link
derivatives contribute the factor three in its squared gradient.
The Poincare constant `1/(3 beta)` cancels that factor. The triangle
inequality in scalar `L^2` must be applied before summing all weighted
coefficients; the proof does so. The unordered pair sum is at most
one half of the squared total row budget. This gives precisely
`2^32/beta` in equation (21), without a source-count factor.

The mean quadratic is subtracted coefficientwise before exponentiation.
Even Grassmann elements commute, giving the exact logarithmic identity.
The centered norm is at most one quarter; its exponential remainder
cost is at most `2/3` times its second moment. At the limiting stated
budget and coupling,

\[
\frac{2^{33}}{3\cdot2^{16}\cdot16\cdot159^2}
=\frac{8192}{75843}<\frac18.
\]

The full logarithm majorant costs at most `8/7`. Hence the coefficient
`2^36/(21 beta)` is correct. This bounds the whole generated
nonquadratic logarithm. It is not a fourth-degree truncation.

At mass zero, only `L_m` is inverted and it retains its positive
uniform gap. Every original fine coordinate, saturation coefficient
and contact remains in the generating polynomial. This does not
bound the change from the lifted scalar to the final physical vacuum
denominator.

## 5. Executed verification and acceptance boundary

I independently ran

```sh
python3 -I -B check_original_collar_one_link.py
```

Result: **45 exact assertions passed**. I also separately compared
all six repository input files against the manifest's Git blob,
SHA-256 and byte count; all matched. The checker verifies full marked
matrices, exact radial identities and rational constants. The convex
integration, boundary passage and coefficient estimates are analytic
arguments reviewed above, not consequences of the finite fixtures.

The accepted result concerns an actual continuous one-link
conditional of the first physical fiber, at arbitrary admitted
exterior and coarse data with positive conditional mass. It is new
relative to the inspected small product-patch and binary charge-orbit
inequalities. It does not provide a joint gauge-fiber gap, relative
component weights, a fixed source radius per site in arbitrary
volume, the final physical normalization, next-input admission or an
arbitrary-depth induction. C14–C18 and B08.5 retain their existing
statuses and grades.
