# The logarithm in the stationary adjoint mass response

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [pole (1)–(6)](overlap_window_pole_dec25.md)
through **c3c4469d009291c460e861be22608ed0f5143570**.
Keep the same quadratic tree ket and both
orders in the mass variable $\mu$. This is
an auxiliary calculation of its gauge jets.

## 1. The cut Gaussian functional

On level $j$ take the linear gauge data of
[November Theorem 8.1, §7.3 and (8.37)](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
with the hypotheses of
[stationary §1](overlap_occupied_stationary_dec24.md).
Write $d_0,d_1$ for the lattice gradient and curl.
Let $H$ in the next equation denote the curvature
metric of that theorem. Use the completed flat
covariance on nonzero momentum $k$,
$$
           (d_1^\dagger H d_1+d_0 d_0^\dagger)^{-1}(k).            \tag{1}
$$
Its color coordinates use the inner product
$-\operatorname{Tr}(XY)/2$ and its components
act on the four bond directions. Restrict first
to $|k_3|>d$, with $0<d\le1$ in the centered
momentum cube. The letter $d$ here is the
auxiliary infrared cut of [running §1](overlap_occupied_running_dec24.md).
It is independent of the physical period.
Use a centered real Gaussian with this restricted
covariance on the cover, or take its moments by
the auxiliary period limit of pole §3.

Apply (4) of pole to the expectation of the
homogeneous quadratic term in $K$ in these
fluctuations. Write $J_j(d)$ for its real part.
This is also the result of expanding the ratio
of the integrated two-source and empty coefficients
to first order in the covariance. Indeed the
empty coefficient has zero first gauge derivative
by color invariance, also in its term linear in
$\mu$, and its quadratic term cancels from
the ratio. The stationary scalar factors obey
the same rule. A quadratic change in the
gauge chart contributes through the mean of
a color vector, zero for a covariant change.
These assertions take place in a Taylor
polynomial. The estimator does not divide by
the original vacuum on a singular stratum.

Use $M,N$ from (1) of pole and subscripts
$1,2$ on them for the homogeneous link
variations. Put $q=p+k$. The first-order
identity from pole (2), with its indicated
momentum routing, is
$$
 K_1(q,p)=M_0(q)^{-1}\{N_1(q,p)-M_1(q,p)K_0(p)\}.
$$
Consequently the negative of the quadratic
change of $K$ between the two free inverses,
denoted $R$ as in pole, is the contraction
of the following expression with (1):
$$
 \begin{aligned}
 N_0(p)^{-1}\Big\{&
        M_2(p,p)-N_2(p,p)\mathcal D(p)\\
    &-M_1(p,q)M_0(q)^{-1}
                     [M_1(q,p)-N_1(q,p)\mathcal D(p)]\Big\}.      \tag{2}
 \end{aligned}
$$
The two arguments in the direct terms have
opposite momenta, and the degree-two tensors
already include the Taylor divisor. All the
factors carry the mass dependence. The
formula follows from
$M_0 K_2=N_2-M_2 K_0-M_1 K_1$.
Only the external $N_0$ needs inversion.
For fixed $d$ and $p=t e_0$ the internal
momentum stays off the pole. Thus (2) and
its derivatives are continuous under the
momentum integral. The angular cuts preserve
pair flips and the change at zero mass
is off diagonal in chirality, so $R(0,0)=0$
as in pole §3. The lifted kernels have their
signed symmetries in the period limit. This
justifies the test at every positive cut.

## 2. Linear vertex and infrared errors

Use $r=|k|$, $\omega=k/r$ near zero.
The curl metric is analytic, uniformly
bounded with its inverse and $H(0)=1$ by
Theorem 8.1. Since $d_1^\dagger d_1+
d_0d_0^\dagger$ has scalar symbol
$4\sum_{\nu\ {\rm axes}}\sin^2(k_\nu/2)$,
(1) equals $r^{-2}1+O(r^{-1})$ and is
bounded off a fixed small ball. The constants
in these and subsequent error bounds are
uniform in $j,N$ at fixed $L$.

Use a unit color generator $X$ and
$T=-\mathrm i\operatorname{ad}X$ in the
adjoint representation. The coefficient
of a linear gauge wave in bond direction
$\nu$ in $M_1$ has value
$$
        M_{1,\nu}(0,0)=\mathrm i\gamma_\nu T/2
                     \qquad (\mu=0).                               \tag{3}
$$
Indeed the annihilator equation of pole (1)
transforms at its two endpoints by the real
adjoint action. The excitation graph and the
tree pair are covariant, with their dependence
on the occupied bands included. As in
[screening §2](overlap_occupied_screening_dec24.md),
a site gauge with momentum $u e_\nu$ gives
$$
 (1-e^{\mathrm i u})M_{1,\nu}(p+u e_\nu,p)
      =\mathrm i T M_0(p)-M_0(p+u e_\nu)\mathrm i T .
$$
Take $p=0$ and divide before $u\to0$.
The derivative of $M_0$ is that of
$\mathcal D$ at the origin since $N_0=1$
there and $\mathcal D=0$. The identity on
the cover follows directly by differentiating
the gauge action on paths, or by continuity
from the periodic wave tests. Every fixed
moment of the linear and quadratic coefficient
kernels is bounded by tree §§2–3 and the
stationary estimates. Thus the error in (3)
at $p=0,q=k$ costs $C_L r$ for either
orientation of the vertex, with first
derivatives bounded by $C_L$.

In the mass derivative and $p_0$ derivative
of (2) at zero, the direct terms after
contraction cost at most $C_L/r^2$.
In the paired term only a derivative falling
on $M_0(q)^{-1}$ can produce $r^{-4}$ after
contraction. In fact at zero mass
$$
 \begin{aligned}
    M_0(k)^{-1}&=-2\mathrm i\slashed k/r^2+O(1),\\
    \partial_\mu M_0(k)^{-1}&=4/r^2+O(r^{-1}),\\
    \partial_{k_0} M_0(k)^{-1}
             &=-2\mathrm i(\gamma_0-2\omega_0\slashed\omega)/r^2+
                    O(r^{-1}).
 \end{aligned}                                                      \tag{4}
$$
This is (3) of pole times $N_0^{-1}$ on
the right, including its derivatives.
Consequently all neglected terms are bounded
by $C_L r^{-3}$ on that ball, integrable
even at zero cut. No spin-scalar ansatz for
the interaction vertices has been imposed.
## 3. Angular contraction

Use the three generators $\mathrm i\sigma_l$
of unit norm, where $\sigma_l$ are the Pauli
matrices. Each $T_l$ has eigenvalues $0,2,-2$.
The sum of the squares commutes with the
adjoint action and has trace $24$, so
$\sum_{l\ {\rm color\ generators}}T_l^2=8\,1$.
Thus $C_A=8$. For a Clifford vector $U$,
$$
      \sum_{\nu\ {\rm bond\ directions}}
                  \gamma_\nu U\gamma_\nu=-2U,\qquad
      \sum_{\nu\ {\rm bond\ directions}}\gamma_\nu^2=4\,1
$$
by moving $U$ across the first factor.
The minus sign in (2) times the two
$\mathrm i/2$ factors of (3) gives $+1/4$.
The homogeneous contributions to the two
derivatives of $R$ under the integral are
therefore
$$
      \frac{4 C_A}{r^4}\,1,\qquad
      \frac{\mathrm i C_A}{r^4}
                     (\gamma_0-2\omega_0\slashed\omega).
$$
After (4) of pole their combined trace per
spin and color is
$$
          \frac{C_A}{r^4}\left(4-2+4\omega_0^2\right).
$$
The spherical average of $\omega_0^2$ is
$1/4$ by permutation symmetry and unit length.
On $d<r<r_0$ for a fixed small $r_0$ the
additional slab removed by $|k_3|\le d$ costs
at most $C d/r$ on each dyadic shell of radius
$r$, since its volume there is at most $C dr^3$.
The shell sum of this error is bounded. The
remaining zone and all errors of §2 cost
a bounded constant. With the zone measure
of pole §3 the coefficient is
$$
          \frac{2\pi^2}{(2\pi)^4}\,3 C_A=\frac3{\pi^2}.
$$
We have proved
$$
 \boxed{\displaystyle
       \left|J_j(d)-\frac3{\pi^2}\log(1/d)\right|\le C_L
                   \qquad (0<d\le1).}                              \tag{5}
$$
There is one open adjoint line in (2). The
Majorana half trace of the **vacuum** in
screening (1) does not multiply this response.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
