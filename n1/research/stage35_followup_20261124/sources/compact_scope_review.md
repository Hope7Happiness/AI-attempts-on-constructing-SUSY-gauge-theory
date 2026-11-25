# Independent review of the compact normalized estimates

**Reviewer task:** `stage35_hierarchical_sources`, 24 November 2026.
This reviewer did not author the four compact notes reviewed here.

## Reviewed statements and verdict

The following statements pass at their explicitly stated scope:

1. `compact/local_normalized_surgery.md`: same-exterior normalized excursion
   bounds with the displayed collar-energy cost, including the complete
   relative retained-source polynomial.
2. `compact/all_compact_pfaffian_hessian.md`: the uniform full fine-Pfaffian
   logarithmic Hessian and the resulting superstability/regularity estimates
   on the identity-coarse-link fiber.
3. `compact/ruelle_probability_application.md`: the complete compact
   simultaneous-excursion bound on that fiber, and its exterior-integrated
   relative-source-envelope consequence.
4. `compact/rough_exterior_obstruction.md`: the exact distinction between
   marginal rarity and a uniform bound conditional on every exterior.

These statements do not close C07 or C12. The compact notes themselves
correctly retain the missing physical/coarse-background and connected
activity interfaces. This review assigns no point.

## 1. Conditional surgery constants

The energy selected by interaction support has exactly the same conditional
probability as the original action. Its upper coefficient is
`12 + 1/384 = 4609/384`: each fine link meets six plaquettes, the total positive
plaquette coefficient after discarding selected negative filling terms is at
most two, and the selected on-site term adds `1/384`.

The denominator cube costs `3*(4609/384)=4609/128` per integrated link.
The half-coercivity Gaussian integral is

\[
 \frac1{16\pi^2}\left(192\pi^3g^2\right)^{3/2}
       =96\sqrt3\,\pi^{5/2}g^3.
\]

Dividing by the lower cube mass `2g^3/pi^4`, and by the two-sided finite-rank
Pfaffian comparison, yields exactly
`8 log(25920) + 4609/128 + log(48) + log(3)/2 + 13 log(pi)/2`.
The collar condition and its pointwise sufficient form agree because
`12*63*384=290304`. No complete-lattice normalization remains.

The retained relative Gaussian uses subtraction of full matrices and a
complete terminating Grassmann exponential. Its constant coefficient is one;
there is no division by a physical coarse Pfaffian. The existing rank/norm
estimate therefore remains valid at coarse kernels. The stated source cost
has an explicit row-budget hypothesis; it does not claim physical source
uniformity from finite-cutoff finiteness.

## 2. Pfaffian Hessian and regularity

The full two-endpoint space has dimension 24. The off-diagonal second-log
coefficient is

\[
 \tfrac12\,24\,(4\cdot2592)^2\,4^2
       =3072\cdot2592^2.
\]

The same-link term is `48*2592`. Summing four possible oriented anchors per
fine site gives the coefficient `12288*2592^2` in the Schur bound. The
periodic metric sum is bounded by the infinite-lattice sum by choosing
centered representatives; no zero Fourier sector is removed.

At identity the first logarithmic derivative vanishes by the full adjoint
color trace. Taylor integration is therefore valid throughout the principal
coordinate product domain, including its boundary, and yields the stated
quadratic perturbation. The coupling threshold leaves precisely
`1/(192 pi^2)` of coercivity.

The mixed Hessian for different coarse cells has no same-link term. Grouping
240 link directions costs at most 240, giving `737280*2592^2`. The
fine/coarse distance loss of eight is conservative. The two-parameter
interpolation formula gives the exact two-region interaction difference;
its kernel is exponentially summable. These estimates are for the complete
fine matrix in one unchanged ambient torus, including when outside cells
are assigned identity links.

## 3. External theorem and its actual hypotheses

I opened the author-hosted primary texts independently:

- D. Ruelle, *Probability Estimates for Continuous Spin Systems*,
  Commun. Math. Phys. 50 (1976), 189–194,
  https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B47%5D.pdf .
- D. Ruelle, *Superstable Interactions in Classical Statistical Mechanics*,
  Commun. Math. Phys. 18 (1970), 127–159,
  https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B28%5D.pdf .

The 1976 Theorem 2.2 supplies a Gaussian marginal bound from quadratic
superstability, summable two-region regularity, measurable translation
covariance, and a reference measure with finite Gaussian moments. Its
appendix uses those Gaussian moments and a bounded-region lower integral.
The application supplies common bounds for both quantities. The unweighted
mass of the scaled compact reference measure is not required uniformly.
The 1970 largest-high-energy-box estimates use radial separation and upper
annulus counts; they do not require a positive lower annulus cardinality.

The support qualification is essential. The scaled Haar reference vanishes
outside the principal coordinate domain. All energy comparisons used in the
proof are between supported configurations, or between them and the zero
configuration, which also lies in that domain. An assertion of coercivity
for all real logarithm representatives would be false and is not needed.

For the periodic extension, keep the infinite-lattice comparison volumes in
the threshold sequence even after a metric ball covers the torus. Actual
ball and annulus cardinalities are upper bounded by those comparison counts.
The largest high-energy index exists because the thresholds diverge while
the finite torus has finite total spin square. When a ball fills the torus,
its cross-boundary sum is empty. In the integration step, replace each
per-site upper constant by its maximum with one before replacing actual
cardinality by comparison volume. These are the needed monotone changes;
the displayed extension makes them explicitly.

The theorem gives an existence constant `delta_R` for the common explicit
hypothesis bounds. The note correctly does not supply a numerical value or
claim a numerical coupling threshold involving that uncomputed constant.
It also correctly makes no clustering assertion from this marginal theorem.

## 4. Marginal and source consequences

The Gaussian coefficient `1/(384 pi^2)` is strictly below the established
superstability coefficient. Halving it gives the one-link integral
`768 sqrt(3) pi^(5/2)`. A set of `k` specified free links meets at most `k`
coarse cells, so replacing the per-cell factor by a constant at least one
correctly yields the displayed `B_R^k` bound. The degree-63 connected-set
count is the usual deterministic depth-first traversal count and is used
only as a summation bound, not as an activity identity.

Equation (12) in the Ruelle application is valid because the conditional
relative-source norm is bounded by `exp(192|I|)` times its actual conditional
probability. Integrating over the exterior recovers the marginal event
probability. The reference Gaussian depends on that exterior; the note
correctly does not pull it out of the exterior integral or identify this
quantity with a logarithm of the fully integrated density.

## 5. Rough exterior and unclosed scope

Six central negative staples give the conditional action
`24(1+cos(|u|/2))`. At minus identity the action is zero; at identity it is
48. Center signs are invisible to the full adjoint fine matrix, and the
local Pfaffian comparison is therefore applicable without changing the
field content. The denominator cube has action at most `9g^2`; dividing its
Haar mass gives the stated conditional upper bound. Its continuity extends
the obstruction to positive-measure exterior neighborhoods.

The probability law in all four compact notes is the positive lifted law.
It includes the full fine Pfaffian and has not yet integrated the retained
Majorana variables. The actual physical source-free conditional law also
contains the full retained Pfaffian in both numerator and denominator.
General retained coarse fields, connected response-pair separation,
connected source activities, and repeated-scale summability remain absent.
The reviewed results are genuine new partial inputs with those limits.
