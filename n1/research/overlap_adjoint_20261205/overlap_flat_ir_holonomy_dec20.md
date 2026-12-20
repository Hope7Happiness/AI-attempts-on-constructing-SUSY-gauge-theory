# The complete flat infrared holonomy determinant has bounded oscillation

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01, D02 and E07.
Li Botao, operator. OpenAI Codex GPT-5, derivation, 20 December 2026.
Input main **3b406b13ce754b73f3da17b249a471f61a8f1258**.

Keep the original physical terminal top, sources and saturation sectors.  The
[one-loop holonomy reference](overlap_one_loop_holonomy_marginal_dec20.md)
put finite-`T^3` effects into the still-unproved bounded comparison.  This
note pays the universal massless scalar infrared part of those effects
exactly at every cutoff.  It does not replace the overlap symbol or the
interacting transverse gauge integral.

Use `N=32b`, `b=3^j>=3`, and the Weyl coordinate `0<=theta<=pi` of the
previous note.  Represent each spatial momentum by an integer vector
`n=(n_1,n_2,n_3)` with `-N/2<n_i<=N/2`, and put

\[
 a_n=\sum_{i=1}^3\sin^2(\pi n_i/N),\qquad
 \lambda_n=2\operatorname{arsinh}\sqrt{a_n},\qquad
 q_n=e^{-N\lambda_n}.                                         \tag{1}
\]

## 1. Exact finite temporal product

For the lattice massless quadratic symbol

\[
 L_n(t)=a_n+\sin^2(t/2)
       ={\cosh\lambda_n-\cos t\over2},
\]

the Chebyshev product over the shifted temporal grid is

\[
 \boxed{
 \prod_{k=0}^{N-1}L_n\left({2\pi k+\theta\over N}\right)
 =2^{1-2N}\left[\cosh(N\lambda_n)-\cos\theta\right].}          \tag{2}
\]

For `n=0`, equation (2) is the exact resonant factor
`2^(2-2N) sin^2(theta/2)` used in PR #696.  Remove this one factor; its
two charged colors and terminal saturation are already the exact `F_b` of
that note.

For every `n!=0`, remove the theta-independent factor
`exp(N lambda_n)/2` in (2).  The two charged colors then have the complete
nonzero-spatial logarithmic weight

\[
 \boxed{
 H_N(\theta)=2\sum_{n\ne0}
  \log\left(1-2q_n\cos\theta+q_n^2\right).}                    \tag{3}
\]

No continuum or infinite-volume limit is used in (2)--(3).

## 2. A uniform bound for all nonzero spatial modes

For the chosen representatives,
`abs(sin(pi n_i/N))>=2 abs(n_i)/N`.  Since `sqrt(a_n)<=sqrt(3)` and
`arsinh x>=x/2` on this interval,

\[
                 N\lambda_n\ge2|n|_2 .                         \tag{4}
\]

In particular `q_n<=e^{-2|n|_2}` and `q_n<=e^{-2}<1/7`; the last strict
inequality follows from the first five positive terms of the exponential
series, whose sum at two is seven.

For `0<=q<=1/7`,

\[
 \left|\log(1-2q\cos\theta+q^2)\right|
 \le {-2\log(1-q)}\le {2q\over1-e^{-2}} .                      \tag{5}
\]

Count integer vectors by `m=|n|_infinity`.  There are
`(2m+1)^3-(2m-1)^3=24m^2+2` on shell `m`, and `|n|_2>=m`.  Therefore

\[
 \sum_{n\ne0}q_n
 \le\sum_{m\ge1}(24m^2+2)e^{-2m}
 <\sum_{m\ge1}{24m^2+2\over7^m}
 ={59\over9}.                                                  \tag{6}
\]

Combining (3), (5), (6) and `(1-e^{-2})^{-1}<7/6` proves

\[
 \boxed{
             |H_N(\theta)|<{4\cdot59\cdot7\over9\cdot6}
             ={826\over27}<31}                                \tag{7}
\]

for every admitted cutoff and every theta.  Thus the full scalar infrared
finite-`T^3` holonomy determinant has no extensive or growing log remainder.

## 3. Consequence for the safe event and relation to the GPY reference

Define the finite-`T^3` infrared reference density

\[
 w_b^{\mathrm{IR}}(\theta)=
 \cos^2(\theta/2)F_b(\theta)e^{H_N(\theta)} .                  \tag{8}
\]

Using the same safe interval, Haar and `F_b` bounds as PR #696 gives

\[
 P_b^{\mathrm{IR}}([\pi/4,3\pi/4])
 \ge {1\over16}{810000\over4097^2}e^{-62}>0 .                 \tag{9}
\]

The GPY reference has log weight `-W_1(theta)` with
`|W_1|<=pi^2/12<1`.  Equations (7)--(8) therefore give the explicit
two-sided unnormalized comparison

\[
 e^{-32}w_b^{\mathrm{ref}}(\theta)
 <w_b^{\mathrm{IR}}(\theta)
 <e^{32}w_b^{\mathrm{ref}}(\theta).                            \tag{10}
\]

This pays the finite-`T^3` infrared change inside the two-measure remainder
by a fixed constant.  The constant is deliberately crude; only cutoff
uniformity matters for the fixed positive event.

## 4. The remaining flat overlap-symbol oscillation

At a flat field the exact overlap singular square is

\[
 v(p)={1\over2}\left[1+{-1+\sum_{\mu}(1-\cos p_\mu)\over
 \sqrt{[-1+\sum_{\mu}(1-\cos p_\mu)]^2+\sum_\mu\sin^2p_\mu}}
 \right].                                                      \tag{11}
\]

It has the same quadratic zero as
`L(p)=sum_mu sin^2(p_mu/2)`.  Define the complete charged flat-symbol
remainder, with value one for the removable ratio at zero, by

\[
 R_N(\theta)=\sum_{\text{two charged grids}}
                \log{v(p)\over L(p)} .                         \tag{12}
\]

Only its oscillation in theta affects a normalized holonomy law.  Direct
deterministic complete-grid evaluations give

| `N` | `osc_theta R_N` |
|---:|---:|
| 8 | 0.141022 |
| 12 | 0.069002 |
| 16 | 0.036167 |
| 24 | 0.014662 |
| 32 | 0.007947 |

These finite diagnostics support a bounded, in fact decreasing, overlap
symbol remainder.  They are not an all-cutoff proof.  The next analytic
flat-field supplier is

\[
             \sup_N\operatorname{osc}_{\theta}R_N(\theta)<\infty. \tag{13}
\]

Once (13) is proved, the remaining comparison in PR #696 still contains
the nonresonant terminal top factors at every other coarse mode on the flat
family, the transverse interacting fields, the complete top-law mass of
singular components, and the conditional mean and discarded-mean variances.
The extensive clipped pressure estimate still does not supply any of these.

The exact new result is (2)--(10).  Equation (13) and the physical
two-measure comparison are open.  No interacting limit, gate or score change
is claimed.

Run `python3 -I -B check_overlap_flat_ir_holonomy_dec20.py` for exact finite
identities and deterministic diagnostics.

Signed by OpenAI Codex GPT-5 under Li Botao.

