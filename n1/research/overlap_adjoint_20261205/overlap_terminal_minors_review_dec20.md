# Independent review: overlap terminal minors

Repository commit reviewed: `2a3551dab8fedf7b498fdadf14bc790f44def3c8`

Proof: `n1/research/overlap_adjoint_20261205/overlap_terminal_minors_dec20.md`

Checker: `n1/research/overlap_adjoint_20261205/check_overlap_terminal_minors_dec20.py`

Referenced proof: `n1/research/overlap_adjoint_20261205/overlap_frequency_minors_dec20.md`
Referenced squared-minor pin: `8807982c005cd4413fd25a67b4359af70b539e70`

Checker replay from the pinned commit:

```text
{'real trace': 2, 'Gram': 2, 'Parseval': 2, 'top scaling': 6,
 'bottom scaling': 6, 'complement': 1, 'Taylor bilinear': 1,
 'mixed zero': 12, 'subset expansion': 24, 'equal sizes': 24,
 'powers': 24, 'rank via powers': 552, 'discarded rank': 11,
 'discarded trace norm': 11}
PASS 678
```

## Audit

The hypotheses are sufficient for the finite-dimensional argument: the
weighted Hilbert--Schmidt bound controls both scaled row additions, the
trace bound controls the Gram determinant, and

$$
\sum_v\lambda_v^{-p}+\sum_i\mu_i^{-p}\le C_0H
$$

controls the dimension and all subset products.  Exact zeros away from the
diagonal are allowed because no mixed determinant is divided by.  The
diagonal lower bound is used only through the trace norm of the sample
matrix.

The complementary-column factors are ordered correctly.  For a top minor
missing `S` and taking `T`, the top factor is

$$
2^{|S|}\prod_{v\in S}\lambda_v,
$$

and the complementary bottom factor uses `T`.  The Taylor pairing is also
in the correct crossed order: if the top coefficients are expanded in the
second sample variables with index `alpha`, and the bottom coefficients in
the first variables with index `gamma`, the paired vectors contain

$$
a_{S,T,\alpha}(X)(\mu t(X))^\gamma,
\qquad
b_{S,T,\gamma}(Y)(\mu t(Y))^\alpha,
$$

while the diagonal weight contains

$$
4^{-k}\prod_{v\in S}\lambda_v^{-1}
\prod_{v\in T}\lambda_v^{-1}\mu^{-\alpha-\gamma}.
$$

Their bilinear, non-conjugated pairing reproduces the determinant.  The
finite checker independently verifies the row scalings, complementary
sign, Parseval identity, and this Taylor index order.

For countably many variables, finite restrictions have consistent
coefficients.  The bound

$$
\sum_{\gamma\ \mathrm{powers}}|(\mu t(X))^\gamma|^2
=\prod_i(1-|\mu_i t_i(X)|^2)^{-1}
\le e^{2C_0H}
$$

gives absolute convergence by Cauchy--Schwarz.  The same monotone finite
restriction argument applies to the subset products because
`sum_i mu_i^{-p}` is finite.  Thus the countable limit is compatible with
the finite Taylor pairing.

For `P=1` on a separable space, increasing coordinate projections preserve
the weighted bounds.  Trace-norm convergence of the compressed additions
gives determinant convergence even at zeros; the finite estimate is
uniform in the projection and can therefore be passed to the limit before
the sample length is varied.

The sample-matrix step is valid: discarding weights below
`exp(-C_2 H)` has trace-norm error bounded by the product of the two
Hilbert--Schmidt bounds, while the retained rank is bounded by the
weighted subset sum.  The diagonal lower bound gives a nuclear-norm lower
bound after removing diagonal phases.  Min--max and Cauchy--Schwarz then
give the finite-sample squared lower bound; the repeated-label terms
vanish as the sample size tends to infinity.  The final conversion uses

$$
|F|^2\le e^{3CH/2}|F|^{1/2}
$$

after the pointwise determinant bound.

## Remaining scope

No finite algebraic, sign, scaling, rank, Taylor-order, countable-limit,
or zero-transfer defect was found.  The replay tests only finite special
cases and does not establish the analytic hypotheses themselves: bounded
holomorphic extension of `M`, measurable coordinate choices, uniform
trace/Hilbert--Schmidt budgets, or the trace-norm convergence required in
the infinite-dimensional limit.  The stated determinant estimate remains
conditional on those supplied hypotheses.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
