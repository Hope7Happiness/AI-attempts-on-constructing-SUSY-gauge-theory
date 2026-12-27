# Scientific review of the removal of unequal collision cutoffs

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Separation, Tuning,
Groups, Grids and Sectors.

**ACCEPT [Unequal §§1–5, (1)–(6)](overlap_dimension_four_unequal_dec27.md)**
at **92cfda36cfd3a8d442f6fa89b96aa5e70f46613b**.
I requested a direct pin for Limits in
**96856c4dc02366091f5d24e8048ed2eb66394495**.
Removing only that added citation recovers that blob.
All twenty direct inputs agree on disk and at
**3793169a4f4aa580c411ad92e69e64a636358304**.
I verified the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Retain the cited adjoint inputs and the hypotheses of §§7–16
and 118–120, especially Proposition 118.6 and Lemma 118.7 on
pp. 954–955. Use massless adjoint Majorana overlap, periodic
fundamental $SU(2)$ links, antiperiodic spin on all four axes,
zero angle, trivial imposed center, all saturations and the
original single vacuum denominator. Take the cutoff limit at
fixed period and then the selected period limit at the same
physical scale.

## 1. Which lists enter the mixed estimate

Use [Batches §§1–4, (1)–(5)](overlap_dimension_four_batches_dec27.md)
**ba74552ecbb592d43686ca57ebbec53f13af80ee**.
At every application the input positions have disjoint sets
of original labels. The sum of dimensions minus four per
position, increased by the orders of the new field jets,
cannot increase under a partition by Batches (2). Apply
this also to each sublist before a merge. Thus the dimension
ceiling $\Delta$ in [Limits (2)–(5)](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
can be chosen once over all possible current field types.
For example two inputs of dimension six allow one output
of dimension eight. The number of positions per group
is bounded by the original $p$.

At level $l$ take $\delta=1/(40p)$ and
$\kappa_*=\max(\Delta-4,0)+4\delta$ as in Limits.
For a nonempty current set $I$ the exponent after the
radius of Limits (2) satisfies
$$
 w_I-4+\delta-|I|\kappa_*
     \le \delta-4|I|\delta\le-2\delta .
$$
The projected difference uses [Tuning (4)–(8)](overlap_dimension_four_tuning_dec27.md)
**1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**
as in Batches §4. The finite sum of previous increments
in Batches (4) has this bound since every earlier gain
is at most one.
The unmodified term uses [Products (6), (8), (10)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
Every derivative involved in a collapsed profile is
supported in the original profile support. A mixed
replacement requires one point common to disjoint
group supports and vanishes. An event between separated
groups contributes one with zero positive derivatives
once its support radius is smaller than the gap.
The remaining terms use exactly the restricted lists.

## 2. Through an interval of levels

The sum over incident sets in [Connected (1)–(3)](overlap_division_connected_dec24.md)
**410a60374454c009fc491f795d845805283f7f17**
is inside the root supremum. For $m\ge2$ groups a nonzero
connected record has an original read or a diagonal jet
in every group. This includes the argument parents of
numbers joined to a nonscalar through an earlier event.
A number outside such a join stays outside the ordinary
nonlinear operation. Enlarging the actual parent cells
by a fixed multiple of $a_l$ leaves a fixed positive gap
at late levels. Traversing a tree of cover $n$ therefore
gives $c(m-1)\le C n b_l a_l$. By
[Columns §3](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
this implies (4) with a constant independent of $m$.

Between consecutive batches, [Volume (3)–(4)](overlap_dimension_four_volume_dec27.md)
**3c92ee439af322716b14d5bf81bbfe63c4451c87**
applies with switch weights one. For its internal and
mixed costs $g_l,h_l$ the input bound on the step is
$C_jL h_{l+1}+p_l(g_{l+1}+h_{l+1})^2$ under the stated
smallness condition. Every set is nonempty at the upper
endpoint, giving a factor $r_*$ there. First close the
small-radius induction at exponent two. At an output
where (3) is needed use the larger reserve once. The
logarithm of the restoration cost is bounded by
$$
 2(m-1)\left(
    p\log(1/r_*)+\log A+(p\kappa_*+B)\log M_{0,l+1}
         \right).
$$
By [Step (3)–(5)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
this and the logarithms of the step factors consume
at most one spare cover unit for sufficiently late
$l$, after $r_*$ is fixed. Another unit gives (3).
The lower threshold may be increased a finite number
of times. No constant is iterated over the distance
between batches.

The mixed numerical terms have zero homogeneous
subtractions on separated supports. Their rooted
extractions project as in [Separation §3](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**.
There is only one preimage count per scalar. Indeed
$$
 M_{s,l}^4 e^{-c M_{0,l}^{19/20}}
 \le C_c M_{s,l}^{-1}e^{-(c/2)M_{0,s}^{19/20}},
 \qquad M_{s,l}^{-1}\le 3^{-(l-s)}.
$$
This follows by bounding $M_{s,l}^5 e^{-(c/2)M_{s,l}^{19/20}}$.
The extra weight in (3) only decreases under projection.
A tie requires no intervening step. For a single group the
whole scalar at the current level instead uses
[Grids (2)–(8)](overlap_dimension_four_grids_dec27.md)
**cd6add3563fd637761cadf3a77022d4973799f95**.
Batches §4 supplies its aligned change, including
the pending lower subtractions. This avoids any cost in
the ratio to an earlier radius.

## 3. Event factors and the sum over groups

Use [Groups §§2–3](overlap_dimension_four_groups_dec27.md)
**e274a34ca30089e3c2e336a0411326d7452bdaed**.
A selected close event connects all its incident
occurrences. Each edge of its complete graph can use
a pair of actual parents within $C a_s$. Test this
condition before taking Fourier bounds. A spanning tree
of the union suffices. All decisions on other events
cost at most two per event in each touched group.
Internal factors on one occurrence may be expanded
by the same rule. The support used here never includes
the volume of a rectangular test hull as active cells.

For each nonconstant output mode in a group, integration
by parts to order $r+6$ in a largest frequency coordinate
pays the order $r$ profile cost and leaves
$(1+|k|)^{-6}$ for $k\in\mathbb Z^4$. The zero mode
uses the direct bound. Each derivative
on the current multiplier costs at most a fixed power of
$M_{0,s}$. Earlier differentiations are accounted for by
the input test order. The concatenation uses the fixed
number of substitutions on a group, so these orders do
not depend on any ratio. The fields and derivatives of
step 1 of Batches are already assigned before multiplying
the new factors. In particular differentiation by the
old insertion can still hit the new factors.

Normalize the summable weights separately at every
position. In the average over all groups, summing out
an unused pattern and its modes contributes one.
Recovering the finite pattern choices on incident groups
costs at most $C^m$. A partial choice extends to a full
choice because the unused labels can be omitted by
restriction. The positive upper estimate can use
independent choices at different vertices. In the
actual coefficient each group retains a common choice.

By [Packing §§2–3](overlap_dimension_four_packing_dec27.md)
**b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**
and [Fixed marks §§1–3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**
the temporary factor $M_{0,s}^{-D_*}$ per pre-merge
position makes the marked hit at most $M_{0,s}^{-2}$.
Each merged block uses at least one such position.
Unmarked packing hits enter only on restoration.
The unordered divisor, the cost $n^j e^{-n}\le j!$
for $j$ children and the incident-site count of Groups
give the geometric tree bound. The regular derivative
allocations and diameter polynomial use the total cover
of each joined class. The restored record still reaches
all $m$ groups. Thus the logarithm of the restoration
and extra weight is at most
$2(m-1)(\log A+(pD_*+B)\log M_{0,s})$, paid by (4).

## 4. One switch per group

For the switch $z_c$ of Volume (2) the rule $z_c^2=z_c$
is necessary even if several vertices in group $c$ have
changed. For example, two costs with values $(1,3)$ and
$(2,5)$ have product difference $3\cdot5-1\cdot2=13$.
Multiplying their separate differences gives $6$.
At $K_q=1$ interpolation in $m$ groups costs at most
$3^m$ by expanding the alternatives $1-z_c,z_c$.
The initial mixed number can use $K_0^m\le M^{m/8}$
directly in (3).

For the smallest level $q$, any batch $t\ge q$ and
$s\le q$, the switch weight of Volume has
$$
 \left(K_s M_{s,t}^{-1/8}\right)^8
    =\frac{1}{M_{s,\max(s,l_0)} M_{q,t}}\le1 .
$$
A weight based on the finest level would fail on a
coarser increment. Telescope once over the batches in
each group, using Batches (4) for the nonscalar and
Grids at zero for the total scalar before taking
absolute values. The unchanged scalar uses Grids and
Separation (2)–(4) on singletons. This gives the
internal bound of Volume (3) and its final scalar
bound. The mixed terms below $q$ use Volume (4)–(5).
There are $h(d/\ell)^4$ switches and at most
$pg(d/\ell)^4$ original labels. Removing their weights
from the exponential bound with one vacuum denominator
gives (6) since $K_0=(M/M_{0,l_0})^{1/8}$.

## 5. Physical limits and scope

Use the extra columns of [Field equations after (15b)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
on the common choice of [Selection §2](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**.
At every fixed integer assignment the finite coordinates
of Batches (3) admit the stated countable diagonal
selection for the fixed shapes. The numerical sums of
[Numbers (6)](overlap_dimension_four_numbers_dec27.md)
**8e8a8195463204d1f36d2e93d6d8deba526de73f**
on a compact smooth test converge with every required
remaining derivative by uniform continuity of that
derivative. At fixed radii each multiplication and
diagonal restriction is continuous at the required
higher finite orders. The fixed-period bounds of Limits
and [Translations §§2–4](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
therefore allow these varying tests at the cutoff limit.
For each surviving pair of fields, any original label
in one and any original label in the other were present
and distinct at their pair event. Its factor and all
derivatives vanish near this diagonal. The assertion
for all pairs in §5 follows even after integrating the
numerical labels. Unassigned diagonals retain the
completed product.

Use [Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
on the whole reversed list, transporting the shapes,
jets and coefficients with it. Each block preserves
total parity. The four-axis chessboard root at the
cutoff limit removes the exponent $(d/\ell)^4$ of
(6). For a joint test on $p$ positions the tensor
order $r_0$ costs at most $p r_0$ powers of frequency,
so $p r_0+4p+2$ suffices for summation.

For [Sectors §§1–4](overlap_dimension_four_sectors_dec27.md)
**70ea52c6917bcfa1e91eb9951500127561852a50**
use [Slab (1)–(3)](overlap_diagonal_density_slab_dec26.md)
**3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
With $m$ copies in a time cell and $n$ a multiple
of $m$, the resulting power is
$(-mh/8)(2n/m)/(2n)=-h/8$. The endpoint constants
drop out and the two free heat margins give the energy
weights. This acts on the same simultaneous sectors
at each fixed assignment. Gaps between translated
cells allow restriction as in §1 above. In
[Evaluation (1)–(3)](overlap_joint_covariance_evaluation_dec27.md)
**b05723c06ecd352845b0eed53e1d945ec387f16e**
the one measured evaluation commutes with the entire
finite sequence of smooth multipliers on polynomial
positions, jets, restrictions and numerical integrals.
No measured pair is cut.

I reran the [Schedule checks](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**,
[Order checks](check_overlap_order_dec26.py)
**d77a3f1340be6ef05d76de9fd04e2672ea5ad782**,
[Joint stress checks](check_overlap_joint_stress_dec27.py)
**9dba10684db9691d54f246d9142298a90094bb25**
and [Collision checks](check_overlap_division_collision_dec25.py)
**5fd158d5ac8d393e2b87aef7d5ee1b657f2bf699**.
All passed. Independent exact controls included 3,834
three-stage histories of merging and consuming blocks,
20,094 surviving pair incidences, 1,778 switch assignments,
247 probability marginals, 4,290 weighted increments and
5,984 traversal power checks. Discarding the second label
of a merged pair loses its event with a third label.

This acceptance concerns a fixed finite batch list with
the subtractions of Batches, including ties. The ratio
bound applies to subsequent removal after the prescribed
limits. It gives no estimate for a moving finest level
at fixed depth. This is an internal scientific review
without a grade or formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
