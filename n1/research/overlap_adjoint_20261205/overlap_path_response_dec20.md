# Physical mass response and erasing marks without a success condition

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

## 1. Isolating the infrared part of the original pressure

Use [the physical spectrum (1)–(2)](overlap_path_spectrum_dec20.md)
at **aa0855ff0e20a981e18d6873c7d55e39a58c3b49** together with
[threshold erasure (1)–(4)](overlap_threshold_erasure_dec13.md)
at **083a362f8c4f933036ea6ee19d6d660ff4b95c06**.
Use $N=32\cdot3^i$, $V=N^4$, $\ell=1+\log\beta$,
$\beta/\log N$ in a fixed compact positive interval, and
$$
    \rho=\ell^{53/4}\beta^{-5/8},\qquad
    q=(\log\beta)/\sqrt\beta,\qquad u_0=\sqrt{\log\beta/\beta}.
$$
Keep the periodic links and spatial spin, antiperiodic time,
original smooth collar and positive single Majorana exponent.
For squared singular values $v_i$ of the massless adjoint half
overlap once per quartet, use the original
[quartet and index hypothesis](overlap_reflected_pressure_dec16.md).
Thus $p_m=\prod_{i\ {\rm quartets}}[v_i+m^2(1-v_i)]$,
$Z_m=\int p_m\,d\mu_\beta$. The subscript $\mathrm f$ indicates
the free thermal grid. For $0<m\le1$ use the responses of
[sharp response (1)–(2)](overlap_sharp_response_dec13.md),
$$
 R_j(m^2)=\frac1V\sum_{i\ {\rm quartets}}
            \left(\frac{1-v_i}{v_i+m^2(1-v_i)}\right)^j .
$$
These are fixed-field traces. In particular $V R_1$ is the
derivative of $\log p_m$ in squared mass. A superscript $>$
keeps only $v_i>\rho^2$, so $R_1^>(0)$ is also defined.

On one event of failure probability at most $e^{-c V s}$,
$s=\ell^{33}/\beta^{3/2}$, in every sea law at mass in $[0,1]$,
every coefficient probability through $j_{\rm f}(1/2)$ below and
the actual massless terminal top in its own units, we prove
$$
 \boxed{\begin{aligned}
 |R_1^>(m^2)-R_{1,\mathrm f}(m^2)|&\le C q^2 &&(0\le m\le1),\\
 |R_1(m^2)-R_{1,\mathrm f}(m^2)|&\le C(q^2+\rho^4/m^2) &&(0<m\le1),\\
 \left|R_2(m^2)-\frac6{\pi^2}\log(1/m)\right|&\le C
                                                   &&(\rho\le m\le1).
 \end{aligned}}                                                       \tag{1}
$$
All three inequalities also hold in mean absolute error,
independently of the mass of the law. In particular the full
first response has vanishing absolute error at $m=\beta^{-6/5}$
since $\rho^4/m^2=\ell^{53}\beta^{-1/10}$. The earlier
$u_0^4/m^2$ would grow there.

Intersect the event in translated tails §2 with the one of
threshold erasure §2. The latter has pure failure probability
at most $\exp(-cV/[\beta(\log\beta)^2])$. Its transfer at
each of the indicated laws follows by the same second moments
and terminal comparison as in [translated tails §2](overlap_path_law_dec20.md),
since $\beta s(\log\beta)^2\to0$. On this intersection the
second line of (1) for $m\ge u_0$ holds with error $Cq^2$
by threshold erasure (2). Deleting $v_i\le\rho^2$ costs at
most $C\rho^4/u_0^2$ there by physical spectrum (1).
At all squared masses in $[0,u_0^2]$ the absolute derivative
of $R_1^>$ costs at most $C\ell$ by summing $v_i^{-2}/V$
in dyadic singular bands from $\rho$ to one, again by (1)
of physical spectrum. For the free full response the change
from zero to $u_0^2$ is at most $C u_0^2\log(2/u_0)$.
Indeed the free count through singular height $t$ is at most
$CVt^4$. Below $u_0$ sum the inverse squares and above it
multiply the inverse fourth powers by $u_0^2$. Monotonicity
covers the whole interval. Since $u_0^2\ell\le C q^2$, this
proves the first line. Restoring the deleted terms costs at
most $C\rho^4/m^2$ for $m>0$.

For the last line fix $t_0$ as in physical spectrum. At $m\le t_0$
the terms with $\sqrt{v_i}\le m$ cost at most $C$ by that count.
Above $t_0$ they also cost at most $C$. On $m<\sqrt{v_i}\le t_0$
replacing the summand by $v_i^{-2}$ costs at most
$C(v_i^{-1}+m^2v_i^{-3})$, which sums to at most $CV$ by
dyadic bands. Write $K(t)$ for the quartet count through $t$.
By partial summation
$$
 R_2(m^2)=\frac4V\int_m^{t_0} K(t)t^{-5}\,dt+O(1).
$$
Both endpoint terms are bounded. The leading term in
$K(t)/(V t^4)$ is $3/(2\pi^2)$ by physical spectrum (2).
Its error integrated against $dt/t$ is bounded by
$$
 C\left[1+\ell\sqrt\alpha\,m^{-1/4}
                +\sqrt{\rho/m}+(Nm)^{-1}\right]\le C',
             \qquad \alpha=\sqrt{\ell/\beta},
$$
since $\ell^4\alpha^2/\rho\to0$. For $m\ge t_0$ both quantities
are bounded. On the exceptional event use the pointwise
$3/\rho^2,3/m^2,3/m^4$ bounds in the order of (1), giving the
claimed mean estimates.

## 2. The vacuum ratio

The first bound of (1) integrates without any restriction on
the low slots. Put
$$
          p_m^{\rm low}=\prod_{i:\,v_i\le\rho^2\ {\rm quartets}}
                                        [v_i+m^2(1-v_i)].
$$
For $0\le m'\le m\le1$ on the event, the quantity
$p_m p_{m'}^{\rm low}p_{m',\mathrm f}$ lies between
$$
          e^{\pm C V q^2(m^2-m'^2)}
                       p_{m'}p_m^{\rm low}p_{m,\mathrm f}.           \tag{2}
$$
Indeed integrate the derivative of the log of the high product
relative to the full free one, then multiply by both low products.
This formulation also holds if the lower mass and a low slot
are both zero. For the unrestricted partition at $0<m'\le m$,
differentiation under the original integral on this positive
interval and the second line of (1) at each corresponding sea
mass give
$$
 \boxed{\displaystyle
 \left|\log\frac{Z_m p_{m',\mathrm f}}{Z_{m'}p_{m,\mathrm f}}\right|
       \le C V\big[q^2(m^2-m'^2)+\rho^4\log(m/m')\big].}             \tag{3}
$$
For instance the error at $m=2/N,m'=1/N$ is bounded by
$CV\rho^4$. The zero endpoint in (2) does not remove the
logarithm at $m'=0$ in (3).

## 3. Unconditional coefficient ratios and joint laws

Let $p_{2j}$ denote the coefficient of $m^{2j}$ in the mass
polynomial, $P_{2j}=\int p_{2j}\,d\mu_\beta$, and $p_{2j,\mathrm f}$
the free coefficient. Keep the joint probability of links and
a set $S$ of $j$ marked quartets,
$$
          d\pi_j(U,S)=\frac{d\mu_\beta}{P_{2j}}
                   \prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i .
$$
In particular every zero is forced into $S$. Let $j_{\rm f}(m)$
be $Vm^2 R_{1,\mathrm f}(m^2)$ at positive mass and zero at zero.
For $k\ge1$, $j\ge0$, $j+k\le j_{\rm f}(1/2)$ let
$\pi_{j+k}^{\downarrow k}$ erase $k$ uniformly chosen marks
without replacement, keeping all outcomes including erased zeros.
For a sufficiently large fixed $C_1$ and $j+1\ge C_1 V\rho^4$,
$$
 \boxed{\begin{aligned}
 \left|\log\frac{P_{2j+2k}\,p_{2j,\mathrm f}}
                       {P_{2j}\,p_{2j+2k,\mathrm f}}\right|
  &\le C\left[k q^2+
           V\rho^4\sum_{\substack{j<l\le j+k\\{\rm counts}}}1/l\right],\\
 \|\pi_{j+k}^{\downarrow k}-\pi_j\|_{\rm TV}
  &\le\min\left(1,C\left[k q^2+
           V\rho^4\sum_{\substack{j<l\le j+k\\{\rm counts}}}1/l\right]\right).
 \end{aligned}}                                                      \tag{4}
$$
Total variation is the supremum of the absolute difference on
events. In particular $j=\lceil V\beta^{-12/5}\rceil$ gives
vanishing error for $k=1$ and $V\rho^4/j\le\ell^{53}\beta^{-1/10}$.

To prove (4) first take one deletion at count $l$. Let $b(h)$
be its probability of erasing a slot with $\sqrt{v_i}>h$.
For $h>0$, by reattaching a high mark to the remaining $l-1$
marks, the unnormalized success law has density against
$\pi_{l-1}$ equal to
$$
  \frac{V P_{2l-2}}{l P_{2l}}\,
       \frac1V\sum_{\substack{i\notin S,\ v_i>h^2\\{\rm quartets}}}
                                      \frac{1-v_i}{v_i}.            \tag{5}
$$
The identity holds including forced zeros since only a strictly
positive slot is divided out. The mass of (5) is $b(h)$.

At $h_0=\beta^{-1/2}$ the expectation of the sum divided by $V$
in (5) is at least a fixed $c>0$ by threshold erasure (4) and
§5, since $c_N(m_{l-1})$ there is bounded away from zero.
At $h=\rho<h_0$ it increases by at most $C h_0^2$.
Indeed sum the odds in dyadic singular bands from $\rho$ to
$h_0$ by physical spectrum (1), ignoring all exclusions for
this upper bound. The complement costs at most
$3\rho^{-2}e^{-c Vs}$ in expectation. Thus
$$
                    1\le b(\rho)/b(h_0)\le1+C/\beta .
$$
Also $1-b(\rho)\le CV\rho^4/l$ by using the total count through
$\rho$ under $\pi_l$, without any conditional division. This
includes the erased zeros. Consequently
$-\log b(h_0)\le C(1/\beta+V\rho^4/l)$ on the stated range.
Threshold erasure (1) at $h_0$ gives the first line of (4) for
one step. Its conditional total variation estimate increases
by at most $1-b(h_0)$ on dropping the success condition.
Finally telescope the log ratios and use contraction of total
variation under uniform erasure. Successive uniform erasures
give the uniform subset law, proving (4). This argument does
not bound the ratio at the first mark with $j=0$.

[Exact checks](check_overlap_path_response_dec20.py) cover forced
zeros, erasure densities and multiplicities, trace differences,
the high product and scaling rates.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
