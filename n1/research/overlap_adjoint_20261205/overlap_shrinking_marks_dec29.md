# One varied bond on cells of different shrinking widths

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Operator Li Botao, author OpenAI Codex GPT-6 /root, 29 December 2026 UTC.
Base [1f554a028a72c328167720bf4911ef8d508b64ac](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/1f554a028a72c328167720bf4911ef8d508b64ac).

Use the statement, site units, lift and graph tests of
[the contact theorem](overlap_shrinking_compensation_dec29.md).
This proof replaces the fixed-volume count of
[Match §§3–4](overlap_marked_match_dec29.md). In particular it
has to work when different labels sit on different grids and the
position of a terminal can depend on the bond being varied.
All estimates below are for a fixed degree. Polynomial losses mean
$C(1+y)^C$ at that degree and fixed $d,t$. Put
$$
 D_*=\lceil y^6\rceil,\qquad P=\lceil(4/g^2)^{14}\rceil,\qquad
 H=H_N,\qquad y=x_N .
$$
Here $H_N$ is defined by [Means (5)](overlap_shrinking_means_dec29.md).
Thus $P>100D_*$ eventually and both are smaller than any fixed
positive power of $H$. In this note $H$ without an index denotes
a minimum side. A clover label has an index.

## 1. Exact expansions and tests at the roots

Expand at the actual cutoff as in
[Shift (1), (3), (6)](overlap_marked_shift_dec29.md) and
Match §2, with each row multiplied by its prescribed scalar profile.
Every equation hits a distinct ordinary, or goes to the output.
The direct equation contact uses the site weights
$a^{-1/2}h^{-2}$ and $a^{1/2}k^{-2}$ on the two cells. It retains the
two actual walks with product $R^E(R^Y)^T$ at the common site,
including the derivative of the indicated member when marked. Its
sum of absolute site weights at fixed cells is at most
$$
 p(h,k)=\frac{\min(h,k)^4}{h^2 k^2}
       =\left(\frac{\min(h,k)}{\max(h,k)}\right)^2 .               \tag{1}
$$
Keep both walks of every such passive pair fixed for the terminal
tests. A shifted ordinary cannot also be a passive partner. No
equation can meet another equation in this expansion.

Use the original centered letters, possible fine pairings and
exterior multiplications of
[Contacts (1)](overlap_joint_schedule_contacts_dec26.md). No fermion
inverse is needed. The output-only two-form can be expanded as in
Match §2. A nonempty term gives a gain at least $a^{1-2\delta}$
after summing its sites, $0<\delta<1/8$, by
[Variation (7)](overlap_joint_schedule_variation_dec26.md).
Keep the corresponding bounded number of first windows exposed
when using the signed replacements. Their constants are uniform in
the extra sites. Such terms can afford all polynomial losses below
and even a loss $a^{-1/2}$.

Before counting, fix the widths and corner roots in the expansion.
A crude sum of the absolute root coefficients over all choices
would be too large. With the original measured graph still present,
project the actual covariant rows as in
[Count §1](overlap_local_ward_count_dec28.md) and
[Ordinary §3](overlap_joint_schedule_ordinary_dec26.md).
A root occurring on precisely one label is zero unless it is an
exposed graph endpoint. Indeed the terminal actions cancel each
other, a through action cancels within each read, and the induced
action below the cut is absorbed by invariance of the history and
output test. At a varied transporter this uses both segments and
the adjoint generator with its transported or untransported endpoint
letter. They transform together like the original transporter.
At a clover hit use the covariant differentiated leaf with its
velocity, as in [Clover §2](overlap_marked_clover_dec29.md).
The matching and output incidences are equivariant. These statements
hold before splitting internal color sums. A single remaining adjoint
at a free root has zero Haar mean. Apply this test to the actual
assignment before cutting a path into auxiliary intervals. Additional
fixed graph endpoints, including any bonds tested separately, are
allowed. A turn internal to a fixed polygon does not expose an index.

At fixed widths partition the roots into equal-root classes. For a
singleton the list of allowed endpoints has polynomial size. For
a class of size at least two sum the product of absolute weights
at its common root by counting Cauchy–Schwarz on two labels and
supremum on the rest. Drop inequalities between classes for this
upper bound. Summing widths costs at most another polynomial since
there are $O(1+y)$ of them. This pays the root sums in **all errors
with a spatial gain**. The same root test holds for the proposed
leading tensors with original connectors inside the physical
integral. For each assignment killed by that test both sides can be
omitted before the comparisons. The small negative powers of $y$
on the surviving terms will be summed separately in §5.

## 2. Counting the possible cut and terminals

For any remaining assignment apply
[Networks §§1,4](overlap_measured_networks_dec27.md),
[Source §2](overlap_coincident_marks_source_dec26.md) and
[Transport §2](overlap_marked_transport_dec29.md) in their original
order. Remove the nonaxial representatives first, retaining their
joint comparison prescription. Read any straight intervals of a
fixed assignment together. Exclude the clover leaves, the centered
slots, the velocity bond and all first windows required for output
columns. Use the $D_*$ stretches and $\lceil y^4\rceil$ separations
of Source. The errors are $O_L(a^L)$ for every fixed $L$ after
sums. Indeed at fixed degree the total number of choices of widths,
roots, sites and bonds is polynomial in $1/a$, the site coefficients
are at most polynomial in $1/a$, and the straight interval lists
at each choice have polynomial size in $1+y$. Every choice in the
eliminations below depends on positions alone.

Here are the two consequences of Transport and Match that we use.

* With all terminal and passive sites fixed, only polynomially many
  bonds of the selected varied path need be kept. Split the axial
  products at the original ends without first splitting at the
  variation. In an interior interval the two independent replacement
  stretches give $L$ and $LU_eR$ as Haar variables conditional on the
  velocity link and remaining data. Every other use reads the total
  product or its inverse. The one tangent contains a factor
  $L T_i L^{-1}$ of mean zero at fixed total product. This includes
  a generator conjugated by the fixed link, and the minus sign on
  differentiation of an inverse. Remaining neighborhoods of split
  ends and exclusions contain polynomially many bonds.
* Each remaining terminal requires a witness within $12D_*$ of an
  end of another path or a fixed item. Its own velocity cannot
  witness it. The extra cut on a different path is an allowed end.
  For a passive pair this cut is fixed only once its bond is chosen.
  These tests use rotation at a short free root, or removal of
  through continuations followed by one free adjoint stretch on a
  long path. A tangent on the tested path permits the stretch on
  one side of its cut. This is the argument of
  [Endpoint §§1–2](overlap_measured_endpoints_dec27.md) as applied
  in Match §3. It depends on the actual number of bonds and ends,
  not a fixed positive physical cell side.

Let $b$ be the number of terminals left after the passive pairs are
set aside. Let $m$ count the remaining ordinary slots before a shift
and $r$ the equations to the output. At terminal $i$ take $h_i^{-2}$
as its counting weight. Their additional powers, up to polynomial
factors, are
$$
       a^{m/2+(2-\delta)r-\nu/2},                                  \tag{2}
$$
where $\nu=1$ with a variation and $0$ without. This follows from
the units in §1 and Variation (7). A gauge tangent has the additional
factor $y^{-1/2}$ of Transport (3). For a shift the shifted slot still
counts in $m$. For a clover stencil the velocity is within bounded
distance of its terminal. There is at most one variable bond.

Send an arrow from each remaining terminal to one chosen witness.
It may end at a fixed item, in which case there is no further arrow,
or at another terminal walk. Self-arrows are forbidden. Sites are
counted in reverse order, with one outgoing constraint dropped in
each directed cycle. At a fixed item or a specified end of a known
walk a reverse step costs polynomially many choices of site. The
following refinement is essential.

**A reverse step into the variable cut.** Once the supplying walk
is known, the site at the tail of this arrow lies in a given cell of
side $h_i$. A bond with endpoint within $12D_*$ of that cell has
at most $C(h_i+D_*+1)$ choices on each axial run, allowing both
orientations and periodic lifts. This follows by projection onto the
run coordinate. A run has length below one period and the projection
of the enlarged cell is an interval modulo that period. There are
at most six runs. Thus the joint charge for this step including
its site weight is at most
$$
             C(1+y)^C h_i^{-2}(h_i+D_*+1)
                       \le C'(1+y)^{C'}h_i^{-1}.                   \tag{3}
$$
Pay once when the first retained arrow uses this cut. All other uses
then read a fixed end. If no retained arrow uses it, count bonds
**after** the sites by the first consequence above. The same rule
works for a tangent on either member of a passive pair. Its walk is
known at the outset.

A tree vertex therefore gives at least $H^{-1}$ apart from polynomial
losses. For a cycle of length $l\ge3$ release a smallest side $h_1$
and order the other side lengths for this estimate as
$h_1\le h_2\le\cdots\le h_l$. The free site has at most $h_1^4$
choices. Even paying a cut charge, the cost is at most a polynomial
times
$$
            h_1^4\prod_{i=1}^l h_i^{-2}\ h_l
                 \le (h_1/h_2)^2/h_l \le H^{-1}.                  \tag{4}
$$
No assumption about lifting a long cycle on the torus enters (4).

For a reciprocal pair, lift just the two cells to intersecting
$12D_*$ neighborhoods. Each side is at most $d/(32a)$, so the two
inequalities use the same lift. Every end, including either end of a
varied bond, is coordinatewise no later than its own terminal.
Thus the two sites are within $12D_*$ in each coordinate, up to a
bounded endpoint convention absorbed by enlarging this constant.
Count both sites now by a free choice in the smaller cell and a
polynomial number of offsets. This costs at most a polynomial times
$p(h,k)$ in (1). The count is **independent of the cut**. Both
arrows of every reciprocal pair can be dropped at this stage, even
if a tree vertex will use its velocity cut later. Once these sites
are chosen all their walks are known. This explains why (3) is never
charged to a two-cycle. Use the same argument when there are no
terminals at all, keeping only the fixed-site bond count.

If $r>0$ (2) pays all losses. With $r=0,m=0$ and a variation the
single odd velocity has cost $C y^{10^{-9}} M_{t,N}^{-p_0}$,
$p_0=3/2-10^{-9}$, by Variation (1) with no flags, or the better
column gain if sent to output. A shift is impossible here. This
pays $a^{-1/2}$ and all polynomial losses. For $m\ge2$ a variation
already has a positive spacing power. The unvaried case gains when
$m>0$. In every other case (2) has exponent zero. By (3)–(4)
only disjoint reciprocal pairs can remain, with $m=1$ in the varied
case and $m=0$ in the unvaried case.

## 3. The surviving pairs and the last unequal axis

If several reciprocal pairings count the same assignment, then in
the graph of close sites a component has size at least three. At
fixed roots and widths such a component of size $l$ costs at most
a polynomial times $h_{\min}^4\prod_{i=1}^l h_i^{-2}\le H^{-2}$.
Choose one site and the offsets along a spanning tree. Distinct
components here have size at least two. Count the remaining bonds
only at fixed sites. This estimate also bounds overcounts on
restoring discarded sets. Consequently we may count each disjoint
pairing once.

In each reciprocal pair discard strips of thickness $3P+50D_*$
at faces of either cell, enlarging by the offset bound as necessary.
With all other sites fixed also discard coincidence of a selected
final or penultimate axial line with a parallel line in the other
walks, either walk of a passive pair or the fixed axial graph. Every
such selected line has a free transverse site coordinate up to a
fixed offset. If $u=\min(h,k)$, a strip or a single transverse
coordinate restriction has at most $C(1+y)^C u^3$ choices inside
the smaller cell. Its weighted charge is therefore at most a
polynomial times $p(h,k)/u$. There are only polynomially many
offsets and parallel lines. A velocity cut makes no new parallel
line. For the actual bond multiplicity in these errors use the
fixed-site test, after choosing sites. In particular the estimate
does not pay the length of a long passive path.

Outside these sets use [CPairs §1](overlap_local_ward_curvature_pairs_dec28.md).
Unequal spatial coordinates allow a private interval on the last time
run. Earlier time runs have first coordinate displaced by $-P$,
outside the offset range. At equal spatial coordinates and unequal
times use the penultimate first-axis run. The corresponding times
differ, and the early first-axis runs are at corner times outside
the selected strip. Both short runs have full length $P$. A single
cut or velocity window leaves a long interval on at least one side.
Excluding the fixed-size windows as in Transport and Source gives
zero by a single adjoint average. Each remaining pair thus has
exactly one site. Passive matches already have this property.

There is one more elimination **before estimating the tangent**.
Perform the same strip and parallel exclusions for every common-site
pair, including all passive pairs. Use the actual product of its
two paths. Compare corners in the order $2,3,1,4$ and take the last
differing coordinate. If it is $3,1$ or $4$, there is a segment
between these two corner coordinates on that axis used by precisely
one of the two outward walks. Indeed they have a common endpoint
$(v_1-P,v_2,v_3,v_4-P)$ before the final two short runs. Earlier
coordinates in the four-axis ordering are already set there and
later corner coordinates agree. Of the two collinear intervals only
the longer uses the difference. The short first-axis run has time
$v_4-P$, separated from the two corner times. The short time run
has first coordinate $v_1$, distinct from $v_1-P$. There is no
second run on axis $3$. Thus neither terminal run reuses this
difference segment.

The common origin and nested ternary sides imply length at least
$u$ for that segment. Its second coordinate is the free site
coordinate $v_2$. Exclude parallel coincidences against all other
assigned products as above, at a cost polynomial times $p(h,k)/u$.
A tangent on this segment is just one additional cut with one
protected velocity window. On any of the original paths the tangent
leaves a long single-use subinterval of this segment. Its adjoint
Haar average is zero. This argument never differentiates a
previously cancelled common suffix. It works independently on a
passive pair or a reciprocal pair even with further pairs present.
The other walks and windows are fixed at their actual positions
when each comparison is made. All these exclusions are paid by
§1 with the gain $H^{-1}$. Only pairs agreeing in coordinates
$3,1,4$ remain. Call them aligned pairs.

## 4. Sharp estimates at fixed aligned pairs

Keep the factor $\prod p(h,k)$ over all pairs in each estimate below.
At fixed cells with $h\le k$ and nonempty intersection, the normalized
site sum of each pair is bounded by $p(h,k)$ times a **uniform average
over the smaller cell**. This is an absolute counting bound, independent
of the fields and the actual signs. Use the full smaller cell for
upper bounds after taking absolute values.

For a transporter variation $m=1$. Call its velocity endpoint $z$ and
the unmatched ordinary site $w$. The ordinary power $a^{1/2}$ pays
the tangent power $a^{-1/2}$. If either letter goes to the output,
Variation (7) pays even the full $O_d(1/a)$ choices of bond. A fine
pair requires $z=w$ with bounded multiplicity on the six runs.
Otherwise on the unflagged clovers bound each $F/g$ by $C S_N$,
$S_N=\exp((\log\log y)^2)$, and apply Variation (1) with no flag.
With periodic maximum distance each axial run gives
$$
 \sum_z\min\{M_{t,N},1+d(z,w)\}^{-2p_0}
   \le 2\sum_{l\ge0}(1+l)^{-2p_0}+(1+d/a)M_{t,N}^{-2p_0}
   \le C_{t,d}.
$$
The bound is independent of the locations of $w$ and of the varied
path. After the signed replacements, the complementary event uses
one supplying flag, the polynomial bound on the remaining possible
bonds and the crude $C\sqrt y$ clover bound. No distance improvement
is needed there. As in Transport §4 the total is at most
$$
 C_{t,d}\left(y^{-1/2+2\cdot10^{-9}} S_N^{b'}
    +(1+y)^C(e^{-S_N^{3/2}}+a^{1/2-\delta})\right)
                    \prod_{\rm pairs}p(h,k)
 \le C'_{t,d} y^{-2/5}\prod_{\rm pairs}p(h,k),                      \tag{5}
$$
where $b'$ bounds the total degree. Position-only exclusions are
understood up to the errors already charged. No Haar mean is taken
of a joint quadratic function of two tangents.

For a clover hit with $m=1$, the velocity is within bounded distance
of its site $v$. If $v,w$ belong to different pairs, their two
independent counting sums have fraction at most $C H^{-2}$ with
$d(v,w)\le\sqrt H$. This follows by fixing one site and counting
at most $C H^2$ sites in the other cell of volume at least $H^4$.
On the complement Variation (1) on the two centered letters gives
at most $C y^{2\cdot10^{-9}} H^{-p_0}$ since $M_{t,N}\gg \sqrt H$.
The fine contact requires coincidence up to the bounded leaf
displacement. An output incidence has the earlier spacing gain.
All these errors beat every fixed inverse power of $y$.

At $v=w$ in the same pair, apply Clover §§3–4, with its microscopic
radius $\lceil y^{1/32}\rceil$, fine half form, radial frame after
the derivative, and both link endpoints. The integrated error before
bounded tests in Clover (5), including the other clovers as there,
is at most $C_{t,d}y^{-1/16}$ per unit of pair weight. The total
absolute weight here is at most $\prod p(h,k)$ and every retained
comparison uses the original full coefficient. The mixed color
pairing is already the identity metric. For a gluino shift use the
six-plane even replacement of Clover §2. At equal sites for each
even clover pair take a **single** common Haar average on the free
part of its shared last run. By CPairs (3) it gives
$F_p(v)\cdot F_{p'}(v)/(3g^2)$ and the actual relative transport.
At this step no marked transporter remains. Cancel common suffixes
on all pairs. For aligned corners the relative product is the
identity or the stated axis-$2$ connector in the common lift.
The strips and parallel exclusions can now be restored at the
earlier cost using the absolute polynomial envelopes.

The remaining clover stencils can be replaced one pair at a time
by [Means (4)](overlap_shrinking_means_dec29.md). Each other term
has envelope at most a polynomial times its own $p(h,k)$, including
all other scalar forms. The connectors are independent of the free
pair site, and they can still depend on all the original links.
Apply the unmarked mean comparison CPairs (6) at cost at most
$C y^{-1/60}$ times the pair mass. No approximation of a passive
mean is multiplied by an uncontrolled link derivative. These
steps also handle the unvaried case. Every pairing retained here
has a bound or error of the specified size times $\prod p(h,k)$,
up to the errors with spatial gains already estimated.

## 5. Removing the polynomial loss on the surviving terms

For a label with coefficients $c_{h,X}$ write
$u_h=(\sum_X|c_{h,X}|^2)^{1/2}$, and use $v_k$ for its partner.
Take $h\le k$ for the moment. A small cell meets exactly one
large cell on the nested grids. For an **aligned** pair, a large
cell meets at most $k/h$ eligible small cells, since three corner
coordinates agree. Cauchy–Schwarz on small cells gives
$$
 \sum_{\substack{X,Y\ \text{aligned}\\
                 I(h,X)\cap I(k,Y)\ne\varnothing}}
 |c_{h,X} c'_{k,Y}|\,p(h,k)
 \le (h/k)^{3/2}u_h v_k.                                          \tag{6}
$$
This estimate does not require a bound on the number of exposed
graph endpoints. It is symmetric under exchange of labels. For
$h=3^i,k=3^j$, sum first on $i-j$. At each offset the sum of
$u_{3^i}v_{3^j}$ is at most one by the two square budgets. Therefore
the norm cost per pair is at most
$$
     1+2\sum_{n\ge1}3^{-3n/2}<\tfrac32 .                           \tag{7}
$$
For several pairs discard any restrictions between distinct pairs
only in the nonnegative upper bound. The sum then factors and costs
at most $(3/2)^{\#\text{pairs}}$. Thus no power of $y$ is lost in
(5) or in $y^{-1/16}$ and $y^{-1/60}$ above. In particular there
is no assumption of an $\ell^1$ budget in widths. The proof used
all grid spacings in bonds through (6), before taking any limit.
It gives the stated uniform comparison at each fixed degree.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
