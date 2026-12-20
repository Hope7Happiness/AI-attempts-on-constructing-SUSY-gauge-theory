# Independent review: overlap terminal relative determinant

Repository commit reviewed: `fb7bfa29768e9f4945a74abc3f9f39e34085e837`

Proof: `n1/research/overlap_adjoint_20261205/overlap_terminal_relative_dec20.md`

Checker: `n1/research/overlap_adjoint_20261205/check_overlap_terminal_relative_dec20.py`

Referenced terminal-ends proof: `2a3551dab8fedf7b498fdadf14bc790f44def3c8`

Checker replay from the pinned commit:

```text
{'unitaries': 13, 'Gram cancellation': 13, 'fourth power': 13,
 'factor order': 13, 'opposite order': 13, 'zero preserved': 13,
 'mixed rank': 13, 'real trace identity': 13, 'real trace sign': 13,
 'inverse derivative order': 13, 'initial derivative': 13,
 'log derivative': 3, 'reflection': 1, 'low trace square': 20,
 'high trace fourth': 20, 'cross shells': 20, 'tail cutoff': 20,
 'count fourth': 20, 'first order': 20, 'second order': 20,
 'Fourier rank weight': 20, 'coordinate rank weight': 1050,
 'cell square': 1050, 'weighted trace duality': 280}
PASS 2687
```

## Audit

The background algebra has the correct noncommuting order.  The checker
verifies unitarity, Gram cancellation, the fourth-power identity, the
factor order, inverse differentiation, the real-trace sign, and the
presence of exact mixed zeros.  The proof does not divide by a mixed
determinant, so such zeros are allowed.

The two-end bounds give the stated Hilbert--Schmidt difference and the
trace-norm interpolation at the cutoff `J = tau^(-6/5)`.  The dyadic
shell product in (4) is summable: below `tau^(-4)` it is bounded by
`C A tau^4 j^(1/8)`, and above that cutoff the weighted trace tail is
`C A tau^3`.  Thus the background cross products have trace norm
`C H`, with `H=A tau^3`, as claimed.

The angular transform is used consistently.  Symmetric absolute-frequency
projections commute with `E_+` and the Hilbert-transform kernel, and the
principal-value change of variables preserves the half-integer Fourier
decomposition.  Normality of `W` follows from `1-2 i W` being unitary;
the relation `W^dagger=W U^dagger` for that unitary `U` justifies the
trace-norm equality after right multiplication by a unitary.

The analytic class construction has the correct Taylor domain.  With

$$
\eta_i=c_0\tau^{9/4}(1+h_i)^{-6},
\qquad
\mu_i=2(1+h_i),
$$

the high-frequency exponential tail gives `|mu_i t_i| <= 1/2`, while the
low-frequency Parseval estimate gives

$$
\sum_i|\mu_i t_i|^2
\le C A\tau^{8-9/2}(1+J)^{14}
\le C H.
$$

The marked-coordinate count is controlled by the normalized threshold
`|mu_i t_i| > 1/4`; the cell count and binomial estimate therefore give
the stated class number.  The choices are measurable by the finite-shell
construction.

For the moving denominator, both `Z_s` and `Z_s+2 Delta_*` remain
invertible on the unit polydiscs because the perturbation row sums are
`O(tau^(9/4))`.  Differentiating the log determinant on the fixed finite
rank range and cycling gives the stated trace sign and the `C H` log
budget.  The first-factor trace estimate is valid for a complex second
list because the replacement of `R_*^dagger` by `M(t,u)` costs

$$
C A\tau^{9/10+9/4}\le C H.
$$

The squared-minor input is applied with

$$
\Lambda'=2(1+\tau^{3/2}\Lambda^{1/2}),
\qquad
p=8+\lceil 8\log_2(1/\tau)\rceil.
$$

Its inverse-weight sums scale as `C A 2^(-p) tau^(-4)` and
`C A 2^(-p)`, both bounded by `C H`.  Trace duality supplies the required
weighted Hilbert--Schmidt budget, and the diagonal determinant lower bound
is obtained without introducing a denominator at a mixed zero.

## Remaining scope

No decisive algebraic, sign, angular-transform, Taylor-domain, trace-sign,
or logarithmic-budget defect was found.  The finite replay does not itself
prove the supplied analytic hypotheses: uniform symbol decay, measurable
class construction in the full measure space, bounded holomorphic extension
of the moving inverse, and trace-norm convergence in the infinite Fourier
limit.  The determinant estimate remains conditional on those hypotheses.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
