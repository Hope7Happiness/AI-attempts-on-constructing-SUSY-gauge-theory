# Vacuum removal across several release levels on the measured graph

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **e7db1f6d2b0de9b82d78787e7297ec7be25505a0**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Registry (1)–(5)](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Costs (1)–(3)](overlap_collision_costs_dec28.md)
  **67612a1688c5ef9ef4ceeae9ade6bdd9af2f9c33**.
* [Numbers (2)–(4)](overlap_collision_numbers_dec28.md)
  **14a67341612bd4fc85a2af28399f8f97ed5a08b6**.
* [Pairs §§2–4](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Graph §§1–6](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Rows §§1–4](overlap_breaking_multiple_release_dec28.md)
  **b6a87af824408c37ca3ca3f570dda2d7204a3a8f**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Transport §§1–4](overlap_breaking_rays_graph_dec28.md)
  **ff60536f019acea0e09020f47f0f534009ff0869**.
* [Frames (1)–(2)](overlap_breaking_multiple_sites_dec28.md)
  **75387e15416917a6020e86a828ced895a453cea2**.
* [Flags (2)–(6)](overlap_reconstruction_flags_dec27.md)
  **20425d033cd506c5ce9755a855d68beb6de9c5d3**.
* [Products (6)–(8)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Local §2](overlap_joint_schedule_local_dec26.md)
  **b2fa9955f2a05b98345fa2e6112b989148dfae21**.
* [Count §1](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Smooth §§1–4 and §6](../overlap_e10_original_physical_bilinears_source_release_dec29/E10-2-colliding-physical-six-bilinears-smooth-component-release-original-Products-source-dec28.md)
  **32e97655c97bc49a0555b92dac3c522842375112**.
* [Joint raw §§1–3](../overlap_e10_original_physical_bilinears_source_release_dec29/E10-2-one-nonlocal-equation-all-local-equation-ordinary-and-coincident-six-bilinears-raw-dec28.md)
  **3b05ba402e3bd45b93a64a77e2f83fa064f072ff**.
* [Overlapping double contact](../overlap_e10_historical_overlapping_B_only_contact_dec29/E10-2-overlapping-B-only-two-local-equation-historical-contact-component-candidate-dec28.md)
  **1068cbd1b08942073a9cb5138a24fb7a3840fce2**.

## 1. Statement at a fixed record of sites

Take $X^\circ$ of Registry (4) on the local list.
Keep the observations of Graph §1 at arbitrary
distances, including the fixed gauges, extra
windows and entries of Transport. One can also keep
a fixed list of prescribed centered microscopic
letters and $J$ prescribed output columns, as in
Graph. Include the same extra observations on
every restricted complement. The vacuum used for
$C$ is always the one in Registry. We give a
bound before the positive estimates on monomials.

Use $r_0$ first reaching $m_{r_0}\ge \exp(y^{1/100})$.
Make the simultaneous smooth search of §2. A record
specifies inspections and components. A component
is released at a clean test at its level $s$, or
terminates at $N$ with $s=N$. For this record put
$m_*=\max m_s$, including $m_{r_0}$ even on the
empty list. Keep the true indicators. Up to
arbitrary-power errors the actions of §4 give the
coefficient on this record with the following bound.

For any fixed partition into terms, group the labels
in **pieces**, each confined to one component.
A piece carries one nonscalar price from Costs (1)
evaluated at its own $s$, with its own counts. It
can be a regular action, a terminal term or a factor
used in bounding a number. A number can require
several pieces. Bounds are summed over finitely
many such partitions at the given list size. The
total coefficient cost apart from the prescribed
extra observations, monomial estimate and indicators
is bounded by
$$
            C_\epsilon M^\epsilon
                  \prod_{\text{pieces }D} p_{s(D)}(D),             \tag{1}
$$
where $p$ is the table without its loss. On a
sublist with just one local equation and no
ordinary, with its output multiplication suppressed
from the start, **use Costs (2)** wherever applicable.
The same vacuum numbers are used in both calculations.
With only physical positions one can use instead
$$
           C_\epsilon (1+y)^C m_*^\epsilon
               \prod_D m_{s(D)}^{u_D/2-k_D}.                      \tag{2}
$$
Keep any additional physical coordinate factors
of Costs (3) separately. The prices include the
cost of the action weights of Cuts (4), leaving
the regular degree reserve there. They include
the numerical subtractions even for components
terminating at $N$.

## 2. Smooth placements

Use Graph §§1,3 for the reduction of the observed
windows and the choice of polynomial distances
$D,D_1$ and inspection radius $R$. The reduction
precedes the search. In its errors we may expand
all raw placements including terms of $C$ at
polynomial cost in $M$. At fixed order all the
numbers are finite sums of products of actual
vacuum readings on sublists. Even expansion
on individual positions is allowed **in these
errors**. The terminal bounds of Graph §2 with
fixed letters, the held first step of Costs and
total-root continuation as below cost a polynomial.
The compact starting terms have finite jets and
polynomial factors as well. The extra windows
are excluded when choosing working bonds for
these errors. Every fully contracted local column
and each passive pair is a singlet for the component
rotations. Use the ordered extra lists and the
same measured marginal in the main term.

For every label use the smooth partition of
Smooth §§1–2 at the first level and on subsequent
refinement. Count *all* label sites, including
the argument of a shift, every argument of a
diagonal entry and every dummy argument of a
vacuum number. At a level use components at
distance $D_1$ among still active assigned sites.
Use the common union test on all eligible components,
requiring every site farther than $D$ from every
window. Release the eligible components on success.
Otherwise continue on every unreleased site,
terminating at $N$ as in Graph. A diagonal entry
has no support across separated assigned bumps.
Keep the position of a displaced label in the
original connected cover. There is no extra
decision on whether a label is eventually used
in a numerical term.

All operations here are on localized smooth
**tests**, including all their derivatives.
Group the unrecorded intermediate bump choices
between inspections and releases before
taking norms. Every coefficient of a logarithm
on a subset is a finite signed sum of ordered
products, each argument used once. So are
products on disjoint subsets. Refinement with
a partition summing to one is an exact identity
before or after these operations. For a
given argument $i$ stopped at $s_i$, the sum of
absolute values of contributions to an order-$l$
derivative of a product of the bumps is bounded by
$C_l(1+\sum_{r\le s_i}a_r^{-1})^l$ by the product
rule and nonnegativity. The undifferentiated
weights sum to one at every level. Restricting
the deterministic sequences of bump indices,
even by joint tests on several labels, only
decreases this majorant. This gives the joint
bound $C_{\alpha}\prod_i a_{s_i}^{-|\alpha_i|}$
on the grouped test of the record. It need not
be a product. Impose no derivative on the
index restriction or on a measured outcome.
Use the full test estimate of Smooth §6.
In particular, evaluation of one kernel leaves
the other arguments as parameters and the bound
applies to every required derivative in those
parameters. Once the first coordinates have
been evaluated their jets are never estimated
again in coarser units. This also proves the
disjoint-product estimate for the localized
numbers, using the position kernels on separate
copies of the integration for *numerical vacuum
readings* only.

The geometry and count of Smooth §2 and Graph
(4) hold, since a bump moves an ancestor by a
bounded amount in that level's units. More
explicitly, after a run with no eligible sites
the last active parents were all within
$D+p D_1$ of windows for $p$ positions. The
number of choices at the next actual inspection
or terminal is polynomial in $y$ at fixed data,
using the last child ratio. A failed inspection
has at least one site whose children remain
eligible by the centered inequality, choosing
the margins as in Graph. The next child count
for all active sites is at most
$(C(L+1)^4)^p$ and fits $\exp(S_r^{3/2})$
eventually for a failure at $r$. There are
only boundedly many releases and failure runs.
For fixed windows or prescribed extra positions
the count of records including level choices is
bounded by
$$
       \exp(C y^{1/100}+\mathcal S),\qquad
       \mathcal S=\sum_{\text{failures }r} S_r^{3/2},              \tag{3}
$$
with the bound understood separately for each
pattern of levels. Indeed the first tuples cost
at most $(C_d m_{r_0}^4)^p$, the remaining level
choices at most a fixed power of $1+N$. This
sharper form of the subpower count uses Step
for the polynomial bound on the last ratio.
The same count applies with enlarged deterministic
windows of the allowed sizes.

## 3. A numerical coefficient spanning several components

For one component at level $s$ integrate its
localized sublist in the absence of observations
down to $s$. The sum of costs over all output
anchors of each increment fits its per-anchor
price at that cut up to a polynomial in $y$.
The assigned sites are in balls of that scale
with their recorded displacements. A connected
cover has an anchor within its cover distance of
a specified one of them. Sum the resulting
polynomial placement factor with the spare
exponential reserve. Use the same sum on
the physical derivative terms of Costs (3).
There is no factor $m_s^4$ for a new free
physical position. At $N$ use fixed
placements, with the first-push bounds for
terms going into a continuation.

For an entirely internal logarithm the exponent
left at $s$ after subtraction is the negative
of the logarithm of the vacuum continuation of
the nonscalar inputs there, by Numbers (4) with
$t$ replaced by $s$. This gives a sum of products
of the prices at $s$. To see the estimate also
for a **crossing** logarithm, order the distinct
final levels from finest to coarsest and consider
only the labels of that logarithm, keeping the
original record fixed.

Through the arrival at the assigned cut of a
component, suppress all connected contributions
linking its labels to another component, including
new numerical extractions. Do this for each
component only through its own cut. A first
such meeting with at least one component not yet
delivered has cost smaller than every power.
Indeed for the pair of components use the
coarser of their two cuts. At that level the
other sites were still active in the search
and outside the released component. Their
distance exceeds $D_1$ up to bounded bump and
ancestor errors. At finer levels the gap
persists. The covers include the actual argument
positions until extraction, including within
an already joined input from finer components.
A crossing direct shift also pays this cover,
and crossing compact diagonals are zero.
Use the spare exponent with $D_1/b_N$ chosen
as in Graph §5. This reasoning applies to
*every sublist* in the logarithm. The errors
tolerate the polynomial costs of all other
factors. No disconnected product is deleted
from just one term of a logarithm.

After suppression, through each one's own
cut its pure scalar exponential factors out
of the common vacuum calculation. Its logarithm
is then internal to that component, so gives
zero on a set spanning components. What remains
uses only pure nonscalar inputs, introduced at
their respective cuts, their subsequent joins
and the common continuation. In particular two
inputs from finer components may join **before**
a third has reached its assigned cut. We retain
that contribution, including if it becomes a
number. There is no assumption of separation
among components already delivered. The scalar
factorization here follows by successive
extraction from the finite polynomial with
the indicated connected terms suppressed,
using the scalar-times-packing rule of Products.
It does not replace the vacuum by a product of
marginals.

On the intervals between those inputs use the
total-anchor argument of Graph §2 with no new
child count. At a join use one total norm and
the hit norms of the other inputs bounded by
their totals, as in Products (7). A new scalar
ends its own branch. Linear intervals use
$L^{-3}$ or $L^{-7/2}$ apart from pre-ratio
constants. With the fixed count, joins and
changes of endpoint reserve are bounded in
number, and their levels have a polynomial
count. This proves the product bound of (1)
for every logarithm term including its further
partition factors. For (2) all these intervals
lie at or below the finest assigned level.
The pre-ratio product bound of Count §1 on
that prefix costs $C_\epsilon m_*^\epsilon$,
using the same eventual inequality at each
scheduled ratio and the fixed initial constants.
The remaining fixed powers of the scale
parameters and level count fit $(1+y)^C$ or
a smaller initial loss. No continuation
has used a sharp portion of a finer input
as a new full child sum.

## 4. The actual observation

Expand the exponential of crossing numbers in
disjoint label sets. Pull out their numerical
kernels, retaining their dummy sites, the whole
record of indicators and the joint test as in §2.
On every remaining component use the simultaneous
comparison of Graph §5 and Smooth §4. At its cut
the coefficient is that of its pure regular exponential
in the projected actions, multiplied by the exponential
of its internal $S_s-C$. At a terminal use the
actual ordered word and the internal numerical
subtraction. Apply §3 to both kinds of numbers.
In particular the continuation estimate for
a terminal uses its first push if necessary.
When computing numbers use the untruncated
integrals. Terminal face and chain truncations
on the observed side have the errors of Rows §2.

For clarity the comparison before taking norms
can be made at the small radii of Graph §5.
The new field on its diagonal has the cost of
a local two-letter group. All mixed numerical
terms multiply outside this comparison. The
arbitrary-power estimates of §3 for crossing
supports apply also to connected entries joining
a waiting group, an earlier action or a tested
window, with the respective $D_1$ and $D$
margins and the reserved exponent of Graph.
On the actual clean union the exceptional entries
are forbidden for flags in the union. Those
reaching outside, and long regular actions,
cost the spare cover from the assigned positions
through $R$. The comparison and restoration
therefore have the $C e^{-y^2}$ error per record
of Graph after integration, by choosing the
polynomial exponents as there for this list.
The true fine adjoints are kept in the original
left order. Use the entire regular coefficient
at a success, allowing several disjoint entries,
with their own monomial prices of Cuts. This
proves (1)–(2) in the stated sense. An empty
coefficient after removal of numerical terms
still carries its measured history and indicators.

In particular nothing in these estimates requires
applying the coarse physical Taylor subtractions
to a succession of sharply localized arguments.
Only after proving bounds for the whole coefficient
and its proper subsets on the original smooth tests
may one restore $e^{C_B-d_B}$ by Numbers §2.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
