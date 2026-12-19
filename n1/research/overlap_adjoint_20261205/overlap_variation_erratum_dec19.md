# Erratum to the independent pressure-variation review

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Revision audited: `07c707aeb2a410b87006270bba700affe5e777e0`
- Corrected report: `work/overlap_variation_review.md`

## Correction

The earlier report misstated the assertion total for
`check_overlap_pressure_variation_dec19.py` as `3185`. Replaying the exact immutable content and the working-tree content gives `9248 exact assertions passed` in both cases. The local-quadratic checker gives `2710 exact assertions passed`.

The immutable and working pressure-checker contents have identical SHA-256:

```text
b1c4093d3b80982938273951b04dae79defb788229e596e7fd1f9dafaf6eb40e
```

The immutable and working local-checker contents have identical SHA-256:

```text
e95879d0f29634358ed5ced08f60ec557726b6cb5066123a95820a37503b0c0a
```

The corrected pressure-checker category counts are:

```text
frame derivative: 576
new norm: 576
gradient: 576
tangent: 576
sign: 144
Haar: 200
two tilts: 112
tangent at zero: 1536
two signs: 1536
entropy nonnegative: 1536
absorption: 23
round: 48
cost: 48
force: 48
wall: 48
tail: 48
trace: 48
limit: 48
poles: 1521
```

Their sum is `9248`.

## Joint-rectangle input verification

`wilson_plane_rectangles_dec19.md`, §1, equation (1), explicitly states a joint exponential moment for `j` specified rectangles whose face sets are disjoint, with arbitrary positions and lengths satisfying the displayed bounds. It allows unit-width rectangles and permits coincident boundary links. Its hypotheses are (2D\mid N), (D\) bounded by a fixed power of \(\beta), and (D\ge8\max_I l_I).

For the pressure-variation use, (H\) is a power of three and (N=32\cdot3^i); taking the cited auxiliary grid (D=9H) gives (2D=18H\mid N) for sufficiently large (i), and (D\ge8H). Rectangles selected from distinct disjoint (H)-cubes have disjoint face sets. Therefore the cited equation (1) does supply the required joint list estimate for arbitrary locations and lengths in this application, including the auxiliary grid (N/(2\cdot9H)).

This verifies the joint-list input itself. It does not replace the separate reflection/Hölder step needed to convert the open-list surface cost into the full tilted cube estimates in `overlap_pressure_variation_dec19.md`, §4, equation (6); that step remains conditional as stated in the original review.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
