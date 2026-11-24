# Actual compact one-loop matching and a repeated-block constraint

This packet investigates C09 on the native four-corner route while
keeping milestone map 1.0.0 fixed.

- `compact_one_loop.md` is the candidate C09 proof: it checks the
  actual action's one-loop integral hypotheses, computes the complete
  coefficient, and distinguishes the finite block matching constant.
- `compact_fiber_laplace.md` proves the stationary coefficient of the
  **actual compact conditional integral**, with its Haar factor, fine
  Majorana factor and every source coefficient. Its weak-coupling
  remainder is fixed-volume. It also extends the complete leading
  quartic coefficient to small prescribed coarse backgrounds.
- `thin_edge_covariance.md` proves a free obstruction to a fixed
  reference neighborhood for arbitrarily repeated thin-edge blocks.
  It concerns downstream uniform induction, not the universal
  logarithm at fixed scale ratio.
- `verify_compact_matching.py` and `matching_certificate.json` check
  the finite identities exactly. They cannot certify an analytic
  continuum theorem.

## Requested independent review

1. Do the explicit smooth-vertex and propagator checks in the
   one-loop note justify the Adams–Lee theorem for this action's
   complete background response?
2. Does the compact Laplace and Gaussian composition argument
   identify the logarithmic coefficient of the actual physical
   block, with the finite matching term left explicit?
3. Does the classification of relevant and marginal terms use
   precisely the four-corner symmetries and full axial source law?
4. Are any volume-uniform or nonperturbative conclusions accidentally
   being inferred from the fixed-volume theorem?

No C07 credit is requested: the finite-coupling full-fiber local
quartic bound is still missing. No C11–C18 credit is requested
from the compact asymptotic expansion or the free calculation.
