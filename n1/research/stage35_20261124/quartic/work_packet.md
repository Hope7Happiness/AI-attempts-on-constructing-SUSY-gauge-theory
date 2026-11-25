# Wilson C07: the complete quartic and full compact fiber

**Baseline:** published commit
`5ce61df976bb7d80a6744d244f2cd1f00f0fe7d5`, map version 1.0.0.

## Fixed target

C07 requires the complete fourth Grassmann coefficient of the actual
conditional coarse density and a bound on its full spin/color/position
kernel in a rooted local norm. The law used for an action coefficient
must be distinguished from the law after the retained Majorana field
has also been integrated. C11 and C12 require the actual good-field
integral and its complement with volume- and step-independent control
in the complete interaction/source norm.

The existing exact block gives a positive lifted law with density
`exp(-S_W/g^2) Pf(C L)/Pf(C)` on the compact Haar fiber. Its connected
quartic is a covariance of the full coarse quadratic matrix. The fine
gap gives exponentially local response functions but does not by itself
bound their covariance at separated locations.

## New results in this packet

1. A non-Abelian filling certificate proves the exact whole-fiber
   inequality with row and column constants 18 and 36. It controls the
   full Wilson compact action without an admissibility restriction.
   The later weighted-column count sharpens the product bound 648 to
   192 and gives an exact finite-range decomposition into nonnegative
   energy functions, including an explicit one-link confining term.
2. Accretivity sharpens the pointwise coarse-matrix bound to 6 on the
   entire common mass interval, and the source-mean factors to 72 before
   their explicit square-root-of-three normalization.
3. The complete connected quartic and physical-law reweighting are
   written with the actual Wilson normalization. The sufficient
   separated covariance estimate is stated precisely.
4. A change of `k` free links on any fixed coarse fiber changes the
   full fine matrix by rank at most `8k`. This bounds the positive
   fine Pfaffian ratio between `25920^(-4k)` and `25920^(4k)` and the
   complete relative retained Gaussian at radius two by `exp(192k)`.
   Finite original source tags have an explicit additional row budget.
   These comparisons have no loss proportional to the exterior volume.
5. An explicit central coarse-edge example has a noncentral
   minimizing fine configuration. In the stated forest prescription
   its remaining global color orbit produces Hessian zero directions,
   including with the fine-Pfaffian weight at the displayed small
   coupling. This refutes an unconditional gap in those coordinates.
   An additional exact treatment of that orbit could remove these
   coordinate zeros; the example is not a general gauge-fixing
   impossibility theorem. See
   [central_coarse_hessian_obstruction.md](central_coarse_hessian_obstruction.md).

See `compact_coercivity.md`, `local_positive_energy.md`,
`coarse_source_bound.md`, `local_fermion_comparison.md`, and
`quartic_reduction.md`. The script `verify_nonabelian_fillings.py`
certifies the noncommutative path identities and their finite incidence
counts. It does not certify analytic probability bounds.

## Remaining estimate

The positive full-fiber normalization and global action control give
an explicit volume-uniform *mean energy per coordinate*. They do not
give the local relative partition estimates needed to sum connected
bad-field clusters. Dividing unrestricted Gaussian upper and lower
bounds still introduces an exponential factor in the total volume.

A closure must control the covariance of two local coarse-Dirac
responses under this full law, including the compact complement of a
small logarithm chart. A globally small exceptional probability is
insufficient, since its covariance error has no separation decay.

`compact_mixing_theorem_audit.md` checks the exact hypotheses of
three primary low-temperature correlation papers. An explicit
central-link stationary configuration prevents a direct use of the
unique-critical-point theorems. The weak pair-interaction theorem
has distinct, unverified hypotheses for this Wilson fiber.

The separate independent reviews `current_scope_review.md` and
`source_scope_review.md` assess the other stage-35 work streams.
They accept the declared E03/E05 current statements and retain the
actual C14 block-path, norm and critical-mass interfaces as gaps.
[gauge_input_review.md](gauge_input_review.md),
[free_fermion_scope_review.md](free_fermion_scope_review.md) and
[first_step_scope_review.md](first_step_scope_review.md) separately
check the deterministic gauge inputs, the actual all-depth free
fermion family and the first-step GOOD cluster application.
[final_scope_review.md](final_scope_review.md) records the complete
frozen-map decision: E03 and E05 add one point each, for 32/100;
C07/C11/C12/C14 receive no new credit.

**Current conclusion:** these are new quantitative inputs, not a claim
that C07, C11, or C12 is complete. No point is assigned here.
