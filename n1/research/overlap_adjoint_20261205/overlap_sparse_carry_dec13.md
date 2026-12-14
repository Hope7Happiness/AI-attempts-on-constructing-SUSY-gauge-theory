# Transport across ternary cell boundaries at the overlap pressure precision

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. A common event for the original hierarchical rows

Keep [exact blocking §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**,
$N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a
compact positive interval and $N$ sufficiently
large. Use the full adjoint half overlap $D$ with
smooth gauge collar, periodic gauge and spatial
spin, antiperiodic time spin, original positive
exponent and unchanged doubled auxiliary division.
Use the pressure error scale of
[coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**,

$$
               s=\beta^{-221/220},\qquad
               \tau=(s/\beta)^{1/5}=\beta^{-441/1100}.
$$

Write $\mathbb P_{\rm g}$ for pure gauge probability
with the overlap collar. For every fixed $B>0$
there is an event of complement probability at
most $\exp(-B V s)$ under $\mathbb P_{\rm g}$
on which the following bounds hold simultaneously
for **every** ternary width $b\le N/32$ and every
origin. Write $Q_b$ for the actual coisometry of
the whole grid and $2R=12V/b^4$ for its row count.
Let $T_\mu$ be a forward adjoint covariant shift
including the spin seam. At each fine site $x$
use the Hilbert–Schmidt norm on the matrix of
the twelve incoming rows of $Q_b^T$. In particular
that norm equals $\sqrt{12}/b^2$. Then

$$
 \boxed{\displaystyle
  \frac1V\sum_{x\ {\rm sites}}\sum_{\mu\ {\rm axes}}
  \left(\frac{b^2}{\sqrt{12}}\,
         \|[(T_\mu-1)Q_b^T](x)\|_{\rm HS}\right)^j
     \le C_B(b^{-1}+\tau),\qquad j=1,2 .}                            \tag{1}
$$

In particular $\|D Q_b^T\|_{\rm HS}^2/(2R)\le
C_B(b^{-1}+\tau)$ by the polar comparison
$D^\dagger D\le162\sum_{\mu\ {\rm axes}}(1-(T_\mu+T_\mu^\dagger)/2)$
of [two-sided counts (2)](two_sided_low_mode_count.md)
**d99972aa42c991a3c4990bc64b7ed5df99848bba**.
Both powers in (1) concern the same fixed
untranslated grid on any one field in the event.
The new input beyond total face energy is the
joint rectangle estimate **before** coloring all
fine translates.

## 2. Rectangles on a sparse grid

Use the original pure overlap version of
[wide rectangles §4](../november_majorana_transfer_20261201/wilson_wide_rectangles_dec13.md)
**2dfba55654652d65de6c681298b380dbd0a97a09** by
OpenAI Codex /root/wilson and
[iterated transport §§2–3](../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md)
**39a4a226476f115a47c27bcb87b40091df1b7578** by
OpenAI Codex /root/wilson_review. Their transfer
to the original smooth collar is also used in
[overlap rectangle moments §1](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**.

For a fundamental coordinate rectangle of sides
$d,l$ at $y$ let $X(y)=\beta|1-U_{d\times l}(y)|^2/(dl)$
in unit quaternions. For a family $\mathcal F$
of such rectangles with fixed orientation,
disjoint elementary gap-bond coordinates in the
long direction and avoiding one omitted gap,
the cited product expansion at threshold zero gives

$$
      \log\mathbb E_{\rm g}
       \exp\!\left(c\sum_{y\in\mathcal F\ {\rm starts}}X(y)\right)
                \le C N^3(1+\log\beta)+C|\mathcal F| .              \tag{2}
$$

Indeed the subset estimate with signed coordinate
tilts costs $C$ per selected rectangle plus the
common first term. Expanding the product of
$1+(e^{cX}-1)$ and summing the integer thresholds
retains these costs for small fixed $c$. The
iterated proof applies with $p=6$ for
$d\le l$, $d\le C_*\beta^{5/12}$, $l\le C_*\sqrt\beta$
at fixed $C_*$. We only need both sides at most
a fixed multiple of $\tau^{-1}$, and $441/1100<5/12$.
The omission of one gap can be removed with half
the $c$ in (2) by Jensen over all cuts, since each
rectangle survives with fraction $1-l/N\ge1/2$.

Fix a ternary $\ell\le\tau^{-1}$ dividing $N$.
Let $y$ run over the $V/\ell^4$ roots of a grid
of side $\ell$ and let $z$ range over an integer
cube of radius $C_0 t$ with $1\le t\le2\ell$
dyadic and $C_0$ a sufficiently large fixed integer.
Allow any fixed offset of this cube and any grid
origin. Use the list of starts $y+z$ with all
multiplicities, $d,l\le C_1\ell$ at fixed $C_1$.
This list can be partitioned into at most $C t^2$
families as in (2) before the cut. Indeed two
conflicting rectangles must have identical two
transverse coordinates and their other two starting
coordinates must differ by at most $C_1\ell$ on
the circle. For each start there are at most a
fixed number of possible neighboring roots in
all four coordinates together. In each such cube,
the two fixed transverse coordinates leave at
most $C t^2$ starts. Greedy coloring proves the
claim, including repeats. By Hölder with these
colors, (2) and Markov, outside pure probability
at most $e^{-(B+1)Vs}$ for this list,

$$
 \frac{\ell^4}{V t^4}
       \sum_{\substack{y\ {\rm grid\ roots}\\ z\ {\rm cube\ offsets}}}
           |1-U_{d\times l}(y+z)|^2
       \le C_B\frac{dl}{\beta}
                    \left(1+\frac{\ell^4s}{t^2}\right).             \tag{3}
$$

In detail the total scaled sum is bounded by
$C V t^4/\ell^4+C t^2[N^3(1+\log\beta)+(B+1)Vs]$
before division. The first term in brackets is
$o(Vs)$. All lists together cost only a polynomial
in $N$ in the probability union, including all
offsets modulo $N$, sides, orientations and origins.
Thus (3) holds simultaneously with the probability
in §1. In particular any distribution of the offsets
with point masses at most $C/t^4$ in such a cube
gives the same upper bound for its average.

## 3. Transporting one closed path through successive translations

Use the translation construction of
[carry loop filling (2)](carry_loop_filling.md)
**5135c564f4680b6cb7ca59ad900b9872663da345** with
whole straight runs. At a fixed internal edge
position in an $\ell$-parent, cancel the common
path to this parent. The two paths to the upper
endpoint, one including the joining edge, are
positive monotone with the same endpoints and
length at most $4\ell$. The fundamental closed
path is denoted $\gamma_y$. The spin seam is flat
on its lift. The original hierarchy splits each
path into a bounded number of runs of each length
$1,3,9,\ldots,\ell$ by splitting a double step
in a ternary digit. In particular the sum of
square roots of their lengths is at most $C\sqrt\ell$.

Translate the whole closed path by successive
independent integer vectors uniformly drawn from
$\{0,\ldots,2t-1\}^4$ at dyadic $t=1,2,\ldots$
below the first dyadic $T\ge\ell$. Before step
$t$ the displacement has maximum norm at most
$C t$ and atoms at most $t^{-4}$ by convolution,
also at $t=1$ with displacement zero. Translate
one axis at a time. Each run of length $l$ sweeps
one rectangle of sides $l$ and at most $2t$
or makes zero chord contribution if parallel.
The connectors at adjacent runs cancel, leaving
a conjugation at the base. By unitary invariance
and the triangle inequality the original chord
is bounded by all the swept chords plus the
final translated chord.

Condition on the step vector, independently of the
earlier displacement. Every nonempty swept rectangle
therefore has the offset law allowed after (3),
including fixed changes of base and orientation.
In root mean square over grid roots and the
auxiliary displacements, the total at this step
is bounded using the triangle inequality by

$$
    C_B\sqrt{\ell t/\beta}
                  \left(1+\ell^2\sqrt{s}/t\right).
$$

At the final translate, sort each positive path
to the same axis order by adjacent interchanges
of runs with distinct axes. Each pair of runs
is interchanged at most once per path. The sum of
square roots of the areas is at most $C\ell$.
Use (3) with $t=T$, since the atoms are now bounded
by $T^{-4}$. The resulting cost is at most
$C_B\ell(1+\ell\sqrt s)/\sqrt\beta$. Summing
the dyadic costs, dominated by the last scale
for $\sqrt t$ and the first for $1/\sqrt t$, proves

$$
 \left(\frac{\ell^4}{V}
      \sum_{y\ {\rm grid\ roots}}|1-U_{\gamma_y}|^2\right)^{1/2}
     \le C_B\left(\frac{\ell}{\sqrt\beta}
                   +\ell^{5/2}\sqrt{s/\beta}\right).                \tag{4}
$$

The initial loop on the left has no displacement.
This is a bound on each fixed field of the event.
All auxiliary operations were on paths in the
inequality, leaving every original row unchanged.

## 4. Sum over the smallest common parents

An edge between distinct width-$b$ cells has
normalized difference at most two and frequency
at most $4/b$ per site. Within the same cell use
the smallest common parent of side $\ell$.
There are $8\ell^3$ internal edges of this type
in each parent, two separating planes per axis.
The normalized difference in (1) is at most
twice the fundamental chord in (4), since the
adjoint action is conjugation. For each edge
position pass to the first moment in (4) by
Cauchy–Schwarz. Larger scales use just the bound
two. The total first moment in (1) is at most

$$
 C_B\left[
 b^{-1}+
 \sum_{\substack{3\le\ell\le\min(b,\tau^{-1})\\{\rm ternary\ sides}}}
     \left(\beta^{-1/2}+\ell^{3/2}\sqrt{s/\beta}\right)
 +\sum_{\substack{\tau^{-1}<\ell\le b\\{\rm ternary\ sides}}}
                       \ell^{-1}\right]\le C'_B(b^{-1}+\tau).
$$

Here $\beta^{-1/2}\log\beta\le C\tau$ and
$\sqrt{s/\beta}=\tau^{5/2}$. The second moment
costs at most twice the first. This proves (1).
The event uses more than a bound on total curvature,
so the sharp deterministic energy examples in
carry loop filling are consistent with this gain.

[Exact checks](check_overlap_sparse_carry_dec13.py)
test the coloring bound with cyclic repeats, the
successive translations, sorting of actual ternary
paths and the endpoint powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
