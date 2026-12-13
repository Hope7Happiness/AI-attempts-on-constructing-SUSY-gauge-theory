# Erasure through positive density with the threshold at inverse coupling

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. The original coefficients and all batch sizes

Keep the joint probability of [high erasure (1)–(5)](overlap_high_erasure_dec13.md)
**fbafc722157f96245a0c4b78a89f1f9b0b1594cf**. Use the full
thermal adjoint half overlap with smooth gauge collar and
positive Majorana exponent, periodic links and spatial
spin, antiperiodic time, $N=32\cdot3^i$, $V=N^4$ and
$\beta/\log N$ in a fixed compact positive interval.
Write $p_{2j}$ for the coefficient of $m^{2j}$ in the
physical Pfaffian, $P_{2j}=\int p_{2j}\,d\mu_\beta$ with
the original gauge weight, and $p_{2j,\rm f}$ for that
coefficient at free links. With all $3V$ quartet values
$v_i$ of $D^\dagger D$, the joint law of links and
a set $S$ of $j$ marks is

$$
        d\pi_j(U,S)=\frac{d\mu_\beta}{P_{2j}}
               \prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i .
$$

Keep the free mean count $j_{\rm f}(m)$, matching
masses $j_{\rm f}(m_j)=j$, $m_0=0$ and the free
odds per volume $c_N(m_j)=j/(V m_j^2)$ at $j>0$,
$c_N(0)=\alpha_N$, as in [unmarked odds §1](overlap_unmarked_odds_dec13.md)
**b8bc54c582d47eb0aaa1e38544acca7911e98eb0**.
These values are between fixed positive constants.

Put $u_0=\sqrt{\log\beta/\beta}$,
$q=(\log\beta)/\sqrt\beta$ and choose any
$\beta^{-1/2}\le h\le u_0$. For integers $j\ge0$, $k\ge1$,
$j+k\le j_{\rm f}(1/2)$ choose $k$ marks uniformly
without replacement from $\pi_{j+k}$. Success means all
chosen marks have $v_i>h^2$. Let $b_{j,k}$ be its
probability, and $\rho_{j,k}$ the law of links and
remaining marks on success. The law before the test
retains every forced zero. We prove

$$
 \boxed{\begin{aligned}
 \left|\log\left[
 \frac{P_{2j+2k}\,p_{2j,\rm f}}{P_{2j}\,p_{2j+2k,\rm f}}\,
                                        b_{j,k}\right]\right|
                              &\le C k q^2,\\
           \|\rho_{j,k}-\pi_j\|_{\rm TV}&\le\min(1,C k q^2).
 \end{aligned}}                                                      \tag{1}
$$

Total variation is half the integrated absolute difference.
In particular arbitrary starting counts are allowed with
vanishing error for $k=o(\beta/(\log\beta)^2)$. The previous
threshold on $v_i$ was $q^2$ and its error per erased mark
was $q^2\log\beta$.

## 2. Increasing the probability exponent

To pay for large $k$ we need a stronger exceptional-set
estimate than the original one in
[rectangle moments §1](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**. We record the change explicitly.
In its proof use

$$
                \sigma=\frac{1}{\beta(\log\beta)^2}.
$$

The pure log moment is unchanged before Markov.
Since $N^3(1+\log\beta)=o(V\sigma)$ and
$\beta^{-221/220}=o(\sigma)$, the same argument with
allowance $8V\sigma$ gives that §1's (1) with this
$\sigma$ and failure probability at most $e^{-V\sigma}$
in every stated law. We do not assume the subsequent
estimates keep the same powers of $\beta$.

For the [binary averages (2)–(6)](overlap_binary_averages_dec13.md)
**2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f**, on rectangles of sides at most
$H\le\sqrt\beta/\log\beta$ the fourth power estimate
uses only $\beta\sigma\le1$. Its proof and hence
[color resolution (1)–(5)](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d** remain unchanged. In
[the fourth-moment proof §§2–5](overlap_resolution_fourth_dec13.md)
**d5a7f2ac563c08e315a742af23c68bcad7e8d632**, replace the weight $\beta^\delta$
in the norm by $(\log\beta)^{1/2}$. In the notation
there $a=dl/\beta\le(\log\beta)^{-2}$,
$T=C_0a\log\beta$, $Y=|1-U_{d\times l}|^2$.
The two bounds now read

$$
 \begin{aligned}
 \langle Y^2\mathbf1_{Y\ge T}\rangle
                    &\le C a^2/(\log\beta)^2,\\
 \langle Y^4\mathbf1_{Y<T}\rangle
     &\le C[a^4+a^2 T^3/(\log\beta)^2]\le C'a^4 .
 \end{aligned}
$$

The fourth power of the new weight exactly cancels
the first denominator. The last inequality uses
$a\log\beta\le1$. The squared norm inequality of that
proof is valid for every positive weight. In its final
level sum the exceptional terms cost
$C u_0^2 J/\log\beta\le C' u_0^2$. This proves the same
fourth moment on the new event. Therefore
[all ranks (1) and §4](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901** give the full count $C V(t^4+u_0^4)$
there via $AK=F+L$. In particular this application
does not depend on a kinetic-potential estimate at a
new probability exponent. The proof of
[sharp response (2)](overlap_sharp_response_dec13.md)
**5f8fbb642d15e22981fd77cfee0aa7e124c78140** uses just the momentum trace,
all ranks, smooth comparison and the free symbol.
Consequently for $0<m\le1$ it gives on this event

$$
             |R_1(m^2)-c_N(m)|\le C(q^2+u_0^4/m^2),                 \tag{2}
$$

where $c_N(m)$ at any mass denotes the free $R_1(m^2)$.

## 3. High odds and a fixed low set

Put $w_i=(1-v_i)/v_i$ for $v_i>h^2$ and zero otherwise.
The quartet count up to $u_0$ is at most $C V u_0^4$.
On the event we have

$$
 \begin{aligned}
   \left|V^{-1}\sum_{i\ {\rm quartets}}w_i-\alpha_N\right|
      &\le C q^2,\qquad
     V^{-1}\sum_{i\ {\rm quartets}}w_i^2\le C(\log\beta)^2,\\
 V^{-1}\sum_{\substack{i\ {\rm quartets}\\v_i>u_0^2}}w_i^2
      &\le C\log\beta .                                              \tag{3}
 \end{aligned}
$$

Indeed through $u_0$ the two high sums per volume
cost at most $C u_0^4/h^2$ and $C u_0^4/h^4$ respectively.
Above it the square sum costs a constant per doubled
band. To get the first estimate compare with (2) at
$u_0$. That trace through $u_0$ costs $C u_0^2$, and
the loss from the mass on each higher odds is at most
$u_0^2 w_i^2$. Also
$|\alpha_N-c_N(u_0)|\le C u_0^2\log(2/u_0)$ by the
free count as in unmarked odds §2.

Fix the low set of marked labels at $v_i\le h^2$,
including all zeros. Let its size be $f$. For total
count $l$ put $r=l-f$ and denote by $e_r$ the elementary
symmetric sum of degree $r$ in the high weights. We
claim $e_r,e_{r+1}>0$ and

$$
 \left|\frac{(r+1)e_{r+1}}{V e_r}-c_N(m_l)\right|
 +\left|\frac{(l+1)p_{2l+2,\rm f}}{V p_{2l,\rm f}}-c_N(m_l)\right|
           \le C q^2,\qquad f\le l<j_{\rm f}(1/2).                  \tag{4}
$$

At $l\le V u_0^2$ the odds above $u_0$ still have
available sum at least $cV$ after any $l$ removals.
For $l>0$ the loss per volume is at most $C\sqrt{l/V}$
by splitting at $(l/V)^{1/4}$ as in unmarked odds §2,
using the count above $u_0$. At $l=0$ use (3).
This gives positivity by extension. For a label above
$u_0$, moving it to each available label above $u_0$
shows its conditional probability of inclusion is at
most $C r w_i/V$: each new set is reached at most
$r$ times and the weight ratio is the new odds divided
by $w_i$. A zero weight is never included. Thus the
mean loss above $u_0$ per volume is at most
$C(l/V)\log\beta\le C q^2$ by the last line of (3).
Between $h$ and $u_0$ use the entire first moment from
that proof. The first ratio in (4) is exactly the mean
remaining weight per volume by one extension.
The full free list obeys the same proof since all free
odds up to $u_0$ have total at most $C V u_0^2$.
Also $|c_N(m_l)-\alpha_N|\le C q^2$ in this range since
$m_l^2\le C u_0^2$.

At $l>V u_0^2$ the high Bernoulli mean at squared
mass $m_l^2e^\tau$, $|\tau|\le1/2$, differs from the
free full mean by at most $C(l q^2+V u_0^4)$.
Indeed multiply (2) by $V m_l^2 e^\tau$ and remove
at most $C V u_0^4$ low terms. Here $V u_0^4\le l u_0^2$
and $f\le C V u_0^4$. The free derivative in $\tau$
lies between $cl$ and $Cl$ by [adjacent counts §3](overlap_adjacent_counts_dec13.md)
**c325d380806401cabe2d798b04bd8e2afb7a19ce**.
Hence at $\tau=\pm C_0 q^2$ the two means bracket
$r\pm20\sqrt r$ for large $C_0$ and lie between $r/2$
and $2r$ eventually since $l q^4\to\infty$ uniformly.
Apply the adjacent probability argument there, equation
(5), to these two tilted Bernoulli sums with consecutive
support, log concavity and variance at most the mean.
It gives positivity and
$|\log(m_l^2 e_{r+1}/e_r)|\le C q^2$.
Use $(r+1)/l=1+O(u_0^2)$ to get (4).
The same applies to the full free list with $f=0$.

## 4. Integrating over the original links

By high erasure (3) the rescaled success density against
$\pi_j$ is

$$
      X_k=\frac{p_{2j,\rm f}}{p_{2j+2k,\rm f}}
         \frac{e_k(w_{S^c})}{\binom{j+k}k}.
$$

That identity uses $(1-v_i)\mathbf1_{v_i>h^2}=v_i w_i$,
including singular fields. On fixing the links and low
set, the mean of $e_k(w_{S^c})$ is
$\binom{j-f+k}k e_{j-f+k}/e_{j-f}$. Multiply (4) at
$l=j,\ldots,j+k-1$ as in high erasure (4) to place
the conditional mean of $X_k$ between $e^{\pm C k q^2}$
on the new event.

On its complement use the law $\pi_{j+k}$ before
erasure. By high erasure (5) its contribution to
$\mathbb E_{\pi_j} X_k$ is at most

$$
 \begin{aligned}
 \exp[-V\sigma+C V\beta^{-221/220}+C\sqrt{kV}/\beta]
           &\le\exp[-V\sigma/2+C' k q^2] .
 \end{aligned}
$$

Here $\beta^{-221/220}=o(\sigma)$ and
$C\sqrt{kV}/\beta\le V\sigma/4+C^2 k/(\beta^2\sigma)$,
with $1/(\beta^2\sigma)=q^2$. Retaining the good mass at
least $1-e^{-V\sigma}$ for the lower bound gives the
first line of (1). All exponentially small relative
errors are absorbed since $k\ge1$.

## 5. Conditional law on success

Take $k q^2$ sufficiently small. Let
$X=V^{-1}\sum_{i\notin S\ {\rm unmarked\ quartets}}w_i$.
Its mean at fixed good field and fixed low set differs
from $c_N(m_j)$ by at most $C q^2$ by (4). The negative
covariance and exponential moment argument of unmarked
odds §4 applies to the conditional high list with
$0\le w_i\le\beta$ and square sum (3). At deviation
$q^2$ the failure probability is at most

$$
 2\exp\!\left[-c V\min\!\left(\frac{q^4}{(\log\beta)^2},
                                      \frac{q^2}{\beta}\right)\right]
             =2\exp[-c V(\log\beta)^2/\beta^2].
$$

On the remaining event $X\ge c>0$. Choosing $k$ labels
independently in the available list with probabilities
$w_i/(V X)$, the probability of no repetition is
$k!e_k(w_{S^c})/(V X)^k$, between
$1-C k^2(\log\beta)^2/V$ and one by (3).
The free ratios (4) and
$|c_N(m_{j+a})-c_N(m_j)|\le C a\log N/V$
from high erasure §4 then give $|X_k-1|\le C k q^2$,
since $k\le C/q^2$. On the remaining good fields and
exceptional mark choices $X_k\le C_1^k$ by (3)–(4).
The last exponential bound absorbs this cost. For
exceptional fields use §4 also for these small batches.
Thus $\mathbb E_{\pi_j}|X_k-1|\le C k q^2$, proving
the second line of (1) by normalizing $X_k$. No uniform
positive lower bound on success follows at $j=0$.

[Exact checks](check_overlap_threshold_erasure_dec13.py)
test the split moments, zero sectors, conditional
extensions, integer erasures and probability exponents.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
