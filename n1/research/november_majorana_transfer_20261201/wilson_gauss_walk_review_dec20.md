# Independent technical review: Wilson Gauss-law walk

Issue: #270

Repository commit: `33d4d62f0446fbdee556fe6c9bfdb8dfbbc7bb2b`

Proof: `n1/research/november_majorana_transfer_20261201/wilson_gauss_walk_dec20.md`

Checker replay command:

```text
git show 33d4d62f0446fbdee556fe6c9bfdb8dfbbc7bb2b:n1/research/november_majorana_transfer_20261201/check_wilson_gauss_walk_dec20.py | python3 -I -B
```

Replay output:

```text
{'basis plus': 180, 'basis minus': 180, 'basis force': 180,
 'different ratios': 180, 'mixed derivative': 180, 'force pairing': 180,
 'complete square': 180, 'Haar product rule model': 9,
 'dot and cross': 9, 'path power': 22, 'telescoping': 22,
 'neighbor weights': 22, 'ratio residual': 100,
 'endpoint probability': 56, 'gap sign': 94, 'power tail': 1692}
PASS 3286
```

## Audit

The shrinking-gap alternatives are stated on the full thermal columns with
the fixed spectator-spin cap, `m` in a compact subset of `(-1,infinity)`,
`beta/log N` in a compact positive interval, and

$$
h=\beta^{-1},
\qquad h^{1/4}\le\gamma\le1.
$$

The deficit estimate uses the correct two-centerings comparison.  On
`r <= exp(-gamma/2)`, the factor `1/t-t` is at least `gamma`; the upper
ratio tail is suppressed by the `M`-th power.  Since the proof uses `M=N`
and `N gamma` dominates `|log h|` on the declared beta range, the omission
of the high-output tail is valid to every fixed power of `h`.

For the excess estimate, the walk length is `n=O((1+d)^2)` and the endpoint
probability loss gives the stated polynomial.  The resulting scale

$$
\zeta=(1+d)^5\sqrt h
$$

is consistent with the prefix telescoping and the `C^(n+1)` growth bound.
The high-label estimate combines the polynomial growth in the maximum input
label with the thermal tail `exp(-c a)`; because `n=O(beta^(1/5))`, its
exponent is dominated by the tail for `a>A beta`.  The same argument applies
to the indicated output sectors and adjoint-order variants.

The intermediate and final spectral ratios are ordered consistently.  In
particular, with `s` the intermediate ratio and `r` the final ratio, the
identities in (5) place `s u` and `r p_cross u` on the correct sides of the
derivatives.  The force pairing in (6) therefore avoids an estimate on
`V(P)`.  The checker tests noncommuting matrices, distinct ratios, both
centerings, the force pairing, and the complete-square identity.

The Haar cancellation in the closing comparison has the right dot/cross
sign: the mixed terms cancel after integration by parts, and the remaining
pure-force terms cancel after doubling.  The checker verifies the product
rule and dot/cross identity in its exact polynomial Gaussian model.  The
actual Haar integration-by-parts and relative Fock errors remain supplied
analytic inputs from the cited static bounds.

The final absorption is algebraically consistent.  From

$$
\gamma U^2\le C\sqrt h\,(U+\sqrt h)
$$

one may use the looser bound `U <= C sqrt(h)/gamma`, yielding

$$
E_e(R)\le C h(1+d)^{10}/\gamma^2.
$$

The deficit conclusion has the corresponding `C h/gamma` scale.  Domains
are finite-cutoff smooth sectors with `tau_S>0`; the proof explicitly
restricts the inverse/trace manipulations to these domains and invokes the
factorial Bessel tails for the required extensions.

## Scope and qualifications

No decisive finite algebraic, sign, ratio-order, polynomial-growth, Haar
cancellation, or exponent defect was found.  The checker is a finite model
certificate: its endpoint-probability loop and power tests do not prove the
all-distance multinomial estimate, the uniform Bessel-tail truncation, the
full Haar integration-by-parts identity, or the trace-class limits.  The
result is therefore conditionally accepted at the stated finite-cutoff
scope, with those cited transport, threshold, static-bound, and spectrum
estimates retained as dependencies.  It does not by itself establish a
continuum C14/C18 closure or any ledger grade change.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
