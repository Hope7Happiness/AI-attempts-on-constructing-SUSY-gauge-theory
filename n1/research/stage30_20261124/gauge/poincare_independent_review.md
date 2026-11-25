# Independent review of the full-fiber variance and bad-link estimates

Reviewer: the separate compact-matching research agent. Reviewed on
24 November 2026 after the small-coarse-background extension and
the full three-dimensional block-norm clarification.

## Accepted analytic scope

`actual_fiber_poincare.md` proves the stated Poincare bound for the
complete normalized **lifted** fiber at prescribed sufficiently
small coarse logarithms, provided its displayed common parameter
conditions hold. The proof does not assume a convex admissibility
domain and does not omit the actual Haar or fine heat weight.

The local reconstruction constants are finite by the stated fixed-order
path-derivative and gapped heat-response arguments. The result chooses
one sufficiently small admissibility threshold within the existing
construction family. It does not numerically certify an arbitrary
previously chosen threshold without checking those inequalities.

## Boundary calculation checked

1. In equation (11), when the smoothed plaquette norm is at least
   half the threshold and the smoothing is at most one eighth of
   the threshold, its positive radial term is at least
   \(15\delta/32\). The fixed-link, radial Taylor, and weight
   variation errors are controlled by the displayed smallness
   conditions. The remaining outward margin is sufficient for
   the claimed \(\delta/4\) bound.
2. The total softmax weight of the smaller faces is exponentially
   small in the smoothing parameter. The volume-dependent choice
   of that parameter is allowed because it is removed at each
   fixed finite volume, while the resulting constants are uniform.
   Its comparison with the minimum exponential spatial weight
   gives equation (16) for every plaquette label. No volume factor
   survives in that inequality.
3. The negative part of the Hessian of a smoothed plaquette norm
   is the second derivative of the plaquette logarithm paired
   with its unit bounded radial vector. The first-derivative
   square is nonnegative. Dividing by the boundary gradient and
   using equation (16) gives the sign and factor in equation (17).
4. The localized divergence has at most three times the summable
   spatial tail. It is not the full number of free coordinates.
   The coefficient \(64\) in equation (19) follows from Young's
   inequality applied to \(16K\sqrt{T_{L/2}}\). The six-fold
   plaquette overlap and the specified Young parameter give
   precisely one half of the interior derivative energy.
5. Subtracting the resulting boundary bound from the weighted
   Reilly identity, the two parameter inequalities in (22)
   leave \(c_0/(4g^2)\) for the scalar gradient energy. The
   outward-radial argument makes each smoothed domain connected.
   The Neumann eigenvalue argument and the increasing-domain
   limit then give equation (1).

The complete gauge chart is essential: it ensures that no unintended
artificial chart boundary enters the integration by parts. The forest
word estimate and the strict chart margin supply this condition.

## Complete-spinor consequence checked

The derivative estimate in equation (25) is a two-ended bound for
every free Lie-algebra derivative and every retained spin/color
entry. Summing its square first over the output site and then using
the two Schur sums gives the constant in equation (26). Applying
the scalar Poincare inequality to all real and imaginary output
coordinates yields the full operator variance bound (27). The
Ginsparg–Wilson identity then gives (28) exactly.

This is stronger than the earlier bound restricted to constant
input spinors. It still bounds an operator contraction of the
four-field kernel, and supplies no decay between two separated
response pairs.

## Simultaneous bad-link and source bounds checked

In `joint_bad_link_tail.md`, a linear tilt changes only the drift
part of the boundary estimate. Its coefficient is
\(48B_2KT_L\), as obtained from the same six-fold overlap.
The stated tilt range leaves a spectral gap
\(c_0/(8g^2)\). Global adjoint rotations imply zero mean of
each full link logarithm at identity coarse links. Integrating
the tilted variance bound twice therefore proves the moment
generating bound without a volume-dependent normalization loss.

The exact optimizing parameter produces the exponent
\(-c_0mr^2/(48g^2)\). The cover by six signed coordinate
directions gives the factor \(6^m\); it covers all Lie-algebra
vectors rather than restricting their values. A depth-first
traversal gives the stated animal count, and its geometric sum
is equation (14).

For arbitrary retained rows, the Pfaffian Gram estimate follows
from the operator norm of the full skew form and the exterior
Gram determinant bound. The gapped bordered form costs at most
\(2+5\cdot9600\): the actual mixed factor is bounded by two,
and both mixed blocks are included. Thus the stated fixed-row
source coefficient estimate is valid, including at a zero of
the physical Dirac operator.

## Excluded completion claims

- The probability law is the lifted law before the retained
  Berezin integration. No normalized physical source ratio or
  physical partition lower bound follows from it.
- The bad-link centering argument is for the vacuum fiber. The
  general small-coarse-field Poincare estimate does not by itself
  extend that centered tail bound to the full coarse ensemble.
- No full rooted quartic bound is proved. A spatially weighted
  one-form argument must control the boundary domain as well
  as the bulk commutator.
- No all-degree connected local density norm or uniform scale
  induction is closed. Applying the fixed-row bound to a degree
  proportional to the whole volume reintroduces an extensive
  factor.

Accordingly these are genuine finite-coupling, volume-uniform
partial results, but they do not by themselves complete C07,
C11 or C12 on milestone map 1.0.0.

## Subsequent review: the product-ball covariance theorem

Also reviewed `product_ball_covariance.md`. A spatial weight
constant on each full Lie-algebra link block preserves the normal
condition on that block's ball boundary and commutes with its
curvature term. The same statement holds at product corners.
Thus the weighted inverse argument is legitimate on this domain.
Its chosen exponent bounds the Hessian commutator by
\(c_0/(8g^2)\), leaving the claimed inverse factor
\(8g^2/c_0\). Combining that kernel with the two-ended complete
Dirac derivatives proves all three pairings of the restricted
quartic. The five edge lengths also bound a connecting tree,
so the stated diameter norm does control the complete local
four-field kernel, with a rescaled exponent if a tree norm is
preferred.

The mixture error at the end is correctly bounded by
\(6p\|f\|_\infty\|h\|_\infty\). It carries no separation
factor. The probability estimate for \(p\) has an explicit
volume factor, which prevents extension of this theorem to the
full fiber merely by subtraction. This limitation is stated in
the result and remains a substantive part of C07.
