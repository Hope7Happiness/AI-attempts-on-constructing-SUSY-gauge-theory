# The massless thermal pressure, uniformly down to zero mass

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use the [all-rank estimate (1)](overlap_cut_rank_dec19.md)
at **67004a93717dbf9c6c8ade4dcefc360d398333f2** with the
[simultaneous subspace](overlap_cut_slabs_dec19.md) at
**97b4c95b2d6faa83a670c1d0735aa10e845a306f** and the [massive pressure (3)](overlap_cut_pressure_dec19.md)
at **73466a3d855dbe01fa62ad522d883d4b9f851ddd**.
Keep the original half overlap, thermal spin, periodic links
and positive Majorana exponent. Write $N=32\cdot3^i$, $V=N^4$,
$T=\log N$, $a=(\sqrt5-1)/2$. With $Z_m$ the full thermal
partition integral set $P_N(m,\beta)=V^{-1}\log Z_m$. We
use the same mass convention $D_m=m+(1-m)D$ on $0\le m\le1$.

## 1. Coupling range and a finite mass comparison

Fix $B>0$. The all-rank bound holds uniformly on
$0\le\beta\le B T$. In detail, put
$\rho=2^{-22}/\sqrt{1+\beta}$ in the
[tree-ball lower bound (1)](massless_vacuum_pressure.md).
Its upper argument with the Pfaffian dropped gives
$$
 \begin{aligned}
  \log Z_0&\ge 6\beta V-CV-\tfrac32(3V+1)\log(1+\beta),\\
  \log\int d\mu_\beta&\le
           6\beta V+CV-\tfrac92(V-N^3)\log(1+\beta).
 \end{aligned}                                                       \tag{1}
$$
Here $d\mu_\beta$ is the full gauge weight times probability
Haar. Thus $A_r\le CV$ initially, including $\beta=0$.
In the [spatial exception (6)](overlap_cut_observation_dec19.md)
the price relative to Haar is now at most
$\exp[CV(1+\log(1+\beta))]$, absorbed by the same
$V\log N$ exceptional exponent. Every crossing face costs
at most $e^\beta$ above and has a fixed positive lower
bound on the chosen matching bins, since its trace is
positive there. The remaining estimates in the slab and
rank proofs use only the closed support, not a lower bound on
$\beta$. In particular no large-$\beta$ corner expansion is
used here.

Let $t=\log(1/m)$ at positive mass. If $\sigma_i$ are the
increasing complex singular slots of $D$, the circle gives
$$
 \sigma_i(D_m)^2=m^2+(1-m^2)\sigma_i^2,\qquad
 \sqrt{\sigma_i}\le\sqrt{\sigma_i(D_m)}
                   \le\sqrt{\sigma_i}+\sqrt m.
$$
Expand the product of all $12V$ upper bounds. For every
subset of $r$ deletions the remaining product is at most
$p^{[r]}$. This works even when the massless product vanishes.
Hence
$$
 1\le \frac{Z_m}{Z_0}\le
    \sum_{\substack{0\le r\le12V\\\mathrm{deletion\ ranks}}}
         {12V\choose r}\exp(A_r-tr/2).
$$
For $t\ge4\log(12V)$ absorb the binomial by $e^{tr/4}$.
For $y=r/V$ the maximum over $y\ge0$ of
$C T^{1+a}y^{1-a}-ty/4$ occurs at
$y=(4C(1-a)T^{1+a}/t)^{1/a}$, giving
$C' T^{2+a}t^{-a}$ since $1/a=1+a$ and $(1-a)/a=a$.
Include $\log(12V+1)/V$ in the first term below. We have
$$
 \boxed{\displaystyle
 0\le P_N(e^{-t},\beta)-P_N(0,\beta)
              \le C\big[N^{-a}T^2+T^{2+a}t^{-a}\big].}              \tag{2}
$$

## 2. Passing down in mass in the infinite system

The infinite-volume pressure $P(m,\beta)$ at positive mass
is increasing in mass in the nonstrict sense. At every
fixed $\beta\ge0$ it has a finite infimum
$P(0,\beta)=\inf_{0<m\le1}P(m,\beta)$ by (1).
For any fixed $B'>0$ and all large $t$ with
$0\le\beta\le B'\log t$,
$$
 \boxed{\displaystyle
 0\le P(e^{-t},\beta)-P(0,\beta)
                 \le C (1+\log t)^{2+a} t^{-a}.}                     \tag{3}
$$
To verify this use the least allowed $N$ at least $t^{2+a}$.
Then $N<3t^{2+a}$, and (2) applies with a fixed coupling
constant bound depending only on $B'$. Subtract the
infinite-volume pressures at $e^{-t}$ and $e^{-2t}$.
Compare each to its size-$N$ value at cost at most
$C(1+\beta+(1+2t)^2)/N\le C't^{-a}$.
Their finite difference is bounded by (2) by monotonicity.
This gives the right hand side of (3) for that single
difference. Repeat at $2^j t$, keeping $\beta$ fixed and
choosing the side anew. The sum is bounded by the stated
right hand side since
$\sum_{\substack{j\ge0\\\mathrm{dyadic\ levels}}}
  2^{-ja}(1+j)^{2+a}<\infty$.
This avoids using (2) at fixed mass and arbitrarily large
volume.

## 3. The full finite-size comparison

For the original sequence and each fixed $B>0$,
$$
 \boxed{\displaystyle
 \sup_{\substack{0\le m\le1\\0\le\beta\le B\log N}}
 |P_N(m,\beta)-P(m,\beta)|
             \le C_B\,N^{-(\sqrt5-2)}(\log N)^2 .}                   \tag{4}
$$
Indeed choose $t=N^{1-a}T$. For $m\ge e^{-t}$ use massive
pressure (3). For $m\le e^{-t}$ compare both pressures to
their values at $e^{-t}$ by monotonicity, (2) and (3),
with $B'=B/(1-a)$. The exponents coincide because
$$
       2(1-a)-1=-a(1-a)=2-\sqrt5 .
$$
This identifies the pressure at zero with the limit of
the true massless integrals at fixed coupling. At varying
coupling (4) compares with $P(m,\beta)$ at the *same*
coupling, including the common Ward family.

For the original terminal top word of fixed rank $r$ use
$T_b\ge2^{-r/2}p_0$ from
[the terminal Schur identity](terminal_spectral_probability.md)
and the [complete upper bound (3)](overlap_cut_rank_dec19.md).
Then
$$
 -\frac{r\log 2}{2V}\le
 \frac1V\log\int T_b\,d\mu_\beta-P_N(0,\beta)
                   \le C_r N^{-a}T^2.                              \tag{5}
$$
The same upper bound applies to the supremum of absolute
terminal readings including all contacts, with lower
bound zero from the empty reading. In particular the
common extensive term is $V P(0,\beta)$. The per-site
errors in (4) and (5) are summable along $N=32\cdot3^i$,
by comparison with a geometric series times $(1+i)^2$.
The errors in the unscaled logarithms still grow. These
estimates do not give a uniform terminal source ratio or
an interacting continuum or supersymmetry limit.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
