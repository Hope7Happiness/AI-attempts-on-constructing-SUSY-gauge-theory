# Review: `overlap_cut_law_dec19.md`

Reviewed source at immutable commit
`f932763ec0517ddb7ef789666897151efc1c4798` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_law_dec19.md`.
The note uses vacuum pin `335b62276d839f30bc899daa92eb52e68241ac44`,
main `859831affc8a35d4a4a461713a7fb379eba04ca4`, and the original smooth
gauge collar.

## Verdict

The variational and top-law arguments are conditionally consistent. The
entropy sign, closed-support treatment, finite/infinite kernel
separation, conditioning cost, and pressure-rate upper bound have the
correct directions. The conclusions remain conditional on the cited
pressure/locality comparison and do not assert uniqueness, a spectral
gap, or physical continuum closure.

## Entropy and support

For internal-link marginal entropy relative to product Haar,
`D_L` is superadditive over disjoint cubes, so

\[
h(\nu)=-\lim_L L^{-4}D_L(\nu)=\inf_L[-L^{-4}D_L(\nu)]
\]

has the correct sign. The truncation/regularization argument handles
singular marginals by assigning infinite relative entropy. The admitted
closed support is compact and translation invariant; `log W_beta`, with
`log 0=-infinity`, is treated by monotone lower truncation, giving upper
semicontinuity of the gauge term. Massive local log determinants are
continuous, while their decreasing massless infimum is upper
semicontinuous.

## Variational comparison

The lower bound samples a finite cube from an arbitrary invariant law,
uses the mirror extension only for the boundary-local determinant
comparison, and pays `O(L^3(1+log(1/m))^2)`. The expected internal gauge
logarithm has exactly `L^2(L-1)^2` faces per orientation. For the upper
bound, translation-averaged periodic lifts satisfy the entropy inequality

\[
\limsup_N -V^{-1}D_N^{\rm tor}\le h(\nu),
\]

while gauge-face expectations equal `g_beta(nu_N)` and the finite/infinite
massive determinant comparison is `O((1+log(1/delta))^2/N)`. The
massless passage uses `p_0<=p_delta` before taking `delta` down to zero,
so kernel fields are retained and no infinite determinant is introduced.
Compactness and upper semicontinuity then give attainment of the
variational maximum.

## Top law and conditioning

The contact expansion yields

\[
0\le T_b\le C_r p^{[r]}le C_r\delta^{-r/2}p_\delta,
\]

including saturated massless kernels. The vacuum pressure comparison and
the fixed-rank terminal bounds make the normalization difference only
`o(V)`. Conditioning on an event of probability `exp[-o(V)]` adds exactly
an `o(V)` logarithmic entropy cost, so all such weak limits remain in the
same maximizing set; no uniqueness is assumed.

The closed-set empirical-law upper rate follows from finite convex weak
balls and translation-averaged empirical lifts. Covering-number logs are
chosen `o(V)`, and the empty closed-set maximum is `-infinity`.

## Spectral consequence

At a massless maximizer,

\[
f_0(\nu)=\frac12\int\log x\,d\mu(x)>-\infty
\]

forces zero local spectral mass and hence a trivial infinite-operator
kernel almost surely by positivity and countability of site components.
The displayed small-spectrum estimate follows from the massive pressure
difference; the factor-four normalization in the local integral is
absorbed into the constant. It gives no positive gap and no finite-volume
least-singular-value claim.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
