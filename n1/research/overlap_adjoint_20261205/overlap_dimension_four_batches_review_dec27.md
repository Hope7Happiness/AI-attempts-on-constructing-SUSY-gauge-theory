# Scientific review of ordered batches of collision cutoffs

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed the
stencils, finite Ward identity, comparison, individual
stress terms, packing, numbers, volume and calibration
on this branch.

**ACCEPT [Batches §§1–5, (1)–(5)](overlap_dimension_four_batches_dec27.md)**
at **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
I checked the initial **28952f3c3cb667b06ca88f855b6cb25d9c6bb02a**,
the explicit reserve choice in
**963f832fd351ed4a7d574cd418806dd12dfc4e55**
and the restriction of the example in §5 in
**ede92f896e858ee798287e0ce4e6a16f0cb01e0f**.
I raised the remaining multiplicity error in that
example. The accepted version retains each original
crossing pair. All fifteen direct inputs and four
checks below match **5b2599c8a5695203935bbd0f5c95034e75ccaae1**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7 on
pp. 954–955 for joint insertion and support.
Assume the stated estimates and adjoint inputs
on the massless SU(2) adjoint Majorana overlap,
periodic links, four antiperiodic spin axes,
trivial imposed center, zero angle, all saturated
terms and one vacuum denominator.

## 1. Event incidence under substitution

For an event $E$ keep the original labels of
every surviving position. Its incident positions
are the blocks meeting $E$, provided every label
in $E$ is present. A further collapse takes the
image of this incident set under the new partition.
This equals computing incidence directly on the
unions. Once all labels of the event are inside
a single position they remain together. A missing
label stays absent on every smaller list.
This proves compatibility with restriction,
including the removal of numerical blocks.

For the only batch of all original pairs with
one common even shape, a surviving pair of
blocks $B,C$ therefore contributes
$$
 \prod_{\substack{i\in B,\ j\in C\\\mathrm{crossing\ pairs}}}
       (1-\eta((y_B-y_C)/a_q))
    =(1-\eta((y_B-y_C)/a_q))^{|B||C|}.
$$
A merged pair and a singleton give $1/4$ where
$\eta=1/2$. The single-factor rule of
[Separation §1](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**
gives $1/2$ there. Both multipliers vanish
with every derivative near that diagonal.
The leading term agrees for this specified
batch. Extra events at the same level may
add other multipliers.

As in [Products §§2, 4](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
each disjoint field block uses its original
variables in order. Crossing two blocks has
the parity of moving all their original odd
variables past one another. This also agrees
with [Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
on reversed lists. Differentiation for a new
block precedes its identification and the new
multipliers. The old functional can then
differentiate the resulting joint test.
Thus old numerical entries carrying positions
remain incident until this operation has acted.

## 2. Regrouping at one level

A selected close factor on several occurrences
requires all its incident reads within $C a_q$.
Choose a spanning tree within the union of the
corresponding complete graphs. Each edge costs
a bounded number of cover balls on the actual
parent sites. Counting possible adjacent roots
instead uses the larger diameter bound of
[Columns §§1, 3](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**.
At $\rho_q=b_q^2a_q$ each profile derivative
on a multiplier costs at most $C b_q^2$.
No previous ratio enters this estimate.

[Packing §§2–3](overlap_dimension_four_packing_dec27.md)
**b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**
applies after forming the components of the
selected events. A failed enlarged good test
must meet its supplying flag entry. Joining
the enlarged supports retains all original
assignments, negative tests and disjointness
of the internal packing list. The original
records and selected events recover the
components uniquely. Unmarked packing entries
remain available on every sublist. On the
unchanged branch use the original records.
[Fixed marks §3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**
and [Connected (1)–(3)](overlap_division_connected_dec24.md)
**410a60374454c009fc491f795d845805283f7f17**
give the joint test and rooted bounds including
the unordered divisors. A selected event has
no additional ordering factor.

The extra independent columns are available
by [Field equations after (15b)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**.
For each new block the product of the old
output scale, its coefficient scale and the
profile cost is
$$
 M^{w'_B-4}\,M^{w_B-w'_B-k_B}\,M^{k_B}=M^{w_B-4}.
$$
Summing $w'_B+k_B\le w_B$ over the partition
gives (2). The finite collection of sublists
and output types permits distributing the
positive losses. [Step §§1–2](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
is used with increasing finite reserves
specified before the ratios, at sufficiently
late batch levels. Only the original reserves
are needed on fixed early observing levels.

## 3. Fitting the difference

On the full one-block insertion every event
is absent or internal to the sole position.
All earlier batches act as the identity on
that singleton. Consequently its nonscalar
freedom is exactly [Tuning (2)](overlap_dimension_four_tuning_dec27.md)
**1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
The forcing at any lower step uses only proper
subsets because the nonlinear operation begins
at degree two in marked occurrences. With the
projections and lift of Tuning (4)–(6),
$$
 \begin{aligned}
 A_q+\mathcal D_q(v_q-z_q)&=Q_q+\mathcal D_q v_q,\\
 \mathcal T_s\mathcal D_{s+1}v_{s+1}
                        &=\mathcal D_s(v_s-z_s),\\
 A_s+\mathcal D_s(v_s-z_s)&=Q_s+\mathcal D_s v_s .
 \end{aligned}
$$
The reading of the difference vanishes at
$r_I$ since $v_{r_I}=0$. This does not
require zero readings of the old product.
In the proper-subset difference one changed
factor supplies $M_{s+1,q}^{-1/8}$. The
one-step price $L^{1/8}$ is included in
the bound of Tuning (7). With
$0<\epsilon<1/20$ the projected linear
multiplier is at most
$C_j L^{-7/8+\epsilon/2}\le1/4$.
The upward sum has ratio at most
$3^{-(\epsilon/4+1/8)}$. A preceding level
at or above $q$ contributes its already
bounded arrays at $q$, including for equality.
No bound on a ratio of distinct event radii
has been used.

## 4. Numerical increments

For an even multiple set [Grids (1)–(8)](overlap_dimension_four_grids_dec27.md)
**cd6add3563fd637761cadf3a77022d4973799f95**
starts the unmodified product with zero
extraction at depth $N$. On the current
increment the top entry is instead
$\widehat U_q-U_q^-$. At a lower step take
$\Delta W_t$ with the aligned Taylor rule of
[Numbers §§1–2](overlap_dimension_four_numbers_dec27.md)
**8e8a8195463204d1f36d2e93d6d8deba526de73f**.
At every $s\le q$ the result is
$$
 \begin{aligned}
 \Delta U_s={}&\widehat U_q-U_q^-
       +\sum_{\substack{s\le t<q\\\mathrm{steps}}}\Delta W_t\\
 &-P_N\left((\widehat U_q-U_q^-)^{\rm loc}
      +\sum_{\substack{0\le t<q\\\mathrm{steps}}}
                           (\Delta W_t)^{\rm loc}\right).
 \end{aligned}
$$
The second line includes the pending terms
below $s$. [Translations (5)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
acts on the entire local grid sum before
localization. Thus Grids (3) gives (4)
with gain $M_{s,q}^{-1/8}$ and no new
Taylor fit of the previous subtraction.
For a sublist with no active event every
proper change is zero. Taking the unchanged
records makes both the top difference and
every lower extraction difference zero.
In particular (5) is exactly zero there.

The result is for one group and a fixed
finite batch schedule. The independent
group-count estimates of [Groups (1)](overlap_dimension_four_groups_dec27.md)
**e274a34ca30089e3c2e336a0411326d7452bdaed**
and the single-factor conclusion of
[Volume (9)](overlap_dimension_four_volume_dec27.md)
**3c92ee439af322716b14d5bf81bbfe63c4451c87**
are not inferred for arbitrary batches here.

I reran the [Schedule checks](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**,
[Joint stress checks](check_overlap_joint_stress_dec27.py)
**9dba10684db9691d54f246d9142298a90094bb25**,
[Collision checks](check_overlap_division_collision_dec25.py)
**5fd158d5ac8d393e2b87aef7d5ee1b657f2bf699**
and [Order checks](check_overlap_order_dec26.py)
**d77a3f1340be6ef05d76de9fd04e2672ea5ad782**.
All passed. Independent exact controls covered
12,932 restrictions, 10,019 event incidences,
12,524 source parities, 9,996 edge selections,
5,856 block-pair multiplicities, 1,190 projection
steps and 66 scalar increments including tied
and unequal levels.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
