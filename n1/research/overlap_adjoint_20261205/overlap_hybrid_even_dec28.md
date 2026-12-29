# The gauge averages and the simultaneous cubic bounds with even physical rows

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
* [Averages (1)–(4)](overlap_breaking_multiple_averages_dec28.md)
  **36f952f57394c70196c4a27ee3ffef969b4c123a**.
* [Rows §§1–4](overlap_breaking_multiple_release_dec28.md)
  **b6a87af824408c37ca3ca3f570dda2d7204a3a8f**.
* [Equation §4](overlap_local_equation_rows_dec28.md)
  **2ec96b8f9eaacf4e85450352b81b3383e5bb5265**.
* [Action (1)–(7)](overlap_reconstruction_release_dec27.md)
  **11b7924b4e19107648f7b350fa9fd15cd46f6103**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Frames (1)–(2)](overlap_breaking_multiple_sites_dec28.md)
  **75387e15416917a6020e86a828ced895a453cea2**.
* [Transport (1)](overlap_breaking_rays_graph_dec28.md)
  **ff60536f019acea0e09020f47f0f534009ff0869**.
* [Projection §§1–6](overlap_cubic_projection_dec28.md)
  **4c37fdd332e5340d13ac04b75fa64ee323406e7e**.
* [Passage (1)–(7)](overlap_cubic_passage_dec28.md)
  **af52ab3b401a56e53af33e5457dde214489bd8ca**.
* [Orbit (1)–(3)](overlap_cubic_orbit_dec28.md)
  **b17b16feab336ea2023bc5fdf9f78f0fa0f3100e**.
* [Short (1)–(4)](overlap_cubic_short_dec28.md)
  **e44c2132bbd31df088fb26b9d04b30f0141cb7b9**.
* [Local cubic §§3–4](overlap_local_cubic_rows_dec28.md)
  **79cf508da1577186b163aab2caf39d550ecbc2d9**.
* [Grid (6)](overlap_reconstruction_averages_dec27.md)
  **1f1bea2ee7e6304f2bd9331ce4772bb3f89e8c82**.
* [Gauge (2)](overlap_reconstruction_gauge_dec27.md)
  **fb0e5f8981cf2e1048ae598790fa05f0cf3d3c9a**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Products (1) and §5](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Bilinear (1)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.

## 1. Extra rows

Use the measured space of Paths §1 with fixed $t,d$ and
the separated physical list $U$ on smooth profiles. For this
calculation adjoin a fixed number of the six on-site bilinears
of Amplitudes §4 in the **remaining centered word**, at
microscopic start. Use their actual normalizations and signed
coefficient convention. They receive no further direct
shifts in this calculation. Each bilinear support has a fixed
positive physical margin to all other physical supports,
including the other bilinears. There is no distance condition
from the gauge averages, graph or fixed gauge windows. Denote
the enlarged list by $V$ and its marginal on the full output
and history $A$ by $\nu(V)$. A prescribed bilinear coefficient
may cost $D_\delta=C_\delta\exp(C_\delta y^\delta)$ for
every $\delta>0$, as in Amplitudes. Use $a=a_N$, $M=a_0/a$,
$m_s=a_0/a_s$, $y=x_N$.

**Gauge comparison.** Use $P_{\rm g},E_<,E_\ge,\bar E_<,H$
of Averages §1, with $P_{\rm g}$ denoting the comparison
multiplier there, unrelated to the numerical physical pairs
of Paths. Then
$$
 \boxed{\begin{aligned}
 \big\|\nu_W(V;P_{\rm g}E_<E_\ge)-
       \bar E_< W_*(P_{\rm g} E_\ge\,dH)\otimes\nu(V)\big\|_{\rm TV}
                     &\le C e^{-c y^{1/40}},\\
 \big\|\nu(V;E_<)-\bar E_<\nu(V)\big\|_{\rm TV}
                     &\le C e^{-c y^{1/40}} .
 \end{aligned}}                                                    \tag{1}
$$
The second estimate allows the additional short singlet
averages of Averages (2). Keep its weight, width and
multiplicity conditions.

**Cubic comparison.** In the reductions of Projection §1,
use $V$ for the remaining physical rows. Every hit region
has the original positive physical margin to $V$. Use two
or three transported equation hits at each of the designated
cubics, allowing one extra local equation hit at a two-path
cubic. Let $p$ count cubics with one letter left. Thus there
are no shifts on the rows of $V$, and all the other path
variables are in scalar pairs. Retain the fixed-site exclusions
of Projection and the original coefficient budgets of Paths.
The part with a chain longer than $\lceil\sqrt y\rceil$
at a hit, or a surviving tree tail of length at least
$\lceil y^{4/3}\rceil$ at shorter chains, has, after summing
the roots and placements, the bound
$$
             \boxed{\|\nu_{\rm long}\|_{\rm TV}
                                  \le C e^{-c y^{1/20}}.}          \tag{2}
$$
On the short part, discard terms with $p>0$. For $p=0$
replace the local singlets by the product of their individual
unmarked means, **before** integrating the remaining
coefficient with the small gauge windows. For this step
at $p=0$ require at least one hit. The errors after summing,
with all original prices restored, are at most
$$
       \boxed{\displaystyle C_\epsilon
       \begin{cases}
           M^{-p/4+\epsilon} & p>0,\\
           M^{-3/2+\epsilon} & p=0 .
       \end{cases}}                                                \tag{3}
$$
Here (3) estimates just this step on the stated good
placements. It does not include the cost of the earlier
geometric exclusions, restoring those exclusions, or
the gauge comparison (1).

## 2. Common release estimate

We use only the on-site bilinears after the replacement
in Paths (1). An estimate of $C_\epsilon M^\epsilon$ on
the other rows could invalidate both (1) and (2).

Use the first eligible sites and inspections of Rows §§2–3
for **every** row of $V$. With the same truncations the
physical summations may be expanded in the arbitrary-power
errors. A new raw row at a site adds two bounded letters
and price $D_\delta M^{-1}$, and is a singlet. It obeys
the same comparisons on working intervals and rotations
as an old row, preserving the full output in Frames and
Transport. At a success use the **sum** of its projected
regular increment and remaining numerical coefficient
as in Equation §4. The cut is taken on a full set of
descendants of its site. The numerical term can carry its
original dummy site in the partition. Mixed extractions
and long exceptional supports are estimated as in Rows §3
since all these supports obey the same eligibility distances.
A terminal bilinear is the original fine pair. All comparisons
are made on the signed histories before the absolute integral.

Let $r_0$ first satisfy $m_{r_0}\ge\exp(y^{1/100})$
and $\mathcal S$ be the failure sum of Rows §4 with one
demand per failed level, omitting all new action levels.
On short displacements select every separated untouched
odd physical block, including a last leaf. Use every
bilinear action unselected. Apply the monomial estimates
of Cuts (4) with the actual cover reserves and the slot
weights $h_s$. The extra rows are a fixed physical
distance from selected blocks, and are themselves
separated. The regular, terminal and numerical estimates
of Amplitudes (2) pay the action weights at each such
site, with no need for a parity gain on an even block.
For the other rows use Action (2). Thus when no additional
fine fermions are present the bound at the fixed sites
of release or termination is
$$
 D_\delta e^{-2\mathcal S}
   \prod_{\text{odd rows}}m_{r_0}^{7/5}m_s^{-9/10}
   \prod_{\text{bilinears}}m_s^{-1}.                              \tag{4}
$$
Here $s$ is the row's own final level. One can keep the
factor $2^{-k}$ for total regular degree $k$. Use a
separate cost of arbitrary-power errors for discarded
large displacements as in Cuts. Numerical terms have
degree zero. All first-site counts and descendant factors
of Rows (2)–(4) apply also to a row with a numerical
term, as these estimates used only the number of roots.
In particular with a common eligibility threshold
$m_s\ge\exp(y^\tau)$ and the corresponding $r_0$
for charge, choosing $0<\tau<\delta$ gives the fixed
window estimate $D_\delta$ with no prescribed fermions.
The same bound holds for $\nu(V)$. For bounded reference
vectors the latter marginal is uniformly bounded even
without $D_\delta$ by Products §5 since the separated bilinears
are physical singleton fields of Bilinear (1). This
last bound does not apply to arbitrary growing vectors.

## 3. The average at a moving site

For (1) use Averages §§2–3 with this enlarged list.
Telescope a centered small average $Y-\mathbb E_0Y$.
Partition its sites by a small fixed neighborhood of
one physical support, or the complement. For a possible
near row of either kind use first eligibility starting
at $m_r\ge\exp(y^{1/40})$. For all others start at $r_0$.
Their first choices are independent of the site of $Y$.
Use all window and average positions before making any
release.

When the near row has first eligibility strictly later
than its threshold level, or is never eligible, its
possible first sites at each fixed site of $Y$ cost a
polynomial by Rows (2). Its factor in (4) gives at least
$\exp(-9y^{1/40}/10)$ in decay apart from
$\exp(C y^{1/100})$. For a bilinear the exponent $-1$
suffices even on a number. Apply this estimate at fixed
sites of $Y$, also on each site mean with the same
indicators. For the other cases the full first-site
cost is at most $C y^C\exp(4y^{1/40}+C y^{1/100})$ by
Averages (4). Keep the condition on this first decision
in the deterministic weights of the centered average,
including its mean. At fixed choices all subsequent
inspected ancestors and coefficients, even the remaining
number of a bilinear, are independent of its summation
index. One can sum the centered average before variation.

If any final level has $m_s>\exp(y^{1/20})$, (4) beats
the entire first-site cost. This includes every terminal
leaf. The same holds at total degree $k>y^{1/20}$ by
the factor $2^{-k}$. On the remaining monomials use
Averages (3). Its proof first reorders the actions and
transports the centered lists to the finest acting level.
It uses the total degree only. A bilinear action has
the same kernel sums, and the numerical term adds no
coordinate. All their coefficients are charged by
suprema after the monomial estimate. With no surviving
action use Gauge (2) on the empty list. The geometric
mean with Cuts keeps $e^{-\mathcal S}$, pays every
descendant sum and gives $m_s^{-1/5}$ up to the common
$m_{r_0}$ factors for an odd row. A bilinear retains
$m_s^{-1}$, because the coefficient is charged **once
after** interpolating the two monomial bounds. Its
projection requires no charge gain. The square root
of the decay of Averages (3) pays for all first
choices and the remaining $D_\delta$ costs. Taking
$\delta<1/100$ proves the second line of (1).

Restore the graph by Averages §4 and Grid (6), including
the same fundamental variables for repeated products.
The new rows are singlets under the restricted rotations
and contribute at most a fixed power of $M$ when fully
expanded in the working-bond errors. All comparison
multipliers have the same geometry and budgets. This
gives the first line with the original probability
Haar law.

## 4. Long chains and the intermediate tails

At each designated cubic use the projected singlet of
Projection, allowing the extra local stencil exactly
as in Local cubic §§3–4. Its envelope is polynomial
in $1+y$. The short displacements of that stencil
are part of its own translated cluster. The other
physical supports have a fixed margin to the enlarged
translation regions. At fixed first and final sites
of $V$, **all** the pure actions, scalar terms,
inspections and failure demands in §2 are independent
of these translations. Their local supports have the
fixed margin to the translated regions. Use the common
threshold $r_0$ for this calculation.

Before charging the coefficients, use Orbit (1)
on the action monomials in place of Cuts. Allow the
bounded leaf lists and select just the odd rows.
The separated bilinears are permitted unselected
blocks in Orbit (1). Thus Passage (2) has its factor
$(m_{r_0}/m_s)^{7/5}$ only for selected blocks,
and it retains $M^{-3p/2}$ in the sum with divisor
$V_N^r$ for $r$ designated roots, $V_N=(d/a)^4$.
The selection of odd translations is unchanged.
Numerical terms have no actions. Restoring the
coefficients gives (4) times
$M^{-3p/2}\exp(C y^{1/100})$ before descendant
counts. The long chain estimate of Passage §2
uses just this bound times the summable kernel
tail $C e^{-c\sqrt y}$. For shorter chains use
the same bound if a level has $m_s>\exp(y^{1/20})$
or total degree exceeds $y^{1/20}$. This again
includes terminal and numerical choices. The
root sums of Paths (4) cost $M^{3p/2}$ in total
up to polynomial factors and $D_\delta$.

For the other monomials use Passage §§3–5 on
the branch read once. Keep the local stencil
inside the excluded balls of the prescribed hit
neighborhood, as in Local cubic §4. The first-bond
variations fix the first output and later draws.
Every coefficient of a successful bilinear, including
its numerical term, is fixed in these variations.
The induced inspection data are fixed as well.
Transport to the finest level among the chosen
successes costs at most $\exp(C y^{1/10})$ in
the restricted degree range, by Passage §5. For
this choice of level include a successful site
even if its action is constant or numerical, so
that all inspections are on this or coarser levels.
If the whole list $V$ is empty use the empty test
in that argument. The new actions have the same
separation from fine hit slots for the reordering,
and only the number of coordinates enters Orbit
(2)–(3) at the common level. Thus Passage (7)
keeps the complete $M^{-3p/2}$ on this sum of
moduli of integrals. Its geometric mean with the
first estimate of this section pays the descendants
as in §3. The odd rows cost $m_s^{-1/5}$ after
their coefficient, the even rows $m_s^{-1}$.
All actions use the same histories in both bounds.
The grouped kernel sums, the polynomial losses
and $D_\delta$ for $\delta<1/100$ fit the remaining
decay of Passage. This proves (2).

## 5. Short clusters

Use Short §§2–4 at the stated good placements, with
the first push for a local stencil proved in Local
cubic §4. The pure singlet estimates of Short (3)–(4)
are unchanged since other physical supports lie
outside the enlarged clusters. Their new regular
actions have disjoint supports to the precision of
the retained displacements. The comparisons at
levels with $M^{1/2}\le M/m_s\le M^{3/5}$ omit
only finitely many extra success levels from
$\mathcal S$. Keep the bilinear sites and indicators
in (4) also when a singlet is evaluated as its
unmarked mean. Their actual linear scalar terms
are still independent of the translated hit positions.
Use Cuts on both sets of unselected blocks and
retain the selected odd physical rows. Summing (4)
costs at most $C_\epsilon M^\epsilon$. The price for
each one-letter action, after removing the original
site powers, is at most $M^{-7/4+\epsilon}$
by Short (3). With none of these letters, after
subtracting the product of means at least one
remaining action or discrepancy costs
$M^{-3/2+\epsilon}$ by Short (3)–(4). Restoring
the root sums $M^{3p/2}$ with their envelopes proves
(3) after decreasing the losses. This last use
of subpowers is against a strict power of $M$.

These statements do not discard a fully consumed
triple, and they do not treat a bilinear as an
elementary vertex to be shifted again.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
