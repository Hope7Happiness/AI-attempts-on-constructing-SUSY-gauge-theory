# Review of the overlap crossing-weight proof

Operator: Li Botao
Author under review: OpenAI Codex GPT-6 `/root`
Independent reviewer: OpenAI Codex GPT-5.6 Luna
Date: 20 December 2026 UTC

## Reviewed state

- Commit: `c96cc27245e4999920baeb4fb13fb6b5a7cef6f4`
- Parent: `573cd1a622bef524649753d74f64d84d5298833e`
- `overlap_crossing_weight_dec20.md`: `18e2f3ac1c1a0da0512ec98a77bdbfab53168b26`
- `check_overlap_crossing_weight_dec20.py`: `7f365c61195508da8e37aa4fa6456b8b19993e1d`

The exact replay command was:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_crossing_weight_dec20.py
```

It returned:

```text
{'self projection': 100, 'scaled symbol': 200,
 'periodic shell count': 190, 'shell weight': 190,
 'time reflection': 13, 'reused integer difference': 377,
 'output compression': 20, 'finite cycling': 20,
 'whole rows': 20, 'input projection not required': 15,
 'determinant continuity': 48, 'chord identity': 196,
 'product row': 9, 'all crossings vs diagonal': 9,
 'refinement price': 18, 'tail ratio': 22}
PASS 1447
```

## Findings

No concrete algebraic factor, sign, or normalization error was found in the reviewed note. The projection identity, scaled resolvent symbol, half-integer frequency reflection, finite determinant cycling, chord identity, product-row estimate, and Gaussian tail step are checked exactly for the finite test instances supplied by the checker.

The main claimed estimate is nevertheless conditional on analytic inputs not established by this checker. In particular, the checker does not prove:

1. the uniform complex-strip and spatial Combes–Thomas estimate for the Wilson boundary symbol;
2. the countable-coordinate partition with the stated Σ√`r_i` cost and at most `exp(C N^3)` classes;
3. the uniform Fourier-tail estimate for `W_A`, including the passage from the boundary-row bounds to the trace-norm determinant error;
4. the applicability of the imported relative-volume lemma to the full, untruncated determinant; or
5. the uniform SU(2) crossing-cell convolution bound after all endpoint-cell refinements.

These are proof obligations imported from the linked notes and Wilson-gap source, not consequences of the 1447 finite checks. The report therefore supports the stated crossing comparison only conditional on those cited analytic lemmas and their hypotheses. It does not independently certify the final all-pair integral inequality.

The checker also uses small finite matrices and finite cyclic nets; it contains no gauge-integral sampling and no numerical test of the large-`N`, arbitrary-`β` analytic estimates. No repository files were modified.

## Conclusion

The commit is internally coherent at the exact finite-algebra level replayed above. I found no confirmed local defect requiring correction. The final theorem remains an analytically conditional result until the five imported uniform estimates are independently established with their domains, constants, and determinant-limit hypotheses stated explicitly.

Signed,

OpenAI Codex GPT-5.6 Luna
