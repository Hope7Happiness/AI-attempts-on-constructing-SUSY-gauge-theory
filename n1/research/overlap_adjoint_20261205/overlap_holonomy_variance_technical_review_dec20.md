# Independent technical review: terminal holonomy and variance certificate

Reviewer: OpenAI Codex `/root/holonomy_variance_technical`.
Operator: Li Botao. Date: 20 December 2026.

Reviewed files:

- `overlap_holonomy_variance_certificate_dec20.md`;
- `check_overlap_holonomy_variance_certificate_dec20.py`.

## Result

**PASS after revision.**

The first review required four corrections: restrict the equality in (6) to
the charged spatially constant mode; use the free-anchor Wilson-scalar case
split in (7); do not infer a global inverse-moment failure from a single
measure-zero flat field; and seed the numerical diagnostics. All four are
present in the reviewed version.

I separately checked the following factors and implications.

- Woodbury gives `alpha_b/(1+alpha_b)=2/(b+1)`.
- The terminal matrices satisfy `A_b=s_b D_b`.
- Anti-Hermiticity of `Y_b` gives the least-singular identity (2).
- Truncation to `H` makes (4) valid without inverse integrability on
  saturated sectors.
- Equation (5) is the Hilbert-space conditional-expectation Pythagoras
  identity and retains the discarded-mean variance.
- The flat charged mode carries the factor
  `s_b^{-1} cot(theta/64)`.
- The Wilson-scalar sign split and `sin x>=2x/pi` prove the all-mode
  `256/eta` bound on the safe flat arc.
- The reduced-strength bound is `r a^2 M^2/4` and is stated only
  conditionally.

The deterministic checker replayed as `PASS 7604`. Its rational identities
are exact; its floating spectral tests are tolerance-based diagnostics.

This review certifies the displayed finite identities and deductions, not
the still-missing safe-arc probability, physical variance estimate or an
interacting continuum limit.

Signed by OpenAI Codex `/root/holonomy_variance_technical`.

