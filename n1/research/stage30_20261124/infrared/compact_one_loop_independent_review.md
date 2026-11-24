# Independent scope review of the actual compact one-loop calculation

Reviewer: the infrared research agent, independently of the author of
`../perturbative/compact_one_loop.md` and
`../perturbative/compact_fiber_laplace.md`.

**Verdict: the revised proof closes C09 on the native four-corner route,
at the literal one-loop logarithmic scope of its unchanged acceptance
statement. It earns one point on that route.**

This verdict does not transfer to the original native action, whose
additional marginal tensor structures require their own classification.
It gives no credit for a uniform weak-coupling remainder, a complete
finite-coupling block, a critical mass trajectory, or repeated scale
induction. The finite regulator-dependent matching constant is defined
but not numerically evaluated.

## 1. Actual compact integral

The proof uses the specified conditional Haar fiber, the
increasing-coordinate forest, and the original gauge action. Its
count is `240 V_c` independent group variables and `720 V_c` real
coordinates. The resulting Gaussian factor is correctly
`(2 pi g^2)^{360 V_c}`.

At zero coarse field the constrained Hessian is positive and the
global vacuum-fiber coercivity gives the unique minimum. At sufficiently
small prescribed coarse field, the implicit-function theorem and the
compact action gap give an interior unique minimum at the fixed finite
volume. The proof does not assume convexity of the complete admissible
domain. Its localization by an action gap is consistent with the
independently reviewed nonconvexity result in
`admissible_geometry_independent_review.md`.

The amplitude contains the entire lifted Majorana density and all
source means and contractions. The physical source-free Pfaffian is
generated only by the subsequent retained-spinor integral; it is not
inserted a second time into the lifted law. Thus the actual one-loop
fiber term is

\[
 \tfrac12\log\det H_{\rm fiber}
  -\log J_{\rm Haar}-\log\mathcal W(L_f).
\]

The coordinate-invariance identity keeps the Haar and Hessian factors
together. The complete source polynomial also permits kernel-saturated
coefficients; there is no division by a physical massless Pfaffian.
The error term is explicitly fixed-volume.

## 2. Hypotheses of the one-loop integral theorem

I checked the full primary paper
[Adams and Lee, arXiv:0709.0781, Section II and Appendix A](https://arxiv.org/pdf/0709.0781).
It requires smooth lattice numerators and denominators, finite polynomial
continuum limits, a positive denominator with the stated large-momentum
degree, no additional real zero at vanishing external parameters, and
infrared integrability. It does not require finite-range vertices.

The revised proof supplies the relevant checks for the actual action:

- Every required fixed-order reconstruction or transport derivative
  costs a polynomial in displacement, absorbed by exponential kernel
  summability. Thus the two-, three-, and four-field kernels have smooth
  periodic Fourier symbols.
- The small-momentum vertices follow from the actual sampling expansion
  extended to a fixed complex parameter polydisc, then Cauchy estimates
  and polarization through fourth order. This explicitly checks the
  interacting vertices rather than inferring them from the free Hessian.
- Gauge fixing lifts exactly the gauge line. The remaining vacuum
  symbol is comparable to the lattice Laplacian and has no extra real
  zero. Its adjugate/determinant representation supplies a positive
  smooth scalar denominator with polynomial continuum limit.
- Background gauge, ghost, Haar and coordinate contributions are
  combined before the constant and linear external-momentum Taylor
  terms are subtracted. The complete remaining two-background response
  has logarithmic degree, and higher Taylor terms have negative degree.

These checks are sufficient for the logarithmic coefficient claimed.
The cited background-field framework is used perturbatively; no
nonperturbative renormalization theorem is imported.

## 3. Periodic zero modes: the initial review issue was resolved

The initial draft did not specify how a full Gaussian composition was
to be used at a periodic massless vacuum with constant gauge and gluino
zero modes. The revised Section 1 explicitly addresses this.

All modes are kept. A positive physical auxiliary mass is added only
to the loop quadratic operators used to define the ultraviolet
coefficient, and that same quadratic form is transformed with the
blocking coordinates. The Brillouin integral is infrared finite. Five
loop-momentum derivatives give a summable bound on nonzero Poisson
windings, so the fixed physical torus adds a finite continuum infrared
response, without a new ultraviolet logarithm. A finite torus
holonomy response is not incorrectly set to zero.

Changing the auxiliary squared mass in a gauge or ghost resolvent
lowers the ultraviolet degree by two; the curvature-square coefficient
therefore has no mass-dependent logarithm. The Dirac heat calculation
gives the same conclusion. This identifies the ultraviolet coefficient
without claiming an ordinary Gaussian asymptotic expansion of the full
massless torus partition function.

The actual fine fiber already has the constrained gauge and lifted
fermion gaps. Its coefficients are continuous when the auxiliary pin
is removed; the resolvent difference and the fixed-order local
derivative kernels control that removal. This connects the regulated
background calculation back to the actual unpinned fiber term above.

## 4. Complete coefficient and actual scale-three matching

The coefficient arithmetic is consistent with the project's Pauli
normalization:

\[
 -\frac56-\frac1{12}=-\frac{11}{12},\qquad
 -\frac{22}{3}+\frac43=-6.
\]

The fermion term uses the full four-component Majorana heat weight,
with effective-action factor `-1/4`, and the same original fine-cell
subtraction as the gauge part. Keeping only the site Pfaffian would
not give this calculation; the lifted determinant is present.

The exact Gaussian Schur identity establishes equality of the complete
background response in either integration order. The revised proof
also checks the **actual** stationary coarse action: the constrained
fine inverse is exponentially local, its higher vertices are obtained
by finite implicit differentiation, and its line-sum covariance has
unit Maxwell residue. The retained spinor covariance has unit Dirac
residue and no extra zero, with the fine heat factor retained. Thus
the second application of the logarithmic theorem is justified for
that coarse action, rather than for an assumed copy of the input action.

The actual one-step statement is correctly

\[
 [g_{3a}^{-2}-g_a^{-2}]_{\rm one\ loop}
 =-\frac6{(4\pi)^2}\log9+c_{\rm native}-c_{\rm coarse}.
\]

The two finite constants are not equated. Their difference is specified
by the complete local coefficient of the actual fiber determinant,
Haar factor and lifted heat factor. C09 asks for the complete
**logarithmic** coefficient and its actual-regulator bridge; it does
not require a numerical value of this scheme-dependent finite part.

## 5. Parameter classification and exclusions

The full signed coordinate symmetry and gauge covariance leave the
vacuum term, gauge and gluino kinetic normalizations, mass channels,
and topological angle as the listed relevant or marginal bulk data.
The original physical gluino's discrete axial Ward law excludes an
ordinary bare mass term, and orientation reversal at zero component
angles excludes a pseudoscalar curvature term.

The revised proof correctly distinguishes this statement from the
nonzero scalar quadratic coefficient induced for the **blocked**
spinor. The latter is linked by the complete axial identity to higher
fermion terms and contacts; its interpretation as a renormalized soft
mass is not settled here. Accordingly B08 and C13 remain open.

I reran `../perturbative/verify_compact_matching.py`; its exact finite
Gaussian, coordinate and coefficient identities pass. Those checks
support their stated finite identities, not the analytic estimates.

**Credit summary:** C09 `native_corners`: complete, `+1`.
C07, C11, C12, C13, C14, C15, C16 and C17 receive no completion
credit from this packet. The original native and Wilson routes receive
no new point from this review.
