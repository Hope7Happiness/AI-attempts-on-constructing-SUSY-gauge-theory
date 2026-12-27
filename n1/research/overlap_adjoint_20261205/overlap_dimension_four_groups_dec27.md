# The pair multipliers at one level for arbitrarily many separated groups

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **d913460f446fa7451f8a3be63e40ac141c3ba8e0**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns §§1–4, (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products §§1–5, (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations §§1–4, (1)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits §§1–4, (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Separation (1)–(6)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Packing (1)–(5)](overlap_dimension_four_packing_dec27.md)
  **b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**.
* [Startup §1, (1)–(2)](overlap_occupied_startup_dec24.md)
  **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**.
* [Integrand §§1 and 3](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Fixed marks §§1–3, (1)–(3)](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Packing of observations §1](overlap_division_gauge_dec24.md)
  **92b4963a0321396d236d9174499722f4d308d2a5**.
* [Local §§1–2](overlap_division_local_dec24.md)
  **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**.
* [Integration §4, (7)](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Connected §§1–3, (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Tuning (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Reflection §§4–5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.

## 1. The assertion at the intermediate level

Use Limits §3. In each cell of side $\ell$ take at most
$g$ groups with a fixed margin from its faces. Distinct
groups are separated by at least $2\delta_0>0$.
Each has at most $p$ original labels in fixed finite
weight spaces. A group can have all internal coincidences.
Use product profiles in bounded sets of a sufficiently
high fixed smooth norm on the cell. A reflected image
uses the reflected data and the actual reversed word.
In each group choose either the provisional cut product
$Z'$ of Numbers (2) or the uncut $Z$ there. This describes
insertions in the *same* integral. The notation does
not mean a product of vacuum expectations. The pure
numerical subtractions of Numbers (1) can be left outside
the following calculation. No such subtraction joins
different groups.

Integrate to $q$ and apply the regrouping of Packing.
A surviving field block is internal to one original group.
Pair multipliers join positions within the cut groups only.
For sufficiently large $q$ the factors across groups in
(1) of Separation would be identically one anyway.
Use $M=M_{0,q}$. Inside the supremum over level-$q$
roots sum the absolute evaluated array costs over
**all** sets meeting $m\ge2$ groups, regular, exceptional
and extracted scalar, retaining a fixed cover exponent
at least two. One may also sum over the two choices
above for each incident group only. At the scalar include
the accumulated mixed terms from the steps above $q$.
There are constants $c,C>0$ independent of volume,
depth and number of groups with the following bound
on this sum:
$$
                              C e^{-cM^{19/20}} .                   \tag{1}
$$
A fixed extra factor $A^m M^{B m}$ may be included for
each set in (1), with fixed $A\ge1$, $B\ge0$ and adjusted
constants. The input for a set internal to one group
is just its calculation alone in Tuning or Products.
The proof of (1) does not use a bound uniform in the
number of labels *inside* a group.

## 2. The ordinary integration above $q$

First choose a list of actual output fields in each
group after collapsing its chosen blocks. All allowed
output dimensions are bounded in terms of the original
list sizes and dimensions by the rule $w\le w_I$.
All choices for the labels, jets, partitions and the
cut or uncut rule in one group belong to a fixed
finite list. For the moment give the field occurrences
unit smooth profiles on their own group with the same
support margins. The needed norm can be taken at the
largest orders used for these lists in Limits. Apply
Products to a group with these actual fields. Above
$q$ keep its nonscalar arrays, including the auxiliary
multi-label counterterms of that construction. For
a cut group the latter vanish on imposing all internal
pair factors by Separation §3. Use the same linear
rule on the full joint test, including the ordinary
subtracted terms in every uncut group. All additional
numerical terms supported in a single group are
external to mixed occurrences.

Here is the cost estimate for mixed occurrences before
applying the multipliers. For fixed field lists,
uniformly on unit profiles, the sum at level $s\ge q$
of mixed nonscalar entries and of the scalar entries
generated in the step to $s$, with the support and
placement records kept, is bounded by
$$
                       C e^{-c M_{0,s}^{19/20}} .                   \tag{2}
$$
Use the proof of Limits (3)–(5). There are at most
$pm$ field occurrences on a set meeting $m$ groups.
The original starting terms are zero on such a
set and a surviving connected output sees a point
of each group. At cover $n$ the traversal bound
there is
$$
                 n\ge c_0(m-1) M_{0,s}^{19/20}.                    \tag{3}
$$
The proof uses the sum over sets inside the root
supremum. In restoring its fixed radii and then
unit radii one pays at most $C^m M_{0,s+1}^{C m}$.
Reserve additional fixed output exponents before
the step as in Products §5. A further unit over
the desired output exponent pays the displayed
powers by (3), since $m\le2(m-1)$ and Step (3)–(4)
bounds the ratio at $s+1$. For an extracted
scalar at $s$ to be recorded at $q$ take its
ancestor, costing $M_{q,s}^4$ choices, and use
the cover projection of Separation §3. The
series of (2) with this factor is bounded by
$C e^{-c' M^{19/20}}$. These bounds use one
power of the number of preimages per recorded
scalar root, not a power per field in the word.

For use in absolute sums we specify the uniformity
in the profiles. It suffices to take independent
positive sums of profile types at each occurrence
with summable weights and norm at most one. One
way is to assign independently a type to each
possible group, using a probability on the finite
list of patterns with strictly positive probabilities.
For each pattern assign its positions independent
unit profiles from the prescribed discrete lists
with their probability weights. The average of
the positive sum over the selected sets in (2)
has exactly these averaged costs on the incident
groups, since an entry ignores all unused labels.
Removing the probabilities of the finite patterns
costs at most $C^m$ on each mixed set, paid in
(3). This argument also permits repeated use of
the bound on different vertices of an upper
estimate by independent assignments, discarding
incompatibility in a positive sum. The actual
identity always uses one consistent choice per
group. There is no factor exponential in the
number of *vacant* cells.

## 3. Joint profile costs and summation at $q$

We give the absolute estimate that allows the
regrouping, since bounding a product of separately
cut factors would miss terms. At one group there
are at most $p$ surviving positions in a fixed
box. For a given selection of edges in (1) of
Packing multiply the internal factors and the
chosen $f$'s. Equivalently expand each $f$ into
nonempty subsets of the close pairs it joins.
Only pairs in a common group occur. A nonzero
selected term requires every indicated close
edge to be possible on the corresponding support
records. Keep this condition before estimating
by Fourier series. For one connected class of
the selected edges use its multiplier on its own
argument positions. If the class meets several
groups, the multiplier is a product over these
groups. The number of all selections is at most
$C_p$ per touched group, since even across
occurrences there are at most $\binom p2$ possible
position pairs there.

The following upper estimate deliberately allows
a fixed power of $M$ per label. It is used only
to obtain (1). In translated cell coordinates
extend the multiplier smoothly with a fixed
cutoff equal to one on the smaller boxes. Expand
on a larger box of fixed side. Keep the original
profiles, their indicated diagonal derivatives
and support cutoffs on their own occurrences.
For any chosen fixed $r$ sufficient for the
unit tests in §2, each Fourier exponential of
frequency index $k\in\mathbb Z^4$ times the
profile on that position costs at most
$C(1+|k|)^r$ in this norm. Integration by
parts in each of the at most $p$ variables
bounds the coefficients after these costs by
$$
          C M^C
             \prod_{\substack{i\\\mathrm{positions\ present}}}
                            (1+|k_i|)^{-6}.                        \tag{4}
$$
Indeed every needed derivative on a close
factor costs at most $C/a_q$, and Tuning (9)
also costs a fixed power of $M$. A collapsed
position still has a profile given by a product
of the indicated original derivatives. The
support of the profile is unchanged by a mode.
For vector-valued terms expand the finite fixed
basis. The majorant divided by its mass on each
individual frequency gives exactly the independent
type weights in §2. Terms in different connected
classes with positions in one group can be bounded
this way independently at a cost at most a fixed
power per label. This argument never asks for a
Fourier estimate in a box of side $d$ or with an
order growing with the number of groups.

Localize the argument records used for close
edges if necessary. At finite cutoff each recorded
support contains the actual parents of its test
arguments. Use boxes of side $C a_q$ at these
parents, including the supports of the smooth
partition in Separation (2). If two boxes cannot
meet a required edge of length at most $C_\eta a_q$,
the corresponding functional vanishes on that
term. The connected cover of surviving supports
therefore joins across that edge at distance at
most a fixed number of sites. One can keep the
whole union of the allowed parent sites of an entry
in lieu of choosing one box per argument. For a
scalar accumulated from above, use its projected
support, not the full rectangular hull in a test
norm. This test for vanishing is made on each
record before the absolute bound (4) is applied
to the nonzero term. The support and assignment
choices are those already included in (2).
There is no independent count of points of the
hull for each variable in a mixed entry.

For clarity consider the positive sum of all input
vertices of Packing §2, with an extra radius
$M^{-D_*}$ per original label, where $D_*$ is
a sufficiently large fixed integer for the
present estimate only. Mixed vertices from above
have (2) with the costs of (4), using (3) to
pay fixed powers per incident group. Pure
vertices from a single group have at most
polynomial cost in $M$ per label. For nonscalar
ones this follows before imposing the factors
from Products (6). For a cut scalar containing
several positions use its internal factors
first, as in Separation (5)–(6), retaining the
short-distance requirement on the support
before (4). Thus the scalar sum over $s\ge q$
is finite with the stated polynomial cost.
For one position use Separation (3).
Pure uncut numbers can be left out of the
regrouping since no selected edge hits them.
At a given root and cover $n$ the number of
possible cells for a single-group contribution
is at most $C_\ell(1+n)^4$, by Limits §3.
Consequently the sum of the marked inputs in
hit norm can be made at most $M^{-2}$ by
increasing $D_*$. Here and below the fixed
output reserves include the extra units needed
for the hit conversion and the joined supports.

To see the bound after regrouping, connect
vertices by a possible close edge or by support
intersection in the packing restoration. Use
neighborhoods enlarged by a fixed number of
sites for the first test. Their per-cover
choice of sites is at most $C(1+b_q)^4 n$.
A connected output then costs a rooted tree
on its occurrences. The possible selected
edges beyond a tree have already been paid
in (4) and the $C_p$ factors. The relations
of overlapping retained classes are determined
by their supports and do not require enumerating
arbitrary subgraphs of the packing. For the
tree bound ignore impossible edges, and use
the positive upper bound on *all* such connected
families. An unordered family on $k$ distinct
marked or unmarked occurrences has its usual
ordered divisor $1/k!$ on summing ordered
tuples, including the partition of distinct
source sets. A chosen incident root cancels
one factor $k$. The argument of Fixed marks
(1) therefore bounds the sum by the geometric
tree series, with $n^l e^{-n}\le l!$ paying
for $l$ children. The unmarked packing
vertices have the small hit of Step (5).
The combined hit times $C(1+b_q)^4$ tends
to zero. Gauge derivative and slot moment
costs for a joined regular class use the
total diameter polynomial in Packing §3,
and at most $k^{R_q}$ allocations of the
$R_q$ link derivatives. Since $k$ is at most
the sum of the covers, the latter factor is
also paid once by spare cover and a scale
polynomial. There are no link derivatives
on a joined forced branch. Thus with the
extra radii the whole sum at a root is bounded
by a constant, also for the required larger
output exponent. These estimates apply to
the finite truncations of the actual sums
and justify their absolute reassembly.

Finally, a surviving mixed output sees at
least one argument region in each incident
group. Enlargement by $C a_q$ preserves
a fixed positive inter-group gap for large
$q$. Equation (3) therefore holds again at
$q$, with a decreased constant, now on the
*new* supports, also when the union was
joined through an unmarked packing. Restoring
$M^{D_*pm}$ and including any fixed
$A^m M^{Bm}$ in (1) consumes only part of
the spare exponential. This proves (1).

In particular for a set internal to one group
the operation is unchanged in a larger torus
calculation at that same period. All choices
on other marked positions disappear on setting
their variables to zero, while **unmarked**
packing entries remain in both calculations.
The one-group estimate used below $q$ is
Tuning (1), with no polynomial loss from
(4) on such a set.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
