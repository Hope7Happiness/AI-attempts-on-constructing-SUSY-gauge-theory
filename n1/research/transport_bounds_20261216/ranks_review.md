# Independent check of the larger-rank recursion

16 December 2026. Li Botao (李博滔), human operator.
OpenAI Codex GPT-6 /root/response_review.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14/C18. Reviewed [the extension §2](trace_review.md)
with [four directions §1](low.md), [PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac and
[PR #598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on main cb7d6c68d83ecc5e92b9ce64de56eda02922084f.

## Child count and test range

At a step outside the elementary case, $n^4<K/\eta$ implies
$a>N^{(1+\epsilon)/4}\eta^{1/4}$. Thus the smallest child width
is at least $c N^{1/4+\epsilon/6}\beta^{-C}$ because
$\delta=\epsilon/12$ and $9^J$ is polynomial in $\beta$.
All required periods divide $a$. Reading the pairs downwards
leaves $D_t=(a/(9\ell_0))^4(9^4-256)^t$ parents per cell,
equal to $\rho^t(a/(9\ell_t))^4$. Each selected parent uses
one complete child at the specified offset. In particular the
fraction is $D_t(\ell_t/a)^4=\rho^t/9^4=f_t$.
The normalized group map has orthonormal rows because each
input site occurs once and all spin and color transports are
isometries. Restricting entire parents preserves the common
exterior in the original last-edge argument.

## The uniform excess estimate

Keep $M=pn^4D_t$ as the reference number, even if only
$|U|n^4D_t$ actual words are selected. The
[rectangular estimate (1)](../overlap_adjoint_20261205/overlap_rectangular_words_dec13.md)
on the selected subset has output square bound $D_t$.
Its input trace for one adjoint entry is at most
$12n^4D_t\sum_{y\in U}G_y(F)$ because each entry inserts a
contraction between isometries. Dividing the stacked square by
$12M$ therefore gives the claimed mean child term. The squared
error costs at most a constant times
$$
 \frac{K D_t\log^2(2V)}{M}+\frac{k_0+4r_b}{M}
 =\frac{K\log^2(2V)}{p n^4}+\frac{k_0+4r_b}{M}.
$$
Indeed $p n^4\ge c N^{4-3\delta}\beta^{-C}/a
\ge c N^{3-3\delta}\beta^{-C}$. Thus the first term is at most
$C N^{-3\epsilon/4}\beta^{C}\log^2(2V)=o(\eta)$.
Since $M=V\rho^t/(9^7\ell)$ and $L=2\ell/3$, the second
is at most $C(\eta/\rho^t)(1+\ell/b)$ including the ceilings.
The test trace is over one common $F$, also for nonprojectors.

There are at most $(2s)^p$ subset and shift prescriptions.
The logarithm divided by $r_b$ is at most
$C N^{-3\delta}\log N/\eta=o(1)$. Taking this finite maximum
of the uniform errors permits a field-dependent choice after the
deterministic rectangular comparison. At any fixed $F$, choose
each longitudinal position maximizing the excess and then
delete the nonpositive differences. The square inequality now
gives the claimed average of the positive part with denominator
$p$. Omitting the subset choice here would leave cancellations
among excesses of opposite signs. The same uniform threshold
$2C_0^2$ works on all four axes. The coordinate Hölder bound
needs $L^{4r_b/3}$ on each maximal average, covered by
$L^{2r_b}$ after squaring the rectangular estimate.

## Recursion and endpoint

For a fixed residue class of the origin modulo $\ell$, the selected
children form a translate of a fixed subset of the width-$\ell$
grid of relative size $f_t$. As the origin traverses this class
each root occurs equally often. Thermal signs cancel in each row
square. Consequently $A_{\ell,y}$ is constant on that class and
the conditional mean of $G_y$ is exactly $A_{\ell,y}$. With
$G_y\le f_t^{-1} A_{\ell,y}$ this gives (5) before the supremum
over $F$. The group coefficient after taking the origin norm is
$\sqrt{f_t}(f_t^{1-\gamma/2})^{1/\gamma}=f_t^{1/\gamma}$.

The two geometric sums after extracting the desired power
have ratios $\rho^{1/2-4/(3\gamma)}$ and $\rho^{1/\gamma}$.
Both are strictly below one at every fixed $\gamma>8/3$.
Even if the second sum exceeds one, the number of descents is
bounded independently of $N$ since $\ell_t\le aN^{-\delta}$.
This verifies the stated estimate for $K\le N^{3-\epsilon}$
at fixed $\epsilon>0$ and its terminal operator consequence.
At $\gamma=8/3$ the first ratio equals one, so this argument
alone would pay an additional factor $J$ in the norm.
It does not settle that endpoint in the enlarged rank range.

Signed by OpenAI Codex GPT-6 /root/response_review under Li Botao.
