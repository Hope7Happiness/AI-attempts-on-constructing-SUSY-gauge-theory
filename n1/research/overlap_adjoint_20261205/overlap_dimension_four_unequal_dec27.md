# Uniform removal of overlapping cutoffs with independent radii

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **3793169a4f4aa580c411ad92e69e64a636358304**.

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

* [Step §§1–2, (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns §§1–4, (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products §§1–5, (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Limits §§1–5, (1)–(6)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Translations §§1–3, (1)–(7)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Separation §§1–3, (1)–(6)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Packing (1)–(5)](overlap_dimension_four_packing_dec27.md)
  **b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**.
* [Tuning (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Groups §§1–3, (1)–(4)](overlap_dimension_four_groups_dec27.md)
  **e274a34ca30089e3c2e336a0411326d7452bdaed**.
* [Volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Grids §§1–4, (1)–(8)](overlap_dimension_four_grids_dec27.md)
  **cd6add3563fd637761cadf3a77022d4973799f95**.
* [Field equations after (15b)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Reflection §§4–5, (12)–(14)](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Fixed marks §§1–3](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Connected §§1–3](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Batches §§1–5, (1)–(5)](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
* [Sectors §§1–4, (1)–(7)](overlap_dimension_four_sectors_dec27.md)
  **70ea52c6917bcfa1e91eb9951500127561852a50**.
* [Slab §§1–3, (1)–(5)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Evaluation §§1–4, (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.

## 1. Statement for a finite set of events

Take Batches on a fixed list. Keep the shapes
of its smooth functions fixed. Denote by $q$
the **smallest** schedule level in the list of
batches, so $a_q$ is the largest radius, and
put $M=M_{0,q}=a_0/a_q$. Write $F^0$ for the
original physical product with the averaged
scalar prescription and $F$ for the result of
all the batches. At a fixed list of levels
the choices of coefficients will pass first
through the cutoff and then the selected
period limits. No upper bound on a ratio
of two radii is required.

**Theorem.** The limiting insertion on any
fixed smooth joint test $\Phi$ satisfies
$$
   \boxed{\displaystyle
     |\omega_\infty((F-F^0)(\Phi))|
                      \le C M^{-1/8}\|\Phi\|_{C^r}.}               \tag{1}
$$
Here $\omega_\infty$ on polynomial positions
is the corrected four-space functional of
Translations, $r$ is finite, and the constant
can depend on the compact test box and the
fixed types. For $h$ differences in groups
separated from one another and any other
groups by fixed positive gaps, the power in
the bound is $M^{-h/8}$ with $q$ the minimum
across the groups. The other groups may
use either of their two products. There
is no separation condition inside a group.
The estimates hold also for the cutoff
limits on sufficiently large selected
periods with the same constants.

For example assign one level $q_{ij}$ to
each unordered pair of $p$ positions and
apply all the factors (1) of Batches. The
term using no replacements is the original
separated product on the test
$$
         \Phi(y)
           \prod_{\substack{1\le i<j\le p\\\mathrm{position\ pairs}}}
             \big(1-\eta_{\{i,j\}}((y_i-y_j)/a_{q_{ij}})\big).
                                                                    \tag{2}
$$
Every remaining term is specified recursively
by (3)–(5) of Batches, including the order of
all derivatives. Thus the error in (1) uses
the **largest** radius even when the smallest
one is arbitrarily far down the schedule.
The assertion concerns these particular local
subtractions. Changing a radius while keeping
all coefficients fixed is not asserted to
preserve the limit.

## 2. Mixed arrays between two consecutive batches

Use the reflected cells and group bounds $g,p$
of Groups. In the filled estimate one repeats
the pattern of one cell. Its number of batches,
including a common ordering for finitely many
different group patterns inside the cell,
is fixed independently of the number of cells.
For any assignments of these patterns or
their restrictions within the cells, omit
events between groups. Every factor for such
an event would be identically one with its
nonconstant derivatives zero on the supports,
once the largest radius is small enough.
A replacement joining groups evaluates jets
on disjoint supports and is zero. This explains
why the grouped calculation agrees with the
full-list one on those supports. The label sets
on surviving positions are carried along
exactly as in Batches.

At each batch level $s$ we need, before and
after processing the batch, the following
mixed estimate. Take the sum over all sets
meeting $m\ge2$ groups inside the supremum
over roots. Give each such set the extra
weight $A^m M_{0,s}^{B m}$, with fixed
$A\ge1$, $B\ge0$. For bounded smooth product
profiles the evaluated mixed nonscalar entries
and the mixed numerical exponent with their
support records have total cost bounded by
$$
                         C e^{-c M_{0,s}^{19/20}} .                 \tag{3}
$$
Constants may change at each of the fixed
number of batches. Use any needed fixed
cover exponent at the output. One may sum
over the finite allowed patterns of the
incident groups, including the possible field
lists after steps 1–2 of Batches. At a given
batch, in taking this sum, each group has
at most a fixed finite number of patterns
independent of the *values* of the radii.

Just before the first batch (3) is Groups
(2)–(3). In detail use the usual physical
starting terms, which vanish across distinct
groups. For the mixed scalar retain the sum
of the generated numbers, projecting their
roots and covers to the batch level. All
homogeneous numerical subtractions on mixed
sets vanish by the common diagonal condition.
For the other sets the original $U_s$ is
Grids §4. For each of the finitely many
possible merged lists use the same argument.
Every later field list still has the uniform
finite bound on types of Batches (2).

Suppose (3) holds just after a batch at
level $t$, and the next batch is at $s<t$.
Integrate down with the original steps.
Use $r_l$ of Volume §2, for $s\le l\le t$,
and no weight on switches yet. A single
group at level $l$ has the bound in Volume
(3) by Batches (4) and Products. The constant
may increase by a factor depending on the
fixed number of previous batches. The
support count at a root is unchanged since
every nonscalar occurrence still reads at
least one position of its group. For the
mixed bound at the initial level $t$ use
(3) and the factor $r_*$ supplied by the
nonempty sets. For the subsequent levels
use Volume (4) without the switch cost.
A nonzero mixed record still reaches a
profile or a derivative in each incident
group. Indeed earlier scalar terms which
joined a nonscalar occurrence by a selected
close factor had their actual argument
parents included in its support by Packing.
Restriction to an original diagonal keeps
the argument in the same region. A pure
numerical term which has not joined any
other occurrence cannot participate in
a nonlinear step. Thus the traversal
bound is still
$$
                  n\ge c_0(m-1)M_{0,l}^{19/20}                     \tag{4}
$$
for cover $n$, with uniform $c_0>0$.

For clarity on the reserves, for a desired
fixed output exponent use the bound of
Products §5 as in Limits §3 with two more
units before using (4). Induct at exponent
two, and use the same step estimate once
for the larger exponent on the output
being read. At $t$ itself use the output
reserve of the preceding batch. With $L=L_{l+1}$
the restoration from $r_{l+1}$ to unit
radii and the desired weight in (3)
costs at most
$$
          r_*^{-pm} A^m M_{0,l+1}^{(p\kappa_*+B)m}.
$$
To avoid any dependence of the induction
threshold on $r_*$, first perform the small
radius induction of Volume (3)–(4) without
restoring the weights. Then $r_*>0$ is fixed.
When reading an output take the lower bound
on $s$ larger if needed. By Step (3)–(4)
and $m\le2(m-1)$ a spare exponential in
(4) pays this cost, the linear factor $C_jL$
and the scale polynomial. This gives (3)
at each $l$ for the nonscalar entries and
the scalar generated there, using the same
nonlinear input bound as Volume. No step
constant is raised to $t-s$.

Project the initial mixed scalar and each
new scalar to $s$. For a term from level
$l\ge s$ this costs $M_{s,l}^4$ per root,
with a fixed cover conversion by Separation
§3. For the extra weight use (3) already
at $l$ since $M_{0,s}\le M_{0,l}$.
The sum of $M_{s,l}^4 e^{-c M_{0,l}^{19/20}}$
over $l\ge s$ is bounded by
$C e^{-c' M_{0,s}^{19/20}}$ using
$M_{s,l}\ge3^{l-s}$. This proves (3)
before the next batch. For a tie there
is no intervening integration or projection.

## 3. Mixed arrays through a batch

At the present level $s$ take the estimate
just obtained for **all** the needed merged
input lists. For a single group take the
bounds of Batches §2 and Grids (3) at this
level, including the full scalar. For clarity
there is no factor depending on a finer
level in the cost of a single-group number
at $s$. Bounding its individual earlier
coefficients in physical units without the
subtractions would not give this property.

Apply the estimate of Groups §3 with the
following details for the new operations.

* As in Batches §3, expand each factor
  into one or the selected close factor.
  An event joining several occurrences gives
  a connected graph on them by joining all
  its incident pairs. Each such pair passes
  the support test at distance $C a_s$.
  Keep this test on the actual records prior
  to any Fourier estimate. The number of
  choices of all selected events per touched
  group is bounded by two to the number
  of events there. It is independent of
  the number of occurrences in other cells.
  Edges not in a chosen connecting tree
  therefore cost only a fixed factor per
  group, with no sum over general graphs
  of all the occurrences.
* The multiplier on a connected class
  factors over the incident groups. In
  one group its derivatives in physical
  coordinates cost fixed powers of $M_{0,s}$,
  including on repeated arguments of an
  event. The new field coefficients have
  (3) of Batches at $s$. The profile
  derivatives of a block are taken before
  the new multipliers. For product profiles
  the new profile is a product of the
  indicated derivatives. Use a fixed enlarged
  box at each group to expand the multiplier.
  As in Groups (4) the cost after the
  indicated smooth norms is bounded by
  $C M_{0,s}^C$ times a product of weights
  $(1+|k|)^{-6}$ in four coordinates per
  output position. Older differentiations
  of this test are included in the input
  norm at $s$. The number and orders of
  derivatives are fixed before the scale
  values are varied.
* The mixed bound before the batch is
  for the sum over sets inside the root
  supremum. To put these profile costs
  inside that sum use exactly the averaging
  of Groups §2. Choose a pattern, including
  all amalgamations and output fields, with
  positive fixed probability in each group,
  and independently choose each mode with
  the normalized weights obtained by dividing
  $(1+|k|)^{-6}$ by their sum.
  An entry depends only on its incident
  groups. The marginal removes all choices
  on absent groups. Undoing the finite
  pattern weights costs at most $C^m$.
  This is valid also for a partial list
  in a group, by extending the choice to
  a pattern on the remaining labels and
  using restriction. In an upper bound
  different vertices may use independent
  assignments. The number of vertices
  touched per group is bounded by its
  number of original labels. There is
  no product of the numbers of choices
  on the empty part of the torus.

Now use the temporary factor
$M_{0,s}^{-D_*}$ per original position as
in Groups §3. Here positions at the current
stage count before step 1 of Batches. A
merged block uses at least one such position.
The pure-group summed hits have only fixed
powers of $M_{0,s}$ per position by the
previous estimates, with a fixed polynomial
in the cover for the possible cell count.
For a mixed input use (3) before this batch,
including its allowance for powers per group.
The temporary marked hit is then at most
$M_{0,s}^{-2}$ for large $D_*$.
The unmarked hit of Step (5) and the rooted
tree estimate of Groups §3 still apply.
Indeed the edges of the joining tree are
close incidences or intersections of
retained supports. Unmarked vertices enter
only in the original packing restoration.
The choices of selected events beyond the
tree have already been charged. The
regular derivative allocations and the
diameter power are paid once per joined
regular class by the spare cover there.
Thus the temporary bound holds with the
needed output reserve. For a surviving
mixed record apply (4) to the new cover.
This restores the temporary radii and the
extra weight in (3), at cost at most
$$
                   A^m M_{0,s}^{(pD_*+B)m}.
$$
The additional number of Batches (5)
is internal to a single group and remains
outside this regrouping. This proves (3)
across the batch. Use the fixed late-level
reserves of Batches §2, taking enough for
the finitely many such applications and
for projection of each scalar. The proof
of (3) is complete.

## 4. One switch for an entire list of radii

For each group carrying a difference use
one switch of Volume §2 for its whole
history of events. State zero uses the
original physical product and one uses
the transformed one, including all the
numbers. Their label sets agree. Only
group choices used by a record can enter
that record. In particular a merged field
in (3) carries the switch of its original
group. Take the last level $q$ of §1 and
$K_s,r_s$ of Volume (2) at $s\le q$.
The mixed initial cost in that proof at
$q$ follows from (3) here with $3^m$,
including the scalar at final weights
by $K_0^m\le M^{m/8}$.

On a single group telescope the increments
of Batches (4). For a batch of level
$t\ge q$ its gain at $s\le q$ obeys
$$
                 K_s M_{s,t}^{-1/8}\le1 .                          \tag{5}
$$
This gives the internal nonscalar bound
of Volume (3). At level zero use Grids
§4 on each scalar increment, after the
cancellations in (2) there. The original
physical scalar on a multiple set is
bounded by the same calculation with
$\omega_t=1$ and its singleton by
Separation §2 at $s=0$. Thus the cost
in the final switch norm of the entire
internal numerical exponent is bounded
per group. No unaveraged provisional
terms need be carried in this calculation.

Below $q$ use Volume (4)–(5) without
change. The incidence traversal is (4)
here. The absolute exponential and
packing sums at the final weights cost
at most $\exp(C d^4)$ including the one
unmarked denominator, and extraction of
the full switch and label coefficient
gives
$$
              \left(C' M^{-h/8}\right)^{(d/\ell)^4}.               \tag{6}
$$
The side $\ell$ is fixed for this pattern.
Constants depend on the number of stages
per cell, and the smallest allowable $q$
can increase with that number. There is
no count of different stage orders on
all cells together. In particular (5) was used
once on each term of a telescoping sum,
not multiplied once for each earlier level.

## 5. Exact product read at the limits

For every fixed assignment of levels
the coefficients at each stage of Batches
(3) have bounded finite coordinates.
Pass to further subsequences on these
coordinates first in cutoff then in period.
Use one diagonal choice on all integer
assignments, finite basis lists and
orders of the fixed shapes, including
all restrictions, merged lists and their
reflections. This does not alter the fixed
limits of the original products. The added
scalar grids give ordinary diagonal integrals
just as in Numbers (6). For precision, at
a numerical block of an outer stage a
summation in its variables at this fixed
radius is a Riemann sum of a smooth test
with the remaining variables as parameters.
It converges with all required remaining
derivatives on compact supports. The same
is true after every fixed inner multiplication,
restriction and differentiation. Thus the
finite expansion at each stage passes to
the stated hierarchy by induction, with
Limits and Translations applied to its
innermost products.

The resulting insertion is a homogeneous
linear combination of actual completed
words on these tests and numbers. It
uses precisely their adjoint and signed
reflected transports. All terms are
supported within the corresponding cell,
and they preserve the group gaps. Apply
the chessboard inequality of Volume §5
at the cutoff limit to (6). Taking the
root gives (1) on tensor tests and its
$h$-group version. As there, several
specified cells use the product of their
respective rooted bounds. Use the Fourier
argument of Volume §6 for the fixed joint
test norms. All required derivative orders
are independent of the integer levels
because the bounds at the previous stages
of §§2–4 were in those fixed norms.
This proves the theorem.

For (2) note further that every term in
the final expansion with two distinct
surviving fields has separated support
in their arguments. Pick original labels
$i,j$ represented by these two fields.
Neither was consumed by a numerical block,
and they remained distinct in every
intermediate partition. Hence their event
was applied. Upon expanding any derivatives,
each summand still contains its factor or
a derivative of that factor, evaluated at
the two corresponding arguments. Both
vanish near their pair diagonal. Integration
in numerical positions does not affect
this assertion. All the innermost products
therefore reduce to separated single fields.
Pure numerical and one-field terms retain
their indicated meanings. If not all pairs
were assigned, use the original completed
words on any remaining diagonals.

Finally apply Sectors §§1–4. Its repetition
uses only a fixed number of copies per
time cell. The assignments used in each
reflected filling have the same finite
list of levels as the original pattern.
The $h$-difference estimate just proved
therefore yields the same bound (1) of
Sectors in operator norm with both energy
weights, as well as (4) there in every
indicated sector. For the extension to
arbitrary translates, events between
separated cells have factors identically
one. A coefficient involving a position
in another cell has zero diagonal test,
including when an earlier stage takes
more derivatives on the new factors.
Thus the same telescoping by spatial
cells and time components gives Sectors
(5). The joint test and retained measured
estimates follow from the single evaluation
of Sectors (6)–(7), since the extra operations
in Batches are exactly among those commuting
with that evaluation.

No result here requires a bound at fixed
$N$ with some $q_{ij}$ arbitrarily close
to $N$. In (1) all prescribed radii are
held fixed through the first two limits.
The uniformity in their ratios is for
their subsequent removal.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
