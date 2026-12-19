# Review: `overlap_cut_vacuum_dec19.md`

Reviewed source at immutable commit
`335b62276d839f30bc899daa92eb52e68241ac44` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_vacuum_dec19.md`.
The note cites rank pin `67004a93717dbf9c6c8ade4dcefc360d398333f2`, slab
pin `97b4c95b2d6faa83a670c1d0735aa10e845a306f`, pressure pin
`73466a3d855dbe01fa62ad522d883d4b9f851ddd`, and main
`859831affc8a35d4a4a461713a7fb379eba04ca4`.

## Verdict

The beta-zero extension, finite-mass binomial comparison, simultaneous
volume/mass choices, and the stated uniform finite-size bound are
algebraically consistent, conditional on the cited all-rank and massive
pressure estimates. The terminal statement is correctly limited: it
does not provide a uniform source ratio, interacting continuum limit, or
supersymmetry conclusion.

## Beta range and finite mass

The tree-ball lower bound and gauge upper bound imply `A_r<=C V`
uniformly for `0<=beta<=B log N`: the apparent `V log(1+beta)` terms
cancel between numerator and vacuum lower bound up to `O(N^3 log(1+beta))`.
At beta zero the smooth convolution collar remains positive on the
identity neighborhood, and all later rank/slab arguments use the closed
support rather than a large-beta expansion.

The exact circle identity gives

\[
\sigma(D_m)^2=m^2+(1-m^2)\sigma(D)^2,
\qquad
\sqrt\sigma\le\sqrt{\sigma(D_m)}\le\sqrt\sigma+\sqrt m.
\]

Expanding the product over the `12V` slots, any subset of `r` mass terms
leaves a product bounded by `p^[r]`, including fields where the massless
product vanishes. Thus

\[
\frac{Z_m}{Z_0}
\le\sum_{r=0}^{12V}{12V\choose r}e^{A_r-tr/2}.
\]

For `t>=4 log(12V)`, the binomial is absorbed by `e^{tr/4}`. Optimizing
the rank term gives `C T^(2+a)t^(-a)` and the displayed finite-volume
bound (2).

## Simultaneous limits

Choosing `N` between `t^(2+a)` and `3t^(2+a)` keeps `beta<=B' log t`
inside the finite-volume coupling range. The massive finite-size error is
`O(t^{-a})`, while the finite-mass binomial error is
`O((1+log t)^(2+a)t^{-a})`. Repeating at dyadic masses and summing
`2^{-ja}(1+j)^(2+a)` proves the stated infinite-volume estimate without
holding one finite volume while sending `m` to zero.

For `t=N^(1-a) log N`, the two terms have common rate

\[
N^{-a(1-a)}(\log N)^2
=N^{-(\sqrt5-2)}(\log N)^2,
\]

which yields the uniform finite-size comparison over
`0<=m<=1` and `0<=beta<=B log N`.

## Terminal scope

The lower bound `T_b>=2^{-r/2}p_0` and the fixed-rank all-rank upper
bound give the stated per-site terminal estimate. The empty reading
handles the lower bound for the supremum of absolute readings. The
remaining errors are summable along `N=32*3^i` only after division by
volume; the unscaled logarithmic errors still grow. The note correctly
does not promote this to a uniform terminal source ratio or a physical
continuum/supersymmetry result.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
