# The ordered three-slot response of a curvature-gluino and a bilinear

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**.

* [Columns (1)–(15)](overlap_cubic_columns_dec26.md)
  **9bff64316881f4171cb42c547ecae0c6d7ffc640**.
* [Integrand (1) and §2](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Rectangular (1)–(8)](overlap_occupied_determinant_dec24.md)
  **99ccc444c8cc938df7160bc6f07061d8c77ef898**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Chain (2), (4)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Mixed (1)–(5)](overlap_occupied_mixed_dec24.md)
  **0acf56e684731b3bb5b6cabfb00e02c4c1bd8326**.
* [Components §§1–5](overlap_occupied_components_dec24.md)
  **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
* [Generated §§2–3](overlap_occupied_generated_dec24.md)
  **a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb**.
* [Loop (1)–(3)](overlap_window_loop_dec25.md)
  **adfd5193f2963937adb8c996f1ea587c3362ee59**.
* [Match §§1–4](overlap_window_match_dec25.md)
  **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**.
* [Tree §§1–4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Two eliminations (2)–(9)](overlap_window_step_dec25.md)
  **9e55a3f76dc47e8cf526a6654bcbbbbf7bc9cd5c**.
* [Pole (1)–(3)](overlap_window_pole_dec25.md)
  **4aeccfbd196154aa6a6885ee2e334b5fca5e0674**.
* [Gauge (1)–(4)](overlap_window_gauge_dec25.md)
  **25bba83cdbfe256887b59afe61ea52c6561beb53**.
* [Collisions §3](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.

This is the first-order calculation in the interval
$j=q-K$ to $t=q+H$ of columns (11)–(13). Use the same
measure, signs, restrictions and analytic inputs as there,
including [November Theorem 8.1 and §122.2, pp. 47–48 and 992–994](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**. All Taylor calculations are on
the regular comparisons. The estimates include their errors
on the original history. No vacuum inverse on a deficient
rank is used.

## 1. What to retain in a conditional integration

Use the plus case first. Keep $X$ in its original order,
and use $J,B$ as in columns §1. Write
$\epsilon=\beta_q^{-1/2}$. Measure the logarithms of the
links in units $\epsilon$ in this calculation. Thus a
linearized curl in $J$ has no $\epsilon$ in front after
(12) there. Use $A$ for a coarse logarithm in these
units and $u$ for the fine one. At the linear Gaussian
step put
$$
                u=A_{\rm tr} A+Z,\qquad
             \mathbb E ZZ^T=C_{\rm id}(0),                           \tag{1}
$$
with the tree-slice lift and fluctuation of two eliminations
(3). The superscript $T$ on real coordinates is transpose.
Take the regular tree graph and reference projections
on both lattices. The letter map at fixed $u,A$ is
rectangular (7) with these arguments and the auxiliary
four-box column. At zero links and zero wave denote the
map, without the common scalar and displacement, by
$\mathcal T$ as in loop (1). In particular $\mathcal T$
includes all its internal pairings. In the following
formulas the child sums have the input weights. The
logarithm uses the ordered sources with an odd variable
on $J$ and an even variable on $B$.

At an incoming level retain the following data in that
logarithm.

* $J_0$, one linear curl and one plus slot, and
  $\epsilon J_1^{(3)}$, a link-independent three-slot
  tensor with two plus slots and one minus slot.
  We can ignore the first correction on **one** plus
  slot in calculating the mixed response. Its cost
  and the reason for the omission are given below.
* $B_0+\epsilon B_1$, a pair of plus slots at zero and
  first order in the links. Use the tensor including
  projections. In particular $B_1$ is linear in $u$.
* $\epsilon P$, the mixed term on three plus slots,
  independent of the links.

At $t$ start with the comparisons of columns (12).
In $B_0,B_1$ use the jets of the indicated covariant
completion, with the derivative of each transport and
projection. The weight of each flat stencil before the
descendant profile average is $L^{(w-4)H}$ on unweighted
letters and the curl of $u$. Initially $J_1^{(3)}=P=0$.

Use a prime for the output. Before integration write
$J_0^*$ for the product of the fine curl of $u$ with
the flat open end of the slot. Write $B_1^*$ for the
linear term in the open image of $B_0+\epsilon B_1$
using rectangular (6)–(7), including the variation
of the two ends, their projections and the stationary
graph. Let $W_1$ be the linear homogeneous term of
mixed (1) in the coordinates of (1) here. Only its
particle–hole term survives. With covariance denoting
a bilinear centered product without conjugation,
the recursion is
$$
 \begin{aligned}
     J'_0&=\mathbb E J_0^*,&
     B'_0&=\mathcal T B_0,&
     B'_1&=\mathbb E B_1^*,\\
     (J_1^{(3)})'&=[\mathcal T J_1^{(3)}]_3+
                        \operatorname{Cov}(J_0^*,W_1),\\
     P'&=\mathcal T P+
        \operatorname{Cov}(J_0^*,B_1^*)\\
       &\quad+\mathcal T(J_1^{(3)}B_0)
                         -(\mathcal T J_1^{(3)})(\mathcal T B_0).
 \end{aligned}                                                       \tag{2}
$$
The subscript 3 takes the exterior degree. The last
difference has precisely one pairing from the minus
slot to the other mark, with its actual word sign.
All the displayed covariances are independent of
$A$ since the arguments are linear. In particular
(2) includes emission in one integration followed by
a contraction in a later integration.

**Algebra of (2).** At a fixed fine field the image
of any product of plus slots is the open product.
The scalar and displacement are common factors in
integrand (1). Thus in the logarithm before averaging,
$J_0^*,B_0',B_1^*$ are additive, and $B_0'$ is
independent of the fine variables. In the mixed
coefficient of the logarithm after averaging,
terms containing an additive constant $B_0'$
cancel. For example, writing $D$ for any linear
change of the density, the contribution involving
$J_0^*,B_0',D$ is
$$
 \mathbb E(J_0^* B_0'D)-\mathbb E(J_0^*D)B_0'
  -\mathbb E(J_0^*B_0')\mathbb E D
  -\mathbb E J_0^*\,\mathbb E(B_0'D)
            +2\mathbb E J_0^*\,B_0'\mathbb E D=0.
$$
This also holds with the even exterior $W_1$ in
place of $D$. A change of the conditional law or
its Gaussian center with no letter change cancels
by the identical constant rule. The change of the
coarse unmarked exponent of order one is zero
by mixed (5) and stationary matching. For $J$ alone,
the change of its single letter, a nonlinear change
of the curl, the scalar gauge interaction and the
change of the Gaussian law can all give only one
slot. The positive-degree correction from the
reference displacement is exactly the covariance
with $W_1$. For an incoming three-slot correction
take the connected part as in loop (1).
Pairings internal to it cancel in $P'$ against
the product of the two transferred coefficients.
This proves (2), including the sign and the absence
of a factorial in a covariance on distinct labels.
All excitation counts here are integer counts in
these Taylor degrees only.

## 2. Error in the full arrays

**Lemma 1.** On the restarted calculation in columns
Lemma 3 the mixed term at level $j$, on the locally
constant test, is the covariant realization of
$\epsilon P_j$ from (2) up to
$$
      p_q^{C(1+H+K)}\epsilon^2                                      \tag{3}
$$
in the per-root cubic norm, after the center sum.
Thus $P_{7/2}$ of that array and all of $P_{9/2}$
except the three-plus reading are bounded by (3).
The three-plus reading uses $h^3$ and the multiplicity
divisors of stencils §1.

**Proof.** We give the order estimate because an
absolute first-order error in this argument could
cancel the entire coefficient. At one step in
the interval, with $p_q$ as in columns §1,

* the actual single-step noise variance in the
  units (1) differs in relative size from one by
  at most $C(H+K)/x_q$, by trajectory (4)–(5)
  of short distance,
* the incoming unmarked regular correction,
  including its scalar part, and the fitted wave
  cost at most $p_q\epsilon^2$ by components (1)
  after reset and match (2), (4)–(6),
* on protected read lists every logarithm and
  each of its positive normalized derivatives
  costs $p_q\epsilon$ times a fixed polynomial
  in the fluctuation coordinates in the local
  chart. The affine center has the linear part
  in (1), and the covariance is $C_{\rm id}(0)$
  plus a change of order $p_q\epsilon$.

Use common good rectangles anchored at the marks,
with the original indicated corrections. The
precise operations are the following.

1. Represent the flat coefficients by their
   endpoint transports. For $J_0$ use the
   scaled plaquettes. For the pair subtract
   the derivative of this transported $B_0$
   from $B_1$ before completing the latter.
   The difference kills a gauge gradient
   by covariance and lies in the free bands
   by differentiation of the projections.
   Use the based circulations of tree §3 to
   realize it, keeping the endpoint paths and
   the two projections. Thus the order-one
   coefficient of the **whole** realization
   is $B_1$. For $\epsilon J_1^{(3)}$ and
   $\epsilon P$ the transports and projections
   need only their constant terms in the
   comparison. They remain present on the
   actual links.
2. Truncate only the comparison at attached
   lengths $\delta_L b_s$ as in columns §2.
   The tail with any of the finitely many
   moments used here costs $p_q e^{-c_L b_s}$
   times the incoming kernel norms. The same
   bound covers the changes from finite lifts.
   For every mask change include the term
   on the old good set with the complementary
   flag tests. Use the order majorants of
   components §5 with both marked occurrences
   retained. One may first give each label
   radius $x_q^{-4}$ in the hit bound and
   cancel these two powers after extraction.
   The additional factors are polynomial,
   and the prescribed seeds, tails and failed
   tests have their compulsory gains as in
   match §2. On the remaining polynomials
   removing the interior profiles costs
   $p_q\epsilon^{-C}\exp(-c_L S_s^2/(1+b_s)^C)$
   by generated §2 with the common Gaussian
   marginal. These errors are smaller than
   any fixed power of $\epsilon$. The valuation
   left on the exceptional coefficients uses
   no derivative. The same estimates apply
   to the initial correction of the readings
   of columns §2.
3. On the common rectangles take the linear
   displacement of integrand (1) and the linear
   change of the open image of $B$. Match §2
   does this to one order higher on the
   same-type pair. Only its one-step estimates
   are used. They apply to each of the two
   types separately by rectangular (7).
   The loss in differentiating a scaled
   plaquette of $J$ is $\epsilon^{-1}$.
   Its linear part has bounded moments times
   $p_q$ and its remainder costs $p_q\epsilon$
   by Taylor through the first term before
   division. To bound the one-slot correction
   this order suffices. For its product with
   the displacement or with a nonconstant
   part of $B$ there is a second power of
   $\epsilon$. A remainder after a first
   variation of an ordinary end costs
   $p_q\epsilon^2$. These orders persist after
   the six derivatives. For $i$ differentiated
   arguments each pays $p_q\epsilon$ from the
   chart, and one expands the derivative only
   through the remaining degree when it is
   nonnegative, as in generated (3). Use the
   bounded extensions of integrand §2 and match
   §2 for derivatives of the augmented inverse.
   The stronger cubic directions and position
   moments cost fixed further powers in $p_q$.
4. The two-input cumulant and the cumulant
   of one input with $W_1$ must use a common
   marginal on all read coordinates. In the
   full smooth law its zeroth term is (1).
   Replacing that law on two linear arguments
   at order $\epsilon$ changes the answer by
   $p_q\epsilon^2$ plus the tail in item 2,
   by short distance (14a)–(14b) in columns.
   The first variations of the conditional
   means of the pair and of the unmarked
   exponent on the linear stationary lift
   are independent of the choice of tree.
   The former follows by changing the fine
   gauge fixing with roots fixed, including
   both ends of each transport, as in tree
   §4. For the latter use mixed §3. The
   conditional mean of $J_0^*$ depends only
   on a curl and is also independent of the
   tree. Thus covariance over the tags adds
   no leading term. In the actual local
   comparison subtract the common ideal
   means on overlapping tag neighborhoods
   first. There are at most $p_q$ possible
   neighboring roots, and the errors of the
   linear jets on changing the windows are
   the exponentially small errors of item 2.
   The integrals on disjoint neighborhoods
   already factor. This proves the two
   covariance prescriptions of (2) without
   imposing a fixed tree on the actual law.
5. A product of the leading $J$ with a scalar
   correction of order $\epsilon$ contributes
   only to the one-slot remainder. All terms
   using $B_0'$ as an additive constant drop
   out of connected products as in §1.
   This cancellation is made on the common
   masks, using identical marginal and test
   sites before and after restriction. In
   particular if extra read coordinates for
   $B_0'$ are deleted, the law on the others
   is exactly their marginal after the paid
   profile removals. A tree tag attached
   only to a constant also integrates to one.
   The $\epsilon$ terms of $B$ alone are
   therefore exactly its varying open pair.
   A single insertion of $W_1$ with $J_0$
   gives its displayed covariance, since
   the common displacement in (1) of integrand
   has exterior degree two. No independent
   gauge density term can supply these slots.
   For all higher terms take the absolute
   majorants in match §2. Give the two fixed
   marked inputs the two available root hits,
   or apply connected (3) of columns with
   separate small label radii and cancel them.
   At most two such hits are needed. Scale
   the other hits as in match §2, giving order
   two to each regular incoming unmarked
   correction and wave and order one to
   the ordinary linear displacement and
   the first scalar gauge interaction. Undoing
   two powers on the majorant disk of radius
   $(p_q\epsilon)^{-1}$ bounds all omitted
   orders by $p_q'\epsilon^2$ times the
   involved marked norms. The same conclusion
   for a Taylor remainder on a mark uses
   item 3 directly. This operation expands
   no unknown incoming scalar density.

Here are details concerning the one-slot remainder
in this induction. Keep the regular one-slot part
of the difference from the realized $J_0$ with its
full coefficient, at cost at most $p_q\epsilon$
per leading input in one step. At $t$ this follows
from the scaled plaquette and transports in item 3.
At later steps include the one-slot image of a
contracted $\epsilon J_1^{(3)}$. At smooth inputs
the unmarked linear displacement has one slot
of each type. Thus a one-slot term at these
orders is still a plus slot. When used at the
next step, its principal image still has only
a single plus slot. It has no possible pairing
with $B_0$. With the open constant $B'_0$ its
joint integral cancels against its own mean
times $B'_0$, independently of its link
dependence. All other terms with this remainder
use an order-one variation or an additional
small occurrence, at cost at most $p_q\epsilon$
times its norm. This includes its contribution
to a new three-slot term. For the constant
cancellation one can keep the remainder on the
short domains obtained from the preceding
leading and one-variation lists. Every step
shrinks the preceding read radius in lattice
units by $L$ and adds the bounded multiple of
$b_s$ of the new guards. The short domain
therefore remains in a fixed multiple of $b_s$,
choosing the multiple after fixing the one-step
lists. All other tails go into the error. The
bound on contributions seeing a removed interior
profile uses the Gaussian tail with the supremum
of the remainder on its chart, hence does not
require Taylor control of this remainder. This
proves the preservation of the omitted class.

To spell out the summation of errors, work at one
center with the sum over all roots. For the
ideal tensors use the exponential sums of
columns §2, at a possibly smaller common rate
at fixed $L$. A row, an end derivative or an
internal contraction costs $C_L$ with its
exponential sum by tree, stationary and loop.
For a covariance sum from the occupied root
along $C_{\rm id}(0)$ to the other kernel.
For the last difference of (2) sum from the
first mark along the crossing contraction.
Thus there is no volume factor for a free
unmarked root. Incoming lengths in the
outgoing exponential are divided by $L$ with
a fixed multiplicity bounded by the number of
arguments. The cost of each differentiated
path or axial rewriting is a polynomial in
the incoming length, paid by the difference
of the two rates as for short distance (13a).
The inherited part of a first derivative
written in curls can use the curl row directly,
as in tree (3). In particular the rate need
not shrink at each step.

The initial total norms are at most $C L^{C H}$
by the support count and columns (12). For each
single mark the leading cost, the cost of its
first correction divided by $\epsilon$ when
weighted by $\epsilon$, and the error divided
by $\epsilon^2$ obey a linear inequality with
one-step factor at most $p_q$. For the mixed
term use also $p_q$ times the product of these
two single bounds. This follows by multilinearity,
items 1–5 and the just proved remainder rule.
For example, a single arbitrary error of order
two is passed on with the true marked estimates
without any expansion, and two first corrections
already have their two powers. There are at
most $H+K$ steps. Summing these recursions
costs $p_q^{C(1+H+K)}$. For a fixed output root
at $j$ the centers cost at most $C L^{4K}$
up to a spare cover as in columns (8), absorbed
in (3). All remaining terms are on three open
plus slots, so the realizations have vanishing
one-slot reading. A change of projected constant
tests made by the length cut is also covered
by (3). This proves the lemma. $\square$

**Endpoint bounds.** At a fixed center, with the
sum over all roots of level $j$, the following
quantities are bounded by $p_q L^{-29K/10}$:

* the unweighted absolute kernel sums of $J_0$
  and $B_0$, using the curl for $J_0$, or
  its linear link kernel,
* the absolute sum of the flat projected
  $J_1^{(3)}$, and that of the first **link**
  derivative of the projected $B$ in (2),
  taken on the whole tensor before stripping
  any transports.

In the second item $\epsilon$ has been taken
out. Fixed position moments needed to undo a
change of endpoint frame are allowed.

For the first item use the single comparisons
in columns (10) at the restart. Above $q$ the
ideal flat evolution of those inputs is exactly
the normalized flat column by its definition,
up to the tails. Below $q$ the single total
norm bound there applies directly in the
length sum. For the second item the true
restarted singles differ from these realizations
at $j$ by at most $p_q\epsilon L^{-29K/10}$
in the cubic norm. Indeed their estimate at
$q$ follows from columns (2) and the multiplier
comparison of Lemma 3 there. Continue the proof
of (10) there below $q$. Extract the three-slot
value at zero links in the current and the
linear link variation of the pair. The first
operation on the flat current is zero. In the
second operation add back the variation of
the transported flat realization, bounded by
the first item times $p_q\epsilon$ in the scaled
variable. The direction $\epsilon$ in a link
is at most $C t_j$. In converting the derivative
bound to the sum of all link coefficients use
the polynomial number of sites per short
support and a spare cover exponent as in short
distance (12c). A differentiated projection
has the absolutely summed rows used in tree
§3. For clarity one can first restrict the
ideal kernels to total lengths at most
$\delta_L b_j$. Any fixed position moments
on this part cost at most $p_q$. The absolute
tails, even with those moments, are bounded
by $p_q^{C(1+H+K)} e^{-c_L b_j}$ by the length
estimate in this proof. The errors of Lemma 1
on the single marks divided by $\epsilon$
and the divided tails are smaller than
$L^{-10K}$ by columns (11). This proves the
endpoint bounds. The rough accumulated
factor in (3) alone would not suffice here.

## 3. Reading three uncontracted slots

Consider a fixed center and the calculation of (2) on
the cover. In this section the coefficient is the one
**after** removing the factor $\epsilon$. Use the
three-slot tensor in ordinary exterior polynomial
coordinates, taking the dual with the multiplicity
divisors of stencils §1. Thus a monomial
$\epsilon_{ilk}X_\alpha^i X_\beta^l X_\gamma^k$
has coordinate one, where the three color labels
are in the basis of columns. The alternating symbol
here has its usual three arguments, distinct from
the small parameter. For the reading of an array
put back $h^3$ only at the end.

Take the uniform linear Gaussian history from $t$
through $j$ and complete the gauge covariance at
$j$ by gauge (1). Use the zero-wave substitutions
on this interval with their gauge dependence through
first order. For a terminal test apply three external
opposite $X$ slots to the left of the marked ket.
They are Fourier tests on the cover with momenta
$p_1,p_2,p_3$ close to zero. A column with entries
$e^{\mathrm i p\cdot y}$ is used at an external site
$y$. For an ordinary slot to its left this gives the
matrix $K_0(p)C^{-1}$ times that wave, with $K_0$
of pole (3). For each column multiply by the
inverse free two-point block on that external
index so the corresponding flat marked slot
reads the specified constant vector as $p\to0$.
With the external slots on the left use the
**negative** of this inverse on each column,
and order the three external slots in reverse.
This is the exterior evaluation of the three
marked slots. Indeed the innermost pair is in
reverse order and uses skewness, and stripping
it leaves the same rule on the remaining pairs.
The sum over matchings gives the determinant.
The norm of each inverse block is bounded by
$C|p|$ near zero by pole (3).

A projected excitation at nonzero momentum can
also contain an adjoint source slot. To check
its contribution, expand the creation or
removal in $X,X^\dagger$ of words (1).
For an adjoint, move it to the bra which it
annihilates. Against one external slot it gives
only the canonical anticommutator. Its coefficient
is bounded near zero and is killed by the
external inverse. With a derivative of the
projection the same statement holds for that
anticommutator. For the $X$ part the diagonal
band block at zero is the original spin
inclusion. At flat links this proves the
reading rule for the three excitations. In
a changing gauge field one must retain the
derivatives of the projection onto $X$.

Use auxiliary matched tori and the cut
$$
      \operatorname{dist}(k_3^{\rm cell},2\pi\mathbb Z)>\rho>0         \tag{4}
$$
on all linear gauge variables, with cell translation
by one site at level $j$. Its pullback to level
$s$ uses $L^{s-j}k_3$. All numbers of levels here
are fixed when passing to the period limit.
Take this limit, then the external soft limit,
then $\rho\downarrow0$. For example one can
take $p_l$ on the fourth axis tending to zero
through distinct multiples of a common positive
number after the period limit. The meshes with
the antiperiodic signs approximate these wave
vectors. The tori are used only for the ideal
Taylor kernels. The regular matrix quotients at
flat links are those of pole (1)–(3).

**Proposition 2.** Let the two marked inputs at
$t$ be as in §1 with $g=1$. For each fixed center
let $I$ be the following tensor on level $t$.
Use three external constant spin tests in the
above convention. Pair the linear curl of the
current with the first variation of the open
pair of marked plus slots in the stationary
fine Gaussian calculation. On the varying
slot use the zero-external-momentum response
of $K C^{-1}$ after removing its external
free factor. Include the variation of the
explicit marked tensor and projections.
Use the full covariance of gauge (1) in
units (1). There is no recursion in the
definition of $I$. Then, with the sum over
all final roots at this center,
$$
  \left|\sum_{\substack{o\\\mathrm{roots\ at}\ j}}
        P_j^o\big|_{\rm constant}
                   -L^{-9(t-j)/2} I\right|
                \le p_q L^{-29 K/5}.                               \tag{5}
$$
Here $P_j^o|_{\rm constant}$ denotes the
unweighted three-slot test of the mixed
tensor in (2). In $I$ the origin of the
center and all profile sites are the same
as in the restarted calculation. No sign
or scalar multiplier of a determinant
remains to be chosen.

**Proof by two evaluations.** Before any
conditional averages, on a fixed linear
gauge history the incoming unperturbed ket
at $t$ is the stationary displaced wedge
through its first derivative. The fine
current and bilinear are insertions in its
excitation algebra. The three external slots
are read at $j$. Normalize by the empty
flat coefficient for these Taylor tests.
There is no gauge-linear empty scalar by
color invariance. A scalar change of the
law at first order, multiplied by the
zeroth-order marked expression, also has
zero mean. Indeed the latter has just one
linear curl, with all other coefficients
independent of the gauge variables. The
expectation of a color vector times an
invariant scalar is zero for the common
color-invariant law. The gauge nonlinearities
ignored in (1) give the same zero by
color covariance of their first correction
to this one curl. One may equivalently
perform this calculation with only (1),
the linearized stationary ket and the
indicated first derivatives. The rules
of (2) are unchanged.

**At the fine end.** Pass the external slots
back by rectangular §1, or chain (2), (4).
At zeroth order their smearing is by the
composition of the spin-blind columns. A
first derivative of such an exterior column
cannot contribute in the soft limit. Indeed
at fixed cut a gauge fluctuation entering the
external column puts the adjacent internal
line away from its pole, since the third
component of its cell momentum has distance
at least $\rho-|p_3|$ from zero. The external
inverse on this column then tends to zero.
In this term no other first variation is
present. At fixed gauge field three plus
creations and three minus removals relative
to the plus bra and the displaced wedge
give a determinant of the three cross
contractions. There are no contractions of
two creations or two removals. For instance,
the wedge quotient is the determinant of the
unchanged occupied columns with the three
removed columns replaced by the creations,
expanded in the replaced columns. Equivalently
this is the pairing rule of rectangular §3
with the physical bra. The undifferentiated
cross contractions on the other two external
legs cost at most $C/|p_l|$ before their
inverses. The same reasoning applies to a
root rotation on the external column.

To see precisely the covariance on the fine
arguments, eliminate the coarser Gaussian
variables by two eliminations (2)–(4).
For a single step the transverse fine field
has inverse fine Hessian on its transverse
space. The change of slice in passing from
$u$ to $u'$ is a gradient. The matrices on
cell Fourier components are bounded for
fixed positive cut. For several steps one
may proceed from the coarsest down to the
finest. If a given coarse field is changed
by a gradient, the conditional lift changes
by the fine gauge with those site values
at the roots, constant along the gauge
tree in each cell. This follows from
$Q_r\mathrm d_f\phi=\mathrm d_c(\phi|_{\rm roots})$
and uniqueness in the slice. The independent
fluctuation need not be changed. The gradient
can therefore be propagated to the finest
level, where the changes of the stationary
wedge, projection and marked transports
cancel on the gauge invariant marks,
leaving rotations at the external ends.
The curl of $J_0$ is unchanged. Equivalently,
for a variation of the full cross contraction
at a marked endpoint, gauge covariance gives
the two endpoint variations. The one at
the mark cancels its transport variation,
and the one at the external end has zero
test as just shown. This proof uses a
conditional coupling with fresh independent
fluctuations at each finer step. It needs
no uniform gradient estimate when the cut
is removed. The resulting fine covariance
is gauge (1) with the folded cut (4).

Put $M=L^{t-j}$. The principal smearing of
a site wave propagated back to the fine end
has value $M^{-5/2}$ at zero frequency.
Indeed the position kernel of each column
has row sum $L^2/\sqrt L$ times the centered
probability weight, and the Fourier amplitude
of its transpose on the principal fine wave
has the further factor $L^{-4}$ for the
coarse site density. Equivalently use the
orthonormal alias weight $L^{-1/2}$ and the
cell factor $L^{-2}$ of ends §1. The pole
factor is
$$
       \lim_{p\to0} K_0^{(t)}(p/M)(K_0^{(j)}(p))^{-1}
                                  =M\,1 .                            \tag{6}
$$
At nonprincipal aliases an unchanged external
line is regular. A varied internal line on
such an alias still has its other momentum
away from zero by (4). For fixed $M,\rho$
the finite list of aliases and the gapped
integrals left after removing the external
poles have bounded kernels. Thus only the
principal aliases contribute, at cost
$M^{-3/2}$ each. For a change of a marked
transport the three adjacent unchanged
poles are treated by (6). For a change
of a propagator use first
$$
  K_1(k+p,p)K_0(p)^{-1}
    =M_0(k+p)^{-1}
         [N_1(k+p,p)K_0(p)^{-1}-M_1(k+p,p)] .                       \tag{7}
$$
The subscripts $0,1$ on $M,N$ denote the
annihilator blocks of pole, distinct from
the scalar dilation $M$. At fixed cut
only the second term survives. The response
after removing an endpoint pole is thus
$-M_0(k)^{-1}M_1(k,0)$ on the varied leg.
The two $C$ matrices cancel before (7).

A variation belonging entirely to $J$ has
zero contribution. Its mean over the full
color law leaves a single adjoint index
with a gauge-independent $B_0$. This is an
invariant vector, hence zero. In coordinates
the emission into the slot paired with the
same-color curl has a repeated index in
the alternating tensor. Only the cross
term defining $I$ is left. At zero external
momenta (7) costs $C/|k|$ near the origin.
The gauge covariance costs $C/|k|^2$ and
the curl gains $|k|$. All other factors are
smooth on the cube. This integrable bound
allows (4) to be removed at the fine end.
The cut slabs have measure tending to zero
also for the nonprincipal folds at fixed $M$.
This proves that the fine evaluation is
$M^{-9/2}I$.

**At the coarse end.** Keep (1) from step
to step and first take the conditional averages.
At the cut these are the same algebraic
calculation (2), with the restricted fluctuation
covariances. The zeroth-order stationary
matching and its first derivative on the
linear lift hold by stationary (1) restricted
to the retained waves. The conditional
fluctuations have zero mean and are independent.
Only the covariance in one step at a time is
used to this order. This also follows from
(2), since $\epsilon J_1^{(3)}$ cannot use
another first-order factor. At $j$ the
averaged marked exponential has the following
possibilities in its mixed coefficient.

1. The mixed logarithm $P_j$ gives exactly
   its constant reading by the exterior test.
2. The separate product $J_1^{(3)}B_0$ on the
   flat reference has one additional internal
   contraction after the three external poles.
   A contraction with an external adjoint part
   costs its bounded anticommutator and cannot
   supply a missing pole. At zero external
   momentum the internal contraction is a
   bounded position kernel. In fact the
   propagator and band factors have symbol
   bounded by $C(1+|k|^{-1})$ from pole (3)
   and bands. This is integrable. Terms
   without the pole on each external leg
   have zero test. In particular an internal
   pairing of two external legs is impossible.
3. Keep $J_0 B_0$ in the stationary ket at
   $j$ together with its first variation on
   the pair, including the variation of
   the three external contractions. A
   variation only at $J$ vanishes as at the
   fine end. The other terms have the same
   formula as (7) now at $j$, or an ordinary
   differentiated slot tensor in the pair.
   On this lattice the uniform integrable
   majorants are $C(1+|k|^{-2})$ and
   $C(1+|k|^{-1})$ respectively for a
   curl kernel. Even using just a link
   kernel the bound $C(1+|k|^{-3})$
   suffices. A conditional one-slot
   correction at $J$ multiplied by $B_0$
   has zero average by color invariance.
   The reference scalar has zero first
   variation as in §1.

Here case 3 uses the **full** stationary
ket at the final level. The displacement
in (2) was the difference from that reference,
so there is no second addition of its variation.

We justify continuity as the cut in the
conditional calculation is removed, in
particular for case 2. At fixed number of
steps the unrestricted flat transfers, their
first derivatives and the uncontracted
starting kernels have absolutely summable
position kernels on the cover, with the
exponential weights of §2. Expand the two
covariances of (2) before imposing the
cut. In each term with a fluctuation
contraction there is just **one** real
Gaussian covariance. In the coordinates
of the last cell it is a finite matrix
of bounded symbols by the fixed-output
slice gap. Its restriction multiplies
the symbol by the indicator in (4).
There is no product of singular restrictions.
A single fixed center has a summable
profile on both roots. For a term with the
unmarked displacement $W_1$ in case 2
the second endpoint can run without a
profile. In the only terms contributing
to the test its minus slot must pair with
a plus slot, either within $J_1^{(3)}$
or across to $B_0$. There are two ways
that endpoint is summed.

* If the contraction is at an intermediate
  step its kernel between the two endpoints
  is short by rectangular (7) and the
  gapped bounds of short distance (14a).
  This holds through the fixed number
  of intervening open maps. The extra
  independent displacement root is
  thus summed at fixed fluctuation
  momentum with a finite absolute bound.
* If it is in the last bra it can contain
  the flat massless propagator. Fourier
  transform this one pair first. Summing
  the unmarked endpoint imposes its
  momentum balance with the fluctuation
  wave and the external momentum incident
  there. With cell momenta the singularity
  has form $C_M(1+|k+p_l|^{-1})$, or the
  same with a sign change of $k$. The
  remaining factors are bounded at fixed
  $M$. Indeed at that endpoint the
  linear $W_1$ has one plus and one minus
  slot. The minus must be used internally.
  The plus either goes to the external test
  or is itself the partner in a trace.
  A trace of the two slots of that same
  vertex vanishes for every linear gauge
  argument by global color covariance
  (the color tensor is alternating).
  Thus no nonzero term fixes the fluctuation
  momentum to zero. In particular one
  cannot delete the last contraction and
  substitute the zero mode of a cut
  covariance.

For the projected $P_j$ itself only the
short connections occur. These facts give
ordinary integrals at fixed cut after
the three outside poles are removed.
The underlying Riemann sums converge, since
at fixed nonzero cut a shifted internal
momentum of the second type stays off zero
in the soft limit. For a free internal line
independent of the cut use the shell count
of pole §3. Explicitly, mesh spacing $b$
gives $C(1+r/b)^4$ modes in a ball of
radius $r$, with nonzero antiperiodic
distances at least $c b$ before the
period limit. The normalized sum of
$|k|^{-1}$ in a ball of radius $r\ge b$
is at most $C r^3$ by dyadic shells.
The continuous integral obeys that bound
as well. After the soft limit the omitted
sets therefore have vanishing integral
by domination. This argument needs no
uniform position decay for a sharply cut
covariance. The constants depending on
$M$ are used only while removing the cut
at fixed levels.

Finally estimate cases 2 and 3 with the
**uncut** tensors, uniformly in all
levels. At a fixed center each uses the
product of two sums in the endpoint
bounds of §2. The internal free kernel
in case 2 and the momentum integrals
in case 3 are bounded independently of
the histories by the estimates just
given at level $j$. Hence their total is
at most $p_q L^{-2(29/10)K}$. Comparison
with the fine end proves (5). $\square$

For the opposite type, interchange particle
and hole ends throughout. The excitation count
changes sign, while the exterior evaluation
and the subtraction in (2) use identical
orders. The gauge response uses the other
chiral block of (7). All estimates persist.

## 4. Averaging the centers

Let $\mathcal B_j$ be one centered cell of
side $a_j$ in physical units. Restore the
center dependence $I(x)$ of Proposition 2.
The unweighted constant reading per root
of the mixed three-slot term in (2), summed
over all centers, is
$$
    L^{-9(t-j)/2}\,a_q^{-4}
                  \int_{\mathcal B_j} I(x)\,d^4x
          +O(p_q L^{-9K/5}).                                       \tag{8}
$$
Indeed all the rooted terms translate
together by a cell at level $j$. Unfold
the integral over $x$ of a fixed rooted
term into the integral over this one cell
of the sum over all roots in (5). This
uses the cover calculation with its zero
external frequencies. The actual short
lifts have already been compared to this
calculation with the spin sign on each
path. The error in (5) is multiplied by
$(a_j/a_q)^4=L^{4K}$.

In columns (15) the leading contribution
of (8) has factor $\epsilon h^3$. The
error terms before lifting are (3), columns
(13) and the errors of (8) and columns (15)
with their respective small factors. After
lifting to $q$, dividing by $\epsilon$ and
using the unweighted triple coordinate,
their sum is bounded by
$$
  C p_q\left(L^{-9K/10}+L^{-13K/10}\right)
  + C L^{K/2-H/100}
  + p_q^{C(1+H+K)}L^{K/2}\epsilon .                                \tag{9}
$$
The triangular subtraction in columns (15)
uses the bound on $P_{7/2}$ in Lemma 1.
There is also the change of the leading
matrix in columns (7), of relative size at
most $C L^{-c K^2}$ in the stencil basis.
The comparison is on the quotient by the
lower coordinates. The angular coefficient
in the integral of (8) still has to be
evaluated.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
