# Physical Wilson valence sources through every gauge-blocking level

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, `/root`.
Date: 9 December 2026, Asia/Shanghai. Issue #270, coordinated with #134.
Route: Wilson–Majorana. Input main:
`2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`.
The coarse-fiber positivity input is by `/root/wilson_dec09` in the adjacent
[conditional quadratic theorem](wilson_conditional_quadratic_domain_dec09.md).

This proves a physical source radius, a square-summable sequence of source
increments, and an absolutely summable conditional logarithmic drift for a
specified valence family through arbitrary finite depth of the **original**
Wilson gauge and Majorana blocking. It also controls all bounded physical
gauge-spectator derivatives of that accumulated drift. Every original
integration variable and generated interaction remains present. The action
mass is zero; the positive masses below occur only in external insertions.
Unfiltered ordinary-gluino sources, physical currents, and the local
unintegrated effective interaction are outside this estimate.

## 1. Sources, original conventions, and novelty

Keep `D_W`, `C`, `lambda`, `Q_b`, `c_b`, and the negative Majorana exponent
of the adjacent Wilson theorem. At zero bare mass the full Wilson matrix is
accretive, its oriented vacuum Pfaffian is nonnegative, and

\[
D_W^T C=C D_W,\qquad \operatorname{Re}D_W\ge0,\qquad
Q_bQ_b^\dagger=1,\qquad
c_b=\frac{1-b^{-1}}2 .                                      \tag{1}
\]

The exact block mean is `b^(-1/2) Q_b lambda`; its noise covariance is
`c_b C^(-1)`. Repeated blocks use their original common noises, not fresh
independent noises for each observable. The complete unmodified block is
the one in `stage30_20261124/wilson/exact_blocking.md`, at commit
`8dacbdc8b7edef99362347318f66de3fa810fbcd`, blob
`e002bf79664cbee709479407f7ae9a9728935fc1`.

The existing overlap
[conditional-valence theorem](../overlap_adjoint_20261205/conditional_valence_blocking.md),
blob `4c77bd214c9a6da11759c2fcd14e61f6b4356c71`, supplies the conditional
source bookkeeping being tested here. Its chiral contact identity and
normal-operator argument are **not** Wilson inputs. Equations (2)–(8) below
replace them for the full nonnormal Wilson operator. No unfiltered bare
label is admitted in the present bounded dictionary.

The November donor is
`yang-mills-group/OpenAI-QCD-20261104` at
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`,
`proof/YM/Massive/Reservoir/Pixels.lean`, blob
`a936323955675217d8411c3479c583acbffd609d`:
`visible_ratio` and `active_step` identify normalized source readings and
their exact scale transport. Those declarations assume an actual run and
its normalization. Here the original Wilson Haar/Berezin identities and
positive marginal prove the needed finite conditional transport directly.
No donor renormalization trajectory or all-direction positivity is imported,
and no Lean compilation is asserted.

B05 already supplies the normalized thermal Schatten inequality for local
canonical operators. The present estimate instead pays the four-dimensional
physical row factors, the exact mixed-resolution noise, and the accumulated
nonlinear drift on the original gauge conditional tower. It does not infer
physical current control from the B05 operator bound.

## 2. Nonnormal resolvents and the full marked covariance

For any positive real mass `m` and full spinor `v`, accretivity gives

\[
\begin{aligned}
\|(D_W+m)v\|^2-\|D_Wv\|^2
 &=2m\operatorname{Re}\langle v,D_Wv\rangle+m^2\|v\|^2
 \ge m^2\|v\|^2,\\
\|(D_W+m)^{-1}\|&\le m^{-1},\\
\|D_W(D_W+m)^{-1}\|&\le1 .                    \tag{2}
\end{aligned}
\]

The inverse bound follows also from
`Re<v,(D_W+m)v> >= m ||v||^2`. No normality or spectral diagonalization
of `D_W` is used.

At a retained width `b_i`, replace the external reading of the original
`chi_(b_i)` by that same variable together with the marked fine insertion

\[
b_i^{-1/2}Q_{b_i}
\bigl[D_W(D_W+a\mu_i)^{-1}-1\bigr]\lambda,
\qquad \mu_i\ge\mu_*>0 .                                  \tag{3}
\]

Its mean is therefore
`b_i^(-1/2) Q_(b_i) D_W(D_W+a mu_i)^(-1) lambda`, while its noise is the
unchanged original block noise. At `b_i=1` there is no auxiliary noise.
This defines an insertion into the original source polynomial; it does not
replace the massless action by a massive action.

On the invertible locus, the covariance of two such mean rows is obtained
from the **negative-exponent** Wilson covariance `D_W^(-1) C^(-1)`.
The charge identity in (1) gives the complete middle factor

\[
\begin{aligned}
&D_W(D_W+a\mu_i)^{-1}D_W^{-1}C^{-1}
  \bigl[D_W(D_W+a\mu_j)^{-1}\bigr]^T\\
&\qquad
 =D_W(D_W+a\mu_i)^{-1}(D_W+a\mu_j)^{-1}C^{-1},\\
&\left\|D_W(D_W+a\mu_i)^{-1}(D_W+a\mu_j)^{-1}\right\|
 \le\frac1{a\max(\mu_i,\mu_j)}
 \le\frac1{a\mu_*}.                                      \tag{4}
\end{aligned}
\]

The two bounds with denominators `a mu_i` and `a mu_j` follow by commuting
the two resolvents and applying (2); taking their smaller value proves (4).
This is an operator bound on the full spinor/color space.

Use precisely the physical counting row `(a b_i)^(5/2) f_i`. As in the
source theorem, `M_i` is its supremum physical quadrature norm, so that
its counting norm is at most `(a b_i)^(1/2) M_i`. Require `a b_i <= A`,
where `A` is the fixed maximum physical row spacing. The two mean-row
dilations pay the entire coarse-to-fine cost:

\[
(ab_i)^{1/2}b_i^{-1/2}
(ab_j)^{1/2}b_j^{-1/2}\frac{M_iM_j}{a\mu_*}
=\frac{M_iM_j}{\mu_*}.                                    \tag{5}
\]

If `b_i <= b_j`, exact composition gives their cross-noise covariance
`c_(b_i) sqrt(b_i/b_j)`, with its original charge pairing and covariant
contractions of norm at most one. Its physical price is exactly

\[
(ab_i)^{1/2}(ab_j)^{1/2}c_{b_i}\sqrt{b_i/b_j}\,M_iM_j
=ab_i c_{b_i}M_iM_j
\le\frac A2 M_iM_j .                                      \tag{6}
\]

Add the mean and noise before the Pfaffian, retaining every mixed pairing
and source-order sign. Reuse the conditional-source notation `K`, `X_I`
from the cited theorem, now with the proved Wilson constant

\[
K=\frac1{\mu_*}+\frac A2,\qquad
|X_I|\le(2k-1)!!\,K^k\prod_{i\in I}M_i,
\quad |I|=2k .                                             \tag{7}
\]

`X_I` is the normalized coefficient for the original ordered label set
`I`; it includes the sign converting an ordered field insertion to a
left-source coefficient. Odd coefficients vanish. Equation (7) uses all
Pfaffian pairings; no factorial-free Gram estimate for a normal overlap
operator has been transferred to Wilson.

At a singular fine gauge field every valence mean in (3) annihilates the
kernel of `D_W`. A block-noise pairing only consumes two external labels;
it cannot saturate a remaining fine zero-mode coordinate. Hence every
undivided marked coefficient, including the body, is zero on that stratum.
Set the normalized empty coefficient to one and the other normalized
coefficients to zero there. The undivided polynomial equals its original
vacuum density times this bounded coefficient function everywhere.
Unfiltered source-saturated coefficients in the **full** generating
functional remain present and are not asserted to obey this domination.

## 3. Actual conditional tower and a physical source radius

For a fixed finite dictionary (3), keep its marks fixed while changing
the conditioning level. Let `mathcal F_j` be the sigma-algebra generated
by the actual width `3^j` coarse gauge links, and write

\[
X_{j,I}=\mathbb E_0[X_I\mid\mathcal F_j] .                   \tag{8}
\]

The expectation uses the original normalized massless Wilson vacuum,
after its complete Majorana integration. Exact Haar disintegration and
unit-normalized Berezin kernels identify (8) with the inserted coarse
coefficient divided by the coarse **vacuum marginal after integration
of all retained fermions**. This is not the body of the unintegrated
effective action at zero retained field. The adjacent conditional-fiber
theorem proves this denominator positive at every proper coarse gauge
configuration. At width one the undivided prescription above handles
the vacuum-null fields.

Use the same submultiplicative exterior coefficient norm as the cited
conditional theorem: the coefficient of a label set has weight equal to
the product of its nonnegative label weights `w_i`. Its normalized
generating polynomial is `G_j`, with body one. Set

\[
S=\sum_i w_iM_i,\qquad
u=\exp(KS^2/2)-1 .                                        \tag{9}
\]

The elementary symmetric product bound and the exact matching count give

\[
\begin{aligned}
\|G_j-1\|_w
&\le\sum_{k\ge1}
\frac{(2k-1)!!}{(2k)!}K^kS^{2k}\\
&=\sum_{k\ge1}\frac{(KS^2/2)^k}{k!}=u,\\
KS^2<2\log2&\quad\Longrightarrow\quad
\|G_j^{-1}\|_w\le\frac1{1-u},\qquad
\|\log G_j\|_w\le-\log(1-u).                             \tag{10}
\end{aligned}
\]

For each finite dictionary the source polynomial and its logarithm are
finite. The infinite positive series in (10) is only an upper bound for
their finite sums. Its constants are independent of cutoff, volume,
number of external labels and blocking depth. There is no loss of a
factor of two in the source radius at each step.

## 4. Summed nonlinear corrections, with all source degrees retained

For every finite number `J` of actual blocking steps the tower identity
and conditional centering give, coefficient by coefficient,

\[
\sum_{j=0}^{J-1}\mathbb E_0|X_{j,I}-X_{j+1,I}|^2
=\mathbb E_0|X_{0,I}|^2-\mathbb E_0|X_{J,I}|^2 .             \tag{11}
\]

Indeed conditional expectation of each increment given the next
sigma-algebra is zero, so all mixed terms in the telescoping square
vanish. Minkowski's inequality for probability times step counting,
followed by the complete coefficient sum (10), yields

\[
\sum_{j=0}^{J-1}\mathbb E_0\|G_j-G_{j+1}\|_w^2\le u^2 .    \tag{12}
\]

Every polynomial here is even. Thus the polynomials commute, and on
their convex segment the derivative of the logarithm is the usual
inverse times the increment. The second derivative is minus the inverse
square times the exterior square of that increment. The first-order
Taylor term centered at `G_(j+1)` has zero conditional mean. Therefore

\[
\boxed{\begin{aligned}
\sum_{j=0}^{J-1}\mathbb E_0
 \|\log G_j-\log G_{j+1}\|_w^2
 &\le\frac{u^2}{(1-u)^2},\\
\sum_{j=0}^{J-1}\mathbb E_0
 \left\|\mathbb E_0[\log G_j\mid\mathcal F_{j+1}]
                      -\log G_{j+1}\right\|_w
 &\le\frac{u^2}{2(1-u)^2}.
\end{aligned}}                                               \tag{13}
\]

The factor one half is the integral of the Taylor remainder weight.
At source degree four the conditional drift is exactly minus one half
the conditional expectation of the exterior square of the degree-two
increment. This is a generated connected-source correction, not an
assumption that all higher interactions vanish.

## 5. A uniform complex tube and all bounded gauge-spectator derivatives

The same pointwise bound (7) holds under every finite real tilt by bounded
real physical gauge functions `h_i`. Write `mathbb E_t` for that positive
vacuum law. Its conditional tower satisfies (10)–(13) with the same
constants. For complex increments `z_i` satisfying

\[
\sum_i|z_i|\|h_i\|_\infty\le\log(3/2),                     \tag{14}
\]

the full exponential differs from one in supremum norm by at most one
half. Consequently every conditional expectation of that exponential
has modulus at least one half. The actual normalized marked polynomial
at this complex tilt obeys the exact ratio formula

\[
G_j(t+z)-1=
\frac{\mathbb E_t[(G_0-1)e^{\sum_i z_i h_i}\mid\mathcal F_j]}
     {\mathbb E_t[e^{\sum_i z_i h_i}\mid\mathcal F_j]},
\qquad \|G_j(t+z)-1\|_w\le3u.                              \tag{15}
\]

Subtract the two fractions at consecutive levels. The numerator
increment has multiplier at most `2`; the denominator increment has
multiplier at most `6u`. Conditional orthogonality for the numerator
coefficients and the scalar exponential gives their joint step-counting
and probability norms at most `3u/2` and `1/2`, respectively. Hence

\[
\left(\sum_{j=0}^{J-1}\mathbb E_t
 \|G_j(t+z)-G_{j+1}(t+z)\|_w^2\right)^{1/2}
\le2\frac{3u}{2}+6u\frac12=6u.                            \tag{16}
\]

The exact conditional law at the complex tilt multiplies the original
next-step conditional law by the ratio of its two scalar conditional
exponentials. Its absolute operator norm is at most `3`. Its conditional
mean of the increment in (16) is zero. Applying the same even-polynomial
Taylor formula, now on the ball of radius `3u`, proves for `u<1/3`

\[
\boxed{\begin{aligned}
\sum_{j=0}^{J-1}\mathbb E_t
 \|\log G_j(t+z)-\log G_{j+1}(t+z)\|_w^2
 &\le\frac{36u^2}{(1-3u)^2},\\
\sum_{j=0}^{J-1}\mathbb E_t
 \left\|\mathbb E_{t+z}[\log G_j(t+z)\mid\mathcal F_{j+1}]
                      -\log G_{j+1}(t+z)\right\|_w
 &\le\frac{54u^2}{(1-3u)^2}.
\end{aligned}}                                               \tag{17}
\]

For example the single cutoff-independent source condition
`KS^2 <= 2 log(9/8)` gives `u <= 1/8`, and therefore works throughout
the entire complex tube (14). These are estimates in the actual original
law at the real center `t`; no positive-probability interpretation of a
complex tilt is assumed.

For one bounded real spectator `h`, the circle of radius
`log(3/2)/||h||_infinity` lies in (14). The coefficientwise Cauchy integral,
Tonelli's inequality and (17) give, for every nonnegative integer `n`,

\[
\begin{aligned}
&\sum_{j=0}^{J-1}\mathbb E_t
\left\|\left.\frac{\partial^n}{\partial z^n}
\left(\mathbb E_{t+z}[\log G_j(t+z)\mid\mathcal F_{j+1}]
-\log G_{j+1}(t+z)\right)\right|_{z=0}\right\|_w\\
&\qquad\le n!
\left(\frac{\|h\|_\infty}{\log(3/2)}\right)^n
\frac{54u^2}{(1-3u)^2}.                                  \tag{18}
\end{aligned}
\]

For a zero spectator every positive-order derivative is zero. For
several spectators use the iterated Cauchy integral on any product of
circles whose radii satisfy (14); the exact derivative factor is the
product of their factorials and inverse radius powers. Thus the
accumulated **bounded physical gauge-source** derivative cost is explicit
and independent of cutoff and depth. Analytic differentiation of
individual coarse gauge links is a different, still open estimate.

## 6. Acceptance boundary

The original bare-zero physical sequence and thermal prescription may
be used unchanged. The theorem concerns fixed positive physical valence
mass floor and fixed maximum row spacing; the action remains the full
massless Wilson action. The estimates apply to every finite number of
the original ternary steps, including all their generated interactions
before final Berezin integration.

This is a proposed partial C17 supplier. It proves actual initial marked
source bounds, a preserved physical source radius, and a summable
nonlinear conditional remainder with all bounded gauge-spectator
derivatives. A uniform bound on the total does not imply a uniform
scale-tail decay rate. The full local effective interaction, unrestricted
ordinary-gluino and current dictionaries, coarse-link analytic domains,
negative critical-mass calibration and the interacting trajectory remain
unproved. The theorem changes no ledger or grade, and does not supply
C15 Wilsonian next-input closure or the missing complete C18 pressure.
