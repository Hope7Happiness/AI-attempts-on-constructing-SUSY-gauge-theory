# Mixed widths, one cut and the two sums over root positions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Operator Li Botao, author OpenAI Codex GPT-6 /root, 29 December 2026 UTC.
Input [e7758092e7679d1179aee672917a0d07d1e8872e](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e7758092e7679d1179aee672917a0d07d1e8872e).

Use [the tree contact theorem](overlap_tree_compensation_dec29.md),
with its input estimates, normalization and projections throughout.
We prove its unvaried and varied estimates. Write $H=H_N$ for the
lower bound on the two extra path types, with $H_i$ reserved for
a clover. Put
$$
 K=H^{1/4},\qquad D_*=\lceil y^6\rceil,\qquad
 p(h,k)=\min(h,k)^4/(h^2 k^2).
$$
From [Means (5)](overlap_shrinking_means_dec29.md), any fixed
inverse power of $H$ pays every fixed power of $1+y$, and
$\log H=o(\log(1/a))$. Polynomial losses below are in $1+y$,
with constants at fixed degree and fixed $t,d$.

## 1. Terms with an explicit spacing gain

Expand the invariant averages at their stencil positions. Their
weights have bounded absolute sum. Each position has boundedly many
axial products with common repetitions. They are invariant before
any splitting. Use [Shift (1)–(6)](overlap_marked_shift_dec29.md),
the actual birth expansion (3)–(4) of the theorem, and
[Match §2](overlap_marked_match_dec29.md). Set aside each equation
to ordinary and each noise pairing as passive, keeping **both**
of its actual walks. At fixed cells the absolute spatial mass
of the former is at most $p(h,k)$. For the latter it is at most
$$
              \frac a2(\min(h,k)-1)p(h,k)\le(d/64)p(h,k).
$$
This includes the sum on the shared birth, also for an estimate
before summing a tangent on one prefix. In that estimate take out
the tangent coefficient and count its bond separately. The
prefix lies on the ordinary tree and has at most $C_d(1+y)$
runs, as does the full tree. Fix the sites or common birth
corners of these pairs before testing other terminals.

Use [Contacts (1)](overlap_joint_schedule_contacts_dec26.md)
for the remaining fine occurrences. Count $r$ equations sent to
output and $m$ remaining ordinary sites, including a shifted one
and any ordinary sites used in fine contacts. Together with all
the clovers these are the remaining terminals. Per terminal keep
its coefficient, bounded profile and $h^{-2}$ in the site count.
The extra spacing power is
$$
                   a^{m/2+(2-\delta)r-\nu/2},\quad 0<\delta<1/8,    \tag{1}
$$
for $\nu=0,1$ without or with a variation. This follows from
[Variation (7)](overlap_joint_schedule_variation_dec26.md),
since an output column costs $C_{\delta,t,d}a^{5/2-\delta}$.
The transporter variation has in addition $y^{-1/2}$ of
[Transport (3)](overlap_marked_transport_dec29.md). A clover
stencil variation and a shifted field have precisely the costs of
[Clover §2](overlap_marked_clover_dec29.md). The output self-form
can first be expanded as in Match §2 with gain $a^{1-2\delta}$
when nonempty, keeping the additional bounded number of windows.
This gain pays even the worst power $a^{-1/2}$ in (1).

At fixed widths partition the label roots into equal-root classes.
By [Marks §1](overlap_shrinking_marks_dec29.md) a singleton has
to be an exposed graph endpoint. At a shared birth the two
rotations at its corner cancel by the color metric of the
actual Gaussian. When one prefix is varied the two segments,
generator and velocity transform as the unvaried prefix. This
includes an empty other prefix and rotation at the birth itself.
The only exposed indices are still at the label roots. The
invariant averages create none. Use the original contractions
before splitting colors. The independent fine rotations induce
the history and output action under which the tests are invariant.
Take the singleton test also on every comparison with a covariant
connector at each pair. There are polynomially many possible
singleton roots on $W$ and boundedly many on $W_0$. On each
other class sum two coefficients by counting Cauchy–Schwarz
and use supremum for the rest. Summing the $O_d(1+y)$ widths
per label still costs only a polynomial. This pays the root
sums in every error with a spacing gain or a fixed inverse
power of $H$.

The two position tests of Marks §2 hold here. The inputs are
[Endpoint §§1–2](overlap_measured_endpoints_dec27.md),
[Networks §§1,4](overlap_measured_networks_dec27.md) and
[Source §2](overlap_coincident_marks_source_dec26.md).
First remove nonaxial representatives, preserving the common
repetition rule. The remaining straight intervals include every
ternary digit, all passive prefix ends, every extra path and
each stencil edge. At fixed positions there are polynomially
many. The replacements with $D_*$ bonds and $\lceil y^4\rceil$
separations keep the actual excluded first windows, centered
coordinates, clover leaves and velocity bond. Their errors after
all sums are $O_L(a^L)$ for every fixed $L$. Indeed all numbers
of assignments, weights, fixed-order matrix and output costs
are at most polynomial in $1/a$ before any position test.
The tests depend on positions only.

* With sites fixed, split without the tangent cut. An interior
  bond with two free stretches is removed by conditioning on
  the whole interval product and Haar averaging the conjugated
  generator, as in Transport §2. This also applies on a prefix
  traversed by a second label. Only polynomially many bonds
  remain.
* Each terminal needs a witness within $12D_*$ at a fixed item
  or at an end of a different walk. The terminal's own velocity
  does not count. A cut on another walk does count. On a tree
  there may be many short terminal runs. Use the **whole**
  monotone terminal stretch of Endpoint §2 after freeing its
  through intervals, allowing one cut and taking a fixed
  fraction on one side. The available length in Source §2 is
  $O_L(y^5)$ within $D_*$. A short unwitnessed path is removed
  by its own root rotation. These tests use no minimum cell size.

For clarity, draw the arrows to witnesses as in Marks §2.
A reverse step at side $h$ costs a polynomial times $h^{-2}$
for a fixed end. At the first step into an unassigned cut
of a known walk it costs at most a polynomial times
$h^{-2}(h+D_*+1)$, hence a polynomial times $h^{-1}$.
Project the enlarged cell on the run direction, sum the
$O(1+y)$ runs and keep the chosen bond for all later uses.
If unused, count the bond after fixing all sites. A directed
cycle of length $b\ge3$, with sides ordered for the estimate
as $h_1\le\cdots\le h_b$, costs at most a polynomial times
$$
     h_1^4 h_b\prod_{i=1}^{b}h_i^{-2}
        \le (h_1/h_2)^2/h_b .                                     \tag{2}
$$
Release the smallest site first. On a reciprocal pair the
two witnesses imply the two terminals differ coordinatewise
by at most $12D_*$ up to a fixed endpoint convention. In
the common lift every possible end is coordinatewise at
most its own terminal and the span is at most $n/32$.
Thus count one site in the smaller cell and the offsets,
at cost polynomial times $p(h,k)$ independently of the cut.
Use the fixed-site test or a later reverse step for the cut.
All these costs are at most polynomial even at side one.

Consequently $r>0$, or $m\ge2$, or $m>0$ with no variation
gives a positive power of $a$. When $m=r=0$ with a
variation the lone velocity has the gain
$y^{10^{-9}} M_{t,N}^{-p_0}$ with $p_0=3/2-10^{-9}$ from
Variation (1) without events, or the better output-column
gain. A shift is impossible. This pays $a^{-1/2}$. The
remaining cases are $r=0$ and $m=\nu$.

## 2. The paired positions

First suppose every remaining terminal has side at least $K$.
In particular the possible single ordinary is in this range.
Every attached vertex and every cycle of length at least
three has gain at least $K^{-1}$ by §1. Keep disjoint
reciprocal pairs. For an overcount by distinct pairings
some component of close sites has size $b\ge3$. Its weight
is at most polynomial times
$h_{\min}^4\prod_{i=1}^b h_i^{-2}\le K^{-2}$ by the free
site and the offsets along a spanning tree. All other
components have at least two members. This also pays the
overcounts on restoring full site sums.

Here is how to use this reduction **without enlarging a
discarded signed term**. One may take the union of all
reciprocal close-site configurations first. On its complement
the simultaneous witness test either kills the assignment
or gives a graph with a loss just counted. On the union keep
the actual product with no chosen witnesses and use inclusion
and exclusion for the overlaps. A discarded bond there still
uses the fixed-site tangent test. Thus one need not impose a
remaining incidence with a cut on the free sums. In the
case of a short remaining ordinary in §4 use this procedure
on the clovers alone.

When the smaller side $u$ in a mixed passive pair of tree
and extra is below $K$, discard it at cost
$p(h,k)\le (K/H)^2=H^{-3/2}$. For all other pairs involving
an extra, except two trees which require no comparison,
use $u\ge K$. In the smaller cell a strip of width $b$ at
a specified cell face costs at most $C(b+1)u^3$ sites,
allowing lifts, and a parallel coincidence on a line with a
free transverse site coordinate costs at most $Cu^3$.
For the reciprocal pairs include the bounded polynomial list
of offsets. Hold all sites of other pairs fixed. Pay the
fixed-site cost for any remaining tangent bond in these
exceptions. In particular a tangent is not paid by the
whole length of a passive path.

* For a six-run pair use [Marks §3](overlap_shrinking_marks_dec29.md).
  Away from strips of width $3P+50D_*$ and the parallel
  coincidences, unequal spatial coordinates give a private
  terminal time stretch. At equal spatial coordinates and
  different times use the penultimate line. Earlier time lines
  are displaced by $P>100D_*$ and the early first-axis runs
  have corner times. These eliminations force equality of the
  two sites. Then the last unequal corner in $2,3,1,4$, if
  later than 2, gives a difference segment of length at least
  $u$ with free transverse coordinate 2. Neither capped run
  uses it.
* Two four-run paths occur only as a passive pair at the
  same site. Use the last unequal axis in $1,2,3,4$. If
  later than 1, the difference segment has length at least
  $u$, with free first coordinate, by nested alignment.
  For four against six, even at reciprocal offsets, use the
  penultimate six-run line of length $P$ at time $v_4-P$,
  with $v$ the six-run terminal. All other first-axis lines
  of this pair have corner times, excluded by the strips.
* For a tree against either extra use
  [Nested §4](overlap_measured_nested_dec27.md) with
  $B=3^{\lfloor(\log_3 K)/2\rfloor}$. Remove also $6B$ layers
  at the initial first and time faces of the extra. On the
  time run take the interval from $4B$ to $3B$ back from its
  terminal time. It is before the capped piece since $P<B$.
  Relative to the tree endpoint it is still more than $B$
  steps back, since $12D_*+1<B$. The lower ternary places
  account for at most
  $2\sum_{\substack{3^j<B\\ j\ge0,\ \mathrm{ternary\ places}}}3^j=B-1$
  final units in time. A tree time run at a higher or equal
  place has first coordinate divisible by $B$ relative to
  the common origin. Thus the interval is private unless
  $v_1$ for four runs, or $v_1-P$ for six, is divisible by
  $B$ in that frame. This costs at most $C(u/B+1)u^3$
  sites on every lift. Both the strips and this residue
  test together cost at most
  $C(1+y)^C p(h,k)(B/u+B^{-1})$. Since
  $\sqrt K/3<B\le\sqrt K$, this is a spatial gain.

Every selected line avoids parallel coincidences with the
remaining walks, averages and measured reads by the transverse
count. A single tangent and the protected windows leave a
$D_*$ stretch in the indicated segment. Average the one
adjoint there. If the tangent lies on the segment, use a
stretch on one side. Do this on the actual two products before
cancelling any suffix on a marked member. The comparison uses
the original remaining marginal at each step. All costs
listed above, including the parallel exclusions, can be
summed by §1. Only equal-site aligned extra pairs and the
unrestricted passive tree pairs remain.

## 3. Estimates at the surviving sites

At fixed intersecting cells keep the factor $p(h,k)$ and use
the uniform smaller-cell average as an absolute counting bound.
For the birth pair one may average instead over the common
birth cells at that level. Their normalized masses are equal
by (4) of the theorem. Do not estimate the transport on a
long path by summing absolute matrix entries over its turns.

Consider a transporter tangent. The velocity at $z$ and the
remaining ordinary at $w$ have net spacing exponent zero.
Write $d(z,w)$ for the periodic maximum distance in bonds.
A ball of radius $R$ contains at most $C(R+1)$ bonds with
a chosen endpoint on **any one** of these paths. Indeed take
the bounded number of lifts intersecting its bounding box
for $R\le n$. The sum of the four coordinates increases by
one on each outward step and varies by at most $8R$ in a
lifted ball. For larger $R$ use the total length. This
applies also to a prescribed prefix and to inverse orientation.
Consequently
$$
 \begin{aligned}
 &\sum_{\substack{z\\\mathrm{chosen\ bond\ endpoints}}}
       \min\{M_{t,N},1+d(z,w)\}^{-2p_0}\\
 &\qquad\le C\left(1+
   \sum_{\substack{j\ge0\\\mathrm{dyadic\ shells}}}
      2^{j(1-2p_0)}+(1+n)M_{t,N}^{-2p_0}\right)\le C_{t,d}.
 \end{aligned}                                                       \tag{3}
$$
In particular a fine contact at $z=w$ has bounded multiplicity.
No factor counting the ternary places occurs in (3).

After the position tests use Variation (1) without events for
the two centered letters. On unflagged clovers each $F/g$ is
bounded by $C S_N$ for $S_N=\exp((\log\log y)^2)$, as in
Transport §4. For the exceptional part apply Variation (1) with
one supplying flag and just the polynomial fixed-site bond count.
If a letter hits the output, its column pays even $C(1+n)$
bonds. At fixed cells the resulting bound, up to the spatial
errors, is the product of the pair masses times
$$
 C_{t,d}\left(y^{-1/2+2\cdot10^{-9}} S_N^{b'}
      +(1+y)^C(e^{-S_N^{3/2}}+a^{1/2-\delta})\right),               \tag{4}
$$
where $b'$ bounds the total degree. The flags are used only
in the estimates on the retained positions. The signed
replacements were made on the original unconditioned coefficient.

For a variation on a clover stencil, $z$ lies within bounded
distance of the hit site $v$. When its partner is not the
ordinary at $w$, the two sites have independent counting
sums on smaller cells of sides at least $K$. The fraction
with $d(v,w)\le\sqrt K$ is at most $C K^2/K^4$. On the rest
Variation (1) gains $C y^{2\cdot10^{-9}} K^{-p_0}$, since
$M_{t,N}$ exceeds $\sqrt K$ eventually. The fine incidence
is in the first set and the output has its spacing gain.

In the same pair $v=w$, apply Clover (3)–(5), including
the raw fine form and the original output. Its fixed-site
integrated error, with the other clovers and bounded products,
is $C_{t,d}y^{-1/16}$ before the pair weights. The two
powers are $a^{-1/2}\sqrt a=1$. The surviving color tensor
is already the identity pairing. For a gluino shift use the
six-plane substitution of Clover §2 and
$\sqrt a\,a^{-1/2}=1$. Its clover and all other paired
clovers use the single shared adjoint Haar integration of
[CPairs (3)](overlap_local_ward_curvature_pairs_dec28.md).
The last segment is free after the preceding parallel and
strip exclusions, now with no tangent. This gives
$F_p(v)\cdot F_{p'}(v)/(3g^2)$ for plane labels $p,p'$.
Only the even clover contraction has this divisor. In both
cases one can now cancel unvaried common suffixes. The
connectors are those in the theorem and independent of
the free site of the corresponding pair. Restore full
site ranges with the earlier spatial errors. Use the
reverse replacement to restore the nonaxial products on
the comparison coefficient as in CPairs §1.

Replace one scalar clover average at a time by its actual
unmarked mean via Means (4). This costs less than every fixed
inverse power of $y$ times its pair mass, since both sides
are at least $H$. The other factors have polynomial envelopes
times their masses in these site sums. With the invariant
averages kept throughout, the unvaried coefficient now has
precisely the asserted pair list. For the shift apply the
numerical mean replacement CPairs (6) **after** summing the
leading factors as in §5. These steps never multiply a mean
error by an unbounded link derivative.

## 4. One unmatched ordinary below $K$

Here $m=1$, $\nu=1$, $r=0$ and the ordinary is a tree of
side $h<K$. In this case fix its site $w$ and its path **first**.
Apply the witness graph only to the clovers, permitting witnesses
on this fixed path. A reverse step into a variable cut on it
still uses the cut count of §1. If desired pay all $4h$ bonds
of this short path first. The cost of the free $w$ with its
weight is at most $h^2$ before its root coefficient. Thus all
errors with a gain $H^{-1}$ on the clovers still have at least
the gain $H^{-1}K^3=H^{-1/4}$. In particular the only clovers
to keep are disjoint reciprocal pairs of equal sites. This
uses only the six-run comparison **within those pairs**.
For now leave every passive match unchanged.

On the moving graph use (2) of the theorem. For this version
one can already bound the whole term. With a fixed assignment
of widths and the possible singleton test imposed in §1, take
the supremum $C a^2 h^2$ of this ordinary coefficient. Its
root must be one of the exposed endpoints, the roots of the
passive matches, or a clover root. For the passive matches at
fixed widths sum the absolute products of coefficients times
their masses by (5) below, with no root restrictions. At fixed
passive roots, clover roots equal to any of these or to an
exposed endpoint have a polynomial list. All other classes
of clover roots pay by Cauchy–Schwarz, **except** possibly
one free clover whose only companion is this ordinary. For
that clover of side $k\ge H$ use
$$
 \sum_{\substack{X\\\mathrm{corners\ at}\ k}}|c_{k,X}|
       \le (n/k)^2\left(
          \sum_{\substack{X\\\mathrm{corners\ at}\ k}}
                              |c_{k,X}|^2\right)^{1/2}.
$$
This is also a valid upper bound for the extra cost if the
exception never occurs. The total per width assignment is
therefore at most a polynomial times
$$
             a^2 h^2\,h^2 h\,(n/H)^2
                   = d^2 h^5/H^2\le d^2 H^{-3/4}.
$$
In particular there is no free four-dimensional sum on the
short root after the supremum is taken. This argument would
not work if one imposed the root test only after replacing the
ordinary by a scalar.

On the fixed physical graph, with no bound (2) of the theorem,
use [Singleton §§1–3](overlap_tree_singleton_dec29.md).
That argument pays for the remaining short ordinary and every
tangent with no loss of the order claimed in (4) after summation.
The extra power used for the very short two-point estimate there
is $y^{200\cdot10^{-9}}$.

## 5. Width summation and the last mean

Write $u_h=(\sum_{X\ \mathrm{corners}}|c_{h,X}|^2)^{1/2}$
for one label and $v_k$ for another at side $k$. At fixed
widths $h\le k$ there is a unique larger cell for each smaller
cell, and $(k/h)^4$ smaller cells per larger one. Hence
$$
 \sum_{\substack{X,Y\\\mathrm{intersecting\ cells}}}
       |c_{h,X}c'_{k,Y}|\,p(h,k)
       \le p(h,k)(k/h)^2 u_h v_k = u_h v_k .                       \tag{5}
$$
For two aligned extras use instead $(k/h)^{3/2}$ **in the
denominator** of the last bound, since only $k/h$ smaller
cells qualify. Thus their total mass over widths costs at
most $1+2\sum_{j\ge1,\ \mathrm{offsets}}3^{-3j/2}<3/2$ as
in Marks (6)–(7). The unrestricted (5) alone need not give
a uniform sum over widths.

For the surviving estimates with values bounded by a constant
times the product of pair masses, take the lesser of two
bounds at fixed widths. The first uses (5) independently
on the pairs. The second imposes the original singleton
test, drops the intersection restrictions and sums by equal
root classes as in §1. It retains the product of all $p$'s.
Replacing unit budgets there by the actual $u_h$ at each
width gives the two bounds together as
$$
 C\!\!\prod_{\mathrm{pairs}\ (h,k)}\!u_h v_k
 \min\left\{1,\ C(1+y)^C
                     \prod_{\mathrm{pairs}\ (h,k)}p(h,k)\right\}.
                                                                    \tag{6}
$$
Each factor uses its own label's sequence. This use of the
root test bounds the original answer and the corresponding
comparison on the allowed root assignments. Both vanish on
the omitted assignments before taking absolute estimates.
It does not assert a cancellation of a norm of individual
color components. In the fixed-graph case of §4 with one
extra ordinary, include its width norm as well. In the first
bound sum its root last over the bounded list of other label
roots and exposed endpoints, using its supremum. In the second
bound use the original classes including this label.

For $b$ pairs put $j=\max |\,\log_3 h-\log_3 k\,|$ over
the pairs, with zero for no pairs. At prescribed signed offsets
sum each $u_h v_k$ by Cauchy–Schwarz in the width index.
There are at most $(2j+1)^b$ offset lists with maximum at most
$j$. For $j\le\lceil A\log(2+y)\rceil$ use the first bound.
For larger $j$ the second bound gains $3^{-2j}$ times a
fixed polynomial. Sum the geometric tail with $(2j+1)^b$,
choosing $2A\log3$ larger than the degree of that polynomial
plus two. This costs $C(1+\log(2+y))^b$ altogether. The
short ordinary, when present, has the separate width sum
in Singleton §1. The logarithmic powers, $S_N^{b'}$ and the
stated small losses send (4) to $O_{t,d}(y^{-2/5})$ and the
Clover (5) error to $O_{t,d}(y^{-1/60})$.

For the final CPairs (6) error one cannot spend that logarithm.
Restore all leading sums first, including any omitted roots
whose projected contribution is zero. For each complete pairing
its tree entries are now the actual summed $M$ on the tree
components and the summed $N$ from (5) of the theorem. In the
variation measure $d|\rho_t|$ these have bounded moments of
every fixed order by [Joint (4)](overlap_division_joint_dec24.md)
and Table §4. In detail the squared overlap bound of two
columns at one root uses $p(h,k)$ and the common square budget.
Independent rotations of the roots in the invariant norm
measure give the column moment bounds there. The shared birth
columns have their pointwise square bound with the second
budget. The extra aligned pairs have the deterministic $3/2$
bound above, also after taking the scalar supremum of their
means. CPairs (6) makes these means uniformly bounded.
Telescope the required mean replacements in this **full**
pairing, using one difference $C y^{-1/60}$ and Hölder for
the finitely many tree entries. This gives $C_{t,d} y^{-1/60}$
with no logarithmic loss. The same calculation without the
difference proves the uniform leading bound used in (7)–(8)
of the theorem.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
