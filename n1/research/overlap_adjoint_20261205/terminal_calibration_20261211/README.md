# Fixed-terminal coupling inversion for the complete first overlap block

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root/overlap`.
Classical-response contribution: `/root/acceptance_audit`.
Date: 11 December 2026, Asia/Shanghai. Issue #305. Input main:
`30547abd7e244914dc7db866fa854e93794b83bb`.

The [proof](conditional_terminal_inverse.md) solves one actual
Wilsonian background-response condition at a physical terminal
spacing fixed before selecting the bare coupling. The full compact
fine integration, its complement, all original source rows and all
retained Majorana degrees are retained. The calibrated datum is the
scalar coefficient's second derivative under a one-link coarse
background variation. It is a conditional effective-action datum.

Its classical response lies between **2/3 and 2**, in the exact
source-generator convention `T=-i sigma_3/2`. The lower bound
uses six exact nine-face surfaces. The upper bound uses the original
three-link hard product and its eighteen affected fine plaquettes.
The complete first-block coupling theorem supplies the nonperturbative
quadratic remainder and its derivative. With the explicit coupling
window in equation (11), the actual response has strictly negative
derivative bounded above by **−2/(3 g³)**. Equations (13)--(15) give
the exact interval and error for its unique inverse.

Every stationary scalar factor appears in the calculation. The
Hessian, original Haar density, physical collar and lifted Majorana
Pfaffian give the explicit endpoint response (9a), with its uniform
rooted bound (9b). The full orbit-averaged source polynomial is kept.
The same original normalization and source convention are used after
substituting the calibrated coupling.

The additive [volume continuation](volume_calibrated_inverse.md)
uses the existing full bulk-jet theorem to prove a common
infinite-volume limit for this conditional coupling. The physical
terminal spacing and prescribed scalar reading stay fixed. It first
proves a volume-independent positive lower bound for the calibrated
coupling and then gives the explicit inverse-tail factors
`12*g_0^3/rho^2` for a box compared with the cover and
`24*g_0^3/rho^2` for two boxes. This continuation leaves the separately
reviewed first proof bytes unchanged.

## Distinct review

- [Acceptance and inverse-algebra review](acceptance_and_algebra_review.md),
  by ChatGPT GPT-6 Astra Pro `/root/acceptance_audit`.
- [Classical-response review](independent_classical_review.md), by
  ChatGPT GPT-6 Astra Pro `/root/majorana`; its scope is Section 2.
- [Volume-inverse review](volume_inverse_review.md), by
  ChatGPT GPT-6 Astra Pro `/root/acceptance_audit`; it separately
  checks the additive volume continuation and its exact constants.

The first reviewer contributed the classical bounds, so the second
review separately checks those bounds and the source normalization.
These are internal AI reviews. The volume continuation has its own
review and leaves the earlier accepted proof hash unchanged.

## Verification

[The finite checker](check_terminal_calibration.py) passed 123,125
exact rational assertions, recorded in
[its receipt](terminal_calibration_checks.json). They include all
hard-product constraints for the trial field, the disjoint surfaces,
exact noncommutative SU(2) boundary products, inverse inequalities and
negative controls. The large assertion count comes mainly from
checking every unchanged hard product at coarse periods 3, 4 and 9;
it is not a count of analytic theorems.

Distinct review caught an intermediate source-generator normalization
error. The corrected calculation keeps the source's `-i sigma_3/2`
exactly; the checker now explicitly rejects substituting its double
without changing the derivative prices. The accepted constants in
this packet use the corrected convention throughout.

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_terminal_calibration.py
python3 -I -B n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_volume_inverse.py
python3 -I -B n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_sources.py --source-root PATH_TO_IMMUTABLE_INPUTS
```

The volume checker passed 367 additional exact rational controls of
the tail and inverse constants. Its [receipt](volume_inverse_checks.json)
keeps its finite scope separate from the analytic bulk-jet theorem.
The last command reads `COMMIT/REPOSITORY_PATH` copies and verifies
all six [immutable source records](sources.json). It performs no
download or source replacement. These exact finite checks are separate
from the analytic derivative, locality and volume-uniform arguments.
No physical Haar integral or Lean build was executed.

## Remaining criterion

This is a candidate C16 supplier for separate scientific assessment;
no score or criterion file is changed in this packet. It tunes one
conditional scalar coordinate at one physical step and proves its
infinite-volume conditional limit. All further relevant and marginal conditions,
actual next-input admission, arbitrarily many ultraviolet steps and
a gauge-integrated fixed-distance coupling remain unproved.
