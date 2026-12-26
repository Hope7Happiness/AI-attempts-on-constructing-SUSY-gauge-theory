# Marked products at every fixed order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use (13.6)–(13.11), (126.6), (126.13),
(126.17), (126.22)–(126.25) and (127.1)–(127.4).
We use the marked step on the physical source
algebra of the packet. The number of slots and the
orders of differentiation allowed below go beyond
the explicit lists in these November formulas.

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Integration §§1–6](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Normalization §§1–4](overlap_order_normalization_dec26.md)
  **6b5b14e9c0e6589d5c0e25181db3a5b9460f3299**.
* [Fields §§1–7](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Local §§1–2](overlap_division_local_dec24.md)
  **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**.
* [Linear §§1–4](overlap_division_linear_dec24.md)
  **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
* [Sites §2](overlap_division_sites_dec24.md)
  **7f037e7b00c8360ffa27dfb527c7d95d375278cd**.
* [Insertions §§1–2](overlap_division_insertions_dec24.md)
  **580320f6fd4bbbce6466c0472710532b7ed59b82**.
* [Tests §§1–2](overlap_division_tests_dec24.md)
  **91e6fc7d795a6984db065e1c4855a78dffcd575b**.
* [Connected §§1–3](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Scalar §§1–4](overlap_division_scalar_dec24.md)
  **ada8435b94c8e452577f8dfbb943ba1707e3d01c**.
* [Inverse §§1–2](overlap_division_inverse_dec24.md)
  **f12ef0115a40495304f9fa842698258455c299b8**.
* [Collision (1)–(11)](overlap_division_collision_dec24.md)
  **ac6ed47efd644e24705294419e44df5f2dff848e**.
* [Matching §§1–4](overlap_division_matching_dec25.md)
  **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**.
* [Birth §§1–3](overlap_division_birth_dec25.md)
  **170603305e81144c98941902622042c53fb9ad61**.
* [Widths §2](overlap_division_widths_dec25.md)
  **9bf16fb3d6a8b0ed05467a775553da470bc5698c**.
* [Step §§2–5](overlap_composite_step_dec25.md)
  **00e1f47fca40616f1b903db9a731aa1e24dd7e00**.
* [Five §§1–3](overlap_composite_five_dec25.md)
  **887396f0de5db114c2be7fd4cd506b53b65eb821**.
* [Products §§1–5](overlap_composite_products_dec25.md)
  **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**.
* [Jets §§1–2](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621**.
* [Mixed current §§2–4](overlap_gram_current_dec25.md)
  **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**.
* [Hierarchy §§1–4](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
* [Spin Gaussian §7](overlap_spin_gaussian_dec25.md)
  **212e71e34a99046ca939b7b14b8947b2d1f4d4d5**.

## 1. Statement and choice of the inputs

Use the unmarked step of normalization (8), with
$D\ge5$, $P=D-2$, $R\ge D+1$ and all the
hypotheses there. Write $p$ in this note for
the maximum number of labels in a group as
in fields §5. The dimension bound $\Delta$
and $p$ are fixed before choosing $D$, with
$$
 D\ge\max\big(5,4+\lceil p\max(\Delta-4,0)\rceil\big).
$$
For a set $I$ of labels in one group take the
norm of step (5) with at most $D+1$ derivatives
at **each** position and the value norm on
forced entries in the gauge arguments. The
regular link derivatives and the slot moments
are those of integration §1. The input support
exponent for products is two. One unit can
be spent in converting an anchored estimate
to a hit estimate, or on the polynomial in
the input cover in a linear bound. Requested
output exponents are fixed in advance, including
the larger ones to be used for the volume estimate.
The incoming supports include the parents of all
the original arguments. For more than one group
use the evaluated profiles in fields (25).
In particular disjointness there refers to
the supports of the physical profiles of the
different groups. The connected operations do
not assume distinct sites for the members of
one group.

**Proposition 1.** The single-root reduction and
gradient estimate of linear §§2–4 and the absolute
product estimates of connected §§1–3 hold for these
data with the powers and orders just specified.
The nonprincipal errors in the linear reduction,
including the raw case at either birth, can be
made at most $L^{-D-2}$ times the specified input
cost, with the separate Newton and Taylor
remainders of fields Theorem 1. The product
estimate uses $p_s=C_{L,h}(1+b_{s+1}+S_{x_{s+1}})^C$
as in connected (2)–(3), with a constant that
can depend on $p,D$. For the evaluated arrays
on separated groups it is independent of the
number of groups. As in fields, there is no
claim of one analytic radius for a full gas
of arbitrarily many high-dimensional insertions
at the same point.

**Proposition 2.** The birth, field and scalar
subtractions and comparison of the two birth
levels in fields §§3–6 apply with these estimates,
including the powers in (22)–(26) there. The
lower dimensional statements used there from
birth, scalar and matching are valid on the
new arrays. The final normalized data and
positivity are treated separately.

## 2. Raw insertions, including pure gauge stencils

Fix one of the finitely many types of fields (2)
and use (4) there, with $n$ clovers, $k$ raw
slots and $n$ factors of $t_t^{-1}$ at an
insertion level $t$. We retain the notation
$t_t=\tau(x_t)$ of birth §1. Each centered
difference, with its order average, is a
finite sum of fixed translated stencils and
transports. Their full support, including
the incident plaquettes and the good tests,
has radius at most $C_D$ at level $t$. A
clover is bounded by $C_D t_t$ on that
domain. Each positive normalized derivative
of a clover costs at most $C_{D,R}t_t$ by
the product rule. A positive derivative of
a transporter has the same bound, and the
undifferentiated transporter has norm one.
Thus $h^k$ times the weighted coefficient
bound through $R$ derivatives on good
arguments is at most $C_{D,R}$. Here the
weight apart from $h^k$ includes the
$P$th moment of the largest displacement
of a slot. This bound also holds on the
right inverse of fields (5), whose diagonal
maps are fixed surjections and other entries
are bounded powers of $t_t$. Its test cost
is the prescribed norm of the vector and
profile, with the profile derivatives on the
diagonal taken as in fields (16).

Place the ordered centered letters on the
**left** of the incoming ket as in sites §2 and
birth §2. They form the third list of raw
arguments, before the incoming and comparison
lists. On this list the signed letters
anticommute and a repeat gives zero after
coordinate expansion. In the contraction
with the other lists specify the list as
well as the full coordinate. The open ends
at raw arguments have the same sums as in
integration §4 before any argument projection.
Increase $b_L$ for the three possible lists
before choosing $h$. This yields the same
open and contracted gains (6)–(8) of
integration. This argument also permits no
fermion slot. In that case the entire
coefficient and its support remain. Give a
source variable the parity of its field, make
its square zero and use the actual signed
permutation upon taking it through the slots
to the left. On $j$ odd single factors the
conversion to the ordered coefficient is
$(-1)^{j(j-1)/2}$ as in connected §1. The
assigned signs of composite columns refer
to the whole exterior word in the stated
order. The combined monomials are even.
Joining source subsets keeps their relative
order and all contractions. In particular
one does not independently normalize any
subset of sources.

At an intermediate level $t<N$ keep the good
indicator at the insertion and its enlarged
inspection set. If the required test fails
the defined insertion is zero. Differences
of masks join the required supplying flag
with the old mask still tested. At $t=N$
the physical stencils have **no** initial
indicator. Split each on the good test
and its complement, assigning a failure
to one incident bad site by a fixed order.
Retain all other reads and all simultaneous
assignments. On the latter piece the cost
relative to the raw input is bounded by
$C_D t_N^{-n}$ in value, since the compact
matrix products have bounded norm. Use
the weight before losing the startup gain
of integration §2.

Here is the multiplicity argument for that
last use. For one coefficient of at most $p$
labels there are at most $p$ nonempty marked
occurrences. On a filled torus, a site can
carry a nonzero raw evaluation or derivative
of a profile only if it belongs to the closed
support of that profile. At that site all
such profiles lie in **one** group. A
counterterm with more than one label at the
bare level is a diagonal derivative at the
same site by fields (16), (21). Thus every
nonzero monomial has at most $p$ raw occurrences
at a prescribed site, also when some of them
have $k=0$. For each failed site there are
at most $(2 C_D+1)^4$ possible stencil roots
assigned to it. With $m'$ distinct failed
sites the extra multiplier is bounded by
$$
 \big(C_{D,p}\, t_N^{-D p(2C_D+1)^4}\big)^{m'} .
$$
Its logarithm per site is at most
$C_{D,p}(1+\log x_N)$, absorbed by a fixed
fraction of the $S_{x_N}^2$ gain in integration
§2. This bound is used before allowing independent
label choices in the majorant. It also holds
for the multilinear coefficient on a single
group before evaluating its profiles, by
the first count. A bare term carrying a
derivative of a general joint test in one
group uses at most the same number of labels.
There is no count of active groups in this
estimate. In particular a bound on the number
of distinct Grassmann coordinates is unnecessary
for the purely bosonic part of a raw word.

At a level $t<N$ the measured raw row with
this auxiliary history is its actual composite
substitution including wave factors, as in birth
§1. The equality uses the adjacent substitutions
on every ket. It includes the order of the
incident contractions with the older slots.
The gauge arguments at $t$ are those drawn by
that history. The microscopic dependence of a
new stencil including its paths and decisions
is contained in radius
$$
 C_{D,L} a_t
       \sum_{\substack{j\ge0\\\mathrm{finer\ levels}}}
                       L^{-j}\le \tfrac32 C_{D,L}a_t .
$$
Use here the bounded inspection of the actual
substitution and the gauge sampler, as in
birth §1. The separate expansions used to
estimate the integral need not be bounded
range. The centered substitutions keep the
measured and raw lists distinct.

## 3. Products and the distinguished occurrence

The norm on the profile in §1 is the maximum
over orders of the sum of the absolute values
of all ordered mixed derivatives of that order
allowed by the per-position restriction,
multiplied by the resolution to that power.
Use the box hull of the descendants as in
products §1, with the spin signs on its
short lift and the full torus if the lift
is unavailable. The bound for products on
disjoint lists of labels has constant one.
To verify it apply the first functional
to the test with the other positions fixed.
For the sum of absolute values of the remaining
derivatives choose phases of modulus one to
realize that sum at each point. Apply the
first functional to that linear combination.
Each concatenated sequence is allowed in
the original norm since the two lists are
disjoint, and appears at most once for the
two specified lengths. The combined derivative
order is the sum. This proves step Lemma 3(a)
at every order. The differential of a diagonal
restriction sums exactly over the allowed
positions by the chain rule. Thus a diagonal
derivative of prescribed total order $i$ is
bounded in the one-variable norm through
$D+1-i$ for $i\le D+1$ after multiplying it by $\rho_s^i$,
where $\rho_s=L^{-\nu s}$ as in fields §4.
The same reasoning applies to entries after
normalized link differentiation. Normalization
of the vacuum rows and of the kinetic tests
is always held fixed during the marked
calculation.

For a nonzero monomial, choose a marked input
with label $j$ for the distinguished estimate,
or choose an incident marked anchor for
the estimate rooted at an output site.
Use the symmetric placement of mixed current
§2 and products §1. Assign the output among
the actual incident parents before substitution,
with their nonnegative shares summing to one.
The first estimate has full sum $U_j$ of local (1).
For the second, bounding the share at any
given parent by one, its distinguished input has
at most $L^4$ choices of child site with the
input bound of connected (1) at each, since the
parent of that anchor is the new anchor. If
one sums over the possible distinguished inputs
in an unordered list, the divisor for $q+1$
vertices becomes $1/q!$. In either case every
remaining vertex uses a hit estimate. At cover
$n$ the change from anchored to hit cost is at
most $C(1+b_{s+1})^4(1+n)^4$ since the distance
to a specified site is at most $(2b_{s+1}+1)n$.
This spends part of a cover unit. A move of
the anchor by distance $d'$ in a derivative
costs at most $(1+d')^P$ per direction, and
the same for the one position weight. Use
the triangle inequality on the joined cover
and paths. Through order $R$ the loss is at
most a polynomial of degree $P(R+1)$ in the
total diameter plus one. For an output hit
on an extended path sum back to its endpoint
with a smaller length rate. All of these
polynomials are absorbed exactly as in
integration (5)–(7), with a remaining fixed
power of $1+b_{s+1}+S_{x_{s+1}}$. This
argument applies to the full Cartesian
product of profile variables. Derivatives
of the profile are included in the old
coefficient cost, so there is no additional
polynomial of degree proportional to the
number of groups.

In the two connected expansions and in
the restoration of the regular exclusions,
root the tree at the distinguished occurrence.
The intersection logarithm uses the tree
inequality of November §12.2. Each of its
edges requires an actual intersection. In
the restoration a removed regular term has
an incident excluded site in the selected
packing. With $B$ the undistinguished hit
including one unit of spare cover, the cost
of the rooted sum divided by that of its
root is at most
$$
 \sum_{\substack{q\ge0\\\mathrm{other\ vertices}}}
           \big(4(2b+1)^4B\big)^q .                                \tag{1}
$$
Indeed the $r$ children of a support of
cover $n$ cost $(2b+1)^{4r}n^r$ in sites.
Spend $e^{-n}n^r\le r!$ to order the children.
There are at most $4^q$ plane trees. For
a smaller fixed reserve use its reciprocal
per child. This calculation also bounds
an undistinguished output hit by summing
over choices of its incident vertex. At a
seed or a tail event retain the actual
assigned flag set or list of tail coordinates
and spend the gain once on that set as in
integration §§2–4. The argument does not
require decay per repetition of a tail test.
When $j$ occurs in the excluded vertex or
in a forced term, (1) is rerooted there.
If a branch is exceptional, the held hard
arguments, unchanged at every differentiation,
give precisely the value estimate of integration
§3. No normalized derivative acts on such a
coefficient.

For the one-input estimate the unmarked
additional activities have hit bounded by
$C_{L,h}(1+b+S_y)^C g$, in the notation
$y=x_{s+1}$ of integration. In (1) increase
their bounds at all stages by the reciprocal
of this small quantity times a sufficiently
small inverse power of $1+b+S_y$. Undo the
increase for the first additional vertex.
The result is bounded by
$C_{L,h}(1+b+S_y)^{C'}g$ times the input
cost. Seed and tail cases have the stronger
gain of integration §3. The wave change at the
principal input uses the bounded word kernels
on the fixed wave disk of kernels §3, with
the corresponding centered difference at
zero bounded by $C_{L,h}(1+b+S_y)^C |z|$
times the input cost. Here $|z|\le g$ by
normalization §4. These estimates apply to
changes of the masks and forced attachments
in the normalization. Its additive unmarked
terms cancel when taking the increment.

On each short scalar with indicator $\chi$
put $c=f(1)$ and use
$$
                \chi f=c+\chi(f-c)-(1-\chi)c .                      \tag{2}
$$
Retain the old support with the extracted
value, which is added to the scalar exponent.
The correction on the right can be restored
in the packing by (1) since it sees a flag.
Its hit is estimated before any cancellation
on a larger good domain. The first two terms
use the single-occurrence bound below with
a fixed multiplier. The corrections,
attachments and wave changes just estimated
can jointly be made smaller than any chosen
positive multiple of $L^{-D-2}$ times the
input cost after fixing $L,h$. This follows
from $(1+b+S_y)^C g\to0$ for every fixed $C$.
Scalars extracted earlier pass unchanged
outside the step. In particular taking (2)
does not differentiate a fitted coupling.

For products let $d_j$ be the connected (1)
bound of input type $j$. Apply (1) to
$k\ge2$ types, scaling each nonzero one by
$$
          \frac{c}{k\, d_j(1+b+S_y)^M}.
$$
Choose $M$ large enough and $c$ small at
fixed $L,h$ that all hit ratios in (1)
are at most $1/2$, including the unmarked
ones, and the output bound is at most one.
There are only finitely many applications of
(1). One can first fix all output exponents
with the required reserves, then bound each
input-to-hit conversion and each rooted
output by a fixed polynomial as above.
Assign the open, send and accept choices
on the original nonzero products as in
§2. Apply the failed-site bound there
before dropping the restrictions on the
independent label choices at the vertices.
A send now has exactly the target specified
by its list and signed slot. The acceptance
and the disjointness conditions can only
reduce the resulting positive sum. The
exponential divisors are unchanged. The
multilinear coefficient with one of each
type and the divisor $1/k!$ therefore has
bound
$$
 \frac{k^k}{k!}\big(c^{-1}(1+b+S_y)^M\big)^k
             \prod_{\substack{1\le j\le k\\\mathrm{types}}} d_j
 \ \le\ p_s^{k-1}
             \prod_{\substack{1\le j\le k\\\mathrm{types}}} d_j.   \tag{3}
$$
Use $k^k/k!\le e^k$ and $k\le2(k-1)$.
The same estimate for the extracted
scalar follows from (2) and (1). The
geometric sum, with a further fixed
increase of $p_s$, gives connected (2)
for $p_s\|G\|_{s+1,r}\le1/2$. In particular
a bound on each of a fixed list of degrees
requires no such smallness of the full
formal series. The two occurrences in
its quadratic coefficient see the same
gauge history, including at coincident
sites.

For the gauge readings of widths §2 the
old power $18$ in the path estimate becomes
$(P+1)R$. Each ordered differentiation
chooses one of at most $C(1+h_*)$ path
positions at distance at most $C(1+h_*)$,
where $h_*$ is the width cutoff there.
With the possible hit roots, the number
of widths and the fixed support moments,
the resulting polynomial is still bounded
by a fixed power of $1+y$. The exponential
cover cost is unchanged. In widths (3)
$\log P'_N/N\to0$ since $h_*/b\le
C y/\sqrt{\log y}$. This gives the same
rescaled hit $(1+y)^{-20}$ at the start,
with the same failure predicate and a
large enough exponent of $1+y$ in $P'_N$.

## 4. The short term, with all derivatives

Use one input anchor. For an incoming
cover $n$ with $n^3\ge L$ integration (8)
and the spare $e^{-c n}$ give the bound
$C_A L^{-D-2}$, including the scalar, since
$L^{D+2}\le n^{3(D+2)}$. For a matched pair
at the other covers use the choice
$b_L/h^2\le L^{-D-3}$ of integration §4
with its fixed margin. To see the gain
when there are many slots, encode a send
and an acceptance with cost $\sqrt{b_L}/h$
each. In the majorant with at least one
pair choose two of the slots for the gain,
use the bound of integration §4 on the
rest, and sum. The extra quadratic in the
degree times the remaining geometric gain
is bounded. Terms losing either end gain by
a kernel derivative carry $t$ and have the
small bound of §3. Thus it suffices to
treat $k$ open slots. Their ordinary bound
is $(C_A L^{-3/2})^k$ including the moment
by integration (6), (8). For $\tfrac32 k\ge w$
this gives $C_{A,D}L^{-w}$ for all $w$ in
fields (8), with no dependence on $k$.
For the rest $k\le2(D+1)/3$.

Retain total attached length at most $c_L b$.
Use linear §2 on all these terms together.
The projection of the old diameter is at most
$C(1+(2b(y)+1)\lceil L^{1/3}\rceil/L)$.
Thus the parent positions, paths and their
guards fit a ball of radius $C_D b$ on the
coarse lift at the prescribed parent. The
cover cost is fixed before $L$. Each change
from $\chi_{X'}$ to the indicator $\chi_B$
of the common larger ball uses the correction
$(\chi_{X'}-\chi_B)f$ with the original
test. Keep it with the flags that it reads,
using §3 and the packing restoration. Keep
the omitted tails of the actual calculation.
Complete the numerical flat sums on this
ball with the opposite tails there as in
integration §5. All these tails, including
the lifts of the projections, have cost at
most $C_{L,h}(1+b)^C e^{-c'_L b}$ relative
to the input, by kernels §§2–3 and the
reserved length. Choose a common lift of
the roots and the corresponding spin
transitions before summing. The absolute
values used for the short calculation below
are taken after the indicated cancellations.

**Directions.** Fix the coarse axial frame at the
test point while differentiating. Transport
each fine slot to the old root and put the
inverse on its end. Retain the residual
root transformation of kernels §2. Each
such path changes the coefficient at flat
links by zero and contributes at most
$C_L(1+b)^C t$ in a change from identity
or in a positive normalized derivative
through $R$ on the lifted chart. This
follows by inserting the variations at
at most $R$ of its positions, also for
derivatives of an inverse. There are a
bounded number of slots. At zero a change
between derivatives of the transported
tensor and the original field readings
also costs this amount. The end changes
to the flat kernels, and the changes
between the restored paths on the ball,
obey this estimate with $t+t'$ by
integration §5. This remains true after
an old tensor has been differentiated.
It uses a derivative on the end for the
end difference and no extra derivative
on the old tensor.

On the resulting short chart the restored
row in normalized fine logarithms and its
first coarse variation have deterministic
linear part $A_0$ applied to the coarse
logarithm or its variation, with the ratio
$t'/t$. The difference and the higher
variations are bounded by
$$
 C_{L,h}(1+b)^C\big(t+S_y^{-1}(1+|Z|)^C\big)                      \tag{4}
$$
in the old direction norm, where $Z$ is
the Gaussian list of (13.7). Use integration
§§3, 5 and kernels §2, including the
site transformation of November §8.7.
A positive derivative of the density on
this list has the factor $t$. In particular
every fixed Gaussian moment of (4) has
the bound with $(1+|Z|)^C$ replaced by a
polynomial in $1+b$, since the number of
variables is polynomial in $1+b$ at fixed
$L$. These polynomials times $S_y^{-1}$
tend to zero. On the inner range of linear
§4, where each coordinate has modulus at
most a sufficiently large fixed power of
$1+b$, each read face has linear curl
bounded by $Ct'/L^2$ plus the guard tail,
by (13.8)–(13.9) at its own parent. The
commutator is bounded by $C_L(1+b)^Ct^2$
and the noise by $C_L(1+b)^Ct/S_y$ after
enlarging the power. Hence the full radial
segment to the actual argument stays in
the regular domain. On its complement
integrate the rough bound directly by
the Gaussian tail and (4), using the
actual guarded domain. One need not
continue an old germ across a bad test.

For $0\le j\le P$ the $j$th fine
differences of each deterministic argument
at displacement $d$ from the old root
cost at most
$$
                  C L^{-1-j}(1+d/L)^P .                            \tag{5}
$$
This is the exponential row of $A_0$ in
kernels §2, with the coarse weighted
directions or the potential in the fixed
axial frame. For the latter use the
regular plaquettes on the coarse chart to
bound the potential divided by $t'$ by
$C(1+d/L)$ there and cut off on its guard
as in (13.7). The exponential tail at
the edge of the extended patch is in
(4) or in the length tails. Expand by
successive unit differences about the fine
root through degree $P-1$. In the old
direction norm the degree $j$ costs
$C L^{-1-j}$ and the remainder costs
$C L^{-1-P}$. Indeed for $d\le L$
the $P$-fold telescoping remainder is
bounded by $C L^{-1-P}(1+d)^P$.
For $d>L$ use (5) with $j=0$ and the
separate polynomial bounds
$CL^{-1-j}(1+d)^j$ for $j<P$.
A polynomial in the start of a link is
the unit-edge integral of a polynomial
one-form of the same or lower degree.
Integration in the edge direction has
identity top part and lowers the other
degrees, so the triangular inverse on
degrees $<P$ has fixed norm. Collect by
homogeneous degree. These are the
$\mathsf a_j,\mathsf a_*$ of fields (10).

For a homogeneous one-form $\mathsf p$ of
degree $j$ about zero, use fields (1),
$$
 \mathsf p_\mu(z)
   =\frac{z^\rho(\mathrm d\mathsf p)_{\rho\mu}(z)}{j+1}
      +\partial_\mu\frac{z^\rho\mathsf p_\rho(z)}{j+1}.             \tag{6}
$$
At degree zero the first term vanishes.
An edge integral of the second is an exact
site difference with potential zero at the
root. In the infinitesimal gauge identity
of linear §4 take this site potential times
$t$, with the edge orientation there.
The gauge vector in $\log U/t$ at zero
is the indicated lattice gradient. Its
positive derivatives have a factor $t$,
since a derivative beyond the linear part
in the product of the group exponentials
leaves at least two powers before division
by $t$. The transported tensor has trivial
root action for this transformation. Extend
the site potential outside the read patch
arbitrarily, agreeing on all its endpoints.
On the patch the potential and other
directions have at most fixed polynomial
growth in $1+b$ at fixed $L$. Differentiating
the identity $i-1$ times shows that its
$i$th differential with one gradient
argument at zero costs $C_L(1+b)^Ct$
times the old bound for $1\le i\le R$.
This discards (6)'s gradient in a
differential at identity. The first
differential on it vanishes exactly.

After $i$ link derivatives on the old
function, Taylor expand the resulting
differential along the actual segment
only up to the integral remainder with
$R$ arguments in total. When $i=R$ use
the actual differential directly. In
each case with $R$ arguments the cost
is $C_R L^{-R}$ plus the errors of (4),
by (5) at order zero. In all terms with
fewer arguments the derivatives are
at identity, so (6) applies. The surviving
polynomial of degree $j\ge1$ is now a
curvature of degree $r=j-1$ as in fields
(3), with weight $2+r=j+1$. The term
$\mathsf a_*$ costs $CL^{-D+1}$.
None of these estimates uses order $R+1$.

**Slots.** For $k\ge1$ insert on each slot its
fine projection paired by the appropriate
transpose or adjoint, on the full flat sum.
The end has range in that band. Move each
projection to the old coefficient before
expanding the remaining rows. By the strip
in kernels §2 this costs at most a constant
per slot including the $P$th moment. The
product of the $k$ flat rows in the $4k$
fine coordinates, with largest displacement
$d$ from the common root, has Newton remainder
after degrees $<r$, $1\le r\le P$, bounded by
$$
                   C L^{-3k/2-r}(1+d)^P                             \tag{7}
$$
in the output sum with the $P$th moment
of the farthest slot. For $d\le L$ apply
the one-coordinate difference formula in
succession, reducing the remaining total
degree by each order already taken. Each
remainder has $r$ differences in total
and at most $C_{D,k}(1+d)^r$ placements.
For negative offsets telescope backwards
with the same forward differences at
shifted sites. In this range each parent
shift is bounded. Each difference costs
$L^{-1}$ by kernels §2 and the moment
at a shifted parent is paid by its
exponential. For $d>L$ apply
$$
 (1+d/L)^P\le 2^P L^{-r}(1+d)^P,\qquad
 L^{-j}(1+d)^j\le L^{-r}(1+d)^P\quad (0\le j<r)
$$
to the row and the separate terms of the
Newton polynomial. This proves (7) with
the old moment just once. The polynomial
of homogeneous degree $j$ itself has
coefficient norm at most $C L^{-3k/2-j}$.

To identify the cancellations, restrict
the fine projection near zero momentum
to its range at zero. This is the frame
of five §2, with a bounded analytic left
inverse on its image by kernels (1) and
the common strip. Factor the full projection
there through this frame. Differentiate
in independent slot momenta. By the product
rule the projected moments of total order
$j$ are linear combinations of the frame
moments of orders at most $j$. The same
factorization applies to raw and measured
arguments paired with the row, including
its chiral evaluation. Alternation on
equal slot types is preserved. The frame
moments, after inserting the curvature
arguments, are exactly the readings (3)
of fields. Consequently vanishing below
$w$ suffices for all the numerical
polynomials of lower weight. The tests
used here do not ask for a zero physical
momentum mode on the antiperiodic mesh.

**Count.** For $k=0$ the constant is extracted
and the first variation is a color invariant
linear form on adjoint copies, hence zero.
A term with $\mathsf a_*$ then has another
argument of weight at least two, giving
$L^{-D-1}$. For $k=1$ there is no invariant
value at identity. An $\mathsf a_*$ gives
$L^{-D-1/2}$ with the slot, while the
slot remainder of order $P$ paired with
a curvature gives $L^{-D-3/2}$. For
$k\ge2$ the same remainder alone gives
at most $L^{-3-P}=L^{-D-1}$ and
$\mathsf a_*$ gives at most $L^{-D-2}$.
For the remaining terms add the curvature
weights and $\tfrac32 k+j$ for the slot
polynomial. All weights below $w$ vanish
as just proved. For the others use the
absolute norm. This proves fields (8),
also for the extracted scalar by (2).

For (9) subtract the compact representative
of $P_wG$ and use (8) at $w+1$ on the
difference. On the representative, output
polynomials of weight at most $w$ have
slot degree at most $D-3$ in total and
potential degrees at most $D-3$ per
argument. The alias zeros in kernels §2
therefore give exactly the principal
polynomial transmission on the lift.
Each top homogeneous slot of degree $l$
has factor $L^{-3/2-l}$, and each top
curvature of degree $r$ has factor
$L^{-2-r}t'/t$. Changing the common
origin, or taking a derivative of a
multiplier, contributes only lower
polynomials. These vanish by fields (5).
The answer at weight $w$ is
$L^{-w}H_w P_wG$ with
$H_w=(t'/t)^n$ on $n$ curvature arguments.
The same calculation applies on a raw
first step by §2. For the subsequent
averaged linear map there are exactly
$L^4$ children before any averaging
factor. This proves the linear part of
connected (2), with the test improvement
below. This completes the single-root
estimate of Proposition 1.

## 5. Profile derivatives and comparison of the columns

For the profiles use the $\nu$ of fields §4,
with $(1-\nu)(D+2)\le1/20$. The mesh conditions
of tests (1) give
$b_s a_s\le C_\nu \rho_s$,
$b_{s+1}a_{s+1}\le C_\nu L^{-\nu}\rho_s$
and $b_s a_s\le C L^{-19s/20}$.
Indeed after delay $b_s\le Cb_0(1+s)^2$,
$b_0/n_0\le C$ and $a_s=(n_0L^s)^{-1}$.
In the case of long cells where a lift is
unavailable the direct bound is used with
the spare cover, as in tests §2. In
particular the linear bound on zero
constant readings at the bottom dimension
gains $L^{-\nu}$ by applying §4 to the
constant and to the difference with
bound $C(1+n)L^{-\nu}$ on the latter.
This finishes Proposition 1.

For the list of readings $\mathcal P$
of fields (11) at order $\bar w\ge w_0$
expand a test about the input root to
order $\bar w-w_0$. At order $i$ the
coefficient in input units has factor
$L^{-\nu i}$. The error in input test norm
is bounded by
$$
       C (1+n)^{\bar w-w_0+1}L^{-\nu(\bar w-w_0+1)}.
$$
For each derivative up to the Taylor order
use Taylor's formula on that derivative,
with the input weight $\rho_{s+1}$ per
derivative. Higher derivatives already
have the corresponding power of
$\rho_{s+1}/\rho_s$. In particular the
one-position argument only needs
$j_{\bar w}=\bar w-w_0+1$ derivatives.
The constant is allowed to depend on $p$.
The highest power for the remainder
exists also in the mixed test norm of §3.
With $\mathcal P G=0$ the $i$th coefficient
is multiplied by the one-root gain
$CL^{-(\bar w-i+1)}$. The above error
uses $CL^{-w_0}$. With $\bar w<w_0$
there is just the latter gain on the
whole input. This gives fields (12).
It is valid with the test supremum inside
each output entry, since the same finite
list of numerical readings vanishes before
applying the absolute majorant (7) to the
remaining coefficients, and all assigned
argument sites occur in the recorded hull.

Thus the hypotheses for the column
construction of fields Theorem 2 are
satisfied by §4 and this estimate.
Use (13)–(18) there. In particular the
derivatives in a lower column are legal
since $j_{w'}+|\gamma|\le j_w$.
We give the comparison in detail. Let
$t<N$ now denote the level of the second
start, with exactly the same unmarked
calibration, link tests and reference
vectors. As in matching §1 write $\Delta$
on a column for the second minus the first
and use
$$
                  \omega_s=L^{-(t-1-s)/20},\qquad 0\le s<t .
$$
Both first steps have the readings in §4
because their raw stencils are dual at
the appropriate width. At $t-1$ take the
sum of the separate bounds, since
$\omega_{t-1}=1$. At $s<t-1$ the difference
of the two input columns obeys the same
zero conditions through $w$, including
the top constant reading which cancels
by (14) of fields. Use common records
with a zero where necessary and all
descendants as in birth §3. The physical
positions of the two central children
agree because the refinement is odd.
For $B$ of fields Theorem 2 we get
$$
           L^w\|\Delta B\|
              \le CL^{-19/20}\|\Delta D^{(w)}_{s+1}\| .             \tag{8}
$$
The average cancels the preimages.
All its readings in the triangular
solution have the same bound with a
fixed multiplier. To see this even on
the polynomials of positive degree,
use the spare output cover for their
norm on the short supports.

In increasing order of $w'+|\gamma|$
in fields (13), every new difference
of a matrix is a reading of $\Delta B$,
plus terms from previous matrix
differences with bounded coefficients,
and changes of the lower columns times
old off-diagonal matrices. The diagonal
reading of each unknown is the identity
in both systems. Thus, using (15) there,
the maximum over those indices satisfies
$$
 L^w \max_{w',\gamma}
       \|\Delta M_s^{(w;w',\gamma)}\|
 \le C L^{-19/20}\|\Delta D^{(w)}_{s+1}\|
      + C L^{-9/10}\max_{w''<w}\|\Delta D_s^{(w'')}\|.             \tag{9}
$$
An empty maximum on the right is zero.
The difference of (13), isolating the
new column on the diagonal, has the
same right side for $\|\Delta D_s^{(w)}\|$
after a fixed change of $C$. Indeed
$\|(M_s^{(w;w,0)})^{-1}\|\le2L^w$,
and the other factors are bounded by
fields (15). The constants in this
recursion are fixed before $L$. Induct
on the dimension and then down in $s$,
using $\omega_{s+1}=L^{1/20}\omega_s$
and $CL^{-9/10}<1/2$. It follows that
both left sides are bounded by $C\omega_s$,
also at $s=t-1$. From fields (16), its
fixed triangular inverse for the readings
and the inverse difference identity this
gives the same estimate for
$\Delta\mathcal D_s$ and
$\Delta((\mathcal P\mathcal D_s)^{-1})$.

For fields (17) divide each column
$(w,\gamma)$ by $L^{-w-\nu|\gamma|}$.
The resulting matrices have diagonal
blocks $H_w$ up to $CL^{-4/5}$, all
off-diagonal blocks bounded by the latter,
and differences at most $C\omega_s$ by
(9). Here $H_w$ is identical for the two
starts, and the coefficients from the
diagonal chain rule are fixed numbers.
The inverse matrices in these units have
norm at most $1+C'L^{-4/5}$ since
$\|H_w^{-1}\|\le1$. Their difference is
the negative of the second inverse times
the difference times the first inverse.
Undo the column scaling on the left of
each inverse. For $\delta=1/(40p)$ and
large enough $L$ this gives
$$
 \begin{aligned}
 \|L^{-4}\mathcal M_s^{-1}\|&\le L^{\bar w-4+\delta},\\
 \|L^{-4}\Delta(\mathcal M_s^{-1})\|
      &\le C L^{\bar w-4+\delta}\omega_s,\\
 \|\Delta\mathcal L_{s,i}\|&\le
   C L^{(\bar w-4+\delta)(s-i)}
        \sum_{\substack{i\le j<s\\\mathrm{changed\ levels}}}\omega_j
   \le C' L^{(\bar w-4+\delta)(s-i)}\omega_s,\qquad i\le s<t .       \tag{10}
 \end{aligned}
$$
For the last line keep the order of all
unchanged inverse factors, telescoping
once. The sum relative to $\omega_s$ is
at most $1/(L^{1/20}-1)$. This estimate
uses no condition number growing with
the full number of levels.

## 6. Products, scalar subtractions and their differences

For one group use fields (19)–(21) at
each start. For a set $I$ let $w_I$
be the top dimension in (19),
$\delta=1/(40p)$ and
$\kappa_I=w_I-4+(2|I|-1)\delta$.
The same $p,D,L,h$ and delay work for
each subset. In a product of $q\ge2$
factors, (3) costs $C_{p,L,h}L^{(q-1)\delta s}$
besides the factors, by subpower growth
of $p_s$ in $s+1$. For disjoint nonempty
$I_j$ with union $I$,
$$
 (q-1)\delta+
     \sum_{\substack{1\le j\le q\\\mathrm{factors}}}\kappa_{I_j}
        =w_I-4+(q-1+2|I|-q)\delta=\kappa_I.                         \tag{11}
$$
By (10) this gives (22) of fields for
single labels and its difference bound
with the additional $\omega_s$.
For the other sets apply (11) to the proper
subsets at level $s+1$ in (21). In a
difference telescope the product, using
one differenced factor. The factor
$\omega_{s+1}/\omega_s=L^{1/20}$ here
is part of the fixed forcing constant.
For $s=t-1$ use the individual bounds.

The linear part on the zero readings of
$Q_{s+1}$ has multiplier at most
$CL^{4-\max(w_I+1,w_0)+1/20}$
by §5. The bounded projection at the
output can be included in $C$. In units
of $L^{\kappa_Is}$ its exponent is at most
$$
 -1+\tfrac1{20}+(2|I|-1)\delta
                 \le-\tfrac9{10}-\tfrac1{40p}.
$$
The same exponent increased by $1/20$
suffices in difference units. Indeed
$\mathcal P\Delta Q_{s+1}=0$, and any
change of the projection at the output
is bounded by $C\omega_s$ times the
undifferenced output by §5. This proves
the bounds for $Q_s,z_s$ by the
downward geometric sum. If $w_I<w_0$
there is no projection to compare.
For the other direction use the exact
ancestor sum $v_s=-\sum_{i<s}\mathcal L_{s,i} z_i$
of fields Theorem 3, with the sum over
levels $0\le i<s$. By (10) the ratio for
a distance of one level in this sum is
bounded by
$$
       L^{w_I-4+\delta-\kappa_I}
             =L^{-2(|I|-1)\delta}\le L^{-2\delta}.
$$
For the difference use $\omega_i\le\omega_s$
on the $z_i$ term and (10) on the product
of inverses. This proves (22) and its
difference bound with $\omega_s$ for
$G_s(I)$ too. The identity
$\mathcal T_s\mathcal D_{s+1}[v_{s+1}]
=\mathcal D_s[v_s-z_s]$ at each parent
gives the exact recursion before estimating.
The term $v_t$ of the second start is
computed from its own columns and $z_i$.
There is no assertion that it equals
a transported microscopic counterterm.

Take the scalar (2) in each step, including
the linear contribution of $v_{s+1}$. By
the preceding bounds and (3) its cost is
$C_p L^{\kappa_Is}$ per root, and the
difference has the extra factor $\omega_s$
on the common levels. Subtract the whole
one-label scalar. For an even set of
at least two labels with $w_I\ge0$ the
subtraction uses the Taylor polynomial
of **total** degree $w_I$ at the central
site on a short lift as in scalar §2.
For a support without that lift the local
term is zero. For $w_I<0$ leave the scalar
unchanged, and odd sets have zero scalar.
A field term in (16) of fields at the birth
site has at most $w_I-w$ profile derivatives
on a stencil of weight $w$. On a constant
change of lift the spin signs are those of
the surviving field. They cancel for the
scalar. These statements also show locality
of the subtractions in products (11).
The single-label scalar is a linear
combination of microscopic site evaluations
and their indicated derivatives, by
linearity of the finite maps. In a product
on disjoint supports all multiple-label
terms of that exponent vanish.

For profiles of unit $C^{D+1}$ norms in
a fixed box, at support cover $n$ the error
has test norm at most
$C_p(1+n)^{w_I+1}\rho_s^{w_I+1}$ for $w_I\ge0$.
For orders at most $w_I$ apply Taylor's
formula to the respective derivative.
Higher orders in the norm on a product
of profiles exist through $D+1$ in each
position and already carry $\rho_s^{w_I+1}$.
Without a lift use $(1+n)\rho_s\ge c$.
At most $C_B a_s^{-4}(1+n)^4$ roots can
contribute for that cover since the root
must be within $C(1+n)b_s a_s$ of the
box, also for a subtracted polynomial.
Spend the spare cover on these powers.
The resulting exponent in $L^s$ is at most
$$
 \begin{aligned}
  4+\kappa_I-\nu(w_I+1)
       &=-1+(1-\nu)(w_I+1)+(2|I|-1)\delta
           \le-9/10 &&(w_I\ge0),\\
  4+\kappa_I&=w_I+(2|I|-1)\delta
           \le-19/20 &&(w_I<0).
 \end{aligned}                                                       \tag{12}
$$
In the second line $w_I$ is an integer.
For common supports the assignment of the
central site, lift and Taylor polynomial is
the same. Apply (12) to the difference,
and use the individual bounds on higher
levels. The total scalar remainder changes
by at most
$$
 C_{p,B}\left(
  \sum_{\substack{0\le j<t\\\mathrm{common\ steps}}}
                L^{-9j/10}\omega_j+
  \sum_{\substack{j\ge t\\\mathrm{earlier\ birth\ only}}}
                L^{-9j/10}\right)
       \le C'_{p,B}\omega_0 .                                       \tag{13}
$$
The first ratio is $L^{-17/20}$.

For a fixed grouped word apply (25) of
fields to sets meeting $m(I)\ge2$ groups.
Any term with such a set is supported
over one descendant of a profile of
each group. This remains true when a
derivative of a profile is read. Choose
one such point per group. Their distances
are at least $2\delta_0$. A traversal of
the connected ball cover with all these
points adjoined has length at most
$C n b_s a_s$, using a tree of the balls
and the descendants within each. To see
this for large $s$, take $b_s a_s$ so
small that each enlarged ball contains at
most one chosen point. Any such traversal
has length at least $2\delta_0(m(I)-1)$.
Thus $n\ge c_0(m(I)-1)L^{19s/20}$.
Going from exponent four to two on the
output gains $e^{-2c_0(m(I)-1)L^{19s/20}}$.
There is no lift $\mathcal D_s$ on this set,
and its scalar Taylor terms vanish by
disjointness. For the induction on subsets
the forcing of the evaluated recursion
is at most $CL^{Cs}$ for a fixed word.
For a difference include $\omega_{s+1}$
at $s<t-1$. The linear coefficient $CL$
and the extra ratio $L^{1/20}$ are absorbed
by half the gain for large $s$, and so is
the forcing polynomial in $L^s$. At the
upper boundary $s=t-1$ use the separate
estimates. Below the fixed threshold there
are finitely many steps. This proves fields
(26) and its difference with the extra
$\omega_s$. The scalar sum obeys (13)
at fixed period by the same gain after
the count of roots. These constants may
depend on the fixed word. The bound
independent of the number of groups in
a filled torus requires a separate
summation.

At a retained start $t$ the uncompensated
subtractions in the exponent must themselves
be estimated. At fixed degree, each Taylor
term in that exponent has cost at most a
fixed power of $1+n$ on the stencil tests
of §3 at unit profile norm. The spare
cover pays it. At each level $j<t$ the
result costs at most $CV_jL^{Cj}$ on the
whole torus, where $V_j$ counts the sites.
The same bound at $t$ applies to the raw
terms since each measured letter has norm
one and the good clovers satisfy §2.
At degree bounded by the given word length
the exponential uses at most that many
factors. The operator bound of birth §3
is therefore $C(V_t L^{Ct})^C\le e^{C'V_t}$
for this word. This uses the unsubtracted
operator before any cancellation with the
integrated scalar.

**The lower-dimensional prescription.** If
the original currents and pairs are used
with their own subtractions, keep their
tests with $\nu=9/10$ and the third-order
Taylor prescription of scalar (3). On this
list any nonzero raw occurrence uses at
least one signed fermion coordinate at its
site. Hence the distinct raw coordinates
bound the multiplicity there even when
the number of labels is arbitrary.
The proof of (3) above then has no
dependence on a group size. The zero
constant gain of §5 uses just the
Lipschitz difference for these tests,
and the largest one-root dimension
needed for the column is $7/2$.
The inverse per step costs at most
$L^{w+1/100}$ by §4 and the bounded
column argument of inverse §1. Thus
$4-w-1/100-2/5\ge9/100$. In collision
(4)–(11) the degree-two downward powers
are $1-9/10-4/5=-7/10$ and
$1/2-4/5=-3/10$, the upward power is
$-99/100+4/5=-19/100$, and at degree
at least three the downward power is
at most $1-6/5=-1/5$. The loss
$L^{s/100}$ for the rough product still
holds by (3). These give the cited
recursions with $\gamma=1/25$ and room
for the matching factor $L^{1/20}$ in
the downward estimates. The small radius
is chosen after the other constants as
in matching §3. The scalar power is
$4-4(9/10)-4/5-1/25=-11/25$ with
the radii restored, as in scalar (5).
The proof of scalar §§2–4 uses the
unchanged total order and the geometric
factor $2^{-k}$ for $k$ labels, so also
the operator bound of birth (2) and
the summation of matching (11) hold
for this prescription. Its finite contact
terms need not agree with those of (12).

This proves Proposition 2. Passing to
the vacuum division, reflection and volume
requires the additional estimates listed
in fields §2.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
