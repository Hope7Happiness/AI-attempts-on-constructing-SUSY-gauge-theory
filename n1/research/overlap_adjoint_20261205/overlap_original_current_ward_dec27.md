# The unmodified lattice Ward identity in the measured current products

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E07.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **df5adac6be7f57d68fd258c0a9b23c9eca452002**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for
ordered substitution with shared draws. Assume the
November estimates of §§7–16 and 118–120 inherited by
the following inputs. Work at mass zero on the selected
adjoint Majorana SU(2) overlap trajectory, four spin
antiperiods, periodic fundamental links, angle zero,
trivial imposed center, all saturations, one original
vacuum division. Take the cutoff limit at fixed selected
period before the selected period limit.

* [Ward (4), (11), (13)–(20)](ward20_current_and_defect.md)
  **b329e53892664337843c780a5750c964309e57af**.
* [Two currents (1)–(20)](double_current_legendre_contacts_dec08.md)
  **b7e0a3ef6ad909ba5007fa9b676501a9a087f98a**.
* [Full rows (1)–(3)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Marked (1)–(7)](overlap_marked_identity_dec26.md)
  **42e7bd87deb31f5a72dc61563e70c0e81b69614a**.
* [Block (1)–(2)](overlap_microscopic_marks_block_dec26.md)
  **c59bd402aae03b0d063e9504350be1bb5e587fdd**.
* [Contacts (1), §3](overlap_joint_schedule_contacts_dec26.md)
  **24bc7c181e95df09246f538a18e4f703027665f6**.
* [Mixed starts (1), (5)](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Matrix (1)–(7)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Readings (1)–(8)](overlap_original_current_readings_dec27.md)
  **5664d2ed2b2f56c73257681c776f70dff3fe18a6**.
* [Batches (1)–(3)](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
* [Prescription (1)–(6)](overlap_original_current_prescription_dec27.md)
  **ead8c229f462735691838a261f357c34e3747886**.
* [Pair (1)–(5), (14)](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Applications (1)–(7)](overlap_dimension_four_applications_dec27.md)
  **b489b2071233e84bd24a85cc9af2ab35f85c9fd4**.
* [Evaluation (1)–(3)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.
* [Exchange (1)–(7)](overlap_original_current_exchange_dec27.md)
  **1904ba197dab1fed14f0a06c1fde489272d7218d**.

## 1. One distinguished position

Use the physical and measured lists of Prescription §1,
with every sublist in its specified order. First use
field order and place the distinguished odd current
first. Let $I$ be the other polynomial list and take
a coefficient in all the measurements, retaining its
sources on the left or converting the entire coefficient
to field order. At a fixed stage of Prescription §§2–4
use $O$ for the insertion on this **restricted list**,
before the original integration. Its value may contain
the gauge tilt. Use $\omega_{d,N}$ for the original
expectation at period $d$ and cutoff $N$.

For clarity we describe the insertion in the original
Grassmann variables $\lambda$. Expand the shared
noises, finite source polynomial and ordered extractions
as in Block (2) and Mixed starts §4. A centered
insertion means the polynomial of Marked (6).
Pull back any remaining output functional through
the linear integrations. For each finite list this
gives a polynomial in the original slots. Indeed
the linear functional extracting a monomial is
Berezin integration against its ordered complement
with the sign of their concatenation. Perform this
duality with the weighted original state on the
left, moving the entire coefficient with its parity.
This does not invert that state. Include any
coefficient of the output, including all auxiliary
incidences, in this operation. One can integrate
the conditional history in the coefficient of
the polynomial at fixed original links. At fixed
depth the sums have finite bounds, possibly
depending on all levels. Equivalently one can
use independent draws and include their conditional
weights in the coefficient. The smooth supported
weight defining the original theory is kept outside
$O$ throughout.

Let $f=\xi^T C$ be a row test in one lift, with
$\xi$ the commuting spinor of Ward and $C$ its
charge matrix. It is independent of the equation
sources called $\xi$ in Readings. Choose the
appropriate chiral component, or add the two
calculations. Use the sign on each crossed side
on both the gluino and the spinor test. Thus the
link velocity in Ward (11) is periodic on every
axis. Ward (13)–(19) are unchanged, since that
calculation uses the signs only in the shifts
and their transposes. Here $g$ is the original
coupling, $h,t_N$ are the units of Matrix §1 and
$\partial_\mu^c$ is the centered **physical**
difference of Matrix §3. The marked bare slot
$Z_NS$ has $Z_N=k_1/(a_N\Lambda_N)$ as there.
With $B$ exactly Ward (17), and $Q_\xi$ exactly
Ward (11), the identity in the raw variables is
$$
 \begin{aligned}
 &\omega_{d,N}\big(Z_NS_\mu[(\partial_\mu^c f)]\,O\big)\\
 &\quad=\frac{Z_N}{ht_N}\left\{
  \sum_{\substack{o\\\mathrm{lattice\ sites}}}
                  f(a_No)\,\omega_{d,N}(B(o)O)
                   -g\,\omega_{d,N}(Q_\xi O)\right\}.
 \end{aligned}                                                     \tag{1}
$$
The bracket notation includes multiplication
by the row on the left and the Euclidean
vector contraction. Indeed the site difference
of Ward (19) on $f$ equals $a_N\partial^c f$.
This is precisely the $a_N$ in the brackets.
The plus sign of the defect in (1) results from
using the **positive** test derivative. Both terms
on the right keep the unmodified link coefficient.
In particular no limit of a multiple of an
unsubtracted equation has been used.

For bounded measurable coefficients the link
part of $Q_\xi O$ in (1) is weak. More explicitly
for each original link vector field $X$ and
coefficient $u$, pair $Xu$ against the smooth
coefficient $p$ of the velocity times the original
weight by $-\int u\,Xp$ in Haar measure. Retain
the Grassmann order of the velocity. The smooth
collar allows extension by zero by Ward (4),
(16). This formula is also the limit on smooth
approximants in link $L^1$ at fixed cutoff,
by boundedness of $Xp$ on the finite compact
link space. The Berezin derivative is finite.
Ward (13) cancels the divergence of the
velocity and gives (1) in this sense. This
pairs the derivative of the **whole** measured
coefficient, including its conditional law.
There is no product of distributions. When a
smooth factor is displayed separately, its
ordinary product rule with the remaining
coefficient follows by testing the weak
derivative against the product with that
smooth factor. A merely Borel tilt does not
have an asserted pointwise derivative.

## 2. Locality before taking the limit

Complete the distinguished $Z_NS$ and the
other positions by the **same** Prescription,
now with the distinguished label included.
Use $\mathsf T_N$ of Marked for the completed
insertion in this prescription, displaying
the polynomial labels and suppressing the
fixed measurements. Define its incident part
on a profile $p$ by the following expansion.

1. In the initial product change and the
   batches keep every term in which the
   distinguished position enters a nonsingleton
   field or numerical block. Use all profile
   derivatives in their prescribed order.
2. For the terms where it remains a singleton
   expand only the factors of events touching
   that position as $1-\eta_E$, with $\eta_E$
   the close bump of Batches. Keep all terms
   containing at least one such close bump
   or its derivative. For this rule use the
   pair events of Prescription. Additional
   events can be used if their deletion on
   omission of a label is the restriction
   prescribed in Batches.
3. In the remaining terms restore the exact
   incident conversions between ordinary
   multiplication by the raw row and the
   specified auxiliary convention. For example
   deleting the centered auxiliary cross
   pairing of Block (2) subtracts its
   $\theta^T C^{-1}z_{\rm c}$ term before
   extraction. Here $\theta$ is the source
   row of that single current and $z_{\rm c}$
   the centered auxiliary column. Use the
   same rule for a deleted equation incidence.
   The joint equation square is unchanged.

Denote the sum by $C_N^S(p;I)$ in field
order, including the indicated coefficients.
It satisfies the finite identity
$$
 \mathsf T_N(Z_NS_\mu\,O_I)(p_\mu\otimes\Phi)
       = Z_NS_\mu[p_\mu]\, O+C_N^S(p;I),                          \tag{2}
$$
where $\Phi$ is the fixed test of the other
labels already used in $O$. Only a product
test is needed to display the formula.

To check (2), follow the complementary terms
of steps 1 and 2. The distinguished current
is carried unchanged through every block and
every replacement. Its event factors have
been replaced by one, so that no derivative
of any of them remains. All operations on
the other labels have exactly their sublist
coefficients, including the numerical exponential.
Use the identical grids and choices of
Prescription §2 on that sublist. With all
raw incidences retained this is ordinary
multiplication of $O$ by the raw clover in
the original integral. At fixed resolutions
even the terms whose separation has been
lost by the expansion can be multiplied in
the finite algebra. If two original physical
currents now meet, any centered subtraction
of their mutual fine pair is supported at
the same fine site. Equivalently keep their
ordinary product in **every** term of step 2
and in the complementary term. Their sum
has separated supports there, so this
extension is exact. Use the ordered extractions
at a retained level on the resulting original
state, including any mixed fine-slot conversion
of step 3. Step 3 restores precisely the
difference for incident measurements. There
is no comparison estimate on any of the
individual complementary terms.

The physical support of the change in steps
1 and 2 is contained in a shrinking neighborhood
of the incident diagonals. In step 1 at least
one other original position has been identified
with the distinguished one. In step 2 an
original position in a current block of labels
is within $C_Ea_{q_E}$ of it, since earlier
identifications put the original positions
at their common argument. Derivatives of
a close bump do not enlarge this support.
This argument applies **on the initial tests**
before the singleton replacements. A centered
difference in the test adds at most one
microscopic spacing in the corresponding
direction. The measured incidence terms
of step 3 instead have the actual supports
of their columns, which can extend across
a whole measuring cell. No shrinking of a
fixed measurement is claimed.

## 3. The full current and its limit

Keep $J_N^{u_N}$, $J^\sharp,J^\flat$ of
Matrix in its units prior to the constant
multiplication of Pair. Write
$r_N=k_1/(\hat u_1-\hat u_2/2)$.
In step 1 use the actual finite projections
of Matrix (1) even in contact coefficients.
For $p_\mu=\partial_\mu^c f$ equations (1)–(2)
give
$$
\boxed{\begin{aligned}
 &\omega_{d,N}\big(\mathsf T_N(J_N^{u_N} O_I)
                            (p\otimes\Phi)\big)\\
 &=\frac{Z_N}{ht_N}\left\{
  \sum_{\substack{o\\\mathrm{lattice\ sites}}}
   f(a_No)\,\omega_{d,N}(B(o)O)-g\,\omega_{d,N}(Q_\xi O)\right\}
     +\omega_{d,N}\big(C_N^S(p;I)\big)\\
 &\quad+\omega_{d,N}\big(
   \mathsf T_N(((1-r_N)(J_N^{u_N})^\sharp+
                   (J_N^{u_N})^\flat)\, O_I)(p\otimes\Phi)\big).
\end{aligned}}                                                     \tag{3}
$$
The last line is the actual change of current.
In particular the $\flat$ term has coefficient
one, even though the relative bare mixing tends
to zero. Formula (3) uses $q=1$ everywhere
in its first line of variations.

By Prescription (4)–(6) the left side and
the last line converge separately in the full
output measure norm at fixed period, then on
the specified local tests in the period limit.
Indeed the derivatives $\partial^c f$ are
averages of ordinary derivatives over the
corresponding segment and converge in each
fixed smooth seminorm, with error at most
$a_N^2\|\partial_\mu^3 f\|_{C^k}/6$ in $C^k$.
The same estimate holds on a lifted chart.
For a joint test apply the difference in the
distinguished slot before the whole construction.
At a fixed stage this follows also by expansion
in product tests in a larger box. For the
diagonal choice use the unit balls of
Prescription §4 with enough extra derivatives.
Thus (3) passes to the limit on arbitrary
joint tests. The limit of the first two
terms together on the right is the completed
$J^\sharp$ on the ordinary derivative,
since $r_N\to1$. The last line gives the
completed $J^\flat$. Their sum after restoring
the factor $\kappa$ of Pair is the divergence
of the **physical** current. All these
statements refer to the chosen common
changes on the formal columns.

For the product of Applications §1 and
the vacuum choice there, the result on
currents and bilinears is Applications (1),
including its one-, two- and three-label
incident terms. In particular use Pair (1)
for the mixed pair in field order $\bar J J$.
The overall coefficients in its two spin
contractions are $a$ on diverging $\bar J$
and $-a$ on diverging $J$. The additions to
the stress tensor inside the two parentheses
are respectively the following combinations
of the identically conserved derivatives of
the neutral bilinear in Applications (2),
with orientation $\varsigma$,
$$
   \tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3,
   \qquad
   -\tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3 .
$$
The derivative coefficients obey Pair (2).
The equal chirality flux is an improvement.
There is no additional gauge or surface term
in this identity on the gauge-invariant
polynomial inputs. These identifications
apply on physical words by Evaluation (1)–(3)
with their measured coefficient evaluated
jointly. For an arbitrary test of the
retained history, (3) instead identifies
the full output of the differentiated
product. No local Ward symmetry of a fixed
history is presumed. By Matrix (7) and
Pair (5) the modified row with its own
completed contacts gives exactly the same
physical divergence on their common domain.

## 4. Direct comparison at the original pair

Use the original microscopic pair with the
actual current profile $p$ and other current
profile $g_2$ in the same physical product.
There is a second check which requires no
expansion in a splitting radius for this pair.
Here the only physical polynomial positions
are the two currents. The measurements are
precisely those of Readings §1. Additional
polynomial positions, including transformed
physical probes, use (3) on the full
prescribed polynomial. We do not extend
the direct six-test comparison to them.
In field order on the raw measured list
the incident part is the fine pair minus
the centered bilinear plus the scalar of
Marked (7), with the **addition** of
$\mathcal L_N^{\rm test}$ of Readings (3)
times the unmarked list. The mixed sign
is positive in field order since the
coefficient in source order is the
negative of the pair and Readings (5)
subtracts the mixed form there. Preserve
the ordered incident conventions of Block
when converting the measurement slots.
Use the six readings on the actual projected
rows. Readings (4) and Prescription (1)
give identical limits for the two **whole**
corrected pairs in that same product.
Subtracting cancels the raw product, so
the two incident corrections differ by
a term tending to zero. Neither correction
needs a separate limit. The estimate
of Readings is on bounded smooth profiles
at fixed period, so also applies to $p$.
In a change by a bilinear include the
change of the six readings in Readings
(7)–(8). Thus the change of the mixed
counterterm is forced by the original
six measurements.

For example if $O$ starts with $S_\nu(y)$
times an ordered smooth coefficient $Y$, (1)
contains
$$
       -g(Q_\xi S_\nu(y))Y+g S_\nu(y)Q_\xi Y .                     \tag{4}
$$
The first term is the negative of Two
currents (3) times $Y$. In $gQ_\xi S_\nu$
the bosonic tensor has coefficient $+4$,
and the odd link velocity precedes the
remaining letter in the fermionic term.
Both use all four leaves with the signs
of Two currents (4). Equation (4) also
holds for weak $Q_\xi Y$ by §1. With
the divergence on the other current
put it first, with the minus for the
interchange. With further marks take
their derivatives of the whole polynomial.
It includes terms from the already formed
contact coefficients on the sublist.
Several profile differences on different
slots commute on that polynomial, with
the Grassmann sign only from reordering
the slots. Applying (3) to any one of them
therefore yields the same result after
restoring the remaining profile differences.
This asserts no Leibniz rule for a product
of two weak derivatives.

Use Prescription §5 on every sublist
before the logarithm and inversion. The
absolute zero-source term and the inverse
source Hessian in Two currents (9)–(19)
are then identical in the two limiting
answers. At each finite stage apply the
derivative to the **sum** in (3) inside
the full coefficient before taking limits.
A gauge derivative inserts the complete
bounded tilt test. The inverse and all
marked derivatives are finite recursions
with the same invertible unmarked body,
also on the boxes of Exchange §2 for its
additional probes. By (3) the entries used
there converge, and Exchange (7) gives
the stationary restriction. Algebraic
derivatives in parameters, including an
inverse-Hessian response, do not require
further spatial regularity of a Borel test.

This proves a combined contact identity.
Neither the link variation, the curvature
variation, nor the defect on the right
of (3) has been taken through the limit
by itself. The behavior of the uncorrected
six readings and of the gauge row in
Matrix (6) at coincidences remains open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
