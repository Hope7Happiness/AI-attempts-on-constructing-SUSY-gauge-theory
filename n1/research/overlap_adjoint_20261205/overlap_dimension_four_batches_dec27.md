# Local counterterms for arbitrary ordered batches of smooth collision cutoffs

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **5b2599c8a5695203935bbd0f5c95034e75ccaae1**.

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

## 1. Operations on the joint test

Fix finitely many labelled physical positions
as in Products. An event consists of a set
$E$ of at least two of these positions, a
schedule level $q$ and a smooth real function
$\eta_E$ of the differences from one position
in $E$. Require compact support in these
relative variables and value one in a
neighborhood of zero. In particular one
can prescribe a different level on each
unordered pair. In original variables the
multiplier for that event, with reference
$i_0\in E$, is
$$
      1-\eta_E\!\left(
             \left((y_i-y_{i_0})/a_q\right)_{i\in E\setminus\{i_0\}}
                        \right).                                   \tag{1}
$$
Use the short periodic copies, and transport
all data with permutations and reflections.
The representatives, limits, spin signs and
physical units are those of Volume. The
functions may range over a fixed finite
list, or one can fix all of them. Constants
may depend on the number of positions,
dimensions and shapes, **not** on ratios
between the chosen radii.

Arrange the events in batches, first the
finest radius and last the coarsest. Each
batch uses just one level, nonincreasing
from batch to batch. Ties may be combined
or ordered. We retain the original labels
on a surviving position as a set, initially
a singleton. Distinct surviving positions
have disjoint sets. When several positions
are collapsed to a field, their sets are
replaced by the union. On a sublist keep
only events all of whose labels are still
present, and omit an event contained in
one position. Evaluate (1) at the current
positions of its labels, identifying repeats.
On its remaining distinct positions the
close factor $\eta_E$ still requires them
all to be within $C_E a_q$. A derivative of
that factor has the same property.

Start with the physical hierarchy of Products
and Translations at fixed period $d$ and depth
$N$. Work simultaneously on lists of the
independent columns, including the possible
single replacements of the same parity of
dimension $w\le w_I$ for a block $I$ of
current inputs. Here
$w_I=4+\sum_{\substack{i\in I\\\mathrm{current\ positions}}}
(\Delta_i-4)$ with their present dimensions.
The weighted bound is transitive. If $\pi$
is a partition of $I$ and the outputs have
dimensions $w_B'$ and use $k_B$ derivatives
with $w_B'+k_B\le w_B$, then
$$
      4+\sum_{\substack{B\in\pi\\\mathrm{blocks}}}(w_B'-4)
          +\sum_{\substack{B\in\pi\\\mathrm{blocks}}} k_B
             \le 4+\sum_{\substack{i\in I\\\mathrm{positions}}}
                                       (\Delta_i-4)=w_I .           \tag{2}
$$
Thus only finitely many types are required,
including all sublists and the finitely many
ways of uniting label sets. Use basis vectors
and extend multilinearly. The extra independent
columns use Field equations after (15b). Scalar
terms are handled separately.

Let $F^-$ denote the family already built
using the strictly preceding batches. The
symbols $F^-,\widehat F,F^+$ here denote
families of actual insertions in the same
microscopic integral, prior to integrating
their exterior words. At the present batch
of level $q$ make this prescription.

1. Partition the present inputs into field
   blocks. A singleton stays the same field.
   On a multiple block $B$ use one of the
   fields and original profile derivatives
   of Packing (5) with coefficients
   $u_{q,B}^{w,\alpha}$ to be chosen. Act on
   the input test by those derivatives, then
   identify the positions in each block.
   Use the ordered variables of the block
   and the original source signs.
2. On the resulting test multiply the factors
   (1) of this batch on the surviving positions.
   Apply $F^-$ on this list of output fields
   and their label sets to this test. Sum over
   the partitions and outputs to obtain
   $\widehat F$. In particular $F^-$ may
   differentiate these new multipliers.
3. Multiply in the source algebra by a local
   numerical exponential, to give $F^+$.
   Its exponent is zero on singletons.
   A numerical block consumes all its positions,
   so steps 1–2 on the remaining inputs use
   precisely their restricted list.

There is no numerical factor per connected
component of the vacuum or change in the
unmarked measure. A block coefficient is
computed on its own list. When a batch has
no event on that list its added coefficients
will all be zero. In particular restriction
of this rule to a sublist will be the same
as applying just the batches retained on it.
The order of operations on tests is essential.
A scalar position produced **inside** $F^-$
can still be acted on by the present multiplier
in step 2. Moving that scalar outside first
would change the prescription.

## 2. Statement at the coarse levels

Take the levels sufficiently large for all
the finite types, and $M_{0,N}$ at least
the square of $M_{0,q}$ for every batch.
At each $s$ below or at the last batch level
use nonscalar arrays $G_s$, extracted
scalars $W_s$ from a step below that batch
and total scalars $U_s$ including the
homogeneous numerical terms of all stages.
These refer to the same exponent and
disjoint packing as in Packing. No higher
level representation is required for this
notation after a batch. In this proof a
difference $\Delta$ means the value in
$F^+$ minus the one in $F^-$, on the same
current labels. Write $M=M_{0,q}$.

**Proposition.** For one group the following
bounds hold at each root, for every sufficiently
small $\epsilon>0$, on the norms of Tuning
and Grids. The coordinate choices satisfy
$$
 \begin{aligned}
 |u_{q,I}^{w,\alpha}|&\le C_{\epsilon,I}
               M^{w_I-w-|\alpha|+\epsilon}
                           &&(w+|\alpha|\le w_I),\\
 |n_{q,I,\alpha}|&\le C_{\epsilon,I}
               M^{w_I-|\alpha|+\epsilon}
                           &&(|\alpha|\le w_I).                    \tag{3}
 \end{aligned}
$$
The second line denotes the added numerical
coefficients in the microscopic volume units
of Numbers (6), absent in odd parity. For
$0\le s\le q$ one has
$$
 |\Delta G_s(I)|+|\Delta U_s(I)|+|\Delta W_s(I)|
        \le C_{\epsilon,I}
             M_{0,s}^{w_I-4+\epsilon} M_{s,q}^{-1/8}.               \tag{4}
$$
Omit $\Delta W_q$ here. The constants are
uniform in period and eligible depth. One can
use any fixed cover reserve at the late
outputs as in Groups and Grids. Use here
the choice of Step §1 before the ratios,
with increasing finite reserves as the
index grows. Require the coarsest event
late enough to have all the finitely many
reserves of this calculation. At fixed early
observing levels only the original reserves
are used. No ratio or earlier norm is
changed for a new event. For the scalar the
difference uses the same additive representation
of the old terms plus the change in Grids.
These statements allow a fixed finite number
of steps at the same radius. There is no
estimate uniform in that number.

We prove (3)–(4) by induction over batches.
For a list at or below the preceding batch,
$G_s^-,U_s^-$ obey the bound without
$M_{s,q}^{-1/8}$ by summing the finitely
many previous increments. At the first
batch this follows from Products (6),
Separation (3) and Grids §4. Use the
estimate on the **actual output lists**
of step 1 as well, with their current
weights. At a singleton every earlier
operation has been the identity. Below
the last processed level the unmarked
step and the nonlinear operations in
Products (5) are unchanged.

## 3. The regrouping for one batch

At $q$ use the actual insertion represented
by the old arrays. Each occurrence has
a nonempty set of argument positions unless
it is unmarked. In a product, assign the new
blocks to the occurrences that carry their
output fields, including scalar occurrences
with positions. This is well defined
before evaluating on the joint test.
Induction on the earlier batches ensures
that the old records on these fields use
only their own label sets. Conversely,
choosing disjoint blocks within each
occurrence and then making the product
in ordered variables gives a unique
partition of the positions used, including
the original signs. Intersecting regular
supports are still allowed. One does not
use a tensor product of independent
conditional integrals.

For any batch multiplier (1) internal to an
occurrence use it there. Expand every other
factor by choosing either one or $-\eta_E$.
A selected close factor joins **all** the
occurrences that it meets. Take connected
components of these joins including isolated
occurrences. The test on each component is
the product of all the indicated factors
on its incident arguments. A component
of numbers is scalar. A component with
regular terms and no packing uses the exact
split $\chi_R=\chi_X+(\chi_R-\chi_X)$
of Packing (3), with all argument parents.
Keep the second branch, and components with
packing entries, for joining on intersecting
enlarged supports with one another and the
actual unmarked packing. Use the original
disjointness test, all negative tests and
union of the actual assigned sets, precisely
as in Packing §2. The connected decomposition
has a unique inverse after the original
records and selected events are retained.
The number of orders of disjoint source
blocks cancels the unordered divisor. There
is no extra ordering of the vertices within
one event. A branch with no replacements
or selected factors can keep the original
records verbatim, expanding internal factors
also when comparing to the old entries.

For a nonzero selected event the responsible
positions on the incident supports are
within $C a_q$ of each other. Test this on
the actual records before using larger test
hulls. A spanning tree of ordinary joins
can be chosen inside the union of the
complete graphs on the incident vertices
of those events. Each joining edge therefore
has the bound in Packing §3. Derivatives on
the new factors cost fixed powers of $1+b_q$
at length $\rho_q$. There are only finitely
many subsets of the batch in this group.
All support, link direction and slot costs
and the unmarked sum are now exactly the
bounds of Packing §§2–3. The short regular
scalar is zero at identity when there is
a regular occurrence, by the same product
argument. Numerical vertices have no gauge
derivatives or flags. No high-scale sum of
raw unrenormalized numbers is being estimated
at this step. Grids (3) is used directly
on each old scalar entry.

## 4. Determining the local coefficients

At the fixed batch proceed in order of
increasing subset size. At a singleton use
the unchanged word. For an active multiple
set $I$ suppose the proper field blocks satisfy
(3), and omit the single new field block
on all of $I$. The nonscalar difference at
$q$ is $A_q$ in Tuning (3), now relative to
$F^-$. Its bound, and the bound for the
corresponding scalar difference, are
$C_{\epsilon,I} M^{w_I-4+\epsilon}$.
To check the powers, for a block $B$ in
one occurrence use $k_B=|\alpha_B|$
derivatives in step 1. Its old output power
in the product is $M^{w_B'-4}$ by additivity
of the exponent $w_I-4$ over positions.
The new coefficient and the derivatives
contribute respectively $M^{w_B-w_B'-k_B}$
and at most $C M^{k_B}$. Their product is
$M^{w_B-4}$ apart from the allowed losses.
Add over the disjoint occurrences and use
Packing (4). This applies also to the
multiple-position scalar terms of $F^-$,
with their own profile norms. It uses
(2) to keep the same fixed weight spaces.

A single new field block on $I$ sees just
the original singleton in $F^-$, with no
factors or subtractions from any earlier
batch on multiple positions. Its nonscalar
map is exactly the lift of Tuning (2).
Therefore apply Tuning (4)–(6) with
$$
          B_s=
      [\mathcal N_s(G_{s+1}^+)
                 -\mathcal N_s(G_{s+1}^-)]_I\qquad(s<q)
$$
in its recursion. Only the proper subsets
are needed here. With its $Q_s,z_s,v_s$
and $v_{r_I}=0$, the chosen field vector
at $q$ in lift units is $v_q-z_q$.
The same-set difference after its inclusion
is $Q_s+\mathcal D_s v_s$ down to $r_I$.
The old arrays need not have zero readings
there. It is the **difference** that is
fitted. All spatial translations by the
current grid preserve the previous finer
frames, including their scalar decompositions
of Grids §3 and the difference coordinates
in (1). Hence all readings and coefficients
are constant in the translated root frames.

For precision about uniformity, the proper
differences have (4), and their other factors
are estimated by the induction bound in §2.
The forcing bound from Tuning (7) is therefore
$$
        |B_s|\le C_{\epsilon,I}
                  M_{0,s}^{w_I-4+\epsilon/4} M_{s,q}^{-1/8}.
$$
No previous scale enters the coefficient here.
In units with loss $\epsilon/2$ and the same
gain the projected step costs at most
$C_j L^{-7/8+\epsilon/2}\le1/4$ for
$\epsilon<1/20$, $L=L_{s+1}$, $j=J_{s+1}$,
on the eligible levels of Products.
The upward sum is bounded by Tuning (8).
This proves the first bound of (3), and
(4) for the fields and lower extracted
scalars, including the fixed lower levels
without projection. The singleton contribution
of the chosen block to the scalar at $q$
also fits $C_{\epsilon,I}M^{w_I-4+\epsilon}$
by the block calculation above. On a list
with no active event, all proper changes are
zero, $A_q=0$, and the same recursion gives
the zero field coefficient.

Write $\widehat U_q$ for the scalar of
$\widehat F$ at $q$ before step 3. For the
added exponent on this set use exactly
$$
    -P_N\left((\widehat U_q-U_q^-)^{\rm loc}
            +\sum_{\substack{0\le t<q\\\mathrm{steps}}}
                          (\Delta W_t)^{\rm loc}\right).            \tag{5}
$$
The two kinds of terms have the bound (1)
of Grids with $r=q$, $\omega_t=M_{t,q}^{-1/8}$.
At $q$ use the chosen difference records,
including any new components from §3. At
lower levels pair identical records before
the Taylor operation, with zero on a missing
entry. The level-$s$ increment in the whole
scalar exponent is precisely Grids (2).
This proves the rest of (3)–(4). At a list
with no active event the scalar difference
and every summand of (5) vanish.

In particular (5) does not replace an older
Taylor term by its Taylor expansion on a
new grid. Homogeneity of the coefficients
of (5) after the average is Grids (6).
The resulting insertions are again covariant
under microscopic translations by the change
of variables of Translations (3). All the
terms in their external scalar exponent are
now on the microscopic grid. These facts
supply the induction hypotheses for step 2
of the next batch. The preceding argument
also proves restriction to sublists. Inserting
a batch with no event on a given sublist is
the identity operation on that whole sublist,
including its numbers, not merely a change
tending to zero.

All these estimates use a finite number of
orders of profile derivatives. Starting at
the desired output norm choose the necessary
orders and spare exponents back through the
finite types, subsets and batches in dependency
order. Each earlier occurrence requires
only a fixed increase for (2), Taylor expansion,
the products of smooth factors and Grids §3.
The projection estimate for higher test orders
is that in Tuning §4. Increasing the orders
in an estimate changes neither the readings
used to choose (3) nor the fitted schedule.

## 5. Special cases

If the only batch consists of all unordered
pairs at one radius with the common shape of
Separation (1) and no other events, the
leading term has the multiplier
of Separation (1). Every nonsingleton starting
term inside $F^-$ on the surviving positions
vanishes against it. The same statement holds
after any chosen new field blocks. In this
prescription two surviving blocks $B,C$
carry the same pair factor **$|B||C|$ times**,
once for each original crossing pair.
For example replacing positions one and
two in a triple leaves the square of the
factor to the third. This variant differs
from the single factor per surviving pair
in Separation. It also uses the added
increment (5). For the single-factor
prescription use Volume itself.

If the only batch consists of one event on
the full list $I$, proper sets have no change.
The new expression is exactly the old
product on the test multiplied by (1), plus
one new field on diagonal jets and the
numerical jets of (5), subject to (3).
For two or more low positions the only
eligible field is the bilinear on an odd
pair. The numerical coefficient includes
orders through $4-j/2-b$ for $j$ odd
positions and $b$ bilinears in even parity
when nonnegative.

At this point (4) controls a single group,
including its intermediate roots. It does
not by itself prove the corresponding
estimate for a filled torus with arbitrarily
many groups.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
