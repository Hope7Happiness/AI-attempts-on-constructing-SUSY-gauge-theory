# Uniform coupling remainder for the complete first overlap block

Human operator: Li Botao. Proof author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_dec10`. Distinct internal AI reviews and corrections:
`/root/wilson_dec10` and `/root/gate_review_dec10`. Integration: `/root`.
Date: 10 December 2026, Asia/Shanghai. Original issue: [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

This packet proves a volume-independent quadratic coupling remainder for
the **complete reduced effective logarithm of the original first massless
overlap block**. The exact compact fine-gauge integration, orbit Haar
integration, fine Majorana integral, retained variables and every original
source coefficient remain in the theorem. The coarse output stays in the
already specified intrinsic domain. Its physical coarse integration is
still a later task.

## Result and calculation

The [proof](uniform_even_coupling_remainder.md) first establishes a uniform
second real coupling derivative in the existing rooted coefficient norm.
Exact evenness then gives equation (R) by the integral Taylor identity,
including its factor one half. The raw source definitions, original mass
zero and coarse output are fixed during differentiation. All physical
negative coupling powers and spacing factors must subsequently be restored.

The new estimate includes the compact complement. The local scalar
derivative coefficients are exactly

\[
\int_0^1t(1-t)\,dt=\frac16,\qquad
\int_0^1t^2(1-t)\,dt=\frac1{12}.
\]

The second exponential derivative contains both the quartic insertion
and the product of two cubic insertions, with coefficients one twelfth
and one thirty-sixth. The proof allocates one Gaussian precision share
to the complete marked monomial. Its equation (12a) supplies a common
moment constant per marked primitive, and every rough primitive uses the
weakened tail. This makes the selected-family bound multiplicative even
when separate marked factors meet the same rough component.

The exact good/bad recombination cancels the auxiliary good-ball powers.
Integrating the residual Gaussian cancels the finite whitening determinant
against its own quadratic determinant. Equation (5) retains the stationary
Hessian determinant, original Haar and collar factors, lifted Pfaffian,
Wilson scalar constant, stationary action and kernel normalization.
Arbitrary original rows retain their entire orbit-Haar source average;
that average is not replaced by a single Gaussian source polynomial.

The C13 extraction consequences concern the correction to the complete
effective logarithm relative to that exact stationary expression.
In particular the generated source-free retained degrees at least four
have the same quadratic coupling gain. The Gaussian density itself
already has higher retained coefficients at the endpoint; those are
not claimed to vanish.

## Review and verification

- [Independent analytic review](independent_analytic_review.md): local
  coupling identities, common moments, primitive budgets, connected
  logarithm, normalization and coefficient extraction.
- [Independent endpoint and scope review](independent_even_remainder_scope_review.md):
  complete scalar/source endpoint, support conversion, corrected
  multiplicative envelope, exact source pins and unchanged scoring scope.
- [Exact finite checker](check_even_coupling_remainder.py): complete
  twelve-coordinate fine Berezin fixtures, retained/original source
  coefficients, Gaussian coupling coefficients, stationary factors and
  the relevant negative controls. Its finite algebra is separate from
  the analytic volume-independent theorem.
- [Finite check receipt](even_coupling_remainder_checks.json): 140,176
  exact rational assertions. Each of the two fixtures retains twelve
  fine variables, four retained variables, four original source rows
  and all 256 exterior coefficients; coupling coefficients are checked
  through degree four and Gaussian powers through degree twelve.
- [Immutable input manifest](even_coupling_sources.json) and
  [source audit receipt](even_coupling_source_audit.json): all thirteen
  source blobs match their exact bytes and hashes.

Run the finite checker from the repository root:

```sh
python3 -I -B n1/research/overlap_even_remainder_20261210/check_even_coupling_remainder.py
```

The separate [source checker](check_even_coupling_sources.py) takes
`--source-root` pointing to copies of the immutable inputs named in the
manifest. It verifies the Git blob, SHA-256 and byte count of every file;
it does not download or rewrite an input.

The proof and both reviews identify their immutable input blobs.
The four C04/C11 supplier files from historical PR #268 retain that
availability; this packet does not silently make them main-only evidence.

## Scoring and remaining theorem

**No score changes are requested.** The separately merged assessment in
[PR #427](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/427)
is Wilson--Majorana **59.08** and adjoint overlap **56.40**. C13 already has
complete credit. The exact deficits to the current target 60 are **0.92**
and **3.60**.

This new remainder does not establish next-input membership for the
actual successive outputs, normalized physical massless source bounds,
or a running trajectory with a renormalization condition at fixed
physical distance. The additional mixed coupling derivatives for the
joint stress/contact-deformed input also remain to be supplied. C15,
C16, the physical current and the continuum construction receive no
additional credit from this packet.
