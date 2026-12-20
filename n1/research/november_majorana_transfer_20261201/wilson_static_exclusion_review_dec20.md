# Independent technical review of static exclusion

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `eadb55ab0e92ecc9ab1ec85e25e69b92586f5373`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_exclusion_dec20.md`: `f46d0a4781df3e9299c34aa4e802dce7e807160d`
- `check_wilson_static_exclusion_dec20.py`: `65e0d7176ff0733bc2e408812402e835ad73458a`

Exact replay:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_exclusion_dec20.py
```

Output:

```text
{'retention': 2534, 'event support': 2534, 'odd labels': 94,
 'unchanged parity': 2048, 'log lower surrogate': 225,
 'total label': 17901, 'dimension ratio': 17901,
 'potential drop': 17901, 'preimage bound': 2,
 'cap dimension': 5088, 'cap preimages': 2,
 'rearranged weight': 360, 'probability': 360,
 'two blocks': 360, 'capped margin': 60, 'large margin': 60}
PASS 67430
```

## Finite checks

The checker verifies the neighborhood definition, parity preservation, high-spin output bounds, dimension and potential ratios, preimage counts, and the capped/high-spin exponential margins. No finite combinatorial failure was found.

## Trace-norm exponent disposition

There is no exponent defect in the updated proof. On the discarded set, (b(l)\ge1) and \(\Phi_p(l)\ge0\), so the left side of (1) contains an extra factor (e^{cN/\beta}) relative to the unweighted discarded mass. Since (1) itself is bounded by (e^{-cN/\beta}) times the retained mass, the unweighted discarded-to-retained ratio is at most (e^{-2cN/\beta}). Two orthogonal positive blocks therefore give the stated trace-norm bound (2e^{-2cN/\beta}).

## Analytic audit

The local improvement (2) is obtained by a compactness/contradiction invocation of the preceding flow and separation results. A uniform positive (gamma) requires the finite capped local patterns and the compact mass/coupling range to give a uniform strict gain; the proof sketches this subsequence argument but does not display the gain-to-trace-ratio estimate. It also requires the representation-changing output to preserve the prescribed parity restrictions.

The high-spin comparison is conditional on the cited single-bond sector inequality, finiteness under the temporary total cap, and monotone removal of that cap. The preimage and potential bookkeeping is consistent: the output potential is nonnegative, and the factor (e^{cV N/\beta}) accounts for changed counted status.

For the holonomy statement, the character bound requires using the (a_l=d_l) version of (1), including in a prescribed parity component; the proof's earlier “either (a_l=d_l) or (a_l=1)” statement supplies that option. The neutral partition cannot replace the retained identity trace, as the report correctly states.

## Finding

The checker passes (`PASS 67430`). No local combinatorial defect was found. The exclusion argument is conditionally supported by the cited local-improvement, sector, and trace-class estimates; the updated trace-norm exponent is justified by the (b(l)\ge1) factor. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
