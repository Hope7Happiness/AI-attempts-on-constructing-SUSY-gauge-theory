# Independent technical review: Wilson holonomy arbitrary-position groups

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `2723903ba33b75e43ae681bba77096e6dc7b3405`.
Technical commit: `a3f25b5f0c1a7726e767a4abcf0cd28310d850e3`.
Proof blob: `f0ce18801f2088bab29d5c3152cae70d857c6323`.
Checker blob: `47b36f14351d71327a02d6aaf4813bba60f6c46c`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_groups_dec20.py
```

Receipt: `PASS 330003 exact assertions`.

## Technical audit

The induction fixes the number of occupied sites and takes the supremum over all fixed positive labels and all allowed sequences at that same site count. The separated-site bound is correctly reduced to the one-site result and the strict loss factor from the pair comparison. No comparison between different values of (n) is used except the induction hypothesis for shorter output lists.

For an arbitrary projected site list, the open semicircle has opposite counts whose sum is the total count. Perturbing entry and exit times makes all jumps simple. Choosing the jump into the balanced count, rounding the cut to the nearest half-integer, and moving only sites on the wrong side or on a plane gives an integer cut with bounded displacement. The distinguished odd-count entry belongs to the larger side. Ties and antipodal positions are handled before restoring the integer lattice; the opposite plane remains exactly half a period away.

For an even list, both sides have (p) sites and at least one side contains a bounded mirror pair. An output with (n) sites can occur only when no bounded pair is fused, which is precisely the already-symmetric case. For an odd list, the smaller side has at most (n-1) outputs, while the larger side has at most (n); equality requires exactly one nonzero bounded pair and all remaining pairs to diverge. These are exactly the two induction cases. The total output label sum is at most twice the input label sum, so the common strict loss is (1-1/288). The epsilon correction is taken after the cutoff limit and then sent to zero.

The symmetric-list slide keeps the two planes opposite, preserves the side assignment, and brings at least one site to bounded distance from a plane. The even case gives `2D <= a|l|`; the odd case with one extra spin gives `2D <= 2 a K + max_j [a j + 2 G_d (2 C_k - C_j)] <= (2 - 1/144) a |l|`. The bounded pair uses the parity-compatible distance supplied by the pair comparison, so the same strict loss applies in both parity cases.

The final group reduction applies the pair formula to each fixed group and then the separated-site upper bound. The `2 G_0 C_k` terms cancel exactly, leaving the negative least Coulomb energy of each group. The equality claim is restricted to subsequences where each group has a singlet at its least energy; it does not assert a nonsinglet lower bound or remove a normalization change.

The checker exhaustively exercises small balanced cuts, random and tied positions, mirrored half-step configurations, the even/odd count inequalities, and the strict induction arithmetic. It does not independently prove the continuum semicircle limit, static trace comparison, Green-function decay, bounded-move invariance, or the reflection inequality imported from the pair proof.

## Verdict

No finite defect was found in the balanced semicircle geometry, tie handling, opposite fixed slice, mirror fusion, parity split, induction count, or all-spin supremum at fixed (n). The arbitrary-position Coulomb upper bound is conditional on the cited pair/reflection/static inputs and retains the stated scope restrictions.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
