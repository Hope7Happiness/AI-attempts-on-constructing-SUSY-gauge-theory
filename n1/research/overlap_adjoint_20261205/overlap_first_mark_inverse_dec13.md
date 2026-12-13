# The first marked quartet and the full massless inverse norm

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

The [conditional massless estimate (2) of Li Botao and
ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7676713805)
at **2e304602a1040db9a389b5f5fcf8d2ed04d8318c** follows
in §3. We give a necessary and sufficient moment condition
and localize it to a smaller spectral interval.

## 1. Normalization from the upper interval

Use [ordered inverse (1)–(6)](overlap_ordered_inverse_dec13.md)
**c13de080bd9a1a0f36ef8389fa83779c8ed72e21**
and [the original joint probabilities §1](overlap_logarithmic_cost_dec13.md)
**fab3712802ffa5f5e131a1cf3d86986ab8e60672**.
Keep the original thermal adjoint half overlap with its smooth
collar and positive Majorana exponent. Take $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
$q=(\log\beta)/\sqrt\beta$ and $\varepsilon=(\log\beta)^3/\beta$.
Use $v_i$ for the squared singular value of $D$ on quartet $i$.
For free links with the same seam write

$$
          \alpha_N=\frac1V\sum_{i\ {\rm free\ quartets}}
                            \frac{1-v_{i,\rm f}}{v_{i,\rm f}} .
$$

Thus $0<c\le\alpha_N\le C$ by
[two-sided counts §§1,4](overlap_two_sided_counts_dec13.md)
**0eeb6135d6be34c96628ee3cb760d2d26f2ae571**.
On the common geometric good event we have

$$
 \left|\frac1V\sum_{\substack{v_i>q^2\\{\rm quartets}}}
                       \frac{1-v_i}{v_i}-\alpha_N\right|
                                   \le C\varepsilon .               \tag{1}
$$

Indeed use the weights $w_i=2w_i(q)-w_i(\sqrt2 q)$ from
that §4. Their sum per volume differs from $\alpha_N$
by at most $C\varepsilon$. For $v_i\le q^2$ there are at
most $C V q^4$ terms of size at most $2/q^2$. For $v_i>q^2$
the difference from the odds is nonnegative in the direction
$(1-v_i)/v_i-w_i$ and is at most $2q^4/v_i^3$ by the
identity for $1-d_i$ there. On $t<\sqrt{v_i}\le2t$ starting
at $t=q$ there are at most $C V t^4$ terms. Summing
$C V q^4/t^2$ dyadically gives $C V q^2$. On exceptional
fields the sum in (1) divided by $V$ is at most $3/q^2$.

Let $i$ now denote the unique mark under $\pi_1$. With
$P_{2j}=[m^{2j}]Z_m$, multiply the single-mark density by
$v_i/(1-v_i)$ on $0<v_i<1$ to recover the unmarked product.
In the reverse direction the odds turn the vacuum into
the marked product on $v_i>0$, including zero weight at
$v_i=1$. Consequently

$$
 \frac{P_2}{V P_0}\Pr_{\pi_1}(v_i>q^2)
  =\frac1V\mathbb E_0
     \sum_{\substack{v_i>q^2\\{\rm quartets}}}
                      \frac{1-v_i}{v_i}
  =\alpha_N+O(\varepsilon).                                        \tag{2}
$$

Here $\mathbb E_0$ uses the physical vacuum density $p_0/P_0$
against $d\mu_\beta$. The error includes the exceptional
probability at most $e^{-V q^2/3}$. In particular the probability
in (2) is strictly positive eventually, with no uniform lower
bound assumed.

## 2. The low interval is measured by a different moment

In this section $A=\mathrm{chir}\,D$ and $K$ is the full
geometric parametrix at zero. For $1\le p\le2$ write

$$
 e_p=
 \begin{cases}
 \beta^{-1/2}&1\le p<2,\\
 \sqrt\varepsilon&p=2.
 \end{cases}
$$

For every $0<\delta\le q$ the following bound holds with
constant independent of $\delta,N$:

$$
 \boxed{\begin{aligned}
 &\left|
  \left(\frac{\mathbb E_0\|A^{-1}-K\|_p^p}{4V}\right)^{1/p}
  -
  \left(\frac{P_2}{V P_0}\mathbb E_{\pi_1}
       \left[\frac{v_i^{1-p/2}}{1-v_i}\,
                    \mathbf1_{0<v_i\le\delta^2}\right]\right)^{1/p}
       \right|\\
 &\hspace{25mm}\le C_p\left[e_p+
       \mathbf1_{\delta<q}\frac{q^{4/p}}{\delta}\right].
 \end{aligned}}                                                     \tag{3}
$$

All restricted integrands are taken as zero off their indicated
interval. The endpoint zero is excluded also for $p=2$.
The [untwisted nullity argument §4](../joint65_20261211/overlap_current_hierarchy_dec12_second.md)
**8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a**
gives nullity a multiple of four. Hence the ordinary undivided
two-source coefficient vanishes on vacuum-null fields.
On positive fields the physical inverse with its charge is
$D^{-1}C^{-1}=A^{-1}\mathrm{chir}\,C^{-1}$. The last factor
is unitary. The saturated four-source term at zero is separate.

In fact, summing once per quartet, the $p$th power of the
second root in (3) is exactly

$$
 \begin{aligned}
 &\frac1V\mathbb E_0
    \sum_{\substack{0<v_i\le\delta^2\\{\rm quartets}}}v_i^{-p/2}
  =\frac1{4V}\mathbb E_0
     \|\mathbf1_{\{|D|\le\delta\}}A^{-1}\|_p^p .
 \end{aligned}                                                       \tag{4}
$$

This is the same replacement of one factor as in (2).
On a vacuum-null field a positive single-mark product has
its mark on the zero and gives zero in (3). In particular
the inverse on the right exists almost surely and its stated
moment is finite at every cutoff.

Use the triangle inequality in the probability $L^p$ norm
with values in the Schatten class, with common factor
$(4V)^{-1/p}$. The difference after removing the low inverse
in (4) consists of the high error of ordered inverse (2),
the negative of $K$ on rows with $|D|\le q$, and the inverse
on $\delta<|D|\le q$. The first costs $C_p e_p$. The low
rows of $K$ have rank at most $C Vq^4$ and squared
Hilbert–Schmidt norm at most $C Vq^2$ on the good event by
ordered inverse (4) and the count. Thus their cost is
$C_p q^{4/p-1}$ by Hölder, absorbed in $C_p e_p$.
On the exception use $\|K\|\le C\sqrt\beta$ and its
exponentially small probability. The intervening interval
costs at most $C_p q^{4/p}/\delta$ by the mean count,
and is empty when $\delta=q$. This proves (3).

Consequently for any choice
$q^{4/p}/e_p\le\delta\le q$ (a nonempty interval eventually),
the full normalized mean $p$th power tends to zero **if and
only if**

$$
 \frac{\mathbb E_{\pi_1}
       [v_i^{1-p/2}\mathbf1_{0<v_i\le\delta^2}]}
        {\Pr_{\pi_1}(v_i>q^2)}
                  \longrightarrow 0 .                             \tag{5}
$$

Indeed $1\le(1-v_i)^{-1}\le(1-q^2)^{-1}$ in (3), and (2)
bounds the remaining prefactor above and away from zero.
For $p=1$ the numerator can therefore use
$\delta=\beta^{-3/2}(\log\beta)^4$ and the weight $\sqrt{v_i}$.
For $p=2$ one may use $\delta=\sqrt{\log\beta/\beta}$
and count only strictly positive marked values there.
No bound for a ratio of exponentially small probabilities
has been inserted.

## 3. The conditional estimate and equal positive masses

For the original vacuum, exactly

$$
 \begin{aligned}
 \frac{\mathbb E_0\operatorname{Tr}(D^\dagger D)^{-1}}{4V}
 &=3+\frac{P_2}{V P_0}\Pr_{\pi_1}(v_i>0)\\
 &\le 3+\frac{P_2}{V P_0}.
 \end{aligned}                                                       \tag{6}
$$

Use $1/v_i=1+(1-v_i)/v_i$ and the same factor replacement.
In (4) at $\delta=q$, Hölder in the joint sum and integral
gives at most $C_p q^{4-2p}$ times the right side of (6)
to power $p/2$, by the mean count. Thus for $1\le p<2$

$$
 \frac1V\mathbb E_0\|A^{-1}-K\|_p^p
 \le C_p\left[\beta^{-p/2}+
   q^{4-2p}\left(3+\frac{P_2}{V P_0}\Pr_{\pi_1}(v_i>0)\right)^{p/2}
       \right].                                                    \tag{7}
$$

In particular an upper bound on $P_2/(V P_0)$ suffices
for vanishing here, without needing it in (5). The trace
norm at $p=1$ controls absolute traces against every unit
operator-norm spectator. This gives the proposed estimate
with the strengthened leading term.

For equal sea and test masses $0<m\le1$, use
$A=\mathrm{chir}\,D_m$ and $K$ at this mass. In (3) replace
the probability on the first term by the massive sea and
the expression **under the second root** by

$$
 \frac1{Vm^2}\mathbb E_m
  \sum_{\substack{i\in S,\ v_i\le\delta^2\\{\rm marked\ quartets}}}
   \frac{[v_i+m^2(1-v_i)]^{1-p/2}}{1-v_i}.                          \tag{8}
$$

This time zero is included. Given the field, the probability
of each mark is $m^2(1-v_i)/[v_i+m^2(1-v_i)]$, giving exactly
the massive version of (4) with projector still on $|D|$.
The other bounds apply since $|D_m|\ge|D|$ and the count
and high error are uniform. Likewise the parenthesis in
(7) becomes $3+(1-m^2)\mathbb E_m|S|/(Vm^2)$ by the
same conditional expectation. Neither (5) nor (8) is
evaluated here at a physical cutoff sequence. The higher
saturation coefficients and the physical rescaled limit
remain open.

[Exact tests](check_overlap_first_mark_inverse_dec13.py)
verify the identities on mixtures including zeros and ties,
and the powers of the thresholds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
