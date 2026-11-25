# C14 work packet: physical-resolution source bounds from the exact transfer map

**Route:** Wilson--Majorana. **Baseline:** `5ce61df976bb7d80a6744d244f2cd1f00f0fe7d5`.

The fixed C14 acceptance statement requires the physical-resolution source
integrability estimate needed by the actual observables and blocking norm,
including every near-zero and saturated sector. This packet tests whether the
existing exact positive thermal transfer and canonical anticommutation relations
can supply that estimate without a background propagator inverse.

## Available inputs

- `dca73e7869c364b5a1a712f1da1ce65a6974ef6a`,
  `n1/research/stage25_20261124/source_transfer_theorem.md`, sections 1--5:
  exact full-source map, half-conjugation norm, and normalized physical thermal
  Holder bound. Its file blob is `75324f1cb1179284b54652d2eb2dc8f16e2087a5`.
- Stage-30 common canonical normalization and interval `|m| <= 1/2592`.
- Stage-30 C10 exterior norm and full original source preservation.

## Proposed mechanism

A physically smeared time-slice gluino has coefficient row
`a^(3/2) f(x)` in the dimensionless canonical Majorana field. Its squared
counting norm is exactly `a^3 sum_x |f(x)|^2`. The canonical anticommutation
relations therefore replace the divergent sum of pointwise source norms by a
physical spatial L2 norm. Summing time slices with weight `a` yields a physical
L1-in-time, L2-in-space seminorm. The exact coincident source map must be used
before the thermal trace inequality.

## Deliverables and decision boundary

1. Prove the complete finite-source bound, including physical normalization,
   every Majorana component, coincident contacts, and a volume/cutoff-independent
   constant on the common mass interval.
2. Extend to gauge-covariant rows and curvature defined at fixed physical spatial
   resolution, verifying the gauge-invariance hypothesis of the trace theorem.
3. Determine whether the resulting bound is the entire C14 criterion, or whether
   spacetime-dependent gauge coefficients, conditional coarse gauge norms and
   fine-curvature composite insertions remain uncontrolled.
4. Preserve any valid partial theorem and explicitly assign no completion credit
   until the full third item is resolved.

The working hypothesis is not that a uniform physical propagator gap exists.
The proof keeps the complete source polynomial, including its zero-density
strata, and uses the positive integrated thermal normalization instead.

## Outcome of the first mechanism

The physical-resolution signed source theorem and the nonnegative-mass
complete positive-probe theorem are proved at their recorded scopes. The
extension to the actual hierarchical coarse row by a pointwise time-local
positive majorant has been ruled out: the necessary trace budget is at least
`16/(81 a^2 R)`. A full `3^4` Wilson counterexample also prevents extending
real-probe domination to the negative common mass interval. These obstructions
identify the need for a gauge-weighted or nonlocal normalization argument;
they do not establish impossibility of the physical C14 criterion.

The hierarchical obstruction retains all twelve external row coordinates,
both conjugate phase colors and all four spinors. Its finite certificate
checks 4,374 actual two-step paths and exact 27-phase orthogonality; the
analytic proof applies to every blocking depth. The nonzero phase
configurations have exact bare Wilson action at least `8(b/3)^3` after
action-minimizing center lifts. This is a weight at specified configurations,
not a bound on their probabilities, neighborhoods, Pfaffians or source
coefficients. The independent quartic work stream reviewed the obstruction
and the preceding source theorems in `../quartic/source_scope_review.md`.

## Additional actual-family input for the uniform-step audit

The parent requested a check of the free fermion reference after arbitrarily
many actual steps. `free_blocked_fermion_family.md` retains the exact
`c_b+(1/b)Q_b D_W^(-1)Q_b^dagger` covariance and every alias, then proves
the uniform next conditional inverse bound `4374 pi^2`. Exact removal of
the physical pole and uniform complex alias estimates give a holomorphic
Dirac symbol of norm below four on
`||Im p||_1<1/(2^18 pi^2)`. Its Fourier decay and a conjugation estimate
give explicit scale-independent exponential locality for the next inverse.

This closes a free fermion reference interface only. The zero original
mass assumption is explicit. The actual thin-link free gauge covariance,
interacting analytic gauge vertices and the physical infrared source law
are separate requirements. This packet recommends **no C14 completion
credit** and does not recommend C11 completion from its free fermion result.
