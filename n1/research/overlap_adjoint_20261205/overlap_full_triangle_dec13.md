# An absolute bound on the full intermediate triangle in units of the physical mass pressure

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. The complete response and a complementary variance identity

Use the original thermal adjoint half overlap at
$N=32b$, $b=3^j\ge3$, $\beta/\log N$ in a compact
positive interval. Keep periodic links and spatial
spin, antiperiodic time spin, positive Majorana exponent,
the original smooth collar and transported terminal
projection. In the [joint mass polynomial (1)–(8)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**
with terminal and complementary masses $x_b s,x_b t$,
$x_b=2/(b+1)$, use the full counts $A,B$ with
$A\le R=6\cdot32^4$ and $A+B$ even. Let $a,c$ be
their means. Keep $G$ the covariance of their
fixed-field means under the gauge tilt and $W_+,W_-$
the two gauge-averaged nonnegative cross sums of
[the area formula (3)](overlap_response_area_dec13.md)
**5a593b80b9fe02eac7a2d5f97d40ba3247a0db12**.
In the notation for the homogeneous pressure in
[susceptibility gain (1)–(6)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**
put

$$
 \begin{aligned}
 L&=\log\frac{Z_{x_b}}{Z_0}
    =\log\frac{H_b(1,1)}{H_b(0,0)},\qquad
 I(1)=\int_0^1 a(t,t)\,\frac{dt}{t},\\
 \mathcal T&=\{0<t\le s\le1\}.
 \end{aligned}
$$

The absolute response $|G|+W_++W_-$ dominates the sum of $|G|$ and the mean absolute
fixed-field conditional covariance, hence also the
absolute full covariance. All double integrals use
$ds/s$ and $dt/t$. For sufficiently large $N$,

$$
 \boxed{\begin{aligned}
  \iint_{\mathcal T}\operatorname{Var}_{s,t} B&=L-I(1),\\
  \iint_{\mathcal T} (|G|+W_++W_-)
   &\le\sqrt{R[L+\log(4R)]\,[L-I(1)]}
             +\frac{(1+3\pi)R}{4R-1}.
 \end{aligned}}                                                       \tag{1}
$$

In particular the entire unbounded range of ratios
and **all intermediate masses** cost $O_r(L)$, where
$r=2R$ stays fixed. Indeed $L$ grows at least as
a positive constant times $N^2$ by integrating
[the bulk lower bound (4)](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**
at $s=1$. The upper pressure bound from susceptibility
gain (3) gives $L\le C_r N^4\beta^{-221/220}$.
The bound in (1) uses the actual $L$ even when the
latter upper bound overestimates it.

For the identity integrate first in $t$ at fixed $s$.
The derivative $t\partial_t c$ equals the variance
of $B$, and $c(s,0)=0$. Thus this integral is $c(s,s)$.
Integrating the diagonal derivative $a(s,s)+c(s,s)$
of $\log H_b(s,s)$ gives the first line. Reversing
the order on a restricted set, if $0<T<1$, gives

$$
 \begin{aligned}
 \iint_{\mathcal T,\ t\ge T}\operatorname{Var}_{s,t} A
      &=\int_T^1 [a(1,t)-a(t,t)]\,\frac{dt}{t}
                     \le R\log(1/T),\\
 \iint_{\mathcal T,\ t\ge T}\operatorname{Var}_{s,t} B
      &=\int_T^1[c(s,s)-c(s,T)]\,\frac{ds}{s}
                     \le\log\frac{Z_{x_b}}{Z_{x_b T}} .
 \end{aligned}                                                       \tag{2}
$$

The first formula would in general diverge at $T=0$.
The second has no such loss.

## 2. Combining the two variances

At each positive mass pair and fixed links denote the
two conditional means by $a_U,b_U$. The two cross
sums before gauge averaging add to at most **each**
conditional variance by mass-mark (6). Thus their sum
is at most the geometric mean. Apply Cauchy–Schwarz
on the links, then to the gauge covariance, and finally
to the two resulting terms. Total variance gives

$$
  |G|+W_++W_-\le
    \sqrt{\operatorname{Var}_{\rm g} a_U
                         \operatorname{Var}_{\rm g} b_U}
   +\sqrt{\mathbb E_{s,t}\operatorname{Var}_U A\,
                      \mathbb E_{s,t}\operatorname{Var}_U B}
   \le\sqrt{\operatorname{Var}_{s,t} A\operatorname{Var}_{s,t} B}.    \tag{3}
$$

Consequently on any part of $\mathcal T$ with
$t\ge T$ the cost is at most

$$
        \sqrt{R\log(1/T)\,
             \min\{L-I(1),\log(Z_{x_b}/Z_{x_b T})\}} .               \tag{4}
$$

Take $\lambda=1/(4R)$ and use the common endpoint
$T=t_*=\min_{0\le s\le1}t_\lambda(s)$ where the
complementary mean at $t_\lambda(s)$ is $\lambda$.
Fixed complement (5) gives $T\ge\lambda e^{-L}$.
Below $T$ use the [separated estimate (1)–(3)](overlap_separate_tail_dec13.md)
**64e00d9cb4c1fb57081b515068e503d7b33caff8**.
Indeed it bounds the entire mean cross sum
$W_++W_-$ by $\tfrac{3\pi}2 R\lambda/(1-\lambda)$
after integration. Add twice that bound to
[the full covariance estimate (2)](overlap_common_tail_dec13.md)
**18d50f00321de7be1eaa9802447a977cddd82b94**
since $|G|\le|\operatorname{Cov}_{s,t}(A,B)|+W_++W_-$.
Together with (4) this proves (1).

## 3. Gains on the intermediate region

Write $k(t)=\mathbb E_{t,t}(A+B)$. For any $K>0$,

$$
 \boxed{\displaystyle
      \iint_{\mathcal T,\ k(t)\ge K} (|G|+W_++W_-)
               \le\sqrt{(R/K)L[L-I(1)]}.}                           \tag{5}
$$

At each $t$ the integral of the terminal variance in
$s$ costs at most $R$ as in (2). The logarithmic length
of the selected $t$ is at most $L/K$ by the diagonal
derivative. Use (3) and the first line of (1).
This estimate depends on the homogeneous mean at the
**smaller** mass. It holds even at arbitrarily large
ratios $s/t$.

For any fixed power $p>0$, (4) gives

$$
    \frac1L\iint_{\mathcal T,\ t\ge N^{-p}} (|G|+W_++W_-)
                \le\sqrt{\frac{R p\log N}{L}}
                \le C_{r,p}\frac{\sqrt{\log N}}N .
$$

More generally a logarithmic depth $o(L)$ always
gives a vanishing fraction of $L$. If on any subset
of $\mathcal T$ the integral is at least $\alpha L$
for fixed $\alpha>0$, then at least $\alpha L/2$
of that integral must occur simultaneously at

$$
         t<\exp[-\alpha^2 L/(16R)],\qquad
                    k(t)<16 R/\alpha^2 .
$$

Indeed each complementary condition costs at most
$\alpha L/4$ by (4) and (5). This addresses absolute
values before both sign cancellations. All statements
use the original gauge and monomial law, including
charged sectors and vacuum-null fields.

The signed relation still involves
$\log[H_b(1,0)/Z_0]=I(1)-\iint_{\mathcal T}
\operatorname{Cov}_{s,t}(A,B)$ and the original factor
$[(1+b^{-1})/2]^R$ for the terminal top. Neither the
full pressure bound nor its vanishing fractions are
an order-one estimate of that logarithm.

[Exact checks](check_overlap_full_triangle_dec13.py)
test the two integrations, split covariance, homogeneous
length and the simultaneous restriction.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
