# Individual supersymmetry contacts for the full ternary rows with shared births

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Operator Li Botao, author OpenAI Codex GPT-6 /root, 29 December 2026 UTC.
Input [e7758092e7679d1179aee672917a0d07d1e8872e](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/e7758092e7679d1179aee672917a0d07d1e8872e).

We extend [Shrinking (1)–(5)](overlap_shrinking_compensation_dec29.md).
On a fixed measured graph the ordinary and corrected equation
trees now have **no lower size restriction**, even for a unit
counting vector at one site. One may mark either ordinary argument
of a common noise pair separately. The matching coefficient of the
clover is unchanged.

Use the fitted massless SU(2) adjoint Majorana half-overlap, periodic
gauge links, all four antiperiodic spin axes, the given orientation,
smooth collar, trivial imposed center, angle zero, positive exponent,
all saturations and one original signed vacuum division. Use the
common selected trajectory and the hypotheses of the cited estimates,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
§§7–16, 118–120, PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
In Proposition 118.6 and Lemma 118.7 on pp. 954–955 keep the
substitution on the whole ordered word before the common draws.
There is no assertion of independence between two observations of
the same product.

## 1. Which arguments are marked

Fix the physical period $d$, sufficiently late retained level $t$
and a finite list. Put $a=a_N$, $n=d/a$, $y=x_N$ as in
[Variation §1](overlap_joint_schedule_variation_dec26.md).
Use the invariant projected variation of
[Networks §1](overlap_measured_networks_dec27.md) on the graph,
the history at and below $t$ and the full exterior output. The
projection on the latter two arguments holds the measured graph
fixed. Keep the actual output $B_t$ and the chosen incident
terms of [Contacts (1)](overlap_joint_schedule_contacts_dec26.md).
The graph here is $W_0$ of [Schedule §1](overlap_joint_schedule_limits_dec26.md),
with any fixed finite positive grids and fixed prescribed polygon
products. Include any fixed product of the invariant averages of
[Widths (1)](overlap_division_widths_dec25.md) on the original
ternary grids, at any of their allowed widths. These averages,
the joint Borel tests, the output and the sampling laws are
spectators to the differentiation.

Use common nested ternary sides $h=3^i\le n/32$ in fine bonds,
common origin, half-open cells $I(h,X)$ at lower corners $X$,
and the designated spin lifts. For each label use the original
deterministic weights and profiles, with
$$
 \sum_{\substack{h,X\\\mathrm{widths\ and\ corners}}}
         |c_{h,X}|^2\le 1,\qquad |f_{h,X}(v)|\le 1.
$$
Vector data use their counting norms. In components sum the
following rows over widths, corners and sites $v\in I(h,X)$ with
factor $c_{h,X} f_{h,X}(v)/h^2$. Here $R_v$ transports from $v$
to $X$ in the adjoint, $g$ is the bare coupling, $D$ the massless
overlap and $\lambda$ the fine gluino.
$$
 \begin{array}{c|c|c}
 \text{label}&\text{entry}&\text{path}\\ \hline
 H_i&R_v F_{\rho\sigma}(v)/g &\text{six runs}\\
 E_i&a^{-1/2}R_v(D\lambda)(v) &\text{tree, four or six runs}\\
 Y_i&\sqrt a\,R_v\lambda(v)&\text{tree, four or six runs}
 \end{array}                                                        \tag{1}
$$
Use the increasing planes $\rho<\sigma$. Every four- or six-run
side is at least $H_N$ of [Means (5)](overlap_shrinking_means_dec29.md).
Use outward order $1,2,3,4$ or the order $2,3,1,4,1,4$ with the
last two capped at $P=\lceil(4/g^2)^{14}\rceil$ exactly as in
Shrinking §1. The tree uses the actual successive descending ternary
places with increasing axes at each place. Include $h=1$.
Use the **combined** equation square of
[Shift (1)](overlap_marked_shift_dec29.md).

On a noisy ordinary tree component absorb its cell-constant
profile in $c_{h,X}=(ah)^2 f_h(X)$. Use
$\sum_{\mathrm{widths\ and\ corners}\ h,X}ah|c_{h,X}|^2\le1$
as well. Replace its entire cell summand by
$\sqrt{ah}\,c_{h,X}\chi_i(X)$ with $\chi_i$ of
[Joint (1)](overlap_division_joint_dec24.md). Different components
use the **same** intermediate fields. Allow fixed linear
combinations of these prescriptions by multilinearity.
Take gluino derivatives on the fine field and link derivatives
of the original transports at fixed independent translated
Grassmann variables as in §2. Both endpoint velocities, the
inverse derivative and the signs of [Shift (3), (6)](overlap_marked_shift_dec29.md)
are retained. Make exactly the removals there, also on the
velocity of a varied noise transport.

A second version uses the full moving graph $W$ of
[Graph §1](overlap_microscopic_marks_graph_dec26.md), even with a
fixed number of additional straight intervals. In this version
require on each ordinary tree row
$$
            |c_{h,X}|\le C(ah)^2
            \quad\text{if } h<H_N^{1/4}.                           \tag{2}
$$
Thus the unblocked and shrinking smooth profiles are included
in both versions. No such restriction is made on any equation.
The two graph statements refer to the estimates at cutoff.

## 2. Mark before contracting the noise

For one ternary step from side $l/3$ to side $l=3^j$ use
[Blocking §§1–3](uv20_exact_blocking.md) and
[Chain (1)–(2)](overlap_occupied_chain_dec24.md). In the original
kernel integration translate the variable at this step by its
actual mean $Q\chi_{j-1}/\sqrt3$. The joint triangular translation
has unit Berezinian. Each new variable has the normalized plus
Gaussian with coefficient $3C$ for charge matrix $C$, independent
of links and the other steps. Its field covariance is
$-C^{-1}/3$. On the **ordered source pair** it is $+C^{-1}/3$.
Each step has kernel normalization $3^{-6V_c}$ at $V_c$ coarse
sites. No determinant on the original field has been inverted.

For the row at $h=3^i$, a variable born at $l\le h$ at corner
$Z$ of an $l$-cell inside $I(h,X)$ has coefficient
$$
 \sqrt{ah}\,c_{h,X}
     \left(\frac1{9\sqrt3}\right)^{i-j}
       R_{X\leftarrow Z}
    =\frac{\sqrt a\,l^{5/2}}{h^2}\,c_{h,X} R_{X\leftarrow Z}.       \tag{3}
$$
The product ends at $Z$ in outward order. For the fine input use
$l=1$ in (3), with no new Gaussian. This gives the ordinary
summand of (1). For a second noisy component at $k,Y$, only the
same $l,Z$ contributes to the noise pairing. Suppressing weights,
spin transitions and the fixed matrix $C^{-1}$, its source entry is
$$
 \frac{a l^5}{3h^2 k^2}
             R_{X\leftarrow Z}(R_{Y\leftarrow Z})^T .             \tag{4}
$$
A mark on the first occurrence differentiates just the first
transport. A mark on the second differentiates just the second.
All occurrences of an original link use that link. For a left
derivative $X_e$ on a link $U_e$ the inverse derivative is
$-U_e^{-1}(X_eU_e)U_e^{-1}$. Keep the actual generator position
even when another factor traverses the same bond. A gluino shift
on the independent variable is zero.

For the **unvaried** product in (4), spreading its mass over
$l^4$ sites gives $al/(3h^2k^2)$ per fine site. Appending a common
descent to both transports leaves the product unchanged. Summing
the noise factors gives
$$
     \sum_{\substack{l=3^j\le\min(h,k)\\j\ge1,\ \mathrm{births}}}
                    al/3=\frac a2(\min(h,k)-1).                    \tag{5}
$$
This recovers exactly the matrix $N$ of Joint (2). One may spread
(4) for **counting** also after a mark, keeping the original
prefix in (3). Differentiating an appended common descent on one
side alone would add the generally nonzero matrix
$R_{X\leftarrow Z}(X_e R)R^T(R_{Y\leftarrow Z})^T$ for the appended
transport $R$. Only the sum of the two derivatives of $RR^T$
vanishes. For example $R=1$ at the identity on a single
fundamental bond and the induced adjoint derivative is a nonzero
skew generator there. At $h=k=l$ both actual prefixes have length
zero, including in this example.

The equation translation acts only on the fine arguments of
(3) and the output. In particular an equation hits no independent
birth. In Shift (3) the term removed at a varied prefix is again
$-I[v_s T_s(X_L O)]$. Here $v_s$ is the velocity on the equation
translation and $X_L O$ uses (3) on the marked factor. The odd
translation and the equation integration by parts of Shift (6)
commute with integration over the independent variables in their
original blocks of even size. The removed $\partial_\ell v$ term
and both direct equation terms remain as there. This proves the
cutoff identities with arbitrary other matches, on every rank.

## 3. The individual entries

In [Shrinking (2)](overlap_shrinking_compensation_dec29.md) use
the two weights on the intersecting cells, the prescribed spin
transitions and the inverse color metric. Use this connector
from the second to the first slot.

| Two paths | Connector |
|---|---|
| Both trees | Actual product between the two roots after the common descent |
| Both four-run | Straight along 1 if corners agree in 2, 3, 4 |
| Both six-run | Straight along 2 if corners agree in 3, 1, 4 |
| All other cases, including a failed agreement | Zero |

The straight product includes identity. In the unvaried term pair
each $E$ with a distinct $Y$ by the ordered mixed entry $M$ of
[Table §1](overlap_joint_schedule_table_dec26.md) with this
connector prescription. Pair all other $Y$'s by (5) on their
noisy components. Pair all $H$'s by
[CPairs (1)](overlap_local_ward_curvature_pairs_dec28.md) in
the units (1). Use the unmarked scalar means specified there.
Each odd pair in field order takes the **negative** of its
ordered source entry. Keep equation first in each mixed pair,
original relative order in each noise pair, and the sign of the
permutation to these pairs. Whole pairs commute. In all formulas
sum over complete pairings, using zero if impossible and one for
the empty product. Keep every entry, the invariant averages and
the original unmarked output inside the same integral.

For the active clover $i$ and ordinary $j$ form $\mathsf P_{ij}$
of [Compensation §1](overlap_equation_compensation_dec29.md)
with (1) and this table. For the commuting charge test $\epsilon$
use $f(v)=\epsilon(av)^T C$ and
$T_{\rho\sigma}=\gamma_\rho\gamma_\sigma P_+ C^{-1}$ on the
positive output with chiral projector $P_+$. The active entry
is $f(v)T_{\rho\sigma}$ with the indicated connector, **without**
a color divisor. In particular only a six-run ordinary has a
nonzero active entry. Move $Y_j$ first in the old odd list,
then use all the preceding passive rules on the complement of
$i,j$. The number of ordinary positions now exceeds the number
of equations by one plus twice the number of passive birth pairs
whenever the active matching is possible.

The unvaried comparison has error $O_{t,d}(y^{-1/60})$ in
projected variation. Every single retained transporter tangent
has norm $O_{t,d}(y^{-2/5})$, separately at either velocity
endpoint and before combining marks. For the normalized
individual clover variation and ordinary shift of Compensation,
with its coefficients $G,\kappa$, weights $h_N,t_N$ and current
multiplier $Z_N$, set $d_N=g\sqrt a Z_N/(h_Nt_N)$. Then
$$
 \mathcal G_i^0=d_NG\sum_{j\ \mathrm{ordinary}}\mathsf P_{ij}
                       +O_{\rm inv}(y^{-1/60}),\qquad
 \mathcal L_j^0=-2d_N\kappa\sum_{i\ \mathrm{clovers}}\mathsf P_{ij}
                       +O_{\rm inv}(y^{-1/60}).                    \tag{6}
$$
Here $\kappa$ is the clover variance, distinct from the collar
slope. The projected bounds are uniform on the stated test
balls at fixed data and degree. For the other charge use the
reflected matrices and phase of Compensation. The proof is in
[Estimates §§1–5](overlap_tree_estimates_dec29.md), including
[the short ordinary case](overlap_tree_singleton_dec29.md).

## 4. Common equation mixing and physical tests

For $\mathcal D_i(f)$ replace the marked clover entry in (1)
by
$$
 a^{-1/2} R_v f(v)\gamma_\rho\gamma_\sigma P_+ (D\lambda)(v)
$$
and take that coefficient with its odd derivation sign in the
enlarged equation stack. Moving the new equation to the front
cancels the derivation sign. The partner moves first through
the old odd list with the sign of §3. Its mixed field entry
has a minus. All birth pairs are passive even blocks after
grouping. By the unvaried comparison this insertion is
$-\sum_{j\ \mathrm{ordinary}}\mathsf P_{ij}+O_{\rm inv}(y^{-1/60})$.
For the original $q_N\to1$ of Compensation (5), take
$$
 \alpha_N=d_N\left(G-\frac{2\kappa}{q_N}\right),\qquad
 \mathcal G_i=\mathcal G_i^0+\alpha_N\mathcal D_i(f),\qquad
 \mathcal L_j=\mathcal L_j^0 .
$$
With the derivative current multipliers $-q_N,-1$, respectively,
the incidence on a set of positions $L$ is
$$
  2d_N\kappa\!
   \sum_{\substack{i,j\\\mathrm{clover,\ ordinary}}}
   (\mathbf 1_{j\in L}-\mathbf 1_{i\in L})\mathsf P_{ij}
                       +O_{\rm inv}(y^{-1/60}).                    \tag{7}
$$
Take the incident difference on the equation square once as in
Shift (4). It is the **retained** formula that is additive over
disjoint marks. A mark on a passive prefix has the tangent
estimate even if its partner is also marked. For the original
relative coefficient with all marks the sum of the two operations
has coefficient $2d_N\kappa(q_N^{-1}-1)$, tending to zero.
The bound on all pairing sums needed here is Estimates §5.

For two equal six-run cells with unit weights the mixed spatial
factor is $h^4/h^4=1$. On the nonzero plateau of Shrinking §3
the passive list can be empty. Thus the same test fixes
$\alpha_N$ up to $O_{t,d}(y^{-1/60})$ for the required error
with the given shift, in this one-parameter family. In particular
$G-2\kappa<-1/20$ by Compensation (8). The pair redistribution
of Compensation §3, with a bounded multiple of these mixed
incidences as $\Delta$, still gives $\delta R=0$ and
$\delta V=(1-q_N)\Delta$. Each change to a breaking coefficient
is $-e_N^i\Delta$ in the notation there. The identity uses
$\sum_{i\ \mathrm{breaking\ parts}}e_N^i=q_N-1$. The new pairing
bounds show the same vanishing of these changes. This leaves the
separated physical normalization and the two reflected phases
unchanged.

Here is the limit assertion on $W_0$. Take fixed positive physical
extra widths, their prescribed Lipschitz profiles, the smooth
shrinking and unblocked trees, and the deterministic completed
tree rows of Schedule §5. Take the gauge averages with their
selection and regularity there. Use invariant readings of physical
polynomial spectators inserted on the output at $t$ in the joint
prescription of [Sewing §§1–4](overlap_joint_schedule_sewing_dec26.md).
For each fixed list the measured factor is the preceding pairing
rule under the shared Haar graph of Schedule §3. Multiply by
the physical coefficient without the measurements and use the
sign of Schedule §4. For fixed widths replace site quadratures by
the integrals there and (5) by half the smaller physical width.
Use CPairs (6) for the limiting clover means. A birth involving a
smooth shrinking width vanishes. For smooth shrinking tree pairs
use the fourth power of the selected width ratio in Schedule §3.
These assertions are in the prescribed division and order of
limits.

Indeed apply the fixed-$t$ invariant test to (6)–(7) and to the
unvaried comparison. Its cost is bounded by the fixed physical
operator bounds of [Products (12)](overlap_schedule_products_dec26.md)
and the transfer to the observed levels, as in CPairs §2.
An active pair and the paired clovers give bounded functions of
the enlarged **fixed** measured graph with discrete scalar
weights. All surviving extra connectors can be included on this
graph before projecting back. The other factors are products of
the exact tree mixed and birth entries. Apply Sewing §§2–4 to
the resulting leading integral. Individual products of entries
are allowed there. Indeed the rotation integrates one function
of the entire forest, the higher moments used there hold for
each entry by Table (1), and no Pfaffian cancellation enters
the graph replacements. Thus the errors are bounded by
$$
       C_{t,d,I} y^{-1/60}+C_{s,d,I} M_{s,t-1}^{-1/20} ,          \tag{8}
$$
where $I$ includes the fixed spectator list, $s<t$ is the
observing level and $M_{s,t-1}=a_s/a_{t-1}$. The second term
uses the physical comparison in Sewing (2) and only the
uniform measured bound on product Haar. For an added raw
output self-form use Contacts (3) before those operators.
The physical spectators here are tested after invariant
projection. This use of (8) does not assert an unprojected
open-index estimate.

First choose $t$ for the second term, then take the cutoff onset
for all fixed-$t$ estimates as in Schedule §2, enlarging the
onsets on the same selected sequence if needed. All bounds on
$W_0$ use a fixed endpoint count, fixed graph margins and the
original rounding. In particular the argument below the short
width threshold in the proof does not depend on which of the
tree widths are present. With the uniform bound on the measured
factor in (8), truncating any one fixed tree row costs the larger
of the two square norms of its tail times a constant, by
multilinearity on this diagonal. Use telescoping for several
rows. Thus the fixed-list limit passes to the actual completions,
including **all** available widths at each cutoff. For a
summable Borel coordinate expansion on a common fixed graph
use its absolute cost of Schedule §5. This proves the claim
at fixed period. It gives no convergence theorem for arbitrary
cutoff-dependent data in the unit ball.

The result leaves open the separate marked operations on all
other physical generators, including the remaining path families
and local columns, any differentiation of a conditional draw,
and the general comparison under changes of representatives.
It gives no action by differentiating a Borel observation. Estimate
(8) uses the retained physical spectator prescription, without
commuting a raw microscopic collision through that prescription.
The full E12.2 criterion remains open.

[Finite checks and source revisions](check_overlap_tree_contacts_dec29.py)
test identities and geometry only. No assessment changes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
