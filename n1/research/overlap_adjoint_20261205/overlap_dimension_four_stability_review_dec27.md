# Scientific review of deleting one collision cutoff

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. The author is OpenAI Codex GPT-6 /root.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. My prior reviews on this
branch include Packing, Numbers, Volume and Batches.

**ACCEPT [Stability §§1–5, (1)–(10)](overlap_dimension_four_stability_dec27.md)**
at **53ca13eca07363abcf7cf8c168a544aa1d5a3b15**.
I matched the twenty-two inputs and four controls below
to **09ad1dfc25af16aac09c7ba55b032a1cfa9213dc**.

I checked the joint insertion and support input of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7,
pp. 954–955. I assume the cited November estimates
and adjoint results with massless SU(2) adjoint
Majorana overlap, periodic fundamental links, four
antiperiodic spin axes, zero angle, trivial imposed
center, all saturated terms and one vacuum denominator.

## 1. Comparing increments on a common batch

Use the second history minus the first for $\delta$
and the increment at a batch for $\Delta$. At the
changed level $t$, subtract two instances of Batches
(4) from the same input. An empty batch contributes
zero. At the next common level $q\le t$, the old
difference has weight $\omega_q=M_{q,t}^{-1/8}$
with $M_{q,t}=a_q/a_t$ the mesh ratio.

For a fixed partition on the original labels, align
the actual supports and pad absent terms by zero.
The flags, parent assignments and multipliers now
depend only on those records. Merged positions keep
the union of their labels. Missing labels stay absent
on sublists, and internal events stay internal under
further unions. The rule retains every original
crossing pair. The test derivatives of old entries
can act on the new multipliers, identically in the
two evaluations. Old scalar occurrences still carry
their argument regions. Thus Packing applies before
summing either difference. In the upper forcing a
changed factor is an old entry on the merged list,
a proper new field coefficient or the subtracted
old array. Each supplies $\omega_q$.

Below $q$, expand the nonlinear increment over
nonempty selections of increment positions. Every
factor has proper label set. A change on an old
factor supplies $\omega_{s+1}$. A change on an
increment supplies exactly the same gain,
$$
 M_{s+1,q}^{-1/8}\omega_q
     =\omega_{s+1}=L_{s+1}^{1/8}\omega_s.
$$
All other increment gains are at most one. This
checks the single step cost in (5). The singleton
lifts, projections and inverses agree. After removing
$\omega_q$, the Tuning recurrence for the change
has the same upper correction $v_q-z_q$, downward
multiplier bounded by $C_j L^{-7/8+\epsilon/2}\le1/4$
on the late levels and upward geometric bound (8).
The reading fixed at the lower endpoint is that
of the increment. This gives (3) on the fields
even for $q=t$.

## 2. Localized scalar difference

In Grids (2) use the top map
$W_q=\widehat U_q-U_q^-$ and the increment of
the extracted map at each lower step for $W_l$.
Use the same anchors, partitions and lifts in both
histories. With the microscopic translation average
$P_N$ applied to the whole local sum, linearity gives
$$
 \begin{aligned}
 \delta\Delta U_s={}&
 \sum_{\substack{s\le l\le q\\\mathrm{levels}}}
               (\delta W_l-\delta W_l^{\rm loc})\\
 &+\sum_{\substack{s\le l\le q\\\mathrm{levels}}}
                   (1-P_N)\delta W_l^{\rm loc}
 -\sum_{\substack{0\le l<s\\\mathrm{levels}}}
                    P_N\delta W_l^{\rm loc}.
 \end{aligned}
$$
The last sum is present before integrating the
lower levels. The top map includes the changed
one-block correction. On dividing by $\omega_q$
the three sums meet the hypotheses of Grids with
upper level $q$. In particular the fine remainder
has the summable exponent $-1+2\delta+1/8$ in
Grids (5), where $\delta$ there denotes its small
positive loss. The restored gain is
$M_{s,q}^{-1/8}\omega_q=\omega_s$ on localized
records. The next batch uses the resulting scalar
without estimating the counterterms separately.

## 3. Mixed terms on the repeated cells

On $m$ incident groups interpolate once, at $K_t=1$.
Boolean inversion sums at most $3^m$ absolute costs
since each group is absent, in the evaluated subset
or in its complement inside the coefficient. This
cost fits the arbitrary fixed exponential weight of
Unequal (3). Below $t$ use Volume (2). For the early
threshold $l_0$ and $s\le q\le t$ one has
$$
 K_s\omega_s=M_{s,\max(s,l_0)}^{-1/8}\le1,\qquad
 K_s/K_q\le M_{s,q}^{1/8}.
$$
At each common batch multiply the old entries by
the field coefficients (8) on the aligned lists.
A repeated switch satisfies $z_c^2=z_c$, so its
single weight costs at most the product of the input
weights. Evaluation recovers each chosen history.
This avoids a second interpolation at $K_q$.
Cross-group replacements vanish on the separated
supports, and an internal numerical input uses
the canceled scalar in §2 above.

Count source radii on the present arguments of
each integration segment, removing them before
a change of list. There are at most $p$ arguments
and one switch per group. The step cost is then
$L_{s+1}^{(p\kappa_*+1/8)m}$. Every mixed record
still reads each incident group, including through
old numerical positions joined by a close event.
Hence the traversal bound of Unequal (4) pays
this cost and the Fourier and pattern sums on
the incident groups. For an earlier mixed number
at $l\ge s$ the projection costs at most
$$
 M_{s,l}^4(K_s/K_l)^m
             \le M_{s,l}^4 M_{0,l}^{m/8}.
$$
The extra $1/8$ in the available exponent $B+1/8$
pays the second factor. The root sum converges by
the remaining exponential. This argument only
uses traversal on $m\ge2$ groups.

## 4. Extraction and limits

At period $d$ and cell side $\ell$, extracting
$h$ switches per cell from (9) yields per cell
$$
 K_0^{-h}=M_{0,l_0}^{h/8}M_{0,t}^{-h/8}.
$$
The fixed first factor and the source radii enter
the constant. Use one common diagonal choice on
fixed shapes, including integer levels, prefix
histories, restrictions, field lists, deletions
and tie orders. First take the cutoff limit at
fixed period. The reflected words have the actual
reversed conjugate coefficients. Reflection and
Volume give the cell root before the selected
period limit at fixed physical scale. Each slab
copy in Sectors has the same changed level $t$.
The localized telescope and the joint evaluation
on all retained measured positions preserve the
gain with finite test order.

Deleting a further event requires recomputing
every subsequent coefficient on the surviving
ordered history. The common choices ensure the
result equals the prescription used as the next
endpoint. Summing (1) then gives (10). To compare
ties delete the tied events on both sides.
This proves partial removal uniformly in the
other sufficiently late levels, and every order
of full removal returns the original product.
For one full event the compact complementary
support admits a finite cover by separated splits.
Limits §4 and Translations §4 identify each piece
with the smaller completed words in source order.
No uniform partition estimate enters (10).
The conclusion leaves the finite-radius values
dependent on the chosen family. It gives no
rate in the microscopic cutoff or period and no
bound on an unmodified microscopic contact.

## 5. Checks and inputs

I reran [Schedule](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**,
[Joint stress](check_overlap_joint_stress_dec27.py)
**9dba10684db9691d54f246d9142298a90094bb25**,
[Collision](check_overlap_division_collision_dec25.py)
**5fd158d5ac8d393e2b87aef7d5ee1b657f2bf699**
and [Order](check_overlap_order_dec26.py)
**d77a3f1340be6ef05d76de9fd04e2672ea5ad782**.
All passed. Independent exact arithmetic checks
covered 87,380 switch unions, 126 successive
coefficient products including ties, 2,365 scale
and threshold choices, 9,460 projection costs,
1,452 nonlinear differences and 1,815 scalar
splits with a finite averaging projection.
These check the algebra of the estimates.

* [Step §§1–2, (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns §§1–4, (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products §§1–5, (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Limits §§1–5, (1)–(6)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Translations §§1–4, (1)–(7)](overlap_schedule_translations_dec26.md)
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

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
