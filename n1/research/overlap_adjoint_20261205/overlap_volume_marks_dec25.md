# Spin frames and the numerical coefficients of the renormalized insertions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [return §§1–2](overlap_volume_return_dec25.md)
at **070eba6f1663eec4beea5ef088c9651e5017d81c**.
For this note consider the **physical** array at every
character in that comparison. All fitted numbers are
the physical thermal numbers. Use the common gauges
and geometric choices of [current §§1–3](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**,
with all the coordinate reflections. At birth $t<N$
use [the masked stencils and physical reference
inputs (1)](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**.
The subtractions for an observation are computed
on the physical side before any change to the heat
integral. We show which numbers in this observation
are shared by the four physical calculations.

## 1. Lifted marked arrays

Apply the common-frame rule of return §1 also to
a marked input, regarding an original argument
of an odd profile as an additional spin endpoint.
Use the products and assignment of
[connected §1](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**.
The rule holds on the initial clover and pair columns.
A clover uses no spin sign. The same-site pair has
two signs at one site, and the single clover slot
has the sign of its one odd profile there. The
rule continues through each operation as follows.

1. In the ordered transfer including the third list
   of birth §2, preserve the signs at measured ends
   up to their readings. A contraction removes the
   two signs at the internal coordinate. Products
   of external variables and their permutation into
   the chosen order give the same signs in each
   character. The identity for changing the reference
   holds with the signs on both of its slot lists.
   All the kernel paths and interiors of comparisons
   remain in the support.
2. An incident anchor selected on a merger is one
   of the projected marked anchors, with the same
   choice weights for each character. Retain the
   original profile arguments below their projected
   sites and all compared predicates, including
   failed predicates. Thus in an injective output
   box all geometric data come from its child
   box or from the explicit replacements below.
   One may integrate a failed branch of the child
   law even when the parent is regular. Its spin
   endpoints transform by the same rule. The
   connected sums, alignment on a common ball and
   compensating changes of masks keep these data.
   In particular a path winding in a child cannot
   be forgotten by an attachment on an assigned flag.
3. At extraction of a marked scalar retain its
   **original short** support as in
   [local §2, Extraction](overlap_division_local_dec24.md),
   blob **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**.
   There is no extraction of the value of an
   arbitrary long marked term. The correction for
   a missing predicate stays on the tested sets.
   The other scalar operations on the unmarked
   array have already been treated in return §1.
   In particular its removed vacuum scalar factors
   out of the entire marked calculation.

For the remaining operations using *new* supports
it suffices to check their numerical multipliers.
A short reading strips frame signs **before**
summing its moment. Thus [inverse (1)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
has the same numerical $M_s$ at every character
in the parent frames. In fact this is so for the
first projection on $T_{t-1}U_t$, by the three
checks above. Inductively $U_s=B_s M_s^{-1}$
obeys the same lifted rule. Here $B_s$ denotes
the averaged column of inverse (1), distinguished
from the fermion substitution by its use in that
equation. The ordered products $C_{s,0}$ therefore
agree. The one- and two-argument columns of
[tests (4)](overlap_division_tests_dec24.md)
obey it as well, since both original arguments
in the second column descend from the same site
and both lifts use the common matrices.

For two external labels, use [collision (4)–(9)](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**.
Proceed from $Q_t=0$. The input linear term and
the product of two degree-one increments obey
the rule, so the short constant reading $z_s^o$
is common on the three spatial switches. In that
reading both profiles have been set to one in
the common lifted frame. The two odd arguments,
if present, have even total parity. There is no
projection when the total parity is odd. The
subtraction $D_s^o z_s^o$ thus uses a shared
number multiplying the actual diagonal column.
This proves the induction for $Q_s$ without
assuming that the tests on different sheets
are identical as torus functions.

Moreover $z_s^o$ at fixed orientations and
label order is independent of $o$ in those
frames. At the initial level the stencils are
translates. Translation by one output spacing
preserves the entire set of finer children,
with the corresponding shift of the output
root, and it preserves the lifted constant tests.
Apply this translation to (4) at each level,
including the weights on incident anchors and
all $L^4$ children in the columns. The unmarked
operation and the masks commute with it. A
change of the root frame contributes a product
of an even number of common signs to this
reading. This proves the assertion down to
level zero. In the reverse direction, from
$v_0^o=0$, the same identity in each parent
cell now gives
$$
       v_{s+1}^u=L^{-4}M_s^{-1}(v_s^o-z_s^o)
   \quad (u\text{ a child of }o).                                   \tag{1}
$$
The right side is independent of the cell
and of the child offset. Thus all numerical
two-label preimages including the one at $t$
are independent of the absolute position,
in addition to being common to the characters.
These are claims on constant coefficients.
The two actual profiles are still evaluated
at each individual birth site.

This proves the rule for the actual $H_s$
of collision (9). For degrees at least three,
collision (10) now gives the rule directly
using items 1–3. It follows that each extracted
scalar $W_s$ of [scalar (1)](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
has the same multilinear entries on its own
lift, including the contributions from (1).
The degree-one subtraction is the full sum
of the corresponding marked extractions.
The subtraction in scalar (3) uses the same
central point and displacements in each frame
on a common short lift. On its complement
it is identically zero. In either case the
coefficients defining the prescription are
the same. None of this equates integrated
correlations of different characters.
## 2. Reflections on a finer common grid

Fix $0\le j<t$. On a direction $\mu$ place a
link plane at $(k+1/2)a_j$. Translation by whole
multiples of $a_j$ and reflection in these planes
map the grids and offspring at every $s\ge j$
into one another. This uses odd $L$. On a box
avoid the faces by the buffer required for all
the reads at $t$, including endpoints of the
clover and the tests on its stencil. Trivialize
the spin frame there before each transfer. On
a reflected image the signs are those of its
corresponding lift. In the time coordinate use
the reflection and phase of current §§1–3.
For a spatial reflection conjugate that rule
by the spin change in [switch §1](overlap_volume_switch_dec25.md).
A clover acquires the product of the two axis
signs. The pair uses the reversed alternating
action of the reflected spin matrix, and an
operator coefficient with $b_I$ odd labels
has the phase $\mathrm i^{b_I}$ in the
multiplicative rule, including when two odd
labels multiply the preimage (1). One may
use inverse reflections as well, with the
inverse order and phases.

Within a fixed character, each single coordinate
reversal preserves its spin signs. Thus the
intertwining proof of current §2 works for all
these reversals. At levels $s<j$ the **numbers**
$M_s,z_s^o,v_s^o$ also intertwine with the
orientation changes. For this assertion perform
the reflection in a plane on the original
level-zero grid and use §1's position
independence. The numerical matrices and (1)
do not involve the reflecting plane. Consequently
a transformed birth factor, including its
degree-two term, is the factor for the
transformed profiles. At every $s\ge j$ its
scalar counterterms have the same property:
the central children and displacements
transform with the hierarchy down to $j$.
This conclusion includes a common change of
character in a buffered tile. For odd profiles
carry the sign on their tile to the new
sheets of the torus. The extraction rule in
§1 tests only the common lifted coefficients.

At $s<j$ do **not** replace a translated
scalar subtraction by a calculation with a
translated hierarchy. Keep its numerical value
from the original copy, with its transformed
coefficient and phase. These pending numbers
are independent of every remaining link.
For a product of different copies use fresh
external variables on each. In the exponent,
a two-label preimage between disjoint profile
supports vanishes, since both profiles are
tested at the same site. A scalar subtraction
using labels from disjoint tiles likewise
vanishes by the total-order Taylor prescription.
This proves that the product at the new
character is represented by its ordinary
marked insertion through level $j$, with
the specified separate pending scalars below
$j$. In taking ordered coefficients use
[current (2)–(3)](overlap_gram_current_dec25.md)
on each copy, with the actual permutation when
joining the label sets. All these last phases
have modulus one. No disjointness within a
tile is needed. Estimates of the products,
uniform in the number of copies, remain to
be proved.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
