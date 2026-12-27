# Scientific review of the uniform mixed group estimate

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Separation and Tuning.

**ACCEPT [Groups §§1–3, (1)–(4)](overlap_dimension_four_groups_dec27.md)**
at **e274a34ca30089e3c2e336a0411326d7452bdaed**.
I checked all seventeen direct pins against disk and
**d913460f446fa7451f8a3be63e40ac141c3ba8e0**.
Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
with the cited hypotheses of §§7–16 and 118–120, in particular
Proposition 118.6 and Lemma 118.7 on pp. 954–955, and the adjoint
estimates. Retain massless adjoint Majorana overlap with periodic
fundamental $SU(2)$ links, antiperiodic spin on all four axes,
zero angle, trivial imposed center, all saturations and one
original vacuum denominator. Use the cutoff limit before the
selected period limit at the same physical scale.

## 1. Mixed entries before the cut

Use the bounded orientations, profiles and fixed cell geometry of
[Limits §3](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**.
The sum over sets in [Connected (1)](overlap_division_connected_dec24.md)
**410a60374454c009fc491f795d845805283f7f17**
is inside the root supremum. A starting contact between
distinct groups vanishes even on differentiated profiles.
At a mixed output of cover $n$ choose one contributing
point per incident group. A traversal of the connected
balls, including each chosen point, costs at most
$C n b_s a_s$ in physical distance once a ball can meet
only one group. Visiting $m$ groups costs at least
$2\delta_0(m-1)$ in torus distance. By
[Columns §3](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
this gives (3) uniformly in $m$.

In [Products §§3, 5](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
the raw failure multiplicity is bounded before dropping
label restrictions. Only a single group can be active at
one position. With $r_*,\kappa_*$ from Limits (2), the
cost of returning from the input radii to one is at most
$$
 r_*^{-pm} M_{0,s+1}^{\kappa_*pm}.
$$
Its logarithm divided by $(m-1)M_{0,s}^{19/20}$ tends
uniformly to zero since $m/(m-1)\le2$ and
[Step (3)–(5)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
bounds the ratio. This uses spare output cover in the
last step of Limits (4), before forgetting the group count.
For an extracted scalar the projection of
[Separation §3](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**
costs $M_{q,s}^4$ once per root. Absorb this in half
the exponential and use $M_{0,s}\ge M 3^{s-q}$ to sum
the remainder uniformly. No volume factor enters.

## 2. Profiles, types and edges

A block uses the designated diagonal derivatives before
identification. Its allowed weight, derivative order and
coefficient power are bounded in terms of one group by
[Tuning (9)](overlap_dimension_four_tuning_dec27.md)
**1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
After expanding a basis, each group has finitely many
discrete choices. For prescribed choices on an incident
set the probability is the product on that set alone,
since the marginal over all other groups equals one.
Removing those weights costs at most $C^m$. This
argument survives the absolute sum at each root.
Independent choices at different vertices are an upper
bound after keeping the actual restrictions in the identity.

In [Packing (1)](overlap_dimension_four_packing_dec27.md)
**b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**
an edge joining occurrences can use pairs from several groups.
Expanding it as a nonempty selection of close pairs charges
at most $2^{\binom p2}$ choices per group. The internal
factors of a cut scalar with multiple positions must first
exclude its diagonals. Check proximity on actual argument
records before the Fourier estimate. This preserves both
their cover gain and the joining cost. Pure uncut numbers
and the external numbers of
[Numbers (1)–(2)](overlap_dimension_four_numbers_dec27.md)
**8e8a8195463204d1f36d2e93d6d8deba526de73f**
need no selected edges.

On a fixed enlarged cell take $r+6$ derivatives in a largest
frequency direction of each nonconstant mode. The cost is
at most a fixed power of $M$ per group, since there are
at most $p$ positions. After the unit profile factors
$(1+|k|)^r$ the four-dimensional sum in (4) is finite.
Indeed the shell of maximum norm $j\ge1$ has size
$(2j+1)^4-(2j-1)^4=64j^3+16j$. Thus the mass per
position is at most
$$
 1+80\sum_{\substack{j\ge1\\\mathrm{frequency\ shells}}}
             (j+1)^{-3}\le41.
$$
Normalize each such summable weight to a probability.
Modes preserve the profile supports and their spin
transitions on the cell lifts. Repeated classes in a
group still use at most $p$ original labels.

## 3. Packing and removal of the extra radius

By [Startup §1](overlap_occupied_startup_dec24.md)
**71c4234fcddd2237c65bbe7ace0651e1700e4e4d**
and [Gauge §1](overlap_division_gauge_dec24.md)
**92b4963a0321396d236d9174499722f4d308d2a5**
a failure of the enlarged regular test in Packing (3)
meets an assigned flag. Join all intersecting retained
supports, keeping original disjointness and negative tests.
The union of assignments in each component is exactly its
flag set. There is no choice of supplier or arbitrary
subgraph of intersections. A short regular product retains
its zero scalar at identity and a forced branch uses
values only.

At fixed cover the single-group cell count costs at most
$C_\ell(1+n)^4$. Spare cover absorbs this and the hit
conversion. The remaining fixed polynomial per label
can be made at most $M^{-2}$ in the total marked hit by
taking the auxiliary $D_*$ sufficiently large. The unmarked
hit is at most $w_q/1000$ in Step (5). Multiplying both
hits by $C(1+b_q)^4$ still gives a vanishing tree ratio.
The ordered divisor after rooting $k$ vertices is
$1/(k-1)!$. For $l$ children at a vertex use
$n^l e^{-n}\le l!$ as in
[Integration (7)](overlap_order_integration_dec26.md)
**b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
The translation of gauge directions and the farthest
slot uses the total diameter power $P_q(R_q+1)$ from
[Marks §3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
Since $k$ is at most the total cover, the allocations
$k^{R_q}$ are paid in the same way. The resulting
factorials and powers of $1+b_q$ cost less than $M$
eventually by Step §1, once per joined regular class.

Even if an unmarked packing joins the pieces, each surviving
mixed output still sees one region per incident group.
The enlargements of size $C a_q$ leave a fixed positive
gap. Apply (3) on the new support at $q$. The whole
restoration costs at most
$$
 \exp\{m[\log A+(B+D_*p)\log M]\}.
$$
This consumes less than half a spare exponential in the
cover for large $q$. It gives (1) with adjusted constants.

I independently checked 7,087 position-pair subsets,
3,725 selected occurrence graphs and 14,900 admissible
finite packings, including 31 cases of multiple failed
enlargements and 247 with one unmarked supplier joining
several classes. I checked the plane-tree divisor through
64 vertices and 256 exact finite pattern marginals.
This conditional scientific review covers the evaluated
mixed entries at $q$. It gives no assertion of uniformity
in $p$ or of the final product limit. No formal verification
or grade change is claimed.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
