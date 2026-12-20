# Independent adversarial review: `overlap_surface_rank_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `a76124ea2b44c88a31b06c015247e188444ec49c` at `n1/research/overlap_adjoint_20261205/overlap_surface_rank_dec20.md`. No repository file was edited and no grade claim is made.

## Checker replay

The pinned checker passes:

```text
164439 exact checks
```

It covers width choices, cap/free prices, rank bookkeeping, dyadic-free selection, capacity, cut counts, endpoint retention, seam signs, padded errors, small-width branch, two-end geometry, and vacuum-root normalization.

## Circle and deleted-rank audit

The circle construction uses `J=O(NT)` and the common finite compression of dimension `D_*=O(N^4T)`. If at most `k` singular slots are retained on each side, the discarded graph norm is bounded by `O(D_*N^(-80))`; the stated half-mass test and the `exp(CkT)` subset cost are consistent, including `k=0` and `k>D_*`. The lower bound uses matching only for the positive vacuum integral, not for the later insertion upper bound.

The retained-half normalization is correct: the budget update acts on `M=2 Gamma D`, while `p^[r]` uses `D`; every retained slot supplies a factor two, and the deleted slots supply `2^r`, giving the full `2^(12V)(p^[r])^2`. Exact zeros and nonzero deleted products are not discarded.

## Unrestricted upper bound

The interval-rank estimate is applied pointwise before integration. The selected offset depends on the field, but the proof sums over all offsets and all admissible integer rank lists before factorizing; no independence of the field-dependent selection is assumed. The local set `D(k_X)` is defined by the intrinsic interval double, so after crossing factors are bounded its internal restrictions are local to the corresponding slab. The auxiliary `B_I,u_I` dependence on exterior links therefore does not enter the one-slab integration. This is the correct separation.

The crossing count is `6sN^3`, and bounding crossing weights by `exp(C beta)` gives the stated extensive crossing price. The list entropy `log[l(12V+1)^(2s)]`, discarded exceptional integrals, and offset sum are absorbed by `C(VT^2/l+r lT+N^3T)` for `l>=C_6T`. The estimate remains uniform in `N` and `r`.

The width choice is arithmetically correct. With `l_0=min(N/32,sqrt(VT/r))`, the cap regime gives `O(N^3T^2)` and the free regime gives `O(sqrt(Vr)T^(3/2))`; the small-width branch is covered by the preceding `O(V)` vacuum bound. The `r=0` case is exactly zero.

## Vacuum and scope

The proof uses the original one-seam vacuum normalization. Matching is used only in the lower bound (2); the upper bound has no hidden matching or topological restriction. All saturated coefficients and exact kernels remain in the deleted-product treatment. The final result is explicitly logarithmic, `O(N^3T^2)` for fixed rank, and does not claim a cutoff-independent physical ratio.

The result remains conditional on the cited circle, interval-rank, slab, observation, Wilson-gap, and cut-vacuum analytic inputs. The checker establishes finite bookkeeping and exact algebra, not those interacting estimates.

## Verdict

**Conditionally accepted.** No hidden matching in the upper bound, zero-slot omission, crossing-count, offset/list charging, reflection, or `N,r` uniformity error was found. The pinned checker passes 164,439 exact checks. The bound is a surface/logarithmic estimate only and does not close the unrestricted physical source normalization.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
