# Independent review of the intrinsic curved gauge Hessian

**Reviewer:** `stage35_compact_covariance`, 24 November 2026.
Reviewed [curved_gauge_hessian.md](../gauge/curved_gauge_hessian.md), including
its subsequent full-volume extension through
[cover_quotient_gap.md](../gauge/cover_quotient_gap.md).
This reviewer did not author that proof. The staircase and loop reference
used by it were written by this reviewer and separately submitted to the
hierarchical-source reviewer.

**Verdict:** the conditional Hessian, its analytic coefficient bounds,
inverse decay and the full force estimate pass at the explicitly stated
intrinsic curvature domain on every finite torus compatible with the actual
cell partition. These are estimates for the
concrete compact reference and normalized soft kernel. They do not identify
the reference with an interacting blocked density, construct its stationary
mean, or prove connected background dependence. No C11 completion follows
from this lemma alone.

## 1. The action and the differentiated variables are explicit

The action is the complete gauge-invariant loop reference, including the
quartic correction which makes depth zero exactly Wilson. It keeps every
integer winding path. Its later-depth free Hessian is the actual repeated
averaged Hessian. The proof never infers positivity of a covariantized
kernel from positivity of its Fourier symbol at a flat field.

The differentiated variables are all 244 nonforest relative links in the
staircase coordinates. The actual gauge kernel, including its denominator,
enters the dimensionless conditional action. Its constant value at the
staircase is subtracted only from this definition; it remains an exact
factor of the physical partial integral. The orbit coordinates remain
in their full normalized Haar integrals.

## 2. Analytic coefficients and normalization corrections

The complete loop word has length at most \(2|z|_1+8\). For a fixed first
scalar derivative, the translate count of its appearances is at most that
length. Each subsequent derivative sums at most three color choices at
each word position and contributes generator norm \(1/2\). This gives the
displayed derivative row estimate, including repeated occurrences and
winding words.

At the specified analytic radius, the analytic and support weights cost
at most

\[
 \frac{3\sigma}{8}|z|_1+\frac{3\sigma}{2}.
\]

Since the initial coefficient decays with exponent \(\sigma\), the sums
defining \(A_m\) are conservative for all four derivative orders. Their
large numerical factor covers the six orientations, all four Wilson words
and the ultralocal correction. The same count with one or two powers of
distance gives the claimed Hessian moments. No support-size limit is
silently introduced.

The whole-kernel coefficient estimate on radius \(s\) bounds the quadratic
correction by \(5400g^2s^2\). A second derivative gives at most 10800 per
coarse-edge term; at most eight such supports contain a fixed variable.
The resulting row and column bound is therefore exactly
\(86400g^2\). All three colors are already included in the coefficient sum.

At radius \(2s_*\), the conservative three-derivative cost
\(48/(2s_*)^3\), eight-support count and support weight less than two are
bounded by the displayed addition
\(500000000+5000000/s_*\). The full third derivative constant is therefore
sufficient for the stated Hessian Lipschitz estimate.

## 3. Local gauge comparison includes the whole support

The coarse axial gauge is made on the larger box before comparison. Its
based-link word has at most \(12R\) plaquette factors. Telescoping products
of unitary matrices gives the exact bound \(12R\delta_{\rm c}\), with no
commutative Stokes substitution. Block-constant extension preserves the
identity forest and makes every staircase background link in that box
equally close to identity.

For a loop entirely in the box, comparison of differentiated matrix
products costs one extra power of its length. The \(A_3\) count bounds
this by \(12R\delta_{\rm c}A_3\). Inserted Pauli generators are not
compared by differentiating a global gauge choice; the local gauge is
fixed during this comparison.

An interaction on the cover meeting the inner window and leaving the padded box has
integer displacement length at least \(2R\). The fine geometric padding
is at least \(3R-2\), the loop diameter is at most \(|z|_1+4\), and
\(R\ge9\) suffices. The actual and free tails are then bounded by
\(2A_2e^{-\sigma R}\). The proof now takes place on ordinary boxes of the
infinite periodic cover. A short path across the displayed finite seam is
an ordinary short cover path; it is not assigned to this tail merely because
of the chosen fundamental domain. Every integer displacement remains.

The full-volume extension was checked separately. Repeating an arbitrary
finite complete vector on \(m^4\) period cells gives norm square multiplied
by \(m^4\). For displacement by \(n\) periods, the pair-count deficit is
at most \(m^3|n|_1\). Absolute zeroth and first matrix moments then bound
the normalized quadratic-form difference by
\((M_1+4M_0)\|v\|^2/m\). Its limit transfers the full cover gap to the
exact finite quotient. The Hessian of the finite loop action is exactly
this quotient: the chain rule sums all lifted occurrences of each finite
link, including multiple appearances in a winding word. The normalized
soft-kernel term has the same property. The word coefficient estimates
justify differentiation and periodization term by term.

Consequently no padded box needs to embed in the displayed finite torus,
and the old minimum-size restriction is absent. All compatible finite
period lists, including small periods and arbitrary aspect ratios, are
covered by this proved extension.

## 4. The conditional gauge block and the gap constants

The 81 straight-path derivatives each transport a varied link through at
most one coarse background link. Their block row and column sums are
therefore at most three and \(1/27\), with operator norm at most \(1/3\).
If the local coarse links differ from identity by at most \(\varepsilon\),
the adjoint transport difference is at most \(2\varepsilon\). The same
row and column calculation gives

\[
 \|B_E-B_0\|\le\frac23\varepsilon,
 \qquad
 \|B_E^\dagger B_E-B_0^\dagger B_0\|
                       \le\frac49\varepsilon.
\]

For a vector in the smaller window, every coarse output entering this
calculation lies in the padded box. Thus the local smallness condition
is enough; a global link-logarithm bound has not been used.

The curvature comparison, long-loop tail and actual finite-width kernel
correction each cost at most \(1/(8M_g)\) under the three explicit
inequalities. The local compressed gap is consequently

\[
 \frac1{M_g}-\frac3{8M_g}=\frac5{8M_g}.
\]

The tensor cosine windows have squared sum one and their complete squared
difference obeys the claimed cell-distance bound. Because they are constant
on each cell, they preserve the forest-coordinate subspace. The exact
localization identity has factor \(1/2\); its Schur bound is
\(\pi^2C_4/(8R^2)\), at most \(1/(8M_g)\). The added kernel moment
constant 11000000 is conservative even after converting three-color block
sums to scalar-entry sums. The full gap is thus

\[
 \frac5{8M_g}-\frac1{8M_g}=\frac1{2M_g}.
\]

The same weighted first moment bounds exponential conjugation. The chosen
\(\tau C_4\le1/(8M_g)\) is at most one quarter of the proved gap.
The inverse bound \(4M_g\) and its decay therefore follow by a convergent
Neumann estimate. The stated scalar row and column constant includes all
four orientations and all three colors.

## 5. The force estimate retains the nonstationary term

At the staircase, each complete plaquette curvature matrix has norm at most
\(2\delta_{\rm c}\); one scalar link derivative has norm at most one.
The six incident plaquettes and the two differentiated curvature factors
give the first force contribution
\(12M_KS_0(e^{-\sigma})\delta_{\rm c}\).

A connecting adjoint transport has generator norm one. Its translate
appearance count is at most \(|z|_1\), and the two curvature factors each
have the bound just stated. The action factor \(1/2\) gives the second
contribution \(12M_KS_1(e^{-\sigma})\delta_{\rm c}^2\).
Finally,

\[
 1-\tfrac12\operatorname{Tr}U_p\le\delta_{\rm c}^2/2,
 \qquad
 \left|\partial\bigl(\tfrac12\operatorname{Tr}U_p\bigr)\right|
                      \le\delta_{\rm c}/2
\]

give \(6\delta_{\rm c}^3\) for the quartic correction. The complete gauge
kernel has zero first derivative at this center because all its path
values coincide. Its denominator has no omitted linear derivative.
The announced \(F\delta_{\rm c}\) bound follows for
\(\delta_{\rm c}\le1\).

This proves a small dimensionless force, not a zero force. Dividing the
linear term by \(g^2\) before solving the mean would invalidate the
small-interaction argument. The later stationary construction must use
the actual inverse and this actual force, and must prove local dependence
of the resulting mean. Those conclusions are outside the reviewed lemma.
