# Independent review: `overlap_interval_rank_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `dbebe1968f156e883dce92cddef94c9e5128447e` at `n1/research/overlap_adjoint_20261205/overlap_interval_rank_dec20.md`. No repository file was edited and no grade claim is made.

## Checker replay

The pinned checker passes:

```text
5196 exact checks
```

It covers bounded inversion, compression, correction and edge ranks, tail ranks, singular tests, opposite signed adjoints, cyclic nesting, exact omissions, distinct lengths, uniform centers, and the two-stage averaging budget.

## Rank argument

The compressed identity `(1+W L)G=W+E` is correctly obtained by expanding `b_Y b_Y^(-1)=1`; the omitted exterior term has rank at most `q`. The split of the normal contraction `W` into `W_0` and `W_1` is legitimate because `W-W^dagger=-2i W^dagger W` implies normality. The threshold makes `||(1+W_0L)^(-1)||<=2`, while `W_1LG` has rank bounded by the number of large singular directions, controlled by `sum_I u_I`. Inserting the slab inclusion on both sides costs at most `2q`; the remaining term is `R G R^dagger` and is below `N^(-40)` after `d=C_5T` separation. No inverse of potentially singular `1+WL` is used.

The orientation/time-reversal assertion is consistent: moving the seam by site signs and applying time reversal plus `Gamma gamma_4` changes the Wilson sign and chirality as stated, while exchange of reflected legs sends `K_Y` to `-K_Y` and preserves `F_Y`. Hence `b_{Y^theta}` is identified with `-b_Y^dagger`, preserving the singular list of `W_Y`.

## Two-stage averaging

For each offset and internal cut position `m`, the two retained intervals have lengths in `[l/3-d,2l/3-d]` and omit exactly `2d` slices. Summing over offsets and slab starts counts each physical center once; successive `m` values give distinct lengths. The product of the two averaging denominators is `O(l^2)`, and budget (5) yields `sum_Y k_Y <= C[(VT+log(1/p^[r]))/l+rT]`. The offset may depend on the field because the argument averages a pointwise inequality before selecting one of the finitely many offsets.

The trace-norm conversion is correct: singular values below `N^(-40)` contribute at most `12V N^(-40)` in total, while the remaining count is `sum k_Y`. The product comparison retains the rank restriction and does not claim that the chosen partition factors under the gauge law.

## Scope

The proof is pointwise conditional on interval budget, observation, slab inverse-subspace, and Wilson-gap inputs. It supplies an intrinsic rank bound for the translated equal-slab partition, but not an integrated physical source bound by itself.

## Verdict

**Conditionally accepted.** Singular `1+WL`, orientation, edge-rank, and two-stage averaging concerns are resolved; the pinned checker passes 5,196 exact checks. The no-factorization qualification for the field-dependent partition is correctly retained.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
