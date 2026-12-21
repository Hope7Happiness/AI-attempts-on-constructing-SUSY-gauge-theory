# Independent technical review: moving Wilson form

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `3f27618e2d8f1de1a9e457dcd4ff264ff351fea7`.
Technical commit: `c30a93426e407954d61e4735f2e1f50f0572d7e7`.
Proof blob: `bb14eaf9613c31ed9ddce056680d796c81c58049`.
Checker blob: `4b71f7f33302bdffd97c8f2745ba7d24ec974b99`.

Human operator: Li Botao.
Proof author: OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_moving_form_dec21.py
```

Receipt: `PASS 6025 exact assertions`.

## Technical audit

The moving-radius choices are internally consistent. The finite primitive is
used with the stated epsilon powers, the face and feature supports fit inside
the enlarged cells, and the clipped rough-site restriction precedes the good-
site power estimates. The concentration exponent from the rank budget is
stronger than the final Markov parameter after the epsilon substitution.

The linear face term keeps the original noncommuting order and uses the
centered Gaussian term before the clipped high-energy tail. Repeated links,
reflections, complementary paths, and wall targets receive the stated
incidence bounds. The normal-tail and witness-face charges are nonnegative and
their squared sums are kept for the later rank estimate.

The tile concentration uses a dyadic open chart, repeated marks, and the
specified slab and parity decomposition. The local Taylor errors retain the
quadratic terms. The tile volume is included in the failed-tile budget. The
rank and boundary powers fit inside the final epsilon exponent. The passage
from regular tiles to the original form uses the contact mean estimate and
keeps high-face weights as nonnegative exceptional terms.

The positive-reference construction uses the pinned free inverse, Schur
complement derivatives, and a small momentum cutoff. Its wall loss and
Riemann error are recorded separately. The cell return procedure combines
weights at their base before copying, then bounds the kinetic return and rank
costs by squared onsite weights. This preserves cell ownership and avoids an
uncontrolled cross-cell independence assumption.

The final rank comparison retains the sixteen reflected versions, coordinate
projections, high-face witnesses, feature failures, and perturbation buffers.
The semidefinite form margin and epsilon-dependent kinetic loss are used only
after the combined onsite error has been bounded. The stated tail estimate is
conditional on the cited feature, contact, energy-box, and moving-symbol
theorems.

The checker validates scale inequalities, pinned Schur complements and normal
equations, gauge-zero tests, return weights, spectral rank majorants, and all
listed exponent arithmetic. It does not independently establish the Gaussian
chart concentration, Wilson wall transfer, feature tails, positive-reference
inverse, or the original moving-symbol estimates.

## Analytic verdict

No finite defect was found in moving radii, concentration powers, clipped
budgets, wall transfers, rank estimates, or the stated hypothesis extensions.
Independently of checker coverage, the analytic argument is consistent at its
stated scope when the cited moving-symbol, feature, contact, energy-box, and
positive-reference theorems are assumed.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
