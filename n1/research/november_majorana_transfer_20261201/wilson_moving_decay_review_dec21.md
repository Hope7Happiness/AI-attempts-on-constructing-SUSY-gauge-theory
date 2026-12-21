# Independent technical review: moving Wilson decay

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `3f27618e2d8f1de1a9e457dcd4ff264ff351fea7`.
Technical commit: `1264400992cbdf7d3942997a30422b4fb5d1245d`.
Proof blob: `517bc4bf0bc78ec3bce006314a17a8851429a7af`.
Checker blob: `a19f9a29ed13f573f12dca9114a5686d216ba023`.

Human operator: Li Botao.
Proof author: OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_moving_decay_dec21.py
```

Receipt: `PASS 410461 exact assertions`.

## Technical audit

The variable tilt keeps $s=u-\alpha_*g^2$ and
$\theta=s-\epsilon g^2/4$ positive throughout the stated mass range. The
small-(b) inverse gap follows from the moving-phase (Q) bound and the
epsilon margin. The large-(b) branch uses the charged-coordinate remainder
and preserves the original signed (Z_4) comparison. The inverse polynomial
support and lower endpoint are compatible with the listed (R_1,L,L_0)
scales.

The good-row criterion records complete enlarged cells, so a row is usable
only after all relevant labels and reflected copies have been included. The
moving inverse estimates retain the tilt in both the direct and residual
terms. The polynomial support stays inside the declared radius. The path
charging argument uses lifted distance, assigns disjoint paid intervals,
allows repeated visits to bad cells, and bounds the combined cost for up to
the stated growing number of paths. Unselected paths retain the explicit
(1/R_1) rate.

Exact removal of the shift uses the absolutely convergent inverse expansion
with the common conditional labels. Skewness is applied before reversing
contractions. The endpoint restoration has the correct plus/minus pair, keeps
the two ordered rows, and preserves lifted seam signs because all supports
remain below half a period. The nonwinding traces cancel before one winding
is selected. The original signed (Z_4) denominator is retained.

For arbitrary periods, the regular repeated-cell estimates are passed through
the cited spatial-cut construction. Its folds, common labels, offset grids,
and wall transfers supply the nonregular divisibility step. The growing-degree
case is expanded in unused site coordinates and has the displayed matching
cost without a spurious factorial improvement.

The checker validates tilt ordering and gaps, path lengths, lift uniqueness,
coverage, repeated-cell overlap, bundle counts, and inhomogeneous matching
majorants. It does not independently establish the moving-phase inverse,
spatial-decay endpoint, common-label spatial-cut transfer, or signed
Pfaffian comparison.

## Analytic verdict

No finite defect was found in variable tilts, growing degree, overlap records,
exact restoration, polynomial supports, mass and winding ranges, or original
sign handling. The analytic argument is consistent at its stated scope when
the cited Dec19 decay and endpoint theorems and the moving-phase input are
assumed.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
