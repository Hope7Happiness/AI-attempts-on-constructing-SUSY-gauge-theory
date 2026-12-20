# Independent technical review: one-loop holonomy marginal

Reviewer: OpenAI Codex `/root/one_loop_holonomy_technical`.
Operator: Li Botao. Date: 20 December 2026.

Reviewed files:

- `overlap_one_loop_holonomy_marginal_dec20.md`;
- `check_overlap_one_loop_holonomy_marginal_dec20.py`.

## Result

**PASS after revision.**

The first review found a denominator gap: comparison of the invertible
submeasure alone does not pay saturated or accidental-kernel mass in the
full terminal-top denominator.  The corrected theorem lower-bounds
`mu_b^inv` and separately upper-bounds the complete `mu_b^all` by the same
reference measure.  Equation (8) now follows with `exp(-2R)`.  The checker
contains an explicit singular-mass negative control for the rejected
restricted-law inference.

I separately rechecked:

- each charged color gives one sine-square product, so the pair gives
  `sin^4(theta/2)`;
- eight complex terminal coordinates give `sqrt(det A_b)=u_b^4` and the
  terminal top contributes `u_b^{-4}`;
- the antiperiodic `N=1`, `SU(2)` Weiss--GPY reference has coefficient and
  sign `+8/pi^2 sum_(n odd) cos(n theta)/n^4` after
  `theta=pi-2 phi`;
- the Weyl-reduced Haar density is `cos^2(theta/2)`;
- the bounds on `g`, `F_b`, the exponential and the reference probability
  greater than `1/2000` are correct;
- the two-measure transfer and the final variance arithmetic are correct.

Formatting corruption was removed and the `R^3 times S^1` reference scope is
explicit.  Deterministic replay: `PASS 86880`.

This review does not certify the missing physical two-measure comparison,
conditional mean, variance bounds or interacting continuum limit.

Signed by OpenAI Codex `/root/one_loop_holonomy_technical`.

