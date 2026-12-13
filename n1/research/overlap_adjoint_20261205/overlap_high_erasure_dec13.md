# Erasing high marks with the exact free coefficients

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

## 1. Every batch through positive density

Keep [unmarked odds §§1–4](overlap_unmarked_odds_dec13.md)
**b8bc54c582d47eb0aaa1e38544acca7911e98eb0**.
Use the thermal adjoint half overlap $D$ on the full smooth
collar with positive Majorana exponent, $N=32\cdot3^i$,
$V=N^4$ and $\beta/\log N$ in a fixed compact positive
interval. Write $q=(\log\beta)/\sqrt\beta$,
$\varepsilon=(\log\beta)^3/\beta$, $s=\beta^{-221/220}$.
In the polynomial and its integral

$$
 \prod_{i\ {\rm quartets}}[v_i+m^2(1-v_i)]
           =\sum_{\substack{0\le l\le3V\\{\rm counts}}}m^{2l}p_{2l},
 \qquad P_{2l}=\int p_{2l}\,d\mu_\beta ,
$$

$v_i$ is the squared singular value of quartet $i$.
Write $p_{2l,\rm f}$ for the same coefficient at identity
links with the same spin seam. Take $j\ge0$, $k\ge1$ and
$j+k\le j_{\rm f}(1/2)$, where $j_{\rm f}$ is the free
mean number of marks.

In the [erasure experiment §§1–2](overlap_mark_erasure_dec13.md)
**7cd28252c95d233481f6ab1f811c5da79653c96b** start with
the joint law $\pi_{j+k}$ of links and $j+k$ marked labels.
Choose $k$ of the marks uniformly without replacement.
Succeed precisely if **each** chosen mark has $v_i>q^2$.
Write $b_{j,k}$ for the success probability and $\rho_{j,k}$
for the law of the links and $j$ remaining marks upon success.
Zeros and all other failures stay in the initial probability.

We obtain uniformly in both counts

$$
 \boxed{\begin{aligned}
 \left|\log\left(\frac{P_{2j+2k}\,p_{2j,\rm f}}
                 {P_{2j}\,p_{2j+2k,\rm f}}\, b_{j,k}\right)\right|
       &\le C k\varepsilon,\\
 \|\rho_{j,k}-\pi_j\|_{\rm TV}
       &\le \min(1,C k\varepsilon).
 \end{aligned}}                                                     \tag{1}
$$

The total variation distance uses half the integrated
absolute difference. The first line includes batches
of order $V$ with an error per erased mark tending to
zero. The second gives convergence for $k\varepsilon\to0$
at **every** allowed starting count. Both claims use
the free coefficients with no replacement by independent
Poisson counts.

## 2. Holding the entire low set fixed

Work on the common geometric good event of unmarked odds.
Call $v_i\le q^2$ low and the other labels high. Write
$w_i=(1-v_i)/v_i$ on the high labels and zero on the low
ones. For a prescribed set of low marks of size $f$, include
every zero and prescribe all other low labels absent.
Then $f\le C V q^4$. The conditional high mark distribution
at total count $l\ge f$ has size $r=l-f$ and weights given
by products of the $w_i$. Write $e_r$ for their elementary
symmetric sum, with $e_0=1$. For each $f\le l<j_{\rm f}(1/2)$
with $l$ an integer, let $m_l$ solve $j_{\rm f}(m_l)=l$.
Then $e_r,e_{r+1}>0$ and

$$
 \begin{aligned}
 \left|\frac{(r+1)e_{r+1}}{V e_r}-c_N(m_l)\right|
       &\le C\varepsilon,\\
 \left|\frac{(l+1)p_{2l+2,\rm f}}{V p_{2l,\rm f}}
                          -c_N(m_l)\right|&\le C\varepsilon,
 \qquad c_N(m_l)=\frac{l}{V m_l^2}\quad(l>0).
 \end{aligned}                                                       \tag{2}
$$

Use $c_N(0)=\alpha_N$ as in unmarked odds. These free
values are bounded above and away from zero.

For $l\le Vq^2$ any $r\le l$ high choices leave at least
$cV$ weight by the deterministic removal bound in unmarked
odds §2. This gives positivity by successive extension.
The first ratio in (2) is the expected high weight left
per volume. The same swap proof with just these high labels
bounds the probability of selecting any one by $Cr w_i/V$.
The sum of squared high weights is at most $C V\log\beta$
by unmarked odds (3). The expected removal per volume
is at most $C q^2\log\beta$, proving the first line by
that proof's free comparison. In the free case keep the
full odds, including the low ones. The total free low
weight per volume is at most $C q^2$ by the thermal count
$C Vt^4$ through singular value $t$, summing downwards
from $q$. The same high swaps, now with $l$ marks in
the full list, control the high loss and prove the second
line. The free count and mean estimates used here are those
of [adjacent counts §§3–4](overlap_adjacent_counts_dec13.md)
**c325d380806401cabe2d798b04bd8e2afb7a19ce**.

For $l>Vq^2$ take the independent Bernoulli marks only
on high labels at squared mass $m_l^2 e^\tau$.
Their mean differs from the full interacting mean by
at most $C V q^4$ for all $|\tau|\le1/2$. Likewise the
target $r$ differs from $l$ by at most $C V q^4$.
The full mean differs from the free mean by at most
$C(l\varepsilon+Vq^4)$ by unmarked odds §3.
Thus the conditional high means at $\tau=\pm C_0\varepsilon$
bracket $r\pm20\sqrt r$ and lie in $[r/2,2r]$ for large
fixed $C_0$ and sufficiently large $N$, since the free
derivative is between $cl$ and $Cl$ and $r/l=1+O(q^2)$.
The adjacent probability argument (5) of the cited §3
applies to this Bernoulli sum, with consecutive support,
log concavity and variance at most the mean. It gives
positivity and $|\log(m_l^2 e_{r+1}/e_r)|\le C\varepsilon$.
As $(r+1)/l=1+O(q^2)$, this proves (2) for the high list.
For the whole free list simply apply the same comparison
at count $l$ with no mean error. Neither step requires
that an interacting low label have finite odds.

## 3. The success density and its mean

For a proposed remaining set $S$ of size $j$, let
$e_k(w_{S^c})$ be the degree $k$ elementary symmetric
sum outside $S$ in the high weights, zero weights included.
By the undivided erasure identity (2) in mark erasure,

$$
 \begin{aligned}
 X_k&=\frac{p_{2j,\rm f}}{p_{2j+2k,\rm f}}
       \frac{e_k(w_{S^c})}{\binom{j+k}k},\\
 X_k\,d\pi_j
   &=\frac{P_{2j+2k}\, p_{2j,\rm f}}
         {P_{2j}\,p_{2j+2k,\rm f}}\, b_{j,k}\,d\rho_{j,k}.
 \end{aligned}                                                       \tag{3}
$$

Indeed $(1-v_i)\mathbf1_{v_i>q^2}=v_i w_i$ also at singular
fields. Initially the right side is understood as the
rescaled success subprobability.

At fixed links and prescribed low marks let $r=j-f$.
The conditional mean of $e_k(w_{S^c})$ is
$\binom{r+k}k e_{r+k}/e_r$ by counting all admissible initial
subsets of a final high set. Thus on the good event the
conditional mean of $X_k$ is

$$
 \prod_{\substack{0\le h<k\\{\rm extensions}}}
 \left[\frac{(r+h+1)e_{r+h+1}}{V e_{r+h}}\,
       \frac{V p_{2j+2h,\rm f}}{(j+h+1)p_{2j+2h+2,\rm f}}\right]
                 \in [e^{-C k\varepsilon},e^{C k\varepsilon}]        \tag{4}
$$

by (2). This is uniform in the whole low set, including
the possibility that it is empty.

On the exceptional event bound the **right** side of
(3) by the original law at $j+k$ times the prefactor
there. In fact

$$
 \left|\log\frac{P_{2j+2k}\,p_{2j,\rm f}}
                  {P_{2j}\,p_{2j+2k,\rm f}}\right|
      \le C\left(Vs+\frac{\sqrt{kV}}{\beta}\right).                \tag{5}
$$

For each $l=j,j+k$ use [coefficient laws (1),(3) and §3](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
at $m_l$. At that mass the probability of $l$ is at
least $e^{-CVs}$ in the actual sea and at least $1/(36V^2)$
in the free law by the integer-mean bound there. At zero
both are one. The factors $m_l^{2l}$ cancel. Consequently
$\log(P_{2l}/(Z_{\rm g}p_{2l,\rm f}))=V a(m_l)/\beta+O(Vs)$
with the Lipschitz first correction $a$ there and pure
partition $Z_{\rm g}$. The derivative of the free mean
with respect to squared mass is at least $cV$ by the
fixed positive density of interior free values.
Thus $|m_{j+k}-m_j|\le C\sqrt{k/V}$, proving (5).

The bound in (5) is $o(Vq^2)$ uniformly. The exceptional
mass under either coefficient law is at most $e^{-Vq^2/3}$,
so the exceptional integral of $X_k$ is at most $e^{-Vq^2/4}$.
Integrate (4) with this upper bound, keeping the good-set
probability at least $1-e^{-Vq^2/3}$ for the lower bound.
This proves positivity and the first line of (1).
In particular

$$
     -\log b_{j,k}\le C\left(k\varepsilon+Vs+
                                  \sqrt{k V}/\beta\right).          \tag{6}
$$

## 4. Control of the remaining marks

Only $k\varepsilon$ sufficiently small needs proof.
Use $X$ from unmarked odds (1), the sum of available
high weights divided by $V$. On the good event outside
further conditional probability at most
$2e^{-cV(\log\beta)^5/\beta^2}$ that estimate gives
$|X-c_N(m_j)|\le C\varepsilon$ and $X\ge c>0$.
Choose $k$ ordered labels independently with probabilities
$w_i/(VX)$ on the available list. The probability of
no repeat is

$$
 \frac{k!\,e_k(w_{S^c})}{(V X)^k}
     \in[1-C k^2\log\beta/V,1]
$$

by the union bound over colliding pairs and unmarked
odds (3). For the free denominator in (3), (2) applies
at each $j+h$ and
$|c_N(m_{j+h})-c_N(m_j)|\le C h\log N/V$.
Indeed each derivative in squared mass of a free weight
is bounded in modulus by the squared odds. Their sum is
at most $CV\log N$ by the free dyadic count and least
thermal singular value at least $c/N$. Use again the
mean derivative lower bound $cV$.
Thus after factorial cancellation (3) gives
$|X_k-1|\le C k\varepsilon$ on this event, since
$k\le1/\varepsilon$ and $k\log N/V=o(\varepsilon)$.

On the rest of the good gauge event $X_k\le C_1^k$ by
the total high weight bound and the positive lower bound
in (2). Its exceptional integral here is negligible since
$1/\varepsilon=o(V(\log\beta)^5/\beta^2)$. Use §3 for
the bad gauge event. Hence
$\mathbb E_{\pi_j}|X_k-1|\le C k\varepsilon$, proving
the second line of (1) upon normalizing (3).

If $j\ge 2C_2 V q^4$ with $C_2$ the geometric low count
constant, a further bound follows directly. At a good field
the initial set has at most $C_2 V q^4$ low labels. The
probability that all survive in the remaining $j$ positions
is at least

$$
 \prod_{\substack{0\le h<k\\{\rm draws}}}
 \left(1-\frac{C_2 Vq^4}{j+k-h}\right)
 \ge \exp[-2C_2 Vq^4\log(1+k/j)] .
$$

Use $\log(1-x)\ge-2x$ for $0\le x\le1/2$ and integrate
the decreasing reciprocal over $[j,j+k]$. This gives the
same lower bound for $b_{j,k}$ times $1-e^{-V q^2/3}$.
For $j=0$ the logarithmic cost (6) is extensive and
the probability of avoiding every low mark is still
uncontrolled at order one. No massless normalization
or score change follows.

[Exact checks](check_overlap_high_erasure_dec13.py)
test the success density, conditional products, collisions
and low survival for all supported batches on finite lists.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
