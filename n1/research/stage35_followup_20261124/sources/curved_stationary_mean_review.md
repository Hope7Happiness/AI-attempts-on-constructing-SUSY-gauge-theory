# Independent review of the curved stationary mean

**Reviewer task:** `stage35_hierarchical_sources`, 24 November 2026.
**Reviewed proof:** `kernel_normalization/curved_stationary_mean.md`, with
the actual staircase coordinates, the separately reviewed curved gauge
Hessian input, and the explicit conditional connected-support interface.

## Verdict

**Pass for the stationary-mean theorem and its stated conditional local
extension.** Sections 1--5 construct the unique actual stationary mean in
the specified real chart, its common analytic neighborhood, the positive
Hessian at that mean, and transfer of the full Majorana reference gap.
Section 6 correctly requires a complete finite-background-support inverse
representation before drawing its stronger locality conclusion.

That extra input is now supplied by `finite_support_inverse_logarithm.md`
when its displayed atom and complex-gap hypotheses are verified for the
actual coarse-background Hessian. Its independent review is separate from
this review. Applying it after another nonlinear substitution also requires
the new composed connected coefficients, as specified in its section 10.
No interacting-trajectory theorem or C11 score is inferred here.

## 1. The equation and all integration variables

The action in the stationarity equation is exactly the dimensionless
compact loop reference plus the normalized soft-kernel contribution. The
normalizing denominator is differentiated as part of that action. Its
constant value at the staircase is retained outside the integral.

The 244 nonforest links per cell remain variables with all three real
coordinates. The forest coordinates are the existing exact compact orbit
change and remain Haar variables in the full measure. The staircase is
defined at every compact coarse link field and is covariant under the
actual coarse root rotations. It does not require a global flat center or
alter any winding holonomy.

The Haar Jacobian and fermionic interaction are explicitly excluded from
this classical stationarity equation and retained in the exact fluctuation
integrand. Thus the theorem solves its declared equation; it does not claim
to solve a different effective action containing a fermion determinant.

## 2. Quantitative contraction

The recorded third-derivative coefficient bound controls the complete
nonlinear force, including all degrees. On the smaller ball,

\[
 r_\delta=2BF\delta\le r_*/2,
 \qquad BB_3r_\delta\le1/16.
\]

Its constant-force contribution is `r_delta/2`, and the remaining force is
bounded after multiplying the inverse by `r_delta/32`. The map therefore
preserves the smaller ball and contracts by at most one sixteenth.
On the larger uniqueness ball the corresponding two bounds are
`r_*/4+r_*/16` and one eighth. These give both existence in the smaller ball
and uniqueness throughout the stated larger ball.

The iteration is real for real compact centers, so its limit is real.
The displayed error `2 r_delta 16^(-n)` is conservative for iteration from
zero. The flat case has zero force and exactly zero mean. The proof now
explicitly keeps a fixed positive curvature upper bound for its common
analytic neighborhood, including at flat centers; it does not set the
coarse analytic radius to zero there.

## 3. Actual Hessian and transfer of the fermionic domain

The Hessian difference is bounded in the complete weighted row and column
norm by

\[
 B_3r_*\le\frac1{8B}.
\]

Since `B >= 4M_g`, this is strictly less than `1/(4M_g)`. Subtracting it
from the original real gap `1/(2M_g)` proves the conservative claimed gap
`1/(4M_g)` for the actual Hessian at the mean. Neumann inversion gives
`B/(1-BB_3r_*) <= 8B/7` on the same complex neighborhood. These estimates
concern the actual curved Hessian, including the normalization correction.

A real adjoint link perturbation with scalar component maximum `r` changes
its unitary transport by at most `3r`. The four-link plaquette product
therefore changes by at most `12r`. With the exact staircase curvature,

\[
 2\delta+12r_*
 \le\frac{\delta_f}{4}+\frac{3\delta_f}{32}
 =\frac{11\delta_f}{32}<\frac{\delta_f}{2}.
\]

This verifies the Majorana curvature hypothesis at the actual real mean.
The curved Majorana theorem then gives the full lifted inverse bound
`17496 pi^2`; no physical massless inverse is introduced.

## 4. Complex fluctuations, exact remainder and Haar measure

The mean has component norm at most `r_*/2`. The assumed coupling bound
gives an enlarged fluctuation increment at most `r_*/3`; their sum remains
inside the chart. The proof now includes the needed conversion to relative
coordinates centered at the mean link. The Pauli Lie-bracket row bound is
`2||u||_infinity`. The exponential differential and conjugation are bounded
by `8/7`, its inverse by `4/3`, and the resulting logarithmic derivative by

\[
 \frac43\left(\frac87\right)^2
       =\frac{256}{147}<2.
\]

The continuation stays within `2r_*/3`, closing the bound. This justifies
the use of the stated Majorana complex link radius in the additive chart.

The integral Taylor formula has coefficient one half in front of the
third-derivative integral, whose scalar integral is one third. Thus its
constant-third-derivative special case gives the required one-sixth cubic
coefficient. The full coefficient bound then gives the stated conservative
`8 B_3 g^(5/8)` after division by `g^2` at radius `2g^(7/8)`.

The linear term has actually been removed by the stationary equation, and
the quadratic term is the actual Hessian. A fixed curvature correction
divided by `g^2` is not incorrectly called a small residual.

Translation of the complete Lie-algebra coordinates has determinant one.
The full Haar density is evaluated at the translated argument and retained,
as are all coupling powers and scalar reference values. The product of
balls in fluctuation coordinates is the definition of this particular GOOD
partial integral; its compact complement remains part of the exact block.
The theorem does not equate that cutoff with one from a different center.

## 5. Coarse analytic dependence and covariance

Identifying the 27 copies of a coarse link cannot increase an absolute
coefficient row sum: their contributions were already summed before the
identification. Splitting a compact boundary transport into its coarse
relative exponential followed by the fine relative exponential gives
ordered factors with the same generator bounds. For at most three mixed
derivative slots, the indicated doubling and the finite two-cell kernel
counts are covered by the conservative constant
`10^6(1+A_1+A_2+A_3+B_3)`.

This reasoning applies to the absolute coefficient majorants, not merely
to pointwise derivatives. Hence the changes of the initial Hessian and
force on the stated coarse polydisc obey their recorded bounds. The inverse
Neumann series and the fixed-point iteration can be taken in that same
coefficient algebra. No Cauchy factor depending on the number of lattice
sites is required.

Under a root gauge rotation the coordinate equation transforms orthogonally
in each complete color triple. Although the scalar component supremum is
not invariant, a solution in the smaller ball transforms into the larger
uniqueness ball because `sqrt(3)/2 < 1`. Uniqueness therefore proves gauge
covariance of the actual mean. The Euclidean three-dimensional fluctuation
balls transform covariantly, with the full source rows and orbit variables
still present.

## 6. The connected-support condition and its limits

The stronger assertion in section 6 is valid with its declared input: an
inverse coefficient joins the force anchor to the output anchor, and each
nonlinear vertex joins all its input supports to its own complete word
support. The resulting unions are connected. The rooted and anchored
coefficient sums use the whole union; they do not multiply an unsummed
interior-root cost at every iteration.

I added the explicit exponent reserve there: if the inverse input has
weight `exp(a_0 |Y|)`, a support exponent at most `a_0/2` and endpoint
exponent at most `a_0/2` fit simultaneously, because connected supports
contain their endpoints. The mixed fine/coarse support embedding is the
one now stated in the gauge-Hessian note. Its finite forest-path cost is
paid from the reserved word exponent.

The small force coefficient bound requires its stated smaller coarse
analytic radius. At the central real field each complete force term has
an actual plaquette-curvature factor; the nonconstant coefficients are
bounded by the first mixed derivative times that smaller radius. With a
fixed positive curvature domain bound, this is a common positive radius.

The actual application must still insert the verified `B_loc`, enlarge the
constants and shrink the radii as prescribed. The lemma does not obtain
that input from its endpoint inverse decay. Likewise, applying the positive
inverse-square-root theorem to the Hessian at the mean requires the
composed connected coefficient bounds and the radius loss in section 10
of that theorem. These are explicit assembly conditions, not hidden
claims of this stationary-mean proof.
