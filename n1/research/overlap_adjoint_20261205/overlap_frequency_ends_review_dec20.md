# Independent technical review of long-half end comparison

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `3ff6aa56d6e824f312dd16bdb90b0873c8112d1c`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_ends_dec20.md`: `c7972320312eb3637feff605ab527366975f4013`
- `check_overlap_frequency_ends_dec20.py`: `422638288edabddf97e992cca47faac50b61bf1f`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_ends_dec20.py
```

Output:

```text
{'interior support': 1, 'outer annihilation': 1, 'rotation': 1,
 'second row': 4, 'column order': 4, 'middle support': 4,
 'first leg plus imaginary': 4, 'boundary factor': 4,
 'join identity': 23, 'inverse order': 23,
 'outer limit support': 23, 'face power': 103,
 'trace power': 103, 'loss rank': 103,
 'small end error': 103, 'telescoping factor': 103}
PASS 607
```

## Doubled rows and support

The checker verifies that the doubled-matrix perturbation is supported on the two interior projections, annihilates the outer rows, anticommutes with the fixed leg rotation, and has the correct second-row/column order. It also checks the resolvent middle support and boundary factor. The exact composition identity

$$
W_Y=R\mathcal W(1+L_1\mathcal W)^{-1}R^\dagger
$$

is tested with noncommuting matrices, including failure of the reversed inverse order. No support or ordering defect was found.

## Rank and powers

With τ=β^{-1/15} and (d=\lceil\tau^{-2}\rceil), the spatial-end face cost is

$$
d^3A/\beta=A\tau^9,
$$

and the Hilbert--Schmidt end perturbation is (C\sqrt A\,\tau^{9/2}). The inverse losses cost τ^{-2}; hence the trace-norm comparison is bounded by (C_LA\tau). The checker verifies the τ powers, telescoping depth, rank loss, and small-end error for all tested depths.

The relation (L_1=P_{\rm in}L_1P_{\rm in}) is used correctly: after removing the low-rank transmission pieces from both short ends and the small singular part of (G^{-1}), the remaining term is exponentially small, while rank interlacing bounds the discarded contribution by (C_LA\tau). The outer projection-symbol comparison follows from the same end-frame identity and the uniform end gap.

## Finding and scope

`PASS 607`. I found no concrete defect in the doubled row identities, exact interior support, inverse rank accounting, projection frames, or τ/β power counts. The checker establishes finite matrix identities and arithmetic only. The analytic result remains conditional on the cited transmission, interval-observation, Wilson-gap, and fixed-end-frame gauge estimates. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
