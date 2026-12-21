# Overlap vacuum-comparison scope review

Signed review date: 2026-12-21 UTC
Reviewed range: `b8c532040053065ea2f7ac75730d706403520c14` through `c553250e207ba9a57b0905f767e76f97189119e2`.

## Isolated replay receipt

The seven pinned checker scripts were executed with `python3 -I -B` from the pinned checkout. Every replay passed:

| commit | checker | result |
|---|---|---:|
| `b8f60cd9240b955e0d3c3b94f8d1313e81858fca` | `check_overlap_opposite_marks_dec21.py` | `PASS 15845` |
| `17761424ea45106147b5a5bc55bdc73d843fdeaa` | `check_overlap_opposite_vacuum_dec21.py` | `PASS 37196` |
| `37f352bac67bcaae89c34bc2a8f5293a2c230d32` | `check_overlap_opposite_sources_dec21.py` | `PASS 483660` |
| `be922047015c9b7e7fec8e3e7df603d1331f013a` | `check_overlap_low_derivatives_dec21.py` | `PASS 11587` |
| `a3da942147e48a20e715847270a87c366f60ced6` | `check_overlap_derivative_words_dec21.py` | `PASS 103341` |
| `25124549808fa1fdde4682d7550b5732ad720c39` | `check_overlap_schur_derivatives_dec21.py` | `PASS 25724` |
| `c553250e207ba9a57b0905f767e76f97189119e2` | `check_overlap_derivative_sources_dec21.py` | `PASS 62673` |

The `opposite_vacuum` replay used its pinned `check_overlap_opposite_marks_dec21.py` dependency. The seven checker Git-blob identifiers, in the same order, are:

```text
f4f7c35473066636039c05f94a246664574aa53f
fdf189b704e71b727ef0e24c95e761b463132663
836578e3f7604a4336bf0961f11839ad92bd5998
d788e79038105b2681e28826b2509a2ece928965
449060a3a4113b77a5e723c406dd540fe29ff483
25fe6bc35d14841427bf9d83aa1b26e2d858f786
74a0fe6d7b5dd84fa30eb78d8b60d393fa4a895a
```

These are finite exact assertion replays. They do not independently prove imported analytic estimates, continuum limits, or physical normalization statements.

## Scope of the seven results

1. **Opposite marks (`b8f60cd9`).** Detects both positive and negative overlap charge marks, including neutral net-index combinations. It assumes fixed rank, separated supports, low projection, a hard complement, and imported local-limit and image-counting estimates. The finite checker does not test those uniform local limits analytically.

2. **Opposite vacuum (`17761424`).** Compares separated chiral profiles with the original vacuum for selected active low planes and both charge orientations. The proof has the general separated low/high spectral alternative (2), and the separate `d = 0` alternative (3), which may still have `j < q`; it is silent on the complement of the stated spectral and profile tests and is not a full physical-resolution infrared or topological-saturation comparison.

3. **Opposite sources (`37f352ba`).** Controls terminal rows on the bad-site event `mathcal T`, with suffix regularity and low-singular-value hypotheses. It uses the original vacuum normalization `Z_0` and does not divide by a charged-field vacuum. It controls the zero and nonzero complementary products in the stated cases, but does not estimate missing profiles, arbitrary intermediate spectral scales, or the integral where condition (1) fails.

4. **Low derivatives (`be922047`).** Bounds integrated low determinant derivatives in a separated spectral window. The result is an event/window estimate and explicitly does not bound the Fisher information of the complete terminal-top distribution.

5. **Derivative words (`a3da9421`).** Transports low derivative weights on the event `H >= N^(-A)`, with fixed rank, relaxed spectral support, and derivative masks with bounded link-metric derivatives. It also gives a distinct-suffix estimate under its suffix hypotheses, but it is not a global trace estimate or a complete physical source/profile result.

6. **Schur derivatives (`25124549`).** Controls Schur-complement derivative tensors and exterior powers at a fixed base field. The argument includes accidental zeros and gives the finite-dimensional dimension estimate needed for the tensor step. The checker tests multiplication, graph compression, chiral response, and scales, but the finite tests do not replace that uniform dimension argument or the full physical integration.

7. **Derivative sources (`c553250e`).** The thermal row bound (1) is normalized by `Z_0` on `mathcal R`, which explicitly excludes zeros; it has no physical gap, fixed count in a physical interval, bound on `Tr G^(-2)`, path test, face test, deficit test, or chiral-profile test. The separate fixed-window derivative test (2) can include exact zeros and, at `h = 0`, is normalized through `Z_0`; its zero case is handled through a nonzero fixed-order Schur derivative. The suffix test (7)--(8) can also include zeros, but for `h > 0` uses `Z_red` in the reduced-sector estimate. These are event-restricted row/contact bounds and do not estimate the complement of the tests or prove replacement of `Z_red` by `Z_0` at nonzero index.

## Gate assessment

No Map 1.7.0 status change or grade increase follows from these replays. The existing adjoint-overlap statuses remain partial:

- **B08.5:** no interacting critical trajectory, local soft-mass identification, or full locality/source uniformity;
- **C14:** selected low/source sectors only; no full physical-resolution infrared/source integrability, complete near-zero/topological saturation, or chiral-pair normalization mechanism;
- **C18:** no common-history vacuum extraction or cutoff/volume-uniform normalized source ratios; exponential numerator/denominator losses are not eliminated globally;
- **D01:** no convergence of the complete physical two-point family or retained low-energy expectation;
- **D02:** fixed-rank selected derivative/source bounds do not cover every higher-order coefficient with the full Pfaffian-minor polynomial, zero modes, cutoff tightness, and physical-test dependence;
- **E07:** no complete source-weighted regulator-defect control on the full physical source class; these overlap estimates are not a reconstruction/current-defect theorem;
- **E11:** no dense physical insertion algebra, both chiralities in all saturated sectors, or the required limit exchanges and distributional continuity.

Disposition: **all seven finite checkers pass; no physical proof gate is closed and no status or grade increase is justified.**

Signed: Li Botao, operator; OpenAI Codex GPT-6 `/root/row_scope`.
