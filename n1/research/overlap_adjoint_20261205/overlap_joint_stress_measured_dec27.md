# Translation Ward identities with measured positions and moving frames

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Fixed limit §§1–5 and (1)](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Volume (1)–(4)](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Evaluation (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.
* [Motion (1)–(3) and §4](overlap_joint_covariance_motion_dec27.md)
  **2abc5d845f10834a53ddbcb38f20336ddba59775**.
* [Joint (1)–(6)](overlap_joint_covariance_joint_dec27.md)
  **9fa47ef5e44830ca1cd6a6b248637c0a923896e0**.
* [Space (1)–(7)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
  **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**.
* [Transport §§1–4](overlap_joint_stress_transport_dec27.md)
  **6dd0765ca4a57fba179b3266357d5bb04c8edb5f**.
* [Symmetric (1)–(5)](overlap_joint_stress_symmetric_dec27.md)
  **96c925efc533d89c3d398527d501033624f470b0**.
* [Ward (1)–(5)](overlap_full_action_ward_dec26.md)
  **607f2d52319db1f4cb2e03dc23d88e2f89852852**.
* [Covariance (1) and (5)](overlap_full_action_covariance_dec26.md)
  **1557853631869268666bd7bf68d3ff42cfce6106**.
* [Equations (15b) and the paragraph on labels](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Mixed entries (2)](overlap_division_joint_dec24.md)
  **a6eabf5dfdace4684494449f516d7c7c81bdc2af**.
* [Measured columns (1)–(3) and §4](overlap_joint_covariance_local_dec27.md)
  **f313563a52e2686f529c1ac126859c21336d48d8**.

## 1. Stress insertion on the joint functional

Use Selection at its almost-everywhere choice
of coupling with vacuum energy density $e=0$.
Take exactly the physical words of Evaluation §1.
The full measured list uses one graph with
its common fundamental products, repetitions and
noise. Polynomial positions have the prescription
of Fixed limit §2, including the single retained
start $t(N)$ on **all** sublists. Include the further
common diagonal choice of Equations (15b),
paragraph on labels, for all independent
polynomial columns of each fixed weight.
The same Products estimates there apply
before selecting any derivative complement.
With no measured slots this gives the microscopic polynomial
marginal. Observations of integration histories
are separate from these physical words.

Denote a joint word by $F$ and its four-space
functional by $\omega_\infty$. Use $x_I$ for its
polynomial positions. The remaining arguments
can include position profiles and bounded joint
Borel functions of the named graph $W_0$. Write
$\mathcal M$ for measured evaluation in Evaluation
(1), including all scalar integrals and the sign
of collecting the measured occurrences. Thus
$\mathcal M F$ is a polynomial input with its
test. Use $T$ or the covariant $T^\circ$ in the
polynomial positions as in Jets and Transport.
On the latter presentation use the same change
of all polynomial positions including the stress
as in Joint §1.

Let $\nu$ be a translation direction, $f$ a
compact smooth scalar test, and insert the
symmetric centered stress $\Theta_{\mu\nu}$
at $x_0$. The derivative is the positive
profile derivative of Jets (1). Write
$\mathsf p_\nu(f)F$ for this insertion,
summed over $\mu$ in the Euclidean metric,
with profile $\partial_\mu f$. This notation
uses a completed product also for a nonconstant
profile over the other positions. When $f$
is an enclosing plateau it is the ordinary
translation flux $\mathsf p_\nu F$ of Ward.

**Theorem.** On every such physical word,
$$
 \boxed{\displaystyle
     \omega_\infty\big(\mathsf p_\nu(f)F\big)
         =\omega_\infty^{\rm phys}
                   \big(\mathsf p_\nu(f)\mathcal M F\big) .}         \tag{1}
$$
Here $\omega_\infty^{\rm phys}$ is the polynomial
functional of Evaluation. The right hand side
is explicitly the last three lines of Symmetric
(1), with its §4 in the original presentation.
Equivalently perform Jets (1)–(4) or Transport
on the polynomial positions with every measured
variable held fixed, then apply $\mathcal M$
and the polynomial expectation. There is no
extra distribution supported on a mixed
stress and measurement diagonal. This holds
for overlapping supports without independent
movement of two measuring systems. It also
holds for a compact smooth joint test of the
stress and all continuous positions. Use the
test version of Jets §2 in that case.

Indeed Evaluation (2) applies with the additional
stress position and the very same retained
start. This gives (1) on product tests.
Include in the list arbitrary additional
stresses, currents, null combinations and
independent derivative columns. Every term
of the polynomial reduction uses a finite
sum, a derivative, a diagonal restriction,
a permutation or an integral at a numerical
slot. If $k$ is any order required in the
resulting polynomial test, increase it by
the total number of derivatives used in
the term. For the resulting order $k'$ use
Evaluation (3), costing at most
$k'+(m+4)q+2$ derivatives with $q>0$
continuous measured arguments and the
separate order $m$ in Volume §3. For $q=0$
use the finite variation bound on the graph.
The constants on each compact box absorb
the linear changes of variables and the
lengths of the finitely many integrations.
The same argument with the discarded row
cost proves convergence under the completions
of Motion §3. Hence all these operations
commute with measured evaluation and
(1) extends to joint tests. For the signs,
each moved polynomial output has the total
parity of the replaced slots and every
nonzero evaluated measured list is even.
An additional distribution zero on these
tensor tests, even with arbitrary bounded
Borel graph multipliers, is zero by this
same continuity and tensor expansion.

Any additional spectator may simply be included
from the start. For an exterior with a positive
physical gap from the active supports, put
the profile support away from the exterior
as well. The polynomial terms meeting it
are then absent. The same joint equality
holds with that exterior still in place.
A measured cluster entirely in the exterior
can be evaluated separately from a disjoint
measured cluster, by Evaluation (4).
Within a measured cluster all evaluations
are joint. In particular (1) does not replace
a mixed equation and ordinary pair by the
product of their one-point values.

## 2. The infinitesimal translation

Let $T_{s e_\nu}F$ denote the rigid displacement
of the whole input by $s$ in direction $\nu$
as in Space (2), including the measuring system.
Keep either no exterior or an exterior $W$ at
a positive physical gap, using the disjoint
systems of Evaluation §4. Polynomial positions
translate by pullback of their joint test.
All measured positions, incidence data and
arguments are transported together. For
$|s|$ small enough the regions remain disjoint.
Then
$$
 \begin{aligned}
  \left.\frac{d}{ds}\right|_{s=0}
      \omega_\infty\big((T_{s e_\nu}F)W\big)
     &=-\omega_\infty^{\rm phys}
                \big((D_\nu\mathcal M F)(\mathcal M W)\big)\\
     &=\omega_\infty\big((\mathsf p_\nu F)W\big) .
 \end{aligned}                                                       \tag{2}
$$
Here $D_\nu$ acts by the sum of positive
profile derivatives at all polynomial
positions of the active product and the
flux uses a plateau as above. Indeed on a
product test the measured integral of the
moving frame is constant by Motion and
Evaluation §4. In the mixed test the
measured change of variables leaves precisely
the pullback in the polynomial positions.
This is Joint (4), working in the original
coordinates for translations, or using
Covariance (5) on the disjoint groups.
Differentiate this last pullback by the
estimate in §1. Ward (2) proves the second
line using (1). In particular if there is
no polynomial position the derivative and
the flux both vanish. The same calculation
works for a bounded array in the joint graph
of separated regions by the product integral
of Evaluation §3 before applying the array.
In that case the first line is read under
this joint array, without factorizing it.

## 3. Individually differentiated measured point profiles

One can also write (1) with explicit local
translations at the continuous **point**
positions of the measurements. Take smooth
tests on these positions, namely the local
columns, shrinking trees including the
unblocked width, and shrinking gauge averages.
All other measured arguments may still occur.

Use the coefficient of the ordered exponential
in Mixed entries (2), Fixed limit §§3–4
and Motion §2. For each surviving point pair
let $z_i,z_j$ be its two integration positions.
The source order is equation first, ordinary
second. Its spin matrix is $C^{-1}$ in the
original charge convention. Its additional
matrix is the entry $G_{ij}$ in Measured
columns §4 for two local columns, or the
fourth power of the limiting smaller to
larger width ratio times the color identity
on two shrinking trees. Use zero off the
stated blocks. There is no surviving equation
square or ordinary birth on these positions.
In field order a single such pair has a
minus sign. On a full word keep the signs
from extraction and the conversion
$(-1)^{b(b-1)/2}$ on $b$ odd labels once,
as in Fixed limit §4.

Hold the other variables fixed. Include the
constant spin and column contraction and all
profile factors in the smooth test $\Psi$
of $z_i,z_j$, leaving the overall order sign
as just specified. The measured diagonal sets
$z_i=z_j=z$. The exact contact calculation is
$$
 \begin{aligned}
  &\int\left[
     \partial_{z_i^\nu}\big(f(z_i)\Psi\big)
      +\partial_{z_j^\nu}\big(f(z_j)\Psi\big)
                      \right]_{z_i=z_j=z}\,d^4z\\
  &\quad=\int\left[
       2(\partial_\nu f)(z)\Psi(z,z)
       +f(z)\partial_\nu\big(\Psi(z,z)\big)\right]\,d^4z\\
  &\quad=\int(\partial_\nu f)(z)\Psi(z,z)\,d^4z .
 \end{aligned}                                                       \tag{3}
$$
The last derivative in the middle line is
of the pullback to the diagonal. A shrinking
gauge average gives the integral of a scalar
profile times its selected constant, so
its single total derivative integrates to
zero. The simultaneous spin action in each
pair is zero by differentiation of Motion (1)
and Measured columns (2) on the **two** ends.
This cancellation also works on multiplying
by any first derivative of $f$ at $z$, since
the two multipliers agree. Shrinking gauge
averages are scalars.

Thus to display the ordinary local translation
on these measured point profiles as well in
Symmetric (1), add their negative total test
derivatives and the compensating **positive**
right side of (3) for every chosen point pair
of every pairing. Both carry precisely the
same extraction sign. The latter is the
contraction of $\partial_\mu f$ with
$\delta_{\mu\nu}$ on the pair, with the
pair's own coefficient and no extra factor
of two. The measured spin terms may be
included as their vanishing paired sum.
The resulting identity equals (1). In this
writing the local point action and its
compensation cancel. It asserts no extra
mixed correlation of the stress.

For example take the two scalar profile
factors of a nonzero entry to be $h$ and
$\partial_\nu h$, with $h$ real smooth
compact and $\partial_\nu h$ nonzero.
On a plateau the single derivative at the
first point gives $\int(\partial_\nu h)^2$
times the entry, while the derivative at
the other gives its negative. For two equal
factors $h$, choose $f(z)=z_\nu$ on their
support. The sum in (3) gives $\int h^2$
times that entry. Dropping the coincidence
term on the last line would violate the
local identity even for these two measured
positions.

## 4. Limits of the statement

The distributional form (1) includes fixed
positive cells with shared noise, links and
polygons, rays, arbitrary allowed graph
arrays and completed rows. The generator
in (2) moves the actual frame and all of
its data. No parameter derivative of an
arbitrary bounded Borel holonomy function
is used. A single displaced edge within
a network with fixed shared intervals need
not have a differentiable law. Equation (3)
applies to the point positions with smooth
tests, not to the discrete corners of a
fixed grid. Independently moving overlapping
systems or imposing a general deformation
of their paths is outside these rigid motions.

These identities use the joint hierarchy of
Fixed limit. They do not assert agreement
with starting every coincident polynomial
mark at the microscopic level $N$ in the
presence of measurements.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
