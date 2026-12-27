# Independent review of the measured supercurrent hierarchy

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, E15.2 and E16.2, 27 December 2026 UTC.

**Accept [Measured (1)–(8)](overlap_gap_ward_measured_dec27.md)
for the specified renormalized current insertions** at
[3d6afd4f2916fa7ebb8d05bf3d86866bced40a5e](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3d6afd4f2916fa7ebb8d05bf3d86866bced40a5e),
blob **c764b5046916274e977075e67ae988b315510e36**.
I checked the fifteen input blob pins, including [Lift](overlap_gap_ward_lift_dec27.md)
and [Null directions](overlap_gap_ward_null_dec27.md).
This review uses no further comparison of regulator variations.

Keep [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
and the construction and November hypotheses of those inputs.
The regulator has periodic SU(2) links, one massless adjoint
Majorana half overlap, spin antiperiodic on all four axes, the
original smooth collar, positive Berezin exponent and fixed
orientation. The physical trajectory has trivial imposed center.
The reference coupling is in the selected almost-everywhere
set with zero vacuum energy. The cutoff limit at each selected
period precedes the selected period limit.

## Which coefficient is controlled

[Fixed limit §§1–2](overlap_joint_schedule_limits_dec26.md)
chooses the widths, shrinking sequences, common incidence data
and the retained start $t(N)$ on every sublist. For the fixed
observing level $s$ and stage $j$ choose $t_j>s$ above the
references. In [Sewing (2)](overlap_joint_schedule_sewing_dec26.md)
the second error is at most
$C_{b,d,s}3^{-(t_j-1-s)/20}$. Make it at most $1/j$, then
choose the cutoff onset so the first error is at most $1/j$
at that fixed $t_j$. The same finite-stage exhaustion admits
the independent columns of [Equations (15b)](overlap_schedule_field_equations_dec26.md)
and the extra test orders. This gives convergence before a bounded
graph read. In particular the second physical factor can be
replaced by its microscopic marginal. This argument does not
set the **joint** birth equal to $N$.

For [Volume (2)–(3)](overlap_joint_schedule_volume_dec26.md)
the additional measurement of history $A$ belongs inside the
auxiliary evaluation at fixed graph $W_0$. The full auxiliary
read, including any color contracted against $W_0$, may be
averaged over the observing-level gauge transformations using
equivariance. Its operator norm is bounded by the original
row cost. This is an integrated statement. [Evaluation (1)–(2)](overlap_joint_covariance_evaluation_dec27.md)
on the physical spacetime list observes no such history.
For auxiliary exteriors used with null identities I retain
the read margins and separations of Equations and Null directions.

The measured integral uses one coefficient on the entire graph.
At $q$ continuous measured positions the joint Fourier estimate
after the polynomial operation of order cost $k'$ leaves
$$
       (1+|n|)^{mq-(m+4)q-2}=(1+|n|)^{-4q-2}.
$$
This is summable on $\mathbb Z^{4q}$. Use variation alone for
the graph when $q=0$. This proves commutation with every finite
sequence of polynomial restrictions, test derivatives and
integrations, including those on outputs of earlier contacts.
The discarded row bounds of [Motion §3](overlap_joint_covariance_motion_dec27.md)
use the two square costs with weights $u^4,u^5$ and the separate
absolute costs for Borel coordinates. A distribution on a mixed
diagonal would be detected by the same tensor expansion. These
arguments justify (4) for overlapping positions. Distinct
measuring systems use the positive gap of Evaluation §4.

## Signs and normalization

For $k$ inserted odd letters and $r$ open output slots, moving
the latter past the former costs $(-1)^{kr}$ in Fixed limit §4.
It is separate from collecting the measured slots and from
the single field-order factor $(-1)^{p(p-1)/2}$ on the entire
list of $p$ odd labels. A surviving measured list is even.
Thus replacing an incident polynomial set by its total marked
parity preserves the required shuffle. With the two odd
parameters removed the mixed source bracket has the minus
sign of [Null operators (29)](overlap_schedule_null_operators_dec26.md).
The enclosing order has the positive coefficient $a$.

For a measured point pair, differentiation of the restricted
test gives
$$
   -\int \big[2(\partial_\nu f)(z)\Psi(z,z)
                  +f(z)\partial_\nu(\Psi(z,z))\big]\,d^4z
    =-\int(\partial_\nu f)(z)\Psi(z,z)\,d^4z .
$$
Hence the compensating integral has positive sign with the
same extraction sign, as in [Stress measured (3)](overlap_joint_stress_measured_dec27.md).
The ordered equation-ordinary contraction alone has field-order
sign minus. The birth multiplier at two noisy positive widths
is $\min(u_i,u_j)/2$ after the limit. There is no surviving
birth involving a shrinking width. The physical translation
generator moves the entire frame, and the remaining action
is the negative sum of polynomial profile derivatives.

The polynomial changes factor across a gap and their reflected
changes are conjugates. Their inverses preserve support.
They fix the empty coefficient, every singleton, the measured
marginal, charge coefficient $a$ and unit translation. A
prescribed coincident reading is recovered by inverse transport,
including Lift (7) if a selected null output is eliminated.
There is no assertion that its numerical value is unchanged
when evaluated in the new coordinates without that transport.

## Gauge frames and brackets

The adjoint action is orthogonal with determinant one. The
Berezin Jacobian on every spin copy is one, and the overlap
and the occupied subspaces transform by the same conjugation.
Haar invariance and the conditional laws of Sewing §2 apply
with the common draws. On two consecutive links,
$$
     (g_xU_{xy}g_y^{-1})(g_yU_{yz}g_z^{-1})
       =g_xU_{xy}U_{yz}g_z^{-1}.
$$
The middle action cancels also on a reversed traversal.
Each nonempty subinterval of [Graph §§1–3](overlap_joint_covariance_graph_dec27.md)
has one Haar argument, with distinct layers kept at ties.
No independent frame may be given to two occurrences of
one vertex. A smooth spacetime transformation sampled at
coalescing layers has a common limiting value there. The
stronger freedom of separate vertex rotations follows directly
from Haar at fixed incidence.

Each [Table §1](overlap_joint_schedule_table_dec26.md)
connector carries only its endpoint actions. An open test
transforms by the inverse transpose. At an identified endpoint
the color isometry cancels between the contracted rows.
The polar columns transform by orthogonal conjugation of
$YY^T$ inside its inverse square root. The ordered frame
transforms by invariance of the dot and oriented cross products.
Both rank exceptions are invariant with their prescribed zero
extensions. These checks include the local columns and rays.

For the inverse pullback on test words one has
$$
 \begin{aligned}
  G(\alpha)U_{xy}&=-\alpha_xU_{xy}+U_{xy}\alpha_y,\\
  [G(\alpha),G(\beta)]U_{xy}
     &=-[\alpha_x,\beta_x]U_{xy}+U_{xy}[\alpha_y,\beta_y].
 \end{aligned}
$$
The cross terms cancel. Conjugating by the simultaneous
translation pulls back both $\alpha$ and the variation profile
$f$ by $x\mapsto x-se_\nu$. Differentiating gives the two
minus signs in (6). Here $\mathfrak d^\circ(f)$ acts by
insertion minus replacement on the marked tests of (4).
All its polynomial outputs are singlets. The statement on
bounded Borel multipliers uses the finite law or a weak group
test, with no graph derivative of a Borel function.

## Angle at the retained start

[Contacts (1)](overlap_joint_schedule_contacts_dec26.md)
uses the combined equation correction. The mixed matrix is
$\sqrt{a_N}FC^{-1}V^T$, with the inverse square root already
in $F$. Both orders give the same mixed term by skew symmetry
and exchange of the two odd variables. The fine ordinary
form and **all three** output incident forms remain present
in the raw coefficient. By [Saturation (1)](overlap_mixed_saturation_dec25.md)
the compulsory determinant uses the selected slots from
$\sqrt{a_N}V^T\eta+B_t^T\zeta$. No equation or birth can supply
one missing kernel argument. In particular extra kernel pairs
of opposite chirality increase the required number of slots
while leaving their signed difference fixed.

The tilt has modulus one. Use Contacts (4) on the whole ket
before applying the retained operator. [Products (12)](overlap_schedule_products_dec26.md)
at fixed $t$ absorbs the operator cost in that estimate, also
after unitary multiplication of the letters. On the leading
$\widehat Z T$ the measured factor is numerical in the output.
For the physical vacuum read a centered monomial extracts the
corresponding slots of $T$ in order. By chirality preservation
and Saturation (3), their difference $k$ equals $\nu$ for
every nonzero reading. For total polynomial input charge
$q$ the phase of this contribution is
$$
    e^{\mathrm i\vartheta\nu/4}
    e^{-\mathrm i\vartheta k/4}e^{\mathrm i\vartheta q/4}
       = e^{\mathrm i\vartheta q/4}.
$$
With a centered auxiliary exterior its charge contributes
the remaining phase. Assigning a charge to the apparent raw
pair instead would generally give a different answer.
This argument uses the whole retained operator on the
estimated error and charge selection only on the leading term.
It never commutes a fixed-index projection through the higher
mixing matrices. [Axial (2)–(9)](overlap_schedule_axial_anomaly_dec27.md)
keeps the one vacuum denominator, the modular character,
periodicity and the original anomaly data. The center-background
character is an undivided cutoff statement.

## Scope of the two gates

I compared the result with [E15.2 and E16.2](../../milestones/catalog.md)
at the reviewed pin.

* **E15.2.** The consistency, gauge covariance and absence of
  additional mixed contacts are established for the current
  variations on the stated physical list. Endpoint gauge covariance
  does not identify a separately prescribed microscopic supersymmetry
  variation of a link or fermion. For that interpretation the
  missing comparison is between the full ordered regulator Ward
  combination on these tests and (4), including incident variations,
  the gauge term and any residual. No such comparison is used here.
* **E16.2.** The four real current components, stress and iterated
  contacts have one compatible prescription on this renormalized
  hierarchy. I find no additional sign, restriction or normalization
  obstruction on that domain. The result does not identify an
  unrestricted raw joint start at $N$ or extend local Ward identities
  to arbitrary coincident conditioning on integration histories.
  Neither is part of the physical list in Evaluation §1. The
  higher-mixing statement is for the total saturated coefficient,
  with no independent convergence asserted in each fixed index.

I checked the finite identities with **python3 -I -B** and exact
integer or symbolic arithmetic. All 13,824 triples of proper
signed three-axis rotations passed the two-edge frame test.
Omitting the middle action failed 13,248 cases. On a polynomial
link test the inverse-pullback bracket passed 81 pairs of endpoint
generators, with 70 failures for the opposite sign. The point
compensation passed 216 polynomial tests with vanishing boundary
term, with 90 failures if omitted. I also checked 5,120 ordered
slot permutations and 709,539 assignments of occupied slots
through twelve letters, including 623,538 with kernel lines of
both signs. These tests check finite algebra only.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI review
with no cross-family, human referee, formal verification or grade authority.
