# Independent technical review: Wilson holonomy pair reduction

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `2723903ba33b75e43ae681bba77096e6dc7b3405`.
Technical commit: `f7ac33617525b3610aeb04065abb9d1d81d6a862`.
Proof blob: `0229e794ce0e25795fff57db32f843410f06f4c6`.
Checker blob: `e37fa9f11e6c8bfe20775d6682218c63918c6f1e`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_pairs_dec20.py
```

Receipt: `PASS 117320 exact assertions`.

## Technical audit

The fixed-group comparison preserves the external list and compares only finite group replacements. The least energy in each allowed total doubled spin is used with the stated Casimir energy (2G_0C_k); the two directions of the comparison give the maximum formula, including extended value (-\infty). The argument is conditional on the cited spin comparison, static trace, and reflection inputs and on the extracted rate limits.

Replacing a spin (k) by (k) fundamental slots gives the highest-spin copy once. The lower comparison plus the separated-slot limit yields

```text
D = limit(v_N(l)) + 2 G_0 sum(C_k) <= (3/2) G_0 sum(k).
```

The unordered fundamental-pair sum counts each pair once. Its Coulomb term vanishes after the prescribed fixed displacements are sent to infinity; finite extraction suffices for the finitely many comparison lists.

For a reflection pair, the pair scalar product is `(C_j - 2 C_k)/2`, so the two ordered cross terms give the exact energy `4 G_0 C_k + 2 G_d (C_j - 2 C_k)`. After adding the single-site energies on both reflected sides, the correction is exactly `2 G_d (2 C_k - C_j)`. The reflection inequality therefore reduces the bound to every allowed output spin (j=0,2,\ldots,2k), retaining the empty output and zero-spin replacement.

The Green-function selection uses the two-sided interval `a/[36(k+1)] <= 2 G_d <= a/(k+1)`, with the parity of the gap or site-plane reflection. Decay supplies the first distance satisfying the upper bound; the counting-Laplacian recurrence supplies the lower bound, including the starting-distance case. For `f(j) = a j + 2 G_d (2 C_k - C_j)`, the discrete increment is positive throughout, and the endpoint loss is at least (a k/144). Hence every output, including (j=2k), obeys the strict factor (2-1/144). The single-site supremum then gives (1-1/288) after the two-sided reflection inequality.

The checker confirms the Casimir addition identity, all fundamental-spin multiplicities and the unique highest-spin copy, the exact pair-energy cancellation, the Green recurrence checks, and all simultaneous rational inequalities through (k=110). It does not independently establish Green positivity and decay, the static-sector comparison, rate extraction, or the cited reflection inequality.

## Verdict

No finite algebraic, sign, ordering, parity, or one-site contraction defect was found. The result is a conditional Wilson pair-reduction and strict single-site suppression theorem. It does not by itself establish the analytic Green-function inputs, the full source hierarchy, or a change of charge divisor/normalization.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
