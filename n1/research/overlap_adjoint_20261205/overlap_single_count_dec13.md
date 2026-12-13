# The terminal top and vacuum as two outcomes at one physical-scale count

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

## 1. Positive experiment

Use [distinct high quartets (2)–(6)](overlap_distinct_quartets_dec13.md)
**b4683fc32c0db5bd7b78b2511f1c6020125dda5c** and
[the massless separation (3)–(8)](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**.
Keep the full thermal adjoint half overlap $D$, positive
Majorana exponent, original smooth gauge collar $d\mu_\beta$,
periodic gauge fields, periodic spatial spin and antiperiodic
temporal spin. Use $b=3^i$, $N=32b$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval,
$q=(\log\beta)/\sqrt\beta$ and $\varepsilon=(\log\beta)^3/\beta$.
The original transported terminal rows $Q_b$ have rank
$r=12\cdot32^4$. Set $R=r/2$, $d=r/4$,
$x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$.
The true top density is $T_b=s_b^R H_U(1,0)$ and $Z_0$
is the original massless vacuum partition.

For squared singular values $v_i$ once per quartet, retain
$w_i=(1-v_i)/v_i$ on $v_i>q^2$ and zero elsewhere,
$S_l=\sum_{i\ {\rm quartets}}w_i^l$ for $l=1,2$.
Use the free sum of massless odds per volume $\alpha_N$.
Take the **one** joint law $\pi_K$ at
$K=\lfloor V\alpha_N x_b^2\rfloor$. This fixes an integer
of order $N^2$ by free data. It need not equal a mean.
For a set of $K$ marks its probability element is

$$
   \frac{d\mu_\beta}{P_{2K}}\prod_{i\in S}(1-v_i)
                       \prod_{i\notin S} v_i .
$$

The denominator integrates the entire coefficient
$p_{2K}$ of $m^{2K}$ in the full homogeneous Pfaffian.
Use the physical spectral weight from distinct quartets,

$$
 \log W=K\log(V\alpha_N/S_1)+\binom K2\frac{S_2}{S_1^2}.
$$

For evaluation on **all** fields clip this logarithm to
$[-K\sqrt\varepsilon,K\sqrt\varepsilon]$, taking the
upper endpoint when $S_1=0$. This leaves the value
unchanged on the common good event for large $N$.

Choose any $c_0/b\le h\le q$ for fixed $c_0>0$. Require
no marked label in $h^2<v_i\le q^2$ and at most $d$
marks in $v_i\le h^2$. Denote this event by $\mathcal A$
and the number in the latter interval by $l$.
For $0\le l\le d$ let $p_{2l,h}$ be the coefficient
of $m^{2l}$ in

$$
       \prod_{\substack{v_i>h^2\\{\rm quartets}}}v_i
        \prod_{\substack{v_i\le h^2\\{\rm quartets}}}
                          [v_i+m^2(1-v_i)].
$$

Let $p^{Q_b}_{2l,h}$ be the coefficient for terminal
mass $m Q_b^TQ_b$ of the same low part, including the
displayed product over higher quartets. More precisely
use the undivided doubled polynomial in massless separation
§2 with algebraic matrix
$D\mathbf1_{\{|D|\le h\}}+\mathbf1_{\{|D|>h\}}$ and multiply
by the high product. Define the acceptance probabilities

$$
 Y_0=1,\qquad Y_l=\frac{p^{Q_b}_{2l,h}}{p_{2l,h}}\quad(l>0),
$$

with value zero at vanishing denominator for $l>0$.
They belong to $[0,1]$ by massless separation (4).
They depend on the links and the count, with no division
by a vacuum Pfaffian. At $l=0$ both coefficients equal
$p_0$, including on singular fields.

Normalize $\mathbf1_{\mathcal A}W\,d\pi_K$ to probability
and call it $\rho$. Given this law accept with probability
$Y_l$. All normalizations below are positive for large $N$.
We prove

$$
 \boxed{\displaystyle
 \left|\log\frac{\int T_b\,d\mu_\beta}{s_b^R Z_0}
            +\log\Pr_\rho(l=0\mid{\rm accepted})\right|
          \le C_r(\varepsilon+x_b/h).}                             \tag{1}
$$

Furthermore the gauge marginal on accepting differs from
the physical top law in total variation by at most
$C_{r,c_0}(\varepsilon+x_b/h)$. The gauge marginal on
$l=0$ differs from the physical vacuum law by at most
$C_r\varepsilon$. At $h=q$ both errors are $O_r(\varepsilon)$.
The original top and the original vacuum need not be
close to one another.

## 2. Recovering each low coefficient after integration

Let $0\le f\le1$ be any measurable function of the links.
For each $0\le j\le d$ write

$$
 I_j(f)=\frac{x_b^{2j}}{Z_0}\int f p_{2j,h}\,d\mu_\beta,
 \qquad
 M_j(f)=
 \frac{K!P_{2K}}{(V\alpha_N)^K Z_0}
       \mathbb E_{\pi_K}[W f\mathbf1_{\mathcal A,\ l=j}] .
$$

Then for some fixed $c>0$,

$$
             |M_j(f)-I_j(f)|
          \le C_r\varepsilon I_j(f)+e^{-cV q^2}.                   \tag{2}
$$

At fixed field the sum of products on $\mathcal A,l=j$
is exactly $p_{2j,h}e_{K-j}(w)$, with $e_{K-j}$ the
elementary symmetric sum of the indicated weights.
Indeed exactly $K-j$ high factors are replaced by their
marked factors and every intervening factor is unmarked.
This identity holds also on fields forcing one or more
zeros. By distinct quartets (6) this proves the relative
comparison on the common event.

On its complement [coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
give probability at most $e^{-V q^2/3}$ in $\pi_j$
and $\pi_K$ for a sufficiently large fixed geometric
exponent. For $0\le a\le K$ the same pressure bound
gives

$$
 \frac{P_{2a}}{Z_0}
    \le x_b^{-2a}\frac{Z_{x_b}}{Z_0}
    \le\exp\!\left[2K\log(1/x_b)+
           C V(x_b^2+x_b/\beta+\beta^{-221/220})\right]
    = e^{o(Vq^2)}
$$

in the sense of an upper bound. Also
$K!/(V\alpha_N)^K\le1$ and $K\sqrt\varepsilon=o(V q^2)$.
Use $p_{2j,h}\le p_{2j}$ for $I_j$, and the clipped
weight for $M_j$. This proves (2) in the original
vacuum units, without needing the conditioned event
to have uniformly positive probability.

For $j=0$, $I_0(1)=1$. Summing (2) with $f$ replaced
by $fY_j$ gives the same comparison for the positive
sums over $0\le j\le d$, since $d$ is fixed. Their
target at $f=1$ has size at least one. Dividing by
the respective masses gives total variation error
$C_r\varepsilon$, by taking the supremum over
$0\le f\le1$. The gauge law given acceptance thus
recovers the normalized low terminal sum, while the
law given $l=0$ recovers the normalized vacuum.
The exact conditional probability is

$$
 \Pr_\rho(l=0\mid{\rm accepted})=
      \frac{M_0(1)}{\sum_{\substack{0\le j\le d\\{\rm low\ counts}}}
                                              M_j(Y_j)} .
$$

By the pointwise two-way comparison in massless
separation §4, $H_U(1,0)$ lies between
$e^{\pm r x_b/(2h)}$ times the low terminal sum
$\sum_{0\le j\le d,\ {\rm low\ counts}} x_b^{2j}p_{2j,h}^{Q_b}$.
This holds on singular fields by the undivided polynomial
argument there. It proves (1). Normalizing the two positive
densities gives an additional total variation error at most
$e^{r x_b/h}-1\le C_{r,c_0} x_b/h$ since $x_b/h\le2/c_0$.
This proves both assertions about gauge tests.

## 3. A bound on accepting with any low mark

Set $\eta=\beta^{-1/220}$. In these same units we have

$$
        \boxed{\Pr_\rho(l>0,\ {\rm accepted})\le C_{r,c_0}\eta .}    \tag{3}
$$

To verify it write $\overline P_b$ for the average of
$Q_b^TQ_b$ over the fine origins as in
[volume rank (1)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941**.
With $r_b=\lceil V\eta/b\rceil$ its norm exceeds
$C_r\eta$ with probability at most $e^{-r_b}$ under
each $\pi_j$ used in (2) with $j\le d$, by the leading
eigenvalue bound and Markov. The restricted density
$p_{2j,h}$ is translation invariant under translation
of the links. The trace-one matrix of massless separation
(4) transforms covariantly under the signed translations.
After integrating that inequality, averaging origins
therefore replaces the single-origin projection in the
trace by $\overline P_b$. On the exceptional event for
this projection use the trivial contraction bound,
$p_{2j,h}\le p_{2j}$ and the original $\pi_j$. Thus

$$
 I_j(Y_j)\le C_r\eta I_j(1)+e^{-r_b} x_b^{2j}P_{2j}/Z_0
                                  \qquad(1\le j\le d).
$$

The last term here needs a different comparison from (2),
since $V\beta^{-221/220}$ is larger than $r_b$.
Expanding by the number of low marks at threshold $h$
and bounding each higher odds by $h^{-2}$ yields

$$
 \frac{x_b^{2j}P_{2j}}{Z_0}
   \le \sum_{\substack{0\le a\le j\\{\rm low\ counts}}}
        I_a(1)\frac{(3V x_b^2/h^2)^{j-a}}{(j-a)!}
   \le (1+12V/c_0^2)^d
         \sum_{\substack{0\le a\le d\\{\rm low\ counts}}} I_a(1).
$$

This polynomial loss times $e^{-r_b}$ is at most $e^{-r_b/2}$
eventually. Sum the last estimates, use (2) in numerator
and denominator and $I_0(1)=1$ to get (3).

## 4. What the single count must still show

By [terminal normalization equivalence](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**, at this
fixed physical resolution uniform boundedness of every
normalized terminal coefficient with bounded gauge spectators
is equivalent to a uniform positive lower bound on
$\Pr_\rho(l=0\mid{\rm accepted})$ for any one allowed
sequence $h$. Indeed $2^{-R}\le s_b^R\le1$ and $x_b/h$
is bounded. Uniform positive probability of $l=0$ before
acceptance is a stronger sufficient condition.
By (3), even $\Pr_\rho(l=0)\ge c\eta$ suffices.
If $bh\to\infty$ and $\eta/\Pr_\rho(l=0)\to0$, (1) gives
convergence of the top ratio in (1) to one.
Conversely divergence of that ratio forces
$\Pr_\rho(l=0)/\eta\to0$ by (1) and (3).

For just the boundedness test one can omit the second
moment in $W$, clipping the remaining first term as before.
On the good event, by distinct quartets (2),(5), the ratio
of the weights is between fixed positive multiples of
$\exp[(3V x_b^4/\pi^2)\log(1/q)]$, independent of the
low count. Off the event both clipped contributions in
the units of (2) cost $e^{-cVq^2}$. The indicated common
factor and its reciprocal are $e^{o(Vq^2)}$ and the
mass of the zero outcome with the original weight is
$1+O_r(\varepsilon)$ there in the units of (2). Comparing
the two positive ratios proves the same boundedness
criterion. The two-sum weight was used for the vanishing
errors and the total variation statements.

The needed probability lower bound in the true gauge
mixture remains open. The experiment neither changes
the original terminal polynomial nor implies a cutoff
limit in physical units.

[Exact tests](check_overlap_single_count_dec13.py)
verify the restricted products with gaps and forced
zeros, acceptance, spectator normalization and the
comparison of probabilities.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
