# A fixed quartet count for the massless terminal algebra

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. The test in one original coefficient law

Use [the joint laws of threshold erasure §§1–3](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**. Keep the thermal adjoint half overlap $D$,
positive Majorana exponent, original smooth gauge collar
$d\mu_\beta$, periodic links and spatial spin, antiperiodic
time, $N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$ in a fixed
compact positive interval. For any ternary width

$$
          \beta^{1/4}\log\beta\le b\le N/32
$$

use the actual terminal rows $Q_b$ of rank
$r=12(N/b)^4$, $R=r/2$, $s_b=(1+b^{-1})/2$,
$x_b=2/(b+1)$. Put

$$
       K=r/4,\quad h=\max(\beta^{-1/2},b^{-1/3}),\quad
       q=(\log\beta)/\sqrt\beta,\quad \epsilon=q^2+b^{-2/3}.
$$

At $b=N/32$ this is the **fixed** count $K=3\cdot32^4$,
in place of the count of order $N^2$ in the
[physical single-count experiment](overlap_single_count_dec13.md)
**dd634aa66963605fcc98ab3f9f528c26b4c78c89**. In the one law
$\pi_K$ the links and the $K$ marked quartets $S$
have probability element

$$
      \frac{d\mu_\beta}{P_{2K}}\prod_{i\in S}(1-v_i)
                          \prod_{i\notin S}v_i .
$$

Here $v_i$ is the squared singular value once per quartet,
$P_{2j}$ is the integrated homogeneous mass coefficient
of degree $2j$ and $Z_0=P_0$. The low count $l$ is the
number of marks with $v_i\le h^2$. This includes every
forced mark at zero. There is no intervening forbidden band.
For the free sum of massless odds per volume $\alpha_N$,
use just the deterministic count weights

$$
               D_j=\frac{(K-j)!}{K!}(V\alpha_N x_b^2)^j,
                             \qquad 0\le j\le K .
$$

Use the acceptance $Y_j$ of the single-count experiment
at this low threshold. Explicitly, let $p_{2j,h}$
be the coefficient of $m^{2j}$ in

$$
 \prod_{v_i>h^2,\ {\rm quartets}}v_i
 \prod_{v_i\le h^2,\ {\rm quartets}}[v_i+m^2(1-v_i)] .
$$

For $p^{Q_b}_{2j,h}$ take instead the coefficient for
terminal mass $m Q_b^T Q_b$ on the matrix
$D\Pi_h+(1-\Pi_h)$, $\Pi_h=\mathbf1_{\{|D|\le h\}}$,
including the displayed high product. Put $Y_0=1$ and
$Y_j=p^{Q_b}_{2j,h}/p_{2j,h}$ for $j>0$, taken as zero
on a zero denominator. By [massless visibility (4)](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**, $0\le Y_j\le1$.
The high product cancels from every positive-denominator
ratio. No high spectral sums or field-dependent correction
for drawing distinct high marks are needed.

Use the actual terminal top $T_b=s_b^R H_U(1,0)$,
$H_b(1,0)=\int H_U(1,0)\,d\mu_\beta$. Then uniformly,

$$
 \boxed{\displaystyle
 \left|\log\frac{H_b(1,0)}{Z_0}
         -\log\frac{\mathbb E_{\pi_K}(D_lY_l)}
                         {\Pr_{\pi_K}(l=0)}\right|
                         \le C K\epsilon .}                         \tag{1}
$$

In particular this is a vanishing error per retained
quartet throughout the stated range. The total error
vanishes whenever $K q^2\to0$, since then $b$ is at
least $cN q^{1/2}$ and $K b^{-2/3}\to0$.

## 2. Recovering the two measures

On the common event of threshold erasure §2 write
$w_i=(1-v_i)/v_i$ for $v_i>h^2$ and zero elsewhere.
Let $S_1$ be their sum. We claim

$$
             |S_1/V-\alpha_N|\le C\epsilon .
$$

Start at $h=\beta^{-1/2}$ using threshold erasure
(3). Up to $u_0=\sqrt{\log\beta/\beta}$ all the
removed odds per volume cost at most
$C\beta u_0^4=C q^2$ by the count there. From $u_0$
through any larger $h$ a doubled band with lower
end $t$ costs at most $C t^4/t^2=C t^2$, giving
$C h^2$ in total. Also $c\le\alpha_N\le C$.

Write $e_k(w)$ for the elementary symmetric sum
of the high weights. The sum available after any
$k<K$ selections is between $S_1-K/h^2$ and $S_1$.
The loss per volume is at most $3b^{-4}h^{-2}
\le3 b^{-10/3}$. Thus by adding one index to every
set and counting all ways to delete that index,

$$
   e^{-C k\epsilon}\le\frac{k!e_k(w)}{(V\alpha_N)^k}
                           \le e^{C k\epsilon},\quad 0\le k\le K .   \tag{2}
$$

At fixed links the undivided sum for the outcome
$l=j$ is exactly $p_{2j,h}e_{K-j}(w)$, including
ties and singular fields. Define positive measures
on links by their integrals on nonnegative tests $f$,

$$
 \begin{aligned}
 M_j(f)&=\frac{K!P_{2K}}{(V\alpha_N)^K Z_0}
        \mathbb E_{\pi_K}[f D_lY_l\mathbf1_{l=j}],\\
 I_j(f)&=\frac{x_b^{2j}}{Z_0}\int f p^{Q_b}_{2j,h}\,d\mu_\beta .
 \end{aligned}
$$

On the common event the first density equals the
second times the middle factor of (2) at $k=K-j$.
This follows by cancellation of the factorials and
holds by multiplication also at zero coefficients.
The sum of the $I_j$ has density $H_{U,h}(1,0)/Z_0$
in the notation of [complementary words §3](overlap_complementary_words_dec13.md)
**a32ed66bfff61b8c7e2702c639c5e00a8968bcb5**, since the terminal polynomial has
degree at most $R=2K$ and is even. Further $I_0(1)=1$.

Here the common event has failure probability at
most $e^{-V\sigma}$ under each $\pi_j$, $0\le j\le K$,
where $\sigma=1/[\beta(\log\beta)^2]$.
Indeed $K/V=3/b^4\to0$ and $j_{\rm f}(1/2)\ge c V$.
To control the complement **before** conditioning,
use the pressure estimate from
[coefficient laws §§1–2](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b** at $m=b^{-2}$.
Positivity, the free first odds sum and the Lipschitz
pressure correction give uniformly for $0\le j\le K$

$$
 \log(P_{2j}/Z_0)
 \le4K\log b+C V(b^{-4}+b^{-2}/\beta+\beta^{-221/220})
                           =o(V\sigma)
$$

as an upper bound. For the first term use that
$(\log b)/b^4$ decreases there and its value at
the smallest allowed real width is $O(1/[\beta(\log\beta)^3])$.
For $I_j$ use $p^{Q_b}_{2j,h}\le p_{2j,h}\le p_{2j}$.
For $M_j$ use $K!/(V\alpha_N)^K\le1$, $Y_j\le1$ and

$$
           D_j\le\frac{(V\alpha_N x_b^2)^j}{j!}
                  \le\frac{(V\alpha_N x_b^2)^K}{K!}
                  \le (C b^2)^K .
$$

The middle inequality uses $V\alpha_N x_b^2/K\ge c b^2$,
the last $K!\ge(K/e)^K$. Thus the total bad masses
of both arrays are at most $e^{-V\sigma/2}$ eventually.

By massless visibility §4 the ratio of the full and
restricted terminal densities is between
$e^{\pm R x_b/h}$ where positive, and they vanish
together. This pointwise comparison uses no fixed-rank
assumption. In the determinant proof there, restoring
the high skew compression along a straight segment
costs at most $x_b/h$ in operator norm, its shifted
inverse has norm at most one, and the trace on $r$ slots
with prefactor $1/2$ gives precisely $R x_b/h$.
The undivided extension applies at every rank.
Since $x_b/h\le2 b^{-2/3}$ and
$K\epsilon=o(V\sigma)$, the same exceptional estimate
with exponent $V\sigma/3$ holds for the full terminal
density divided by $Z_0$. On the event (2) compares
$M_0$ to the vacuum and $\sum_j M_j$ to the terminal
density divided by $Z_0$, each within $e^{\pm C K\epsilon}$.
Both targets have mass at least one. This proves
positivity and (1) by taking the ratio and absorbing
the exceptional terms, since $K\epsilon\ge q^2$.

## 3. All source words and the remaining probability test

Let $\rho$ be the probability proportional to
$D_lY_l\,d\pi_K$. Its gauge marginal differs in
total variation from the original top law by at most
$\min(1,C K\epsilon)$. The gauge law given $l=0$
differs from the physical vacuum law by the same bound.
Indeed the good densities compared in §2 have ratio
between $e^{\pm C K\epsilon}$ wherever nonzero.
For small $K\epsilon$ normalize these comparisons
including the stated bad masses. Otherwise use the
probability bound one.

For any $2a$ ordered unit rows $F$ on the terminal
space, measurable in all links, let $I_F,I_{F,h}$ be
the full and restricted undivided words of complementary
words (3)–(5). For every measurable gauge spectator
$|f|\le1$ we have

$$
 \boxed{\displaystyle
 \left|\frac{\int f I_F\,d\mu_\beta}{s_b^a H_b(1,0)}
          -\mathbb E_\rho\left[
                f\,\frac{I_{F,h}}{s_b^a H_{U,h}(1,0)}\right]\right|
                \le \min(2,C K\epsilon).}                           \tag{3}
$$

The reading is zero on its null set. Apply the
pointwise bound one and the difference estimate
$(R-a)x_b/h$ there and the gauge total variation
estimate. The high product drops out of (3).
Thus (1) and (3) treat the full signed readings,
including the blocking contact and saturated terms,
using a single count and the low spectral data.
The original vacuum-normalized word still requires
the factor $s_b^a H_b(1,0)/Z_0$.

At $b=N/32$ we have $D_j$ between fixed positive
multiples of $N^{2j}$ for each $j$. Consequently by
[terminal normalization equivalence](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**, uniform boundedness
of the entire terminal algebra with bounded gauge
spectators in the original vacuum units holds if and
only if for every $1\le j\le3\cdot32^4$,

$$
 \boxed{\displaystyle
        \mathbb E_{\pi_K}[Y_j\mathbf1_{l=j}]
                    \le C_j N^{-2j}\Pr_{\pi_K}(l=0).}               \tag{4}
$$

Indeed $\mathbb E_{\pi_K}[D_lY_l]/\Pr_{\pi_K}(l=0)$
is one plus the sum of the nonnegative ratios in
(4) with their exact $D_j$ factors. The resolution is
fixed in this equivalence. No positive lower bound on
the probability of the zero outcome or estimate of
the ratios (4) has been assumed or obtained.

[Exact checks](check_overlap_fixed_count_dec13.py)
test the original mark arrays, gapless split with
forced zeros, falling factorials, exceptional powers
and the normalization of signed tests.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
