# Review: `overlap_cut_rank_dec19.md`

Reviewed source on disk at the supplied full pin
`67004a93717dbf9c6c8ade4dcefc360d398333f2` (the shared checkout is
`work/susy`; the note path is
`n1/research/overlap_adjoint_20261205/overlap_cut_rank_dec19.md`).
The note also cites circle pin
`e1461a4cab078d1ad35e20a86fd45ed65aa87a11`, main
`859831affc8a35d4a4a461713a7fb379eba04ca4`, and checker
`a0b90fa4235c4ffd7dfc7a7de51f677ab7d759c0`.

## Verdict

The descending induction has the stated exponents and powers, and the
rank-tail inequality has the correct direction and zero-slot behavior.
The result is conditional on the slab/circle comparison (2), the
exceptional-rank construction, and the positive collar. It yields a
sub-volume logarithmic cost for fixed rank, not a constant source ratio
or C14/C18 closure.

## Induction arithmetic

For `a=(sqrt(5)-1)/2` and `p=a^2=1-a`, the identities
`1/a=1+a`, `1/p=2+a`, and `a/p=1+a` are correct. With

\[
x_r=M\max\{T N^{-a},T^a(r/V)^p\},
\]

the choice `h=ceil(Vx)` gives `r+h<=3Vx` in the nontrivial branch and

\[
x_{r+h}\le3^p M T^a x^p.
\]

The choice
`j=ceil(C_7 K M T^(1+a) x^(-a))` makes
`cjh/2` dominate the induction value
`3^p K M V T^(1+a)x^p`, because `1-a=p`. At the smallest allowed `x`,
`j<=C_{K,M}T N^{a^2}<=J`; at the largest relevant `x<1`,
`j>=C_5T` for sufficiently large fixed constants.

Choosing the largest ternary power below
`l_0=L M T^(1+a)x^(-(1+a))` is compatible with
`N=32*3^i`: it divides `N` and leaves an even slab quotient. The bounds

\[
\frac{Vj}{l}\le\frac{6C_7K}{L}Vx,
\qquad
\frac{rl}{V}\le L M^{1-1/p}x
\]

have the correct powers; `a(1+a)=1` gives `l_0<=N/32` after the stated
choice of `L M^{-a}`. The `h` and `N^3` terms are absorbed because
`Vx>>N^3` uniformly in the nontrivial branch. Thus the induction closes
with `A_r<=KVT x_r`, yielding the displayed `N^(4-a)T^2` fixed-rank cost.

## Rank tail and scope

The direct deletion comparison used in the rank note gives

\[
p^{[r]}\le e^{-cjh/2}p^{[r+h]}
\]

when the next `h` slots are at most `e^{-cj}`; this remains valid when
some slots are exactly zero. The list-count factor is polynomial in
`V` to the power `2s`, and its logarithm is absorbed by the displayed
`T[Vj/l+rl+h+N^3]` cost.

The physical consequence applies the bound to the undivided contact
expansion and retains all kernel/index multiplicities. It explicitly
does not provide a uniform inverse moment, a physical `1/N` singular
window, or completion of C14/C18.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
