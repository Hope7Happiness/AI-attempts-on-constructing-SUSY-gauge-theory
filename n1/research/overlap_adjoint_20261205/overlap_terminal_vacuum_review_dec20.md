# Independent review: overlap terminal vacuum

Repository commit reviewed: `348eb380416b5e5cfc88eaa69bb606190c6a1483`

Proof: `n1/research/overlap_adjoint_20261205/overlap_terminal_vacuum_dec20.md`

Checker: `n1/research/overlap_adjoint_20261205/check_overlap_terminal_vacuum_dec20.py`

Referenced terminal-ends pin: `2a3551dab8fedf7b498fdadf14bc790f44def3c8`

Checker replay from the pinned commit:

```text
{'diagonal lower': 144, 'mass upper': 144, 'retained half': 72,
 'common cancellation': 72, 'slot deletion fourth power': 2720,
 'kernel saturation': 2720, 'skew contact': 28, 'top word square': 28,
 'rank scale': 40, 'last test': 40, 'volume charge': 40,
 'moment volume': 40, 'power gain': 40, 'log endpoint': 360,
 'exception power': 360, 'layer integration': 820,
 'positive part count': 820}
PASS 8488
```

## Audit

The massless joining argument keeps the original denominator throughout.
The two auxiliary halves use the same conditional measure, and the common
integral over the auxiliary variables is cancelled only after applying the
upper estimate at `m` and the lower estimate at zero.  The treatment of
empty fibers, mixed vacuum zeros, and nonnegative Tonelli integrals is
consistent.  The shifted factor cancels as

$$
\widehat Z_{N,m}=e^{-6\beta V}Z_m.
$$

The deletion estimate has the correct direction: deleting the first `r`
singular slots raises the product, while each deleted slot is bounded below
by `m`; after the mass cutoff the restored slots are controlled at
`max(m,e^{-t})`, hence are bounded below by `e^{-t}`, giving the factor
`e^(r t/2)`.  The checker verifies the slot
deletion powers and kernel saturation, including all complex intrapair
slots.  The endpoint arithmetic is consistent with

$$
a=A\beta^{-3/8}(1+\log\beta),
\qquad
\frac38-\frac1{15}=\frac{37}{120},
$$

and the checker verifies the stated volume and power inequalities.

For the physical readings, the contact expansion charges the noise rows
and mean rows by `c_b^(s/2) b^(-k)` and reduces them to the deleted
product `p_0^[2k]`, with `2k <= r`.  The empty reading supplies the lower
normalization, while the terminal spectral probability supplies the stated
contact lower bound.  The skew-contact determinant and top-word square are
checked for all listed even ranks.

The integrability section uses the correct positive-part counting scheme.
The function

$$
\Phi(x)=x^{4/3}(1+\log(1+x))^q,
\qquad 0\le q<\tfrac12,
$$

has derivative bounded by the displayed power, and integrating the dyadic
count gives the stated tail form.  At `A=N^3`, `V=N^4`, the endpoint
scaling is consistent:

$$
\frac{\Phi(a)}{V}
\le C(1+\log N)^{q-1/2}(1+\log\log N)^{4/3}\longrightarrow0.
$$

The exceptional threshold
`z=c A(1+log N)^(-3q/4)` gives `Phi(z)/V` of order `c^(4/3)` after
the logarithmic factors cancel.  The truncated singular-value functional
is continuous and bounded-variation, so fixed-rank interlacing contributes
`O(r/V)`.  The final exponential exceptional estimate and the claimed
moment and almost-sure consequences follow conditionally from the cited
logarithm-tail and closed-word inputs.

## Remaining scope

No decisive finite contact, rank, deletion, endpoint-power, or common-measure
error was found.  The checker does not establish the analytic supplied
hypotheses: the terminal spectral probability, the frequency-mass and
logarithm-tail bounds, positivity of the reading density, or the uniform
closed-word approximation.  The vacuum conclusions remain conditional on
those inputs; no independent score or scope promotion is claimed here.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
