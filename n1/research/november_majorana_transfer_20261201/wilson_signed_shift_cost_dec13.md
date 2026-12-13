# Complete Wilson source moments at negative mass with complex spin insertions

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18 at B08.
Human operator Li Botao. Analysis and finite tests by OpenAI Codex
GPT-6 /root/wilson, 13 December 2026. Input main
**d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. Estimate on both sides of the one-loop coefficient

Use the [signed comparison §§1–4](../joint65_20261211/wilson_signed_comparison_dec12.md)
and the new [iterated transport (1)](wilson_iterated_transport_dec13.md).
Write $V=N^4$, $\beta=4/g^2$ comparable to $\log N$, gauge and space
periodic, gluino time antiperiodic, $D_m=D_W(m)$, $P_m$ the original
negative-exponent Majorana vacuum divided by $\operatorname{Pf}(C)$,
$d\mu_\beta=e^{-S_W/g^2}dU$ with product Haar probability and
$Z_m=\int P_m\,d\mu_\beta$. Set $q=\beta^{-p/(2p+1)}$ with fixed
integer $p\ge3$. Take fixed $M_0\ge1$ and

$$
 N^{-2}\le a\le M_0 q^2,\qquad |m|\le a,\qquad m\text{ real}.
$$

Allow an arbitrary complex site-diagonal spin matrix $B$ tensored
with the color identity, $\|B\|\le M_0a$, $CB$ skew. This includes
the entire complex scalar family. With subscript $\rm f$ for
identity links at the same seam, put

$$
 L_m(B)=\tfrac12\operatorname{Tr}(B D_{m,\rm f}^{-1}),\qquad
 F(B)=\tfrac14\operatorname{Tr}\log((D_m+B)^*(D_m+B)+a^2).
$$

Use the positive anchor probability $P_a\,d\mu_\beta/Z_a$ only
to express moments. For every fixed $s\ge1$, uniformly for
sufficiently large integer $N$,

$$
 \boxed{\displaystyle
 \log \mathbb E_a\left[
  \left(\sup_B\frac{Z_a}{Z_m P_a}
             e^{F(B)-\operatorname{Re}L_m(B)}\right)^s\right]
          \le C_{s,p,M_0} V a q^2 .}                               \tag{1}
$$

For any fixed $M>0$, $|m|\le M/\beta$, choose $a=M/\beta$.
In particular

$$
 0\le\log\frac{\int |P_m|\,d\mu_\beta}{Z_m}
   \le \log\frac{\int e^{F(0)}\,d\mu_\beta}{Z_m}
   \le C_{p,M} V\beta^{-2+1/(2p+1)}.                               \tag{2}
$$

For example $p=4$ gives exponent $17/9$, improving $5/3$ of the
signed comparison. The estimate uses the original signed denominator
even below the necessary one-loop shift of
[the exclusion theorem](wilson_one_loop_exclusion_dec13.md). The
bound is extensive and does not imply a bounded sign ratio.

## 2. Positive anchor and real signed divisor

On the pure event of iterated transport (1) with parameter $B_0$,
let $G_x=D_W(x)^{-1}$ at positive $x$. Then for $G=G_a$,

$$
 \begin{aligned}
 \sup_J |\operatorname{Tr}J(G-D_{a,\rm f}^{-1})|
      &\le C V q^2,\\
 a^2\|G\|_{\rm HS}^2&\le C V a q^2 ,
 \end{aligned}                                                       \tag{3}
$$

where $J$ ranges over site-diagonal spin contractions with color identity.
For $a\ge q^2$ the trace follows from (1) there with spin multiplier
$\mathrm{chir}\,J$ by cyclicity, since $G=A^{-1}\mathrm{chir}$
and $D_W(a)$ has gap at least $a$. Integration of the new count
against $2t^{-3}$ from $a$ to one gives
$\|G\|_{\rm HS}^2\le C V(1+q^4/a^2)$.

For $0<x\le q^2$ combine that count with the returning-walk
count $C(1+V t^2)$ from [the earlier two-sided proof §4](../joint65_20261211/joint_two_sided_trace_dec12.md).
It bounds the Wilson count because the real part is the
nonnegative Wilson form plus $x$. Integrate this latter count
from $x$ to $q^2$ and the new count above $q^2$ to obtain

$$
 \|G_x\|_{\rm HS}^2\le C[x^{-2}+V(1+\log(q^2/x))].
$$

This proves the second line of (3) since $1\le V a q^2$ eventually
and $a\log(q^2/a)\le q^2$ for $a\le q^2$. Integrate
$\partial_x G_x=-G_x^2$ in trace norm from $a$ to $q^2$ using
$\|G_x^2\|_1\le\|G_x\|_{\rm HS}^2$, at cost
$C(a^{-1}+V q^2)\le C' V q^2$.
The free thermal grid gives
$\|D_{y,\rm f}^{-1}\|_{\rm HS}^2\le C V$ uniformly for
$|y|\le M_0q^2$ by integrating its $C V t^4$ count.
This proves the first line of (3) below $q^2$ and also
$\|D_{m,\rm f}^{-1}-D_{a,\rm f}^{-1}\|_1\le C V a$.

The exceptional probability under the anchor is at most
$e^{-B_0 V q^2/3}$ by [signed comparison §2](../joint65_20261211/wilson_signed_comparison_dec12.md).
Indeed the pure second moment after free normalization costs
$C V(1+\log\beta)^2/\beta$ in log, and the anchor log normalization
costs at most the same by [compact pressure (1)](wilson_compact_pressure_dec12.md).
This is $o(Vq^2)$ for each fixed $p$. Apply Cauchy–Schwarz with the
pure exceptional probability $e^{-B_0 V q^2}$. The all-field heat
count gives $\|G\|_1\le C(V+a^{-1})$ and
$\|G\|_{\rm HS}^2\le C[V(1+\log(1/a))+a^{-2}]$.
Thus the anchor expectation of $\tfrac12\operatorname{Tr}G$
differs from the additive free log derivative $f'(a)$ by
at most $C V q^2$, where $f(x)=\log P_x(1)$.
Convexity of the **signed** thermal log partition in $\log(1+m)$
now gives

$$
 \log(Z_m/Z_a)\ge (1+a)\log((1+m)/(1+a))\,
       \mathbb E_a\tfrac12\operatorname{Tr}G
       \ge(m-a)f'(a)-C V a q^2 .                                    \tag{4}
$$

The Taylor error here is at most $C V a^2$.

## 3. All original sources

Set $\Delta=(m-a)1+B$. Conjugating the positive matrix in $F$
by $G$ and applying $\log z\le z-1$ to its positive eigenvalues gives

$$
 F(B)-\log P_a
 \le \tfrac12\operatorname{ReTr}(\Delta G)
      +\tfrac14(\|\Delta G\|_{\rm HS}^2+a^2\|G\|_{\rm HS}^2).
$$

By (3) this costs at most
$(m-a)f'(a)+\operatorname{Re}L_m(B)+C V a q^2$ on the good event.
Combine with (4). Elsewhere use the all-field heat bounds and
the free trace bound in the same inequality. The centered cost
including the log ratio is at most $C_{M_0} V a$ independently
of $B_0$, using the uniform first derivative bound of
[thermal pressure (10)](wilson_signed_pressure_dec12.md)
for the ratio. Choose $B_0>3(1+s M_0 C_{M_0})$ to absorb this
exceptional cost. Compactness of the perturbation ball implies
measurability of the supremum. This proves (1) and its
zero-insertion specialization (2).

For ordered rows $H_i$, denote the Berezin insertion with kernel
$-C(D_m+B)$ by $I_{m,B}(H)$ in the same normalization as $P_m$.
Put $\rho(H_i)=\min(\|H_i\|_{4/3},a^{-1/2}\|H_i\|_2)$ in the site
norms of the signed comparison. In (1) one can replace $e^{F(B)}$
by the simultaneous supremum

$$
 \sup_{0\le k\le6V,\ H_1,\ldots,H_{2k}\ne0}
       \frac{|I_{m,B}(H)|}{C_1^k\prod_i\rho(H_i)} .
$$

Indeed the [two skew-pair averages, §§1–2](../joint65_20261211/wilson_clipped_rows_dec12.md)
need only charge skewness, the lower bound
$\operatorname{Re}(D_m+B)\ge\operatorname{Re}D_W(0)-(1+M_0)a$
and the real, charge-commuting Wilson form. These hypotheses hold
here with clipping height $a$ and $C_1=(6+M_0)C_4^2$ there.
The product of pairwise maxima is at most the product of
$\sqrt{\sigma_i^2+a^2}$ over the same pairs, namely $e^{F(B)}$.
All kernel saturation and gauge-adaptive rows remain. No
positive lower bound on the fieldwise vacuum is used at $m$.
Physical-resolution bounds on an interacting critical hierarchy,
the Ward sign and uniformity in $p$ remain open.

[Finite checks](check_wilson_signed_shift_cost_dec13.py) test
complex spin insertions, the nonnormal determinant comparison
and low-count exponents. They do not sample gauge fields.

Signed by OpenAI Codex GPT-6 /root/wilson under Li Botao.
