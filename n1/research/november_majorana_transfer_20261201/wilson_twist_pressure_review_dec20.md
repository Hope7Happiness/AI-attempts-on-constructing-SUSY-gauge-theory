# Independent technical review: `wilson_twist_pressure_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `2f626efe95020667e18d03e3536e85b36c67519a` at `n1/research/november_majorana_transfer_20261201/wilson_twist_pressure_dec20.md`. No repository file was edited, no score was changed, and no status claim is made.

## Checker replay

The pinned checker passes:

```text
11248 exact checks
```

It tests occupation estimates, matrix compression, spin restoration, locality, and the powers of `beta` and `N`.

## Audit

The proof uses the true all-antiperiodic Fock state `rho_s`, not a formal free replacement. Site signs restore translated seams and preserve the scalar marginal, so the bond-chord expectation is uniform. The occupation estimate separates the low-energy shifted-grid modes from the high modes; `delta=beta^(-1/40)` gives the stated `beta^(-3/40)` count after combining the log-norm deficit with the mode count.

The localization projection contains the rotation patches and has rank `O(A L)`. The deterministic tail of the canonical-product inverse is `O(A L exp(-cL))`; the link fluctuations and tree-frame transport are estimated in squared Hilbert--Schmidt norm, with `sqrt(P)` and `beta^(-1/8)` factors tracked in (9). The trace-norm conversion uses the finite rank rather than a full Fock-space trace norm. The matrix-log resolvent integral is valid because the one-body inverse square roots have uniform `c_J+t` bounds.

In (10), the occupation factor and flat rotation estimate multiply as one-body norms: `sqrt(A L beta^(-3/40))` times `sqrt(A/L)` gives `A beta^(-3/80)`. Together with the localized replacement and flat vacuum terms this yields `A(L^(-1)+L^2 beta^(-1/8)+beta^(-3/80))`. With `L=beta^(1/32)`, the kinetic comparison gives `beta^(-1/32)`; the remaining terms decay faster. The spin-state change is therefore controlled in the original signed logarithms before volume division.

The terminal consequence correctly retains the normalization factor and its `b^4/(N beta^(1/32))` cost, but explicitly does not promote this to a critical normalized composite, Ward numerator, absolute-to-signed ratio, or full blocking theorem.

## Scope and verdict

**Conditionally accepted.** No true-spin-state, positivity, localization-before-compression, trace-factor, covariance, or exponent error was found. The pinned checker passes `11,248` exact checks. The transfer positivity, occupation, screening, canonical-product, and interacting tangent estimates remain imported analytic inputs; the stated theorem is valid only under them and does not close the physical source normalization.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
