# Independent technical review: Wilson Gauss-law window

Issue: #270

Repository commit: `a1a57c17f398947e0f678f2ee6e55f1e2437c997`

Proof: `n1/research/november_majorana_transfer_20261201/wilson_gauss_window_dec20.md`

Checker replay command:

```text
git show a1a57c17f398947e0f678f2ee6e55f1e2437c997:n1/research/november_majorana_transfer_20261201/check_wilson_gauss_window_dec20.py | python3 -I -B
```

Replay output:

```text
{'noncommuting datum': 1, 'first moment': 16,
 'return comparison': 16, 'derivative': 16,
 'derivative monotone': 16, 'projected trace': 112,
 'output tail': 112, 'input normalization': 112,
 'cut order': 112, 'single norm loss': 112,
 'return': 1, 'moment 4': 1, 'tilt derivative': 1,
 'third power': 1, 'tail': 1, 'low derivative': 2,
 'low variation': 100, 'low shift': 100, 'gap retained': 1201,
 'weak moment': 31, 'three offsets': 2545, 'center shift': 2545,
 'rectangular commutator': 42, 'odd difference': 7}
PASS 7203
```

## Audit

The changed convolution is applied on the commuting electric-label
resolution, while the noncommuting magnetic operator remains in the trace.
The return comparison retains the original denominator and uses the same
power `N` at both cuts.  The checker tests a noncommuting `B,Q` pair, the
first-moment identity, the Holder return inequality, derivative order,
monotonicity, projected traces, tail suppression, input normalization, and
the cut order.

With `rho_e=h(1+l_e)` and `u_e=min(rho_e,A)h^(-7/30)`, the exponents are
consistent:

$$
1-2\frac{7}{30}=\frac{8}{15},
\qquad
1+2\frac{7}{30}=\frac{22}{15},
\qquad
1-4\frac{7}{30}=\frac{1}{15}.
$$

Thus the original-to-damped return costs `h^(8/15) L^1200`, and the
second and fourth damped moments have the stated powers.  Convexity of the
log Schatten trace gives the derivative bound at `t=1` with the correct
sign.  The output tail in (3) keeps the `N-1` return factors and the
selected-label damping; no lower bound on the new output norm is inserted.

The centering changes in (4) use the correct noncommuting order.  The low
band has differences `O(D h^(2/9))` and `O(D h^(2/3))`; the quadratic term
cancels in `W(f)-V(f)`, leaving the displayed first-derivative term.  The
high-label block estimate grows only as

$$
\|f\|_\infty[C(1+h(a+D+2))]^{CD},
$$

and the damped return supplies enough power because
`D <= h^(-1/240)` under `h <= L^(-24000)`.  The intermediate band receives
`Q >= h^(-2/45)`, while the upper band is controlled by the original
half-step tail.  The same argument is stated for adjoints and output
sectors, preserving the support domain.

The force estimates in (7) use the modified eigenvectors and the modified
Haar density.  The integration-by-parts step uses `[p_i,K_1]=0`, and the
relative Fock error is paid by the first two lines of (4).  The rectangular
spectral-bin argument correctly bounds label changes and the checker tests
the three-offset bins and the rectangular commutator powers.

## Scope and qualifications

No decisive finite trace-order, sign, spectral-bin, exponent, support,
tail-normalization, or Haar-variation defect was found.  The return
comparison, full Haar integration by parts, Bessel-tail estimates, and
trace-class extensions remain analytic dependencies; the finite checker
does not establish their uniform all-volume form.  The result is
conditionally accepted at its stated finite-cutoff/window scope.  It does
not by itself establish a continuum C14/C18 closure or any ledger grade
change.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
