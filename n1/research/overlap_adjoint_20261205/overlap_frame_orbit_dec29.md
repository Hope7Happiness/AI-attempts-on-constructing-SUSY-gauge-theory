# Transport of a short marked row to a fixed observation site

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, author, 29 December 2026 UTC.
Input [e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb).

Use [Decay §1](overlap_frame_decay_dec29.md), the assumptions,
normalization and units of [Tree (1)–(7)](overlap_tree_compensation_dec29.md)
and the position tests of [Estimates §§1–4](overlap_tree_estimates_dec29.md).
Here the observable includes the whole output and history $A$ at $t$.
The graph is $W_0$ of Tree or $W$ of
[Graph §1](overlap_microscopic_marks_graph_dec26.md) with the original
grids and fixed polygons. No extra individual short links are exposed.
The full grid of $W$ has side $h_0$ in fine bonds, the first power of
three with $a h_0\ge y^{-3}$. All retained sites are on that grid for
large $N$.

## 1. The remaining term

Take a single unmatched ordinary tree rooted at $X$, of side
$h\le y^{100}$, and terminal $w$. Consider its gluino shift or
a tangent on its **own** path, at one bond and one velocity
endpoint. Put aside its coefficient, $h^{-2}$ and the passive
masses $p$ of Estimates, including the bounded birth factors.
For every fixed $B>0$ the corresponding term, after the
passive reductions below and summation with these weights,
has variation at most $C_{B,t,d} y^{-B}$. This includes the
case where $X$ is an embedded site of $t$.

Use [Singleton §3](overlap_tree_singleton_dec29.md) through
the passive matches, with the following changes. When testing
a singleton root against the actual covariant expression add
all embedded sites of $t$ to the exposed ends. Rotations
elsewhere fix the retained data. There are only $(d/a_t)^4$
such additions, and the whole moving graph has $O_d((1+y)^{12})$
vertices. With this root restriction, the cost in the remaining
calculation is polynomial in $1+y$ at fixed degree.

Indeed the short site and its path cost at most $4h^3+h^2$
in the weighted sum. At fixed widths the sum of the absolute
weight of each passive pair is bounded by Estimates (5).
An unmatched root is an exposed end or another root. There
are $O_d(1+y)$ widths per label. For an error before the
passive pairs are grouped use the equal-root estimate of
Estimates §1. Its two counting norms on each nonsingleton
class still suffice. Thus every inverse power of the lower
extra width $H_N$ with a fixed positive exponent absorbs
these costs. The reduction to the equal-site clover pairs
uses Estimates §4 with the short path fixed. Keep their
actual scalar leaves after the last common Haar integral,
as in [CPairs (3)](overlap_local_ward_curvature_pairs_dec28.md).
The mixed passive entries are the tree connectors, the
straight aligned products or zero, after Estimates §2.
Birth prefixes cancel on their common suffix since their
occurrences here are unvaried. An output incidence in the
active term already pays a positive spacing power by
[Variation (7)](overlap_joint_schedule_variation_dec26.md).
The short term to be estimated transforms as one adjoint
at $X$ before averaging any new site rotation.

## 2. The short components and their frames

At fixed passive positions include the tree connectors, the
straight aligned pieces, the graph and the averages of
[Widths (1)](overlap_division_widths_dec25.md). The fixed
nonaxial representatives have already been removed by the
common replacement of [Networks §4](overlap_measured_networks_dec27.md).
Choose $q$ among $120,200,\ldots,120+80b$ for $b$ gauge
averages so each has side $\le y^q$ or $\ge y^{q+80}$.
This is possible since the open gaps are disjoint. Keep the
first group as invariant multipliers. Let $E$ be the first
ternary side at least $y^{q+50}$. All larger-group stencils,
extra cells, fixed grids, the $h_0$ grid and the retained
grid use sides divisible by $E$ eventually.

Use the procedure of Singleton §3 on the remaining products.
The grid lines in this paragraph have three transverse
coordinates divisible by $E$ in the common system. Off these
lines the fixed axial polygon intervals, subdivided among
themselves, have length at least $c/a$. Only tree runs of
place below $E$ can meet them in a bond. There are $O(1+y)$
such runs, each shorter than $2E$. The first-group stencils,
short term, clover leaves and first windows exclude at most
$C y^q$ additional bonds per line. A free stretch of
$D_*=\lceil y^6\rceil$ thus remains. Replace each whole
off-grid interval by a single fundamental Haar variable on
all its occurrences. This uses [Source §2](overlap_coincident_marks_source_dec26.md)
on the original remaining marginal.

Split all other collinear products together at their run
ends. Do not use the first-group stencils, clover leaves or
the short term as split points. For each resulting interval
of length at least $y^{q+2}$ the same exclusions leave a free
stretch. Use the same replacement, retaining repetitions and
reversals. There are at most $C(1+y)^{24}$ intervals even
by the pairwise count, since the only growing extra grid
has at most $C_d(1+y)^{12}$ bonds at its own resolution.
Every such replacement costs less than any fixed power of
$a$ at fixed positions. The remaining clips have total
length less than $E/4$ for all sufficiently large $N$.

The clips form a forest of **fine** edges, by the digit
argument of Singleton §3. Inside each half-open $E$-cell
the descending-place paths and all internal grid lines
lie in its single tree. The paths of any aligned subcell
are subpaths of that tree. Each crossing ends at a grid
vertex. In a component of diameter below $E/4$ there is
at most one such vertex, and the crossing edges there
join different predecessor cells in a star. In particular
one can include also the ordinary path $X$ to $w$ of length
at most $4y^{100}$ and its velocity bond. The length stays
below $E/2$ and the enlarged graph is still a forest.
Use the clips **alone** first for the following integration.

At fixed original arguments use independent probability Haar
rotations at every vertex of the clips and at $X$, except
the embedded sites of $t$. All act trivially on $A$ and
the output. Keep the independent interval variables fixed.
The clover leaves and first-group stencils are invariant.
The short term acquires just the rotation at $X$, including
when the velocity bond is traversed backwards. Each component
contains at most one embedded site. With no such site, fix
a root rotation temporarily. With a site, use it as root,
with rotation the identity. In either case the transformed
fine edge variables are independent Haar, by changing from
child rotations to edges in tree order. This argument is valid
inside a joint test depending on the entire output.

If the component of $X$ has no embedded site the free root
rotation eliminates the single adjoint. Otherwise write $r$
for its embedded site. With $U_{r\leftarrow X}$ the original
fundamental product along the unique connecting path and $V$
the transformed product, one has
$$
                  V=U_{r\leftarrow X}g_X^{-1},\qquad
                  g_X=V^{-1}U_{r\leftarrow X}.                    \tag{1}
$$
Thus the factor in the original variables is the short
term transported from $X$ to $r$. The factor on the new
Haar variables is $\operatorname{Ad}(V^{-1})$ in the
original test. All its matrix entries have modulus at most
one. Formula (1) also holds for $r=X$ with both products
empty. In particular averaging $g_X$ as if it were
independent of $V$ would discard a term here.

## 3. Reducing the original paths

For the shift erase the backtracks in the transport from
the clover at $w$ to $r$. For the tangent let $z$ be the
chosen velocity site. Identifying the adjoint with the
Lie algebra, a left generator acting on an adjoint vector
gives its bracket with that vector, with the fixed generator
convention of [Finite (2)](full_amputated_susy_contacts_dec07.md).
Transport the two inputs of this bracket to $r$.
The endpoint transport on the differentiated bond either
completes that route or cancels its inverse. This follows from
$\operatorname{Ad}(U)[u,v]=[\operatorname{Ad}(U)u,\operatorname{Ad}(U)v]$,
using the negative inverse derivative on each reversed use.
Keep the velocity on the left. There is no interchange of
odd letters. Erase backtracks separately on both paths.
Move the bracket back along their shared part to the last
common vertex on the paths out of $r$. The calculation now
uses at most three arms with disjoint bond sets. Each carries
one adjoint. This includes coincident vertices and zero arms.
A direct fine contraction uses the inverse color metric at
$z=w$ and gives zero against the bracket. The remaining
two-letter expression uses the actual ordered centered
coefficient.

Each path between two of the vertices splits into a
bounded number of monotone pieces, independently of the
number of digit places. Within a cell it goes up and down
the tree via a common ancestor. Across cells it passes
through the star of §2, with at most two crossing bonds.
Thus each monotone piece, in a common lift, has separation
at least one quarter of length between its ends in maximum
distance. We can now resolve the shorter scale $h_*$ of
Decay, which is much smaller than $D_*$.

First handle the stencils of sides $\le y^q$ left in §2.
Discard from their positional sums the placements within
$10h_*$ of the arms, centered slots or leaves, or within
$10h_*$ of each other, using their full supports. Their
cost is at most $C a^4(1+y)^C$ at fixed other positions
after the sum on the affected stencil. Indeed the arms and
all these supports have polynomial length, and all sites
in the candidate stencil lie within $C y^q$ of its center.
There are polynomially many candidate centers and each
weight is at most $(a y^q)^4$. The other weights have
bounded absolute sums. These exclusions can be made after
(1) since the original connecting path in (1) was chosen
without the first-group positions. For the discarded terms
use Variation (1) on at most two fixed slots, ignoring
all distances. This step is why the argument permits the
given gauge averages even if their values are merely Borel
at the longer resolutions.

For the remaining first-group stencils of side at least $h_*$
replace each distinct edge product by an independent Haar
variable, with the actual repetitions. Use
[Passage §§2–4](overlap_joint_schedule_passage_dec26.md)
with separation $\lceil\sqrt y\rceil$ and a fixed number of
segments and reserves. In the proof of (7) allow $m\le 2$
fixed centered letters. They are away from the selected bonds,
and (4) and (6) give just the extra factor
$C_{t,d} y^{m\varepsilon/2}$, $\varepsilon=10^{-9}$.
Increase the fixed segment and reserve counts before the
cutoff onset to pay any prescribed polynomial. Thus the
error is at most $C_{B,t,d}y^{-B}$ for any fixed $B$.
The stencils of smaller side have the derivative bounds of
Widths and may be kept.

If an arm has length larger than a sufficiently large fixed
multiple of $h_*$, choose a monotone piece of length at
least $2h_*$. Exclude the two letter neighborhoods and
the boundedly many leaf stencils. For any fixed segment
count the required total length is at most a fixed multiple
of
$$
       (1+\log\log y)^{1/10} y\log y + \sqrt y .
$$
Its ratio to $h_*$ tends to zero. Thus a suitable subpiece
exists for [Passage (6)](overlap_joint_schedule_passage_dec26.md).
Apply it to the nontrivial adjoint on that arm, fixing the
remaining variables. Its Haar mean is zero. This gives
arbitrary inverse powers of $y$, including at a joint sample
of the other adjoints. There is a single adjoint use of
the chosen segment precisely because of the bracket
reduction.

Otherwise the entire remaining insertion at $r$ meets
[Decay (1)](overlap_frame_decay_dec29.md). Its paths have
total length at most $C h_*$ and a cover of the asserted
size by cutting each walk in lengths $b_N$. Its first six
derivatives have polynomial bounds. Include separately
each invariant scalar clover leaf and every remaining short
stencil, at its own site. The distinguished index is one
adjoint. Thus its image has variation at most $C_{t,d}a^{1/2}$.
The independent interval and transformed clip integrations
cost bounded factors by §2. Restoring the polynomial sums
of §1 and increasing $B$ before the applications of Passage
proves the claim. No derivative of a conditional sampling
kernel or of the observed Borel function was taken.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
