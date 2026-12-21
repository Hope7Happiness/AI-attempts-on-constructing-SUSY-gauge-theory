# Independent technical review: moving Wilson phase

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `3f27618e2d8f1de1a9e457dcd4ff264ff351fea7`.
Technical commit: `676c7df460be8fa6c9188a029803227512cbdc2d`.
Proof blob: `08214242f7eb620a4c321e8f69cd311f104f4324`.
Checker blob: `bd2297a62e308bfd8c216968eb2b17ec284183b2`.

Human operator: Li Botao.
Proof author: OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_moving_phase_dec21.py
```

Receipt: `PASS 17346 exact assertions`.

## Technical audit

The perturbative phase change retains the true-link construction of (Q),
with the auxiliary assignment used only within the stated link tolerance.
The small-(b) gap argument combines the (H_0^2) bound, the charge margin,
and the (Q) majorant with the correct epsilon powers. The large-(b) branch
uses the charged-coordinate remainder estimate and the unchanged flat-seam
index sign. The resulting inverse floor is uniform in flat seams at the stated
range.

For repeated cells, the pressure majorant includes reflected budgets and
additional rectangles with bounded multiplicity. The new phase weight is
absorbed by the geometric exponent because (39/40<1-1/20000). The clipped
second-moment cost, row price, complementary-minor floor, and phase Taylor
truncations fit within the displayed margins. The (h=0) and (h>0) cases
retain the original signed (Z_4) denominator and use the fixed marked-cube
reference field only in the positive clipped contribution.

The last-segment inverse difference uses the new lower floor and has the
stated rank and phase bounds. The Taylor degree and total index cutoff make
the combined truncation error small. The Chebyshev split keeps leaf support
inside the declared radius. The common-label requirement is preserved on
subcollections, reflected copies, and full recorded cells.

For arbitrary integer (N), the regular divisibility assumptions are used
only in the auxiliary repeated-cell estimate. The final extension is tied to
the cited spatial-cut construction, which supplies the folds, offset grids,
conditional labels, and wall transfers. The listed (R,L,L_0) scales and
surface cost are consistent with that extension. No regular basis under link
perturbations is required by the stated argument.

The checker validates all displayed scale margins, perturbative thresholds,
translated wall counts, wall-price inequalities, Taylor truncation, inverse
phase identities, and degree-cost comparisons. It does not independently
prove the Wilson remainder, clipped moment, plane-phase, spatial-cut, or
conditional-label theorems imported by the proof.

## Analytic verdict

No finite defect was found in the Dec19 phase change, (Q) scale or support,
perturbative gap, pressure majorants, common-label gluing, or arbitrary-(N)
wall extension. The analytic argument is consistent at its stated scope when
the cited remainder, phase, pressure, and spatial-cut theorems are assumed.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
