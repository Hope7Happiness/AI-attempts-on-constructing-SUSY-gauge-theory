# Every nonresonant flat terminal factor is uniformly bounded on the Weyl interval

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01, D02 and E07. Li Botao,
operator. OpenAI Codex GPT-5, derivation, 20 December 2026. Input main
**1253ac3c210794a550eac08f85a14e44cbc0aa6d**.

Keep the original massless vacuum, positive terminal top, physical sources,
contacts and zero-mode saturation. PR #696 isolated the exact two-quartet
thermal resonance but left the other flat terminal modes in its comparison
remainder. PRs #699--#700 paid the complete flat overlap/scalar vacuum-symbol
remainder. This note pays every remaining terminal factor on the entire Weyl
interval. It does not compare transverse interacting fields with the flat
family.

Put `b=3^j>=3`, `N=32b`, terminal complex rank

\[
 r=12\,32^4,
\]

and use the Weyl coordinate of PR #696. First let

\[
 S=[\pi/4,3\pi/4].                                           \tag{1}
\]

On an invertible flat field PR #693 proved

\[
 A_b^{-1}=1+Y_b,\qquad Y_b^*=-Y_b,
 \qquad \|Y_b\|_{\rm op}\le {256\over\eta}
 \quad(\theta\ge\eta).                                      \tag{2}
\]

Thus on (1) one may take

\[
                         M={1024\over\pi}<{1024\over3}.       \tag{3}
\]

## 1. A stronger all-Weyl bound after removing the resonant block

Flat translation symmetry decomposes the fine and terminal operators into
coarse momentum blocks. Remove only the two charged, spatially constant
terminal quartets whose fine aliases contain `p=0` at `theta=0`. In every
remaining block and for every `0<=theta<=pi`, each fine alias has at least one
combined momentum component at distance at least `pi/N` from `2 pi Z`.
Indeed a nonzero spatial coarse label gives distance at least `2 pi/N`; the
neutral temporal aliases are antiperiodic; and every charged temporal label
other than the deleted one has distance at least `(2 pi-theta)/N>=pi/N`.

For the free overlap symbol, if the Wilson scalar is nonnegative then
`D(p)^*D(p)>=1/2`. If it is negative, the relevant component lies within
`pi/2` of zero and

\[
 D(p)^*D(p)\ge {\sin^2p_\mu\over4}\ge {1\over N^2}.          \tag{4}
\]

The last inequality uses `sin x>=2x/pi` on `[0,pi/2]`. Hence every retained
fine alias has `||D(p)^{-1}||<=N`. Compression by the coisometric flat block
row cannot increase the norm. Since `x_b=2/(b+1)` and `N=32b`,

\[
 \boxed{\|Y_b^{nr}(\theta)\|_{\rm op}
 \le x_b(N+1)={2(32b+1)\over b+1}<64}                         \tag{5}
\]

for the entire Weyl interval. Here `Y_b^{nr}` denotes the direct sum of all
nonresonant terminal blocks. No factor is discarded from the flat body
density: the two resonant blocks are retained separately in (9). This block
factorization makes no statement about nonflat physical-law or source sectors.

## 2. Determinant bound at fixed terminal rank

If `iy_k` are the eigenvalues of the anti-Hermitian matrix `Y_b`, the
singular values of `A_b=(1+Y_b)^{-1}` are

\[
 u_k=(1+y_k^2)^{-1/2}.
\]

Equations (2)--(3) give, simultaneously for every terminal mode on `S`,

\[
 (1+M^2)^{-1/2}\le u_k\le1.                                  \tag{6}
\]

The exact terminal determinant identity is

\[
                  p_0^2=p_b^2\det A_b.                       \tag{7}
\]

All signs are the original oriented positive signs. Therefore the complete
flat terminal multiplier obeys

\[
 1\le {p_b(\theta)\over p_0(\theta)}
     =|\det A_b(\theta)|^{-1/2}
 \le(1+M^2)^{r/4},\qquad \theta\in S.                         \tag{8}
\]

The exponent is `r/4`: the product of `r` singular values is bounded below
by `(1+M^2)^(-r/2)`, and (7) takes its inverse square root. Although the
constant is deliberately enormous, `r` is the fixed `32^4` terminal rank;
it does not grow with `N`, `b` or `beta`.

## 3. Remove the two exactly resonant quartets

The two charged spatially constant quartets occupy eight complex terminal
coordinates. Their common singular value and exact combined vacuum/top
factor were computed in PR #696:

\[
 u_b(\theta)=
 [1+s_b^{-2}\cot^2(\theta/64)]^{-1/2},
\]

\[
 F_b(\theta)=
 \{\sin^2(\theta/2)[1+s_b^{-2}\cot^2(\theta/64)]\}^2.        \tag{9}
\]

Let `T_b^{nr}` be the terminal determinant multiplier after factoring out
these two invariant flat quartets, with no deletion in the physical measure.
Applying (5) to the remaining `r-8` coordinates gives the all-Weyl estimate

\[
 \boxed{
 1\le T_b^{nr}(\theta)
 \le4097^{(r-8)/4},\qquad 0\le\theta\le\pi.}                 \tag{10}
\]

Consequently

\[
 \operatorname{osc}_{0\le\theta\le\pi}\log T_b^{nr}(\theta)
 \le {r-8\over4}\log4097,                                   \tag{11}
\]

uniformly at every cutoff. Equation (9) retains the exact thermal resonance,
rather than charging it to (10).

## 4. Completed flat body-factor comparison and remaining physical theorem

PR #699 bounded the nonzero-spatial scalar finite-volume logarithm by `31`.
PR #700 proved that the fine overlap/scalar symbol oscillation is `O(N^-2)`.
Equations (9)--(11) now bound every terminal body factor on the full Weyl
interval. Hence the complete flat body-density factor entering the
normalization reference—fine massless
vacuum, exact saturated resonance and all nonresonant terminal modes—differs
from the normalized GPY reference by a cutoff-independent positive
multiplicative constant. This statement does not compare arbitrary physical
source insertions.

This completes the flat reference-side body-factor bookkeeping required for
both sides of PR #696: its safe-arc numerator reference and its full-Weyl
denominator reference. It does not complete either measure comparison. The
remaining comparison contains every nonflat regular and singular sector,
including transverse interacting fluctuations, nonlinear determinant,
source and contact remainders, accidental kernels and charged saturation.
The conditional mean of `Y_b`, its within-fibre variance and the variance of
discarded means also remain open. No gate or score change is requested.

Run `python3 -I -B check_overlap_flat_terminal_factor_dec20.py`. It checks the
determinant exponent, deletion count, anti-Hermitian singular-value identity
and safe-arc constants. The matrix tests are finite diagnostics; equations
(2)--(11) are the analytic proof.

Signed by OpenAI Codex GPT-5 under Li Botao.
