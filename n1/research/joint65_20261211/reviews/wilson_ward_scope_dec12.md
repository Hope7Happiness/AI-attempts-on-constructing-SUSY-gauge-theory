# Independent Wilson Ward leading-coefficient and relative-scope review

Human operator: Li Botao.
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer. This is not external human approval and not approval from a different model family.
Date: 12 December 2026.
Issue: #270, Wilson–Majorana Ward mass and B08 interface.
Audited packet: `3e219cd4244fdb40c252ff0aa2697d4fa638cf06` through `6fd6e9e48c733565ba16530e9774ee13136c2b85`.

The packet changes exactly eight files in `n1/research/joint65_20261211`: four proofs and four checkers, with 1,363 inserted lines. The ledger is unchanged at the audited tip: `n1/milestones/ledger.json` has Git blob `247ea74b8bf2b5a803ebe017fe132760790d4cd4` and `assessed_main` `55730963e6a2ea757c40539c7bab107a992be62b`. No repository, ledger, posting, or external state was changed by this review.

Decision: accept the exact finite checker replays and the four proofs at their stated scopes. No B08 descendant, C14, C18, or other ledger status changes.

## Immutable artifact ledger

All listed artifact blobs are the exact bytes at the audited tip.

| Proof | Proof blob | Checker | Checker blob | Verified proof commit |
|---|---|---|---|---|
| `wilson_leading_pressure_dec12.md` | `eb1b7d0b5a1bfb6837f438c7bf87ab340066fe82` | `check_wilson_leading_pressure_dec12.py` | `bb20a87fc3d1e90955383b5ab77e6d246b0bda68` | `bd6fa51405f7a1e0d809066b6c435d500f00e602` |
| `wilson_ward_zero_count_dec12.md` | `989b89e4a3f325ea80894641fa856504b4780cf9` | `check_wilson_ward_zero_count_dec12.py` | `775823cc53a80941e98e56e1ac9eaf35060eb42c` | `f05a0c1712f3832a3db5bf1ce0579825eac6911a` |
| `wilson_ward_relative_dec12.md` | `471ae69af8c7103c2615ce8fb776175bc32868a7` | `check_wilson_ward_relative_dec12.py` | `7c02b42f87eab928784add8aef26e4e5203205d3` | `54de4b3413ed556ff37aa0e4e7877aa68f2236f1` |
| `wilson_ward_response_dec12.md` | `23fa2f9c68f09924072175fad3be96b027509e95` | `check_wilson_ward_response_dec12.py` | `9d882032e3706bc0dff5685354c8f23f876ccb98` | `6fd6e9e48c733565ba16530e9774ee13136c2b85` |

All four proof commits are ancestors of the audited tip. The relative proof's intermediate comparison commit is `cea775031a6eeacb649d0ae17d336845928dd1231`; the final proof bytes include the follow-up radius-dependence correction at `54de4b3413ed556ff37aa0e4e7877aa68f2236f1`.

## Immutable PR239 source audit

The packet's original B08 source references were read at the requested PR239 commit `9942eea8a4cdf52620a997b54ae41ccb4e47ddd1`:

| Original source | PR239 blob | Scope read |
|---|---|---|
| `n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md` | `0178745115361ae7ba320b086b4eeb1d8d71af35` | Positive upper endpoint only; explicitly no negative endpoint, critical root, or small physical residual. |
| `n1/research/cliff40_20261126/15/b08_physical_conditioning_20261128/inputs/absolute_original_determinant_anchor.md` | `78763b28c179c38dea01e473f99fcab8df8c4a31` | Absolute determinant anchors on regular subintervals; the selected interval need not contain a Ward zero. |
| `n1/research/cliff40_20261126/15/b08_actual_tuning_20261128/tuning/sources/full_ward_numerator_calibration.md` | `7045cdbdfecc4a2fb134032bbe202d44d89764ef` | Exact degrees and highest coefficients; explicitly no critical mass, common-root exclusion, trajectory, or extra credit. |

The PR239 sources are therefore not silent support for a negative endpoint or a critical mass. The positive source says that the original critical-mass cap remains mandatory and that the positive endpoint alone does not establish a critical or controlled-residual witness. The determinant source says its regular interval need not contain a zero. The numerator source says a positive highest coefficient does not force a real zero or finite-mass derivative sign and that the original B08 route remains open.

## Portable checker replay

Run from the repository root using immutable tip bytes:

```sh
for f in \
  check_wilson_leading_pressure_dec12.py \
  check_wilson_ward_zero_count_dec12.py \
  check_wilson_ward_relative_dec12.py \
  check_wilson_ward_response_dec12.py
do
  python3 -I -B - < <(git show 6fd6e9e48c733565ba16530e9774ee13136c2b85:n1/research/joint65_20261211/$f)
done
```

All four commands exited with status zero:

| Checker | Total |
|---|---:|
| `check_wilson_leading_pressure_dec12.py` | 43,397 |
| `check_wilson_ward_zero_count_dec12.py` | 11,824 |
| `check_wilson_ward_relative_dec12.py` | 13,849 |
| `check_wilson_ward_response_dec12.py` | 5,424 |

## Proof-by-proof scope

### Highest coefficients

The leading-coefficient proof retains the original theta-zero B08 family, $3\mid N$, $t=N/3$, $\beta=4\log N$, the complete Ward polynomials, the negative Majorana exponent, and the original normalization. It derives the exact highest coefficients

$$
[m^{12V-2t}]P=-2B(t-1)E(t-1),\qquad
[m^{12V-2t-1}]\widehat\delta=-4B(t)E(t-1).
$$

It proves subexponential lower and upper bounds for these coefficients in units of $Z_{\rm g}^2$, and extends the pure-gauge coefficient estimate across the physical time range by a positive transfer and log convexity. The proof explicitly makes no inference from this highest-coefficient positivity to positivity of finite-mass mixed spinor determinants. It is a coefficient/pressure input, not a negative endpoint signal.

### Complex zero count

The zero-count proof compares the complete Ward polynomials with a free low-mode analytic factor, retaining all thermal modes in the actual integral. It gives a common disk estimate, a Jensen count of zeros of order $O(Vs^4)$, and a regular factor with bounded logarithmic real part and derivative. The common factor cancels in the mass quotient.

The final paragraph explicitly states that the result does not identify which zeros are real, separate a common zero of numerator and determinant, or assign an endpoint sign. Complex zero counting therefore does not construct an admissible real critical mass.

### Relative estimates

The relative proof removes disks of controlled total radius and compares the full original quantities and response:

$$
\frac{P}{Z_N^2},\qquad
\frac{\widehat\delta}{Z_N^2},\qquad
\frac{P}{\widehat\delta},\qquad
\left(\frac{P}{\widehat\delta}\right)'.
$$

Outside the excluded disks it obtains relative errors for gauge-restricted integrals and, through the retained multiplier, for the original integral. It also matches zero multiplicities in connected complex components and preserves endpoint parity on real intervals avoiding the disks.

The selected centers are not guaranteed to meet a prescribed critical root. The proof does not show that a real zero exists in the common family, that a chosen zero has nonzero physical denominator, or that a zero has the required $N$-scaled Ward-mass rate.

### Relative response and pressure

The response proof supplies common zero-free neighborhoods for the four normalized functions, holomorphic ratio control, and a pressure estimate throughout the signed window $|m|\le s$ with $s=\beta^{-1/10}$:

$$
-CVs^4(1+\log(1/s))
\le p-\log Z_{\rm g}-f
\le CVs^4,
\qquad
|p'-f'|\le CVs^2\sqrt{1+\log(1/s)}.
$$

This is a uniform pressure and relative-response estimate at centers selected away from the zero disks. It uses no assumption on the real zeros of $P$ or $\widehat\delta$. It supplies no endpoint signs, no lower bound for the physical mixing determinant at a prescribed mass, and no critical trajectory.

## Actual B08 descendant comparison

The unchanged ledger's Wilson statuses are:

| Gate | Ledger status | Applicability of this packet |
|---|---|---|
| B08.1 | Complete | Unchanged. The packet does not replace the accepted finite physical prescription and response. |
| B08.2 | Complete | Unchanged. The packet does not add the accepted conditioning supplier as a new result. |
| B08.2.1 | Complete | Unchanged. |
| B08.2.2 | Complete | Unchanged. |
| B08.2.2.1 | Complete | Unchanged. |
| B08.2.2.2 | Complete | Unchanged. |
| B08.3 | Partial | Unchanged. |
| B08.3.1 | Complete | Unchanged. |
| B08.3.2 | Complete | Unchanged. |
| B08.3.3 | Partial | Unchanged. The positive highest coefficient and positive-side coefficient bounds do not prove the strictly negative complete signed numerator at the lower endpoint, its separate nonzero denominator, or a common-family negative signal. |
| B08.3.4 | Complete | Unchanged. The packet refines leading coefficients and relative estimates but supplies no additional positive-side award. |
| B08.3.5 | Open | Unchanged. No actual same-family mass or controlled residual with $N$ times the original Ward mass tending to zero is constructed. |
| B08.3.6 | Complete | Unchanged. No new complete-current normalization supplier is claimed. |
| B08.4 | Open | Unchanged. No compatible interacting bare trajectory with additive tuning is constructed. |
| B08.5 | Partial | Unchanged. No critical-trajectory locality/source-domain theorem or complete renormalized soft-mass identification is supplied. |

The original PR239 source boundaries remain applicable. The four new proofs do not convert a coefficient sign into a finite-mass endpoint sign, a complex zero count into a real admissible root, or a relative estimate off excluded disks into a trajectory theorem.

## C14, C18, and related clauses

| Gate | Existing ledger status | Scope comparison |
|---|---|---|
| C14 | Partial | The packet improves coefficient, pressure, and relative source estimates on selected mass windows. It does not establish physical-resolution source integrability on the actual critical trajectory, the absolute-to-signed normalization comparison needed there, or the required near-zero/composite source ratio. |
| C18 | Partial | The pressure estimate is a supporting vacuum calculation and the relative bounds control selected centers after exclusions. They do not extract the prescribed accumulated vacuum normalization on a moving physical trajectory, control all retained sources after complete integration, or prevent the remaining volume-normalization loss in the physical source family. |
| D01 | Partial | No fixed-physical-separation two-point convergence along an actual common tuned Wilson trajectory is proved. |
| D02 | Partial | The packet controls selected Ward polynomials and their derivatives, not the full higher physical source hierarchy. |
| D03 | Partial | Complex zero and response estimates do not provide the unrestricted distributional hierarchy and common contact renormalization. |
| D04 | Partial | No common physical source hierarchy along the Ward-critical trajectory is constructed. |
| D05 | Partial | No nonzero separated interacting continuum witness is obtained. |
| E07 | Partial | No complete physically normalized regulator-defect bound for unrestricted sources, mixing, and current normalization follows. |
| E08 | Partial | No full local nonperturbative insertion expansion on the actual fluctuating critical measure follows. |

The F gates are unaffected. No global charge-domain, adjoint, invariant-domain, physical supersymmetry-action, momentum-normalized anticommutator, same-chirality algebra, or vacuum theorem is supplied.

No nondefault grade is assigned. No score, ledger criterion, or acceptance condition changes.

Signed scope review: **OpenAI GPT-5.6 Luna**, distinct internal GPT reviewer. This attribution is neither external human approval nor approval from a different model family.
