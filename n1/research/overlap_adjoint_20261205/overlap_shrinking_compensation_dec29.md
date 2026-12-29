# Individual current contacts at shrinking six-run resolutions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Operator Li Botao, author OpenAI Codex GPT-6 /root, 29 December 2026 UTC.
Base [1f554a028a72c328167720bf4911ef8d508b64ac](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/1f554a028a72c328167720bf4911ef8d508b64ac).

## What changes

The mixed contact of
[Compensation (1)–(6)](overlap_equation_compensation_dec29.md)
survives on cells shrinking to a point in physical units, for
**square-summable mixtures in both the widths and the corners**.
Its equation coefficient is the same on the whole list. The
separate transporter estimates include a varied member of a
passive match, even when both paths use the same links. The result
concerns a fixed finite number of labeled fields, at the actual
cutoff. All estimates below are conditional on the cited adjoint
estimates in their stated regimes.

Use the same fitted massless SU(2) adjoint Majorana half-overlap,
four antiperiodic spin axes, periodic gauge links, fixed smooth
collar, angle zero and trivial imposed center, positive exponent,
oriented Berezin product, all saturations and one original signed
vacuum division as [Match §1](overlap_marked_match_dec29.md). Use
its November hypotheses, in particular
[the prescribed revision](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, on the joint
source and common draws. All estimates are for fixed physical
period $d$, fixed sufficiently late retained level $t$, and
the original selected schedule, $a=a_N$, $n=d/a$, $y=x_N$.

## 1. The normalized tests

Take the nested ternary grids with the given common origin, sides
$h=3^i$ in fine bonds satisfying
$$
                 H_N\le h\le n/32 .
$$
Here $H_N$ in [Means (5)](overlap_shrinking_means_dec29.md)
has $\log H_N=o(\log(1/a))$. For instance every
$h\ge M_{0,N}^{\eta}$ with fixed $0<\eta<1$ is eventually
admissible up to the upper endpoint. Each cell $I(h,X)$ starts
at its lower corner $X$ and is half open. Keep the original
spin lifts, choosing the short common lift on intersections.
For $v$ in that cell let $R_v$ denote transport to $X$ along
the six runs of [Transport §1](overlap_marked_transport_dec29.md).
The outward directions are $2,3,1,4,1,4$. With the offsets
$z=v-X$ the lengths are
$$
 z_2,\quad z_3,\quad (z_1-P)_+,\quad (z_4-P)_+,\quad
 \min(z_1,P),\quad \min(z_4,P),\qquad P=\lceil(4/g^2)^{14}\rceil .
$$
Use exactly these paths at every selected width.

On each label $i$ choose independently arbitrary deterministic
coefficients and scalar profiles
$$
       \sum_{h,X}|c^i_{h,X}|^2\le1,\qquad |f^i_{h,X}(v)|\le1.
$$
Profile values may change at every cutoff. Fixed components and
bounded spin factors, including a fixed smooth charge test, cost
their fixed norms. Define the row by summing the following
expressions over $h,X$ and $v\in I(h,X)$ with common prefactor
$c^i_{h,X} h^{-2} f^i_{h,X}(v)$:
$$
 \begin{array}{ll}
 H_i & R_v F_{\rho\sigma}(v)/g,\\
 Y_i & \sqrt a\, R_v\lambda(v),\\
 E_i & a^{-1/2} R_v(D\lambda)(v).
 \end{array}                                                       \tag{1}
$$
Here $H_i$ uses any increasing plane, $Y_i$ is noiseless, and all
$E_i$ share the one combined equation square of
[Shift (1)](overlap_marked_shift_dec29.md). The square acts on
the whole stack before coefficient extraction. The old positive
physical cell normalizations are recovered by multiplying a
single cell row by $(ah)^2$. In particular (1) changes the
test size on shrinking cells. On shrinking a single such cell
one cannot conclude (1) from a result for bounded **physical**
profiles by taking the volume of the cell to zero.

Use the invariant projected variation of
[Networks §1](overlap_measured_networks_dec27.md) on the original
graph $W$ of [Graph §1](overlap_microscopic_marks_graph_dec26.md),
the lower history and the **full exterior output** with the original
$B_t$ and subtraction convention. This includes the measured
grid starting at $ah\ge y^{-3}$ and the prescribed polygons.
Any fixed list of additional axial intervals can also be tested
as in Networks. The graph is held fixed in the projection. Do
not differentiate the tests. The grids in (1) index source terms.
The observation does not expose the individual links of every
shrinking cell. All surviving connectors are evaluated on the
same gauge history under the integral, whether or not present
among the measured arguments.

## 2. Comparison at cutoff

Use [Shift (3), (6)](overlap_marked_shift_dec29.md) for the
contact subtractions, including the removed velocity and
equation hits. Mark elementary arguments before testing the
graph. The retained assertions of Match §1 hold with (1), with
the following rule for every resulting pairing. Sum the grids
and roots with the given coefficients. In a pair $i,j$ replace
$a^4 f_i(av) f_j(av)$ at its common site by
$$
  \frac{c^i_{h,X}c^j_{k,Y}}{h^2 k^2}\,f^i_{h,X}(v) f^j_{k,Y}(v)
          \mathbf 1_{I(h,X)\cap I(k,Y)}(v) .                       \tag{2}
$$
Use the same connector $\mathsf U_{ij}$ as
[CPairs §1](overlap_local_ward_curvature_pairs_dec28.md).
It is zero when corners disagree in coordinates $3,1$ or $4$,
and otherwise is the straight adjoint transport along axis $2$
from the second to the first, identity at equal corners. Use the
inverse color metric and the prescribed spin lifts. The two
profiles multiply bilinearly. For a conjugate label start with
the conjugate profile.

* Unvaried, match each equation to a distinct ordinary with the
  field sign and ordered form of
  [Contacts (1)](overlap_joint_schedule_contacts_dec26.md).
  Require no unmatched ordinary. Pair remaining clovers with
  CPairs (1), including their actual unmarked means. Keep the
  unmarked retained coefficient. The error in projected variation
  is $O_{t,d}(y^{-1/60})$.
* For a variation on any **one** transporter of (1), including
  either member of a passive match, the projected variation of
  the retained contribution is $O_{t,d}(y^{-2/5})$. This is for
  the sum over all actual bonds and holds separately at each
  velocity endpoint. A direct retained shift of an equation is
  zero as in Shift.
* Set $f(v)=\epsilon(av)^T C$ in the chosen lift,
  $B_{\rho\sigma}=\gamma_\rho\gamma_\sigma P_+$,
  $T_{\rho\sigma}=B_{\rho\sigma}C^{-1}$.
  For the individual action on a clover $i$ or ordinary $j$ form
  $\mathsf P_{ij}$ as in Compensation §1, using (2) throughout.
  The active pair uses $f(v)T_{\rho\sigma}\otimes\mathsf U_{ij}$
  with no color divisor. The old equations must pair to distinct
  other ordinary labels, leaving none free. Pair the remaining
  clovers by CPairs (1). Use the sign of moving $j$ first in the
  old odd list and then grouping passive pairs equation first,
  with the field entry the negative of the corresponding ordered
  source entry. Keep every term inside the common graph integral.

In the normalization of Compensation with
$d_N=g\sqrt a Z_N/(h_N t_N)$, $G$ and $\kappa$ there, and
original relative weight $q_N\to1$, this gives
$$
 \mathcal G_i^0=d_N G\sum_j\mathsf P_{ij}+O_{\rm inv}(y^{-1/60}),
 \qquad
 \mathcal L_j^0=-2d_N\kappa\sum_i\mathsf P_{ij}
                         +O_{\rm inv}(y^{-1/60}).                   \tag{3}
$$
For the opposite charge use the reflected coefficients and phase
of Compensation. All constants here are uniform over the stated
square budgets and profiles and can depend on the fixed list and
its spin tests.

**Proof.** Use the actual exterior expansion of Shift as detailed in
[Marks §§1–2](overlap_shrinking_marks_dec29.md). Each fixed term
acquires exactly the factors of (1) by multilinearity at the
cutoff. Marks proves the witness count without the fixed physical
cell bound. Its §3 removes unmatched sites and incompatible
corner directions even on a varied path. Its §4 applies the
fixed-site calculation of [Clover (3)–(5)](overlap_marked_clover_dec29.md)
to the remaining mixed pair. The active powers
$a^{-1/2}\sqrt a=1$ on a stencil and $\sqrt a\,a^{-1/2}=1$
on a shift give (2). Thus the original Clifford matrices and
the four-leaf integral are unchanged. For all remaining clover
means apply Means (4) before the last mean evaluation of CPairs
(6). Finally Marks (6)–(7) sums the actual two square budgets per
surviving pair without any logarithmic loss. These estimates give
(3) separately at each indicated position. The proof also covers
empty lists and an impossible pairing, using leading value one
for an empty product and zero for an empty sum.

## 3. A common normalization, including concentrated probes

Define $\mathcal D_i(f)$ by replacing the marked clover summand
of (1) with
$$
           a^{-1/2} R_v f(v) B_{\rho\sigma}(D\lambda)(v)
$$
and including this row in the same equation square as the others.
Take the linear coefficient with its derivation sign. The unvaried
assertion above gives $-\sum_j\mathsf P_{ij}+O_{\rm inv}(y^{-1/60})$
as in Compensation (3). The sign incurred moving that equation to
the front is the same as its derivation sign, and its contraction
with the partner is $-C^{-1}$. Therefore the single prescription
$$
 \alpha_N=d_N\left(G-\frac{2\kappa}{q_N}\right),\qquad
 \mathcal G_i=\mathcal G_i^0+\alpha_N\mathcal D_i(f),\qquad
 \mathcal L_j=\mathcal L_j^0                                      \tag{4}
$$
gives for **any** set of marked positions $L$, with current
multipliers $-q_N,-1$ in this order,
$$
 2d_N\kappa \sum_{i,j}
    (\mathbf1_{j\in L}-\mathbf1_{i\in L})\mathsf P_{ij}
                   + O_{\rm inv}(y^{-1/60}).                       \tag{5}
$$
Thus the additional mixed contribution cancels when the two
members are marked together, while either mark alone detects it.
No differentiation of an already paired value enters this result.

In particular take one clover and one ordinary on the same cell
with unit coefficients and constant profiles. Choose a charge
test constant on a fixed open plateau containing that cell, one
nonzero spin component and equal output colors. Test at the
empty vacuum coordinate. The spatial factor in (2) is **exactly**
$h^4/h^4=1$ for every such cell, including $ah\to0$. This gives
a nonvanishing probe of the coefficient in (4). As in Compensation
§3 any replacement with the original shift and the same all-marked
error differs from (4) by $O_{t,d}(y^{-1/60})$, since the tested
equation insertion and $q_N$ are bounded away from zero eventually.
This is uniqueness in the stated one-parameter family.

## Scope and checks

The estimate is uniform in a growing set of test widths at fixed
retained level and degree. It does not exchange the retained and
fine limits. In particular it does not prove the local action on
unblocked or shorter columns, on a conditional gauge draw, on the
birth noise, or under every allowed change of renormalized
representatives. It does not identify an arbitrary coincident
renormalized continuum product with the normalized two-slot probe.
The full E12.2 criterion and the other outstanding suppliers remain
open.

The [finite checker](check_overlap_shrinking_contacts_dec29.py)
pins the upstream sources and tests the placement, cut count,
sums and signs. [ShrinkingContacts.lean](ShrinkingContacts.lean)
checks the arithmetic of the estimates under the stated algebraic
hypotheses. Neither verification supplies the imported analytic
estimates. No assessment or grade is changed here.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
