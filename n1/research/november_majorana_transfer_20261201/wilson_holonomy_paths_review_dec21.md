# Independent technical review: Wilson transport paths

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `2723903ba33b75e43ae681bba77096e6dc7b3405`.
Technical commit: `92279d9f356b0f74e4c3d5662d16669b942cae02`.
Proof blob: `bb582516ba10c90b42c5e15c4318db4e70070ff0`.
Checker blob: `4b5e74be3ab54147458803bf103dea527374d15b`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_paths_dec21.py
```

Receipt: `PASS 186717 exact assertions`.

## Technical audit

The unsplit temporal-slot argument assigns one representation to each
occupied temporal bond after shared paths have been resolved. Incoming and
outgoing slots at a turn are connected by the intervening spatial matrix;
starting, ending, and wholly-in-slice paths use the corresponding column,
row, or matrix entry. These maps are contractions because the link products
are unitary, independently of the number of turns. Permuting slot order at
the two cuts preserves the complete tensor contraction. Taking all time
indices cyclically preserves the same argument across a seam. Adjoint,
transpose with exchanged bases, and conjugation preserve the stated norms.

The cyclic Hölder product therefore gives one static trace factor for each
transition. Empty cuts contribute (Z_1^{1/N}); occupied cuts use the
adjacent-half bound and contribute (Z_2^{1/N}e^{-4ch|l(t)|}). Summing the
labels on temporal bonds gives exactly
`Lambda_0 = sum_t |l(t)|`, while the ratio (D=\log(Z_2/Z_1)) occurs only
as (Dq/N). Odd total labels vanish by the constant central rotation. The
source assumption in this step allows slice-dependent coefficients and one
bounded scalar per slice, including the retained time-order sign and
coincident contacts.

For a spatial piece, the selection inequality

```text
Lambda <= 14 Lambda_0 + 42 Lambda'
```

correctly accounts for temporal pieces and for the three spatial directions
after retaining the direction of greatest weighted length on each slice.
The coherent resolution inserts the factor (k_j+1) and the signed generator
produces (e^{-\kappa h k_j L'_j}). Prefix substitutions are performed on
disjoint selected bonds, so joint Haar measure is preserved at real argument;
the continuation is then conditional on the cited holomorphic half-kernel
bound. The quadratic cost is (C_J\kappa^2h\Lambda'), including both
continued halves.

The geometric mean of the temporal and spatial estimates gives

```text
c h Lambda_0 + (kappa/4) h Lambda'
```

after absorbing (Lambda_0/(2N)) for sufficiently large (N). With
(c_1=\min(c/14,\kappa/168)), this is at least (c_1h\Lambda). The
condition (D\le c_1Nh/2) absorbs the (D\min(1,(q+s)/N)) term because
(q+s\le\Lambda). The product (prod_j(1+k_j)) is retained and is not
silently absorbed into the exponential.

For coordinate-monotone paths, transfer may be rotated to an axis attaining
the largest weighted bond count. Reversal handles the orientation. The
rotated time direction has antiperiodic spatial spin, and parity has norm one;
the static cut estimate therefore uses (Z_2). Since
(4\Lambda_\mu\ge\Lambda), the axis estimate gives the stated
(e^{-ch\Lambda}) bound. This unconditional result is correctly stated in
(Z_2) units; conversion to physical (Z_1) still incurs the full ratio.

The checker validates ordered unsplit slots at turns, partial-isometry norms,
cyclic traces, coherent weights, cyclic occupancy and inactive-cut identities,
the long-piece inequality, the geometric-mean exponent, and the four-axis
maximum. It does not independently establish the static projection,
holomorphic convergence, Haar continuation, adjacent-half estimate, or
axis-rotation source theorem imported by the proof.

## Verdict

No finite defect was found in the unsplit slot contraction, seam crossing,
turn handling, coherent shift sign, exponent bookkeeping, axis exchange, or
source-scope distinctions. The bounds are technically consistent with their
stated path, disjoint-bond, continuation, and inherited analytic assumptions.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
