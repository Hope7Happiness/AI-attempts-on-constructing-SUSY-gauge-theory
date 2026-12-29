# The signed local and transported contact formula on a single measured graph

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **89b46fa02ab72db7e5e37073e7f3826b58d9d69f**.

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

* [Paths (1)–(4)](overlap_hybrid_paths_dec28.md)
  **f65cf7258c36c1ef206d1dbb78c54af98e179773**.
* [Amplitudes (1)–(5)](overlap_hybrid_amplitudes_dec28.md)
  **78e74ec49f99385db825301a6f38ec4541dc3b61**.
* [Even (1)–(4)](overlap_hybrid_even_dec28.md)
  **41c05932a0cf7503a6a5499716e6e90a68e082d1**.
* [Equation §§1–2](overlap_local_equation_rows_dec28.md)
  **2ec96b8f9eaacf4e85450352b81b3383e5bb5265**.
* [Six (1)–(4)](overlap_local_equation_six_dec28.md)
  **6935fe8d0bd0b785795ed6de11901e2427cea8b2**.
* [Projection §§1–6](overlap_cubic_projection_dec28.md)
  **4c37fdd332e5340d13ac04b75fa64ee323406e7e**.
* [Count (1)–(5)](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Short §5](overlap_cubic_short_dec28.md)
  **e44c2132bbd31df088fb26b9d04b30f0141cb7b9**.
* [Pairs §§2–4](overlap_measured_contacts_dec27.md)
  **722cd93997c04c61405946de593c9824f0548f09**.
* [Local cubic §§1–4](overlap_local_cubic_rows_dec28.md)
  **79cf508da1577186b163aab2caf39d550ecbc2d9**.
* [Triple (2)–(5)](overlap_ward_contact_triple_dec28.md)
  **dda31d028e02d17063eff537620e3fdbbe68ce2a**.
* [Local triples (1)–(2)](overlap_local_triples_dec28.md)
  **f614de4fa1322d8fe9cbab3db4d566ae9cb9e1ae**.
* [Rays §§1–3](overlap_breaking_rays_contacts_dec28.md)
  **f49dbe7b9e69e638c3c9f44890d7ba02c853df76**.
* [Table §§1,4](overlap_joint_schedule_table_dec26.md)
  **e740066ac9bbe1c41b68ec70286c9397fefc5486**.
* [Nested §§1–2](overlap_measured_nested_dec27.md)
  **907afb36d315d9771b3f07f3d11f3f81864091a0**.
* [Products (1) and §5](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Averages §§1–4](overlap_breaking_multiple_averages_dec28.md)
  **36f952f57394c70196c4a27ee3ffef969b4c123a**.

## 1. The comparison

Use Paths §1, including the smooth local equation profiles,
the unmasked physical rows, the full sources, the $Ca^2$
transported site envelope before the half powers, the
fixed orders, prescribed widths, actual lifts, fixed
selected period $d$ and observing level $t$. Keep the
entire exterior output and the gauge history $A$ there.
Use $a=a_N$, $M=a_0/a$, $y=x_N$, $\beta_N$ of Local
triples §1. The signed measured coefficient is $Y_*$.
Keep $P,B$ as in Paths. Let $E_<,E_\ge,\bar E_<$ be
the smaller and larger gauge factors and the product
of individual unmarked smaller means of Even §1.
Let $H$ be probability product Haar on the fundamental
links with the actual measured map $W$.

Use one left exterior algebra of all external sources.
All expressions use the original permutation to the
given order. Define the following polynomials at this cutoff.

* $S(H)$ is the **exponent** of the path-only comparison
  in Rays §1. It includes each path equation to path
  ordinary entry of Table §1 and the prescribed joint
  births, with their actual normalizations and spin
  transitions. It contains no ordinary fine half form.
* $T$ is the sum of the triple numbers of Equation §1,
  one physical source and three distinct local equation
  sources per monomial. At each unordered choice include
  all slot polarizations exactly once.
* $D(H)$ is the four-source polynomial of §2. It has
  one physical source and three equation sources per
  monomial. Either all three equations are transported,
  or exactly two are transported and one is local.
* $\mathcal V$ is a polynomial of **unmeasured** vector
  measures on $A$. In each coefficient keep every
  original physical row unmodified or assign it one
  local equation. In the latter case insert the on-site
  row $a\mathcal D_N[\mathsf w]$ of Six (1) at this
  occurrence, with the sign and profile of Amplitudes
  §4. There are no other elementary entries in
  $\mathcal V$. Use all labels of the coefficient
  and sum the assignments, taking the unmeasured
  joint marginal on $A$ each time. In particular
  unassigned rows and assigned bilinears are integrated
  **together** in the original law.

Products of the scalar exterior polynomials and $\mathcal V$
use disjoint labels in each summand. The tensor product below
takes the exterior product of their source factors and the
product measure on the two indicated observation spaces.
For each fixed coefficient $I$,
$$
 \boxed{\displaystyle
 \left\|\left[e^{-P}Y_* -
    \bar E_<\,e^{B+T}
     \left\{W_*\big(E_\ge e^{S(H)+D(H)}\,dH\big)
                    \otimes\mathcal V\right\}\right]_I\right\|_{\rm TV}
                  \le C \exp(-c y^{1/40}).}                       \tag{1}
$$
Every occurrence of an exterior connector and every occurrence
of $W$ or a larger gauge factor in the pushforward uses
**one common** Haar configuration. In particular, the two
triple factors for two disjoint occurrences need not have
independent readings. The elementary equation self correction
was made on the original joint list before this comparison.

At the stated widths, coefficientwise, with suprema in $H$,
$$
 \boxed{\begin{aligned}
  |D(H)|&\le C\beta_N^{-1/2},&
  |T|&\le C y^{-1/30},\\
  |B|+|S(H)|&\le C,&
  \|\mathcal V\|_{\rm TV}&\le C_\delta e^{C_\delta y^\delta}
                   \quad(\delta>0).
 \end{aligned}}                                                    \tag{2}
$$
Thus (1) keeps the fully consumed triples even though each
numerical size in the first line tends to zero. There is no
presumed cancellation of the last growth by those numbers.

## 2. The triple polynomial on the exterior links

This definition uses each occurrence in isolation, with
its own tested root sum. Fix three distinct equation labels
of the indicated types and one physical cubic. Use the
ordered, fully shifted cubic of Triple (2), with the
opposite sign on the gauge equation, in the coefficient
order of Paths. In particular retain the two derivative
placements, the original spin and profile tensors and
the sum over all six assignments with exterior signs.
If one label is local, retain the actual local column
at its own slot. The following operation applies to the
two or three transported paths **only**. It includes no
other external data. The resulting coefficients multiplied
by the indicated source monomials make up $D$.

Take the grouped chains through $\lceil\sqrt y\rceil$
blocks and the corresponding relative slot offsets.
For each such term use the following rules from Projection
§§3–5 and Pairs §§3–4, in the common lift. A step retaining
a connector uses its ordered adjoint product on $H$,
with inverse when the orientation requires it. A step
retaining a tail uses the original microscopic link
variable in the local mean. Keep all deterministic
weights and all spin signs in their original places.

1. For trees only, if the least side in fine units is
   below $M^{1/2}$, require all roots equal. View all
   paths at that corner in the largest of the cells.
   Otherwise require the endpoints to belong to the
   same cell of the least side, and retain the actual
   connectors from the different corners to its corner.
   In this common tree use the final common vertex and
   the actual terminal tails from it. Require every
   tail shorter than $h_c=\lceil y^{4/3}\rceil$.
2. For rays only, require a common anchor. Use the
   surviving common-path case of Projection §5 in which all
   agree up to the first terminal stop and any remainder
   is the straight final time piece. Require these
   pieces shorter than $h_c$. This is tested on the
   actual rounded paths, with the same rounding for
   repeated anchors.
3. For four runs only, require equal spatial endpoints
   and stop at the earliest time endpoint. Keep the
   short remaining time pieces, again shorter than
   $h_c$. For six runs only require equal endpoint
   sites and use no remaining tail. In these two cases
   retain only corners agreeing off the first axis in
   the respective reduced orders $(1,2,3,4)$ and
   $(2,3,1,4)$. Use the remaining straight connectors
   on that first axis, to a common corner among these
   corners. The result is unchanged if the common
   corner is changed along the same lifted line.
4. Use zero when the requirements fail or in a mixture
   of path types. In the retained cases insert the
   invariant projection at the common part. For two
   paths its incoming and outgoing tensors are the
   two color metrics with total divisor three. For
   three they are the two alternating volume tensors
   with total divisor six. Use the transported labels
   in the same order on both tensors. Thus the
   order-two projection includes a metric with two
   free incoming indices even when the common part has
   length zero and it was a rotation at the root
   that supplied this projection.
5. The outgoing tensor, tails, microscopic kernel and
   any local column, contracted at their incident
   slots, are a gauge singlet. Replace this local
   expression by its actual unmarked vacuum number.
   Keep the incoming tensor with the retained
   connectors. Contract the original indices and
   sum the site and kernel choices.

In step 3 the common corner prescription follows by
factoring the paths to the same point on the straight
line, with inverse segments allowed. Orthogonality or
preservation of oriented volume erases the segment
common to all factors. Likewise the common tree and
ray parts have canceled in the projected tensors.
This definition is a numerical prescription even
on geometries excluded in proving the comparison.
It has no test for interference with another occurrence,
a gauge stencil, a fixed observation or a scalar pair.

## 3. Projecting simultaneously

Apply Paths (1) and use $\mathcal H_3$. At a fixed
assignment take out the local numbers $T$ and keep $V$
of Even §1 for the unaffected physical and new on-site
rows. The remaining integrations contain the path to
path scalar factor and each designated cubic with either
a centered letter or three shifts. The latter shifts
can include one local equation label. These are
exactly the path-hit choices of Even §1.

First work with the longer truncations of Paths §2.
At fixed relative offsets use the restricted estimate
of Paths §5 to delete all exceptional position sets of
Projection. Use the union over every possible intermediate
list of the bounded number of replacements, including
possible retained connectors and local tails. An
exclusion in one root has conditional fraction at most
$C y^C M^{-1/4}$ at the other fixed data by Projection
§§2–5. This includes the tests of both faces of **each**
intermediate ternary subcell used there. For a scalar
site use the estimates of Projection §3 and the site
budgets in Count §4. In particular a ray costs at most
$C y^C\lceil a^{-1/4}\rceil$ ends per walk. No
unrestricted bilinear root is added to a forbidden set.
The remaining physical and on-site sums are already
inside the signed restricted estimate. The total cost
is at most $C M^{-1/5}$, decreasing the allowable losses.
The path ordinary fine half form has a full extra power
in Paths §5.

Apply Projection §§3–6 on these geometries.

* Every scalar entry becomes its ordered path comparison,
  including the joint birth. For a smaller nested side
  below the auxiliary grid $h'$ of Projection §1 first
  retain just equal roots. Noncoincident smaller roots
  are addressed below. These operations include the
  mixed grid and ray comparisons of Rays §3.
* At each designated cubic the unexposed-root argument
  or the common-stretch projection gives the invariant
  tensor on its actual number of paths. In the two-path
  case a third local shift has a fixed Borel stencil,
  transforming just as the filled slot. It supplies no
  endpoint, and its links fit inside the kernel region.
  Thus Local cubic §3 applies. In the tree case a small
  root that occurs only once is killed by rotation.
  When two close paths have one common small root and
  the third is exposed, the annular stretch of Projection
  §3 kills the third. On larger nested sides the
  small-cell face test assures the common-cell rule of
  §2 above. The surviving rays and extra grids have
  exactly the coincidences of Projection §§4–5 or
  Pairs §§3–4 for two paths. In particular two uses
  of a free stretch on the incoming side of a projected
  three-path tensor give zero when only two paths use
  that stretch. The averaged metric contracts two
  indices of the alternating tensor. This matters for
  different corners on the reduced order.
* All these rotations preserve $V$, including each
  two-letter row. In the arbitrary-power errors for the
  stretch argument one may expand its positions and
  avoid the bounded windows as in Even §2. After
  contraction, each local factor is a singlet with
  its slot if present. The remaining connectors are
  on the $h'$ grid. Use Projection §6 with all larger
  gauges and $W$ in the same test. It gives the common
  exterior Haar integral with the original smaller
  gauge windows and $V$ still inside. No individual
  exterior expectation has been factored out.

Use Even (2) to remove the longer chains and the
intermediate tails. On the rest, Even (3) removes all
terms with any residual slot at a designated cubic and
replaces the fully shifted local singlets by their
unmarked means. The input to that estimate retains the
exclusions with the smaller windows. Thus the remaining
prescription, still on the good placements, has precisely
the triple data of §2, the site coefficients of $S$ with
the indicated small-root restriction, and the marginal
of $V$ with the smaller gauge windows still present.
All errors so far fit (1) by Amplitudes §1, with an
exponent strictly smaller than $1/40$ in the growth bounds.

## 4. Removing the auxiliary exclusions

The scalar and fully consumed formulas no longer have
an unpaid root power. For a triple with a fixed assignment
of equation labels the absolute sum over relative offsets
at a given root costs $C a^4\beta_N^{-1/2}$
by Triple (2)–(5). With a local stencil take the
unmarked mean of its norm against the bounded divided
kernel and unitary tails. Cauchy–Schwarz with Table §4
bounds this by a constant, uniformly even at coincident
slots. The incoming invariant tensors and the exterior
connectors have bounded norm. For the all-local number
$T$ use the three actual offsets and Hölder with Local
triples (2) as in Local cubic §4. This gives the first
line of (2), with the respective sitewise factors $a^4$
before summation. The path scalar budgets at the
prescribed widths, and the local pair second moments
of Table §4, give the other scalar bounds. The last
estimate in (2) is Even §2 on each assignment.

At fixed smaller sites the remaining coefficient has
cost $D_\delta$ by Even §2, allowing also the polynomial
window envelopes. Restore the same root fractions of
Projection on the numerical expression at cost
$C_\epsilon M^{-1/4+\epsilon}$. Reintroduce the placements
with the formulas of §2 only, including the possibility
of value zero. No long or discarded tail is restored.
All restrictions testing interference with another group
or the smaller gauges have gone. This use of the
conditional fractions also applies to the complements
of the small-root exposure tests where a rotation
was used for a projection. The invariant tensor in §2
has no dependence on the choice of the working segment
or of this rotation. Equality of the small tree roots
in a surviving triple is an internal condition.

For precision about the scalar restriction below $h'$,
restore the full comparison entries **in the exterior
Haar integral**. If the two nested corners differ
and the lesser side is below $h'$, rotate at the
smaller corner. It must be an exposed end of another
factor for a nonzero integral. Otherwise its single
adjoint has zero integral. This argument applies to the
actual birth connector as well. The scalar choice for
this pair has at most $C y^C (h')^4$ fine sites per
fixed candidate end, since the terminal site belongs
to the smaller cell. With the other data fixed, the
number of ends is at most $C y^C(1+\lceil a^{-1/4}\rceil)$,
including the other retained connectors and the observed
graph. The bound of Projection §3 therefore gives a
cost $C y^C a^{15/4}(h')^4$ in the scalar envelope.
Use the same test when several such entries are being
restored, fixing the other entries before applying it.
$h'$ is polynomial in $y$ for this finite list. The
smaller unmarked windows are on the original integration
and do not supply any exterior ends.

The unrestricted local means and exterior factors are
independent of the smaller site indices. Sum the smaller
averages on their common signed marginal and apply the
second estimate of Even (1). For assignments with no
designated cubic use the scalar comparison of Rays §3
directly, with the same unshifted $V$. Its exceptional
fractions use the fixed-window bound in Even §2, its
stretch errors allow the full position expansion, and
the first line of Even (1) gives the same comparison.
This case includes the empty physical list. The original
gauges, $B$ and $T$ now have bounded coefficient costs.
All errors fit $C e^{-c y^{1/40}}$ with a decreased $c>0$.

## 5. Recombination and scope

Each surviving physical label is used once. It belongs
to $T$, to $D$, to a single bilinear response in
$\mathcal V$ or to an unhit row there. Every other local
equation is in $B$, and the remaining transported labels
are in $S$. All scalar monomials are even in external
labels. For any fixed disjoint choice the orders of
their insertion cancel the factorial in the exponential.
The coefficient on a cubic is already the full slot
permutation sum of Triple, so no new division by $3!$
is made. The common shuffle in Paths applies also to a
product of several triples. This proves (1).

In particular if the actual reference vectors in these
single responses stay bounded at fixed $d$, the terms
with $D$ or $T$ can be omitted at total error
$C(y^{-1/30}+\beta_N^{-1/2})$ by Products §5 and (2).
In that case one may also replace $B$ by the limiting
local matrix prescription of Table at cost $C y^{-1/60}$.
Neither simplification is made for an arbitrary local
frame in (1). The triple rules in (1) are cutoff
coefficients with a vanishing physical neighborhood for
their **local** part. Exterior connectors can have
positive physical length. There is no assertion that
the unsubtracted coefficient has a limit, or that every
single response has been calibrated. No change of grade.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
