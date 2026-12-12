# The mass and normalization budget of the complete Wilson comparison

12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Author: ChatGPT GPT-6 Astra Pro, `/root/wilson_research`.
Issue #270, with B08/C14/C18 interfaces. Input main:
`4c934edfed5e3e78bb7998defb6ad66a91ef0ce0`.

This note identifies the quantitative change needed before the signed
comparison can reach a physical massless source normalization. It gives
the full determinant/cofactor price outside its current mass range and
an exact rational separation between two already calculated one-loop
coefficients. It does not assert that the interacting Ward root has
either perturbative coefficient.

## 1. The physical source scale

Keep the complete fields, the original signed vacuum and the source
conventions of [the signed comparison](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4c934edfed5e3e78bb7998defb6ad66a91ef0ce0/n1/research/joint65_20261211/seventy_1212/wilson/README.md).
The full Euclidean-row estimate proved in
[the source-moment calculation](wilson_signed_source_moments_dec12.md),
equation (17), gives for the original physical smears of equation (18)
and a gauge spectator bounded by one

\[
\begin{aligned}
&\frac1{|Z_m|}\left|
\int dU\,e^{-S_W/g^2}\frac1{\operatorname{Pf}(C)}
\int d\lambda\,e^{-\lambda^TCD_W(m)\lambda/2}
\prod_{i=1}^{2k}(H\lambda)_i\right|\\
&\quad\le\frac{Z_*}{|Z_m|}(1+\sqrt2)^k(Nq)^{-k}
\prod_{i=1}^{2k}
\left(N^{-4}\sum_x\|f_i(x/N)\|_2^2\right)^{1/2}.
\end{aligned}
\tag{1}
\]

Every physical wavefunction factor multiplying a row multiplies the
right side by its absolute value. If a row carries a gauge-dependent
composite factor, its full row norm or its established gauge moment must
also be retained. Equation (1) concerns the stated bounded-spectator
family with these factors explicit.

Consequently, whenever the full product of these normalization factors,
sample norms and `Z_*/|Z_m|`, divided by `(Nq)^k`, tends to zero, the
specified coefficient has zero limit. With bounded normalization and
sample norms, a nonzero coefficient requires that `Nq` not tend to
infinity. For every fixed positive `c`, the current choice
`q=c/beta`, `beta=4 log N` has `Nq -> infinity`. Increasing this constant
alone does not remove this source-scale obstruction.

## 2. Exact price of lowering the mass beyond the contraction interval

Fix a configuration and a complete comparison matrix with
`Re D_* >= q I`, `q>0`. Keep the source's full set of bad sites, including
all twelve spinor-color entries at each such site. Lower its mass by
`h>=0` only on those sites. The original factorization is

\[
D_W(m)D_*^{-1}
=\begin{pmatrix}I&X\\0&I\end{pmatrix}
 \begin{pmatrix}A&0\\0&I\end{pmatrix},\qquad \|X\|\le h/q.
\tag{2}
\]

For a vector `v` on the full bad-site space, put `u=D_*^{-1}v`.
The same exact energy calculation as in the signed source gives

\[
\|Av\|^2
\le\|v\|^2+(h^2-2hq)\|u\|^2.
\tag{3}
\]

For `h<=2q`, use the nonpositive second term. For `h>2q`, use
`||u||<=||v||/q`. Together these prove

\[
\|A\|\le\max\{1,h/q-1\}.
\tag{4}
\]

The norm of the inverse triangular factor in (2) is at most

\[
\frac{\sqrt{4+(h/q)^2}+h/q}{2}.
\tag{5}
\]

This follows by the two-dimensional quadratic form used in the
source-moment proof, now with off-diagonal norm `h/q`. Its larger
eigenvalue is the square of (5). The determinant of that factor is one.
Thus the **full** vacuum bound is

\[
\boxed{
\frac{|P_m|}{P_*}
\le\max\{1,h/q-1\}^{6\#\{\mathrm{bad\ sites}\}}.}
\tag{6}
\]

Exterior duality for the complete source coefficient gives, for
`1<=k<=6V`,

\[
\boxed{\begin{aligned}
&\left|
\frac{\int d\lambda\,
 e^{-\lambda^TCD_W(m)\lambda/2}
 \prod_{i=1}^{2k}(H\lambda)_i}
 {P_*\operatorname{Pf}(C)}\right|\\
&\quad\le
\left(\frac{\sqrt{4+(h/q)^2}+h/q}{2q}\right)^k
\max\{1,h/q-1\}^{\frac12\min(12\#\{\mathrm{bad\ sites}\},\,12V-2k)}
\prod_{i=1}^{2k}\|H_i\|_2.
\end{aligned}}
\tag{7}
\]

Indeed the complementary exterior power of the second factor in (2)
can use at most `min(12 #bad sites,12V-2k)` singular values larger than
one. The first factor costs (5) to power `2k` in the squared coefficient.
The two source exterior volumes contribute
`q^(-2k) product_i ||H_i||_2^2`; taking the square root gives (7).
Polynomial continuation gives the same inequality at singular target
matrices. No inverse of their zero modes enters.

The vacuum exponent in (6) is sharp within this matrix hypothesis:
for the complete on-site Gaussian matrix `D_*=qI`, lowering the full
bad-site blocks by `h>2q` gives exactly
`|P_m|/P_*=(h/q-1)^(6 #bad sites)`. This is a statement about the
comparison's algebra, not a replacement of the Wilson action.

If a reference gap `q=1/N` is used to compare to the bare mass
`m=-b/beta`, then `h=q-m` and

\[
\frac hq=1+\frac{bN}{\beta},\qquad
\max\{1,h/q-1\}=\max\{1,bN/\beta\}.
\tag{8}
\]

For one bad tile containing `n_T` sites, the inherited probability price
`exp(-n_T)` and the new vacuum price in (6) combine into

\[
\exp\!\left[n_T\left(6\log\max\{1,bN/\beta\}-1\right)\right].
\tag{9}
\]

For `beta=4 log N`, this upper estimate eventually grows. Thus the
existing rare-tile estimate cannot absorb the new determinant price.
The source proof has not established its good-tile coercivity or its
probability estimate on this enlarged mass range; (6)--(9) only quantify
the mass-comparison algebra if a complete comparison matrix is supplied.
A multiscale construction must retain and control this full scalar and
its ordinary-source cofactors, or supply a different normalized estimate.

## 3. An exact one-loop coefficient margin

Use exactly the infinite-volume one-loop functions and normalization in
[the Wilson mass calculation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4c934edfed5e3e78bb7998defb6ad66a91ef0ce0/n1/research/wilson_one_loop_mass/README.md).
The coefficient of the negative critical-mass shift is
`2 integral (1/hat k^2+2/F)`. Its existing periodic scalar variational
comparison is `3 integral 1/hat k^2`. Their difference is exactly

\[
2\int_{[-\pi,\pi]^4}\frac{d^4k}{(2\pi)^4}
\frac{4\widehat k^2-F(k)}{2\widehat k^2F(k)}.
\tag{10}
\]

The numerator equals
`2 sum_(mu<nu) [1-cos(k_mu)cos(k_nu)]`, hence is nonnegative and is
positive almost everywhere. Its integral is `12`.
For the source variables `u_mu=1-cos(k_mu)`, independence of the four
momentum coordinates gives the exact moments

\[
\int u_\mu^j\frac{dk_\mu}{2\pi}
=2^{-j}\binom{2j}{j}.
\tag{11}
\]

Expanding the finite polynomials with (11) gives

| Polynomial | Normalized four-momentum integral |
|---|---:|
| `(sum u_mu)^3` | `88` |
| `(sum u_mu)^2 sum_(mu<nu) u_mu u_nu` | `159` |
| `(sum u_mu) (sum_(mu<nu) u_mu u_nu)^2` | `312` |

Since `hat k^2=2 sum u_mu` and
`F=2(sum u_mu+sum_(mu<nu)u_mu u_nu)`, these three values imply

\[
\int (4\widehat k^2-F)(2\widehat k^2F)
                       \frac{d^4k}{(2\pi)^4}
=16(3\cdot88+2\cdot159-312)=4320.
\tag{12}
\]

Cauchy--Schwarz with the nonnegative numerator as weight now yields

\[
\int\frac{4\widehat k^2-F}{2\widehat k^2F}
                       \frac{d^4k}{(2\pi)^4}
\ge\frac{12^2}{4320}=\frac1{30}.
\tag{13}
\]

Equality would require `2 hat k^2 F` constant almost everywhere where
the numerator is positive. It is not constant. The actual inequality
is therefore strict, and (10) is **strictly greater than `1/15`**.
This strengthens the source's strict positive comparison to an exact
rational margin. Both coefficients retain their stated Gaussian-order
and boundary prescriptions. No finite-thermal Ward-root identification
or nonperturbative remainder estimate is inferred from (13).

## 4. Verification and next estimate

The companion checker expands the moments in (11)--(12), verifies the
weighted Cauchy constants, and exercises (6)--(7) through target kernels
and beyond `h=2q` on the full color-spin fixture. These are finite
algebra checks. The author ran
`python3 -I -B check_wilson_critical_comparison_budget_dec12.py`;
180 exact assertions passed. The receipt and immutable input blob
manifest are `wilson_critical_comparison_budget_checks_dec12.json` and
`wilson_critical_comparison_budget_inputs_dec12.json`.
The required next estimate is a same-measure physical
mass calibration with its full wavefunction/source normalization and
vacuum scalar on a domain reaching the actual interacting Ward root.
The current comparison supplies no grade change for that missing gate.
