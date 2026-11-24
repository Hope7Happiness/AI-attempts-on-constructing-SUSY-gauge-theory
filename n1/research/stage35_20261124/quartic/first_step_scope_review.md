# Independent review of the first GOOD-fiber cluster application

**24 November 2026. Separate quartic work stream.**

Reviewed the actual reduction in
[good_fiber_reduction.md](../gauge/connected_integration/good_fiber_reduction.md)
and its
[cluster_application.md](../gauge/connected_integration/cluster_application.md)
against the hypotheses and proof operations of
[Lohmann, arXiv:1411.1107](https://arxiv.org/abs/1411.1107),
Theorems 1 and 4 and Section 6.1.

**Accepted scope:** one actual Wilson step, on the specified product
GOOD region, in a fixed flat chart, with the complete even exterior
source polynomial and analytic gauge-dependent marks. This is partial
C11 evidence. It does not integrate the full compact complement or
prove the uniform-step clause of C11.

## 1. Exact reduction and constants

The forest-coordinate Haar factor, four solved links, complete
constrained gauge Hessian, and quadratic center are the actual ones.
The scalar Gaussian covariance is the inverse of that constrained
Hessian. The conditional fine Majorana covariance is a different
matrix; the proof does not identify the two.

Quadratic completion is exact. The full non-small retained Gaussian,
fine Pfaffian at the flat chart center, all original source terms,
and the scalar normalization factors remain in equation (11).
The charge signs and the square-root-of-three mixed source factor
agree with the original Majorana block identity. Forest orbit
integration and its source transformations are retained.

I checked the analytic majorants leading to equation (17). The
Wilson term has the factor six for the plaquettes meeting an edge.
The three real color coordinates and the full twelve-dimensional
spin/color block factors occur in the determinant/source bounds.
With the reconstructed radius \(s=3gR\) and \(R=g^{-1/8}\), the powers
are

\[
 g^{-2}s^3=27g^{5/8},\qquad
 s^2=9g^{7/4},\qquad s=3g^{7/8}.
\]

They give the displayed coefficient 23328 for the gauge remainder
and the remaining coefficients in equation (17). Endpoint anchors
are included in addition to differentiated gauge-link anchors.

## 2. The theorem's analytic hypotheses

The actual cutoff is a product of three-dimensional Euclidean balls,
which is the cutoff class treated by the theorem. Its boundary terms
are part of the theorem's integration-by-parts estimates.

The fixed positive inverse-covariance gap and weighted row/column
bounds satisfy the covariance hypotheses. The choices

\[
 v_1=g^{1/8},\qquad r=g^{-1/16},\qquad R=g^{-1/8}
\]

put the enlarged complex radius below \(2R\). Rescaling the external
coarse coordinate to radius one fixes the external analytic source
parameter before taking the small-coupling limit. The threshold
inequalities cited from Section 6.1 therefore have fixed,
volume-independent data.

There is a harmless source-only term at nonzero coarse coordinate:
the proof's use of \(V_1(0;J)=0\) is implemented by factoring
\(\exp[V_1(0;J)]\) exactly and applying the expansion to its difference.
The removed term is retained as a connected analytic source term.
The triangle inequality costs at most twice the displayed majorant.
The final coupling criterion accordingly requires twice equation
(17) to be at most one. This bookkeeping correction was identified
in review and incorporated by the author.

The extension to the even exterior coefficient algebra is justified
by the proof operations, rather than by the Mayer identity alone.
Every multiplication, Cauchy integral, scalar Gaussian integral and
ball boundary term is dominated by the corresponding scalar
majorant. The inverse and logarithm of one-site activities are their
convergent norm series. The polynomial repulsive potential is zero,
so no Grassmann-valued order or positivity assertion is required.
These arguments do not depend on the dimension of the finite
exterior algebra.

## 3. Rooted support and scope

Reconstruction kernels and Gaussian forest edges carry connecting
paths. The spare exponential length weight pays for their connected
union, its cardinality, and anchoring at an interior path site.
The explicit geometric anchor sum in equation (3) is finite and
independent of volume. A spatial radius tail is not converted into
the cardinality of a four-dimensional ball.

The construction is local in the perturbation coordinates of each
fixed flat chart. Choosing and gluing chart centers for a general
coarse field, the normalized compact complement, and nonanalytic
gauge marks require additional arguments. None is supplied by the
analytic marked estimate.

Finally the actual next gauge reference is not a reinserted Wilson
Hessian. The thin-path calculation proves a covariance lower bound
\(b/16\) on closed zero-period current tests, and therefore rules out
the proposed fixed positive kinetic lower bound in the unchanged
counting norm. The separately proved all-depth free fermion bound
does not repair that gauge loss. These are material limits on a C11
completion, even with the one-step GOOD result accepted.
