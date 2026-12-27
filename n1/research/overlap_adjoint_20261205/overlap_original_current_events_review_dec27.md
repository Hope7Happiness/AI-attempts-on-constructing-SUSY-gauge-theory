# Scientific review of deleting collision events at the observed level

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E16.2 and E10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer.

**ACCEPT [Events §§1–4, (1)–(6)](overlap_original_current_events_dec27.md)**
at **066f39f36f9cdcb43d754ad9b3caa4b87225b948**
in **0d43c3d40e1272c81fa1c83c106d3ad326e6a7a6**.
All 14 input pins agree on disk and at
**8f32d26e5f6c0c84654ef3c491c13b5343fd11a2**.
I verified the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the cited adjoint estimates and November §§7–16
and 118–120, with Proposition 118.6 and Lemma 118.7
on pp. 954–955 for ordered substitution with shared draws.
Use the massless $SU(2)$ adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin on all
four axes, trivial imposed center, zero angle, all
saturations and one original vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit in the same physical units.

## 1. Scalar sign and the stop

Fix the observing level $s$ below every batch and
fix the history changing at level $t$. The depth $N$
must satisfy the stated reference conditions and
$M_{0,N}\ge M_{0,q}^2$ for every batch $q$, where
$M_{l,q}=a_l/a_q$ is the mesh ratio.
In [Batches §§1–4](overlap_dimension_four_batches_dec27.md)
**ba74552ecbb592d43686ca57ebbec53f13af80ee**
a change at a common subsequent batch $q\le t$
is computed on the two actual inputs. On their
aligned records [Stability (2)–(5)](overlap_dimension_four_stability_dec27.md)
**53ca13eca07363abcf7cf8c168a544aa1d5a3b15**
gives $M_{s,q}^{-1/8}M_{q,t}^{-1/8}=M_{s,t}^{-1/8}$.
A tie contributes no extra step ratio.
The separate bounds telescope over the fixed number
of batches from [Products (6), §4](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
and [Separation (2)–(4)](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**.
Singleton differences vanish.

For a multiple set use [Grids (2)–(8)](overlap_dimension_four_grids_dec27.md)
**cd6add3563fd637761cadf3a77022d4973799f95**.
For one increment at $q$, $W_q$ is the change on
regrouping, $W_l$ below it is the signed change
in extraction and $P_N$ averages the microscopic
translations. The scalar of this increment at $s$ is
$$
 \sum_{\substack{s\le l\le q\\\mathrm{levels}}}W_l
   -P_N\sum_{\substack{0\le l\le q\\\mathrm{levels}}}W_l^{\rm loc}.
$$
Subtracting two histories uses the same localization.
With small loss $\delta>0$, the powers in the
fine remainder and the fine grid difference are
$-7/8+2\delta$ and $w_I-k+2\delta+1/8-R$ of
$M_{s,l}$, for derivative order $k$ and Fourier
order $R>w_I+6$. The latter uses cancellation
of the two whole grid means. The coarse pending
piece costs $M_{l,s}^{-2\delta}$ even at $k=w_I$.
These geometric sums give Events (3) with the
same root and support conventions. For the total
difference, using $\delta$ now as the history
difference of Stability,
$$
 \delta U_s=\delta U_0-
     \sum_{\substack{0\le l<s\\\mathrm{steps}}}\delta W_l .
$$
The endpoint $\delta U_0$ need not vanish here.
[Output (6)–(7)](overlap_original_current_output_dec27.md)
**147d23e999d9203fc71e0d7b3c264754b653770a**
uses zero for its specially tuned groups. No separate
bound on a bare subtraction is needed.

At fixed $s,d$ the root sum is finite. Telescope
the marked occurrences in the scalar and regular
exponentials and the packing on common records.
One difference gives (3). The unmarked estimate of
[Reflection §§4–5](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
is shared. This yields (4) on the entire ket,
including odd outputs. The remaining probability
kernels and exterior substitutions preserve the
bound up to a fixed constant.

## 2. Switches and filled cells

For [Volume (2)–(5)](overlap_dimension_four_volume_dec27.md)
**3c92ee439af322716b14d5bf81bbfe63c4451c87**
take $l_0\ge s$ below every batch. With the switch
weight $K_l=M_{\max(l,l_0),t}^{1/8}$ one has
$$
 K_s=K_0,\qquad K_0 M_{s,t}^{-1/8}
       =M_{s,l_0}^{-1/8}\le1.
$$
At the changed batch $K_t=1$. Interpolation
costs at most $3^m$ on $m$ incident groups by
expanding both choices on each. At later common
batches multiply the actual coefficient polynomials
of Stability (8). The support of a product of
switches is the union of the supports, so its
weight is bounded by their product. For example
$(1+2z)(2+3z)=2+13z$ for $z^2=z$.
Selecting two independent differences would give
$2\cdot3=6$ and lose the shared history.

Use [Groups §§2–3](overlap_dimension_four_groups_dec27.md)
**e274a34ca30089e3c2e336a0411326d7452bdaed**
and [Unequal (3)–(4), §5](overlap_dimension_four_unequal_dec27.md)
**92cfda36cfd3a8d442f6fa89b96aa5e70f46613b**.
The mixed support still reaches each incident
group. A projected scalar pays the root count
and switch ratio of Stability (7). Below the last
batch a mixed scalar produced at $l\ge l_0$
pays at most $M_{l_0,l+1}^{(p\kappa_*+1/8)m}$
in the weights of Volume §2. The traversal reserve
pays this uniformly in $t$. Below $l_0$ both
weights are fixed. Internal numbers use the
cancelled scalar of §1, with the spare cover
paying the candidate cells even for Taylor centers.

Use [Limits (1), (6)–(8)](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
with even cell count $M_{\rm c}=d/\ell$ on each
axis, at most $g$ groups of size at most $p$ per
cell and $h$ changed groups. Extract all original
labels and all $hM_{\rm c}^4$ switches. The
$1/M_{\rm c}^4$ power of the density bound is
$$
 e^{C\ell^4+C_s(\ell/a_s)^4}
     r_{l_0}^{-pg} M_{0,l_0}^{h/8}M_{0,t}^{-h/8}.
$$
Here $r_{l_0}$ is the fixed label radius of Volume.
The density precedes any read. Disjoint read margins
give the product of reference $L^1$ costs. Transport
the reflected coefficients including the source
signs. Apply the chessboard inequality to the
homogeneous cell words after the cutoff limit.
The vacant cells contribute the normalized identity.

## 3. Limits and restricted lists

Use [Fixed limit §§1–5](overlap_joint_schedule_limits_dec26.md)
**61cffc261002b5877ff8a6035100c614e8fbff8b**
and [Joint volume (2)–(3)](overlap_joint_schedule_volume_dec26.md)
**48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
Transfer every auxiliary read on the same history
to $s$, then average over site rotations and split
by parity at fixed measured arguments. The graph
keeps one coefficient measure, one retained start
and the original permutation sign. Variation
convergence concerns the fixed period. In growing
periods the assertion is on fixed local observations.

At fixed shapes the integer assignments, histories,
ordered ties, restrictions, merged basis lists and
reflections are countable. Select each prefix once
for all continuations. At fixed levels the new
coefficients have bounded finite coordinates,
and the scalar Riemann sums converge with the
needed remaining derivatives. Thus one can pass
each term first through cutoff, then period. For
$p$ original positions and tensor order $r_0$,
the joint test order $(r_0+4)p+2$ leaves the
summable Fourier majorant $(1+|n|)^{-4p-2}$
in $4p$ dimensions. Use the supremum in graph
parameters before integrating. Deletions telescope
with recomputation on each changed input, yielding
(6) in the respective norms.

Acting on tests, remove the new numerical blocks,
differentiate before restriction, apply the surviving
multipliers and then act by the preceding family.
That family can differentiate the new factors.
Every label in each of two distinct final positions
was always present and the two were always distinct.
Their pair event therefore contributes a factor
or a derivative vanishing on its plateau. Integrating
numbers in the remaining variables preserves this
zero. For full pair coverage, partition the compact
surviving support into product boxes retaining the
gap and use Products §4 there by tensor continuity.
Repeated incidences retain all their factors.
The minimum plateau radius is positive for a fixed
history and can shrink with its finest level.

In [Null operators Proposition 1](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
expand the fixed source substitution and numerical
exponential first, including singleton numbers.
Carry unions of original labels and omit internal
events and events missing consumed labels.
The finite list of tests uses the composed weight
bound of Batches (2) and a fixed higher seminorm.
This gives the same deletion and support claims.
It entails no null-field decoupling on arbitrary
observed histories.

## 4. Independent controls

For two through five labels I enumerated 14,395
three-stage histories of partitions and removals,
allowing numerical singletons. All 43,809 incidences
tested between final positions retained two distinct
ancestors. Keeping only the first label in a merged
pair fails already on merging positions one and two
before the event on positions two and three.

With up to seven switches I checked 8,382 Boolean
evaluations, 231 alternating full differences and
924 weighted product inequalities by exact arithmetic.
A scalar model with cancelling integer terms exceeding
$3^{99}$ and mesh ratio $3^8$ passed 286 signed
pending-sum identities, 3,003 switch restoration
checks and 4,576 filled power checks including $s=l_0$.

[Schedule checks](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**
and [Joint schedule checks](check_overlap_joint_schedule_dec26.py)
**5227b80569c55122c7cd6165b709f4c02eb71cb0**
passed 13 tests each. [Dimension-four checks](check_overlap_dimension_four_dec27.py)
**6e92bb95e250b2ad389f1275ba24be4c64bf918d**
passed 20 tests.

Acceptance is conditional on the cited analytic
inputs. The comparison to co-occurring microscopic
marks, grading and formal verification are outside
this review.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
