# A common gauge average for the original coincident physical product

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

* [Registry §1](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Numbers §2](overlap_collision_numbers_dec28.md)
  **14a67341612bd4fc85a2af28399f8f97ed5a08b6**.
* [Components (1)–(3)](overlap_collision_components_dec28.md)
  **c697c894154226ce3ce0fb7cf79ad6b6e4ef0ced**.
* [Parity (4)](overlap_collision_parity_dec28.md)
  **be7104b94ba2f0e395163d7a4281e9b13b0cdd86**.
* [Column §§2–3](overlap_collision_column_dec28.md)
  **8b53a6305e4ed052d2781c6b56e5a587eae67f4f**.
* [Local §1](overlap_collision_local_dec28.md)
  **a3fd7fa824880797a5f6365857712b812c2504fe**.
* [Even §§1–3](overlap_hybrid_even_dec28.md)
  **41c05932a0cf7503a6a5499716e6e90a68e082d1**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Averages (1)–(3) and §4](overlap_breaking_multiple_averages_dec28.md)
  **36f952f57394c70196c4a27ee3ffef969b4c123a**.
* [Grid (6)](overlap_reconstruction_averages_dec27.md)
  **1f1bea2ee7e6304f2bd9331ce4772bb3f89e8c82**.
* [Gauge (1)–(2)](overlap_reconstruction_gauge_dec27.md)
  **fb0e5f8981cf2e1048ae598790fa05f0cf3d3c9a**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.

## 1. Physical products next to the averages

Let $V$ be the physical coefficient of Local §1,
with no prescribed extra centered letters or output
multiplications. Take the original smooth profiles and
allow all coincidences. Use the gauge measurements and
multipliers of Averages §1, writing $E_<,E_\ge$ for
the two width classes, $\bar E_<$ for the product of
the unmarked means and $P_{\rm g}$ for the fixed
elementary comparison multiplier there. As in Even §1
one can include the additional singlet averages in
Averages (2). Let $\nu(V)$ denote the original
unmeasured coefficient on the centered output and
history $A$. Subscripts $W$ retain the indicated
graph. Then at fixed $t,d$,
$$
 \boxed{\begin{aligned}
 \|\nu(V;E_<)-\bar E_<\,\nu(V)\|_{\rm TV}
    &\le C e^{-c y^{1/40}},\\
 \|\nu_W(V;P_{\rm g} E_< E_\ge)-
       \bar E_< W_*(P_{\rm g}E_\ge\,dH)\otimes\nu(V)\|_{\rm TV}
    &\le C e^{-c y^{1/40}} .
 \end{aligned}}                                                    \tag{1}
$$
The Haar variables in this formula use the
original fundamental links and all repetitions.
The result includes the full fixed observation,
arbitrary allowed widths with the specified gaps,
fixed orders and the comparison budgets of Grid.
In particular it has no smallness assumption on the
physical distance from an averaging site to a
bilinear or to $U$. These are bounds on
multipliers. No transported *fermion* is replaced
by (1) alone.

## 2. A single centered average

First work with $e^{-C_B}$, restoring
$e^{C_B-d_B}$ on the original profiles afterwards.
Telescope $E_<-\bar E_<$ one factor at a time.
Call that factor $Y$ and its own unmarked vacuum
mean $m$. Other factors can be fixed at their
respective sites, paying their absolute budgets.
Use the same sites also when the factor is a
number. In estimating $Y-m$ use the observations
at the sites of $Y$ as windows on **both** sides
of this difference. Include the window even in
the term with the site mean.

For clarity choose $l$ first reaching
$m_l\ge \exp(y^{1/40})$. The averaging center
can be a point of the admissible subgrid.
Use one enclosing window about the center with
the polynomial radius of the entire fixed stencil
at its width. This also encloses an allowed
short walk or thickening. On levels $s\le l$
choose the ancestor by the cell at $l$, with
a fixed extra margin in addition to the uniform
polynomial envelope. Make the remaining
choices as in Column §2. Thus decisions through
$l$ use only that cell, even when the shape of
the stencil or the walk depends on the site.
The held factors themselves keep their true
links. Use the same common history on
each side of the telescoping difference.

When any release or terminal level is greater
than $l$, Parity (4) and Components (2)–(3)
at fixed averaging sites give a total price
at most
$$
     C(1+y)^C\exp(C y^{1/100})\, m_l^{-4/5}                         \tag{2}
$$
after the sums, allowing a fixed positive
fraction of the surplus in $9/10$ for all
small losses. In fact at least one label,
even if used in a numerical coefficient,
has its scale above $m_l$. All other scale
powers after the charge estimate are
nonpositive. The same price holds for the
mean term with identical decisions. Any
additional cost $\exp(C_\delta y^\delta)$
of a fixed number of coordinates of Even
is harmless for $\delta<1/100$. No term
$M^\epsilon$ is absorbed in this estimate.

On all other terms fix the level-$l$ cell.
There are at most $C_d m_l^4$ choices. Every
flag and action, including the groupings of
intermediate bumps and all numerical terms,
now has the same rule for the entire cell.
Thus we can first sum the centered weight on
this cell, with the **corresponding restricted
mean**. This is a deterministic restriction
of an average as allowed in Averages §2.
Linearity in the other localized tests
remains in force.

Use the spare $2^{-k}$ of Cuts (4) at total
regular degree $k>y^{1/20}$. Its tail beats
the cell count and the record and coefficient
costs as in (2). On lower degrees apply
Averages (3) at the finest acting level.
All action levels are at most $l$ and have
$m_s\le\exp(y^{1/20})$ eventually. To check
this step, move surviving centered lists to
the finest level after the ordered reductions.
Within one level no separation is needed.
The total count of choices, projections,
substitutions and kernels in that estimate
costs at most $\exp(C y^{1/10})$. The
coefficient bound for a fixed record is
taken outside the absolute integral as in
Even §3. In passing to (3) of Averages drop
inspection indicators only after fixing the
summed row and taking absolute values. For
a numerical action with no surviving slot
use Gauge (2) on the empty list. Thus the
monomial price in the absolute integral is
at most $C\exp(-c y^{1/5}\log y)$ before
the other coefficients.

Interpolate this monomial estimate by the
geometric mean with the unselected block
bound of Cuts (4), using the same actions
on both sides. The latter can charge the
restricted centered weights by their absolute
budgets. This keeps $e^{-\mathcal S}$,
paying the descendant count in Components (3).
For the slot costs, a bounded loss per slot or
a fixed power of $y$ per slot on these degrees
is covered by $\exp(C y^{1/10})$ as there.
Charge each coefficient once. In particular
even using $m_l^{1/2}$ for a possible odd
component and bounding the remaining bilinear
powers by one, Components (2) costs at most
$\exp(C y^{1/40})$ up to powers of $y$ and the
separate slowly growing coordinate factors.
The remaining cell and record counts fit this
allowance as well. This proves the first line
of (1), using (2) for the preceding terms and
Numbers §2 on the full original smooth tests.

## 3. The shared graph

Use the restoration of Averages §4 at fixed
positions of the small averages. It remains
applicable here for two reasons.

* At fixed order the original microscopic
  integrands and their scalar operations have
  at most a polynomial cost in $M$ upon
  expansion for the working-bond errors,
  as in Components §2. The additional finite
  stencils, including the compact position
  on a diagonal, can be avoided in allocating
  the stretches. Their profiles carry the
  original derivatives.
* The physical monomials are singlets, also
  on a coinciding product with several uses of
  one link. They introduce no further open end
  in a rotation. Thus the repetitions and
  connectors in Grid (6) are exactly those
  of the specified multipliers. Numerical
  operations leave the same graph on
  their complements.

This gives the common Haar image times
$\nu(V;E_<)$ up to the arbitrary-power
error of Grid. The polynomial budgets of
the connector expansions are absorbed by
the first line. The second line of (1)
follows. In particular shared connectors
are integrated together even if some of the
other physical arguments have coincided.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
