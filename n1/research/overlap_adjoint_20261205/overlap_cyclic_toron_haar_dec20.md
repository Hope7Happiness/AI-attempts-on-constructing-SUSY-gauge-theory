# Temporal Haar eigenangle with the cyclic weight on commuting flat fields

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao.
OpenAI Codex GPT-6 /root/audit, 20 December 2026.
Input main `8021e23f148bcda161c884ba27c7fa203cfabd69`.

Use the [uniform-angle note](overlap_cyclic_toron_dec20.md), equations
(1), (2) and (10), writing $\alpha=(\eta,u)$ with spatial shift $\eta$
and temporal shift $u=1/2+\theta_4/\pi$ modulo one. On the fundamental
temporal eigenangle $0\le\theta_4\le\pi$ take
$(2/\pi)\sin^2\theta_4\,d\theta_4$. In the shifted variable this
is $d\nu=(1+c)\,du$ with $c=\cos(2\pi u)$. The density peaks at resonance.
It is the SU(2) Haar *eigenangle* distribution with the common Cartan axis
held fixed. It is not the temporal-holonomy marginal induced by the
interacting gauge action, Pfaffian or any physical source insertion. The
spatial angles are arbitrary.

We prove
$$
 \limsup_N\sup_\eta\frac{\int R_N(\eta,u) A_N(\eta,u)\,d\nu}
                              {\int R_N(\eta,u)\,d\nu}<1.985 .
$$
This restricted flat-family bound retains the exact cyclic quotient.
It is an auxiliary same-field determinant-quotient law and integrates no
physical terminal source. Terminal blocking, source-image multiplicities,
source saturation, the unrestricted interacting law and coupled trajectory
matching remain open. No C14--C18 gate, ledger entry, milestone or score
change is claimed.

By the uniform-angle note, $A_N(\eta,u)$ converges uniformly to
$A_\infty(\eta,u)=G(e)+2G(\eta,u)$, and $R_N(\eta,u)/R_N(\eta,1/2)$
converges uniformly to a strictly positive continuous function $W(\eta,u)$.
The latter follows by subtracting the two limiting log ratios in (10)
and doubling to count both charged weights. Uniform convergence and
the positive minimum of $W$ reduce the claim to the limiting ratio.
The neutral response is independent of $u$ and satisfies
$G(e)<0.591509/3$ by [#666 and its exact
checker](overlap_cyclic_margin_dec19.md).
The two charged weights have identical responses. It suffices to
bound the sum over spatial momenta for one charged weight under the auxiliary
conditional eigenangle law proportional to $W\,d\nu$.

## 1. Reducing the weight at the closest momentum

Write $r=|\eta|$, with the spatial coordinates centered in $[-1/2,1/2]$.
For a spatial radius $r$ define
$$
 M_d(r)=\sqrt{4\pi^2r^2+d},\qquad
 C_d(r)=\cosh M_d(r),\qquad
 J_r(c)=\frac{(C_{9/4}(r)-c)^4(C_9(r)-c)^2}
             {(C_{27/4}(r)-c)^4}.
$$
The expression $W$ is exactly the product of
$J_{|k+\eta|}(c)/J_{|k+\eta|}(-1)$ over $k\in\mathbb Z^3$. Each factor
increases in the folded $u\in[0,1/2]$. The same is true of $J_r/J_h$
whenever $r\le h$. To prove the latter property differentiate
$\partial_c\log J_r$ in $4\pi^2 r^2$. The result is
$$
 4P(M_{9/4})+2P(M_9)-4P(M_{27/4}),\qquad
 P(M)=\frac{\sinh M}{2M(\cosh M-c)^2}.
$$
It is positive since $P$ decreases. In fact
$$
 \partial_M\log P=\coth M-1/M-2\sinh M/(\cosh M-c)
 \le \coth M-1/M-2\tanh(M/2)<0
$$
using $\coth M-\tanh(M/2)=1/\sinh M<1/M$.

The one-spatial-momentum response
$$
 D_r(u)=\sum_{j\in\mathbb Z}g(2\pi\sqrt{r^2+(j+u)^2})
$$
decreases with $r$ termwise and with folded $u$ by the periodized Gaussian
argument of the uniform-angle note at this spatial momentum. If $l\le r\le h$,
the ratio $W/J_h$ is increasing in folded $u$ by the preceding result,
using the $k=0$ factor and the increasing product for $k\ne0$.
Integrating the two-point covariance inequality under $J_h\,d\nu$
after normalization gives
$$
 \frac{\int D_r W\,d\nu}{\int W\,d\nu}
 \le \frac{\int D_l J_h\,d\nu}{\int J_h\,d\nu}.                      \tag{1}
$$
All other spatial modes are estimated under the same law by dropping
$W$ through the opposite-monotonicity inequality under $d\nu$.

## 2. Remaining spatial modes

Since $d\nu\le 2\,du$, unfolding the temporal variable gives
$$
 \int D_{|k+\eta|}\,d\nu
 \le 2\,\frac{6561}{4096\pi^5}|k+\eta|^{-5},\qquad k\ne0.
$$
For $r\le h<1$ pair $k$ with $-k$. The sum of the two inverse fifth
powers is increasing with $|k\cdot\eta|$ at fixed $r$, by convexity of
$x^{-5/2}$. Taking $|k\cdot\eta|=|k|r$ gives a bound by
$$
 |k|^{-5}\big((1-h)^{-5}+(1+h)^{-5}\big)
$$
because $r/|k|\le h$ and the bracket increases. The check below proves
$\sum_{k\ne0}|k|^{-5}<11$ by summing the first four max-norm shells
with lower rational square-root bounds. The tail is at most
$12/4^2+1/(2\cdot4^4)$ by integrating $24x^{-3}+2x^{-5}$ from 4.
Consequently the side modes per charged weight cost at most
$$
 T(h)=\frac{11\cdot6561}{4096\pi^5}
       \big((1-h)^{-5}+(1+h)^{-5}\big).                              \tag{2}
$$
For $r\ge3/10$ drop $W$ for the complete response by monotonicity.
Some spatial coordinate has magnitude at least $17/100$, since
$3(17/100)^2<(3/10)^2$. The entire charged sum decreases coordinatewise
in each folded spatial coordinate by the heat argument. Its $\nu$-mean
is bounded above by the one at $(17/100,0,0)$, so use (1) there
with $J_h$ replaced by one, together with (2) at $h=17/100$.

## 3. Rational certificate

For $d=9/4,9,27/4$ put
$$
 H_d(l,c)=\frac{\sinh M_d(l)}{2M_d(l)(C_d(l)-c)} .
$$
The partial fractions of $g$ give the exact expression
$$
 D_l(u)=9H_{9/4}(l,c)+18H_{9}(l,c)-27H_{27/4}(l,c).
$$
Indeed the periodization of $(4\pi^2 x^2+M^2)^{-1}$ has Fourier
coefficient $e^{-M|j|}/(2M)$ at integer $j$ by the elementary integral
of the exponential on each half-line and Fourier inversion. Summing
the two geometric series gives the displayed hyperbolic formula.

The checker divides $[0,1/2]$ into 2048 equal cells. It encloses $c$
using the endpoint cosines, rational degree-27 Taylor polynomials with
remainder $\pi^{28}/28!$, and a Lipschitz error from the rational enclosure
of $\pi$ obtained by the alternating series for Machin's identity.
It bounds $\cosh M$ and $\sinh M/(2M)$ using their positive series in
$M^2<13$, summing terms through degree 14 and bounding the remainder by
twice the first omitted term. Every subsequent ratio is below $1/2$.
On each cell it bounds the numerator integrand of (1) from above and
the denominator integrand from below by interval arithmetic. All rounding
is outward in rational arithmetic. The common cell length cancels.
Here are upper bounds in millionths after adding the neutral part
$0.591509/3$ to twice the sum of (1) and (2).

| Radius interval | Upper bound times $10^6$ |
|---|---:|
| $[0,0.045]$ | 1984381 |
| $[0.045,0.075]$ | 1976462 |
| $[0.075,0.10]$ | 1929586 |
| $[0.10,0.15]$ | 1956818 |
| $[0.15,0.22]$ | 1890992 |
| $[0.22,0.30]$ | 1791599 |
| $[0.30,\sqrt3/2]$ | 1902994 |

The seven closed intervals cover every spatial shift. The strict margin
holds even with the prior's maximum
located exactly on the two-quartet resonance. The proof uses the full
cyclic density. No interacting law or saturated coefficient is controlled.

## 4. Further positive temporal factors

At fixed spatial angles, any integrable positive factor nondecreasing
in folded $u$ preserves the temporal bounds $1.985$ here and $1.966$
in (11) of the uniform-angle note. This holds even for an $N$-dependent factor.
Normalize its product with the temporal prior to probability first.
The uniform convergence above and the positive minimum of $W$ give a
uniformly vanishing error for the ratio under every such probability.
With limiting response and weight, the extra factor and $A_\infty$
have nonpositive covariance under the original normalized weighted prior.
This gives the temporal upper bounds. A further spatial average is allowed
by integrating the conditional bounds against their positive denominators.

For example take a periodic charged scalar lattice Laplacian with symbol
$4\sum_\mu\sin^2(p_\mu/2)$ and add a regulator $\epsilon_N>0$.
The temporal shift is $u-1/2$. For fixed spatial momentum put
$s=\sum_{j=1}^3\sin^2(p_j/2)$. By (9) of the uniform-angle note,
the product of the regulated eigenvalues over temporal momenta is
$$
 2\big[\cosh(N\operatorname{arcosh}(1+2s+\epsilon_N/2))+c\big].
$$
Any negative real power of this determinant is positive and increases
with folded $u$. This is an abstract scalar example. Identifying a full
one-loop gauge and ghost weight or removing its regulator would require
a separate argument.

## Reproduction

Run `python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_cyclic_toron_haar_dec20.py`.
The checker uses only the Python standard library.
