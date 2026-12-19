# An ordered contact expansion with the individual Wilson current sums intact

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
Use [thermal contacts §§1–4](wilson_thermal_contacts_dec19.md),
[the original fields (1)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md)
and [the weighted row bounds](wilson_spread_rows_dec19.md) at
**ed690135f5306bac68c7bc6bb7f6728e9d0c3408**.

## 1. Inverting the partitions of a shared temporal leaf

Take the signed thermal prescription of the row bounds. Use any
ordered list of $k$ clover–gluino components divided by $g$, with
bounded spinor readouts. This includes the probe, $S_\mu/g$ and
$T_0/g$ of the [Ward prescription, §1](../team_20261124/b08/README.md).
Each label has a fixed center time, a spatial sum with its own
profile $f_i$, and one original canonical gluino.
Expand the four leaves, directions and spin types. Keep the
adjoint metric contraction of each independent row until it
is either used as a full row or carried by a contact tensor.
We will separate labels by actual derivative operations. In
particular we impose **no exclusion on nearby centers**.

Fix the temporal links on one transition. Let $U,V$ be its
initial and final spatial variables. At one end of one spatial
bond let $q_0$ be the common half trace of the leaf and
write its oriented loop as $q_0 1+2q^j T_j$ in the Pauli basis
$T_j=-i\sigma_j/2$. For an incoming bond use the right
derivative, for an outgoing bond the left derivative, always
at the center of the gluino. With $d_i=D_i/\sqrt\beta$ for
this derivative in the indicated color and
$$
 S=\beta\sum_{e\ {\rm spatial\ bonds}}(q_{0,e}-1),\qquad k_\beta=e^S ,
$$
a temporal entry $q^j/(2g)$ is $\pm d_i S/2$.
Indeed in a common frame $D_U q_0=q^j/2$ for $VU^{-1}$ or
$U^{-1}V$ in the respective frames, and $D_V q_0=-q^j/2$.
Inversion of the loop changes the imaginary sign. Use the
actual sign and keep the opposite-end skew adjunction of
[thermal contacts §2](wilson_thermal_contacts_dec19.md).

For any ordered list $I$ of these labels write $d_J$ for the
composition in inherited order on a sublist $J$. Order the
initial endpoint derivatives first and the final ones last.
For a collection $\mathcal B$ of disjoint subsets of $I$ of
sizes at least two, write $I'$ for the complement of their union.
Then
$$
 \boxed{\displaystyle
 k_\beta\prod_{i\in I\ {\rm labels}}(d_iS)
    =\sum_{\mathcal B\ {\rm collections}}(-1)^{|\mathcal B|}
         \left(\prod_{J\in\mathcal B\ {\rm blocks}}d_J S\right)
                      d_{I'} k_\beta .}                             \tag{1}
$$
The empty collection is included. Expand $d_{I'} k_\beta$ by
the ordered product rule into set partitions, as in thermal
contacts (3). For any resulting full partition with $b$ blocks
of size at least two, choosing which of those blocks came
from $\mathcal B$ gives coefficient $(1-1)^b$. Even for a
repeated generator at a common endpoint the order within
each block is unchanged. No derivative in $d_{I'}$ acts on
the displayed coefficients.

Each nonzero block of size $s\ge2$ in $\mathcal B$ uses one
spatial bond of this transition. Its entries cost at most
$C^s\beta^{1-s/2}\le C^s$. Differentiating the loop inserts
generators into its two spatial matrices and preserves just
one pair of fundamental temporal matrices. Keep one static
pair on that bond per block. The residual derivatives act on
the original convolution kernel. At the final endpoint they
become derivatives in reversed order with a minus per derivative.
For example a kernel $a(U)b(V)D_V k_\beta(U,V)$ gives
$-a K D b$ in the endpoint frame, with $b$ a multiplication
**to the right** of the operator $D$. At the initial endpoint
the order is $a D K b$. These identities hold with the site
action inside $K$ before temporal integration. Each endpoint
derivative commutes with the convolution square root on its
own side. The remaining site action and all the static
entries integrate to the simultaneous Gauss projection by
[the temporal Haar calculation through (38)](../wilson_physical_flux_current/ward_compression.md).
This keeps the temporal holonomy and every shared transition,
including a marked full circle.

## 2. Slice ordering which does not discard uncontracted summands

A slice between the two kinetic square roots now has the form
$$
                      d_{\rm left}\ C_*\ d_{\rm right}.
$$
Here $C_*$ contains the spatial endpoints from (1), the magnetic
leaves, the scalar magnetic weight and one coherent integral of
all the original gluinos at this time, in their actual order.
The matching gluino of each derivative is on **this** slice.
We work on unrestricted gauge and Fock spaces with all tensor
legs, before restricting the complete maps at the cuts.

1. Move the right list to the left by $C_*d=d C_*-[d,C_*]$,
   preserving the order of the surviving sublist. A spent
   derivative acts on the multiplication. Its original row
   remains inside.
2. In the resulting left word, put derivatives matched with
   annihilators first. Process in word order, maintaining a
   first list of annihilator derivatives and a second list of
   creator derivatives or brackets. Append each creator derivative
   to the second list. For an arriving annihilator derivative $d$
   use the exact identity on that second list
   $$
     P_1\cdots P_s d
     =dP_1\cdots P_s+
       \sum_{\substack{1\le j\le s\\\mathrm{list\ positions}}} P_1\cdots P_{j-1}[P_j,d]P_{j+1}\cdots P_s .
   $$
   The sum is over the $s$ positions in the list. In the first
   term append $d$ to the first list. In each other term the
   bracket stays at the old position in the second list and
   **all** its original gluinos remain inside. A nonzero bracket
   uses the same action at the same end of the same bond.
   Left and right actions commute. For the two equal actions
   the structure tensor is respectively $-\epsilon_{jli}$ or
   $+\epsilon_{jli}$ in the orthonormal adjoint metric under
   the convention of thermal contacts §3. A bracket with $s$
   original labels is a sum of single $d$ operators with a
   tensor coefficient bounded by $C^s\beta^{-(s-1)/2}$.
3. Move this second list to the right of the multiplication by
   $d C_*=C_*d+[d,C_*]$. Spent derivatives again stay with
   their rows inside. The only unspent brackets are on the
   right. Each has size $s\ge2$ and can use $D^j/\beta$ with
   the remaining factor $\beta^{-(s-2)/2}$. Leave its adjoint
   color index on that side until the multiplication contracts
   it. For each unspent single derivative extract its matching
   canonical operator through the like-type list, with its
   permutation sign, to the left for annihilators or the right
   for creators. This commutes with the kinetic convolution.
   The resulting ordered products have exactly the one type on
   each side required by [weighted rows §2](wilson_spread_rows_dec19.md).

In this procedure a no-bracket term is kept at **all**
positions, including those where the bracket is also nonzero.
The same holds for a term in which a derivative passes a
multiplication without being spent. The reverse assertion would
impose position restrictions on the remaining sums.

## 3. Products inside the multiplication

Use the ordered product rule for all derivatives spent on $C_*$.
Each derivative of its coherent integral acts on the exponential
before integration. A hit on the spatial hopping exponent inserts
the corresponding two-row term in the same integral by
[the source rule (4),(8)](signed_pressure_dec12_inputs/source_transfer_theorem.md).
The original rows are independent of the spatial links.
All inserted pairs are even. Further hits can differentiate
that same hop. The scalar magnetic exponent is treated by its
ordinary product rule. In particular the list of coherent
operators is sorted just once, with the derivative insertions
retained. Equivalently all hits can first be taken on the
ordered original multiplication and the outside rows extracted
last. A left or right derivative never differentiates a constant
canonical operator.

The following costs are for one term of a differentiated
exponent or one preexisting entry, with $s$ the total number
of original derivative labels spent there. A bracket of size
$j$ counts $j$ thanks to its coefficient in §2.
$$
\begin{array}{c|c}
 \text{factor}&\text{absolute coefficient bound}\\ \hline
 \text{fermion hop, }s\ge1 & C^s\beta^{-s/2}\\
 \text{spatial gauge exponent, }s\ge2 & C^s\beta^{1-s/2}\\
 \text{magnetic clover entry divided by }g,\ s\ge1
                         & C^{s+1}\beta^{(1-s)/2}\\
 \text{spatial endpoint of a block of (1), }s\ge1
                         & C^s\beta^{-s/2}\ \text{times the block bound}
\end{array}                                                        \tag{2}
$$
Every derivative inserts a fixed generator. The single hit on
the spatial gauge exponent costs $C\sqrt{\beta E_f}$ for that
face by the differentiated half trace. An unhit magnetic entry
costs the same by the quaternion formula. In the last row the
endpoint bound means the **a priori** coefficient estimate in
§1, also when an undifferentiated matrix entry itself vanishes.

Join all labels participating in a common block of (1), a
common bracket, a common differentiated exponent summand or a
hit on an existing entry, including the labels supplying the
entry. Call the nonsingleton labels fixed for the spatial
estimate. Every fixed label has its own original gluino still
inside its center's multiplication. Each has another fixed
label within two cyclic time steps and ten spatial steps.
Indeed the block of (1) uses the two ends of one spatial bond
at its two times. Brackets are at one center, and a hit is
on one hop, one face or one of those same spatial matrices.
One only needs a neighbor in this list, even if successive
joins make a longer connected component.

The independent labels are exactly the following.

* An unspent single derivative gives the matched row $X(f_i)$
  of weighted rows §2, with its canonical spin and sign.
* An unhit magnetic leaf or a single derivative on one gauge
  exponent summand gives an odd one-row block, with the face
  bound just proved.
* A single derivative on one hopping exponent summand gives
  an odd three-row block with bounded coefficient.

Every such label is summed over its full profile, even at sites
already used by fixed labels or other independent ones. The
ordered identities (1) and §2 hold before testing any coincidences.
The Grassmann signs for a fixed choice of types and interchanges
depend on label order, never on whether two coordinates agree.
All choices of incident faces and hops for an independent row can
be listed by translations. Thus these sums factor by multilinearity,
with the order retained. In the middle, use the one compression
[joint odd blocks (3)–(5)](wilson_joint_odd_blocks_dec14.md)
on the entire list. At a spatial configuration absorb the
coefficient bound of each independent middle block in its profile.
The resulting squared profile norm is bounded by $C H_i$ of
weighted rows §3. We obtain for the relative multiplication,
with the factors $B^{-1/2}$ on both sides,
$$
       \left\| B^{-1/2} C_{\rm remaining} B^{-1/2}\right\|
          \le C^{k_*}\prod_{i\ {\rm independent\ middle}} H_i^{1/2}.
                                                                         \tag{3}
$$
Here $k_*$ counts participating labels on this slice and labels
supplying temporal block endpoints there. In the full product
these counts sum to at most $3k$. Fixed rows, two-row insertions
and static endpoint contractions cost a constant per participating
label. One can expand these finite tensors in orthonormal bases
for the norm bound. Their covariance is retained when applying
the invariant restrictions. This also gives (3) for rectangular
maps. No positivity of a marked coherent matrix is assumed.

## 4. Counting nonzero terms

If more than twelve fixed labels have the same spacetime center,
their original linear forms at that site have exterior product
zero. All are still in the middle coherent integral. Spending
derivatives there only appends pairs or differentiates scalar
coefficients. Equivalently the fixed list must repeat an annihilator
or creator after expansion in canonical coordinates. Thus we may
apply the twelve-label test **to the fixed list alone**.
No test involving the independent centers is needed. In particular
no exclusions need to be restored by dividing a random restriction
probability.

At fixed positions of this list the number of terms, before
the unrestricted sums of independent labels, is at most $C^k$.
Here are details of the uniformity.

* Choosing types, spins, which labels are fixed, and the independent
  label outcomes costs a constant per label. A spatial bond on a
  transition sees at most $48$ fixed temporal labels, from its
  two ends at two times. The possible collections in (1) on the
  nonempty fixed lists therefore cost at most a constant per label.
  Unselected derivatives remain in their original order, even
  if an independent center eventually uses this same bond.
* In the passage from right to left or back, for each derivative
  there is one pass term and one hit term before the product rule.
  In the bracket insertion at most twelve positions from the fixed
  list can match the incoming action at a site. A bracket with
  an independent label would by definition put that label into
  the fixed list. Thus each arrival costs at most thirteen choices
  for this step. There is only one no-bracket term, regardless
  of the number of intervening positions.
* In each hit on a product, the derivative belongs to a definite
  bond. It can select a bounded number of incident exponent terms,
  or a matrix entry or previously hit term involving that bond.
  In the latter two cases all other participating original labels
  are fixed within the indicated bounded neighborhood. The
  twelve-label test bounds their number there by an absolute
  constant. The ordered Leibniz expansion can assign these
  targets successively in differentiation order. This counts
  multiplicities even if several targets have equal entries.
  A singleton hit on an exponent has its own finite translation
  list as in §3. The numbers of additional rows, finite color
  indices and matrix products are at most linear in $k$.

The list of static ends at each transition has bounded incidence
for the same reason. At most $48$ pairs per spatial bond come
from (1). Each residual bracket is at one site and needs at most
two further pairs for its one exposed adjoint component as in
[weighted rows §3](wilson_spread_rows_dec19.md). Choose the positive
bond of direction one there. There are at most twelve such
brackets at any one site on its slice. Hence $D=2000$ suffices
also when including both adjacent slices. One may use $D'=24$
for the number of fixed angular operators per bond of a half,
since the bracket uses its original center. The total number
of pairs, counted over all marked halves, is at most $6k$.
Indeed a temporal block supplies one pair on each of two halves,
and a bracket supplies two pairs on its own half.
These are fixed choices for the exponents of
[weighted rows (1)–(4)](wilson_spread_rows_dec19.md), independent
of the number of currents.

## 5. The spatial sum

At time $t$ write $n_t$ for the number of labels and $c_t$
for its fixed count. The sum of the absolute profile products
on the fixed list is bounded by
$$
                     C^k\prod_{t\ {\rm times}}\sqrt{c_t!}.          \tag{4}
$$
For this estimate use just $\|f_i\|_2\le1$. Indeed every fixed
vertex has a fixed neighbor in the indicated spacetime graph.
Use [sheet series (5)](wilson_sheet_series_dec14.md). In detail
take a maximal matching, divide the vertices into left and right
ends and unmatched vertices, and put
$D_t=\sum_{u:\,d(t,u)\le2\ {\rm times}}c_u$, where $d$ is cyclic
distance. The number of matchings for fixed parts is bounded by
the geometric mean of the products of $D_t$ on the two end lists.
Each unmatched vertex must neighbor a matched endpoint. Sum
it first on at most $C D_t$ sites at cost $C\sqrt{D_t}$.
Each matched pair costs $C$ by Cauchy–Schwarz and the bounded
spatial neighborhood. The choices of parts cost at most $3^k$.
This yields $C^k\prod_{t:c_t>0}D_t^{c_t/2}$. Use
$\sum_{t\ {\rm times}}D_t=5\sum_{t\ {\rm times}}c_t$, weighted
arithmetic and geometric means on $D_t/c_t$, and $j^j\le e^j j!$
to obtain (4). There is no sum here over the positions of the
independent labels.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
