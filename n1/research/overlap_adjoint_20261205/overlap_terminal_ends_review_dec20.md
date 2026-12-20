# Independent review: overlap terminal ends

Repository commit reviewed: `2a3551dab8fedf7b498fdadf14bc790f44def3c8`
Proof: `n1/research/overlap_adjoint_20261205/overlap_terminal_ends_dec20.md`
Checker: `n1/research/overlap_adjoint_20261205/check_overlap_terminal_ends_dec20.py`
Referenced terminal-band proof: `f4c187c5f0b53e98f926975ac0f354e361addddb`
Referenced trim proof: `54eb24a634723895a4a538b2627bd74d5a8ca714`
Referenced comparison-of-ends proof: `3ff6aa56d6e824f312dd16bdb90b0873c8112d1c`
Referenced transmission proof: `868e87a272d10c74b983fae3e643a8ef00b401b0`

Checker replay from the pinned commit:

```text
{'join order': 13, 'noncommutation': 13, 'no middle': 13,
 'weighted outer row': 13, 'wrong weight side': 13,
 'minimum half': 63, 'energy and rank': 63, 'rank cutoff': 63,
 'distance loss': 63, 'inverse loss': 63, 'regular squared': 63,
 'dyadic heights': 63, 'end costs': 63, 'depth tail': 3486,
 'depth increment': 126, 'weighted shell fourth power': 1260,
 'squared interlacing': 12, 'trace to square': 12}
PASS 5465
```

## Audit

The doubled operator ordering is consistent: the checker verifies the
noncommuting join identity and rejects the reversed order.  The stated
identity `Im b = T T^dagger`, the local Wilson count, and the polynomial

$$
p_u(x)=\left[\frac{\sin(n\arcsin(x/4))}{n x/4}\right]^4
$$

have the claimed degree and dyadic decay.  The localization error is
exponentially small when `l = min(d, ceil(C_0/u))`, since `n <= 1/u`
and `C_0` can absorb the polynomial coefficient growth.  The rank count
at `u = tau^2`, with `d = ceil(tau^-5)`, is

$$
A d\tau^8=A\tau^3
$$

up to the ceiling constant.  The residual identity is exact:

$$
x^{-1}-\left(\frac{x}{x^2+\tau^2}+
\frac{\tau^2x}{(x^2+\tau^2)^2}\right)
=\frac{\tau^4}{x(x^2+\tau^2)^2}.
$$

The dyadic residual sums give `A tau^3` and `tau^3 L_I`; with
`beta=tau^-8`, the end-comparison estimate gives

$$
\frac{A}{\beta\tau^5}=A\tau^3.
$$

The depth conjugations use the correct orientation: the weight is one at
the outer input row, the stencil difference is placed between weighted
resolvents, and the `p=1,2` resolvent costs yield the displayed
`tau^-1` factor.  The symbol comparison uses the bounded real-axis
resolvent and the same transported outer frames.  Rank interlacing and
the trace-norm-to-squared-Hilbert--Schmidt conversion are applied with
the stated operator norm bounds.

## Recheck of the earlier qualifications

1. The earlier Fourier-cutoff qualification is resolved.  The revised
   proof states the surviving-subspace min--max decomposition
   `b_I^{-1}=B_I+D_I`, with
   `||B_I|| <= exp(C_4 l(1+log l))` and rank `D_I <= C A/l`, writes the
   projected output decomposition explicitly, and derives the deterministic
   tail inequality before taking expectations.  Choosing
   `c_4 C_2 >= C_4+2 epsilon+1` gives the claimed
   `J_l = ceil(C_2 l(1+log l))`.

2. The earlier retained-set qualification is resolved: (4) now explicitly
   includes `S_X <= L_0 N(1+log N)`, which is the condition used in both the
   high-frequency estimate and the mass-zero inverse comparison.

The finite replay does not test either analytic qualification, nor does it
establish the cited thermal, Wilson, Fourier, or zero-mass hypotheses.
I found no decisive finite algebraic, conjugation, rank, exponent, or
zero-transfer error in the revised proof.  The claimed non-default scope
closures remain conditional on the cited thermal, Wilson, Fourier,
transmission, and mass-zero hypotheses; the two earlier presentation gaps
are resolved in this revision.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
