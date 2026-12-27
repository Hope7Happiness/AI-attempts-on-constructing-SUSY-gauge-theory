# Deleting one collision cutoff uniformly in all other radii

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **09ad1dfc25af16aac09c7ba55b032a1cfa9213dc**.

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
* [Unequal §§1–5, (1)–(6)](overlap_dimension_four_unequal_dec27.md)
  **92cfda36cfd3a8d442f6fa89b96aa5e70f46613b**.
* [Current contacts §5, (15)–(17)](overlap_current_contacts_dec26.md)
  **45912f1080e1fef6680f00a638a5fa509117777d**.

## 1. One prescribed cutoff can be deleted

Use the events and labels of Batches with the
physical insertions of Unequal. Fix the shapes
and a bound on the number of events per group.
Work with the same common choices through
the cutoff and the period limits for every
sublist and deletion. Let $F$ and $F'$ differ
by an arbitrary change of the batch at level
$t$, possibly a deletion leaving an empty
batch. All other batches and their ordering
are identical. A split tie is regarded as
successive batches at the same level.
Write $M_{s,t}=a_s/a_t$ with $a_s$ the mesh.

**Theorem.** For all sufficiently late event
levels, uniformly over the levels of the
other events, one has
$$
     |\omega_\infty((F'-F)(\Phi))|
              \le C M_{0,t}^{-1/8}\|\Phi\|_{C^r}.                   \tag{1}
$$
Here $\Phi$ is a compact smooth joint test
on the original positions. The constant and
finite order can depend on the compact box,
the finite lists and shapes. The same power
holds on the operators, sectors and retained
joint tests of Sectors. In particular the
rate in (1) can be read at the **changed**
radius even if a larger one is held fixed
in (2) of Unequal.

A bound by the largest radius in the entire
list would not imply (1). The proof uses a
comparison of the later, coarser operations
even when both of their individual local
coefficients grow with the coarser level.

## 2. Stability on one group

At a level $s\le t$ write
$\omega_s=M_{s,t}^{-1/8}$ for the weight
of the change of history. Use $\delta$ on
arrays and coefficients to mean the second
history minus the first. On every current
list $I$ we will prove the bound
$$
    |\delta G_s(I)|+|\delta U_s(I)|
       \le C_{\epsilon,I}
                       M_{0,s}^{w_I-4+\epsilon}\omega_s             \tag{2}
$$
on the common levels after the differing
batch, as well as the corresponding
bound on the extracted scalars of
intervening steps. Use the actual profile
and support norms and the original labels
of Batches. This includes all possible
merged lists needed for coarser operations.
At the differing batch itself and all
lower levels up to the next operation
this is Batches (4) applied to each
increment from the identical finer input.
An empty batch has zero increment.

Consider a new common batch at level
$q\le t$. In either history write $\Delta$
for the increment at this batch relative
to the input denoted by a minus sign in
Batches. Suppose (2) holds before it at
every $s\le q$. In addition to (3)–(4)
of Batches, we have
$$
 \begin{aligned}
 |\delta u_{q,I}^{w,\alpha}|
    &\le C_{\epsilon,I} M_{0,q}^{w_I-w-|\alpha|+\epsilon}\omega_q,\\
 |\delta n_{q,I,\alpha}|
    &\le C_{\epsilon,I} M_{0,q}^{w_I-|\alpha|+\epsilon}\omega_q,\\
 |\delta\Delta G_s(I)|+|\delta\Delta U_s(I)|
    &\le C_{\epsilon,I}
        M_{0,s}^{w_I-4+\epsilon} M_{s,q}^{-1/8}\omega_q
                                 \qquad (s\le q).
 \end{aligned}                                                       \tag{3}
$$
The last bound includes $\delta\Delta W_s$
for $s<q$. In particular
$M_{s,q}^{-1/8}\omega_q=\omega_s$,
which will give (2) again.

Induct over the active set size at this
common batch. Use zero coefficient on a
missing record and align the **input**
records. The operations on support and
flag sets depend on the records and the
chosen close events, not on the values
of their amplitudes. Use a common choice
of anchor shares, localizing partitions
and lifts. An old numerical exponent is
represented by the old terms and the signed
changes of Grids, using its linear decomposition
at $q$. This permits telescoping on the
localized scalars including their covers.
The coincidence of two values without
the estimate on such records would not
suffice here.

In the upper array before the one-block
choice on $I$, expand the difference of
the two sums of Batches §3. A difference
either hits a proper new field block,
or an old occurrence on a current output
list, or the old array being subtracted.
The first type supplies $\omega_q$ by
induction and the other two by (2).
At the endpoint scalar before (5) the same
argument applies after including the chosen
one-block correction. All multipliers are
identical on the two sides on the given
positions, including their differentiated
tests. There are at most $|I|$ marked
vertices. Unmarked vertices have no
difference. The exact restoration and the
absolute bounds of Packing §3 thus prove
$$
      |\delta A_q|\le C_{\epsilon,I}
                       M_{0,q}^{w_I-4+\epsilon}\omega_q.            \tag{4}
$$
This is the $A_q$ of Tuning relative to
the respective old arrays.

For $s<q$ consider the variation of the
nonlinear forcing of Batches §4. In each
product for the increment write at least
one $\Delta G_{s+1}$ and use the old
$G_{s+1}^-$ on the other positions,
or expand in all nonempty subsets of
increment positions. All sets are proper.
On subtracting the two histories, a
difference on an increment supplies
$M_{s+1,q}^{-1/8}\omega_q$ by (3) on
proper sets. A difference on the old array
supplies $\omega_{s+1}$ by (2), which
already equals this same factor. Extra
increment gains are at most one. Therefore
the proof of Tuning (7) gives exactly
$$
        |\delta B_s|\le C_{\epsilon,I}
         M_{0,s}^{w_I-4+\epsilon/4}M_{s,q}^{-1/8}\omega_q .          \tag{5}
$$
Here $B_s$ is the nonlinear forcing and
$M_{s+1,q}^{-1/8}=L_{s+1}^{1/8}M_{s,q}^{-1/8}$.
There is only one step ratio to pay even
on the terms involving both kinds of
differences. The scalar forcing is treated
the same way.

All single-field lifts, readings, projections,
linear maps and ordered inverses in Tuning
are unchanged. The singleton prescriptions
are independent of the batches. Apply
Tuning (4)–(8) by linearity to (4)–(5)
above, taking out the constant $\omega_q$.
This gives the first line of (3), the
nonscalar bound and the scalar extraction
bound. For the upper scalar include the
variation of the one-block coefficient
by the first line, with the same original
singleton. The numerical exponent (5)
of Batches is linear on aligned records.
Apply Grids (2)–(8) with $r=q$ after
factoring out $\omega_q$ to obtain the
remaining bounds of (3). This proves
(2) through every common later batch,
also if some of them have level $t$.

## 3. Carrying the same difference through coarser operations

Repeat the finite pattern of one cell as in
Unequal. Take $h$ groups per cell with a
change at the common level $t$. Other groups
may have any of the fixed histories, without
a change. In each variable group $c$ use the
commuting idempotent $z_c$ of Volume §2 for
the two histories. The other source variables
remain ordered and nilpotent. At $s\le t$
use the norm of Volume (2), now with
$$
 K_s=M_{\max(s,l_0),t}^{1/8},
 \qquad K_s\omega_s\le1,\qquad
 K_s/K_{s+1}\le L_{s+1}^{1/8}\quad(s<t).                           \tag{6}
$$
Here $l_0$ is the fixed early threshold in
Volume §3, below all batches. Include the
radii $r_s$ of Volume §2 during propagation.
Use the same upper bounds $p,g$ per cell
as there, enlarging the fixed list of types
to include every intermediate field list.

We prove (3) of Unequal in the norm (6)
at the differing batch output and then on
both sides of every coarser operation.
The mixed estimate allows the same fixed
extra weight $A^m M_{0,s}^{B m}$ on a set
incident on $m\ge2$ groups. We first read
it without the radii $r_s$. At $s=t$ this
is interpolation at $K_t=1$ on the mixed
input for the respective histories after
the differing batch. For one set it costs
at most $3^m$ times the largest of its
costs. The finite extra choices per incident
group are allowed in Unequal §§2–3. This
includes the entire mixed scalar at $t$,
and applies on each of the needed output
lists. On the single-group inputs at every
$s\le t$ the two coefficients of $1,z_c$
are the first history and the difference,
using (2) for the latter. Thus (6) gives
the bound of Batches without the gain in
the weighted norm. This includes the
localized scalar **after** its cancellations
and uses the same test orders on both sides.

For a segment of ordinary integration
between batches, start with these mixed
and single-group bounds. With the weights
$r_s$ the single-group sum is estimated by
Volume (3). For a mixed output on $m$
groups the change of weights across a
step is at most
$$
                  L_{s+1}^{(p\kappa_*+1/8)m}.
$$
In this calculation a present input
position can already contain several
original labels. Use a radius for each
present argument of the fixed list on
the segment, of which there are at most
$p$ per group. Each switching variable
occurs at most once in a reduced monomial.
The product at the input weights costs at
most the product of the norms, by the union
rule of Volume (2), also for repeated use
of the same switch. Hence Volume (4)
applies exactly. The original subsets
incident on a record still witness the
traversal of Unequal (4). For an aligned
difference retain the common support or
each nonzero supporting record, as in §2.
Use the induction in Unequal §2, now
with the displayed additional exponent
$1/8$ as in Volume. The estimate with the
fixed extra weight follows by the same
restoration of $r_s$ using the spare
traversal exponential. The radii serve
only for this integration. They have been
removed at each readout on a prescribed
list before changing the list.

This proves the mixed bound for nonscalar
outputs and newly generated mixed numbers
at their current level $l$. In projecting
an earlier mixed number from $l$ to $s\le l$
there is a cost at most
$$
                 M_{s,l}^4 M_{s,l}^{m/8}.                           \tag{7}
$$
The first factor counts roots and the
second is $(K_s/K_l)^m$. At $l$ use the
bound with $B+1/8$ in place of $B$.
Indeed $M_{s,l}\le M_{0,l}$ and
$M_{0,s}\le M_{0,l}$. The root sum with
the reduced exponential of Unequal §2
then proves the desired mixed bound at
$s$ for the entire mixed numerical
exponent. Only mixed sets use (7).

At a new common batch at $q\le t$ it is
essential to avoid interpolating the mixed
terms afresh. That would cost powers of
$K_q$ without any control by the traversal
at $q$ if $t$ were much larger. Instead,
fix a partition in Batches §1 and a choice
of fields for its blocks, recording the
unions of the labels. Pad the lists by
zero terms as needed. For every choice
of the switches the multipliers of this
batch on these positions are identical.
The coefficient of a variable field block
is the polynomial
$$
             u_{q,I}^{w,\alpha}
                           +z_c\,\delta u_{q,I}^{w,\alpha}.         \tag{8}
$$
Its weighted norm is bounded by twice a
constant in the first line of Batches (3)
by (3) here and (6). The same argument
applies to the added numerical coefficient.
A constant block uses its ordinary cost.
A block spanning different groups is zero
on the supports. In particular a new
numerical block is internal to a group.

Apply all the selected events and the
restoration of Packing on the common
records, multiplying (8) into the old
arrays on the output lists. This is an
identity in the switch algebra. Evaluation
at every Boolean choice gives precisely
Batches on that choice, and evaluation on
the Boolean cube is injective by Volume
§2. Every support split or flag test acts
on records independently of the values
of these coefficients. The Fourier mode
expansion of a common multiplier and the
averaging of patterns in Unequal §3 act
on the weighted norms by the triangle
inequality. In particular one pays a
finite sum over patterns on the incident
groups alone. Products, including a new
coefficient and an old entry using the
same group, use the union rule. Thus the
temporary marked cost, the tree estimate
and the final restoration of the
temporary factors in Unequal §3 hold
in (6). All constants there are uniform
in $t$ since (8) and the old entries
already include the switch weights.
A difference in the internal numerical
exponent used as input at a subsequent
operation is estimated by (2), not by
the size of (8) for its numerical blocks
separately. This completes the induction
including ties.

## 4. Extraction at physical scales

At the last level $q$ of the pattern,
including any empty batches, use the
mixed bound just proved at $K_q$.
To take the mixed scalar there directly
at $K_0$ costs at most $M_{0,q}^{m/8}$,
covered by its fixed extra weight.
Use Volume (3)–(5) below $q$, with
(2) and (6) for the single-group terms.
The cost of passing a newly extracted
mixed scalar from the input of a step
at $s$ directly to the final weights
is at most $M_{l_0,s+1}^{(p\kappa_*+1/8)m}$
for $s\ge l_0$, independently of $t$.
Use the fixed early steps of Volume §3
below $l_0$. For the full internal
scalar difference at level zero use
(2) and Grids §4 after summing the
roots, with $K_0\omega_0\le1$.
The scalar from a singleton is unchanged.

Extracting all the original labels and
the full switch set from the estimate
of Volume §4 gives at most
$$
 \exp(Cd^4) r_{l_0}^{-pg(d/\ell)^4}
                        K_0^{-h(d/\ell)^4}
             \le \left(C'M_{0,t}^{-h/8}\right)^{(d/\ell)^4}.        \tag{9}
$$
Here $d$ is the period, $\ell$ the fixed
side of the cell. The full coefficient is
exactly the insertion of the differences
since the choices of local terms in one
group do not depend on other groups. This
argument is before the cutoff limit and
uses one common vacuum denominator.

Use the choices of Unequal §5 simultaneously
on the two histories and all their
restrictions. The local coefficients of
any fixed earlier history are the same
in every extension of that history.
Choose their subsequences once per input,
including all alternate orders of ties,
deletions and merged lists. There are
only countably many choices to be made
for fixed shapes and a fixed basis.
The limiting reflected words are the
actual reflected transports, by choosing
the conjugate data on the copies. Apply
the rooted bound of Volume §5 at the
cutoff limit to (9), then Unequal §5 for
the fixed joint tests. This gives the
bound $C M_{0,t}^{-h/8}$ on $h$ group
differences and proves (1) for $h=1$.
For the operator argument the pattern
inside one cell repeats the same changed
level $t$ on every copy. Thus Sectors
(1)–(4) apply with exactly this power.
For Sectors (5) telescope between the
two histories after localization in
space and time. On every separate group
the change is still at $t$ or is empty.
Sectors (6)–(7) use one joint evaluation
as in Unequal §5. This proves the remaining
assertions of the theorem.

## 5. Partial limits, ties and nested products

Keep the shapes and the tie prescription
on the remaining events fixed. On deleting
a set of events, take for the remaining
prescription precisely the ordered sublists
of batches, dropping empty ones. This
includes recomputing the coarser coefficients
on the resulting inputs. For each deleted
event $E$ let $q_E$ be its level. Write
$F_{\rm rem}$ for the remaining prescription.
By deleting one event at a time and using
(1) each time,
$$
 \left|\omega_\infty((F-F_{\rm rem})(\Phi))\right|
   \le C\|\Phi\|_{C^r}
       \sum_{\substack{E\\\mathrm{deleted\ events}}}
                                      M_{0,q_E}^{-1/8}.            \tag{10}
$$
There are only finitely many orders and
ties for the fixed lists, so the same
constant works independently of changes
of order relative to the removed events.
An identical assertion holds with the
norms of Sectors. For any tie at one
level the two arrangements can also be
compared by deleting the tied events on
both sides. The coarser coefficients need
not coincide prior to deletion.

Send any subset of levels to infinity.
The limit is the remaining prescription
if the remaining data are fixed. When
they vary the error relative to that
prescription still satisfies (10).
Therefore repeated removal gives the same
result as simultaneous removal, in every
order, with exactly the original physical
product left at the end. This is for the
fixed diagonal choice in §4. A different
choice may change an intermediate value
at a fixed radius. There is no appeal to
uniqueness of the four-space subsequence.

For comparison with Current contacts (15)–(17)
take just one event on the full original
list $I$. On the support of
$(1-\eta_I)\Phi$, with the arguments of
$\eta_I$ given in Batches (1), the positions
are not all equal. Cover this compact support
by finitely many open sets on each of which
two nonempty complementary sublists have
positive separation. This is possible by
grouping the equal positions at each point
and using a smaller neighborhood there.
By Limits §4 and Translations §4 the uncut
product on each piece is the juxtaposition
of the two smaller products on that test,
with its source sign. Thus summing a smooth
partition of unity gives the same result
for every such partition. By Batches §5
the only additions for this single event
are one-block field jets and numerical
jets on the total diagonal. Their sum
with the partition expression recovers
the original word with (1). This argument
uses the smaller **completed** words first.
The constants for this partition need not
remain bounded when its radius is removed.
The simultaneous bound (10) used the
whole history instead.

For all original pairs one has the
separated expression of Unequal (2)
and its specified local terms, including
one multiplier per original crossing pair.
A pair can be removed at a finer scale
than every other pair with its own rate
in (10). At no point does one multiply
a completed singular product by a
discontinuous indicator of a diagonal.
These conclusions refer to the constructed
subtractions. They give no estimate for
an unmodified bare contact on the finest
microscopic grid.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
