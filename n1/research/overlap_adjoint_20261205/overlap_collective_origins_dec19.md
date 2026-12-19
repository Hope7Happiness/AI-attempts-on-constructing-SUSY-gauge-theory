# Four transverse projections of the thermal transport trees

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use (1)–(5) of [weighted words](overlap_collective_words_dec19.md)
at **40ff49004786869a5071c29f8765cf6e4eabd328**, with its
$\mathcal A,\chi,d\lambda,B,H$ and the metric weights
$d_e$ in [the real rotations (1)](overlap_collective_metric_dec19.md).
Here $P$ is the whole low projection. The result replaces all
individual path tests by a scalar moment over the original
positive links. Translation is used **before** estimating
measurable restrictions of the terminal readings.

## 1. A spatial moment

For fixed real $p>0$ and $0\le\eta<p$ restrict $\mathcal A$ by
$$
       \frac1V\sum_{\substack{e\\\mathrm{positive\ links}}}d_e^p
                                \le C_0 N^\eta .                     \tag{1}
$$
Write $\mathcal A_{p,\eta}$ for this event. For every fixed
positive integer $l$ define the exponent
$$
 \begin{aligned}
  a&=\frac{4+\eta}{p+4},\qquad
  c=\min\left(1,\frac{4+\eta}{p+1}\right),\\
  \Gamma_l(p,\eta)&=
      4l(1-a)-\frac43(3l-p-4)_+(c-a),
 \end{aligned}                                                       \tag{2}
$$
where the positive part is $\max(0,3l-p-4)$. For every
$\rho>0$ and sufficiently large $N$ the following holds at
each fixed physical origin with $X_P=\operatorname{Tr}(Q_b P Q_b^*)$:
$$
 \boxed{\displaystyle
     \int_{\mathcal A_{p,\eta}} X_P^l B\,d\lambda
                     \le C_{l,\rho} N^{-\Gamma_l(p,\eta)+\rho} H .}   \tag{3}
$$
All costs here refer to the same unmodified gauge law. In
particular (1) imposes no directional placement condition on
large link weights. The arithmetical exponents in (2) do not
use the probability of (1).

## 2. The exact geometry

Choose $R=N^\epsilon$ in the word estimate with $\epsilon>0$
small and fixed. Set $R'=12lR$. Give a positive edge length
$d_e^{-1}$ in both traversal directions. For an origin $s$
uniform on $\{0,\ldots,b-1\}^4$ use the original nested cells
translated by $s$, including the real seam signs. Use integer
lifts within one cell for the following distances. The width
$b=N/32$ is a power of three.

For direction $i$ let $m_i(s)$ be the largest ternary power
$r\le b$ with the following property, taking value one if
there is no such power. There exists at least one straight string of $r$ consecutive
positive links in direction $i$ with total length at most $R'$
whose three transverse coordinates agree with $s$ modulo $r$.
A single witness at any longitudinal start suffices even if
all other starts fail. If $r'$ is a ternary divisor of this
$r$, any $r'$ consecutive links in this witness have length
at most $R'$ by positivity and still have the congruences
modulo $r'$. Thus the test passes at the smaller scale too.
The value $m_i$ is a function of just the other three independent
origin coordinates.

Every tree ball of radius $R'$ has at most
$$
                        C\prod_{\substack{i\\\mathrm{axes}}}m_i(s)   \tag{4}
$$
sites. In fact each [root path](uv20_exact_blocking.md)
runs through the ternary digits from coarse to fine. At a
scale $r=3^j$ it contains at most two straight runs of length
$r$ per direction, on transverse coordinates congruent to
$s$ modulo $r$. This follows inductively since one coarse
step is the original straight product and the next digit
starts at that subcell's root. The union is a tree by
[the thermal tree proof §2](overlap_quartet_tree_dec19.md).
For a pair at distance at most $R'$ take the two suffixes
after their common vertex. Every whole run in a suffix
satisfies the defining test of $m_i$. Its total displacement
in direction $i$ over whole runs is at most
$2(1+3+\cdots+m_i)<3m_i$.
Each suffix may begin inside a run. For the remaining
positive integer length $u$ in that run choose the largest
ternary power $r'\le u$. It divides the original scale.
The transverse congruences therefore still hold and this
shorter run contains $r'$ consecutive links of total
length at most $R'$. Thus $u<3r'\le3m_i$. Combining the
two suffixes bounds the absolute displacement in each
direction by $12m_i$. This proves (4), including paths
through the seam. Orthogonal seam signs have no effect
on the length.

## 3. Averaging the four widths

At a fixed gauge field write $D_{\rm sum}=\sum_{e\ \mathrm{positive\ links}}d_e^p$, with counting measure on positive links.
For any string of $r$ links of total length at most $R'$,
convexity of $x^{-p}$ on $x>0$ gives
$$
     \sum_{\substack{e\\\mathrm{string}}}d_e^p
                            \ge r^{p+1}/(R')^p .                     \tag{5}
$$
At a fixed scale, strings of different transverse residue
triples use disjoint links. Therefore at most
$D_{\rm sum}(R')^p/r^{p+1}$ triples qualify, and no string qualifies
at $r>[D_{\rm sum}(R')^p]^{1/(p+1)}$. The uniform origin has uniform
residues since $r$ divides $b$. Thus
$$
 \mathbb E_s m_i^{3l}
  \le 1+\sum_{\substack{r=3^j\le b,\ j\ge0\\
            \mathrm{scales},\ r^{p+1}\le D_{\rm sum}(R')^p}}
                   r^{3l}\min\left(1,\frac{D_{\rm sum}(R')^p}{r^{p+4}}\right).
                                                                    \tag{6}
$$
This estimate is for the maximum over all possible strings,
with no union bound in the longitudinal coordinate.

On any fixed-factor relaxation of (1),
$D_{\rm sum}(R')^p\le C_l N^{4+\eta+p\epsilon}$. Use $a',c'$ of
(2) with $\eta$ replaced by $\eta+p\epsilon<p$.
Below $N^{a'}$ the geometric sum costs $C N^{3l a'}$.
Above it, (6) costs at most
$$
    C_l(1+\log N)
       N^{3l a'+(3l-p-4)_+(c'-a')}.
$$
Indeed $r\le C_l N^{c'}$ and the second branch in (6)
has exponent $3l-p-4$ in $r$.

The four quantities $m_i(s)$ are not independent. Hölder
on the product probability gives
$$
        \mathbb E_s\prod_{\substack{i\\\mathrm{axes}}}m_i^l
                \le\prod_{\substack{i\\\mathrm{axes}}}
                             (\mathbb E_s m_i^{3l})^{1/3}.           \tag{7}
$$
To verify this integrate one coordinate at a time. At
each step exactly three factors can involve that coordinate.
Take their third norms, leaving the fourth unchanged. Each
subsequent application to one of the third norms just
integrates its cube in the next coordinate and takes a
third root again. The missing coordinate in each factor
is the same throughout. This proves (7) without dropping
correlations among the four projections.

## 4. Inserting the count

The cutoff in (1) is a smooth function of its left side
divided by $C_0N^\eta$, one up to one and zero above two.
Its derivatives of any fixed order cost a constant by
the relative derivative bound on each $d_e$ in the metric
proof. Use it in (5) of weighted words for $T=P$ and
$\widetilde B=B$. The left side at origin zero equals
the mean of the left sides at all $s$ by translation
covariance, as in [the translated-origin identities (1)–(3)](overlap_mark_origin_average_dec17.md).
Indeed each of the original event, index, spatial tests, (1)
and scalar weight is translation invariant. The projection
conjugates by translation with the thermal spin sign, and
terminal root signs cancel in the trace. This is a change
of variables in one integral.

On the right, $\sum_x p_P(x)^2=4q+2h$ in site counting
measure, so by (4) and $2p_P(x)p_P(y)\le p_P(x)^2+p_P(y)^2$,
$$
                 Y_P(R')\le\frac{C_{q,h}}V
                              \prod_{\substack{i\\\mathrm{axes}}}m_i(s).
$$
We may discard $\chi$ on its common enlarged support since
the remaining terms are nonnegative. Keep the relaxed
moment bound. Equations (6)–(7) now give the mean of
$Y_P(R')^l$ at most
$$
        C_{l,q,h}(1+\log N)^{4/3} N^{-\Gamma_l(p,\eta+p\epsilon)} .
$$
Use (2) of weighted words for its integrated cost, first
choose $\epsilon$ small by continuity of (2) here and then
absorb the logarithmic powers in the remaining $N^\rho$.
This proves (3). No direction-dependent source or choice
of a favorable origin has been substituted.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
