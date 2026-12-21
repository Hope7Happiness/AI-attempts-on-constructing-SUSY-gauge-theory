# Independent review of the overlap derivative-source proof

Issue #305, `adjoint overlap C14 and C18`.

Reviewed commit: `c553250e207ba9a57b0905f767e76f97189119e2`.

Proof blob: `9d6341725110f92f110a9ac63ea8dca5ddc35b16`.

Checker blob: `74a0fe6d7b5dd84fa30eb78d8b60d393fa4a895a`.

The pinned files were extracted with `git archive` and replayed with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_derivative_sources_dec21.py
PASS 62673 exact assertions
```

The finite replay checks Pfaffian slot assignments, contact counts, scaled
minor powers, complementary products, shrinking-window covers, trace slack,
two tail balances, strict suffix gains, and all explicit rates.

The physical factors are consistent. Mean rows retain `b^(-1/2)`, hard and
low pair costs are separated, and the exterior product has no division by an
active low height. The contact enumeration and Pfaffian minor bounds cover all
terms at fixed row degree, including forced zeros and the zero-index sector.
The estimate explicitly does not replace a nonzero-index reduced vacuum by
`Z_0`.

The trace-growth estimate uses the two independent suffix tails. The choice
`p=7/18`, the balance
`t=max(2/5,(2-alpha)/(4+p))`, and
`v=min(2/5-alpha,7(2-alpha)/79)` give the displayed decay. The shrinking
window argument rescales the low heights and resolvent weights while keeping
the original measure, site count, and row strength. The product of the
rescaled low factor and the modified reduced measure remains the original
Pfaffian measure. The finite product event in (1) excludes exact zeros. Exact
zeros may enter only through the separate derivative test (2) and the
terminal suffix test (7)--(8), with their additional hypotheses. No fixed
physical gap is imposed there.

The derivative and suffix dependencies are used in their stated domains.
The derivative-word estimates are applied on the relaxed trace and suffix
events, and the Schur response supplies the single-placement alternative.
The explicit rate conditions leave positive slack for every fixed row degree.
The terminal-scale statement is separately scoped to its product test and
does not assert the complement.

No finite physical-factor, contact, trace-growth, shrinking-window, zero,
charged-scope, or explicit-rate defect was found. The result remains
conditional on the cited derivative-word, Schur-derivative, collar,
Pfaffian, and reduced-sector analytic estimates. The checker does not prove
their uniform measure bounds, and the theorem is silent outside the stated
spectral, trace, product, and suffix tests.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
