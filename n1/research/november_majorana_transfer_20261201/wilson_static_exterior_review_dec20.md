# Independent technical review of Wilson exterior-pattern uniformity

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `f0e5c9615f37acf75c7736c98fc6ab792aa9d4a4`
Proof blob: `2f215acbdc8bceec02c56d05c615170a4d29a6ff`
Checker blob: `f98aee6d3fc782ec24db672a2d6b380f5dfafcbd`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_exterior_dec20.py
```

Output:

```text
{'exterior': 11664, 'parity change': 11664,
 'dimension': 11664, 'preimage': 11664,
 'move adjoint': 63, 'zero cross mean': 6,
 'spin one': 1, 'unequal links leave trial': 1,
 'variational': 1, 'wrap': 44640, 'all orders': 77,
 'summed': 77, 'trace distance': 77}
PASS 91599
```

## Remote exterior and simultaneous selection

The checker verifies that relabeling preserves every exterior label, parity pattern, multiplicity dimension, and unique preimage for variable spectator lists. The proof retains all exterior charges and imposes no cutoff-independent bound on their number. Its simultaneous selection is obtained by enumerating finite local tables and using a diagonal sequence whose retained table set grows slowly; remote labels are left unchanged and omitted from each test until the local ball embeds and separates from them.

This is uniform in the exterior only conditional on the inherited fixed-set cap, exclusion, and bounded-ratio selection estimates applying to the entire parity pattern with (D=0). The finite checker establishes the combinatorial preservation but not that uniform thermal selection estimate.

## Nearby adjoint and nonorthogonal local changes

The proof handles the input case with either an empty local list or a nearby adjoint. It replaces the nearby adjoint together with the prescribed set (F) by an adjoint at a separated site and a least spin-one copy containing the singlet on (F). The checker verifies the parity change for this move and the singlet/triplet variational test with unequal link weights. The zero cross expectation on the singlet is exact, so the cross energy vanishes in the selected spin-one trial.

Dependent and nonorthogonal local readings are retained through the inherited centered-minor/contact convention; no individual Pfaffian inverse is required.

## Many separated deletions and center Fourier scope

The six-neighbor estimate supplies a uniform factor for each separated group. The checker verifies cyclic separation on the torus and the all-order selection sums. The telescoping product over groups requires only that the separation radius and (N_0) be chosen first, after which all remaining groups are included in the exterior. No independence of groups is used.

For the center-Fourier statement, (Z_A(g)) transforms by the parity character under independent site-center flips, and (|Z_A(g)|\le P(A)). The resulting sum over nonempty selections is bounded by

$$
(1+e^{-N/(300\beta)})^{m_*}-1
\le e^{-N/(301\beta)}
$$

for (m_*\le N^3) and (eta/\log N) in a compact positive interval, since (\log N=o(N/\beta)). The trace-distance estimate for retaining the empty selection is then a standard positive-block comparison, conditional on the stated isotypic/Schatten-Hölder inputs.

## Finding

`PASS 91599`. The checker passes. Remote parity patterns, simultaneous local-table selection, nearby-adjoint insertion, multiplicity and preimage preservation, many separated deletions, torus separation, and center-Fourier bounds are internally consistent. Uniformity over unbounded exterior lists remains conditional on the inherited full-pattern exclusion, cap, bounded-ratio, and diagonal-selection estimates. No concrete algebraic defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
