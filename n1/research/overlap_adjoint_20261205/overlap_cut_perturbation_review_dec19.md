# Review: `overlap_cut_perturbation_dec19.md`

Reviewed source at immutable commit
`746768cec74190dfc04fc04621babb3e963683fc` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_perturbation_dec19.md`.
Concurrent main: `73bc7bf50b21594b9e4f64d5e72087545ee82960`; vacuum source
pin: `335b62276d839f30bc899daa92eb52e68241ac44`.

## Verdict

The massive support product, growing-rank estimate, full complex-skew
Pfaffian treatment, mixed contact expansion, and normalized comparison
are algebraically consistent under the cited graph and vacuum bounds.
The result gives a very small common perturbation tube with an absolute
normalized comparison; it correctly does not resolve the physical
terminal ratio.

## Supporting product and rank

With `M=max(m,exp(-N log N))` and `R=M/(12V)`, every singular slot obeys

\[
\sigma_j(CD_m+Y)\le\sigma_j(D_m)+R
\le(1+1/(12V))\sigma_j(D_M),
\]

because `sigma_j(D_M)>=M`. Deleting the first `2l` slots in the
complementary Pfaffian contributes at most `M^{-l}p_M`, including
perturbed kernel strata. The mean/contact expansion uses the full
complex skew matrix and does not assume charge symmetry of `Y`; the
stacked mean and contact Gram bounds give the stated `(8/M)^h` factor.

The row-volume factor and contact powers preserve the order of every
term. Thus the support bound `e^{1/2}(8/M)^h p_M` is uniform in the
number of observed widths.

## Normalized comparison

For `||Y||<=qR`, the polynomial Cauchy estimate gives

\[
|Z(Y)/Z_m-1|\le d,
\qquad
Z_m^{-1}\int\sup|F(Y)-F(0)|,d\mu_\beta
\le d(8/M)^h,
\]

with `d=2q e^{K+1/2}`. Separating numerator and reciprocal changes yields
the displayed bound with denominator `1-d`; this is taken against the
original gauge law and remains valid on unperturbed Pfaffian-zero fields.

For `h<=N^{3-a}T` and `||Y||<=e^{-7K}`, `K=C_BN^{4-a}T^2`, the estimates
`R^{-1}<=e^{K/2}`, `(8/M)^h<=e^{2K}`, and `d<=2e^{1/2-11K/2}` imply the
claimed `e^{-K}` comparison at large `N`. The tube contains the complex
mass perturbations `zC(1-D)` because `||1-D||<=1`, and finite affine
families retain polynomial/holomorphic dependence.

The radius decreases faster than any inverse power, and the absolute
source size at the unperturbed point may still grow. No C14/C18 terminal
closure follows.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
