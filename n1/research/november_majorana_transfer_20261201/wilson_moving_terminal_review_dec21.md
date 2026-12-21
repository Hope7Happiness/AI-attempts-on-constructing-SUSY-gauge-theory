# Independent technical review: moving Wilson terminal estimates

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `3f27618e2d8f1de1a9e457dcd4ff264ff351fea7`.
Technical commit: `8edc3190c0b43cb6acedcf4d1640e0faf54e2bbc`.
Proof blob: `0b04f0ca3e2439e368f0245d5e3c797eac3cafa2`.
Checker blob: `cd4262fce1fc6ba50efd8e42062a0a67e8be6c0f`.

Human operator: Li Botao.
Proof author: OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_moving_terminal_dec21.py
```

Receipt: `PASS 53214 exact assertions`.

## Technical audit

The inhomogeneous radius bookkeeping is consistent for both terminal forest
observations. The (U) constant term is charged through (1+r_X), while
(H) uses (r_X). The first product-Haar error has no circle term. The
second error has the circle term only for the full fine-temporal-link
observation, together with the $(\beta/b)^4$ correction. The terminal
observation omits that circle term. The deterministic test condition is
separated from the integrated array statement.

The neighboring-cell argument removes zero coefficients before arm splitting.
A nonzero edge marks its origin and either a nonzero target, a distinct second
incoming origin, or an anchored target. The independent terminal rotation
removes an unanchored singleton. Thus every marked vertex has a marked
neighbor. The connected-set summation on the bounded-degree graph correctly
starts with two weights and yields a quadratic majorant. The anchor reduction
and root-triplet rule give the stated powers for coincident sites.

The extra temporal-circle analysis retains all fine temporal links. Large
labels or small ternary divisors receive the direct circle damping. The
remaining (d=b/3) and (d=b/9) columns use the six-forced-occurrence
argument and the marked-block price. Internal cancellations between mean paths
and circles are allowed. The product over $n\ge2$ time cells gives the
quadratic block bound, and the transition from the twelfth power to the
quadratic summed radius uses the smallness condition on (t_X).

The physical smearing substitution has the correct factor

```text
r_X = R^(5/2) sum_i r_i ||f_i(X)||_1
```

and therefore the displayed identity for (sum_X t_X^2). The volume and
physical-tag scalings are consistent. The exact Gaussian factor in (U) is
restored after the contact-removed density estimate. The array-first and
integrated orders are distinguished, and positivity for logarithmic division
is used only after the stated error is below one.

The checker validates root partners at $n=2$, marked-neighbor and boundary
cases, connected-set walks, anchor and six-occurrence powers, circle prices,
smearing and physical-tag scalings, and volume normalization. It does not
independently establish the terminal forest Fourier estimates, gauge
disintegration, six-occurrence analytic theorem, or the physical
renormalization of local composites.

## Analytic verdict

No finite defect was found in the support graph, charged singleton and anchor
accounting, fine temporal-link coverage, $b\ge A\beta$ extension, physical
smearing, or normalization. The result is analytically consistent at its
stated scope when the cited terminal forest, arrays, and forest-density
theorems are assumed. It does not provide renormalized local composites or
the missing critical-mass spin estimate.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
