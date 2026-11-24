# Scope of the infrared advances at main 8996ab7

Assessed main: `8996ab7a3c8f15fce8c03bd686449d415038c09c`.
The fixed milestone under attack is C14, worth two points. Its full
acceptance criterion is the physical-resolution, normalized massless
source integrability estimate, retaining near-zero quartets and saturated
sectors. All conclusions in this note concern that criterion; a theorem
giving a lower bound is not credited as its missing upper bound.

## 1. What the new main results prove

The four upstream commits after `0680103` add three relevant results.

1. [Flat mass correlation](../../../flat_mass_correlation.md) computes the
   fixed-lattice weak-coupling coefficient of the opposite-chirality site
   mass correlation. Its coefficient has a subsequent, uniform
   large-period limit. The nonlinear weak-coupling remainder remains
   dependent on the fixed lattice size. Its Section 5 proves that, on
   `g^2=K/log N`, a flat tube of width `epsilon/N` carries a fraction whose
   logarithm divided by `N^4 log N` tends to `-9`. The full set of any
   fixed bounded gauge action has the corresponding limit `-18`.
2. [Site mass contact](../../../site_mass_contact.md) identifies the
   ultraviolet contact coefficient, proves a separated high-energy
   remainder estimate, and obtains a lower bound for the unfiltered
   correlation outside a growing cell radius. The permitted radii have
   physical size tending to zero. This does not supply the fixed physical
   distance upper bound.
3. [Localized site mass pair](../../../localized_site_mass_pair.md),
   Section 5, proves a deterministic alternative. Either the conditional
   opposite-chirality mass sum at distance at least `d` is at least
   `ell^2/(1024 M^2)`, or one ball of radius `3d` contains trial spinors of
   both chiralities whose physical Dirac residuals are exponentially small
   in `N`. On that same ball each curvature half has `L^2` norm at least
   `3 pi` minus its stated exponential error. The resulting unshifted
   continuum gauge action is at least `9 pi^2` minus that error.

These are substantial lower-bound and localization results. None bounds
the normalized inverse-weighted source integral from above uniformly in
`N`, and none determines the dynamical probability of the paired local
mode event on the logarithmic trajectory.

## 2. Why a fixed local action threshold does not close C14

The physical radius `d` is fixed. Such a ball contains a number of fine
cells proportional to `N^4`. The available expectation of the total
matched action is bounded by `C N^4/log N`; it does not make the event
that a fixed physical ball has action above `9 pi^2` rare. In addition,
the paired-mode lower bound concerns the unshifted gluino curvature;
identifying it with an independent positive local piece of the matched
gauge action would require the actual reconstruction comparison.

The new flat-mass result makes the separate global shortcut unavailable:
the entire bounded-action region has exponentially small source-weighted
fraction at logarithmic coupling. Restricting the proof to bounded-action
fields would omit the dominant complement. No such restriction is used
in the new full-source envelope identity.

## 3. A precise logical obstruction to using only count and action bounds

The following finite Gaussian family is **not** the specified lattice
gauge regulator. It is a counterexample to an inference from three
frequently used estimates: a bounded number of low quartets, an
`O(N^4 g^2)` action expectation, and an `exp(C N^4)` source bound.

Take two gauge labels of equal reference probability. The measured
physical Dirac block has one quaternionic quartet at energy `exp(-N)` on
the first label and at energy `1` on the second. All remaining blocks are
identical and cancel in ratios. Normalize that block's Majorana weight
to its squared energy. Give the first label gauge action zero and the
second label action `2 N g^2`. Their full unnormalized weights are both
`exp(-2 N)/2`, so their probabilities in the normalized massless law are
exactly one half.

Consequently,

\[
 \begin{aligned}
 \mathbb E S_g &=Ng^2\le N^4g^2,\\
 \mathbb E r^{-1}&=\tfrac12(e^N+1),\\
 \mathbb E r^{-2}&=\tfrac12(e^{2N}+1),\\
 \frac{Z_F(t)}{Z_0}
   &=1+\tfrac{t^2}{2}(e^{2N}+1),                         \tag{1}
 \end{aligned}
\]

where `F` measures this entire physical quartet. At most one quartet is
low, yet the physical source norm and the positive probe ratio diverge.
Every displayed quantity still obeys an extensive exponential bound.
All four spinor components of the quartet and the full source polynomial
are present. An action expectation and a low-mode count therefore cannot
replace the required normalized infrared estimate. This example says
nothing about whether the actual native regulator satisfies that estimate.

## 4. New proved advance and exact next target

[The full-source mass-envelope theorem](full_source_mass_envelope.md)
identifies the weighted norm of **all** unnormalized source coefficients,
including kernels, with one positive finite-rank mass weight. It is
pointwise in the original reconstructed operator, so integrating it with
either native action gives the theorem for that action with its own
normalization.

The next quantitative target is the cutoff-uniform bound in its equation
(12), together with the endpoint uniform-integrability statement required
by the selected source family. Equivalently, one must estimate the
source-weighted probe integral on the exceptional backgrounds that the
localized-mode theorem identifies. The current mean-action estimate,
the separated lower bounds, and the exact finite-source identity do not
provide that estimate.

| Milestone | New input | Completion credit |
|---|---|---:|
| C14 | Exact all-degree, all-kernel positive source envelope | 0 |
| B02 | No reflected interacting source inequality proved | 0 |
| D01 | No fixed physical two-point convergence proved | 0 |
| D05 | No non-Gaussian continuum witness proved | 0 |
| E07 | No normalized signed Ward-defect limit proved | 0 |

A nonzero connected correlation of these composite mass operators does
not establish an interacting continuum theory: Wick contractions of
Gaussian elementary fermions already give a nonzero connected
two-bilinear correlation. The complete Gaussian prediction and the
common renormalization prescription would have to be excluded for D05.
The new positive mass estimates also do not determine the signed
curvature matrix element in E07, or control its collar, reconstruction,
and differentiated-minor terms.

The original-action probabilistic results above have not been silently
transferred to the four-corner action. The new pointwise source theorem
does transfer, because its hypotheses use only the common reconstructed
fermion operator and positivity of each action's separately normalized
gauge integral.
