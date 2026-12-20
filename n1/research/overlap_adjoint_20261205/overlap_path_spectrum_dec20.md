# The original overlap spectral density below the inverse square root of beta

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

## 1. Physical projections

On the common event $\mathcal E$ of [translated tails (2)](overlap_path_law_dec20.md)
at **fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46** use
[the extension (5)–(7)](overlap_path_lift_dec20.md) at
**0a229df254d698163e2ac2b1491fffff452436c2**. Keep the actual
massless half overlap $D$, $A=\Gamma D$, periodic spatial spin and
antiperiodic time with $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval. Put
$$
 \ell=1+\log\beta,\qquad \alpha=\sqrt{\ell/\beta},\qquad
 \rho=\ell^{53/4}\beta^{-5/8},\quad s=\ell^{33}/\beta^{3/2},\qquad
                  \Pi_t=\mathbf1_{\{|D|\le t\}} .
$$
All complex slots are counted, including zero. We prove
$$
 \boxed{\displaystyle
         \operatorname{rank}\Pi_t\le CV(t+\rho)^4\qquad(t\ge0).}    \tag{1}
$$
For $\rho\le t\le t_0$ with $t_0$ small and fixed use
$$
       \eta_t=\ell^2\alpha/\sqrt t+\rho/t .
$$
For fixed $D_*>0$ take all centered displacements $a$ of graph
length at most $D_*/t$. Let $P(x+a,x)$ be adjoint transport
from $x$ to $x+a$ along coordinate-order runs with spin identity,
$\eta(x,a)$ the sign of temporal wrapping, and
$\Phi(z)=(2\pi)^{-4}\int_{|p|\le2} e^{\mathrm i p\cdot z}\,d^4p$.
Then
$$
 \boxed{\begin{aligned}
 \left|\frac{\operatorname{rank}\Pi_t}{Vt^4}-\frac6{\pi^2}\right|
     &\le C\left(\sqrt{\eta_t}+t^2+\frac1{Nt}\right),\\
 \frac1{Vt^4}\sum_{x\ {\rm sites}}
 \left\|\Pi_t(x+a,x)-\eta(x,a)P(x+a,x)t^4\Phi(t a)\right\|_1
     &\le C_{D_*}\left(\sqrt{\eta_t}+t^2+\frac1{Nt}\right).
 \end{aligned}}                                                      \tag{2}
$$
Here $\|\cdot\|_1$ is trace norm. Both errors tend to zero if
$t\to0$ and $\rho/t\to0$, since $\ell^4\alpha^2/\rho\to0$.
For example $t=\beta^{-3/5}$ is allowed eventually and
$t\sqrt\beta\to0$. The earlier
[local law (1)](overlap_local_spectral_law_dec13.md) at
**a8529c026a60a8b1f443ebebd73dcf1d558a10e0**
started at $(\log\beta)/\sqrt\beta$.

## 2. Comparison with the free resolvent on two different subspaces

On all free copies write $E_u=\mathbf1_{\{|A_{\rm f}|\le u\}}$,
$\Lambda=|A_{\rm f}|+t1$. For now $\rho\le t\le1$.
Use (6) of the extension, so
$$
 \widetilde A=A_{\rm f}+\Lambda^{1/2}(G+L)\Lambda^{1/2},
 \quad \|G\|\le C\ell^2\alpha/\sqrt t=o(1),\qquad
                         \|L\|_4^4\le CV\rho^4
$$
with both perturbations self-adjoint. Schatten norms are on
all copies. Set $L_>=L\mathbf1_{\{|L|>1/8\}}$. Then
$\operatorname{rank}L_>\le CV\rho^4$ and
$\|L_>\|_2\le C\sqrt V\rho^2$ by the fourth power.
Let $A'$ have $L-L_>$ in place of $L$ in this display. Use
$T(X)=t(X-\mathrm i t)^{-1}$ for self-adjoint $X$ and put
$T=T(\widetilde A)$, $T'=T(A')$, $T_{\rm f}=T(A_{\rm f})$.
The resolvent identity and the norm bound one give
$$
 \|T-T'\|_2\le C\sqrt V\rho^2,\qquad
        \|\Lambda^{1/2}(A'-\mathrm i t)^{-1}\Lambda^{1/2}\|\le 2 .
$$
Indeed the first difference has rank at most $\operatorname{rank}L_>$.
For the second, the free inverse between the same weights
has norm at most $\sqrt2$ by the scalar inequality
$(|x|+t)/|x-\mathrm i t|\le\sqrt2$. The perturbation in
the weighted matrix has norm at most $1/4$ eventually, so
$\sqrt2/(1-\sqrt2/4)\le 3$ and in fact
$\sqrt2/(1-\sqrt2(1/8+\|G\|))\le2$ eventually.

For any rank $n$ orthogonal projection $P$ on the copies
and for the free band we obtain separately
$$
 \begin{aligned}
 \|(T-T_{\rm f})P\|_2
     &\le C\left(\sqrt V\rho^2+
                \frac{\ell^2\alpha}{\sqrt t}\sqrt n
                          +V^{1/4}\rho\, n^{1/4}\right),\\
 \|(T-T_{\rm f})E_{2t}\|_2
     &\le C\sqrt{Vt^4}\,\eta_t .
 \end{aligned}                                                       \tag{3}
$$
For the first estimate expand $T'-T_{\rm f}$ with the perturbation
$G+L-L_>$ between
$\sqrt t(A'-\mathrm i t)^{-1}\Lambda^{1/2}$ and
$\sqrt t\,\Lambda^{1/2}(A_{\rm f}-\mathrm i t)^{-1}P$ and a
minus sign. Both norms are bounded and the last factor has
Schatten four norm at most $C n^{1/4}$. Use Schatten Hölder.
For the second estimate use instead
$$
 \|(T'-T_{\rm f})E_{2t}\|_2
 \le \frac C{\sqrt t}
 \|\Lambda^{-1/2}(\widetilde A-A_{\rm f})E_{2t}\|_2+C\|L_>\|_2 .
$$
Here the free inverse preserves $E_{2t}$ and has norm at most
$1/t$. The deleted term uses the two weighted resolvents.
Apply the last line of extension (6) and $\rho^2\le t\rho$.
Using the first estimate with the rank of the whole free band
would introduce the number of copies.

## 3. Counting on the physical subspace

Take $P=F^\dagger\Pi_t F$, a projection since $FF^\dagger=1$.
Its rank is $n=\operatorname{rank}\Pi_t$ and its range reduces
$\widetilde A$ by (5) of the extension. For real spectral values
$x,y$ one has
$$
       |T(x)-T(y)|=
       \frac{t|x-y|}{\sqrt{x^2+t^2}\sqrt{y^2+t^2}} .
$$
For $|x|\le t$, $|y|\ge (1+\theta)t$, $0<\theta\le1$, this
is at least $c\theta$. The same bound holds for $|x|\ge t$,
$|y|\le(1-\theta)t$. Thus in the two spectral bases the
Hilbert–Schmidt sum for the resolvent difference controls the
sum of squared overlaps across these bands with factor
$C/\theta^2$.

Start at $\theta=1$ in the first comparison. The low free
part has
$$
 \|E_{2t}P\|_2^2\le\operatorname{Tr} F E_{2t} F^\dagger\le CVt^4 ,
$$
since the diagonal of $E_{2t}$ is scalar on **all** copies
and $F(x)F(x)^\dagger=1_3$ on color at each site. For the
complement use (3), giving
$$
 \sqrt n\le C\left(\sqrt{Vt^4}+
       \frac{\ell^2\alpha}{\sqrt t}\sqrt n+V^{1/4}\rho\,n^{1/4}\right).
$$
Absorb the middle term and use Young's inequality on the last,
with $\rho\le t$. This proves (1) in this range. Use monotonicity
at $t=\rho$ below it and the dimension $12V$ above one.

Now both right sides of (3) are at most $C\sqrt{Vt^4}\eta_t$.
With the same spectral comparison and
$F\widetilde A=A F$ one gets
$$
 \begin{aligned}
 \|(1-E_{(1+\theta)t})F^\dagger\Pi_t\|_2
          &\le C\sqrt{Vt^4}\eta_t/\theta ,\\
 \|(1-\Pi_t)F E_{(1-\theta)t}\|_2
          &\le C\sqrt{Vt^4}\eta_t/\theta .
 \end{aligned}                                                       \tag{4}
$$
For the second line the physical output projection pulls back
into the spectral subspace $|\widetilde A|>t$, so the free-band
estimate of (3) suffices even if the complement has small spectrum.

## 4. The full trace norm and local tests

Let $Q_u=F E_u F^\dagger$. In the range of (2), by the
[free grid calculation §2](overlap_local_spectral_law_dec13.md)
and the exact row identity,
$$
 \begin{aligned}
 \operatorname{Tr}Q_t
      &=12V G_t(0),\qquad
 G_t(a)=\frac1V\sum_{\substack{p:\,|D_{\rm f}(p)|\le t\\
                                 \rm thermal\ momenta}}e^{\mathrm i p\cdot a},\\
 |G_t(a)-t^4\Phi(t a)|&\le C_{D_*}t^4(t^2+(Nt)^{-1}),\\
 \operatorname{Tr}(Q_{(1+\theta)t}-Q_{(1-\theta)t})
            &\le C Vt^4(\theta+t^2+(Nt)^{-1})
                       \qquad(0<\theta\le1/2).
 \end{aligned}
$$
Indeed the free momentum set is between balls of radii
$2t(1\pm Ct^2)$ and the mesh contributes a radial error $C/N$.
Write $\Pi_t-Q_t=\Pi_t(1-Q_t)-(1-\Pi_t)Q_t$. In the first
term use $Q_{(1+\theta)t}$ and in the second $Q_{(1-\theta)t}$,
charging the intervening positive differences by their traces.
For the first remaining term use its rank at most $n$ and
the first line of (4). For the second use its two factors
$(1-\Pi_t)F E_{(1-\theta)t}$ and $E_{(1-\theta)t} F^\dagger$
in the Hilbert–Schmidt norm. Thus
$$
       \|\Pi_t-Q_t\|_1
          \le C Vt^4\big(\eta_t/\theta+\theta+t^2+(Nt)^{-1}\big).
$$
Choose $\theta=\sqrt{\eta_t}$ when at most $1/2$, otherwise
use (1) and the trace of $Q_t$. Taking traces gives (2) since
$12\Phi(0)=6/\pi^2$.

The sum of block trace norms at any fixed displacement is
at most the trace norm of the whole matrix, by testing with
that shift times independent block contractions. The kernel
of $Q_t$ on this displacement is
$\eta(x,a) G_t(a) F(x+a)F(x)^\dagger$. To replace the row product
by $P(x+a,x)$ apply [color rows (1)](overlap_path_rows_dec20.md)
to at most four consecutive runs and telescope in order.
Their lengths are at most $D_*/t\le R$ eventually. The site
mean trace norm error of the product is bounded by
$C_{D_*}(\ell\alpha/\sqrt t+\ell^2\epsilon/t)\le C_{D_*}\eta_t$
using finite physical spin and color dimension. This proves (2).

The same estimates hold after expectation under each actual
probability of translated tails §2, including the normalized
massless terminal top. On the exception the rank and the summed
block norms cost at most $CV$, so its normalized price is at most
$C t^{-4}e^{-cVs}$ for (2), absorbed by the stated error.
The deletion estimates there are in original vacuum units and
hold also on saturated strata. At the physical height $1/N$,
(1) still allows $C V\rho^4$ slots and gives no uniform inverse
moment there.

[Exact checks](check_overlap_path_spectrum_dec20.py) cover spectral
separation, compression at growing multiplicity, trace leakage,
the fourth-power split and scales.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
