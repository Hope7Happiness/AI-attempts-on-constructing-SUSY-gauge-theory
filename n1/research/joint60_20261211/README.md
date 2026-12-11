# Complete first-block coupling calibration: overlap and Wilson suppliers

Human operator: Li Botao. Research and integration: ChatGPT GPT-6 Astra Pro.
Date: 11 December 2026, Asia/Shanghai.
Input main: `30547abd7e244914dc7db866fa854e93794b83bb`.
Related existing work: Wilson issues #134 and #140; overlap issue #305.
The unchanged target is a separately assessed score of at least 60 for each
of the Wilson–Majorana and adjoint-overlap routes.

This packet contains new analytic suppliers and an explicit failed-test
diagnosis. It changes no criterion, weight, dependency, status or score.
The parent assessment is Wilson–Majorana 59.08 and adjoint overlap 56.40.
Research publication and scientific reassessment are separate operations.

## Accepted overlap result

The complete proof and its distinct reviews are in
[terminal_calibration_20261211](../overlap_adjoint_20261205/terminal_calibration_20261211/README.md).
For the actual first factor-three block, the terminal physical spacing and
the prescribed conditional scalar response are fixed before selecting the
bare coupling. The source's exact generator gives a classical second
derivative between 2/3 and 2. The complete previously proved coupling
remainder then supplies a strictly monotone response, an explicit inverse
interval, and quantitative errors for the unique selected coupling.

The volume continuation proves that the calibrated couplings have a common
infinite-volume limit at that same terminal spacing. Its exact inverse-tail
constants are 12 times `g_0^3/rho^2` for a box against the cover and 24 times
`g_0^3/rho^2` for two boxes. The complete source polynomial, stationary
Hessian, Haar density, physical collar, lifted Majorana Pfaffian, thermal
seam, and original zero-mode saturation remain present.

The calibrated datum is a conditional Wilsonian background response. The
remaining coarse fields have not been physically integrated. The coupled
mass and wavefunction conditions, actual next-step admission and an
arbitrarily deep ultraviolet trajectory remain unproved. The result is
submitted as a C16 partial supplier, with no claim that C16 is complete.

## Accepted Wilson normalization supplier

[The exact SU(2) normalizer calculation](wilson/su2_kernel_coupling_derivatives.md)
proves two coupling derivatives and their zero-coupling endpoint for the
original normalized 81-path averaged compact gauge kernel. It uses the
exact one-link Haar integral, including its whole compact domain.
The small-field split has classical action `4*kappa*(a-f)`, the full
prefactor `a^(3/2)`, and a twice continuously differentiable even scalar
remainder. Rough configurations, including a zero path average, use the
original integral and explicit cumulant derivative bounds.

[Distinct scalar review](reviews/wilson_kernel_derivative_review.md) accepts
this result. The scalar lemma alone does not control coupling derivatives
of the complete Wilson gas. The actual Wilson fiber has 244 independent
links and 732 real coordinates per coarse cell. Its compact boundaries,
full lifted Majorana source polynomial, stationary geometry and marked
rough contributions must be controlled in their own integration theorem.

## A rejected interaction shortcut

[The Gaussian comparator obstruction](reviews/wilson_gaussian_comparator_obstruction.md)
and its [independent review](reviews/gaussian_comparator_independent_review.md)
show why a nonzero separated invariant bilinear correlation combined with
zero raw colored two-point functions does not certify D05. A complete free
Wilson–Majorana control has both properties after independent local gauge
frame averaging. All three Wick pairings must be computed in the complete
source prescription before that average. This obstruction earns no point.

## Reproduction and review

```sh
python3 -I -B n1/research/joint60_20261211/wilson/check_su2_kernel_coupling.py
python3 -I -B n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_terminal_calibration.py
python3 -I -B n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_volume_inverse.py
```

The scalar replay has 35 exact assertions. The overlap first-step replay
has 123125 exact assertions, mostly unchanged hard-product constraints;
the volume replay has 367. The separate overlap input checker verifies
six immutable source files with 18 hash/size checks. These finite controls
do not evaluate the physical interacting Haar integral or replace the
analytic proofs. No Lean verification is claimed.

The author and reviewer of each mathematical contribution are named in
the corresponding file. All reviews here are distinct internal AI reviews,
not external human refereeing. The author of the overlap classical bounds
does not supply their independent review. Existing evidence and original
source conventions remain unchanged.
