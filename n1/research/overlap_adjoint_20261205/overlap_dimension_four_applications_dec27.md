# Overlapping limits of the normalized supersymmetry Ward identities

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **515ab30e86c6f92116018af4861c89a4b7f58447**.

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

* [Selection §§1–2, (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Pair (1)–(5), Theorems 1–4 and §5](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Ward numbers (3)–(5), Theorem 1](overlap_ward_numbers_dec26.md)
  **104952de812bf6e26c15c6c6e9cc9f2222f0ff49**.
* [Current contacts §§1–5, (1)–(17)](overlap_current_contacts_dec26.md)
  **45912f1080e1fef6680f00a638a5fa509117777d**.
* [Null operators (4)–(12)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Symmetry (1)–(5) and Lemma 1](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Equations §§3–4, (13)–(18a)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Regulator parts §§1–4](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Legendre §§1–3](overlap_coincident_marks_legendre_dec26.md)
  **7d81af69a0cf64755edfd1d10f6c5cbc408ddd6c**.
* [Stencils §3, (5)](overlap_dimension_four_stencils_dec27.md)
  **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
* [Comparison §§1–4, (1)–(5)](overlap_dimension_four_comparison_dec27.md)
  **059e53b25251c0012c822f718b9d97aac76d3d14**.
* [Inverse (5)–(6)](overlap_dimension_four_inverse_dec27.md)
  **61e94acd67b5cf80edba0475679ed38182c2cc8e**.
* [Stress (1)–(4)](overlap_dimension_four_stress_dec27.md)
  **394760428ddbeb1081768dadd0f44ae3843ed453**.
* [Separation §1, (1)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Volume (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Sectors §§1–4, (1)–(7)](overlap_dimension_four_sectors_dec27.md)
  **70ea52c6917bcfa1e91eb9951500127561852a50**.
* [Calibration (1)–(10)](overlap_dimension_four_calibration_dec27.md)
  **005e1429218d42647c56bf88729d238c50d185de**.
* [Batches (1)–(5)](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
* [Unequal (1)–(6)](overlap_dimension_four_unequal_dec27.md)
  **92cfda36cfd3a8d442f6fa89b96aa5e70f46613b**.
* [Stability (1)–(10)](overlap_dimension_four_stability_dec27.md)
  **53ca13eca07363abcf7cf8c168a544aa1d5a3b15**.
* [Higher (1)–(11)](overlap_dimension_four_higher_dec27.md)
  **b448f04f8c820d78d8810906af272f5c8cb17be9**.
* [Divergence (1)–(7)](overlap_dimension_four_divergence_dec27.md)
  **71d640ee932dc2de52bf463b869c987f9352bda4**.
* [Slab §§1–3, (1)–(5)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Fibers (1)–(6)](overlap_diagonal_density_fibers_dec26.md)
  **8b774d4f37e5013115ad45d2af33023fc6f9d25b**.
* [Evaluation (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.
* [Measured (1)–(3)](overlap_joint_stress_measured_dec27.md)
  **4ce4f2a83f8b636b03723e37bc880a1b0f563936**.

## 1. The fixed target

Use Selection at its almost-everywhere
choice with $e=0$. Write $T^*$ for the
product of Pair Theorems 2–3 with the
numbers of Ward numbers Theorem 1(b).
Keep the representatives, fields and
physical normalization of Pair. Multiply
its functional by the exponential of the
local number $u[\mathsf h;j]$ of Stress (1)
in the stress source $\mathsf h$ and
current and bilinear sources $j$. Use
the extension on the independent columns
of Stress §2, with $u$ linear in those
stress coordinates, and denote this
choice of product by $T'$. In particular
we do not change any low product at
zero stress. Higher stress products
use this same exponential to all degrees.

For the two chiralities write $p$ for
the profile derivative on the divergent
current and $C_\varepsilon$ for the
contacts of Current contacts. Use the
odd parameter on each odd field on the
left of that field, as there. For
$A_i$ a current of either chirality or
a bilinear, $I$ the list of these positions,
and $W$ a separated polynomial exterior,
we have
$$
 \boxed{\displaystyle
  T'(p\!\cdot\!J_\varepsilon\,A_I)=
       \sum_{\substack{\varnothing\ne B\subseteq I,\ |B|\le3\\
                             \mathrm{incident\ subsets}}}
          T'(C_\varepsilon(p;A_B)\,A_{I\setminus B}).}             \tag{1}
$$
This is an equality on compact smooth
joint tests beside $W$. The contraction
uses the Euclidean metric as in Divergence
§3. Use also the dotted current with its
own parameter. With odd parameters removed
the signs are the ordered shuffles in
Divergence (6). The operators on the
right are exactly Current contacts (3),
(12), (13) and Theorem 1(c), including
their mirror terms. There is no extra
number on the right of (1).

Indeed Pair (4) gives the fields. The
numbers are fixed by Pair Theorem 3 and
Ward numbers (5). The only additional
contribution of the exponential to this
identity is the substitution of the
produced stress source $\theta_\varepsilon(j)$
in $u$. By Stress (4)
$$
                     u[\theta_\varepsilon(j);j]=0 .
$$
On the exterior expand its own change
by partitions, which cannot join the
active positions. This proves (1).
By Stress (1) **each** individual term
with one stress is the older one on
the transported low domain, for every
pair of chirality counts. The term of
the local numerical difference in a word
of one stress and three currents of each
chirality has at most $4-6/2=1$ derivative.
This excludes the two-derivative example
after Pair (11) for this comparison.

For precision the mixed current pair
on this prescription has the stress
coefficient $a>0$ of Symmetry (5)
with the spin tensor of Pair (1).
The improvements on the two lines of
that formula are respectively
$$
       \tfrac12\mathcal C^1+\tfrac\varsigma4\mathcal C^3,
       \qquad
       -\tfrac12\mathcal C^1+\tfrac\varsigma4\mathcal C^3 .         \tag{2}
$$
Here $\mathcal C^1,\mathcal C^3$ are
the two conserved combinations of the
derivatives of the neutral bilinear $R$
in Pair, with its orientation $\varsigma$.
The two derivative contacts in the
conventions of Pair (1) obey
$$
      c_{\mu\nu}=c'_{\mu\nu}=
                   a\,c^\circ_{\mu\nu;\alpha\dot\alpha}(R),        \tag{3}
$$
where $c^\circ$ is Current contacts (2)
and the external spin components are
$\alpha,\dot\alpha$. For like chiralities
these derivative terms vanish and the
flux terms are improvements. A further
finite bilinear shift on the mixed pair
adds the shift to $c$ and subtracts it
from $c'$. Thus their sum is fixed.
The improvements have zero closed flux
by antisymmetry, with no independent
surface term. No gauge field variation
term occurs in this pair identity on
the gauge-invariant labels. Neither
statement removes a contribution of the
link variation from the cutoff computation.

## 2. Common and independent radii in the changed prescription

On the common schedule make a fixed
admissible change $e^s Z[\Psi]$ as in
Inverse (6), possibly including fixed
singleton means. Here $Z$ is the original
completed product functional. The
discussion applies to $T'$ of §1 in
particular. The following operations
define the approximations to a term.

1. Apply the fixed change to its original
   polynomial positions. Expand local
   field blocks and numerical exponent
   in source order. Apply all their profile
   derivatives and restrictions on these
   tests, and integrate the resulting
   numerical slots. Each field inherits
   all its labels. An identity slot is
   integrated and dropped.
2. On the resulting field positions either
   use Volume with the single factor of
   Separation (1) per surviving pair, or
   use Batches with its events on original
   labels. In the latter case omit events
   missing a label or lying inside one
   position. Restrict the others as in
   Batches §1. A shape with repeated
   arguments still has compact support
   in the surviving relative variables
   and equals one near zero in the close
   part. There are only finitely many
   resulting shapes per original list.
   Include all crossing factors.
3. Read each term in the same exterior
   pairing. The exterior can itself be
   expanded by this rule if desired.

For a fixed change these operations give
the bounds of Volume (9), Unequal (1)
and Stability (10) on the corresponding
changed products. In particular, with
$F$ the prescription with events and
$F_{\rm rem}$ that with a subset deleted,
$$
   |\omega_\infty((F-F_{\rm rem})(\Phi)W)|
       \le C\|\Phi\|_{C^r}
             \sum_{\substack{E\\\mathrm{deleted\ events}}}
                                   M_{0,q_E}^{-1/8}.               \tag{4}
$$
Here $q_E$ is the assigned level of $E$,
$M_{0,q_E}=a_0/a_{q_E}$ and $\Phi$ is
the original compact joint test. In
(4) keep the exterior fixed. Allow
$W=1$. Removing all events has the
changed product as its result.

To prove this, expand step 1 on both
sides of the difference. Every term is
fixed independently of the levels. It
has at most the original supports and
obeys the dimension inequality of
Stencils (5). For a fixed output list,
events that restrict to the same set of
surviving positions are still individually
labelled. At further mergers the test
for missing labels or internal events
is exactly the same as with the original
unions. This follows because the labels
of a field position are consumed or
moved together. Use Stability (10) on
this list, with zero difference for an
empty list. All the changed test norms
are bounded by a fixed higher test norm
of $\Phi$. This proves (4). The same
argument applies to the two other bounds.
For exterior gaps take the coarsest
event sufficiently late for the gap.
Use the joint estimates on each of the
separated groups. This is a finite sum
of insertions before the common expectation.

In the absence of the change, assigning
every pair its own radius leaves only
separated single fields in the innermost
products by Unequal §5. The same holds
here. For any two surviving fields choose
one original label in each. Their pair
was neither dropped nor internal. All
derivatives on its factor still vanish
near that diagonal. In particular this
gives the simultaneous approximation
left open after Current contacts (16)
and in Pair §6. The two rules in step 2
give the same limit, although they can
differ already on a triple at finite
radius as shown in Batches §5.

For the common single-factor rule there
are also the prescriptions determined
entirely by fixed target readings and
the separated data at each $q$. Use
Calibration (10) on low lists alone
or Higher (9) and Divergence §§1–2 on
the larger lists there. They use their
own fitted coefficients in place of
steps 1–2. In the latter rule the bound
is $C_\epsilon M_{0,q}^{-1/8+\epsilon}$
for arbitrary $0<\epsilon<1/8$. These
rules require the calibration values
of the chosen product, and allow a
separate construction without selecting
limits of auxiliary coefficients. They
do not assert equality of the finite
counterterms of two different rules.

## 3. The rate in the Ward identities

For (1) regard the arguments of
each $C_\varepsilon$ together with
the position of the divergent current
as an initial block. Its output has
those labels and its contact derivatives
are taken on the original test. A
number consumes its labels. Use this
same convention when reading any of
the terms of Divergence (6) or Null
operators (5). Apply §2 to the resulting
products. For a history of events let
$\mathcal R$ denote the value of the
left side of (1) minus its right side
after these replacements on both sides,
on a joint test $\Phi$ beside $W$.
For the history with some events deleted
write $\mathcal R_{\rm rem}$. Then
$$
 \boxed{\displaystyle
   |\mathcal R-\mathcal R_{\rm rem}|
    \le C\|\Phi\|_{C^r}
          \sum_{\substack{E\\\mathrm{deleted\ events}}}
                                         M_{0,q_E}^{-1/8}.}        \tag{5}
$$
In particular the residual of the whole
identity with arbitrarily unequal pair
radii is bounded by $C M_{0,q}^{-1/8}$
times this norm with $q$ the smallest
level present. This holds also for the
single-factor rule at one radius, by
Volume. With the finite calibrations on
the full list in §2 the last power is
$-1/8+\epsilon$.

Indeed (4) applies separately to each
term, with the same proof for the initial
contact blocks. All these blocks give
fixed test operations, with at most a
fixed derivative loss. For example the
left side of (1) uses the original
derivative. If $P$ is the product of
pair factors at one stage, $x$ the
current position and $\partial$ one
component of its derivative, the
unreplaced term uses
$$
              P\,\partial\Phi
                    =\partial(P\Phi)-(\partial P)\Phi .            \tag{6}
$$
In using conservation on the first term
one must keep the second, with the minus
sign. The same product rule applies if
an earlier operation acts on a later
multiplier. Applying an extra cutoff
to the already differentiated expression
on just one side of a product rule would
not compute this residual.

With every event deleted (1) gives zero.
Moreover every term on its right has
at most one stress and otherwise low
fields, so the two common-radius
estimates of §2 apply term by term.
This proves (5) and the asserted bounds.
For Divergence (6) the same reasoning
uses at most one field of dimension
$9/2$ in the resulting list. Its (7)
also allows use of the approximate
contact coefficients themselves when
using that calibration. These claims
do not combine fitted coefficients
from one finite scheme with the bare
separated products of another.

One can also take further divergences,
including on the individual stress terms
of (1) when another current is present.
To prove independence of the final result
use the completed product **before**
applying §2. All the indicated profile
derivatives on distinct positions commute.
The graded reordering of the odd labels
is fixed once. For a null field produced
at a later step use Null operators (5)
on the resulting word, including all
terms where a previously produced
contact meets it. Its Corollary 1(c)
gives order independence with all
numerical terms. The procedure is finite
at fixed degree since an incident term
consumes at least one other position,
and a number removes its own position.
Equivalently one can take the two resulting
finite expressions and compare both with
the original differentiated product.
They coincide at the target. For these
expressions use the general event rule
of §2. The same proof as for (5) bounds
their difference by the sum over all
events. This statement uses the general
contact theorem when higher fields arise,
without using the one-higher-input
calibration outside its domain.
For example two successive actions on
the same stress can require top five.

## 4. The same statement as an operator and with measurements

Put the active positions in an open time
slab with the margins of Slab §2. The
difference of the two completed sides
of (1) gives zero on pairing with every
two exterior separated word vectors
by §1, using the two sides of the slab
for the exterior. Slab §1 supplies dense
sets and its (2) bounds every term.
Thus the difference is the zero operator.
The same holds for (6) of Divergence and
the further completed reductions of §3.
Sectors §2 with Fibers (2)–(3) gives
zero in the simultaneous sectors and
with both energy weights. For the
approximation apply Sectors (1), (4)
with Stability on each term of (5),
using the indicated powers in §2 for
the other rules. This proves the same
bounds in those norms.

For the joint functional keep one measured
graph with the original overlaps and
its full coefficient measure. As in
Measured §1, use Evaluation (2) with
the additional polynomial positions,
at the same retained level $t(N)$ for
all sublists. All restrictions, contact
derivatives, numerical integrals and
multipliers in §§1–3 act on polynomial
variables and commute with the joint
evaluation $\mathcal M$. Collection of
the measured variables has the sign
of that permutation. The nonzero
measured coefficient is even, and each
local output has the original parity of
the replaced inputs. Consequently the
joint residual is exactly the physical
polynomial residual on $\mathcal M F$
for joint test $F$. Use the norms of
Sectors (6)–(7) in (5). This includes
overlapping measuring regions. It involves
neither splitting a measured coincidence
into a product of means nor assigning
a new motion to a single measured link.

## 5. Comparison with the original modified equation

For the projected row of Pair (5)
retain the exact $R_N,G'_N,A_N$ and
the original finite-difference profiles
of its Theorem 4. With test $f$ on the
current and $\Phi$ on the other polynomial
positions, let $L$ denote the iterated
limit of the **whole right side** of
that formula in the original product.
The result of §2 on its left side at
the prescribed events is $F$ on the
profile derivative of $f$ and on $\Phi$.
Pair (5) and (4) here give
$$
        |F-L|\le C M_{0,q}^{-1/8}
                     \|f\|_{C^{r+1}}\|\Phi\|_{C^r}                 \tag{7}
$$
for a fixed separated polynomial exterior,
with $F$ here denoting the exterior
reading and $q$ the coarsest event level.
For a fixed change of products, expand
the change on the original differentiated
list first. For a term retaining the
current as a separate singleton use
Pair (5) again, with its fixed changed
spectator term. A term containing the
current in an already collapsed block
uses its completed limit with its own
local coefficient. A numerical term can
include the current. All these terms
must be kept in the corresponding
comparison with the changed left side.
Each has the same estimate by (4) and
only finitely many test orders occur.
For a general joint test this argument
can be used for the limiting distributions
by smooth tensor expansion. It does not
assert a uniform cutoff rate on the
right side of Pair (5).

The agreement includes the derivative
contacts and the fixed stress coefficient.
It uses the sum with its counters, including
the contribution with bosonic coefficient
$+4$ in Pair §5. Regulator parts (7)–(8)
already distinguish the unmodified
current's trace-free part from the
conserved combination. Equations (5)
and (7) here give no separate limits for
the unmodified gauge and fermionic
variations. The original contacts of
measured links or elementary rows meeting
a source born at level $N$, and the
positive-degree Legendre responses of
the two microscopic marks, require
separate arguments. There is no change
of the cutoff-first, period-second order
or of the chosen physical trajectory.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
