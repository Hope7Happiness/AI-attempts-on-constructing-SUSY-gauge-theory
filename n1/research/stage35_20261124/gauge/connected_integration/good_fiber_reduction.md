# Exact GOOD-fiber reduction and its complete analytic majorant

**24 November 2026. Wilson–Majorana; analytic input for the C11 cluster
application. No claim about the compact complement or an infinite
iteration is made here.**

The gauge normalization is
`S_W=4 sum_p(1-Tr_fund U_p/2)` and the weight is `exp(-S_W/g^2)`.
The common mass interval remains `|m|<=1/2592`. The conditional fine
matrix is always `L=D_W+Q^dagger Q`, with its full Majorana Pfaffian.

## 1. Flat backgrounds, including every flat holonomy

Fix any flat compact coarse connection. Its four commuting torus
holonomies are unrestricted. Extend it to fine links by putting the
within-cell links to identity and putting the prescribed coarse link
on every fine edge crossing the corresponding cell face. This is an
exact compact flat fine connection. In particular every increasing
coordinate forest link is identity, and the last link of each specified
three-link coarse edge is its coarse link.

This is a chart center, denoted by a subscript `0`; it is not a condition
that the physical torus holonomies vanish. The same construction is
available after arbitrary coarse root gauge rotations. Choose relative
Pauli logarithms for the actual 240 free links and the four prescribed
coarse links per cell. Write those already standard link logarithms
as `u` and `bar A`. The last links are exactly the prescribed coarse
links and have relative logarithms `bar A`, independent of the free
variables. The original triangular Haar disintegration and the
root-identity forest gauge change both have unit group Jacobian.

The exact compact product identities of
[`compact_coercivity.md`](../../quartic/compact_coercivity.md) can be
differentiated at this flat background. Each plaquette factor at the
center is identity; the factors which conjugate its derivative are
unitary. A free-link closed word has derivative equal to its free
variation, up to one orthogonal adjoint transport; the prescribed
coarse return has zero variation. The same row and column counts
18 and 36 therefore give

\[
 \sum_{e\ {\rm free}}|u_e|^2
 \le648\sum_p|\delta U_p(u,0)|^2.                 \tag{1}
\]

Here `delta U_p` is the complete linear plaquette variation in Pauli
coordinates. No choice of color or spinor subspace is involved.

Let `H_ff`, `H_fc`, `H_cf`, and `H_cc` be the free/free, free/coarse,
coarse/free, and coarse/coarse blocks of this actual quadratic gauge
form. Its full expression and the bounds are

\[
 S_W^{(2)}(u,\bar A)
 =\frac12u^TH_{ff}u+u^TH_{fc}\bar A
             +\frac12\bar A^TH_{cc}\bar A,
 \qquad
 \frac1{648}\le H_{ff}\le24.                    \tag{2}
\]

The upper bound follows directly because a plaquette contains four
links and a link belongs to six plaquettes. More precisely every
block row and block column of the complete Hessian has sum of
three-color operator norms at most 24. Every nonzero off-diagonal
block joins two edges of one plaquette, whose midpoints have fine
graph distance at most one. All bounds are uniform in the flat
holonomies.

## 2. Exact quadratic completion, with an explicit local mean

For the reconstruction bound put

\[
 \sigma=-\frac14\log\left(1-\frac1{15552}\right),
 \qquad
 K_g=2592e^{2\sigma}
       \left(\frac{1+e^{-2\sigma}}{1-e^{-2\sigma}}\right)^4,
 \qquad
 B_g=3\left(1+24e^{2\sigma}K_g\right).           \tag{3}
\]

These constants depend on neither volume nor scale. To verify them,
the operator `1-H_ff/24` has norm at most `1-1/15552` and propagation
range one in edge-midpoint distance. Its exact geometric series gives

\[
 \|(H_{ff}^{-1})(e,e')\|
 \le648\left(1-\frac1{15552}\right)^{
                        \lceil\operatorname{dist}(e,e')\rceil}.
                                                               \tag{4}
\]

After multiplying by `exp(2 sigma dist)`, summing over the four fine
edge directions and then over the integer lattice proves row and
column bounds at most `K_g`. The factor `e^(2 sigma)` in (3) accounts
for the at most unit displacement between two edge midpoints and
their initial integer sites. The cross Hessian has weighted row and
column sums at most `24 exp(2 sigma)`. The factor three in `B_g`
also bounds the absolute coordinate sums of every three-color matrix.

Define the mean only as the exact linear completion

\[
 u_*=-H_{ff}^{-1}H_{fc}\bar A,
 \qquad u=u_*+g\phi.                            \tag{5}
\]

There is no assertion that `u_*` is the nonlinear saddle. Algebra gives

\[
 \frac{S_W^{(2)}(u,\bar A)}{g^2}
 =\frac12\phi^TH_{ff}\phi
 +\frac1{2g^2}\bar A^T
       (H_{cc}-H_{cf}H_{ff}^{-1}H_{fc})\bar A.   \tag{6}
\]

All nonlinear terms remain in the remainder below. In particular,
using a linear mean in (5) does not neglect a nonlinear reconstruction
correction.

## 3. A genuine product-ball GOOD integral

For `0<g<1` choose

\[
 R=g^{-1/8},\qquad r=g^{-1/16},\qquad
 |\bar A_{e,b}|\le\frac{gR}{4B_g},
 \qquad
 {\rm GOOD}:\ |\phi_e|_{\mathbb R^3}\le R
                 \quad\hbox{at every free link}.               \tag{7}
\]

The coarse logarithm bound is a specified local chart domain. It
holds in each fixed flat chart, with identical constants. The flat
center may have arbitrary commuting global holonomies. The remaining
coarse configurations and the complementary free-link region are
not discarded; this note does not estimate them.

For power-series estimates let each component of `phi` have complex
radius at most `2R`. Equations (3), (5), and the row/column bounds show
that the absolute coefficient sum of every reconstructed fine link
coordinate, including connecting-path weights, is at most

\[
 2gR+\frac{gR}{4}\le3gR.                       \tag{8}
\]

The coarse-last coordinates satisfy the same bound. If `3gR<=1`,
the entire real domain lies in the injective principal exponential
chart. Its conditional Haar measure is exactly

\[
 \left(\frac{g^3}{16\pi^2}\right)^{240V_c}
 \prod_{e\ {\rm free}}
 \left[\frac{\sin(|u_e|/2)}{|u_e|/2}\right]^2d^3\phi_e.
                                                               \tag{9}
\]

Thus the characteristic function in (7) is an actual ultralocal
product of balls for this physical partial integral. No new
admissibility boundary is imposed on the full Wilson theory.

## 4. The exact determinant and full retained/source Gaussian

In forest coordinates `Q` is constant. Set `G_0=L_0^(-1)` and
`D'_0=3-3QG_0Q^dagger`. They remain the complete fine and coarse
spinor/color matrices. Write the complete fine source spinor as
`eta`, with all its odd coordinates placed on the left. Its exact
quadratic exponent at a general link field is

\[
 \begin{aligned}
 &-\frac12\chi^TCD'(u,\bar A)\chi
 +\sqrt3\,\eta^TG(u,\bar A)Q^\dagger\chi
 -\frac12\eta^TG(u,\bar A)C^{-1}\eta.             \tag{10}
 \end{aligned}
\]

Every position, color, spinor index and original source coefficient
is included in (10). An arbitrary finite ordered list of original
rows is inserted by its exact linear source map. Gauge-dependent
row insertions retain their declared support and analytic norm.

Factor (10) evaluated at `u=0,bar A=0` **exactly**. The remaining
even polynomial in the exponent is the complete difference of
(10), not its fourth-degree part. In particular the massless
retained quadratic `-chi^T C D'_0 chi/2` is never assumed small.

The full GOOD density is then exactly the following expression:

\[
 \begin{aligned}
 &3^{-6V_c}
 \left(\frac{g^3}{16\pi^2}\right)^{240V_c}
 \det(2\pi H_{ff}^{-1})^{1/2}\,
 \mathcal W_f(U_0,m)\\
 &\quad\times
 \exp\left[-\frac1{2g^2}\bar A^T
       (H_{cc}-H_{cf}H_{ff}^{-1}H_{fc})\bar A\right]\\
 &\quad\times
 \exp\left[-\frac12\chi^TCD'_0\chi
 +\sqrt3\eta^TG_0Q^\dagger\chi
 -\frac12\eta^TG_0C^{-1}\eta\right]\\
 &\quad\times\int d\gamma_{H_{ff}^{-1}}(\phi)
       \prod_{e\ {\rm free}}\mathbf1_{\{|\phi_e|\le R\}}
       \exp[V_1(\phi;\bar A,\chi,\eta)].          \tag{11}
 \end{aligned}
\]

The normalized real Gaussian in (11) has the displayed covariance.
The potential `V_1` is **defined by equality**: it is minus the full
Wilson Taylor remainder beyond degree two divided by `g^2`, plus
the full relative Haar logarithm, plus
`log W_f(U,m)-log W_f(U_0,m)`, plus the entire difference of (10).
None of its terms is truncated. The inverse in (10) and (11) is
only the gapped fine inverse.

If original sources were specified before fixing the forest, their
rows must first be transformed by the actual forest gauge rotations.
The unused gauge-orbit variables remain in the expression as compact
parameters, with their normalized product Haar integration performed
on the full polynomial (11). They cannot be dropped from a colored
source coefficient by declaring the orbit volume to be one. Their
adjoint actions are orthogonal, preserve the source-row Hilbert norms,
and use only the original cell forest paths. Conditional Haar
integration is a contraction of the C10 coefficient norm. This keeps
the exact original source polynomial, including coefficients that
vanish after the orbit average.

## 5. Nonlinear coefficient bounds with all endpoints retained

Use the existing constants `a,rho,K,W,A` in
[`determinant_local_norm.md`](../../../stage30_20261124/wilson/fine/determinant_local_norm.md).
In particular `W=36 exp(32a)`, the full fine inverse coefficient
norm is at most `B=8K/7`, and `A=492 B W` bounds a rooted logarithmic
Pfaffian derivative. The new letter `B` here is only the displayed
already proved inverse bound, not a changed covariance.

Choose one network weight smaller than
`min(a/8,sigma/8)`. Coefficient networks for the reconstruction in
(5) join the original vertex networks at their substituted link
arguments. Weighted row **and column** sums in (3) control anchors
at both an original endpoint and an external coarse link. The
coarse radius in (7) absorbs these substitution bounds.

In this section a rooted analytic norm sums absolute coefficient
norms, multiplied by the powers of their coordinate radii and the
exponential of their shortest connecting-network length. Its root
must be one of the actual gauge arguments or external endpoints of
the coefficient. This is the input coefficient norm of the cluster
theorem. The later conversion to the C10 norm on **all** sites in
a declared connecting support costs a fixed geometric factor;
that conversion is recorded in the cluster application, not set to
one here.

For an unreconstructed coordinate radius `s<=min(1,4rho)`, the
following scalar rooted analytic estimates hold:

\[
 \begin{aligned}
 \|S_W-S_W^{(2)}\|_{s,\,\mathrm{root}}
     &\le864e^{4a+6s}s^3,\\
 \|\log J\|_{s,\,\mathrm{root}}&\le e^a s^2,\\
 \|\log\mathcal W_f-\log\mathcal W_{f,0}\|_{s,\,\mathrm{root}}
     &\le3As.                                  \tag{12}
 \end{aligned}
\]

For the first line, a fundamental Pauli generator has norm `1/2`.
The four exponentials in one plaquette have absolute scalar series
bounded by `exp(6s)`. Its action coefficients of degrees at least
three therefore sum to at most
`4 sum_(n>=3)(6s)^n/n! <=144 exp(6s)s^3`.
A link lies in six plaquettes. Their four-site support costs at
most `exp(4a)`. This proves the coefficient 864, and includes all
noncommuting ordered products about the flat background.

For the second line, the exact convergent logarithm product gives

\[
 2\sum_{n\ge1}\frac{\zeta(2n)}n
      \left(\frac{3s^2}{4\pi^2}\right)^n
 \le\frac{s^2}{4}\frac1{1-3s^2/(4\pi^2)}\le s^2.
                                                               \tag{13}
\]

The last line of (12) follows by marking one of the three Pauli
directions at the anchor in the full derivative estimate. No
volume factor is introduced.

Here is an explicit all-spinor estimate for the difference of (10).
Let `h=2` be the unchanged retained exterior radius and let `h_eta`
be a fixed radius for a full fine source row. The two endpoint
costs, for a fine row and a specified external row, are bounded by

\[
 h_\eta+\frac{\sqrt3}{9}e^{8a}h,
 \qquad h_\eta+9\sqrt3e^{8a}h,                  \tag{14}
\]

The factor `1/9` is a fine row of `Q^dagger`; the factor 9 is a
coarse row of `Q`. A local two-form with a complete twelve-dimensional
spin/color matrix has exterior norm at most six times its matrix
norm times the squared row radius. For a differentiated kernel,
`partial G=-G(partial L)G`. The differentiated link kernel is
supported in at most 82 sites and has weighted row sum at most `W`.
Thus summing both endpoint positions costs `82 W B^2`, and the full
two-form coefficient, including both mixed terms, costs

\[
 \frac{12\cdot82}{2}\,WB^2
       \left(h_\eta+\frac{\sqrt3}{9}e^{8a}h\right)^2
 =492WB^2\left(h_\eta+\frac{\sqrt3}{9}e^{8a}h\right)^2.
                                                               \tag{15}
\]

Marking the three link coordinates multiplies (15) by `3s`.
For an anchor at a retained or source endpoint, the constant term
of `G-G_0` is zero, so the common coefficient radius gives
`||G-G_0||_(s,a)<=B s/(4rho)`. Summing the two possible endpoint
anchors gives the product of the two endpoint costs times
`3B s/rho`. Consequently the
complete difference of (10), in the norm with all gauge and external
anchors, is bounded by

\[
 \left[1476WB^2
       \left(h_\eta+\frac{\sqrt3}{9}e^{8a}h\right)^2
 +\frac{3B}{\rho}
       \left(h_\eta+9\sqrt3e^{8a}h\right)
       \left(h_\eta+\frac{\sqrt3}{9}e^{8a}h\right)\right]s.
                                                               \tag{16}
\]

The use of full matrix norms and complete exterior two-forms in
(15) retains spinor indices. It does not replace the matrix source
coefficient by a trace observable.

Substitute the reconstructed radius `s=3gR` from (8). Equations
(12)–(16) bound the **entire** analytic interaction in (11) by

\[
 \begin{aligned}
 &23328e^{4a+6}g^{5/8}+9e^a g^{7/4}\\
 &\qquad+
 3\left[3A+1476WB^2
       \left(h_\eta+\frac{\sqrt3}{9}e^{8a}h\right)^2
 +\frac{3B}{\rho}
       \left(h_\eta+9\sqrt3e^{8a}h\right)
       \left(h_\eta+\frac{\sqrt3}{9}e^{8a}h\right)\right]g^{7/8},
 \qquad 3g^{7/8}\le\min(1,4\rho).              \tag{17}
\end{aligned}
\]

All constants in (17) are explicit and independent of lattice
volume, spacing, the step label, and the common bare mass. The
bound is on the full coefficient series, not a finite Taylor jet.
It tends to zero with `g`.

## 6. What (11)–(17) do and do not prove

They establish an exact analytic input for a massive product-ball
Gaussian cluster expansion, while retaining the non-small critical
Majorana quadratic and every original source. They include the
complete compact nonlinear action, the Haar factor, the full fine
Pfaffian, all mean/contraction kernels, and the exact linear shift.

To conclude C11, the cluster theorem must still be applied in the
even exterior Banach algebra with its declared support, including
the boundary-derivative terms of the product cutoff. Its connected
output bound, the source derivative costs, and the distinction
between a fixed-chart theorem and a globally glued gauge functional
must be independently reviewed. This reduction alone is not that
conclusion.
