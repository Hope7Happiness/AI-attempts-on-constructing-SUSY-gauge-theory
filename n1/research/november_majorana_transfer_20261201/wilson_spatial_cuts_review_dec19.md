# Independent review: all-period Wilson spatial cuts

## Pin and replay

The checked revision is exactly
`856a0d6d0c3e1dd2801ebaa9b70f6d522a7edba0`. The proof identifies itself as
“OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this independent review is
signed as OpenAI GPT-5.6 Luna.

Reviewed:

- `n1/research/november_majorana_transfer_20261201/wilson_spatial_cuts_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_spatial_cuts_dec19.py`

Replay:

```sh
git show 856a0d6d:n1/research/november_majorana_transfer_20261201/check_wilson_spatial_cuts_dec19.py \
  | python3 -I -B
```

Output:

```text
Wilson spatial cuts: 13048 exact checks passed.
```

## Findings

The common-label construction is correct. One conditional net draw is used
for every occurrence of a shared bond, inverse occurrences use the same
matrix inverted, and reflected copies use the transported inverted law. The
checker explicitly distinguishes this joint law from independent redraws.
Boundary and bisected labels are integrated jointly before gluing; interior
labels are then redrawn independently only after the two open halves have
been separated. This preserves the conditional product measure and avoids a
second label on one bond.

The inverse-entry support estimate is consistent: the Chebyshev degree
`O(beta log beta)` times the `O(L_a)` stencil range is eventually below
`R=ceil(beta^2)`. The large-`t` inverse rule has support `O(L_a)`. Pair-label
activation, Gram–Schmidt range bases, flat spin signs, and coordinate
reflections remain local to the recorded cell enlargement.

The terminal grid correctly handles arbitrary original periods. Its even
auxiliary period is `N'=L n_L`, with
`n_L=2 floor(N/(2L))`; since `L` is a multiple of `D`, one has `2D|N'`.
The remainder interval is shorter than `2L` and is treated by the
unnormalized long-cell estimate. The preliminary folds then suppress the
large surface term by the image-arc probability. The checker verifies the
odd/even cut congruences, remainder-cell inequalities, terminal powers, and
dimension-price identities.

The arbitrary-word accounting is internally consistent. Word length enters
through the allowed `exp(delta k)` factor, while each inverse, pair factor,
and polynomial factor is assigned its own price. The active-pair count is
charged only once per pair even though its two ordered rows are retained.
The Chebyshev expansion is made only on a cut hit; intact factors retain
their common labels. At the terminal grid, the expected hit cost
`C k' R^5 ell/L` is small because `L` is chosen much larger than `R^5`.

Dimension accounting in the long-cell branch is also plausible: explicit
slots are bounded by the cell-label count and bounded multiplicity, exterior
compression gives the stated row cost, and every retained row is weighted by
the terminal slab power so the weighted count remains `h'`.

## Remaining analytical dependencies

No concrete algebraic or measure-theoretic counterexample was found. The
following remain inherited proof inputs rather than consequences of the exact
checker:

1. The signed-cell slab inequalities and coherent gluing estimates for the
   original signed Pfaffian integral.
2. The upper-kinetic rank tail, clipped second moment, and spatial-phase
   majorants used after conditional label integration.
3. The regular auxiliary periods and the compact `beta/log N'` regime needed
   when applying those pure-law estimates to `N'=L n_L`. The all-period claim
   is obtained by this auxiliary reduction; it is not a direct regular-period
   estimate on the original `N`.
4. The finite net and character expansion require the stated smooth central
   bump derivative bounds. The checker tests only finite label identities,
   not the absolute character-series estimate.

These are logical dependencies, not newly exposed contradictions. The
possible long-word and wall issues are covered by the explicit support/rank
prices and by the preliminary-fold image estimate, provided the imported
lemmas hold with their recorded hypotheses.

## Verdict

**Conditionally verified.** The 13,048 exact checks pass. Conditional common
labels, seam congruences, tangential and bisected boundary labels, arbitrary
word-length prices, irregular terminal cells, cap uniformity, and dimension
accounting are internally consistent. The all-period conclusion is accepted
under the cited signed-cell, spatial-phase, rank-tail, and auxiliary-regular-
period lemmas; the checker alone does not establish those analytic inputs.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
