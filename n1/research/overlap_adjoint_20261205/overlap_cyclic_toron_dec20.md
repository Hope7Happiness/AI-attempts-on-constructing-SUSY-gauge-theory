# The cyclic determinant suppresses the charged thermal resonance on commuting flat fields

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18, following #666. Human operator Li Botao.
OpenAI Codex GPT-6 /root/chiral, 20 December 2026.
Input main `8021e23f148bcda161c884ba27c7fa203cfabd69`.

**Scope.** The response in [#666](overlap_cyclic_margin_dec19.md) can exceed
four on a resonant flat field. We integrate the *same* three-list quotient on
the commuting flat family, including the resonance. With a uniform temporal
toron angle the weighted response has upper limit below $1.966$ for **every**
choice of spatial torons. Four uniform angles give an upper limit below
$0.51$. These are restricted flat-family results. The angular reference measure
is uniform Lebesgue throughout. The $SU(2)$ temporal Haar class density,
noncommuting perturbations and the unrestricted interacting law remain
outside these conclusions. The momentum and adjoint-weight multiplicities here
do not control terminal blocking or source-image multiplicities; source
saturation remains open. No coupled trajectory matching, C14--C18 gate,
ledger entry, milestone or score change is claimed.

## 1. Complete response and reference measures

Use $N=32b$, $b=3^i$, $a=1/[2(N+32)]$, with the thermal half overlap,
all three adjoint weights, and the original antiperiodic temporal seam.
On the commuting links $\exp(i\theta_\mu\sigma_3/N)$ put
$\alpha=(\theta_1/\pi,\theta_2/\pi,\theta_3/\pi,1/2+\theta_4/\pi)$
modulo integers. Write $e=(0,0,0,1/2)$.
By [#660, (1)–(2)](overlap_compensated_flat_dec19.md), the shifts are
$e,\alpha,-\alpha$ modulo integers. The two charged products agree by
momentum inversion. With $p=2\pi(n+\alpha)/N$ and centered representatives,
use the [#659 symbol](overlap_compensated_free_dec19.md)
$$
 v(p)=\frac12\left(1+\frac{-1+\sum_\mu(1-\cos p_\mu)}
 {\sqrt{[-1+\sum_\mu(1-\cos p_\mu)]^2+\sum_\mu\sin^2p_\mu}}\right).
$$
For each four-spin quartet let $P_m=v+m^2(1-v)$ and
$$
 r=\frac{P_{3a/2}^2 P_{3a}}{P_{3\sqrt3 a/2}^2},\qquad
 g(y)=\frac2{(1+y^2/9)(1+4y^2/27)(1+4y^2/9)},\qquad
 y=\sqrt{v/(1-v)}/a .
$$
These are the positive quotient and logarithmic response of #666.
At $v=0$ the two values are $a^2,2$, at $v=1$ they are $1,0$.
Write $P_N(\alpha)=\prod_n r$ and $G_N(\alpha)=\sum_n g(y)$ over
the $N^4$ momenta of a single shift. The auxiliary same-field cyclic quotient
observables on this flat background are
$$
 R_N=P_N(e)P_N(\alpha)^2,\qquad
 A_N=G_N(e)+2G_N(\alpha).                                      \tag{1}
$$
They retain the physical antiperiodic seam and all three adjoint weights, but
$R_N$ is the determinant-quotient weight of the auxiliary cyclic law, not the
unrestricted physical terminal-top law; no physical terminal source insertion
is integrated here.
For a specified probability measure $d\rho$ on shifts the weighted mean is
$\int R_N A_N\,d\rho/\int R_N\,d\rho$. Using $d\rho$ alone gives the
unweighted mean. Uniform means normalized Lebesgue measure on each stated
shift circle. Those measures on flat fields are not a disintegration of
the full gauge law.

By #659 (8), $v\ge |n+\alpha|^2/(2N^2)$, so the summands are dominated
by $C(1+|n+\alpha|)^{-6}$. The small-momentum limit in #666 is uniform
on bounded sets of shifted labels, by Taylor expansion at the origin.
Consequently the following limit is uniform in all shifts:
$$
 G_N(\alpha)\longrightarrow
 G(\alpha)=\sum_{n\in\mathbb Z^4}g(2\pi|n+\alpha|).             \tag{2}
$$
#666 (5) bounds the three identical identity-field weights by $3/5$; hence
the single neutral contribution satisfies $G(e)<1/5$.

## 2. Exact unweighted integrals

With $x=y^2$ one has
$$
 g(y)=\frac{18}{x+9}+\frac9{x+9/4}-\frac{27}{x+27/4}.
                                                                    \tag{3}
$$
Denote the numerator and squared mass pairs in order by $(c_j,M_j^2)$,
$j=1,2,3$. For spatial shift $h$ integrate the temporal coordinate $\delta$
over one period. Joining the unit intervals for each spatial mode gives
$$
 \int_0^1 G(h,\delta)\,d\delta
 =\sum_{n\in\mathbb Z^3}\sum_{j=1}^3
 \frac{c_j}{2\sqrt{4\pi^2|n+h|^2+M_j^2}}.                        \tag{4}
$$
The inner signed sum is taken **before** summing in $n$.
For the four-angle integral, unfolding all four directions gives
$$
 \int_{[0,1]^4} G(\alpha)\,d\alpha
 =\frac1{16\pi^2}\int_0^\infty x g(\sqrt x)\,dx
 =\frac{81}{64\pi^2}\log(4^8/3^9)<\frac{31}{200}.                \tag{5}
$$
Indeed $\sum c_j=\sum c_j M_j^2=0$, leaving
$\sum c_j M_j^2\log M_j^2$ inside the radial prefactor.
For the last inequality one can use $\pi>3.14159$ and
$\log(4^8/3^9)<1.204$ by the positive exponential series.

The function $G$ is nonincreasing in the distance of each coordinate
from the nearest integer with all others held fixed. To see this,
represent the three factors $(1+c|x|^2)^{-1}$ by
$\int_0^\infty e^{-s-cs|x|^2}ds$ for their respective $c>0$.
All weights are positive. Each periodized Gaussian is a product of
one-dimensional factors. By Poisson summation and the Jacobi triple product,
for $t>0$, $q=\exp(-\pi^2/t)$,
$$
 \sum_{n\in\mathbb Z}e^{-t(n+u)^2}=\sqrt{\pi/t}
 \prod_{r=1}^{\infty}(1-q^{2r})
 (1+2q^{2r-1}\cos(2\pi u)+q^{4r-2}).
$$
Every positive factor decreases on $[0,1/2]$, proving the claim.

Thus (4) is maximal at $h=0$. Its zero spatial mode contributes
$6-3\sqrt3$. The remaining modes use #666 (2) and
$\int_{\mathbb R}(r^2+t^2)^{-3}dt=3\pi/(8r^5)$. This yields
$$
 \int_0^1 G(h,\delta)\,d\delta
 \le 6-3\sqrt3+
 \frac{6561}{4096\pi^5}\sum_{n\in\mathbb Z^3\setminus\{0\}}|n|^{-5}
 <\frac{883}{1000}.                                              \tag{6}
$$
For the strict inequality a bound of 15 on the sum suffices. The shell
$\|n\|_\infty=1$ costs $6+12/2^{5/2}+8/3^{5/2}$. Each subsequent
shell of radius $j$ costs at most $(24j^2+2)/j^5$. Keep the $j=2$
term and integrate the decreasing bound from two onwards to get a
total below 15. Use $\sqrt3>1.73205$.

## 3. Convergence of the determinant ratios, including resonance

We prove uniform convergence of $P_N(\alpha)/P_N(0)$ to a strictly
positive continuous function increasing in the distance of each shift
from the nearest integer. The denominator here uses the **positive**
cyclic masses, even at the resonant shift zero.

Vary a single coordinate $\delta$ and fix the three others $h$.
For the three transverse momenta $k_j=2\pi(n_j+h_j)/N$ write
$$
 W=\sum_j(1-\cos k_j),\qquad S=\sum_j\sin^2 k_j,\qquad
 z=1-\cos p,\qquad p=2\pi(l+\delta)/N .
$$
At any of the three masses put $H=(1-m^2)/(1+m^2)$. Then
$$
 P_m(z)=\frac{1+m^2}{2}
 \left(1+H\frac{W-1+z}{\sqrt{(1-W)^2+S+2Wz}}\right).               \tag{7}
$$
For $W\le1/2$, remove the factor $z+\tau_m$, where $\tau_m\ge0$
is the unique nonnegative root of
$$
 H^2\tau^2+2[H^2(1-W)+W]\tau=S+(1-H^2)(1-W)^2.                   \tag{8}
$$
At $z=-\tau_m$ the square root is $H(1-W+\tau_m)>0$ and the
numerator $W-1-\tau_m<0$, so this is a true zero of (7).

The function $P_m(z)/(z+\tau_m)$ on $W\le1/2$ has a positive
lower bound and a bounded analytic logarithm on a fixed complex strip
about real $p$, uniformly for $0\le m\le1/2$ (with the positive
lower bound understood on real $p$). Here are the compactness details.
On the real interval $0\le z\le2$ the radicand in (7) is at least $1/4$,
since $S=2W-\sum_j(1-\cos k_j)^2$. All parameters range over a compact
set. The only possible simultaneous zero of numerator and denominator
there is $m=W=z=0$. Near it, (7) is analytic in $z$ on a common disk
containing $-\tau_m$ and $z$. The quotient is the integral of the
$z$ derivative along that straight segment, with limiting value $1/2$.
This gives a continuous, locally holomorphic extension in $z$.
Elsewhere compactness and real positivity suffice. Shrink the strip
uniformly so the extended function has positive real part throughout.
For $W\ge1/2$, use $P_m$ itself: $v\ge1/32$ by #659 (8), so the same
analytic logarithm assertion follows directly.

A periodic function with bounded analytic extension to a fixed strip
has Fourier coefficients bounded by $C e^{-c|j|}$ by contour translation.
Summing its $N$ equispaced samples keeps only frequencies divisible by
$N$. Thus the oscillation with $\delta$ of all these logarithm sums is
at most $CN^4 e^{-cN}$, including the transverse momentum sum.
Only the removed factors remain.

The zeros and leading coefficient of the Chebyshev polynomial give
$$
 \prod_{l=0}^{N-1}[1+\tau_m-\cos(2\pi(l+\delta)/N)]
 =2^{1-N}\,[\cosh(N\operatorname{arcosh}(1+\tau_m))
                      -\cos(2\pi\delta)].                       \tag{9}
$$
This follows first for distinct roots, then by continuity at a repeated
root. For our masses $m=M a$, $M=3/2,3,3\sqrt3/2$, the parameters
in (8) give
$$
 N\operatorname{arcosh}(1+\tau_m)
 \longrightarrow E_M(n,h):=\sqrt{4\pi^2|n+h|^2+M^2}.
$$
Indeed for bounded shifted labels $N^2S\to4\pi^2|n+h|^2$ in the sense of
a uniformly vanishing difference, $W=O(N^{-2})$,
$N^2(1-H^2)\to M^2$, and the linear coefficient in (8) tends to two.
Uniformly for $W\le1/2$, the root is bounded and
$\tau_m\ge c(W+m^2)$, since $S\ge(3/2)W$ and $1-H^2=4m^2/(1+m^2)^2$.
Hence $N\operatorname{arcosh}(1+\tau_m)\ge c'(1+|n+h|)$.
This bounds the log ratio of (9) between shifts $\delta$ and zero by
$C e^{-c''|n+h|}$ in absolute value. Tails are summable uniformly
in $h$ and the finitely many bounded labels converge uniformly.

Consequently with $z_0=\cos(2\pi\delta)$, the limiting log ratio of
$P_N(h,\delta)/P_N(h,0)$ is
$$
 \sum_{n\in\mathbb Z^3}\sum_{M}
  c(M)\log\frac{\cosh E_M(n,h)-z_0}{\cosh E_M(n,h)-1},
 \quad c(3/2)=2,\quad c(3)=1,\quad c(3\sqrt3/2)=-2.              \tag{10}
$$
The derivative of each mass combination in $z_0$ is negative:
$-2/(C_s-z_0)+2/(C_m-z_0)-1/(C_l-z_0)<0$, where $C_s,C_m,C_l$
are the hyperbolic cosines in (10) ordered by increasing mass. Thus
the limiting quotient is **smallest at $\delta=0$**, the resonance.
Telescoping along four coordinate changes from zero proves the asserted
uniform convergence and positivity. Formula (10) applies in every
coordinate separately since the thermal shift is already inside $\alpha$.

## 4. Integrating the two charged weights

For the uniform shift laws of §§1–2 the coordinate distances to integers
are independent. The limiting normalized weight $P_N(\alpha)^2/P_N(0)^2$
from (10) increases in each such distance, while the limiting charged
response decreases. Their covariance is nonpositive. For one variable
this follows from half the expectation of the product of the differences
on two independent samples. For several, condition on the last variable,
use the one-variable inequality for the conditional covariance, then
repeat on the two conditional means, which keep their monotonicity.
Uniform convergence and the positive limiting normalization justify
passing to the quotient of integrals. The neutral factor cancels.
By (1), (5), (6) the resulting bounds are
$$
 \limsup_N\sup_h
 \frac{\int_0^1 R_N A_N\,d\delta}{\int_0^1 R_N\,d\delta}
 <1.966,\qquad
 \limsup_N\frac{\int_{[0,1]^4}R_N A_N\,d\alpha}
                    {\int_{[0,1]^4}R_N\,d\alpha}<0.51 .           \tag{11}
$$
These bounds also hold with the weight omitted. The unweighted limiting
values are $G(e)$ plus twice (4) or (5), respectively.

## Reproduction

Run `python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_cyclic_toron_dec20.py`.
The checker verifies the rational partial fractions, mass-root algebra,
Fourier sampling polynomial and strict constants. Its floating diagnostics
compare the full finite-cutoff thermal products and responses with the
signs of their limiting angular changes. Finite samples are not used as a
proof of monotonicity or of a bound on interacting gauge fields.
