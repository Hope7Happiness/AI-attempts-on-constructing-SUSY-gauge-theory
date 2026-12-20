# Independent technical review: `wilson_twist_sources_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `f199ee8ebe651a9be7e8d5abaa6370a7b1f2390e` at `n1/research/november_majorana_transfer_20261201/wilson_twist_sources_dec20.md`. No repository file was edited, no score was changed, and no status claim is made.

## Checker replay

The pinned checker passes:

```text
31514 exact checks
```

It covers noncommuting insertions, moving spin labels, simultaneous spectral restrictions, ternary counts, and contact costs.

## Audit

The pre-Gauss trace bound correctly uses Schatten Holder with operator norms for arbitrary bounded temporal-link-dependent operators. The coefficients may depend measurably on the entire fixed temporal array without altering the spatial representation selection rule. Telescoping the `N` transfer factors is necessary: once one factor is outside the charge cutoff, the charge-change bound forces every intervening cut above `K_*-H`; the argument therefore correctly charges the high-spin tail at every transfer factor rather than only once.

The isotypic projection is applied before temporal integration, and no commutation with insertions is assumed. The first line retains the unrestricted normalization `Z_un/Z_eta`; the second is a total-variation bound after multiplying by arbitrary temporal functions of modulus at most one. The static-tail exponent and the required `K_*-H` margin have the correct direction.

The coefficient norm estimate for same-time gluino rows uses the canonical split into annihilation/creation parts and retains the factor `sqrt(2/(1+m))`. Bare adjoint site rows carry doubled spin two; products carry the sum of charges. Ternary path transport is not incorrectly treated by a last-step spatial norm: the expansion into `b^4` site terms, at most `3j` digit moves, temporal scalar factors, and the `b^(-5/2)` mean normalization gives the stated loose `C_J b^(11/2)` cost. Repeated positions and Grassmann-zero terms are retained.

The contact expansion preserves the original negative quadratic, the common translation scalar `c_b`, ordered subsets, spectators, and physical tag-radius factors. The final error threshold correctly includes terminal doubled-spin `2D`, mean charge `(12j+2)p`, and the static-tail margin. The note explicitly does not claim smallness of the retained trace, low-charge ratios, or an inverse on exceptional histories.

## Verdict

**Conditionally accepted.** No pre-Gauss normalization, isotypic-selection, coefficient-norm, arbitrary-temporal-array, ternary-path, contact-order, or spectator error was found. The pinned checker passes `31,514` exact checks. The result remains conditional on the cited positive transfer, static-tail, canonical-metric, and forest-density inputs and does not establish the retained low-charge trace itself.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
