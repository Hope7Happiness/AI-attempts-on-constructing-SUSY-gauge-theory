# Sharp spectral projections and the fourth inverse above a hard threshold

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. The full rank and all displacements

Use the notation of [kinetic spectrum §§1–2](overlap_kinetic_spectrum_dec13.md)
**dfae51d569e0885d108758286462073bf21f7a45**. Thus $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ lies in a compact positive interval and
$u_0=\sqrt{\log\beta/\beta}$. Keep the thermal adjoint
half overlap $D$, periodic links and spatial spin,
antiperiodic time, smooth gauge collar and positive
Majorana exponent. Use $A=\mathrm{chir}\,D$, $B=A^2$,
$\Pi_t=\mathbf1_{\{|A|\le t\}}$ and write $G_t(z)$ for
the scalar thermal Fourier coefficient of the free
projection on the grid at centered displacement $z$.
Write $\eta$ for the seam sign and $P$ for the ordered
adjoint transport times spin identity.

Use the exact multiplication $F$ of
[smooth comparison §§1–2](overlap_smooth_comparison_dec13.md)
**9b8bbe1a05da673b9970fdedb3d1eff6c04439f8**, with $FF^\dagger=1$.
The free operators $A_{\rm f},B_{\rm f},\Pi_{t,\rm f}$
act on every copy. For $u_0\le t\le t_0$ with fixed
small $t_0$, put $\alpha=u_0/t$. We prove

$$
 \boxed{\begin{aligned}
 &\left|\frac{\operatorname{rank}\Pi_t}V-12G_t(0)\right|
                                      \le C t^4\alpha,\\
 &\frac1V\|\Pi_t-F\Pi_{t,\rm f}F^\dagger\|_1
       +\sup_z\frac1V\sum_{x\ {\rm sites}}
   \|\Pi_t(x+z,x)-\eta(x,z)P(x+z,x)G_t(z)\|_1
                           \le C t^4\alpha\log(2/\alpha).
 \end{aligned}}                                                     \tag{1}
$$

The norm sums the singular values on the indicated
space. In particular dividing the rank by $Vt^4$
gives $6/\pi^2$ with absolute error at most
$C[\alpha+t^2+(Nt)^{-1}]$ by kinetic spectrum §2.
The weaker power in that proof was $\alpha^{1/3}$.

Bounds here and below hold on the common event
of smooth comparison and in mean absolute error
under every original sea at mass in $[0,1]$,
coefficient law through $j_{\rm f}(1/2)$ and the
massless terminal top in its own normalization,
with suprema over displacements inside the mean.

## 2. Leakage from a free spectral shell

In signed eigenbases with physical eigenvalue $a$
and free eigenvalue $b$, put $R=AF-F A_{\rm f}$.
The corresponding matrix entry of $R$ is that of
$F$ times $a-b$. Write $J=\Pi_t$, $E=\Pi_{t,\rm f}$.
By [momentum trace (2)](overlap_momentum_trace_dec13.md)
**91f4a6c1681606ccdc75c2fa8e0da525261d2b0c** and the row identity,

$$
 \begin{aligned}
 \operatorname{Tr}(F E F^\dagger)&=12 V G_t(0),\\
 \operatorname{rank}J-12V G_t(0)
              &=\|J F(1-E)\|_{\rm HS}^2
                         -\|(1-J)F E\|_{\rm HS}^2,\\
 J-F E F^\dagger&=[J F(1-E)-(1-J)F E]F^\dagger .
 \end{aligned}                                                       \tag{2}
$$

For $|b|\le2t$ partition the free spectrum inside
and outside $E$ separately. Use the central strip
$||b|-t|\le\alpha t$, then strips
$\rho t<||b|-t|\le2\rho t$ for $\rho=\alpha,2\alpha,\ldots$
while $\rho<1$. Truncate to $|b|\le2t$ throughout
and use $\rho=\alpha$ as the width label also on
the central strip. Each of these free projections $H$
contains all copies and full spin and color at every
momentum it selects, since $|A_{\rm f}|$ is scalar
there. The shell count of kinetic spectrum §2 and
$1/(Nt)\le\alpha$ imply

$$
 \|FH\|_{\rm HS}^2\le C V t^4\rho,\qquad
          \|RH\|_{\rm HS}^2\le C V t^4\rho\, u_0^2 .
$$

These use the per-momentum bounds including the
sum over copies. For $H\le E$ put $Q=1-J$, and for
$H\le1-E$ put $Q=J$. Then

$$
              \|Q F H\|_{\rm HS}^2
                         \le C V t^4\alpha^2/\rho.                   \tag{3}
$$

Indeed use the full $FH$ bound on the central strip,
and $|a-b|\ge||a|-|b||\ge\rho t$ on the other pairs.
Multiplying $Q F H$ by $H F^\dagger$ costs at most
$C V t^4\alpha$ in trace norm by the product of
Hilbert–Schmidt norms. Each successive strip costs
a geometric factor less in (3), whereas the trace
norm estimate uses at most $C\log(2/\alpha)$ strips.

For the remaining free projection $H$ on $|b|>2t$
we have $|a-b|\ge|b|/2$ on the rows of $J$.
By [all ranks (1) and §4](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**,

$$
 \|J F H\|_{\rm HS}^2
 \le 4\|J R A_{\rm f}^{-1}\|_{\rm HS}^2
 \le C u_0^2\sqrt{V\operatorname{rank}J}
 \le C Vt^4\alpha^2 .
$$

Multiplication by $F^\dagger$ is contractive and
$\sqrt{\operatorname{rank}J}\le C\sqrt V t^2$ converts
the Hilbert–Schmidt estimate to the required trace
norm. In (2) sum the squares over orthogonal input
strips for the rank, and sum the trace norms for the
matrix difference. This proves the rank and full
matrix conclusions in (1).

For the local conclusion, smooth comparison §4
bounds the sum along any displacement by the
matrix trace norm. Replacing $F(x+z)F(x)^\dagger$
in the comparison block by $P(x+z,x)$ costs at most
$C u_0 |z|_1 |G_t(z)|$ in site mean with $|z|_1$
the graph length. The free bound
$|G_t(z)|\le C t^4/(1+t|z|_1)$ from kinetic spectrum
(2) finishes the proof of (1).

## 3. Keeping the finite part in the fourth inverse

For $u_0\le h\le t_0/2$ define $f(s)=(s^{-2}-1)^2$
at positive $s$ and

$$
 H_h=\mathbf1_{\{|A|>h\}} f(|A|),\qquad
 G_h^{>}(z)=\frac1V\sum_{\substack{p\ {\rm thermal\ grid}\\
                               |D_{\rm f}(p)|>h}}
                    e^{\mathrm i p\cdot z} f(|D_{\rm f}(p)|).
$$

The first function is zero through $h$, including
at zero. Let $v_i$ be the eigenvalues of $B$ once
per quartet, $S_2(h)=\sum_{v_i>h^2,\ {\rm quartets}}
[(1-v_i)/v_i]^2=\operatorname{Tr}H_h/4$.
Then

$$
 \boxed{\begin{aligned}
 |S_2(h)/V-3G_h^{>}(0)|&\le C u_0/h,\\
 \sup_z\frac1V\sum_{x\ {\rm sites}}
       \|H_h(x+z,x)-\eta(x,z)P(x+z,x)G_h^{>}(z)\|_1
                       &\le C (u_0/h)\log(2h/u_0).
 \end{aligned}}                                                      \tag{4}
$$

Take a fixed smooth scalar cutoff on the squared
variable equal to one through $(t_0/2)^2$ and
vanishing from $t_0^2$ onward. Write $g(s)$ for $f(s)$
times this cutoff at $s^2$. Then $f-g$ is a smooth
function of $s^2$ extended by zero at the origin.
Its full kernel and trace errors are $C u_0,C u_0^2$
respectively by smooth comparison (2), taking its
starting scale equal to one. The remaining matrix is

$$
      -g(h)\Pi_h-\int_h^{t_0} g'(s)\Pi_s\,ds .
$$

This follows by evaluation on every eigenvalue, with
zero also for equality at $h$. The free scalar kernel
has the same expression with $G_s(z)$.
Use $|g(h)|\le C h^{-4}$, $|g'(s)|\le C s^{-5}$.
In (1) the integral of the trace error costs
$C u_0\int_h^{t_0}s^{-2}ds\le C u_0/h$, and for
the local error the additional logarithm costs at most

$$
       C u_0\int_h^\infty s^{-2}\log(2s/u_0)\,ds
              = C (u_0/h)[1+\log(2h/u_0)] .
$$

Include the boundary terms to obtain (4).
On the exceptional set the left sides of (1),(4)
cost $C,C h^{-4}$ respectively. The failure bound
of all ranks §4 absorbs both costs in the stated
means. Nothing here estimates inverse moments on
the removed spectral interval.

[Exact checks](check_overlap_hard_spectrum_dec13.py)
verify the signed leakage, copies, strip sums and
the hard boundary terms including thresholds with ties.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
