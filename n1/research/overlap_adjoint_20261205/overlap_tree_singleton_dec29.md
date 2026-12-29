# A single short tree in a fixed physical observation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Operator Li Botao, author OpenAI Codex GPT-6 /root, 29 December 2026 UTC.
Input [e7758092e7679d1179aee672917a0d07d1e8872e](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e7758092e7679d1179aee672917a0d07d1e8872e).

This proves the remaining case in
[Estimates §4](overlap_tree_estimates_dec29.md) for the
[tree theorem](overlap_tree_compensation_dec29.md). Use their
hypotheses, common lifts, weights, invariant projection and
source conventions. There is one unmatched ordinary tree at
$w$ of side $h<K=H^{1/4}$, with $H=H_N$ the minimum extra
side. The other terminals are clovers paired at equal sites.
The other odd labels are already in passive matches with their
actual products, including any one varied member. Keep the
averages as in the theorem. Only $W_0$ is exposed. We impose
**no** pointwise smallness on the ordinary coefficients.

## 1. The size of the short cell

Use $D_*=\lceil y^6\rceil$ of
[Source §2](overlap_coincident_marks_source_dec26.md). Fix the
widths, roots, passive sites, birth corners, paired clover sites
and gauge stencil positions. The remaining count has the factor
$h^{-2}$ and the ordinary coefficient. On the fixed graph the
root is one of a bounded number of exposed ends or another
label root, by Estimates §1. For the width sums keep the actual
norm of this label at $h$ as in Estimates (6). Initially factor
out $p$ of each remaining pair. An unconditioned site sum on
the short cell costs $h^2$.

Suppose first $y^{100}<h<K$. Require a witness for $w$ by
the two tests in Estimates §1. At fixed sites of all other
labels there are at most $C(1+y)$ original fixed items and
run ends after removing the nonaxial representatives. The
fixed physical graph has boundedly many axial intervals, and
each prescribed gauge stencil has boundedly many reads. Turns
of the digit paths give the stated linear factor. Thus for
a witness other than a new cut there are at most
$C(1+y)^{25}$ choices of $w$, by four-dimensional counting
in a ball of radius $12D_*+O(1)$. At these sites a tangent
has at most $C(1+y)^9$ remaining bonds by the interior
test of [Transport §2](overlap_marked_transport_dec29.md).
Indeed there are at most $C(1+y)$ runs, at most $C(1+y)$
split ends and exclusions per run, each removing at most
$C(1+y)^6$ bonds. A tangent on the short path cannot
witness its own terminal.

For a witness at the variable cut on a different path
there are at most $C(1+y)(h+D_*+1)$ choices of its bond
within the enlarged cell, by projection, and $C(1+y)^{24}$
choices for $w$ per bond. Including $h^{-2}$, all cases
cost at most $C(1+y)^{40}/h$. These counts are on the actual
equal-site clover pairs. No polynomial number of relative
clover offsets remains. Applying the witness test on these
positions is legitimate even if the protected velocity or a
fixed stencil is at a paired site. In the absence of a witness
the through intervals in [Endpoint §2](overlap_measured_endpoints_dec27.md)
are removed with all their uses still identified.

On the remaining positions the unflagged clover cost is
$C S_N^{b'}$ as in Estimates §3, with at most two centered
letters costing $C y^{2\cdot10^{-9}}$ by
[Variation (1)](overlap_joint_schedule_variation_dec26.md).
This includes the shifted clover. For the exceptional set
use one flag, a polynomial clover cost and the same position
count. Fine incidences cost a constant and output incidences
have the spacing gain. The sum of $h^{-1}$ over ternary
$h>y^{100}$ is at most $(3/2)y^{-100}$. Thus even after the
width sums of Estimates (6) these terms cost $O_{t,d}(y^{-2/5})$.

## 2. Two different paths at $h\le y^{100}$

Suppose the tangent is on a path other than the unmatched
ordinary. It is now a **fixed** path for the $w$ sum. Keep
the factor $y^{-1/2}$ of its velocity. With $p_0=3/2-10^{-9}$
and velocity endpoint $z$ we claim
$$
 h^{-2}\!
 \sum_{\substack{w\in I(h,X)\\\mathrm{sites}}}
 \sum_{\substack{z\\\mathrm{chosen\ bond\ endpoints}}}
 \min\{M_{t,N},1+d(z,w)\}^{-2p_0}
     \le C_{t,d} h^{3-2p_0}.                                       \tag{1}
$$
For distance below $h$, at most $C h$ endpoints can lie
in the enlarged cell by the monotone path bound preceding
Estimates (3). For each, the sum over $w$ up to that distance
is bounded by $C h^{4-2p_0}$ by four-dimensional shells.
For $2^j h\le d(z,w)<2^{j+1}h$, $j\ge0$, use $C2^j h$
endpoints and $h^4$ sites. With $h^{-2}$ the series gives
$$
 C h^{3-2p_0}
     \sum_{\substack{j\ge0\\\mathrm{dyadic\ shells}}}
                             2^{j(1-2p_0)}.
$$
The cap adds at most $C h^2(1+n)M_{t,N}^{-2p_0}$, bounded
by the same right hand side since $n=(d/a_t)M_{t,N}$ and
$h\le n$. This proves (1) on the torus. A fine contact
$z=w$ costs at most $C h^{-1}$ by the same endpoint count.
An output incidence pays even all $O_d(1+n)$ bonds and the
free $h^2$. Apply these bounds to both endpoint choices
before adding them.

After the fixed-site tangent test, the flag error costs
a polynomial times $e^{-S_N^{3/2}}$ even with $h^2$.
For unflagged clovers the bound for the two centered letters
from (1) and Variation (1), before the width sums, is at most
$$
 C_{t,d}\, y^{-1/2+202\cdot10^{-9}} S_N^{b'}
                       \prod_{\mathrm{pairs}\ (l,k)}p(l,k)
$$
apart from the original coefficients. This uses
$h^{3-2p_0}=h^{2\cdot10^{-9}}\le y^{200\cdot10^{-9}}$.
There are at most $1+100\log_3 y$ such widths. Apply
Estimates (6) and its short-label rule. This proves the
claimed $O_{t,d}(y^{-2/5})$ bound.

If a clover **stencil** is varied, its velocity is at
bounded distance from a site with counting average on
a cell of side at least $H$. For fixed $w$ the fraction
within distance $\sqrt H$ of $w$ is at most $C H^{-2}$.
On the complement use $C y^{2\cdot10^{-9}} H^{-p_0}$ from
Variation (1). The free factor $h^2$ is polynomial here, so
both estimates and the output gain pay every polynomial
loss. This also handles fine incidence at a leaf end.

## 3. The shift and the tangent on the short tree itself

The remaining possibilities at $h\le y^{100}$ are a shift
at $w$, or the transporter derivative of this same unpaired
ordinary. A bound by the length of its path in (1) would be
wrong here because the path depends on $w$. Instead keep
the complete covariant expression at this label. Under a
fine gauge rotation it has just **one adjoint at its root
$X$**. For the shift this follows from covariance of the
transported clover. For the tangent the generator and the
one-link transported or untransported velocity transform
together at the cut. The remaining ordinary is contracted
at the terminal. This uses the actual equation-hit removal,
leaving the velocity $v(\lambda)$ of Shift (3). In applying
covariance recombine all internal color sums, including
the fine pairing and the original centered and output terms.
It holds separately for each chosen bond and endpoint,
with the induced action on the output. Do not condition
on the individual links of the short path as observations.

Since $h^2$ and even the number of its bonds are polynomial,
apply the passive reductions of Estimates §2. In particular
a mixed passive tree against an extra at smaller side below
$K$ already has gain $H^{-3/2}$. All other mixed passive
comparisons there have a fixed inverse power of $H$.
Collapse each equal-site clover pair to its actual scalar
stencil and connector by CPairs (3) as in Estimates §3,
without any numerical mean approximation. Parallel coincidences
with the short path are paid in that count. The extra pairs
are now straight connectors or identity and passive tree
pairs are the actual connectors after the common descent
cancels, for a birth as well. Thus the remaining nonscalar
readings, apart from the one covariant expression, are
products on trees, on straight extra grid lines and on
the fixed graph. Include also the gauge averages, at
fixed positions. Restore any omitted nonaxial argument by
the shared composition rule, or leave its independent Haar
variable in the test during the following vanishing argument.
All position exclusions used here are gauge independent.

### Separating the long reads

Choose an integer $q$ among $120,132,\ldots,120+12b$ for
$b$ gauge stencils, such that each of their sides is either
at most $y^q$ or at least $y^{q+12}$. At least one choice
works by disjointness of the intervening open intervals,
as in [Averages §1](overlap_reconstruction_averages_dec27.md).
Keep the first group as invariant multipliers at their
original values, and the second as products at their
own resolutions. Choose the ternary side $E$ with
$$
                  y^{q+8}\le E<3y^{q+8}.
$$
It divides $n$ and every extra side, fixed observed grid
side and second-group side eventually. Call a line of
direction $\mu$ a grid line in this paragraph if its three
transverse coordinates are multiples of $E$ from the
common origin.

Use the fixed polygon prescription of
[Graph §3](overlap_microscopic_marks_graph_dec26.md) and
[Schedule §3](overlap_joint_schedule_limits_dec26.md).
Nonaxial representatives were removed first. For axial
polygon lines off this grid, split among the fixed collinear
polygon products alone and identify all common intervals
and reversals. Each nonempty distinct interval on such a
line has length at least $c/a$ eventually. Indeed equal
polygon coordinates use common rounding, different fixed
coordinates have a fixed positive separation, and no grid
edge splits this line. The possible one-bond subdivisions
between the polygon and fixed measured grid are on grid
lines and are kept below. No extra descent to a polygon
vertex is required in the observation $W_0$.

On an off-grid line a tree run has ternary place less than
$E$ and length less than $2E$. All the finitely many
actual trees have $O(1+y)$ runs in total. Thus only
$O((1+y)E)$ bonds of the interval can be read by them.
Exclude also the short insertion, the first group of
stencils, the scalar clover leaves and the first windows.
Their total length on any line is $O(y^q)$ up to fixed
constants. The complement has a free stretch of $D_*$
bonds, since $1/a$ exceeds every fixed power of $y$.
Source §2 makes the **entire** off-grid interval an
independent fundamental Haar variable, with an arbitrarily
high power of $a$ in the error. The products on either
side of the selected stretch preserve Haar even if also
used by a tree. Keep each repetition and reversal of this
interval as a function of that same variable.

For the tree connectors, grid lines, remaining polygon
products and second group of gauge stencils, split
collinear runs together at all their ends, identifying
their shared products. A periodic cut if needed adds
one end per line. This gives at most $C(1+y)^2$ distinct
intervals. Keep the short covariant insertion and the
first group of stencil multipliers out of this splitting.
For each interval of length at least $y^{q+2}$, the same
exclusions still leave a free $D_*$ stretch. For instance
the short path lies in its cell of side at most $y^{100}$,
and the first group has a fixed number of products with
total length $O(y^q)$. The excluded bond count alone
can be replaced here by the bounded number of stencil
segments and the single cell intersection on this line,
with a bounded number of periodic lifts. Replace each
such full interval as before. There is no replacement at
an interior turn of a nonaxial representative. All errors
remain $O_L(a^L)$ for every fixed $L$ after sums. In each
replacement keep the original remaining marginal, so that
the covariant expression and invariant multipliers below
are still evaluated on their actual links.

### Why the remaining fine edges form a forest

The [endpoint forest](overlap_division_forest_dec25.md)
alone does not assert this fine-edge property. We need it
for the surviving clips of grid lines as well. Keep only
bonds of the unsampled intervals of length less than
$y^{q+2}$ in the split list, identifying actual edges and
forgetting orientation. The total number of distinct such
bonds is less than $E/4$ eventually. We prove a forest
statement for these edges only. The local insertion, clover
leaves and the short invariant stencils do not belong to
this set of readings.

Within one half-open $E$-cell, the paths of its descending
digit tree form a spanning tree of the fine sites. Indeed
at a vertex on a run of place $l$ the higher digits are
already fixed, the current digit has the earlier axes set
and later axes zero, and the incomplete displacement on
the run axis is a whole number of $l$'s plus lower digits
on **that axis alone**. Reading the digits of the vertex
itself therefore gives exactly the path up to this vertex,
including intermediate fine links of a triple product.
Every noncorner vertex has a unique preceding bond and
the sum of offsets decreases by one towards the corner.
Every aligned subcell tree is contained in this tree,
by fixing the higher digits. Runs of larger trees at
places at least $E$ are on the grid lines. The part of
each grid line internal to an $E$-cell lies on its single
axis path from the corner. Thus all retained internal
edges lie in the cell tree.

Every edge crossing between cells is a last bond into a
grid vertex, with all transverse coordinates multiples
of $E$. A connected component cannot have such crossings
at two distinct grid vertices, whose torus distance is
at least $E$. At a single vertex the possible crossing
edges join its cell to **different** predecessor cells,
one per incoming axis. There is no repeated edge after
identification. A cycle using a crossing would therefore
have to return through that very edge, since the quotient
on those cells is a star. There is no internal cycle either.
This proves the forest assertion, including at periodic
seams.

### Residual rotation

At fixed values of the original links insert independent
probability Haar site rotations $g_x$ by covariance on the
original marginal. The history and output action is absorbed
by the invariant test. Hold the new independent interval
variables fixed. All dependence on $g_x$ now comes from
the transformed short-edge readings and the single adjoint
at $X$. In particular the short invariant stencils and
scalar clovers introduce no rotation. Root the component
of $X$ at $X$, allowing an isolated vertex. For arbitrary
$k\in\mathrm{SU}(2)$ set $k_X=k$ and propagate the rotations
$k_x$ along that component to satisfy, for an edge with
transport $U_{x\leftarrow z}$,
$$
                k_x U_{x\leftarrow z} k_z^{-1}
                              = U_{x\leftarrow z}.
$$
The forest gives a unique solution there. Use identity off
the component. Right translating $g_x$ by these **fixed**
$k_x$ preserves product Haar and every transformed reading.
On the lone adjoint at $X$ it inserts $\operatorname{Ad}(k)$.
Its probability Haar average is zero. This argument uses
right invariance in the auxiliary rotations at each fixed
original configuration. It does not change the gauge
measure by a field-dependent substitution.

This eliminates the shift and the own-path tangent also
at $h=1$, where the tangent sum is empty. The proof never
exposes extra microscopic loops in the Borel graph. Such
additional reads could destroy the forest argument.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
