# The quartic logarithm and its finite part on the thermal holonomy tube

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, C14 and C18. Human operator Li Botao.
OpenAI Codex GPT-6 `/root/thermal`. Input main
`125b45d224da4b2048b0c9db72365ae645ed1376`, 16 December 2026.

## The coefficient in the actual half-overlap convention

Write $d=1/N$, $N=32\cdot3^i$, and count each squared singular
value $v$ once per quartet, with $w=1-v$. Keep the original
massless vacuum $p_0$ and form the undivided polynomial

$$
 P_N(y)=\prod_{v}\left[v+y\frac{d^4 w^2}{v+d^2 w}\right].
$$

The gauge field is implicit. At $v=0$ the factor is $y d^2$.
For $v>0$ its ratio to $v$ is $1+y a_N(N\sqrt v)$ with
$a_N(u)=(1-u^2/N^2)^2/[u^2(u^2+1-u^2/N^2)]$.

For the free field, or with the numerator and denominator integrated
over the full marked ball at each allowed transverse configuration
of [the tube theorem, §1](../../overlap_adjoint_20261205/overlap_tube_marks_dec16.md)
(`f0f9c9e48a9099aee83dfe73be4a3d8619059643`), write
$Q_N(y)$ for the resulting ratio to the massless vacuum.
For every fixed $R>0$ and all $0\le y\le R$,

$$
 \left|\log Q_N(y)-\frac{6}{\pi^2}y\log N\right|\le C_R y .       \tag{1}
$$

This also holds for a common positive-measure transverse subset.
The constants may depend on the fixed tube parameters. At fixed
$z=1/2$, $y=z^2$ gives growth between two positive constants times
$N^{3/(2\pi^2)}$. For $z=1/(2+\log N)$,

$$
 \left|\log Q_N(z^2)-\frac{6}{\pi^2\log N}\right|
 \le\frac C{(\log N)^2}.
$$

More generally for bounded $z\ge0$, uniform boundedness of this ratio
is equivalent to boundedness of $z^2\log N$. The variable $z$ weights
the auxiliary comparison. Identification with an interacting running
source needs separate matching.

## Free finite part

Use [the donor half-overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L49-L63)
and [the free anchor §§1–2](../../overlap_adjoint_20261205/free_anchor.md)
(`a6630ce6ec7a0ac0f3a639699374b2165152c787`).
At momentum $p=2\pi n/N$ in the principal cube, the label $n$
runs in $\mathbb Z^3\times(\mathbb Z+1/2)$. There are three
adjoint quartets per momentum. With $B=3-\sum_\mu\cos p_\mu$,

$$
 v(p)=\frac12\left(1+\frac{B}{\sqrt{B^2+\sum_\mu\sin^2 p_\mu}}\right).
$$

The denominator is at least one. Only the origin has $v=0$,
and $|v(p)-|p|^2/4|\le C|p|^4$ by Taylor's formula. Thus
$u=N\sqrt v\ge c|n|$ and $|u-\pi|n||\le C|n|^3/N^2$.
The exact split

$$
 a_N(u)=N^{-4}\frac{w^2}{v^2}-\frac{w^3}{u^4(u^2+w)}
$$

isolates a summable second term bounded by $C|n|^{-6}$.
For the first term the function

$$
 g(p)=\frac{(1-v(p))^2}{v(p)^2}
       -16\,\mathbf1_{\{|p|<1\}}|p|^{-4}
$$

is bounded by $C|p|^{-2}$ around zero. Its grid averages converge
to its integral with measure $d^4p/(2\pi)^4$. Indeed the part
$|p|<\delta$ costs at most $C\delta^2$ by summing dyadic shells,
and elsewhere ordinary Riemann convergence applies.

Let $L$ denote the limit of
$\sum_{|n|<T}|n|^{-4}-2\pi^2\log T$ on the shifted infinite grid.
It exists because unit cubes centered at the labels bound the count
through $T\ge1$ between the volumes of balls of radii $T-1,T+1$.
In partial summation the count error is at most $CT^3$, giving
an integrable tail bounded by $C\int_T^\infty r^{-2}dr$ and
a boundary error at most $C/T$. The volume term gives the sphere
area $2\pi^2$. Applying this at $T=N/(2\pi)$ proves

$$
 \lim_{N\to\infty}\left(\sum_v a_N(N\sqrt v)-\frac6{\pi^2}\log N\right)
 =c_* =
 3\left[\int_{[-\pi,\pi]^4}g(p)\frac{d^4p}{(2\pi)^4}
 +\frac{L-2\pi^2\log(2\pi)}{\pi^4}
 -\sum_n\frac1{(\pi|n|)^4((\pi|n|)^2+1)}\right].                \tag{2}
$$

With $a(n)=1/[(\pi|n|)^2((\pi|n|)^2+1)]$ define

$$
 F(y)=e^{c_*y}\prod_n\left[(1+y a(n))e^{-y a(n)}\right]^3.
$$

For the norm $\|f\|_R=\sum_j R^j|[y^j]f|$, the free
$e^{-6y\log N/\pi^2}Q_N(y)$ converges to $F$ for every fixed
$R$. Indeed $\|(1+y a)e^{-y a}-1\|_R\le (Ra)^2e^{Ra}$
for $a\ge0$, and the finite-grid values of $a_N$ are bounded by
$C|n|^{-4}$. The tail is summable after squaring. Use pointwise
convergence on the remaining finite set and (2) for the exponential.

## Transfer through resonances

Keep all twelve marked Pauli coordinates $|H|\le A$,
links $\exp(iH_\mu/N)\exp Y_e$, one marked $Y_e=0$ in each
direction and $\|Y_e\|\le M/N^2$ elsewhere, for fixed $A,M>0$.
Use periodic gauge and spatial spin, antiperiodic time, positive
Majorana orientation, smooth collar and $\beta/\log N$ in a
fixed compact positive interval. Along $(H,Y)\mapsto(tH,tY)$,
$0\le t\le1$, every plaquette differs from identity by at most
$C_{A,M}/N^2$ by the constant-link commutator and four transverse
perturbations. The [collar gap](../../overlap_adjoint_20261205/gauge_weight.md)
therefore persists for large $N$. The integer index is continuous
and equal to zero at free links. Thus the paired chiral kernels
have equal even dimensions, and the other real endpoint has a
multiple of four coordinates by subtraction, using
[the paired spectrum](../../overlap_adjoint_20261205/spectral_mass.md).
This proves quartet counting here without an index hypothesis on
the rest of the gauge field space. Denote the original marked
Haar and gauge integral by $\int d\mu_\beta(H\mid Y)$ and
the integral of $p_0$ by $Z_0(Y)$. We claim

$$
 \sup_Y\frac1{Z_0(Y)}\int
 \left\|e^{-6y\log N/\pi^2}P_N(y)-p_0 F(y)\right\|_R
       d\mu_\beta(H\mid Y)\longrightarrow0.                       \tag{3}
$$

Here are the estimates needed from the tube theorem §§2–4.
The ordered $u_l=N\sqrt{v_l}$ differ from the free list by at
most $C_{A,M}(|H|+1/N)$, using §3 on its inner ball and the
bounded shift of §2 outside that fixed radius. Beyond a fixed number $J$ of initial
quartets both lists have $u_l\ge c>0$, with at most
$C(1+t)^4$ entries below $t$. The first $J$ have $u_l\le C$.
For $c\le u\le N$ differentiation gives $|a_N'(u)|\le C_c u^{-5}$
using $|(1-u^2/N^2)'|\le2/u$. The sum of absolute differences of
the two lists of $a_N$ beyond $J$ is therefore bounded by
$C(|H|+1/N)$, by summing $C/t$ over doubled bands $[t,2t)$.
The first finitely many bands use the common lower bound.

For the factors beyond $J$, extract the exponential of
$y(\sum_{l>J}a_N(u_l)-6\log N/\pi^2)$. Its norm is bounded
by (2) and the last comparison. The remaining product has
bounded norm by the same square summability as in the free proof.
Keep the first $J$ factors undivided, each with norm at most
$C_R N^{-2}$. In the notation of the tube theorem §2, choose
$J=m/4$ from its soft dimension $m$. Its exterior determinant
bound on $\prod_{l>J} v_l$ and its hard determinant estimate give

$$
 \|e^{-6y\log N/\pi^2}P_N(y)\|_R
    \le C_R p(1)\exp[-c(H)\log N]
$$

with $p(1)$ the free vacuum and $c(H)$ the nonnegative curvature
coefficient there. Thus exact zero modes remain included.
By the Haar estimates of §4 there, the normalized cost outside
any fixed sufficiently small ball $|H|\le\delta$ is at most
$C_{R,\delta}/\log\log N$, including the $p_0F$ term.

Inside that ball the full gap is at least $c/N$. We may take
$J=0$ in the product comparison. The norm difference between the
two renormalized products after dividing by their own vacua
is at most $C_R(|H|+1/N)$. For the exponential this follows from
the difference of sums. For the remaining factors use the bounded
derivative $-y^2 a e^{-ya}$ on the bounded interval of $a$ and
telescope using bounded subproducts. Integrate with $p_0$ and
use the first moment of $|H|$ from §4 there, bounded in vacuum
units by $C/\log\log N$. Free convergence proves (3).

Finally $F(y)>0$ for $0\le y\le R$ by the convergent product.
Norm convergence at radius $R+1$ controls first derivatives
uniformly on this interval. The renormalized ratio starts at
one, is uniformly bounded below for large $N$, and has bounded
derivative, proving (1) by integrating its logarithmic derivative.

## Reproduction

Run `python3 -I -B n1/research/chiral_flow_20261216/thermal/check_thermal.py`
with NumPy. The table gives rounded binary64 sums over the full
free momentum grid, including a check at the initial side 32.
Seven ungrouped comparisons passed at relative tolerance
$2\cdot10^{-12}$ and absolute tolerance $2\cdot10^{-14}$.

| $N$ | $\sum a_N$ | Difference from $6\log N/\pi^2$ | $\log Q_N(1/4)$ | $\log Q_N((2+\log N)^{-2})$ |
|---:|---:|---:|---:|---:|
| 32 | 1.7402292541 | −0.3666855290 | 0.4325062863 | 0.0582052924 |
| 96 | 2.4005955101 | −0.3741954578 | 0.5975818827 | 0.0556878345 |
| 288 | 3.0673799172 | −0.3752872354 | 0.7642761619 | 0.0522244087 |

The numerical test evaluates free links. The proof of (3) is
analytic and relies on the cited tube estimates. The complementary
gauge fields still need control in the original vacuum units.
