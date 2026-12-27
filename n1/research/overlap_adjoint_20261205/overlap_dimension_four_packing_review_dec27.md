# Scientific review of the pair multipliers on the marked density

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed the
stencils, finite Ward identity, comparison and individual
stress terms on this branch.

**ACCEPT [Packing §§1–4, (1)–(5)](overlap_dimension_four_packing_dec27.md)**
at **b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**,
using [Separation (1)–(6)](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**.
The other twelve proof inputs and the three checks
below match **9baf253ebce74456f3971664246564ae1f82b7a7**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
(118.9) on p. 950, Proposition 118.6, (118.17)
and Lemma 118.7 on pp. 954–955. Assume the stated
November estimates and adjoint inputs. Keep the massless
SU(2) adjoint Majorana overlap, periodic links, four
antiperiodic spin axes, trivial imposed center, zero
angle, all saturated terms and one vacuum denominator.
The cutoff limit precedes the selected period limit
at fixed separation scale.

## 1. The product at level $q$

By [Integrand §§1, 3](overlap_occupied_integrand_dec24.md)
**2d7533f6e81eb64d8a9b608248764072445d4367**
the two connected expansions have already retained
the joint Wick operation, common gauge history and
exclusions at this stage. The multiplication in the
proof is in the formal output algebra. With the
variables of [Products §2](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
the occurrences are even. Reordering them preserves
the product with its signs. For $k$ labelled
exponential occurrences all $k!$ orders divide
out, as repeated labels give zero. Original packing
entries form an unordered disjoint list.

On every subset of surviving positions the unordered
pairs split uniquely into pairs inside occurrences
and pairs between two distinct occurrences. Separation
§3 gives the first factors. The second factors are
exactly the product of (1) over the distinct occurrence
pairs. This includes scalar with scalar and scalar
with regular or exceptional. In particular a scalar
localized by Separation (2) still carries its position,
including the mesh average of
[Translations §2](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**.
A separate purely numerical block of the original
counterterm prescription has no surviving position.

Selecting the edges with $f_{I,J}$ leaves a unique
partition into connected classes, isolated vertices
included. A pure scalar class exponentiates after
this operation. Unselected edges have coefficient one.
There is no further exclusion involving these classes
or between two regular classes.

## 2. The coverage tests

In [Startup §1](overlap_occupied_startup_dec24.md)
**71c4234fcddd2237c65bbe7ace0651e1700e4e4d**
let $D$ be the actual flagged sites at the given
level. On an admissible packing the assigned set
$J$ of each entry on $X$ equals $D\cap X$ and
is nonempty. Every assigned site retains its full
incident plaquette halo. This gives the following
test of (3) for the union $R$ of the original good
supports and the larger $X$.
$$
 \chi_R-\chi_X
 =\mathbf1_{\{D\cap R=\varnothing\}}
  \mathbf1_{\{D\cap(X\setminus R)\ne\varnothing\}} .
$$
Every nonzero second branch therefore intersects
a supplying original support. All such suppliers
join the same component. The assigned set on the
union is the union of their original assignments
including those of any other packing entries in
the component. The unchanged tests on original
regular entries must still hold there.

Conversely disjoint new components with exact
coverage and the internal disjointness and negative
tests recover all original entries. Entries in
different components cannot have intersecting
original packing supports. The enlarged supports
determine the components uniquely even if two
failures see the same flag or one failure sees
several flags. No supplier has to be chosen.
Regular classes kept outside can meet the enlarged
supports when their own good tests hold. This is
the mechanism of [Gauge §1](overlap_division_gauge_dec24.md)
**92b4963a0321396d236d9174499722f4d308d2a5**.
The argument is branchwise and never divides by
a gauge weight.

By [Local §§1–2](overlap_division_local_dec24.md)
**4eaabd8fabdb19f3d377fe7701b94e11e091efe7**
a short regular marked scalar vanishes at identity.
All constituent regular supports of a short class
are short. The scalar coefficient of an exterior
product uses the scalar part of every constituent.
Thus the short zero persists. The exceptional norm
uses values, and no hard decision is differentiated.
The unmarked part and its fitted parameters are
unchanged throughout.

## 3. Cost per root

For a fixed list of at most $p$ positions use
[Columns §§1, 3](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
and [Connected (1)](overlap_division_connected_dec24.md)
**410a60374454c009fc491f795d845805283f7f17**.
The supports retain the parents of the actual reads.
On a contributing edge at least one pair of those
reads is within the support radius of the cutoff,
also for its derivatives. Their parents cost a
bounded number of extra cover balls to join.
The larger box hull sets the test norm. For counting
the next root on the tree one can use the weaker
distance bound $C(1+n_i+n_j)b_q$ in sites, where
$n_i,n_j$ are the two cover numbers. This costs
$C(1+b_q)^4(1+n_i+n_j)^4$, with no sum over
the first root. Each fixed profile derivative on
a multiplier costs at most $C\rho_q/a_q=C b_q^2$.

[Fixed marks §3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**
bounds the product on disjoint argument lists
and gives anchor loss of degree $P_q(R_q+1)$.
By [Step §1 and (5)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
this degree is $(J_q-2)(J_q+2)$.
The Leibniz cost is at most $p^{R_q}$. Paying
a degree $k$ by a spare cover unit costs at
most $k!$. Since $J_q\le C(1+\log\log x_q)^{1/10}$,
the logarithm of these losses including powers
of $1+b_q$ is bounded by $C_p(1+\log\log x_q)^3$.
This is smaller than $\delta\log M$ eventually
for every fixed $\delta>0$.

Step (5) includes the required finite cover
reserves on the unmarked hit. In
[Integration §4, (7)](overlap_order_integration_dec26.md)
**b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**
the ordered children use one factorial per
parent, with at most four to the number of
edges for the plane trees. Even allowing one
extra hit conversion, the unmarked ratio
is bounded by $C(1+b_q)^8 w_q$, tending to
zero. Scale the sum of the finitely many marked
types to a hit at most $c(1+b_q)^{-4}$ with
$c$ sufficiently small. Removing the multipliers
on the prescribed occurrences costs a fixed
power of $1+b_q$ times their original sizes.
A hit in an enlarged support has the same tree
estimate by rooting at its incident vertex.

For any nonempty subset the occurrence partition
$\pi$ satisfies
$$
 \prod_{\substack{A\in\pi\\\mathrm{occurrences}}}
 M^{w_A-4}=M^{w_I-4}.
$$
Allocate the individual positive losses below
the desired total. For a collapsed block $B$
of output dimension $w$ in §4, (5) gives the
factor $M^{w_B-w-|\alpha|+\delta}$.
The prescribed profile derivative costs at most
$C M^{|\alpha|}$ before identification. The
output contribution $M^{w-4}$ restores
$M^{w_B-4+\delta}$. In the single-block term
one may keep the original support. There is
no cross edge and no cutoff derivative.
The proof gives (2) for one fixed group and
all its subsets. The uniform estimate in the
number of groups of [Limits §3](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
is a separate issue for the changed product.

I reran the [Order checks](check_overlap_order_dec26.py)
**d77a3f1340be6ef05d76de9fd04e2672ea5ad782**,
[Schedule checks](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**
and [Collision checks](check_overlap_division_collision_dec25.py)
**5fd158d5ac8d393e2b87aef7d5ee1b657f2bf699**.
All 11, 13 and 60,509 checks passed respectively.
Independent exact controls used all 32 subsets of
two scalar occurrences, two regular occurrences
and one marked packing entry with two optional
unmarked entries. I checked 1,450 selected graphs
for each of two integer pair tables and 77,952
component, support and flag cases, including 20
admissible cases with multiple failed enlarged
regular classes.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
