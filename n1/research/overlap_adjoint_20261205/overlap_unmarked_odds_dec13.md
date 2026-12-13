# Unmarked high odds at every count through positive density

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

## 1. Common event and matching mass

Keep [the original joint laws §1](overlap_logarithmic_cost_dec13.md)
**fab3712802ffa5f5e131a1cf3d86986ab8e60672**
for the thermal adjoint half overlap with smooth collar and
positive Majorana exponent. Use $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval,
$q=(\log\beta)/\sqrt\beta$ and $\varepsilon=(\log\beta)^3/\beta$.
For $0\le j\le j_{\rm f}(1/2)$ choose $0\le m\le1/2$
by $j_{\rm f}(m)=j$, so $cVm^2\le j\le CVm^2$.
Write $v_i$ for the squared singular values of $D$ once
per quartet. Use the normalization of
[mark erasure §1](overlap_mark_erasure_dec13.md)
**7cd28252c95d233481f6ab1f811c5da79653c96b**,

$$
 c_N(m)=\frac1V\sum_{i\ {\rm free\ quartets}}
       \frac{1-v_{i,\rm f}}{v_{i,\rm f}+m^2(1-v_{i,\rm f})},
 \qquad c_N(0)=\alpha_N,\qquad c_N(m)=\frac{j}{Vm^2}\quad(m>0).
$$

These values are bounded above and away from zero.
Given the links take the conditional distribution of the $j$
marks $S$ in $\pi_j$ wherever $p_{2j}>0$. Put

$$
 w_i=\begin{cases}
 (1-v_i)/v_i& v_i>q^2,\\
 0& v_i\le q^2,
 \end{cases}
 \qquad X=\frac1V\sum_{i\notin S\ {\rm unmarked\ quartets}}w_i .
$$

For every gauge field on the common good event of
[first mark (1)](overlap_first_mark_inverse_dec13.md)
**e9a2cf1ef15e971efda334607664b083d1acb117**
and [two-sided counts §§1–3](overlap_two_sided_counts_dec13.md)
**0eeb6135d6be34c96628ee3cb760d2d26f2ae571**,
we have simultaneously in every such $j$ and $t>0$

$$
 \boxed{\begin{aligned}
 |\mathbb E_{\pi_j}(X\mid U)-c_N(m)|&\le C\varepsilon,\\
 \Pr_{\pi_j}(|X-\mathbb E_{\pi_j}(X\mid U)|\ge t\mid U)
   &\le2\exp\!\left[-cV\min\!\left(\frac{t^2}{\log\beta},q^2 t\right)\right].
 \end{aligned}}                                                      \tag{1}
$$

The common event uses the same geometric transport bounds
at every mass. Its complement has probability at most
$e^{-Vq^2/3}$ in each joint law for large $N$, by the
coefficient second moments. In particular

$$
 \boxed{\displaystyle
 \frac{(j+1)P_{2j+2}}{V P_{2j}}\,
 \mathbb E_{\pi_{j+1}}
    \frac{\#\{i\in S:v_i>q^2\}}{j+1}
             =c_N(m)+O(\varepsilon).}                              \tag{2}
$$

The product on the left is interpreted before division by
$P_{2j+2}$ if necessary. In fact the proof implies positivity
also at the next count. Each $P_{2j}$ is the gauge integral
of the coefficient $p_{2j}$ of $m^{2j}$ in the original
Pfaffian. The common good event gives

$$
 \left|\frac1V\sum_{i\ {\rm quartets}}w_i-\alpha_N\right|
 \le C\varepsilon,\qquad
 \frac1V\sum_{i\ {\rm quartets}}w_i^2\le C\log\beta,\qquad
               \#\{i:v_i\le q^2\}\le C V q^4.                     \tag{3}
$$

For the second bound each dyadic band $t<\sqrt{v_i}\le2t$
from $t=q$ costs $C Vt^4 t^{-4}$ before division.

## 2. Counts up to $Vq^2$

Removing any $j$ entries from the high sum costs at most
$C\sqrt{jV}$. For $j>0$ split at $t=(j/V)^{1/4}$.
Through this singular value the cost is at most $C Vt^2$
by summing $C Vh^2$ in dyadic bands from $h=q$, or zero
if $t\le q$. The rest costs at most $j/t^2$.
Thus if $j\le Vq^2$, every set of $j$ leaves available
high weight at least $cV$ for large $N$ by (3).

For a fixed high label $i$ compare a set containing $i$
with all sets obtained by moving that mark to an unmarked
high label $l$. The new product equals the old one times
$w_l/w_i$ when the old product is positive. Each resulting
set is reached at most $j$ times by choosing $l$ among
its marks. This proves, including zero probability at $w_i=0$,

$$
 \Pr_{\pi_j}(i\in S\mid U)\le C j w_i/V
                                  \qquad(v_i>q^2).
$$

Consequently the expected removed high weight per volume
is at most $C(j/V)\log\beta\le C\varepsilon$. The free
difference $0\le\alpha_N-c_N(m)\le C m^2(1+|\log m|)$
at $m>0$ follows by the dyadic free count in mark erasure §2.
It costs at most $C\varepsilon$ for $m^2\le Cq^2$.
This proves the first line of (1) in this range.
A worst-set bound alone would cost $Cq$ at its upper end.

## 3. Larger counts and the erased label

At $j>Vq^2$ the parameter $e_j=\varepsilon+Vq^4/j$
of two-sided counts satisfies $e_j\le C\varepsilon$.
On the common event the fieldwise estimate is

$$
 p_{2j},p_{2j+2}>0,\qquad
                |\log(m^2p_{2j+2}/p_{2j})|\le C\varepsilon .       \tag{4}
$$

Specifically the conditional mean at $m e^{\tau/2}$ differs
from its free value by at most $C V(m^2\varepsilon+q^4)$
for $|\tau|\le1/2$ by two-sided counts (1) and its §3.
The free derivative is at least $cj$ there. Displacements
$\tau=\pm C_0\varepsilon$ thus bracket $j\pm20\sqrt j$
for large fixed $C_0$, since $j\varepsilon^2\to\infty$.
Use [adjacent counts §3, (5)](overlap_adjacent_counts_dec13.md)
**c325d380806401cabe2d798b04bd8e2afb7a19ce**
with this displacement. The conditional Bernoulli laws have
consecutive support and are log concave with variance at
most the mean. The neighboring probability comparison there
uses only these two means at the given field, hence needs
no normalized gauge input at $j+1$.

For every unmarked $i$ multiplication by $w_i$ replaces
$v_i$ by $(1-v_i)\mathbf1_{v_i>q^2}$ in the original
product, also on zero-weight sets. Thus

$$
 \mathbb E_{\pi_j}(X\mid U)=
   \frac{(j+1)p_{2j+2}}{V p_{2j}}\,
     \mathbb E_{\pi_{j+1}}\left(
       \left.\frac{\#\{i\in S:v_i>q^2\}}{j+1}\right|U\right) .       \tag{5}
$$

At $j>Vq^2$ the fraction differs from one by at most
$C V q^4/(j+1)\le C q^2$ by (3). Use (4) and
$(j+1)/(V m^2)=(1+1/j)c_N(m)$ for the first line of
(1). The undivided form of (5) is valid for every $j$
and field, even if the earlier coefficient vanishes.
Integrate it using $X\le 3/q^2$ on the exception. The
first line of (1) proves (2) and the positive mean proves
$P_{2j+2}>0$.

## 4. Fluctuations in the conditional mark law

After fixing all forced and forbidden labels the remaining
conditional measure samples a fixed number of labels with
weight the product of their positive odds. For any two labels
their inclusion indicators have nonpositive covariance.
Indeed write $a_l$ for the elementary symmetric sum of degree
$l$ in the other weights, zero outside the possible range.
For a required size $r$ the two-by-two table of weights has
determinant equal to the product of the two odds times
$a_r a_{r-2}-a_{r-1}^2\le0$ by the Bernoulli log concavity
above. Complementing both indicators preserves this determinant
sign. Conditioning on earlier specified labels being all
included or all absent leaves another such law. Thus the
probability of joint inclusion of any list is at most the
product of the individual probabilities, by successive
conditioning. The same is true of joint absence. Conditions
of zero weight give the inequality directly.

Write $I_i=\mathbf1_{i\notin S}$. For $\theta\ge0$ expand
$\prod_i[1+I_i(e^{\theta w_i}-1)]$ and apply joint absence
term by term. For the opposite sign use $1-I_i$ and joint
inclusion. Centering, multiplying the individual bounds and
using $e^x-1-x\le x^2$ on $0\le x\le1$ gives, for either
choice of sign and $0\le\theta\le q^2$,

$$
 \log\mathbb E_{\pi_j}
  [\exp(\pm\theta V(X-\mathbb E_{\pi_j}(X\mid U)))\mid U]
 \le \theta^2\sum_{i\ {\rm quartets}} w_i^2
 \le C V\theta^2\log\beta .
$$

Take $\theta=\min(q^2,t/(2C\log\beta))$ and apply Markov's
inequality to both signs. This proves (1). At $t=\varepsilon$
the exponent has size at least $cV(\log\beta)^5/\beta^2$.
The estimates keep every forced mark. The high fraction
on the left of (2) may still be very small for dilute counts.

[Exact checks](check_overlap_unmarked_odds_dec13.py)
test the fieldwise identity, conditioning, swaps, and
the symmetric sums with exact zeros and unit values.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
