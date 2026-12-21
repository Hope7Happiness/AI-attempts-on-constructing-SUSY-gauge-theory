# Two power bounds on the mass and the physical Wilson terminal law

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01, D02 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **3f27618e2d8f1de1a9e457dcd4ff264ff351fea7**.

## 1. Original vacuum and physical fields

Keep $N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact
positive interval, $|m|\le1/2592$, unrestricted periodic gauge
links and the original negative Majorana exponent divided by
$\operatorname{Pf}(C)$. Write $Z_\eta$ for each spin partition,
$Z_1$ for the physical one with antiperiodic time and periodic
space, $Z_2$ with a further antiperiodic spatial axis and $Z_4$
with all signs antiperiodic. Use $\alpha_*=2G_0+4I_W$ of
[one-loop exclusion §1](wilson_one_loop_exclusion_dec13.md),
$\epsilon=\beta^{-1/10^9}$ and $C_0$ of [the dual estimate](../chiral_flow_20261216/wilson/dual.md)
at **07308c99f7f50829142a10151e2c3c3253621beb**.
For all sufficiently large periods, **outside** the open interval
$$
 \boxed{\displaystyle
       -\alpha_* g^2-\epsilon g^2 <m<
                    -\alpha_*g^2+(C_0+1)g^{2+2/17}}                 \tag{1}
$$
one has, uniformly,
$$
 \begin{aligned}
    0&\le1-Z_\eta/Z_4\le e^{-c N g^{2+2/17}},\\
    0&\le\log(Z_2/Z_1)\le 2e^{-c N g^{2+2/17}}.                    \tag{2}
 \end{aligned}
$$
On the lower side the exponent $cN g^{2+2/17}$ can be replaced
by $N\epsilon g^2/2$. In particular [terminal estimates (2)–(8)](wilson_moving_terminal_dec21.md)
at **8edc3190c0b43cb6acedcf4d1640e0faf54e2bbc** hold in original
$Z_1$ units throughout this closed complement, also on sequences
with $|m/g^2+\alpha_*|\to0$ there. For example at mesh $a=1/N$,
$b=3^j\mid N$, $N/b\ge2$, $b\ge A\beta\log N$ with sufficiently
large fixed $A$, physical tests of bounded squared norm in (7)
there have error at most
$$
               C\beta^4/N
$$
from the prescribed Gaussian in the sum of coefficient suprema,
including all fine temporal links and all terminal spatial products.
Indeed take $A$ large enough for both exponential errors in (3)
there to be at most $N^{-2}$, and use $e^x-1\le2x$ at small $x$.
This conclusion includes the original Gaussian and unamputated
source scaling.

For the lower side set $u=-m$. Through $u=\beta^{-9/10}$ use
[moving decay (1)](wilson_moving_decay_dec21.md)
at **1264400992cbdf7d3942997a30422b4fb5d1245d** with
$s=u-\alpha_*g^2\ge\epsilon g^2$. Above this use
[plane endpoint (2)](wilson_plane_endpoint_dec19.md) including
its larger-mass range with $\xi=1/4$. Indeed
$\beta^{1/10}/(1+\log\beta)^6\to\infty$ and
$|\log(1-u)|\ge u$. These estimates give the sharper exponent.
On the upper side with $m\ge0$ [shifted winding (1)](wilson_shifted_winding_dec13.md)
with $c=1/640$ suffices since $\log(1+g^2/640)\ge g^2/1280$
eventually.

For the remaining upper side $m<0$ use the dual estimate with
its own small parameter $g^{2/17}$ and let
$b=m+(\alpha_*-C_0 g^{2/17})g^2$ in this paragraph only.
Thus $b\ge g^{2+2/17}$. We need spatial as well as temporal
sign changes. In [the first estimate §5](../chiral_flow_20261216/wilson/README.md)
the disjoint output forms are on contractible boxes with unit
phases removed, and their covering events are independent of
the seams. The shifted coercivity and trace estimates there
apply to perturbations of norm at most $b+g^{2+2/17}/4$ by the
last paragraph of the dual estimate. For any chosen axis
distributing a seam modulus between $(1+b)^{-N}$ and $(1+b)^N$
costs at most $b$ by the two complementary hopping projections.
The orientation at both real signs is positive for the shifted
matrix by continuation from positive mass. These are all the
axis-dependent hypotheses in [moving exclusion §4](wilson_moving_exclusion_dec15.md).
The shifted determinant is reciprocal with at most $6N^3$ root
pairs on that axis. The unshifted polynomial division there costs
$\exp(C g^2 g^{-4/17} n_S)$ for $n_S$ covered sites. Its exponent
per site is $C(g^{2/17})^{15}$, absorbed by the covering gain
$c(g^{2/17})^5$ exactly as in the dual estimate. Thus for a
single sign change from $\xi'$ to $\eta$,
$$
          |Z_\eta-Z_{\xi'}|\le C N^3(1+b)^{-N} Z_{\xi'} .
$$
This includes unshifted singular fields. Telescope at most four
times from $Z_4$. Since $\log(1+b)\ge b/2$ and
$N g^{2+2/17}/\log N\to\infty$, the upper error in (2) follows.
The signs of the inequalities follow from the positive transfer
and the parity trace in a changed axis as in
[holonomy reflection §2](wilson_holonomy_reflection_dec20.md).
Use $-\log(1-x)\le2x$ for $0\le x\le1/2$.

## 2. Necessary condition for a physical Ward signal

Take the [original physical family](../cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json)
with $3\mid N$, $N\ge36$, $\beta=4\log N$, $t=N/3$ and
$Z_N=Z_1$. Keep the point probe and entire spatial sink, both
clover placements, all spin and color components, centered
unit difference $\partial_0^c$ and both independent integrations.
For the full and electric readings $c_i,e_i$ of plane endpoint §3,
$$
 \begin{aligned}
 \widehat\delta_t/Z_N^2 &= c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P_t/Z_N^2 &=(\partial_0^c c_1)(\partial_0^c e_2)
                         -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$
Use $F_N=\max\{N^9|\widehat\delta_t|,N^{10}|P_t|\}/(Z_N^2 g^4)$.
For the full mass cap and sufficiently large required $N$,
$$
 \boxed{\displaystyle F_N>e^{-c' N g^{2+2/17}}
                        \quad\Longrightarrow\quad\text{(1)} .}      \tag{3}
$$
In fact (2) bounds $2p_-=1-Z_{\rm periodic}/Z_1$ by
$x/(1-x)$ for $x=e^{-cN g^{2+2/17}}$ outside the interval.
The ratio of the odd and even weights is at most $x/(2-3x)\le x$
eventually. Thus [balanced derivatives (6)](wilson_balanced_derivatives_dec14.md)
at order zero gives
$\|M(t+j)\|\le C e^{-c(t-1)g^{2+2/17}}$ for $j=-1,0,1$,
where $M$ is the original eight-output matrix with each field
divided by $g$. Translating the probe cancels the two $N^{-3/2}$
profile factors by the original relation in one-loop exclusion §3.
Each reading divided by $g^2$ is bounded by a fixed multiple
of the largest of these three norms. Hence
$$
              F_N\le C N^{10} e^{-2c(t-1)g^{2+2/17}}
                              \le e^{-c'N g^{2+2/17}}
$$
outside (1) for a smaller $c'>0$. In particular (3) holds for
either fixed positive floor of spatial endpoint (9).

There are regular masses on both sides to which the terminal
result applies. On each of the closed intervals
$$
 \begin{aligned}
  -2\epsilon g^2&\le m+\alpha_*g^2\le-\epsilon g^2,\\
  (C_0+1)g^{2+2/17}&\le m+\alpha_*g^2\le(C_0+2)g^{2+2/17}
 \end{aligned}
$$
at least half the length consists of centers satisfying
[Ward windows (2)](wilson_ward_windows_dec20.md)
at **1cef289b974f3b3add0790527b769e509f634032**.
Indeed both intervals lie inside its $\beta^{-501/2000}$ disk
eventually, and both half lengths exceed $N^{-1}$. Thus
$\widehat\delta_t\ne0$ and the joint log costs of the four
physical readings there are at most $C N^4\beta^{-1/500}$.
Equation (3) bounds both determinant magnitudes from above.
It gives no small upper bound on $N|P_t/\widehat\delta_t|$.
In the interval (1) the physical spin comparison and the
original tuning condition both remain open.

[Exact checks](check_wilson_moving_endpoint_dec21.py) test the
sector ratios, determinant algebra, powers and physical scaling.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
