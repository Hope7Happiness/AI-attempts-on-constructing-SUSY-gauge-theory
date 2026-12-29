# The two individual current contacts on the entire retained output

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, author, 29 December 2026 UTC.
Input [e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb).

[Tree (1)–(8)](overlap_tree_compensation_dec29.md) holds on the
full retained history and exterior vector, with arbitrary joint
bounded observations on the fixed graph. The same cutoff estimates
hold on the grid of first physical width at least $y^{-3}$ with
the fixed polygons, **without** the pointwise restriction in Tree (2).
A single observation can use both a measured color frame and the
retained one. The two factors in the comparison below are measures
before such a joint test.

Keep the massless SU(2) adjoint Majorana half-overlap, positive
exponent, one fixed orientation and smooth collar, trivial imposed
center, angle zero, periodic links, four antiperiodic spin axes,
all saturations and one signed vacuum division. Use the common
trajectory, hypotheses, tests and units of Tree, including
[November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
§§7–16 and 118–120, blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use Proposition 118.6 and Lemma 118.7 on pp. 954–955 with every
shared variable kept in the product. The open-adjoint estimate uses
(13.7)–(13.11) on pp. 164–165. All conclusions below are conditional
on the cited estimates in their stated regimes.

## 1. The comparison

At fixed selected period $d$ and sufficiently late fixed level
$t$ take the full history $A$ from $t$ down and the exterior
output of [Variation (1)](overlap_joint_schedule_variation_dec26.md).
Use all of [Tree §1](overlap_tree_compensation_dec29.md) in its
fixed-graph version, with $a=a_N$, $y=x_N$. In particular the
ordinary and equation trees use their full square budgets down
to $h=1$. The four- and six-run extras have sides at least
$H_N$ of [Means (5)](overlap_shrinking_means_dec29.md). All
clovers are six-run. Keep the actual output terms, the one
combined correction, each noisy birth on its true prefix, both
velocity endpoints and the incident removals of
[Shift (1)–(6)](overlap_marked_shift_dec29.md). Take as measured
graph $W$ the one of [Graph §1](overlap_microscopic_marks_graph_dec26.md)
or its projection to $W_0$. Its moving grid has ternary side
$h_0$ with $y^{-3}\le a h_0<3y^{-3}$. Fixed polygons use the
prescribed subdivisions and ties. No other microscopic edges are
exposed in this statement.

Use $\nu$ of [Decay §1](overlap_frame_decay_dec29.md) for the
unmarked output measure. In the unvaried pairing rule and active
pairings $\mathsf P_{ij}$ of Tree §3 make the following changes.

* Omit the unmarked output, keep all lifts and discrete weights,
  and read the entire product on **one** fine product Haar law,
  projecting to $W$. In particular a connector meets the same
  links as every other occurrence. Replace each gauge average
  of resolution below $h_0$ by its own actual vacuum mean,
  retaining the others on those Haar links.
* Keep the actual unmarked clover means for the passive pairs.
  Use the same field signs and mixed incidence as Tree. Denote
  the resulting measured coefficients by $\mathfrak m_N$
  and $\mathfrak p_{ij,N}$, respectively.

For the unvaried measure $\mu_N$ and the actual individual
gauge and gluino operations $\mathcal G_i^0,\mathcal L_j^0$
of Tree (6), use $d_N=g\sqrt a Z_N/(h_Nt_N)$ with the bare
coupling and the original slot, connection and current weights.
Then with $G,\kappa$ the two integrals of
[Compensation §2](overlap_equation_compensation_dec29.md),
$$
 \begin{aligned}
 \|\mu_N-\mathfrak m_N\otimes\nu\|_{\rm TV}
       &\le C_{t,d}y^{-1/60},\\
 \left\|\mathcal G_i^0-
    d_N G\!\sum_{\substack{j\\\mathrm{ordinary}}}
         \mathfrak p_{ij,N}\otimes\nu\right\|_{\rm TV}
       &\le C_{t,d}y^{-1/60},\\
 \left\|\mathcal L_j^0+
   2d_N\kappa\!\sum_{\substack{i\\\mathrm{clovers}}}
         \mathfrak p_{ij,N}\otimes\nu\right\|_{\rm TV}
       &\le C_{t,d}y^{-1/60}.
 \end{aligned}                                                     \tag{1}
$$
Every separate retained transporter tangent is bounded by
$C_{t,d}y^{-2/5}$ in the same norm. The constants may depend
on degree, fixed geometry and test bounds. The variation is
the full coefficient variation with Hilbert norm. No invariant
projection occurs on either side.

## 2. From the original integrand to the pairings

First leave the pairings and the unmarked output together on
the original histories as in [Estimates §§1–5](overlap_tree_estimates_dec29.md).
Here are the changes required to its proof.

* All fixed-site estimates of Variation (1), (7), the full vector
  passage of [Source §2](overlap_coincident_marks_source_dec26.md)
  and [Passage (4)–(7)](overlap_joint_schedule_passage_dec26.md)
  precede the projection. [Clover (3)–(5)](overlap_marked_clover_dec29.md)
  uses the undivided fine equation and the incident output
  column. Its error is likewise before the projection. For a
  through-interval or conjugation test retain the original
  slots and first windows and use the replacements on that
  unprojected vector. The moment calculation on the scalar
  clover leaves in Means is already on the norm measure.
* The singleton rotation in
  [Marks §1](overlap_shrinking_marks_dec29.md) is permitted away
  from the embedded sites of $t$. Add these finitely many sites
  both to the exposed endpoints and to the fixed witnesses for
  [Endpoint §2](overlap_measured_endpoints_dec27.md). Thus when
  a short path lacks a witness its root can still be rotated.
  At longer paths the argument uses just the free stretches.
  This gives the same costs with $O_{t,d}((1+y)^{12})$ possible
  singleton ends. In particular all the estimates with a
  positive spacing power, a fixed inverse power of $H_N$ or
  an arbitrarily high inverse power of $y$ sum with this
  change. At the surviving paired sites use the two bounds
  of Estimates (6). The first uses no singleton test, and
  in the second the additional ends cost a polynomial before
  summation in the width offsets. Thus the loss there is
  still logarithmic to a fixed power.
* The outstanding case is an unmatched ordinary tree below
  $K=H_N^{1/4}$ with one variation. First apply Estimates §4
  through the clover pairs, fixing the unmatched site. Do
  not use Tree (2). For $y^{100}<h<K$, the proof of
  [Singleton §1](overlap_tree_singleton_dec29.md) now gives
  $C_{t,d}(1+y)^{60}/h$ in place of its power 40, before
  the remaining bounded factors and the flag estimate.
  Indeed the number of fixed ends is at most $C(1+y)^{12}$
  after removing nonaxial representatives. There are at most
  $C(1+y)^{36}$ sites near these or the other run ends, and at
  most $C(1+y)^{19}$ tangent bonds at fixed sites, by the
  $O(1+y)$ runs on a path and the $O((1+y)^6)$ exclusion
  at each end or split. For a witness at a variable cut the
  count $C(1+y)(h+D_*+1)$ bonds with $C(1+y)^{24}$ sites
  per bond is unchanged. Include $h^{-2}$. At fixed other roots
  the absolute sum of the unmatched root weights costs at most
  $C(1+y)^6$ times their width norm. Use the two bounds of
  Estimates (6) as above on the passive widths. The sum of
  $h^{-1}$ over the indicated ternary sides is at most
  $3y^{-100}/2$. This absorbs the losses.
* For $h\le y^{100}$ and a clover stencil variation use
  Singleton §2. The independent clover site average has
  side at least $H_N$ and pays the same additional polynomial.
  For a shift or the tangent on the short path itself use
  [Orbit §§1–3](overlap_frame_orbit_dec29.md), including
  the propagation in Decay (1) when an auxiliary frame is
  fixed. For a tangent on any other path use
  [Grid §§1–4](overlap_frame_grid_dec29.md). In particular
  use Grid (5) on the density before a joint test.

This proves the desired errors on the original histories
after keeping $W,A$. In the last mean replacement of Estimates
§5 the norm measure $|\rho_t|$ remains rotation invariant
because rotations act unitarily on the retained vector.
This argument needs invariance of the norm measure only.
In particular the final $y^{-1/60}$ is used after restoring
the sums, with the same moment estimates on the full tree
entries.

## 3. Which Haar law occurs

For the paired expressions replace the averages below $h_0$
as in [Sewing (3)](overlap_joint_schedule_sewing_dec26.md).
The small resolutions have the stronger estimate
[Restricted (3)](overlap_joint_schedule_local_dec26.md).
The other gauge averages are bounded. The products of
the remaining pair entries have bounded second moments
under $|\rho_t|$ by Estimates §5. Cauchy–Schwarz and
telescoping therefore cost at most $C_{t,d}y^{-6}$ in
variation, without an absolute sum on the whole tree
expansion first.

Now expand the pairs and gauge averages at their positions.
By Estimates (5) the sum of the absolute weights is polynomial
in $1+y$ at fixed degree, even without testing the roots.
Each assignment has just tree connectors, straight aligned
products, $W$ and stencils at resolutions at least $h_0$.
Apply Orbit §2 without a short insertion or first-group
stencils, taking $q=120$. The extra sides are all greater
than $E$ eventually, even for shrinking physical lengths,
and are divisible by $E$. Keep the original marginal at each
long replacement. Every remaining short component contains
at most one embedded site of $t$. The rotations fixing those
sites make all its fine edges independent Haar and leave
$A$ and the full output unchanged. There is no residual
matrix (1) of Orbit since the extra insertion is absent.
The same replacements are exact on fine product Haar,
by the disjoint stretches, with repetitions already
identified. Thus the result is precisely the measured
factor of §1 times $\nu$, up to any prescribed inverse
power of $y$ after the sums. This proves (1).

## 4. The compensated identity and physical insertions

For the equation in the marked clover use the same enlarged
stack and spin matrix $\mathcal D_i(f)$ of Tree §4, with
$f=\epsilon^T C$ for the commuting spin test $\epsilon$ and
charge matrix $C$. Equation (1) on the enlarged unvaried
list gives its value
$-\sum_{j\ \mathrm{ordinary}}\mathfrak p_{ij,N}\otimes\nu$
with the same error. The derivation sign cancels on moving
the equation to the front. Its mixed entry is minus the
ordered source entry. With $q_N$ the fitted relative
coefficient of Tree §4 take
$$
    \mathcal G_i=\mathcal G_i^0+
        d_N(G-2\kappa/q_N)\mathcal D_i(f),
    \qquad \mathcal L_j=\mathcal L_j^0 .
$$
For a set $L$ of marked positions, apply the positive derivative
multipliers $-q_N,-1$ and the incident difference on the
equation square once. The result is
$$
 2d_N\kappa
  \sum_{\substack{i,j\\\mathrm{clover,\ ordinary}}}
         (\mathbf1_{j\in L}-\mathbf1_{i\in L})
           \mathfrak p_{ij,N}\otimes\nu
       +O_{\rm TV}(y^{-1/60}).                                     \tag{2}
$$
The reflected test uses the reflected matrices and phase.
This computation has no change to the charge normalization
or to the nonzero plateau test of Tree §4.

Apply any fixed list $I$ of the retained physical polynomial
operators of Sewing, including its changes on sublists and
the scalar correction. Transfer to the observed level $s<t$
with the original ordered choices. At fixed $t,d$ their
operator costs are bounded by
[Products (12)](overlap_schedule_products_dec26.md).
Thus the same unprojected comparison holds against all the
stated jointly Borel readings on the graph and the history
through $s$, with every exterior slot there. To use the
microscopic **physical marginal** on the right apply the
second step of Sewing (2). The measured factor has uniformly
bounded variation by the pairing moments of Estimates §5 on
product Haar. Hence for the complete coefficient the error
is bounded by
$$
       C_{t,d,I} y^{-1/60}
          +C_{s,d,I}M_{s,t-1}^{-1/20},\qquad
                         M_{s,t-1}=a_s/a_{t-1}.                   \tag{3}
$$
Apply the same permutation between the physical and measured
positions as in Tree (8). This calculation never moves a
microscopic physical mark across an elementary insertion.

On $W_0$ use the fixed-list limits and completed rows of
Tree §4 with the same selected quadratures, stencil laws
and positive extra widths. By (3) choose $t$ first for
the second term and then the cutoff onset for the first.
The uniform bound on the measured factors controls the two
square tails by telescoping as there. This gives the same
limit in full coefficient variation. For the local period
tests of [Volume §§1–3](overlap_joint_schedule_volume_dec26.md)
apply its box bound to the physical marginal and its
stabilization to the measured law. A mixed incidence on
two fixed six-run cells uses a bounded spatial integral
of the spin test over their intersection, with the two
prescribed row weights and a unit-norm connector. Its
bound is independent of all sufficiently large periods
on the fixed box. The other factors have exactly the
bounds of Volume (1), with the extra clover pairs bounded
by the same intersection estimate times the bounded clover
means. This proves passage on these local tests in the stated
order. There is no convergence assertion for arbitrary
moving unit vectors or an increasing observed graph in the
volume limit.

This leaves the individual variation on the other elementary
families, a joint weak action on the conditional measurements,
and a common comparison of the separately marked operations
under all allowed changes of physical representatives.
No E12.2 or score change is requested.

[Finite verification and input pins](check_overlap_frame_contacts_dec29.py)
concern the finite identities and geometry.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
