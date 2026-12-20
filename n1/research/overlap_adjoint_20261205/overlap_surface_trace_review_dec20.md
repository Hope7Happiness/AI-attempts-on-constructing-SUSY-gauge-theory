# Independent review: `overlap_surface_trace_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `95a515cf8bdae4aa181c08a51898b21fb5b2d175` at `n1/research/overlap_adjoint_20261205/overlap_surface_trace_dec20.md`. No repository file was edited and no grade claim is made.

## Checker replay

The pinned checker passes:

```text
972548 exact checks
```

It covers involutions, joins, dissipation, unitarity, ordered inverses, both determinant normalizations, doubles, half factors, reversal, noncommuting examples, empty/rank-deficient cases, trimmed counts, lengths, starts, partitions, strict-layer integration, trace integration, and the dyadic first moment.

## Arbitrary spin and rank-deficient boundary form

The reflected-double construction correctly moves any flat spin sign to a cut and uses antiperiodic spin on the doubled direction. The Clifford reflection gives the same incoming `Pi_-`/`Pi_+` projections, while transverse signs remain unchanged. The Wilson-square gap is based on unitary shifts and plaquette bounds, so it applies for arbitrary chosen axis and unequal intervals.

For `m>0`, the principal real compression has least singular value at least `2m`: it is the sum of `(1+m) Gamma` and `(1-m) K` with `||K||<=1`, so reverse triangle gives `2m`. If `F_I` is rank deficient, a null vector of `B_I=M_I+iF_{I,m}` is first killed by the imaginary part and then by the real part; hence `B_I` remains invertible. The dissipative identity for `W_I` and `W'_I` gives contractivity without requiring `F_I` to be invertible. Polar decomposition on the support of `F_{I,m}` correctly accommodates zero slots.

## Relative determinant and inverse ordering

The finite cycling identity has the correct order:
`det M/det B = det(1+W L)`, with
`(1+W L)^(-1)=1-T^dagger M^(-1)T L`. The inverse bound `1+C/(2m)` uses only the joined matrix `M`, not separate inverses of potentially problematic boundary compressions. Mirsky's singular-value trace inequality and the scalar logarithm bounds give the asymmetric lower/upper estimates with the stated `1+t` lower loss. The factor `2^(12V)` cancellation is consistent with `M=2 Gamma D_m` and the doubled Majorana normalization.

## Threshold trace integration

The nested interval estimate supplies the count of singular values above `h` by `C(A d+u_{I_1}+u_{I_2})`, with `d=O(1+log(1/h))`. Averaging offsets and internal cuts counts each start once and distinct lengths once; the denominator is `O(l^2)`. Integrating the count bound uses `int_0^1(1+log(1/h)) dh=2` and recovers the trace norm. If `d>l/20` or the interval is short, the trivial `12V` count is absorbed by the same enlarged bound. The checker confirms the threshold/partition arithmetic.

The argument is pointwise on the physical field. It does not average transverse variables under an independent law, and the chosen translate is selected only after the finite offset average. No hidden field factorization is used.

## Scope and verdict

**Conditionally accepted.** No arbitrary-axis spin, rank-deficient `F`, real-compression, threshold integration, inverse-order, reflection, or prefactor error was found. The pinned checker passes `972,548` exact checks. The result remains conditional on the cited interval-observation, budget, rank, Wilson-gap, and cut lemmas and does not itself provide a massless fixed-field lower comparison.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
