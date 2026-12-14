# The first ordered overlap quartets and a pressure bound on every remaining position

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. The ordered products

Use the [consecutive marks §§1–3](overlap_consecutive_marks_dec13.md)
**797f02f5e6892ae68f61860e22e739eb0ddeefce**
and [volume rank (1)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941**.
Keep the thermal adjoint half overlap $D$, periodic links and
spatial spin, antiperiodic time, smooth collar $d\mu_\beta$,
positive Majorana exponent and original auxiliary division.
Take $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed
positive compact interval and $\eta=\beta^{-1/220}$.
Use any ternary width $b\le N/32$, $n=N/b$ and any fixed
choice of $k$ sites on this grid. Their transported rows $Q$
have rank $4l$, $l=3k$. Take $0<\epsilon<4$ fixed and
integers $l\le K\le N^{4-\epsilon}/4$.

Order the squared singular values of $D$ once per quartet,
$v_1\le\cdots\le v_{3V}$. With $p_0$ the vacuum density,
$p_m$ the homogeneous insertion at mass $m$, and $Z_m$
its integral, put

$$
 \begin{aligned}
 p_m&=\prod_{i\ {\rm quartets}}(v_i+m^2(1-v_i)),\\
 F_i(t)&=\prod_{\substack{i\le d<i+l\\{\rm ordered\ quartets}}}
          (v_d+t(1-v_d))
      \prod_{\substack{d<i\ {\rm or}\ d\ge i+l\\{\rm other\ quartets}}}v_d,\\
 R_{i,j}&=\prod_{\substack{i\le d<i+j\\{\rm ordered\ quartets}}}(1-v_d)
      \prod_{\substack{d<i\ {\rm or}\ d\ge i+j\\{\rm other\ quartets}}}v_d .
 \end{aligned}
$$

Use $i=1,K+1$ in $F_i$. Let $p_{2j}^{Q}$ be the
coefficient of $x^{2j}$ in the original terminal insertion
$p(xQ^TQ)$. In particular the scalar used in
[all-weight supremum (1),(4)](overlap_all_weight_supremum_dec13.md)
**d602d6f8eb6379a033603e6922dfbb6c0ac78212**
uses $x=x_b=2/(b+1)$. Write $[t^j]$ for coefficient
extraction and $\int$ for the gauge integral against $d\mu_\beta$.

Uniformly for $1\le j\le l$ at sufficiently large $N$,

$$
 \boxed{\begin{aligned}
 \int p_{2j}^Q\ \le{}&
   [t^j]\int F_{K+1}(t)\\
 &+ C_\epsilon\eta\min\left(
      k[t^j]\int F_1(t),\
      j\binom lj\int R_{1,j}\right).
 \end{aligned}}                                                       \tag{1}
$$

This uses a trace bound across the first $K$ positions
together. It has no factor $K$ in the second line.
The first line can be charged to the original homogeneous law.
For $0<x\le m\le1$,

$$
 \boxed{\begin{aligned}
 0\le\frac{\int p(xQ^TQ)}{Z_0}-1
 &\le C_\epsilon k\eta\left(\frac{\int F_1(x^2)}{Z_0}-1\right)\\
 &\quad+
 \left[1+\frac{x^2}{m^2}
          \left(\left(\frac{Z_m}{Z_0}\right)^{1/(K+1)}-1\right)
                                                      \right]^l-1 .
 \end{aligned}}                                                       \tag{2}
$$

The first term may instead be bounded using the other
entry in the minimum in (1), summed with $x^{2j}/Z_0$.
The same upper bounds apply to absolute integrals with any
gauge spectator bounded by one multiplying the nonnegative
coefficients or the excess over $p_0$.

## 2. Averaging a hit of the first $K$ positions

At fixed links let angle brackets average the translated
row tests over the $V$ fine origins, with all seam signs.
Write $\overline P_b$ for the origin average of the entire
grid projection. By translation of the roots separately,
$\langle Q^T Q\rangle=(k/n^4)\overline P_b$ as in
[conditional low marks §3](overlap_conditional_low_marks_dec13.md)
**489b35a2e13f97e638ec64b01c4f20374acca464**.
Use $X_b=\operatorname{Tr}_{4K}\overline P_b/(12n^4)$,
where $\operatorname{Tr}_{4K}$ is the sum of the largest
$4K$ eigenvalues.

First suppose $D$ invertible. The [November polarity and
overlap identities, lines 14–20, 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86** give $2D-1$
unitary on the admitted fields. Consequently $D^{-1}-1$
is anti-Hermitian and its squared singular values are
$w_i=(1-v_i)/v_i$. The chiral off-diagonal block has
each $w_i$ twice. Use the negative chiral pair projections
$\Pi_i$ of consecutive marks (3)–(4), with any splitting
of ties held fixed over all origins.

That proof compresses the positive square on the negative
chirality after dropping a positive-side projection.
The ordered eigenvalues can only increase. The square root
of the determinant for the resulting compression is multiaffine
in the individual pair weights, giving the probability
$\pi_Q$ on size-$l$ subsets $S$ there. In particular

$$
 p_{2j}^Q \le p_0\,\mathbb E_{\pi_Q}
                 [t^j]\prod_{i\in S}(1+t w_i),\qquad
 \Pr_{\pi_Q}(i\in S)=\tfrac12\operatorname{Tr}(\Pi_i Q^T Q).
$$

Extend each pair projection by zero on the other chirality.
For $q=|S\cap\{1,\ldots,K\}|$ this proves

$$
 \left\langle\mathbb E_{\pi_Q} q\right\rangle
   =\frac{k}{2n^4}
       \operatorname{Tr}\left(
           \left(\sum_{\substack{1\le i\le K\\{\rm pairs}}}
                  \Pi_i\right)\overline P_b\right)
   \le 6k X_b .                                                       \tag{3}
$$

The product terms using none of these $q$ positions cost
at most $[t^j]F_{K+1}$ after restoring $p_0$, by ordering.
Those using at least one cost at most
$q[t^j]F_1$. They also cost at most
$q\binom{l-1}{j-1}R_{1,j}$, by specifying one such position
then choosing the other $j-1$. Thus (3) gives the second
line of (1) with $C X_b$ before gauge integration.

Now take $\dim\ker D=4z>0$. If $z>j$ or $Q$ is deficient
on the kernel, the coefficient vanishes. Otherwise use
consecutive marks (5) and the singular comparison following it.
With $\Pi_0$ the projection on the entire kernel,

$$
 p_{2j}^Q
 \le \frac{\operatorname{Tr}(\Pi_0 Q^TQ)}{4z}
       \min\left([t^j]F_1,\binom{l-z}{j-z}R_{1,j}\right).
$$

Indeed the kernel volume is at most the indicated mean
projection by the arithmetic-geometric mean and contraction.
The remaining ordered squared frequencies are bounded by
$w_{z+1},\ldots,w_l$, with the high vacuum product retained.
The mean projection averaged over origins is at most
$3kX_b/z$, since $z\le K$. Also
$\binom{l-z}{j-z}/\binom lj\le j/l$ and $F_{K+1}=0$ on
these fields. This proves both estimates through saturation.

## 3. Paying the exceptional sets relative to the ordered products

The original gauge integral is unchanged by the origin
average of $p_{2j}^Q$. Write $p_{2j}=[m^{2j}]p_m$ and
$P_{2j}=\int p_{2j}$. For either $B=R_{1,j}$ or
$B=[t^j]F_1$, exchanging marked and unmarked factors gives

$$
       0\le B\le p_{2j}\le\binom{3V}j R_{1,j}\le\binom{3V}j B .
$$

Use the probability with density $p_{2j}/P_{2j}$.
The [homogeneous coefficient range (1)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
includes $j\le l$ since $j_{\rm f}(1/2)\ge cV$ for the
free mean mark count. Equations (1) of volume rank and (6)
of conditional low marks apply at $4K$ and
$r_b=\lceil V\eta/b\rceil$. In the latter proof the trace
rank and the coefficient count may differ here. Indeed
apply volume rank at rank $4K$ under the indicated
coefficient law, restricting the recursion to widths
at most $b$. For every word length parameter $\ell\le b$
the moment error in volume rank (3) still uses
$r_b\ell/V\le\eta+\ell/V$. Likewise in the longitudinal
run argument all child widths are at most $b$.
Thus $\|X_b\|_{L^{r_b}}\le C_\epsilon\eta$ on this law.

The density of $B/\int B$ relative to this law is bounded
by $\binom{3V}j$ and has mean one. Hölder gives

$$
 \frac{\int X_b B}{\int B}
   \le C_\epsilon\eta\binom{3V}j^{1/r_b}\le C'_\epsilon\eta,
 \qquad
 \frac{j\log(3V)}{r_b}
 \le C (j/V)^{3/4}\frac{\log(3V)}{\eta}\longrightarrow0 .
$$

Here $j\le3(N/b)^4$ and $j\le N^{4-\epsilon}/4$.
A zero integral needs no division. This proves (1)
without an additive error in vacuum units.

## 4. The remaining positions

On invertible fields $p_m/p_0\ge(1+m^2 w_{K+1})^{K+1}$.
Consequently, for $\lambda=x^2/m^2\le1$,

$$
 \frac{F_{K+1}(x^2)}{p_0}
 \le(1+x^2w_{K+1})^l
 \le\left[1-\lambda+\lambda(p_m/p_0)^{1/(K+1)}\right]^l .
$$

The last function of $p_m/p_0$ is increasing and concave
by its nonnegative expansion in powers between zero and one.
Under $p_0\,d\mu_\beta/Z_0$ the mean of this ratio's argument
is at most $Z_m/Z_0$. Singular fields give zero to
$F_{K+1}$, even when they give a positive $p_m$.
Jensen and (1) prove (2). The same proof bounds the first
line of (1) by $\binom lj m^{-2j}Z_0(Z_m/Z_0)^{j/(K+1)}$
for every $0<m\le1$.

For fixed $k$, $b=N/32$, take $K=\lfloor N^{4-\epsilon}/4\rfloor$.
If $\log(Z_{x_b}/Z_0)=o(K)$, the second line of (2) tends to
zero. The same holds if for some $x_b\le m\le1$,

$$
        \log(Z_m/Z_0)/(K+1)-2\log(m/x_b)\longrightarrow-\infty .
$$

Under either condition a nonvanishing integrated excess
along a subsequence requires $\int F_1(x_b^2)/Z_0-1$
at least a positive constant times $\beta^{1/220}$ there,
provided the excess is bounded below by a positive constant.
Conversely an ordered excess $o(\beta^{1/220})$ then forces
the whole contact-normalized source error of all-weight
supremum (4) to vanish. Its test includes arbitrary site
weights and bounded gauge spectators.

The available pressure error of order $V\beta^{-221/220}$
in the logarithm does not supply either pressure hypothesis
for this choice of $K$. Control of the first ordered products,
including the charged sectors, also remains open.

[Exact checks](check_overlap_ordered_pressure_dec13.py) test
compressed coefficients, the two hit bounds, zero sectors,
and the pressure inequality in the original normalization.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
