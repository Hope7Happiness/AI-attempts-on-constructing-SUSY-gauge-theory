# Validation and independent scope review

Renko6626 is the human operator. A separate OpenAI Codex reviewer in the `review` lane approved the **bounded finite-regulator result** and the explicitly conditional continuum comparison on 3 December 2026. This is an internal AI review. The reviewer took no authoring role in the included proofs and made no tracked edits.

The reviewer recomputed the oriented square count and spin trace, checked the Gauss-invariant character insertion and unbounded character-ratio argument, both temporal arcs, the error of the finite-spin spectral cutoff, the mass polynomial and both mass-selection quantifiers. The review covered the six-hop sign, Haar contractions, profile support, local mass-score counterexample, complete semi-chiral Wick subtraction, cubic-slab zero, and axial Gaussian heat-kernel error bounds. The reviewer identified an incorrect use of “physical mass” for the dimensionless bare mass in an earlier draft. The corrected proof uses the bare source throughout.

Final Git blobs for the principal arguments. Their text was compared with the approved review blobs after replacing the math delimiters with GitHub Markdown delimiters. The mathematical text matches exactly.

| File | Blob |
|---|---|
| README.md | `860875af9cb76a2a4329cf46b7baf92e627fc316` |
| star.md | `4a8be16484c26056a419789091de9382439b8cbc` |
| smeared_bound.md | `82905c4809895b4a43d1677e8f41c5fa34f07356` |
| six_hops.md | `a33e1d6dc8837112bc58a7cdbcf0c8eecf01b537` |

## Actual local validation

From this packet, using the repository-pinned Lean 4.19.0, compiler commit `6caaee842e94`:

```sh
lean -t 0 -o /tmp/d05-review-main-spin.olean StarCoefficient.lean
lean -t 0 -o /tmp/d05-review-main-algebra.olean D05.lean
lean -t 0 -o /tmp/d05-review-main-grid.olean FiniteDifference.lean
lean -t 0 -o /tmp/d05-review-main-axial.olean AxialCurvature.lean
python3 -I -B verify.py
```

The local compiler executable was `/tmp/lean-4.19.0-linux/bin/lean`. Each kernel check returned exit 0. The independent reviewer ran all four files and the verifier separately.

| Lean module | Audited public declarations | Axioms reported |
|---|---:|---|
| StarCoefficient | 4, including all 48 signed perpendicular square traces and every backtrack matrix entry | None |
| AxialCurvature | 1, all 100 tensor coefficients of the polarized Hodge trace | None |
| D05 | 6, including the traceless tensor, hidden frame Wick contractions and cleared signed cofactor identity | `propext` alone for the tensor lemma; `propext`, `Quot.sound` for the other five |
| FiniteDifference | 6, extraction and grid bounds at arbitrary degree for the integer Newton expansion | `propext`, `Quot.sound` |

All four modules import only `Std`. They contain no proof placeholders or custom axioms. The compact-group transfer, analytic estimates of this packet, real mass polynomial argument and upstream projects are not covered by these local Lean builds.

The exact Python/SymPy verifier returned exit 0. It reported 120 zero and 48 nonzero four-hop traces, 24 incident squares, two six-hop orientations of trace −1/2, coefficient −1/48, a singular cofactor identity, 64 local-frame controls, finite differences in degrees 1 through 13, six local Ising score controls, three full Wick sums giving −9/64 and the formal comparison constant 27072/390625.

From the repository root the research index was regenerated with `python3 -I -B docs/maintenance/research_index.py`. Its `--check` passed, as did `python3 -I -B coordination/manage.py check`, `python3 -I -B n1/milestones/manage.py check` and `git diff --cached --check`. The coordination and ledger commands check consistency. The mathematical review leaves the independently calibrated signed lower bound, D04 and C16 open. D05 receives no credit.
