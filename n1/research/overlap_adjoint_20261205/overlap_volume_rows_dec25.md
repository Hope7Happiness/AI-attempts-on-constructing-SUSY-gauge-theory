# Variation at physical resolution in terms of three vacuum quotients

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [variation (1)–(5)](overlap_volume_variation_dec25.md)
at **ca2c77e2f070132a72a34d2eff77a7a4fe451b10**,
[tiles (1)](overlap_volume_tiles_dec25.md)
and [trajectory §4](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**.
The number of external slots will be fixed. All spatial
locations and all the multipliers in the variation can
vary with both cutoffs. We retain the three different
powers of the side from [copies (3)](overlap_volume_copies_dec25.md).

## 1. Choice of an intermediate level

Use the nonnegative logarithms $D_0,D_1,D_2$ of
[switch §2](overlap_volume_switch_dec25.md) on this
same experiment. Put
$$
              R=\max(1,D_0,\sqrt{D_1},\sqrt[3]{D_2}),
 \qquad       j=\max(s,\lceil\log_L(R/(n_0 d))\rceil),
$$
where $s$ is the largest output level. Then
$$
   R\le n_j,\qquad
   L^{j-s}\le L\max(1,R/n_s),\qquad
   R\le 1+(C_{L,h}+w_0)V_0 .                                      \tag{1}
$$
The last inequality uses [Haar (1)](overlap_volume_haar_dec25.md).
For fixed $s$ the upper bound on $j$ from this line is
at most $\lceil 3\log_L d\rceil+C_s$ with a fixed
constant. The onset for all such intermediate levels
can therefore be imposed in advance as in variation §3.
In particular there is no choice of $j$ depending on
the gauge draw.

At level $j$ take at most $p$ sites and use the least
power $b$ of three greater than $(2B+2)p$, with the
margin $B$ of variation §2. For $p\ge1$ and
$b\le n_j/32$ the offset argument there and tiles (1)
give the following contributions to the logarithm
before adding the comparison error.
$$
 \begin{aligned}
 \frac{|I|}{M}(P-D)&\le p b^4(C_{L,h}+w_0 L^{-4j}),\\
 \frac{m_4}{M_4}D_0+
 \frac{m_{41}}{M_4M_1}D_1+
 \frac{m_{412}}{M_4M_1M_2}D_2&\le p(b+b^2+b^3).
 \end{aligned}
$$
Here each projection counts at most $p$ tiles, even when
two sites are nearly a full period apart on a chosen lift.
Add the word weight $2^{6p}$ and the delayed error as
in variation (2). At $n_j<32 b$ use the direct bound
there. Thus in both cases the variation of **each**
level-$j$ coefficient on at most $p$ sites in cell units
is bounded by
$$
                     \exp\{C(1+w_0)p^5\}.                          \tag{2}
$$
This uses the full centered coefficient norm, including
the empty term and every saturated sector.

## 2. Pullback to those sites

For $0\le l\le s$ consider one site, spin and color
row at level $l$ of $B_{l,j}$ in
[the joint row identity](overlap_division_variation_dec24.md).
Each level of [the column](overlap_occupied_stationary_dec24.md)
uses a probability on displacement paths, a factor
$L^{3/2}$ and a real wave. At a specified initial site
the path probabilities over **all** iterated choices
still sum to one. In particular for each resulting
endpoint $v$ their sum $p_v$ is independent of the links
and satisfies $\sum_{v\ {\rm sites}}p_v=1$.
Any dependence of the arguments of the transport on
the history leaves its operator norm one. The same is
true of the signed product of all transports. Thus
at this endpoint and at each of the three final colors
the absolute row entry is at most
$$
 p_v L^{3(j-l)/2}
       \exp\left(\tfrac12\sum_{\substack{l\le u<j\\\mathrm{levels}}}
                                       z_u\right).
$$
There is only one spin. For every $\epsilon>0$ the sum
of the **suprema** of all these entries costs at most
$3C_{\epsilon,L,h}L^{(3/2+\epsilon)(j-l)}$
by trajectory §4. The color count is applied once
after the product. A stepwise absolute matrix product
with a color count per level is unnecessary.

Take $p$ prescribed slots at levels $l_i\le s$, with
the physical factor $a_{l_i}^{-3/2}$ on each. Denote
by $T$ their centered coefficient on one history
in those units. Expanding the pullbacks, applying
(2) on the sites in each summand, and restoring
the scales gives
$$
 \boxed{\begin{aligned}
   \frac1{\mathcal Z}\int |T|\,d\mu
    &\le e^{C(1+w_0)p^5}
              (3C_{\epsilon,L,h}a_j^{-3/2} L^{\epsilon j})^p\\
    &\le C_{p,s,\epsilon}
               \max(1,R/n_s)^{(3/2+\epsilon)p}.
 \end{aligned}}                                                     \tag{3}
$$
Indeed $a_l^{-3/2} L^{3(j-l)/2}=a_j^{-3/2}$.
The integration and the original denominator are
exactly those of variation §1. The bound is simultaneous
in all slots and includes products with any additional
Borel multiplier of norm at most one on the full
history. For any sum of such rows use the product of
the sums of suprema of their coefficients as in
variation (5).

For the raw coefficient restore the whole two-form of
[mixed raw (1)](overlap_mixed_raw_dec25.md) on the
list. The kernel on a pair at $l_i,l_k$ is bounded by
$\rho^{2(N-s)}$ in cell units by the two contractions
from those levels. After the physical factors this
costs at most $a_s^{-3}\rho^{2(N-s)}$.
Each nonempty partial pairing has at least one such
gain, and the unpaired slots obey (3). Thus the
variation of the difference is bounded by the last
line of (3) times $C_{p,s}\rho^{2(N-s)}$.
This includes cross-level contacts at coincident
positions.

In particular the unconditional cost in (3) at fixed
resolution is bounded by $C_{p,s,\epsilon}d^{(9/2+3\epsilon)p}$.
If copies (3) holds it is bounded independently of the
period. The former estimate still grows, and the
dependence on $p$ in (2) does not give an analytic
radius uniform in degree. Neither use of (3)
covers the shrinking renormalized insertions by
itself.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
