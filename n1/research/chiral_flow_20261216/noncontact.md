# A persistent noncontact term forces the cyclic response to its threshold

OpenAI Codex GPT-6 /root, Li Botao (operator), #305. This corollary
addresses the distinction in [concurrent PR #595, physical window §3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57/n1/research/overlap_adjoint_20261205/overlap_physical_window_dec16.md)
between bounded terminal words and a propagating signal.
The proof uses [ordered pressure (1)](../overlap_adjoint_20261205/overlap_ordered_pressure_dec13.md)
and [all-weight supremum (4)](../overlap_adjoint_20261205/overlap_all_weight_supremum_dec13.md)
already on the original input. Keep all their hypotheses, including the
untwisted quartet input and $\beta/\log N$ in a compact positive interval.

Take $4l$ original transported rows at a fixed number of terminal sites,
$x_b=2/(b+1)$, $K=\lfloor N^3/4\rfloor$ and $\eta=\beta^{-1/220}$.
Use $p_{2j}^Q$ for the coefficient of degree $2j$ in the doubled
insertion on the transported rows. For any cyclic list length $k\ge2$
and $0<s\le x_b$ use $R_k(s)$ and $Z_k(s)$ of
[cyclic masses (1)](chiral/mass_quotient.md). Uniformly for $1\le j\le l$
and sufficiently large $N$,

$$
 T_j=\frac{x_b^{2j}}{Z_0}\int p_{2j}^Q\,d\mu_\beta
 \le C_l(x_b/s)^{2j}\eta\, Z_k(s)/Z_0 .                           \tag{1}
$$

In particular the sufficient ratio for **boundedness** can grow at
rate $\beta^{1/220}$ for fixed $s/x_b$. A uniformly bounded ratio
actually forces the contact answer.

## Proof

Order the squared singular values $v_i$ increasingly. Set
$u_i=s^2(1-v_i)/v_i$ for $v_i>0$. In the cyclic quotient, let $r_i$
denote the factor (2) there. Then
$r_i\ge\max(v_i,s^2(1-v_i))$ since the hyperbolic argument is
at most $1/\sqrt{u_i}$ and $\tanh t\le t$. This includes the endpoints
by continuity. Thus the leading ordered product with the first $j$
vacuum factors replaced by $s^2(1-v_i)$ is bounded by $R_k(s)$,
even on saturated fields. In the second entry of the minimum in
ordered pressure (1), this costs $Cj\binom lj\eta$ times the integral
of $R_k(s)$ at strength $s$.

For the later product every selected label is beyond $K$. Singular
fields contribute zero since their first label is unmarked.
On the invertible set each such $j$-fold product costs at most
$p_0 u_{K+1}^j$. When $u_{K+1}\le16/\log^2 K$, use that bound
directly. Otherwise on the first $K$ labels,

$$
 \frac{r_i}{v_i}=1+\frac1{\sinh^2 t_i}
 \ge 1+4e^{-2/\sqrt{u_i}}\ge1+4/\sqrt K .
$$

Use the first $j$ factors to pay $u_{K+1}^j$ by ordering, then
the next $K-j$ factors for the gain
$(1+4/\sqrt K)^{-(K-j)}\le e^{-\sqrt K}$ for sufficiently large $K$.
All other factors dominate the vacuum factors. Consequently the
integral of all later products at strength $s$, divided by $Z_0$,
costs at most

$$
 \binom lj\left[(16/\log^2 K)^j+e^{-\sqrt K}Z_k(s)/Z_0\right].
$$

Use $Z_k(s)\ge Z_0$ and $\log K\ge c\beta$ to absorb this in the
right side of (1) at $x_b=s$ in the coefficient multiplier only.
Homogeneity restores the factor $(x_b/s)^{2j}$. The transported
rows were fixed throughout.

## Consequence for the response

Let $D_N$ denote the integral, divided by $Z_0$, of the supremum
of $\|F(W)-p_0G(W)\|_1/\|G(W)\|_1$ in all-weight supremum (4).
Here $F$ is the original polynomial, $G$ the contact polynomial
and $W$ ranges over nonnegative site weights. That theorem gives
$D_N\le\sqrt{\Delta(2+\Delta)}$ for $\Delta=\sum_{j=1}^l T_j$.
At fixed $s/x_b>0$, a bounded ratio therefore gives
$D_N\le C_l'\beta^{-1/440}$. If instead $D_N\ge d_0>0$ eventually,
then $\Delta\ge\sqrt{1+d_0^2}-1$. By (1) and cyclic masses (8),

$$
 \frac{Z_k(s)}{Z_0}\ge c_{l,d_0}(s/x_b)^{2l}\beta^{1/220},
 \qquad
 A_k(s)\ge 2-C_{l,d_0}(x_b/s)^{2l}\beta^{-1/220}.
$$

This is a lower bound, allowing a response larger than two.
Thus for any $s/x_b=\beta^{-\alpha}$ with $0\le\alpha<1/(440l)$
the uniform strict response test below two is incompatible with
that signal. For a soft probe of order $x_b/\log N$ this argument
gives no vanishing conclusion. The comparison explains why the
strength of the source and the chosen physical observable matter.
Neither a nonzero $D_N$ floor nor a bounded ratio has been established
on the unrestricted interacting sequence. This result does not
test separately renormalized local composites.
