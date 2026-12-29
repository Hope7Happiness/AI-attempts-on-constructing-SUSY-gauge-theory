# A tangent summed over the exposed grid vertices

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, author, 29 December 2026 UTC.
Input [e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb).

Use [Orbit §§1–3](overlap_frame_orbit_dec29.md) and
[Decay §§1–3](overlap_frame_decay_dec29.md) with all the stated
assumptions. The graph $W$ includes the growing grid, of side
$h_0$ in fine bonds. Now the tangent is on a **different**
path from the short unmatched ordinary. With the unrestricted
square budgets of [Tree §1](overlap_tree_compensation_dec29.md)
its variation on $W,A$ with full exterior output is bounded by
$C_{t,d}y^{-2/5}$. The contribution of a single shift or the
ordinary's own tangent was considered in Orbit.

## 1. Exceptional vertices

Fix the unmatched side $h\le y^{100}$ and the other widths.
Use the reduction of
[Estimates §§1–4](overlap_tree_estimates_dec29.md) through
the disjoint reciprocal clover pairs at equal sites, with
the short ordinary held fixed. Include retained sites as
exposed vertices. Hold the other roots, clover sites, passive
match sites or birth corners, and gauge stencil positions
fixed. At each use of a tangent keep the selected member,
traversal and velocity endpoint. Strip off the site weights
of the other positions and the scalar weight $c_{h,X}$ of
the short row at root $X$. Keep its site sum with factor
$h^{-2}$, the ordinary site $w$ and the velocity site $z$.
The two remaining fine fields have net spacing power zero
and the tangent coefficient costs $C y^{-1/2}$ by
[Transport (3)](overlap_marked_transport_dec29.md).

Put $R=\lceil y^{300}\rceil$. For each fixed assignment set
aside the following $X$.

1. Exposed endpoints outside the growing grid, retained sites,
   and roots of any other labels.
2. Grid vertices at distance at most $20R$ from a polygon
   endpoint, a retained site, any other path end or turn, any
   clover stencil, or any corner of a gauge stencil at its own
   resolution. Use the full list of ends before cancelling
   common descents. Include the cut at a periodic chart edge
   of a fixed polygon if needed. Turns internal to a fixed
   nonaxial polygon are already removed by Networks §4 of Orbit.

No other $X$ outside the growing grid can contribute, by the
root test of Estimates §1. There are at most
$C_{t,d}(1+\log(2+y))$ exceptional choices. Indeed $h_0>100R$
eventually. Each fixed end gives at most one nearby grid vertex.
For a tree path, even with a birth endpoint, at most
$1+\log_3(n/h_0)$ places have size at least $h_0$, where
$n=d/a$. Each such place has at most four runs and
$n/h_0\le d y^3$. All the remaining runs are contained in one
closed cell of side $h_0$ with at most a bounded number of grid
vertices in its $20R$ neighborhood. The same count works for a
subpath or reversed path. Counting all fine turns separately
would lose a power of $y$.

Use [Singleton (1)](overlap_tree_singleton_dec29.md) at each
exceptional $X$. Its absolute endpoint bound and the unflagged
clover bound use [Variation (1)](overlap_joint_schedule_variation_dec26.md)
without a projection. For flagged clovers use the fixed-site
tangent test of Estimates §1 first, then the bound with one
event and the polynomial number of possible bonds. An output
incidence pays even the full length by Variation (7).
Thus with $p_0=3/2-10^{-9}$ and $S_N=\exp((\log\log y)^2)$
the bound per such $X$, before its coefficient, is
$$
 C_{t,d}\,y^{-1/2+2\cdot10^{-9}} S_N^{b'}
                 h^{3-2p_0}+C_{B,t,d}y^{-B},                      \tag{1}
$$
for every fixed $B>0$. Here $b'$ bounds the number of clover
factors and $h^{3-2p_0}\le y^{200\cdot10^{-9}}$.

For the other $X$ discard velocity sites with $d(z,X)>R$,
where $d(\cdot,\cdot)$ denotes fine periodic maximum distance.
Because $w$ lies in the $h$-cell, these have $d(z,w)>R/2$.
The shell count of Estimates (3) gives instead of the spatial
factor in (1) at most
$$
                 C h^2\big(R^{1-2p_0}+(1+n)M_{t,N}^{-2p_0}\big).
                                                                    \tag{2}
$$
A fine contraction at equality is absent. The flag and output
terms use the same exceptions as in (1). Here even the absolute
sum of the weights over the $O_d((1+y)^{12})$ possible grid
vertices costs at most $C_d(1+y)^6$ times their counting norm.
Since $200+6+300(1-2p_0)<-393$, (2) suffices.

## 2. Moving the generator to the vertex

For a remaining vertex $X$, take $d(z,X)\le R$. The varied
run is straight throughout the interval of radius $10R$
about its nearby bond. No other walk, apart from the short
ordinary and the growing grid, ends or turns in this interval.
On its line, every other traversal there, apart from those
two exceptions, is therefore a through traversal. Take the
products on both sides with shared occurrences and inverses.
The short row reads only the box of radius $h$ at $X$.

If the line is off the growing grid then select a free
$D_*=\lceil y^6\rceil$ stretch on either side, outside
the short box and velocity window. Use one product on the
entire intervening interval of this line for every through
use. By [Transport §2](overlap_marked_transport_dec29.md)
the two stretches can be averaged independently with all
intervening data fixed. At fixed total product one free
rotation conjugates the generator. Its adjoint integral is
zero, even with the other reads in the middle held fixed.
A transverse intersection uses no common bond. This also
works if another through use of the interval has the
opposite orientation. The errors cost arbitrarily high
powers of $a$.

Otherwise the line is a grid line passing through $X$,
since $2R<h_0$. Split at $X$ without removing the original
incidences. Move the generator to $X$ in **just the chosen
traversal**. For instance, with an ordered fundamental product
$U_{X\leftarrow z}U_{z\leftarrow v}$, insertion of a Lie
algebra element $T$ between the factors gives
$$
 U_{X\leftarrow z}T U_{z\leftarrow v}
  =\operatorname{Ad}(U_{X\leftarrow z})T\ U_{X\leftarrow v}.         \tag{3}
$$
The notation on the right means the transported generator
multiplying the product. Use the right-hand version if the
order is reversed and the negative differentiated inverse
for an inverse link. The one-link transport in the second
endpoint velocity completes the path to that endpoint.
In adjoint matrices use the differential of the same identity.
Keep the odd velocity on the left in the exterior word.
Thus the two fine colors separate into a velocity at $z$
transported straight to $X$ and the ordinary field at $w$
transported by its own tree to $X$. Both have their original
spin entries. The remaining products carry a generator at $X$,
with its free direction paired with that velocity.

We detail which of the other products can be retained. Use
the aligned-pair reductions of Estimates §2 with the tangent
on its actual member, before cancelling any common suffix.
Errors with a positive inverse power of $H_N$ are harmless
even with the polynomial costs $h^2$, $R$ and the entire grid
vertex count. In particular for a tree and an extra with
smallest side below $H_N^{1/4}$ use the passive mass bound
there. In the other compared pairs the smaller side $u$ is at
least $H_N^{1/4}$. Use the private segments after excluding
the strips and parallel coincidences of that section.
The actual grid has polynomially many lines to include in
the transverse test.

For a marked four- or six-run extra the generator in (3)
can be taken on the first run only. The two capped final
runs of length at most $P=\lceil(4/g^2)^{14}\rceil<R$ are
already exceptional here, with $g$ the bare coupling.
On every other later run the coordinate of the first
axis used by the walk is the corresponding **terminal**
coordinate. This axis is 1 for four runs and 2 for six.
To be on the grid this coordinate must be a multiple of
$h_0$. The fraction of sites is at most
$C(u^{-1}+h_0^{-1})$ in the smaller cell. It absorbs the
same polynomial losses. This exclusion also applies to
a marked transporter of a passive clover. Its final private
Haar contraction with its partner, well away from $X$,
is the unmarked one of Orbit §1. Consequently after
the insertion at $X$ all common pieces *beyond* that
generator cancel. In the first-run case the remaining
products are straight from the roots to $X$, allowing a
reversal if $X$ is beyond the other root. For two trees
the remaining products follow the actual digit paths,
with the generator still at $X$. For births these paths
stop at the birth in the original derivative. Nothing in
(3) differentiates the common appended descent.

## 3. The scalar on the fine variables

Apply Orbit §2, excluding also the two short walks from
$X$ to $w,z$ when choosing free stretches. In its choice
of $q$ start at $400$ in place of $120$, increasing the
finite list of candidates accordingly. The two additional
walks have length at most $4h+R$. The generator is an
interval endpoint at $X$. All remaining reads outside
the two local colors, the scalar leaves and first-group
stencils are functions of the independent long products
and the short forest. In particular (3) has restored
the original product on each grid edge, with the short
transport of the velocity outside it.

The component of $X$ in the short forest has no retained
site, since $X$ is a different grid vertex and the entire
forest has polynomial length. Root there and integrate
the transformed edges as in Orbit §2. The residual free
rotation at $X$ acts on the two color slots. For adjoint
vectors $u,v$, with the order retained even for odd entries,
$$
 \int_{\mathrm{SU}(2)}
       (\operatorname{Ad}(k)u)^i(\operatorname{Ad}(k)v)^j\,dk
                   =\tfrac13\delta^{ij}(u\cdot v).                \tag{4}
$$
Here $dk$ is probability Haar and the dot uses the invariant
color metric. The invariant tensor is its inverse and the
trace fixes $1/3$. The generator in (3) now receives the
ordinary open color via this metric. Formula (4) is a local
two-color calculation in an error estimate. It makes no
change to the active pair of Tree (6).

In the dot the surviving transport is a simple path between
$z,w$. Indeed the positive part of the coordinate axis from
$X$ lies in the $h_0$-cell tree. Its negative part meets
that tree only at $X$. Cancel the common initial portion.
There are at most two monotone pieces. Use the last part
of Orbit §3 on this path. For the small-stencil exclusions
one may sum the discarded placements by absolute value
before grouping in $X$, even if the exceptional conditions
of §1 have restricted that sum. The $a^4$ gain absorbs
all polynomial losses. In this application the positional
restrictions are fixed at given sites and are independent
of the original links. If an arm is long use Passage (6).
Otherwise apply the **singlet** case of Decay (1) to the
dot, the scalar leaves and the remaining small stencils.
For a direct fine contraction use the same singlet assertion
without any letters. The result on the original variables
is a number times the unmarked output measure $\nu$ of
Decay §1. The error, after all near-site sums, is less than
any prescribed inverse power of $y$. The other stencil
variables replaced in Orbit §3 have their shared Haar law.

For each fixed $X$ the sum over the near bonds and $w$ of
the absolute values of these numbers, including $h^{-2}$
and the tangent prefactor, satisfies (1). Indeed they are
the *actual empty readings* in Decay (1). Apply precisely
the same two-letter, direct contact and flag bounds as in
§1 to those readings. Dropping the extra invariant bounded
stencils or the restrictions on the sum in this majorant
costs at most their uniform bounds. This use of the empty
readings avoids charging the possibly large first-step
norm in Decay after replacing the measure.

## 4. Orthogonality before testing

At the fixed passive assignment all surviving terms can
be paired with a **single** norm-one test on the same
probability space of measured products, tensored with
$\nu$. To see this explicitly, give all fine links product
Haar law. Every disjoint interval replaced in Orbit §2
has independent fundamental Haar product, independent of
all short clips. The latter have product Haar law by the
forest calculation. The off-grid and nonaxial polygon
products can instead be assigned their separate common
Haar variables once, after the fixed subdivision, for
every $X$. Each was removed on a private stretch with
all repetitions identified. The map to the original
graph $W$ on this space is therefore the same for all
$X$. It does not depend on which additional path ends
were used for splitting. Small stencils already included
in the number of §3 are omitted from the density.
This representation only uses equality of each marginal
integral on the prescribed observations.

Denote the resulting tensor before testing by $D_X$
after summing $w$ and the near bonds, without $c_{h,X}$
or the other position weights. The number in §3 may
depend on these positions and on $X$. The remaining matrices
are uniformly bounded, so (1) bounds $\|D_X\|_\infty$
up to a fixed factor. Under a site rotation at $X$ the
generator there and its two incident segments give one
adjoint on the free ordinary color. This follows directly
by conjugation in (3) and (4). Every other factor at $X$
is a through product or an invariant stencil. None of
the fixed roots is $X$. For another regular vertex $X'$
the tensor $D_{X'}$ is invariant at $X$, including when
its varied walk passes through $X$. Only the **density**
is being rotated, before testing the measured links.
Averaging the Hilbert inner product therefore gives
$\langle D_X,D_{X'}\rangle_{L^2}=0$ for $X\ne X'$.
Consequently on the common Haar space
$$
 \left\|\sum_{\substack{X\\\mathrm{regular\ grid\ vertices}}}
                        c_{h,X}D_X\right\|_{L^1}^{\,2}
 \le\sum_{\substack{X\\\mathrm{regular\ grid\ vertices}}}
              |c_{h,X}|^2\|D_X\|_{L^2}^{\,2}.                     \tag{5}
$$
Pairing with the arbitrary joint test on $W,A$ costs at most
the square root of the right side times $\|\nu\|_{\rm TV}$.
Taking separate suprema over those tests before summing
would instead allow a factor of order $y^6$.

Finally sum the absolute passive positions. Their total
at fixed widths is bounded by Estimates (5). This gives
the first bound of Estimates (6), times the short width
norm, (1) and the logarithmic exceptional count. For its
second bound simply use (1) on the original fixed-root
terms and the equal-root sum, retaining all passive $p$'s.
Both bounds apply on the original allowed assignments,
with the stated negligible absolute errors. Split at the
same logarithmic maximum offset as in Estimates §5.
There are only $1+100\log_3 y$ possible short widths.
All fixed logarithmic powers and $S_N^{b'}$ are absorbed
since $1/2-202\cdot10^{-9}>2/5$. This proves the stated
bound, separately for each marked path and endpoint.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
