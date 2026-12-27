# The spin replacement through the selected period limit

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **90ee736f1a0d539251abac9ccb5b2f77ad927443**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Earlier equations (1)–(5)](overlap_field_equations_dec26.md)
  **03137729b0077af437f84542206828fbeeda1e5b**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Chain (2)–(4)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Spin history §1](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Hybrid (2) and §2](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Transport (1)–(5)](overlap_microscopic_marks_transport_dec26.md)
  **286cb32a18c186b232083936c10b49cb99eee797**.
* [Auxiliary §§2–4](overlap_microscopic_marks_auxiliary_dec26.md)
  **b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), (8), §§2–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Weak graph §2](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.
* [Breaking (1)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Spin (1)–(9)](overlap_variation_spin_dec27.md)
  **be65098bb0d708f185babdffaf05aed11c0ffb77**.
* [Connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Reflection (13)–(14) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Measured volume §§1–3](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.

## 1. A uniform tail after the cutoff limit

Keep (2) of Spin and the local tests of Measured volume §1.
Use a single enclosing cell of Limits §3 for the entire physical
list, all the arguments of the observation through level $s$,
and the support of the smooth spin matrix $g$. Take the cell
large enough for all margins below. The statements are local
in the selected periods $d$. First leave out the common Haar
graph. After taking the cutoff limit use $\nu^{(t)}_s$ for
the coefficient with (1) of Spin at level $t$. For a fixed
$\delta$ satisfying
$$
     0<\delta<
       1-\sum_{\substack{i\in I\\\mathrm{physical\ labels}}}
                        \max(\Delta_i-4,0)
$$
one has, uniformly for sufficiently large selected $d$ and
$t\ge s$,
$$
   |(\nu^{(t+1)}_s-\nu^{(t)}_s)(Y)|
       \le C M_{0,t}^{-\delta}\|\nabla g\|_\infty
                              \|Y\|_{L^1}.                          \tag{1}
$$
Use the reference probabilities and local exterior operator
norm of Limits (7), first with the observation at $s$. The
constant includes the fixed test norms for the physical
profiles, cell and level $s$. To include the further finite
draws use the conditional kernel of Limits §4. Its norm on
these fixed arguments is bounded independently of $d$.
Gauge averaging may be made on the entire observation because
the spin replacement commutes with color. Separate the two
parities.

The local result in (1) concerns the coefficient **after**
the cutoff limit. It gives the period limit of the original
local replacement of Spin. In fact the unreplaced action at
level $s$ and each fixed $t$ action have period limits by
Limits (8)–(9). At fixed $t$ the latter is an observation at
$t$, with a bounded substitution acting on a finite number
of slots and a finite set of additional gauge arguments in
the cell. Its dependence on the fitted parameters passes
to the limit by the continuity for these kernels in Limits
§4. By Spin (9), for each $d$ the original replacement in
the cutoff limit is the one at $s$ plus the series of
differences. The tail starting at $t$ is now bounded by
the right hand side of (1) divided by $1-3^{-\delta}$.
The period limit therefore passes through the series.
A stabilized graph just applies its common Haar law by
Spin §5. No variation norm on the full growing torus is used.

## 2. Filling reflected cells with the difference

For the proof use the common link planes and side $\ell$
of Limits §3. Choose the supports so each cell has an
interior margin $\delta_0>0$ as there, including the
enlarged reads of Reflection §5. A larger cell suffices
for any fixed compact list. At each fixed $t$ the difference
is an honest auxiliary observation at $t+1$, with (4) of
Spin on exactly one column, followed by the unchanged
columns. This has a definite parity for a homogeneous
observation. Reflection acts on (4) by the signed path
rule and on $g$ by the reflected argument and conjugate
spin action in Reflection (13). Its Lipschitz cost is
unchanged up to a fixed constant. The cell margin can
be taken independent of $t$. Indeed the backward
neighborhoods of the original reads at $s$ are those
of Reflection §5, also for the two choices in (4).
The scalar spin signs commute with $g$.

Normalize $\|\nabla g\|_\infty=1$ and multiply each such
difference by $M_{0,t}^{\delta}$. The constant case vanishes.
In a filled assignment use one distinct square-zero mark per
cell for this scaled operation, in addition to the physical
labels. It has one passive slot from (5) of Spin. Keep the
map onto the output at $s$ unresolved until then. It has
no support on a read in another cell, since such a read
cannot reach the support of $g$ on either of the two levels.
Equivalently in the expansion of each changed column keep
only roots in the fixed neighborhood of the corresponding
reads, with all needed inspections, before any estimates.
Thus identifying passive sources at $s$ and extracting one
mark per cell gives exactly the filled product with one
replacement in each cell. The common source order is used.
For example a contribution with two replacements in one
cell and none in a second cannot occur in this coefficient.
The marks have even total parity including their passive
variables.

We prove the bound of Limits (7) for this scaled assignment
with a constant uniform in $t$. Here are the two modifications
needed to use that proof.

### 2.1. A single cell

Use the connected sum (1) of Connected per root at level $l$.
Include absolute sums in the passive indices with the moments
of Transport. A set meeting only one cell has at most one
passive index. If it has none, its array and scalars obey
the original one-group estimates of Limits. If it has one,
it occurs at $l\le t$ and the bound of Spin (7) propagated
to $l$ in Spin §4, before restoration, gives
$$
            C_\eta M_{0,t}^{-1+\delta+\eta+
             \sum_{\substack{i\in I\\\mathrm{physical\ labels}}}
                          \max(\Delta_i-4,0)} .                    \tag{2}
$$
No volume factor is in (2). It was proved by one-root
estimates and the unique descent of the passive slot, with
the fixed list of the cell. It holds with an extra output
cover reserve by using that reserve on the last step only.
The scale loss there is absorbed in $\eta$. This covers
also the first step with a new mark. A mark that has no
other input is bounded there before the child sum by the
estimate of Spin §3. At $t+1$ it may equivalently be counted
as a raw letter carrying the passive column of that step
with per-root bound $C_\eta M_{0,t}^{-1+\delta+\eta}$.
It uses the same halos there. Fixed earlier steps and a
bounded number of initial $t$ can use fixed constants.

Take $\eta$ so the exponent in (2) is strictly negative.
In the radii (2) of Limits use as $p$ the maximal number of
labels per cell **including** the mark. Decrease the small
positive loss there, denoted here by $\theta$, below both
$1/(40p)$ and one fourth of the absolute value of this
negative exponent. Use $\kappa_*=\max(\Delta-4,0)+4\theta$,
where $\Delta$ bounds the physical dimensions.
The proof of Limits (3) then gives for the one-cell norm
$$
                g_l\le C r_* M_{0,l}^{-2\theta}.                   \tag{3}
$$
For the marked sets use $M_{0,t}\ge M_{0,l}$ in (2)
and the spare cover as in Limits to sum the possible
cells at the given root. A nonzero mark reads the support
of its own $g$, so the same counting applies without a
physical label. The derivation of (3) on the physical
sets uses their own smaller exponent losses. There is no
new scalar subtraction on a set with passive degree.

### 2.2. Arbitrarily many occupied cells

A set meeting $m\ge2$ cells contains at most $pm$ labels
and at most $m$ passive slots. Its cover at the output of
a late step has size at least
$c_0(m-1)M_{0,l}^{19/20}$, by the traversal used in
Limits (4) and Hybrid (3), including a read of $g$ for
each new mark. Covers include the paths and both endpoint
neighborhoods of the columns. The first step with the new
marks may use raw inputs jointly with the older arrays as
in Hybrid §2. No new subtraction between cells occurs.

We give the dependence on passive degree in the cross-cell
bound. It would be insufficient to use a constant for fixed
passive degree depending arbitrarily on the total number
of cells. On the step $l+1\to l$ let $P_l\ge2$ be a scale
polynomial of Step (4), enlarged by fixed powers. For an
input carrying $b$ passive slots we may pay an extra $P_l^b$
at this one step in the absolute hit estimate.

* Sum each endpoint column by Transport (4), with its
  inspection set. The ordered exterior product is bounded
  by the product of these sums, since the target order is
  prescribed. There is no permutation sum over $b!$.
  At fixed incoming support the old cover together with
  at most a fixed number of balls per new endpoint suffices.
  The exponential cost of those extra balls is at most a
  fixed constant to power $b$. The path lengths, restrictions
  of the instruction sets and any fixed powers of their
  radii are covered by $P_l$ per slot. All passive ends
  are already counted in the incoming support, except at
  the first insertion, which uses the raw bound above.
* For the maximum second moment use the sum of the moments
  on single ends, with the incoming maximum. In at most six
  derivatives there are at most $(1+b)^6$ choices of factors
  for the extra paths when the original differentiated
  array is treated as one factor. The fixed powers of the
  old cover from moved anchors occur only on differentiated
  paths or a moment. They are paid by a spare input exponent
  as in Transport §3. All powers of $1+b$ here fit in the
  cost per slot. No derivative of an indicator is used.
* These are passive variables, never choices of target for
  ordinary Wick hits. Consequently in the proof of Connected
  (3) one can rescale each input of degree $b$ by $P_l^{-b}$
  in addition to its usual rescaling. Summing at the input
  radii and undoing that rescaling on a coefficient costs
  at most $P_l^m$ since degrees add. The tree sums for
  $k$ marked occurrences still have the divisor $k!$ and
  the original geometric majorant. For the linear map with
  a passive end a coarse polynomial bound before cancellation
  suffices here. Take the one-hit bound in the same proof,
  allowing the $L^4$ child count and output reserve in $P_l$.
  A linear term without passive ends has its original bound.

For example let $q_l$ be the norm on sets in several cells.
Writing $L=L_{l+1}$, the counterpart of Limits (4) for late
steps is bounded by
$$
 \begin{aligned}
 q_l\ \le\
 \sup_{m\ge2}
    \left\{L^{2\kappa_*p(m-1)}P_l^{2(m-1)}
            e^{-2c_0(m-1)M_{0,l}^{19/20}}\right\}
 \big(C_j L q_{l+1}+P_l(g_{l+1}+q_{l+1})^2\big).                 \tag{4}
 \end{aligned}
$$
Here $m\le2(m-1)$ and the pre-ratio $C_j$ may be enlarged
to at least one. Include the raw marks in the one-cell input
bound on their step. Single marks cannot create a cross-cell
linear term. The bound for a sum of output sets in (4)
uses a supremum for the cost depending on $m$ **after**
the input norm sums of Connected, as in Limits (4).
For clarity, one can retain the output degree and number
of cells on each absolute summand, bound its cost by that
supremum, and then drop the degree and cell restrictions
in the positive hit sums.

Since $\log P_l=o(\log M_{0,l})$ by Step (3)–(4), the choice
in Limits (5) works after adding $2\log P_l$ to its left
side and increasing $l_0$. Equations (3) and (4) give
$q_l\le C r_* e^{-c_0 M_{0,l}^{19/20}}$ for $l\ge l_0$,
by the same induction with $P_l(g_{l+1}+q_{l+1})\le1/2$.
Above the new insertion this is just the physical bound.
For the finitely many earlier steps down to $s$ absorb
$P_l^b$ by passing to a smaller fixed radius for each
passive mark on that step, dividing its radius by $P_l$.
This costs a fixed product per cell and restores the small
radius induction of Limits. In case $s>l_0$ use $s$ as the
early threshold.

## 3. Coefficient extraction and reflection

An extracted number without a passive slot is unchanged.
Thus all numerical sums of Limits §3, including pending
subtractions and the translation correction, still have
their bounds. At $s$ take the fixed radii just obtained.
Changing the one-cell radii to these costs only constants
per label at that level. The conversion from the passive
and ordinary copies to the observed coefficient has at
most exponential cost in the number of sites at $s$.
Indeed on the ordered coordinate basis it concatenates
exterior monomials with their signs or gives zero, so
the absolute coefficient sum is a majorant. Converting
the ordinary coefficient norm to this sum costs at most
$2^{6(d/a_s)^4}$ by Cauchy–Schwarz. No dimension at $t$
occurs in this conversion.

With $M=d/\ell$, the restoration of Limits (6)–(7)
now costs at most
$$
            C^{M^4}\exp(C d^4+C_s(d/a_s)^4)
                 \prod_{\substack{c\\\mathrm{cells}}}
                             \|Y_c\|_{L^1}.                        \tag{5}
$$
All constants are independent of $t$. The measurements
in this last product use the original level $s$ data.
Only the reference measures on disjoint arguments are
factored. Apply (5) beyond the cutoff threshold for each
fixed $t,d$ and then take the cutoff limit. The reflection
inequalities of Limits §4 apply to the actual scaled
observation at $t+1$, with its bounded coefficient at
that fixed level. The reflected word is still of the same
kind by Reflection §5. The four axes give the power $1/M^4$,
with identities in all other cells. Since $d^4/M^4=\ell^4$,
undoing the scaling proves (1). Joint physical profiles
follow by the finite-order bounds and Fourier expansion of
Limits §4. This completes the period argument using only
the same original measured prescription.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
