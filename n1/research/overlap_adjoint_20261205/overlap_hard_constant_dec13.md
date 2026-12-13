# The finite hard-cut term and the probability of distinct high quartets

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. The subtracted hard kernel

Keep [the hard spectrum (1)–(4)](overlap_hard_spectrum_dec13.md)
**7a92fa3145b3402757990191a854f5bec280cafb** and [the logarithmic subtraction (1)–(3)](overlap_logarithmic_finite_part_dec13.md)
**4ad3e86fccb716f56769eb9e0758be0626cf0be3**. Use the original thermal adjoint half overlap
with positive Majorana exponent, smooth gauge collar,
periodic links and spatial spin, antiperiodic time.
Thus $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ belongs to a
compact positive interval, $u_0=\sqrt{\log\beta/\beta}$,
$q=(\log\beta)/\sqrt\beta$. Take $u_0\le h\le t_0/2$
with the fixed small $t_0$ of the hard spectrum.
Write $B(z)$ for the scalar lattice coefficient in
logarithmic subtraction (1), and $\gamma$ for Euler's
constant. Let $\Phi(y)$ be the average of
$e^{\mathrm i y\omega_1}$ over the unit three-sphere
with rotation invariant probability. In the local
bound of hard spectrum (4), replace the scalar free
coefficient $G_h^>(z)$ by

$$
 B(z)+\frac1{\pi^2}\int_{h^2}^\infty
          \Phi(2\sqrt u |z|)(1+u)e^{-u}\,\frac{du}u .                \tag{1}
$$

This adds at most $C[h^2+(Nh)^{-1}]$ to the error,
uniformly over centered displacements. In particular
for the sum of squared high odds we obtain

$$
 \boxed{\displaystyle
 \left|\frac{S_2(h)}V-\frac6{\pi^2}\log(1/h)
                       -3B(0)-\frac{3(1-\gamma)}{\pi^2}\right|
                  \le C[u_0/h+h^2+(Nh)^{-1}].}                     \tag{2}
$$

Both statements hold on the common event and in
mean absolute error in the sea, coefficient and
massless terminal laws specified in hard spectrum §1.

To prove the free replacement use $s(p)=|D_{\rm f}(p)|$
on the centered cube and
$F_0(p)=(s(p)^{-2}-1)^2$ off the origin, as in
logarithmic subtraction (1). The function sampled
on the thermal grid is $F_0\mathbf1_{s>h}$, assigned
zero on the excluded region. Its step function on
centered grid cells differs in $L^1$ by at most
$C/(Nh)$ from this function. Indeed cells meeting
the jump have total volume at most $C h^3/N$ by
the radial derivative in [kinetic spectrum §2](overlap_kinetic_spectrum_dec13.md)
**dfae51d569e0885d108758286462073bf21f7a45**, and values there cost $C h^{-4}$.
Outside these cells integrate the derivative majorant
$C|p|^{-5}$ over $|p|\ge c h$ and multiply by $C/N$,
using $Nh\to\infty$ and periodic faces.
The continuum coefficient at $z\ne0$ is at most
$C/(h|z|)$ by integration by parts. The boundary term
at $s=h$ before division by the largest component of
$z$ is at most $C h^3 h^{-4}$ since the inverse radial
parameterization has bounded derivative and the angular
gradient of the radius is $O(h)$ by the analytic symbol.
Thus removing the product of sinc factors of logarithmic
subtraction §3 costs at most another $C/(Nh)$, including
$z=0$ where the product equals one.

In the continuum coefficient subtract the combined
integrand defining $B(z)$. The missing part of that
integrand on $s\le h$ costs at most $C h^2$ by its
$C(1+|p|^{-2})$ bound. Restoring the shifted $M_0$
terms for nonzero reciprocal vectors on this same
region costs $C h^4$ by the Gaussian bound there.
For the central $M_0$ term replace the condition $s>h$
by $|p|>2h$. Its difference lies at radii
$2h+O(h^3)$ by $s(p)=|p|/2+O(|p|^3)$ and costs
$C h^3 h^3 h^{-4}=C h^2$. Now unfold the reciprocal
sum to $\mathbb R^4$, using integer $z$. With
$u=|p|^2/4$, the radial measure including $(2\pi)^{-4}$
is $u\,du/\pi^2$ and $M_0=(1+u)e^{-u}/u^2$.
This proves (1). At zero displacement the integral
before division by $\pi^2$ is

$$
       \int_{h^2}^\infty e^{-u}\frac{du}u+e^{-h^2}
                    =2\log(1/h)+1-\gamma+O(h^2).
$$

Use the trace line of hard spectrum (4) to get (2).
The extra one comes from the hard boundary.

## 2. The physical count and its multiplicative constant

Use [distinct high quartets (2),(4)–(6)](overlap_distinct_quartets_dec13.md)
**b4683fc32c0db5bd7b78b2511f1c6020125dda5c** at $h=q$.
Thus $S_1$ and $S_2$ sum the odds $w_i=(1-v_i)/v_i$
and their squares on $v_i>q^2$ once per quartet of
squared singular value $v_i$, taking zero weights
otherwise. Keep $\alpha_N$ the free sum of massless
odds per volume, $b=N/32$, $x_b=2/(b+1)$,
$K=\lfloor V\alpha_N x_b^2\rfloor$ and
$\varepsilon=(\log\beta)^3/\beta$. Put

$$
       C_* = 3 B(0)+3(1-\gamma)/\pi^2.
$$

For the elementary symmetric sum $e_K(w)$,
the probability of no repetition in $K$ independent
draws with weights $w_i/S_1$ satisfies

$$
 \boxed{\displaystyle
     q^{-3\cdot64^4/\pi^2}\frac{K!\,e_K(w)}{S_1^K}
       =\exp[-64^4 C_*/2]\,[1+O((\log\beta)^{-1/2})].}             \tag{3}
$$

Use the intersection of the events of distinct high
quartets and (2). Then $S_1/V=\alpha_N+O(\varepsilon)$,
$0<c\le\alpha_N\le C$. By (2) and $Vx_b^4=(64b/(b+1))^4$,

$$
       \binom K2\frac{S_2}{S_1^2}
        =\frac{64^4}2\left[\frac6{\pi^2}\log(1/q)+C_*\right]
                            +O((\log\beta)^{-1/2}).                 \tag{4}
$$

Indeed $(\varepsilon+1/b)\log(1/q)$ and $q^2+(Nq)^{-1}$
are smaller than the displayed error, and
$u_0/q=(\log\beta)^{-1/2}$. The logarithm of the
no-repetition probability differs from the negative
of (4) by at most $C/(\sqrt V q^2)$ by distinct high
quartets (4), proving (3). Assigning the probability
zero for $S_1=0$, (3) holds also in mean absolute
error under the specified laws. The exceptional
probability on the intersection is exponentially small
by the original events in [rectangle moments §1](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8** and distinct high quartets §1, with the
terminal transfer as in rectangle moments. It absorbs
the fixed power of $1/q$ in (3).

## 3. Only the first sum is needed for vanishing errors

Keep [the physical single-count law §§1–2](overlap_single_count_dec13.md)
**dd634aa66963605fcc98ab3f9f528c26b4c78c89**, the same $K$, the
terminal rows $Q_b$ of rank $r=12\cdot32^4$, $d=r/4$,
$R=r/2$, $s_b=(1+b^{-1})/2$ and
$T_b=s_b^R H_U(1,0)$. Keep its original coefficient
law $\pi_K$, low threshold there denoted by $h$ with
$c_0/b\le h\le q$, event $\mathcal A$ of no mark in
$h^2<v_i\le q^2$ and $l\le d$ marks at $v_i\le h^2$,
and actual acceptance $Y_l$. Replace its weight $W$
by $W_1$ given by clipping $K\log(V\alpha_N/S_1)$
to $[-K\sqrt\varepsilon,K\sqrt\varepsilon]$ and
exponentiating, taking the upper endpoint for $S_1=0$.
Write $\rho_1$ for the normalized law with density
$\mathbf1_{\mathcal A} W_1$ relative to $\pi_K$.
Then with $Z_0$ the massless vacuum,

$$
 \boxed{\displaystyle
 \left|\log\frac{\int T_b\,d\mu_\beta}{s_b^R Z_0}
       +\log\Pr_{\rho_1}(l=0\mid{\rm accepted})\right|
        \le C_r[(\log\beta)^{-1/2}+x_b/h].}                         \tag{5}
$$

The accepted gauge law differs in total variation
from the top law by at most $C_{r,c_0}$ times the
same bracket. The law at $l=0$ differs from the vacuum
by at most $C_r(\log\beta)^{-1/2}$.

To see this, multiply $W_1$ by the exponential of
the deterministic main term in (4). On the common
event neither logarithm is clipped for large $N$
by the estimate on $S_1$. This multiple of $W_1$
has ratio $1+O((\log\beta)^{-1/2})$ to $W$ by (4).
On the exceptional set of probability at most
$2e^{-c V\beta^{-1-1/440}}$, the estimates for
$M_j(f),I_j(f)$ in single count §2 still absorb both
weights in the same original vacuum units. In fact
the log of the upper bound there for $P_{2a}/Z_0$,
$a\le K$, is at most

$$
  2K\log(1/x_b)+C V(x_b^2+x_b/\beta+\beta^{-221/220})
                     =o(V\beta^{-1-1/440}),
$$

and the extra log factors cost at most
$K\sqrt\varepsilon+C\log(1/q)=o(V\beta^{-1-1/440})$.
Use the exceptional estimate under $\pi_K$ before
conditioning for $M_j$, and under $\pi_j$ for $I_j$.
This proves single count (2) with the rescaled $W_1$,
relative error $C_r(\log\beta)^{-1/2}$ and absolute
error $\exp(-c'V\beta^{-1-1/440})$. The zero outcome
has target mass one, and the total accepted target
mass is at least one in those units. Thus summing
with the actual $Y_j$, dividing and using the same
$e^{\pm r x_b/(2h)}$ comparison proves (5) and both
gauge statements. The common deterministic factor
cancels from all normalized laws. The lower bound on
conditional success needed at zero mass is still open.

[Exact checks](check_overlap_hard_constant_dec13.py)
test the heat subtraction, physical count prefactor,
collision expansion and acceptance after rescaling.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
