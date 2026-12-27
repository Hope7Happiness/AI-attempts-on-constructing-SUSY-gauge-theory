# Calibrated current contacts with arbitrarily many stress tensors

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **d01eb8ae7d582e17815209c4341df5e5f988ccfc**.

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

* [Stencils §§3–4, (5)](overlap_dimension_four_stencils_dec27.md)
  **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
* [Planes §§1–3, (1)–(4)](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Flow §1, (2)](overlap_dimension_four_flow_dec27.md)
  **1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
* [Comparison §§1–3, (1)–(5)](overlap_dimension_four_comparison_dec27.md)
  **059e53b25251c0012c822f718b9d97aac76d3d14**.
* [Inverse §§2–3, (3)–(6)](overlap_dimension_four_inverse_dec27.md)
  **61e94acd67b5cf80edba0475679ed38182c2cc8e**.
* [Null operators (1)–(12), Theorem 1 and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders §§1–2, (1)–(4)](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Contacts §§1–4, (1)–(7)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Reflection §5, (13)–(14)](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Separation §1, (1)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Tuning §§1–5, (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Sectors §§1–4, (1)–(7)](overlap_dimension_four_sectors_dec27.md)
  **70ea52c6917bcfa1e91eb9951500127561852a50**.
* [Calibration §§1–5, (1)–(10)](overlap_dimension_four_calibration_dec27.md)
  **005e1429218d42647c56bf88729d238c50d185de**.
* [Slab §§1–3, (1)–(5)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Fibers §§1–3, (1)–(6)](overlap_diagonal_density_fibers_dec26.md)
  **8b774d4f37e5013115ad45d2af33023fc6f9d25b**.
* [Evaluation §§1–4, (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.
* [Batches §5](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
* [Higher §§1–5, (1)–(11)](overlap_dimension_four_higher_dec27.md)
  **b448f04f8c820d78d8810906af272f5c8cb17be9**.
* [Older fields §1, (1), Lemma 1 and Theorem 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Field equations §§3–4, (12)–(18a)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Symmetry §§1–2, Lemma 1](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Selection §§1–2](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Pair (1)–(5), Theorems 1–4](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Current contacts (1)–(3), (11)–(13) and §5](overlap_current_contacts_dec26.md)
  **45912f1080e1fef6680f00a638a5fa509117777d**.
* [Flux §1, (1)](overlap_full_action_flux_dec26.md)
  **9316e4b64ba9e0dbcae94c8efed73b8657c4bad3**.
* [Jets §2, (3)–(4)](overlap_joint_stress_jets_dec27.md)
  **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**.

## 1. One extra odd input

Use Higher (1) at radius $a_q$ with
$M=M_{0,q}=a_0/a_q$. In addition to the
independent fields through dimension four
allow **one** input from $V_{9/2}$ in the
list. Include profile derivatives by the
rule of Contacts §1. The top of the label
includes these derivatives when using
a derived label. Use the same admissible
change on the enlarged list, extended by
the identity on independent unused slots
if needed. Fix the target $Z$ before the
calibration, with unchanged singletons.
This is still the selected functional
of Selection with $e=0$.

**Proposition.** Higher (1)–(3), including
its finite calibration, holds for this
enlarged list, with its previous calibration
on every list through dimension four.
One may use a separate such list in
each of a fixed number of separated
groups. The error per difference remains
$C_\epsilon M^{-1/8+\epsilon}$ for every
$0<\epsilon<1/8$. In particular no loss
of a half power is needed to pass from
a current to its dimension-$9/2$ contacts
with any fixed number of stress tensors.

At the odd top use the coordinates of
Older fields (1) with the profile convention
of Contacts. By Older fields Lemma 1
and Theorem 3, in the common schedule
$$
 \begin{aligned}
  \dim\mathcal V_{9/2}&=24+4\cdot24+196=316,\\
  \dim\mathcal N_{9/2}&=136,\qquad
                   \mathcal N_{9/2}\cap V_{7/2}=0,\\
  \dim\mathcal U_{9/2}&=316-136=180 .
 \end{aligned}                                                       \tag{1}
$$
Here choose $\mathcal U_{9/2}$ complementary
to $\mathcal N_{9/2}$ and containing
$V_{7/2}$. Indeed project the null plane
on the direct sum of the 96 derivative
and 196 independent top coordinates.
This projection is injective there.
Take a complement of its image and adjoin
the 24 undifferentiated columns. A signed
symmetry respecting both spaces can be
preserved by averaging a splitting on the
finite group. The fixed changes of reference
are invertible and preserve the filtration.

For $A$ of top $w_A=9/2$ the terms of
Planes (3) at normal order zero have
a vector $v_A$ with its 24 lower entries
possibly of size $C_\epsilon M^{1+\epsilon}$.
Write $\pi$ for projection to the odd null
space along the complement just chosen.
Since the other 292 entries, including
the tangential derivative entries, have
total weight $9/2$, Higher (2) before
projection gives
$$
    |\pi v_A|\le C\big(|(v_A)_{9/2}|
                          +|(v_A)_{\rm derivative}|\big)
                            \le C_\epsilon M^\epsilon.             \tag{2}
$$
In passing from the derivatives of the
joint profile to those coordinates the
linear change has fixed coefficients and
preserves derivative order. On a first
normal derivative only $V_{7/2}$ remains,
with no null. There are no numbers at
this top. For $w_A=4$ use Higher (5),
including the case with inputs of
dimensions $9/2$ and $7/2$ on the same
block. At $w_A<4$ no null can occur.

The tests of Planes §3 detect the new
complement as well. Indeed a centered
output tested in positive time against
all reflected separated low words is
a vector in their closed span by Older
fields Theorem 3. Use just the 30 low
fields there. If every pairing vanishes
for all such profiles then Older fields
Lemma 1 gives membership in the odd null
space. The intersection with the complement
is zero. This uses fixed separated probes,
with the new field itself kept as a
single output, including any tangential
derivative. As in Planes, the divided
normal monomials isolate the different
jets. On a maximal odd block of length
$m$ one therefore needs, before imposing
permutations,
$$
                 180+24\cdot4(m-1)                                 \tag{3}
$$
rows. The last term reads all first normal
derivatives of the lower fields.

## 2. Keeping the lower calibration fixed

Use the higher independent columns in
Tuning §1 and Field equations after (15b).
A block of inputs each of dimension at
most four has top at most four. Every
output of dimension $9/2$ must use the
unique possible input of this dimension.
Consequently under disjoint substitutions
there is at most one such new position
per group. The same statement holds in
the recursion of the null contacts of
Higher (7). If a weight-four null already
uses the higher input, its remaining
arguments have dimension at most four.
If it does not, its other arguments have
at most one higher input. For the odd
top the null itself has used that input.
In each case the output weight is bounded
by Higher (4). One can work on a fixed
set of distinct source variables and
ignore all monomials outside this list
and its sublists. In particular there
is no added hypothesis on two incident
higher positions.

At a fixed degree first use the target
flow of Higher (7)–(8) to project its
multiple blocks, including (2) above.
The directions on odd blocks use the odd
block profiles in their given order, so
the total change acts as an even derivation.
The numerical degree-zero contact of an
odd null is zero. The weight bounds,
subpower costs for every positive loss
and the error estimate of Higher §3
apply exactly as there. Then solve
Higher (9) for this degree with the
additional testing matrices of §1.
Use Higher (10)–(11) to adjust the
reference by the resulting small differences.

There is a reason to repeat the projection
**immediately before each degree is read**.
At the odd top we have not required that
the complement contain all first derivatives
of $V_{7/2}$. Reexpressing a block in
normal and tangential coordinates after
a proper change could introduce a null
at a later degree. Its bound is still
(2) because Higher (4), (11) preserve
Higher (2). The flow now eliminates it
at that later degree. Neither operation
changes a previously calibrated degree.
All adjustments act on the whole previous
approximation. With smaller losses for
the finitely many steps the final error
is as stated in §1. This argument requires
no invariant lift of the profile derivative
space at odd top.

For a list without the higher input,
the defining data and the equation
Higher (9) are exactly the old ones.
Use the same matrices and averaged
solutions there. Thus the calibration
is unchanged. The same proof works
with several separated groups, applying
the group estimates of Higher §§3–5.
Each group with a difference uses its
own changed list. A fixed separated
group containing higher fields need
not be calibrated at all. This proves
the proposition.

## 3. Reading the contacts of the divergent current

Take $V$ to be either of the contracted
null labels of Symmetry Lemma 1(a), of
top $9/2$. For example on a test $f$
the first has insertion
$$
        O(V;f)=J_{\mu\alpha}(\delta^{\mu\nu}\partial_\nu f).
$$
Here $\alpha$ is the fixed spin component,
$\delta^{\mu\nu}$ uses the Euclidean frame
and the profile sign is the one in
Symmetry (1). Use the dotted current
for the other chirality. The null label
has no singleton number. Write $T'$ for
the completed products of the target $Z$
in §1. Write $O_i$ for the independent
spectator columns on an ordered list $I$,
each of dimension $\Delta_i\le4$, with no
separation condition among the positions
or from the divergent current. We give
a coefficient formula on this entire list,
including any number of stress insertions.

For $A\subseteq I$ nonempty use
$u_i=x_i-x_0$ for $i\in A$, with $x_0$
the position of $V$. Use
$h_{A,\beta}=(\partial_u^\beta h)|_{u=0}$
for the normal derivatives on a joint
test $h$ of all positions, keeping $x_0$
and all positions outside $A$ fixed.
The top of the incident output is
$$
        W_A=\frac92+
          \sum_{\substack{i\in A\\\mathrm{incident\ positions}}}
                         (\Delta_i-4)
          =\frac92-\frac j2-b,                                     \tag{4}
$$
where $j$ counts dimension-$7/2$ columns
and $b$ counts dimension-three columns
in $A$. For a local coefficient $C_A$
on this block use the expression
$$
 C_A(h)=
    \sum_{\substack{\beta\\\mathrm{field\ jets}}}
                           O(c_{A,\beta};h_{A,\beta})
   +\sum_{\substack{\beta\\\mathrm{integrated\ jets}}}
                 s_{A,\beta}\int h_{A,\beta}\,d^4x_0 .              \tag{5}
$$
The first coefficient belongs to the
complement at $W_A-|\beta|$, zero below
the first field of that parity. The
second requires even output parity and
$|\beta|\le W_A$. These are **uncentered**
field coordinates. To center add
$\nu(c_{A,\beta})$ to $s_{A,\beta}$.
Allow a separated polynomial exterior $W$.
In the following notation $C_A$ operates
on the test within its indicated product,
including integration of the number
before evaluating the other slots.
We have
$$
 \begin{aligned}
 \omega\big(T'(V\,O_I)(h)\,W\big)
     &=\sum_{\substack{\varnothing\ne A\subseteq I\\
                           \mathrm{incident\ sets}}}
              \pm\,\omega\big(T'(C_A\,O_{I\setminus A})(h)\,W\big).
 \end{aligned}                                                       \tag{6}
$$
The sign moves $A$ past the preceding
positions of its complement, preserving
both internal orders, with a minus for
each exchange of two odd fields. The
position of $V$ is already first.

For existence start with Null operators
(5)–(6), (12). In their field output
at each normal jet split off its null
part in the specified coordinates.
Apply the null identity on that field
with every remaining label. Its number
at degree zero goes into the incident
number. Every other term uses a strictly
larger incident set, with the new
normal derivative acting on the newly
incident arguments at fixed $x_0$.
The total available top is preserved
by addition of their $\Delta_i-4$
and deduction of the previous derivative
orders. In particular the ordinary
derivatives in earlier $h_{A,\beta}$
remain on the original arguments.
Total derivatives of a field output
act on the resulting profile and
integrated total derivatives of a number
vanish. This construction terminates and
gives (5)–(6), including the conjugated
scheme when $Z$ has been changed.
It is the normal-coordinate version
of the reduction in Orders. For a derived
spectator first apply its profile derivatives
to the joint test in this calculation.
In a term in which it is incident, split
those derivatives into normal and common
derivatives by the linear chain rule,
absorbing common ones into the output
field. This spends at most the extra top
of that spectator. In a term in which it
is outside the incident set the derivatives
still act on its own position. A scalar
singleton of the input merely integrates
its own variable and gives no new incident
coefficient. This proves the same form
with these labels and their total tops.

At a fixed $A$, use just the positions
$\{0\}\cup A$ and determine $C_A$
in order of increasing $|A|$. Subtract
the right side of (6) for nonempty
proper incident subsets from the left
side, on the tests of Contacts §2
in the coordinates of this section.
Write $Y_A$ for the resulting column
of ordinary readings, with separated
low exterior tests and the identity.
Use the corresponding matrix $P$ in
(5). It is invertible by Planes §3
and the argument of §1, since the
change from a barycenter to a fixed
root is made before the divided
monomials are prescribed. In these
coordinates they isolate the normal
jets of (5) directly. Thus the column
of (5) is $P^{-1}Y_A$. This determines
one choice modulo null fields **and**
all its numbers. In particular the
choice is unique in these complements
by the same induction.

## 4. A rate using separated products in the entire recursion

Form $Y_{A,q}$ by that same subtraction
using (1) of Higher with §§1–2 above
in all the active products. On the left
apply the positive profile derivative
of the current before any approximation.
On the right apply the previously
determined **approximate** columns on
proper sets with the same order of
derivatives as in (5), and then (1)
of Higher on the resulting test.
Keep the exterior tests fixed. Use
$P$ itself, since it only reads a
single field with separated singletons
and the numbers. Define $C_{A,q}$ in
the coordinates (5) by
$$
 \boxed{\displaystyle
   C_{A,q}=P^{-1}Y_{A,q},\qquad
       |C_{A,q}-C_A|\le C_{\epsilon,A} M^{-1/8+\epsilon}.}          \tag{7}
$$
The absolute value here is any fixed
finite matrix norm on the coefficient
column. To see the rate, a proper term
consists of one previously computed
coefficient times an approximated
product. That product has at most one
new label of dimension $9/2$ by (4),
and every remaining dimension is at
most four. It is uniformly bounded on
the finitely many fixed tests and has
the error of §1. Subtract the exact
term first at the same coefficient
and then at the exact coefficient.
The first error uses boundedness of
the previously computed column by
induction, the other its error (7).
The left side is controlled by Higher
(3) after one profile derivative.
There are finitely many proper terms
and $P^{-1}$ is fixed. This proves (7)
from the empty induction hypothesis.
No estimate ever uses a bare coefficient
of the uncorrected cutoff expression
as the previously computed column.

For example with $m\ge1$ stress positions
incident on one divergence, (4) gives
$W_A=9/2$. There are no numbers on
that incident set, and the full count
in the detecting problem before any
stress symmetry is
$$
                   180+96m .
$$
Thus the full test matrix for one stress
uses $276$ rows, and for two uses $372$. With one further
current incident and $m$ stresses,
$W_A=4$. The counts become
$$
          75+24(m+1)+\binom{4(m+1)+4}{4}.
$$
These include the uncentered numbers.
Use the multilinear extension to the
chosen stress representative, expanding
profile derivatives and the subtraction
of its mean on the corresponding sublists.
The counts are dimensions of the permitted
output and jet spaces per ordered input,
before additional identities. They do
not assert independence of the responses
to different stress inputs.

For general compact $h$ replace every
product and column in (6) as in (7).
Its residual is bounded by
$C_\epsilon M^{-1/8+\epsilon}\|h\|_{C^r}$
for a fixed finite $r$, by the same
telescoping with (7) and §1 now on the
corresponding joint tests. Exterior
pairings use the fixed support gap.
For the slab equality pair (6) with
the separated dense sets on the two
exterior sides as in Higher §3 and
use Slab (2)–(3). Consequently the same
error bound holds with both energy
weights, in the simultaneous sectors
of Sectors §2, and with the joint test
cost of Sectors (7). Evaluate all measured
positions together by Evaluation (2)
before using the active coefficients.
There is no calibration in a different
vacuum or in the presence of a new
conditioning denominator.

For a single label use a product test
$f(x_0)g(x_i)$ with $f=1$ on a neighborhood
of the second support, away from the
exterior. This fixes the flux in (6)
on separated tests independently of
the contact scheme. In fact the derivative
of $f$ has positive distance from $g$,
so the product on the left has no changed
local block. Symmetry (1)–(3) give the
same centered image $\mathsf Q_\alpha$
or $\bar{\mathsf Q}_{\dot\alpha}$ with
zero extra vacuum number at $e=0$.
This constrains the **combination**
of the normal jets in (5) on such tests,
since derivatives on $g$ need not vanish.
For the pair with the other current the
specific coefficients are those in
Pair (1)–(2) in its coordinates, up to
the representative and numbers under
the indicated change. Equation (7)
also works when no closed tensor formula
is known. Its inputs are readings of
the chosen physical functional. It does
not supply those readings from symmetries
alone or give separate limits for the
terms in the original variation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
