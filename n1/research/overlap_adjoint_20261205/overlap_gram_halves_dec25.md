# Physical equation representatives and the two measured graphs

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the current calculation (1)–(4)](overlap_gram_current_dec25.md)
at **786ad3309537556fdfa4a5a5cab210afca101b32**,
[the joint theorem (1)–(5)](overlap_mixed_family_dec25.md),
blob **5f0685ba0bccbb970885783c60819db6a08d3579**,
and [the thermal forms (9)–(17)](sources20_temporal_forms.md).
Use the one massless thermal sequence and the two
planes in [buffer §1](overlap_gram_buffer_dec25.md).
For the full list take $s=0$ in the choice
of the two planes.

## 1. A positive-time representative

Use a finite collection of the elementary and
gauge readings of family §1 in the positive half.
Require a fixed physical margin $\delta>0$
from its two boundaries for every used measured
cell, path, stencil, anchor and profile support.
A noisy cell uses its entire descending tree.
Include the assigned lifts and every gauge
argument of a Borel coefficient. Keep the same
margins for the local current and bilinear
profiles and the buffers of buffer §1 for the
observed auxiliary histories. Decrease $\delta$
if necessary so that the latter dependencies,
pulled to the microscopic lattice, have at least
this margin as well. This is possible by the
geometric sum in buffer §2 and the finite set
of resolutions. For the moving birth use that
$a_t\to0$ and [birth §1](overlap_division_birth_dec25.md).
Use the same assumptions on the second word,
then reflect the **entire** second prescription
as in thermal forms (10). In particular a reflected
corner can now be the upper time corner. It is
not reset to the lower one on the reflected cell.
Each half uses the same measured tower within
that half, with the actual shared fluctuations.
The two restricted towers use disjoint births.

Use $r_\theta$ for the signed site reflection
on the chosen lift and $S=C\gamma_4$. By the
identity preceding thermal forms (16) and (15),
$$
        \overline{D(U^\theta)} S r_\theta
           = C D(U^\theta)^\dagger\gamma_4 r_\theta
           = S r_\theta D(U).
$$
Thus each equation has the same reflected
spin matrix as an ordinary field. Also
$S^T C^{-1} S=-C^{-1}$. Combined with the
preceding identity this gives precisely the
minus from odd reversal on both the mixed
pair and the equation self-pair
$F D C^{-1}F^T$ of [joint §1](overlap_division_joint_dec24.md),
where $F$ contains the pre-$D$ equation rows.
For the birth use the same calculation with
the reflected columns of joint (2),
$u^R_{p,l}=S r_\theta\overline{u_{p,l}(U^\theta)}$.
The weights and transports are real before
the complex test data are applied.
In particular the coefficient on two noisy
widths $h,h'$ is multiplied by
$a(\min(h,h')-1)/2$ before passage to the limit.

The action-dependent equation does not have
strict support as a polynomial in the original
variables. With $H$ the Wilson kernel and
$\Gamma$ the chirality matrix use, only in
the reading, the finite polynomial
$$
 \begin{aligned}
 R&=\lfloor\delta/(16a)\rfloor,\qquad
 D_R=\frac12\left(1+\frac{\Gamma H}{16}
          \sum_{\substack{0\le j\le R\\\mathrm{binomial\ series}}}
           4^{-j}\binom{2j}{j}(1-H^2/256)^j\right),\\
 \|D-D_R\|&\le 256(511/512)^{R+1}.
                                                        \tag{1}
 \end{aligned}
$$
Indeed $H$ has range one and on the whole
plaquette support the geometric series bound
in [heat §2](overlap_gram_heat_dec25.md) applies.
The paths have length at most $2R+1$. The
reflection identity holds term by term.
Use $D_R$ also in the self subtraction.
For large cutoffs every dependency is internal.
Use the incident contacts of [raw (1)](overlap_mixed_raw_dec25.md)
on the two actual words with the prescribed
choices of deletions. They contain no $D$.
All these columns have disjoint fine endpoints
between the halves. The same holds for the
noise columns. The separate and joint self
subtractions with $D_R$ agree, including
every order, since the cross block vanishes.

Here is an error bound independent of
cancellation between the two words.
Fix the period, coefficient degrees, test balls
of family §3 and auxiliary levels. Both changes,
using (1) and using separate instead of joint
equation corrections with the original $D$,
cost in normalized variation at most
$$
                C a^{-C'} (511/512)^{R+1}.                        \tag{2}
$$
This includes variation on the observed links.
Indeed expand the fixed elementary list in
original site coordinates. On a fixed torus
each number of terms and each absolute row
sum is bounded by a fixed power of $1/a$.
This follows from the counting bounds in
[equation (2)](overlap_mixed_equation_dec25.md),
the $O(1+N)$ levels, the $12(d/a)^4$ sites
and components and $\|D\|\le1$.
The same holds for the birth and contact
matrices, using $\|B_t\|\le1$.
An entry with a changed factor gains the
geometric tail in (1), also for the cross
self subtraction since the cross entry of
$D_R$ is zero.

For the remaining undivided Berezin integral
with a fixed number of site letters take
$l=0$ in [hybrid (1)](overlap_spectrum_hybrid_dec25.md),
blob **2d4ef2eb175175fe914cc68da798f009c1262496**.
This retains the entire open ket at $t$.
For raw letters expand the fine contacts and
the incident pairs with that ket as in raw (1).
A multiplication by an output row costs at most
its counting norm. The output contact exponential
has norm at most $\exp(C V_t)$ by the block
operator norm and its skew normal form, or use
raw §2. The current coefficient operator costs
$\exp(C' V_t)$ by birth (2). The product of these
factors with the $K'_t$ of hybrid is bounded by
a power of $1/a$ by moments §1. Equivalently
one may expand all new letters on the actual
$B_t$ slots at their fixed degree before using
hybrid. This gives (2) by telescoping even
with arbitrary bounded coefficient multipliers
on the gauge data. No inverse of $D$ at a
singular field and no truncation of the action
have been used.

## 2. The reflected measurement on the same integral

At a fixed physical period write $\mathcal M_+$
for the following linear operation on each
positive word. Use the measured factor of
[limits §§1–3](overlap_spectrum_limits_dec25.md),
blob **2f19428dc3e6a3ba6589a983ed6b1277fa321221**.
Integrate its observed products and evaluate
its elementary coefficients, leaving every
auxiliary argument and renormalized orientation
in the word. Bring the measured odd letters
together in their given order, keeping the
permutation sign. Convert their coefficient
to field order. An odd measured subword has
zero evaluation. In particular, on a word
with no residual letters or arguments the
answer is a number. The operation on the
negative copy uses the reflected graph, lifts
and ordering.

For any two such words $P,Q$ the limiting
reading at this period satisfies
$$
       \boxed{\displaystyle
       \langle(\Theta P)Q\rangle_d
          =\big\langle(\Theta\mathcal M_+P)
                         \mathcal M_+Q\big\rangle_d .}              \tag{3}
$$
The right hand side uses the actual joint
limit on the auxiliary histories, currents and
pairs. We detail why the proof for the measured
factor applies to the two different embeddings.

* The bounds up to [sewing §2](overlap_mixed_sewing_dec25.md),
  blob **0d6a9488e23f5b1585c1c9d9ba3f6696eb0f895e**,
  apply to the union. In the ordinary-list
  estimate, [hybrid §§1–2](overlap_spectrum_hybrid_dec25.md),
  site and flag bounds are unrestricted in
  position. Near a path endpoint the counting
  and selection argument uses coordinate
  monotonicity and the stated spans. They
  are unchanged on reflection. Neighborhoods
  of size $O(a^{-1/20})$ in lattice units
  around endpoints or selected stretches
  cannot meet the other half's paths at
  fixed margin. At each width the two
  root sets are disjoint. In the rotation
  estimates one may also apply the triangle
  inequality to the two column sums first.
  For the equation contacts one uses
  [local (4)](overlap_mixed_local_dec25.md)
  and [paths (1)–(2)](overlap_mixed_paths_dec25.md)
  on each row. No path in the other half
  is needed in estimating that one contact,
  since the remaining factors act by their
  operator norms in raw §2.
* The elementary replacement in
  [contacts §1](overlap_spectrum_contacts_dec25.md),
  blob **6b9c4d70be4cd2e6ff8b459dddc512e49795dd6f**,
  has **zero** opposite-half entries already
  in $M,N$ of joint (2), by disjoint supports.
  Within each half the actual tree cancellation,
  surviving straight runs, equality of ray
  anchors and local numerical matrix are the
  ones computed there in that half's coordinates.
  For example reflecting the six clovers negates
  just the electric planes and right multiplication
  by that column sign matrix leaves the
  color Gram matrix in moments §2 unchanged.
  Hence the polar output has the same column
  signs. The spatial frame uses only spatial
  leaves. Alternatively compute every local
  mean after a change of variables by the exact
  thermal reflection. By (17) of the thermal
  forms the vacuum expectations are conjugated.
  The variance estimate is made on each side
  separately against the same variation, using
  the reflected finite stencil in moments (1).
  The same argument applies to the small gauge
  means in sewing §2.
* Let $h$ be the variable comparison grid
  of sewing (1). Since $h\mid L^{N-s}$
  and $2p/a$ is a multiple of $L^{N-s}$
  for every fixed observing level $s$, the
  two width-$h$ **vertex grids** agree.
  The same holds for the intervening auxiliary
  roots in the gauge output. Keep the two
  different forests in the occupied regions.
  Their lower pieces live entirely inside
  disjoint width-$h$ cells with their own
  orientations, for $ah<\delta/4$.
  If only part of a cell is observed, complete
  the cell on that side. Each such cell
  contains at most one extra rounded vertex
  by the fixed distinct vertex separations.
  Along a grid line the descent from its
  assigned corner to that vertex is the
  corresponding straight subinterval also
  for a descending negative time digit.
  Thus the leaf integrations off the width-$h$
  grid in [angles §2](overlap_spectrum_angles_dec25.md)
  are on disjoint forests. The incidence
  argument of sewing §3 uses just the common
  grid, the end vertices and their actual
  subintervals. Use an unused run on each
  off-grid representative in its own half.
  No measured polygon or connector of the
  other half can use its bonds. A short
  terminal interval has its own off-grid
  endpoint as there. Extra unobserved grid
  edges can be projected away after the
  replacements. The resulting comparison
  is therefore (2) of sewing, with the two
  oriented readings on fine product Haar.
  In particular a one-bond discrepancy at
  a rounded tie within a half is retained.
* Under this last Haar law the two measured
  integrands depend on disjoint sets of bonds.
  All the limiting operations of limits §§2–3
  are made on each side. They include the
  common-width intersection integrals, the
  factor $\min(ah,ah')/2$ for positive widths,
  and the fourth power of the width ratio for
  two shrinking trees. In the reflected copy
  reflect actual rounded sites before taking
  limits. Its law is exactly the image of
  the positive Haar law by reflection.
  By §1 each field-order pair reverses to
  the conjugate pair. On $2j$ odd letters
  the reversal sign is $(-1)^j$, the same
  as the product of the $j$ pair signs.
  This gives the conjugate reading after
  reversal on every coefficient. Reordering
  the surviving measured block with the
  remaining letters now has even parity.
  These facts give (3) with the order in
  family §2, including the indicated sign
  for assembling the measured block.

The proof through sewing gives variation on
the graph and the fixed history, so integration
in (3) also accepts a bounded Borel coefficient
that depends jointly on these two arguments.
It acts on the measured graph first at fixed
auxiliary arguments. Gauge invariance of the
remaining word follows by changing variables
in the measured Haar integrals using the site
rotations in the original word. At a root shared
with an auxiliary link use its very same rotation.
Independent rotations at subdivision vertices
telescope with their inverses. The crossed
measured entries have no uncontracted color
at any interior vertex. Equivalently average
a complete invariant word over these rotations
before performing the integration. Its remaining
gauges are positive-side gauges only.

Apply (3) first on products with finite lists
of widths. The summable estimates of family §3
extend it at fixed degree to the allowed fixed
square-summable deterministic sums and joint
smooth tests by truncation and Fourier expansion
in positive-margin charts. For the Fourier
approximation the cutoff in each slot is
chosen inside the allowed positive region.
Take the union of the finitely many charts
in a matrix. These extensions use the same
sequence on all coefficients.

## 3. The resulting form

Equations (2)–(3), buffer (2) and current (3)–(4)
prove
$$
             [\,\langle(\Theta P_i)P_j\rangle_d\,]_{i,j}
                                      \succeq 0.                    \tag{4}
$$
In this statement the full words are gauge
invariant and the index set is any finite
set of positive-half labels. In the measured
algebra alone the matrix is
$[\overline{\mathcal M_+ P_i}\mathcal M_+ P_j]_{i,j}$.
The quotient there is one-dimensional,
generated by the unit. In the joint algebra
the null space is the inverse image under
$\mathcal M_+$ of the null space of the
remaining reflected form, by (3) with $P=Q$.
This latter form has not been assumed to
have rank one.

For compact measured observations alone with
fixed widths and microscopic widths, the
coefficients on the right of (3) stabilize
as the torus grows after the fixed-period
limits. Indeed disjoint bonds remain disjoint,
and all overlaps, lifts and local integrals
on the fixed chart are unchanged. One can
use the same diagonal as
[expanding §1](overlap_mixed_expanding_dec25.md)
after increasing its onsets for the indicated
finite degrees and support sizes. For growing
periods the constants of (2) may be paid at
each fixed period before increasing that period.
The remaining auxiliary and current form in
(4) still requires estimates uniform in $d$.
No such estimate follows from (3) alone.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
