# An endpoint count across all physical collisions with one odd row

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

* [Registry §§1–2](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Numbers §§1–3](overlap_collision_numbers_dec28.md)
  **14a67341612bd4fc85a2af28399f8f97ed5a08b6**.
* [Local (1)](overlap_collision_local_dec28.md)
  **a3fd7fa824880797a5f6365857712b812c2504fe**.
* [Paths §§1–5](overlap_hybrid_paths_dec28.md)
  **f65cf7258c36c1ef206d1dbb78c54af98e179773**.
* [Double §§1–3](overlap_hybrid_bilinear_dec28.md)
  **9c2a18ae70b7cb9f6d476ba1745c86b9eda1cb95**.
* [Bilinear (1), (10)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Raw (1)–(2)](overlap_breaking_multiple_contacts_dec28.md)
  **0fc03bbe0142dbaa54a6c0993bfe3b3cc686099c**.
* [Cycles (1)](overlap_unmasked_cycles_dec28.md)
  **edf73b27a42be4fba8eabeb44ab9922c2c657a81**.
* [Count (1)–(5)](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Rays §§1–3](overlap_breaking_rays_contacts_dec28.md)
  **f49dbe7b9e69e638c3c9f44890d7ba02c853df76**.
* [Transport §§1–4](overlap_breaking_rays_graph_dec28.md)
  **ff60536f019acea0e09020f47f0f534009ff0869**.
* [Nested §§1–2](overlap_measured_nested_dec27.md)
  **907afb36d315d9771b3f07f3d11f3f81864091a0**.
* [Hits (1)–(7)](overlap_equation_hits_dec27.md)
  **aaa6602a288cf37a07038f4ee8e9718a9e2f71b0**.
* [Projection §§1–5](overlap_cubic_projection_dec28.md)
  **4c37fdd332e5340d13ac04b75fa64ee323406e7e**.
* [Rows §2](overlap_breaking_multiple_release_dec28.md)
  **b6a87af824408c37ca3ca3f570dda2d7204a3a8f**.

## 1. Which path assignments are needed

Extend Registry to the full additional transported
elementary list of Paths §1, including the specified
fixed-anchor signed fermion rays, the original
common lift, alignments, profiles, widths, noises
and rank rules. Require the $Ca^2$ site envelope
before the half powers and both counting budgets
there. The local labels and $X$ retain their
meaning. Use all gauge averages and the common
graph on the full output and history. The scalar
polynomial $K$ uses **local** elementary labels
only. Keep the one combined equation square,
and no incidence mask.

For an optional choice $\delta=0,1$ use $X[1]=X$.
In $X[0]$ multiply the integrand by the exponential
of minus the following terms in the shifted
active bilinears: the scalar double hits by
**two transported equations**, with all their
original positions, links and signs. Call their
sum $Q_{\rm path}^{\rm raw}$. This is a scalar
in the spin integrand, with the external labels
of that position and the two equations.
Multiplication cancels these choices exactly by
the disjoint-label expansion, also on the terms
with $L_i$. More explicitly, a use of $L_i$
already forbids any such scalar at $i$, and
on an unused position the subtraction consumes
it on the same complement. There is no change
on a purely physical sublist. Keep the local
double and any mixed local-path shifts in both
versions. At this point no mean has been taken
on a path.

We give a reduction of $e^{-d_B-K}X[\delta]$.
Use polarizations in the full external order
and keep the permutation into that order in
each of the following disjoint assignments.

1. A transported direction can enter a path
   to path scalar of Raw (1), including the
   original shared births. Omit the fine
   ordinary half form on those paths in
   the reduction. Two transported equations
   can also consume one active $B_i$ by
   the full scalar above when $\delta=1$.
2. An original cubic on $U$ can receive
   two or three direct transported equation
   hits. For two, either keep one centered
   microscopic letter or give its remaining
   position to a local equation. Keep the
   full ordered kernels at that occurrence.
3. On every unused label use
   $e^{B_{\rm loc}+Q_{\rm loc}+T}V$ of Local (1),
   with the letter of step 2 included as a
   prescribed coordinate when present. Only
   the original physical sublist still
   available is used. In particular that letter
   has no further shift. Keep the scalar and
   gauge factors **inside** this same experiment
   unless they were originally numerical.

Let the sum be $\mathcal R[\delta]$.
On the same measured space for each coefficient,
$$
     \boxed{\displaystyle
       \|[e^{-d_B-K}X[\delta]-\mathcal R[\delta]]_I\|_{\rm TV}
                          \le C_\epsilon M^{-1/10+\epsilon}.}      \tag{1}
$$
This is a reduction at the actual cutoff.
The physical supports can all overlap.
There is only one possible odd physical
occurrence, including in the definition of $K$.

## 2. Before the terminal count

Fix a choice of path to path pairs, gauge
positions and all direct path hits. Two path
hits at one $B_i$ are initially kept as a
pair, including ordinary hits. Fix the whole
assignment on any physical entry with a
path hit. This includes the other shifts on it
and every remaining ordered centered letter.
Do not expand any other physical entry.
In particular a direct hit on a compact
$L_i$ consumes both $\rho$ and $u_i$.
No ordinary or equation label is available
for reuse. Thus $e^{-d_B-K}$ on the remaining
list is **exactly** the same subtraction on
that sublist. A position in the negative
$D_\alpha$ cannot be used by a path. If no
path has consumed $U$, $D_\alpha$ remains
among the complementary terms whenever that
local equation is still available.
This is the same raw ordered extraction as in
Paths §2. It commutes with passing to the
sublist, since a combined group including its
source has even parity. All the prescribed
letters and left multiplications keep the
relative order of Raw (2).

Use the truncations of Paths §2 on the
entries consumed here. Their errors allow all
fixed powers of $M$ from expanding the other
positions and even the uncorrected numbers.
A specified incident endpoint fixes a bilinear
site or a compact stencil to within a bounded
choice. At $U$ the original grouped kernel bound
of Hits with that endpoint fixed pays the sum
over roots and relative offsets, including a
varied link. At any such placement the remaining
coefficient is a Local (1) expression with the
indicated extra coordinates and columns. Its
extra fixed windows include the remaining
kernels of the consumed entries. Use Transport
with the prescribed matrix entries on monotone
walks. No arbitrary test of extra rays has
been introduced.

At a $B_i$ taken by two paths the two site
envelopes supply $a^4$, and the $a$ of the
bilinear cancels two inverse half powers
for two equations. Each ordinary hit improves
the total by one power of $a$. The sum of
scalar weights on a subset of the sites of
fraction $z$ costs at most $C z$ before any
such improvement, by Double §2 and Bilinear
(10). These sites may be fixed before the
count below. Likewise use the scalar envelopes
and fixed width choices of Nested and Rays.

## 3. Further terminals

Distinguish all direct transported equation
hits on $U$ if there are at least two. Fix
their sites and their relative kernel data
as in Count. Call any remaining transported
use other than a scalar pair already fixed
in §2 a **further terminal**. Use the arrow
test of Paths §3 and Cycles (1) with the
distinguished transports among the fixed targets.
Every such terminal requires a target at a
fixed end or on a different walk. To check
that the additional physical insertions do
not change the test, expand them in the
working-stretch errors and exclude their
bounded number of stencils and truncated
chains. At a terminal retain the rotation
of every shifted end, contracted with
the genuine remaining slots. An unshifted
entry, a local column with its own letter,
or a compact diagonal entry supplies no
open color. A used path in a single direct
hit still has an exposed adjoint, including
at a shifted compact position. A mixed
scalar against a local label has exactly
one such terminal as in Paths §3. Repetitions
on a common segment are integrated on the
same argument. These tests use no separation
of the physical supports. Further terminals
of the same physical occurrence are different
walks in the count, and any tie of their
actual positions may be dropped for the upper
bound.

Charge powers of $a$ after the fixed placements,
suppressing $C_\epsilon M^\epsilon$. In the
following table include the indicated physical
price once, leaving the $U$ price separate
unless the entry is $L_i$.
$$
 \begin{array}{c|c}
 \text{terminal} &\text{power}\\ \hline
 \text{direct equation on }U&3/2\\
 \text{direct ordinary on }U\text{ or ordinary centered}&5/2\\
 \text{single path on }B_i\text{, equation or ordinary}&5/2,\ 7/2\\
 \text{on }L_i\text{, equation or ordinary}&2,\ 3\\
 \text{output or mixed scalar}&\ge4
 \end{array}                                                       \tag{2}
$$
The first line means the original $U$, excluding
$L_i$. Indeed the bare physical power on a
bilinear is one, and on $L_i$ it is $1/2$.
The column factor $M^{-5/2}$ is included
once for each path multiplication. A further
local shift on a consumed entry contributes
at least $3/2$, plus one if ordinary.
These costs use the **actual** incident slot
and no additional free root.

A leaf off a cycle costs $1/4$ in the count.
A cycle of length $s\ge2$ costs at most
$4+(s-1)/4$. We do not need to improve this
on cycles of large diameter. With powers
at least $5/2$ on every vertex, the surplus
of a cycle is at least $(9s-15)/4$, in
particular $3/4$ at $s=2$ and $3$ at $s=3$.
A leaf gives at least $9/4$. Only one
of the following exceptions can occur.

* On a path-hit $L_i$ we lose at most $1/2$
  on one vertex and there is no further
  physical cost. Hence any nonempty set
  leaves at least $1/4$.
* If $U$ is not consumed, the price of its
  whole complementary list uses at most
  $M^{1/2}$ by Local (1). If consumed
  directly without a distinguished group,
  charge that same worst price once for $U$
  itself. The case without a transported
  equation there still leaves $1/4$.
  With exactly one transported equation
  hit lose a further unit. To leave less
  than $1/4$ we must have just one or
  two two-cycles and no leaf, no further
  local hit and no improved vertex in (2).
  Indeed the worst balance is
  $3r/4-3/2$ with $r=1,2$. An improvement
  by one suffices even at $r=1$.
* A distinguished triple leaves no root
  price by Count (2). A distinguished double
  leaves $M^{3/2}$ after the root sum,
  with a local hit on its last slot paying
  for this if present. If it is unpaid, all
  remaining terminals still have price at
  least $5/2$. For a nonempty set the same
  shortfalls $3r/4-3/2$ are the only cases
  needing an improvement.

In each of the shortfalls $U$ is consumed.
The number $p$ of prescribed centered
coordinates on the complement is odd.
For the direct case count the original odd
number of slots and the $2r$ terminals.
A hit removes a slot and an ordinary
centered direction adds one. A bilinear
brings an even initial count and its one
path hit leaves one slot. There is no
output or mixed scalar among these terminals
and no extra local hit. This gives odd
parity, also for the distinguished double
which starts this count with one slot
remaining. Now Local (1) with $u=0$ pays
$M^{-3/2}$ on the whole list, without
distances from any of the other $B_i$.
Thus the part with further terminals costs
at most $C_\epsilon M^{-1/4+\epsilon}$
after the sums. This estimate includes
a single path and one local direct shift
on a bilinear.

## 4. No further terminal

There are now the scalar pairs and the
possible distinguished cubic of §1 only.
For a double with the remaining slot left
as a prescribed coordinate, Local (1)
applies with $u=0,p=1$. The first bound
pays the entire root price $M^{3/2}$.
In the second bound one still saves
$M^{-1/10}$ after paying that price. For
a double with a local hit the extra power
on an ordinary hit permits dropping that
choice. A triple leaves no root price and
no remaining slot. With no distinguished
occurrence use $p=0$ and the remaining
$u$ as given. Thus every complementary
replacement has the error in (1). Any
ordinary fine half form on paths or
ordinary hit in a two-path bilinear
has a further $M^{-1}$ and may be dropped.
This proves (1) after the fixed-list sums
and choosing smaller losses throughout.

We record a restriction bound for subsequent
use on this **reduced** list. One may impose
a deterministic restriction of fraction $z$
on the distinguished root at fixed kernel
offsets and other positions, with full fine
volume as divisor. The cost before losses
is bounded by $C_\epsilon M^\epsilon z$
apart from arbitrary-power errors. Indeed
the preceding fixed-coordinate bounds
are uniform and the sums over offsets use
the majorants of Count §4. The same bound
applies to the scalar site fractions of §2
with the other positions fixed and in the
corresponding budgets of Projection for a
nested scalar. These assertions use signed
integration of the remaining physical list.
They do not allow arbitrary restrictions
of the physical profile arguments after
applying Local (1).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
