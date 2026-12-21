# Independent technical review: overlap cell pressure and exact-count limit

Issue #305, `overlap-adjoint-20261205`.

Input base: `cafb63c257cbaeed40dd4ef8a0c57cba8c44b615`.
Technical commit: `001b6a34788467641beb83eea7f021979f9c714b`.
Proof blob: `5ed803f1528d4e56f79cb1aa7f7661204e32537d`.
Checker blob: `543feb469accc41cae6b5dc8ced47a9d3cd089d4`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_row_pressure_dec21.py
```

Receipt: `PASS 31666 exact assertions`.

## Technical audit

The determinant step correctly keeps the quaternionic square. For the retained
real row space, the squared mass polynomial gives

```text
(E_m[w^A | U])^2 = det(1 + (w-1) B_m).
```

The normalization by (R=r/2) therefore turns the square-root determinant
into (r^{-1}\operatorname{Tr}\log). The contraction (\|2B_m-1\|\le1)
places the logarithm on the real continuation branch for real (\lambda), and
the noncommuting telescope with the minimizing isometry has the stated
trace-Cauchy--Schwarz cost.

At the matched integer degree, the strengthened probability budget is
propagated without changing the gauge marginal. The low-mode rank estimate,
continuous spectral cutoff, and intermediate quartet band give the required
mean and variance comparison at a nearby mass (m e^{t/2}). Exact
conditioning is then applied to all retained lines; (R/j\to0) in the stated
mesoscopic regime, so the sea and exact-degree conditional logarithms agree.
The argument keeps the two expectations at the same field and does not
interchange distinct gauge marginals.

The free alias limit has the correct cell weights. Root orthogonality makes
their sum one, including face reindexing and thermal half-shifts. The fine
multiplier converges at each fixed alias, and the sinc-square tails are
summable, so the free log series and thermal Riemann sums converge to
\(\Lambda_z(\lambda)\). Differentiating at zero removes the Clifford term and
gives

```text
4 z^2 / (4 z^2 + |q|^2)
```

times the four-dimensional sinc-square weight. The strict bounds (0<\Lambda'_z(0)<1)
follow from the weight identity and the nonzero momentum set.

The order of averaging is maintained: the conditional log convergence is a
gauge expectation statement, while the unconditional log is obtained only
under the extra single-grid condition. On the exceptional event the bounded
log estimate and the strengthened probability make the contribution
negligible. Exponential Markov at two fixed small opposite values of
\(\lambda\), followed by boundedness of (A/R), gives mean absolute
convergence of the normalized degree.

The checker validates the determinant and first-derivative identities,
noncommuting factors, quaternionic square, ordered telescope, alias subgroup
orthogonality, cell normalization, Clifford product, seam smoothing, trace and
exception-size factors, and the mesoscopic exponent inequalities. It does not
independently establish the compression/conditioning events, low-mode rank
bound, intermediate quartet band, gauge-law transfer, or physical terminal
vacancy statement.

## Verdict

No finite defect was found in determinant powers, quaternionic normalization,
scaling and averaging order, integer-degree tilt matching, alias weights, or
small-(q) normalization. The result remains conditional on its cited
compression, conditioning, spectral, and gauge-law inputs and explicitly does
not infer the physical-width complement-vacancy or massless ratio.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
