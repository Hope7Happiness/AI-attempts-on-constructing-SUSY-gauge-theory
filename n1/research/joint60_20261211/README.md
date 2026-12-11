# Complete first-block coupling calibration: overlap and Wilson suppliers

## Continuation toward two scores of 65

The continuation starts from main
`caf5d4954de9e26069f46a8622224f4e525a65bb`, whose canonical assessment
already gives Wilson **60.08** and overlap **57.40**. Its complete-gate
weights are **40.48** and **36.80**. The earlier 60-point work and
its historical input scores below are preserved.

| New calculation | Exact result | Distinct internal AI review |
|---|---|---|
| [Wilson volume-calibrated inverse](wilson/volume_calibrated_inverse.md) | The complete first soft-block coupling has one common strictly positive volume limit at fixed terminal spacing and response. Exact inverse-tail coefficients are `26216/729` for one box and `52432/729` for two boxes. | [Analytic and finite review](wilson/volume_calibrated_inverse_review.md) |
| [Wilson magnetic-current form](wilson/magnetic_spatial_energy_form.md) | Full spinor and nonlocal canonical-metric sandwich, weighted spatial plaquette-energy bound, and an explicit original-law fourth-power divergence for the bare equal-time magnetic contribution. | [Magnetic review](reviews/magnetic_spatial_energy_review.md) |
| [Overlap second local mass response](overlap/second_local_mass_response.md) | The true local mass Hessian, differentiated Pfaffian score, two-score connected term, all original source contacts and mixed coupling bounds for the complete conditional first block. | [Mass-response review](overlap/second_local_mass_response_review.md) |

These results retain the original sources and physical denominators at
their stated scopes. The Wilson inverse remains a conditional background
response. The magnetic energy is not identified with the transfer
Hamiltonian; the full electric contribution and time smearing remain.
The overlap bound still requires the original retained/coarse integration
before it becomes a physical normalization estimate.

All three results strengthen existing work without closing a new atomic
gate. The canonical ledger, grades, criteria and score remain unchanged;
the exact deficits to 65 are **4.92** and **7.60**. The top-level README
is corrected to the existing canonical values, with no new award.

The continuation replays are

```sh
python3 -I -B n1/research/joint60_20261211/wilson/check_volume_calibrated_inverse.py
python3 -I -B n1/research/joint60_20261211/wilson/check_magnetic_spatial_energy_form.py
python3 -I -B n1/research/joint60_20261211/overlap/check_second_local_mass_response.py
```

The proof authors, checker authors, exact input hashes, final counts and
review scope are recorded in the linked packets. They are internal AI
reviews under Li Botao, not external refereeing or formal verification.

## Original first-block calibration packet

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

## Accepted complete Wilson result

[The exact SU(2) normalizer calculation](wilson/su2_kernel_coupling_derivatives.md)
proves two coupling derivatives and their zero-coupling endpoint for the
original normalized 81-path averaged compact gauge kernel. It uses the
exact one-link Haar integral, including its whole compact domain.
The small-field split has classical action `4*kappa*(a-f)`, the full
prefactor `a^(3/2)`, and a twice continuously differentiable even scalar
remainder. Rough configurations, including a zero path average, use the
original integral and explicit cumulant derivative bounds.

[Distinct scalar review](reviews/wilson_kernel_derivative_review.md) accepts
this normalization supplier. The subsequent
[complete coupling theorem](wilson/uniform_even_coupling_remainder.md)
establishes the twice continuously differentiable even remainder for the
actual Wilson block: 244 independent links, 732 real gauge coordinates
and 80 forest Haar variables per coarse cell. It retains the complete
lifted Majorana source polynomial, exact scalar factors, stationary
geometry, rough contributions and both coupling marks. The
[guard and rough-kernel repair](wilson/guarded_rough_kernel_coefficients.md)
uses the original compact kernel at zero path average, a three-times
continuously differentiable contour guard, and smooth extensions of
every auxiliary Gaussian factor. No boundary derivative is omitted.

[The terminal inverse](wilson/conditional_terminal_inverse.md) computes
the classical curvature of the original 81-path soft block between
`729/3277` and `1`. It includes the full Hessian, Haar, kernel-prefactor
and Pfaffian endpoint. The final fine-rooted norm pays the factor 81
when converted to a coarse-link reading. Its remainder and derivative
prices are `162*sigma*g^2/(rho^2*r_g^2)` and
`324*sigma*abs(g)/(rho^2*r_g^2)`. The explicit coupling window
`g_0^4 <= 9*rho^2*r_g^2/(13108*sigma)` then gives a strict negative
slope and a unique quantitative inverse after fixing the terminal
physical spacing and prescribed scalar response.

[The separate assembly review](reviews/wilson_complete_coupling_review.md)
accepts this complete first-block argument. Its author's contributions
to bounded sublemmas are disclosed and have their own distinct reviews.
This Wilson result has box-uniform constants, but does not yet establish
a common infinite-volume limit of the calibrated couplings. It does
not tune the mass or wavefunction, establish actual output reentry,
or iterate to arbitrary ultraviolet depth.

Both routes are submitted for the existing default partial C16 grade.
If accepted in the separate scoring change, each earns exactly one
point: Wilson `1477/25 + 1 = 1502/25 = 60.08`, overlap
`282/5 + 1 = 287/5 = 57.40`. The overlap gap to 60 is `13/5 = 2.60`.
This research packet itself changes no score.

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
python3 -I -B n1/research/joint60_20261211/wilson/check_guarded_rough_kernel.py
python3 -I -B n1/research/joint60_20261211/wilson/check_marked_assembly_arithmetic.py
python3 -I -B n1/research/joint60_20261211/wilson/check_terminal_calibration.py
python3 -I -B n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_terminal_calibration.py
python3 -I -B n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_volume_inverse.py
```

The Wilson replays have 35 scalar, 29 guarded-kernel, 18 marked-assembly
and 1365 terminal assertions, totaling 1447. Its input checker verifies
21 immutable source files with 63 hash/size checks. The overlap first-step replay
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
