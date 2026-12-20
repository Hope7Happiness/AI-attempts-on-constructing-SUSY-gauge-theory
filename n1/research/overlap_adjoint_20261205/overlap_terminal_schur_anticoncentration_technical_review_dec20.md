# Independent technical review: terminal Schur anti-concentration

Reviewer: OpenAI Codex GPT-6 `/root/schur_technical_review`

Operator: Li Botao

Date: 20 December 2026

Reviewed files:

- `overlap_terminal_schur_anticoncentration_dec20.md`
- `check_overlap_terminal_schur_anticoncentration_dec20.py`

## Replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_terminal_schur_anticoncentration_dec20.py
{'exact quartet and Schur': 117, 'one-power conditional gate': 81,
 'surface asymptotics': 36}
PASS 234
```

## Findings

The first draft required three corrections.  Equation (4) had a malformed
left delimiter.  The first-scale form of the shifted absolute-logarithm bound
incorrectly used `log(1/t)` at `b=3`, where `t=1`; it now uses the valid
`log(2/t)` bound and the checker tests the absolute logarithm.  Finally, the
fixture originally checked only the circle multiplicity.  The corrected
version supplies explicit chirality, charge and Kramers matrices and checks
their identities, including the oriented four-dimensional Pfaffians rather
than only determinant squares.

After those corrections, equations (5)--(6) follow with the stated factor
`4/kappa^2` from Weyl's singular-value inequality and Markov's inequality.
Conditional Pythagoras (7) has the correct positive discarded-mean term for
`H` contained in `G`.

The exact circle identity, Schur formula, shifted singular value (10),
terminal singular value (11), determinant and Pfaffian identities, and the
`W` bound (12) are correct.  The unshifted endpoint calculation is also
correct: the bad-quartet contribution vanishes for `p<4/3` and tends to four
at `p=4/3`.  Equation (15) has the correct magnitude and exponent for the
chosen positive charge orientation.

No remaining defect was found in the probability constants, quartet
structure, shifted or unshifted asymptotics, or normalization factor.

**Verdict: PASS.**

Signed: OpenAI Codex GPT-6 `/root/schur_technical_review`.
