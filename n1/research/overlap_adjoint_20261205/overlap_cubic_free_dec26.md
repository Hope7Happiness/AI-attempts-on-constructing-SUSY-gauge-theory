# Open coefficients of separated pairs through dimension five

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**.

* [Columns (1)–(15)](overlap_cubic_columns_dec26.md)
  **9bff64316881f4171cb42c547ecae0c6d7ffc640**.
* [Response (1)](overlap_cubic_response_dec26.md)
  **3a71fd8ea02fc89c7c70db7bebec124a8efd65ac**.
* [Chain (2)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Pole (1)–(3)](overlap_window_pole_dec25.md)
  **4aeccfbd196154aa6a6885ee2e334b5fca5e0674**.
* [Bands (2)–(5)](overlap_occupied_bands_dec24.md)
  **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
* [Odd step (1)–(2)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Higher action §§2–3](overlap_higher_action_dec26.md)
  **291da9587c301e16e86a6a5c23bbd411f8a86413**.
* [Stencils (1)–(5)](overlap_composite_five_dec25.md)
  **887396f0de5db114c2be7fd4cd506b53b65eb821**.
* [Profile derivatives (1)–(10)](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621**.
* [Step (1)–(4)](overlap_composite_step_dec25.md)
  **00e1f47fca40616f1b903db9a731aa1e24dd7e00**.
* [Short distance (1)–(20)](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
* [Generation (2)–(15)](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Stationary (1)–(3)](overlap_occupied_stationary_dec24.md)
  **be6db9289afcec35ad04616a858153b785a437dd**.
* [Rectangular (2), (6)–(7)](overlap_occupied_determinant_dec24.md)
  **99ccc444c8cc938df7160bc6f07061d8c77ef898**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Collisions §§1–3](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.

Use the fitted massless four-axis antiperiodic histories
and the estimates of these notes, including [November Theorem 8.1 and §122.2, pp. 47–48 and 992–994](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Keep the exact scalar extraction, signed paths and
undivided coefficients. This calculation uses ordinary
field products at positive separations. Its finite
reading spaces include directions which could be
zero after passage to physical fields.

## 1. The coefficient being computed

Use generation (4), with either mark chosen to
carry the variable test $g$. Call this mark the
anchor. Assign the mixed coefficient to its incident
root at the first reunion, and to parents thereafter.
Its variable profile sites are descendants of this
root. The relative profiles $\phi,\chi$ are smooth,
compact and separated, as there. Use the single
profile derivative units of columns §1, with the
same change at zero back to the original coordinates.
Take the normalized inputs of dimensions at most
$9/2$ in the following table, on profiles at the
scale $a_q$. The notation gives the **letters**
of the stencils. A dot between two letters
means the original color contraction. All triples
have their alternating color contraction.
A derivative on a letter denotes the specified
centered covariant difference. For the second
derivatives use the symmetric stencils. No
quantum field equation is imposed on these lists.
$$
\begin{array}{c|c|c|c}
 \text{first mark}&\text{second mark}& w&
                  \text{possible surviving pairs of types}\\\hline
 F\cdot X& X\cdot X&9/2& F,X\\
 XXX&X\cdot X&9/2& X,X,X\\
 XXX&F\cdot X&5&F,X,X\\
 F\cdot F&F\cdot F&5&F,F\\
 X\cdot X&X\cdot X&5&X,X\\
 X\cdot\nabla X&X\cdot X&5&X,\nabla X\ \text{or}\ X,X
\end{array}                                                        \tag{1}
$$
Here $w$ is the desired top dimension. In particular
the second line uses an independently specified
three-gluino field. The assertion that it can be
obtained from products of old fields will be made
separately.

In stencil coordinates let $\sigma_q$ multiply each
direction by $h^{n_\lambda}\widehat S_q^{n_F}$,
where $n_\lambda$ counts gluinos, $n_F$ curvatures
and $\widehat S_q=t_q\sqrt{\beta_q}$. These are
the factors of short distance (3)–(5) on each
letter, including those under differences. Thus a
normalized single with top direction $v$ has array
$D_q^{(d)}\sigma_qv$ at $q$, and at the bare level
uses the true lifted single, including all its
lower terms. Extract single scalars as in collisions.
Use $K_s,B_s$ of columns §3 with the indicated
two marks.

**Lemma 1.** For all such pairs, also for arbitrary
linear combinations of the same input dimensions
of unit size, there is a vector $v_q$ at zero
defined by higher action (6) with top $w$. Write
$c^{[q]}=a_0^4\mathcal L_{q,0}v_q$ as in columns.
Uniformly in $N>q$ and the period,
$$
  |c^{[q]}|\le p_q,\qquad
  |K_s-\mathcal D_s[\mathcal L_{q,s}^{-1}c^{[q]}]|
                \le p_q L^{-\eta(q-s)}\quad(0\le s\le q),           \tag{2}
$$
where $\eta=7/5$ for $w=9/2$ and $\eta=17/10$
for $w=5$. For constant profiles locally, the
top coordinate of $\mathcal L_{q,s}^{-1}c^{[q]}$
is therefore the final block of
$$
     \big(P_d D_s^{(e)}(1)\big)_{d,e}^{-1}
                           \big(P_d K_s(1)\big)_d                  \tag{3}
$$
up to the error in (2). The indices run through
the dimensions of the output parity up to $w$.

**Proof.** The map from a derivative coordinate
to a constant test is zero unless the derivative
order is zero. Thus (3) follows from the unit
lower triangular system of profile derivatives
(3), using (2). To prove (2), at one center the
single bound per root above $q$ is
$p_q L^{51(s-q)/100}$. This uses (9) of profile
derivatives on each lifted direction and the
derivative product rule since $a_s/a_q\le1$.
The extra growth of the higher single compared
to short distance Lemma 1 is exactly allowed
in higher action (4). The separated-support gain
there gives $|K_q|\le p_q$ after the sum of the
centers. The total norm at one center at $q$
is bounded by $p_q$ for each single and for
the pair. Below $q$ for each single the total
norm, including any scalar newly extracted,
is bounded by $p_q L^{-29(q-s)/10}$, by the
one-root estimate in stencils (4) at the
least dimension. One common center costs
at most $C p_q(1+n)^4L^{4(q-s)}$ for cover
$n$, as in columns §3. This gives the forcing
$|B_s|\le p_q L^{-9(q-s)/5}$ and the identical
bound for its extracted scalar. The zero-reading
step after summing children and projecting costs
$C L^{-3/2}$ or $C L^{-2}$ by columns (1).
Thus both choices of $\eta$ are strictly below
the forcing and the contraction exponents and
strictly above the corresponding lift exponents
$51/100,101/100$. Apply the two geometric sums
of higher action (6)–(7). This proves (2).
The mean of an individual mark can be changed
by a scalar without changing the two-label
logarithm. The effect on the product itself
must still be estimated. $\square$

### The free expression

At a displacement $z$ in units of $a_q$, put the
anchor at zero and the other mark at $z$. Use
the profiles in this order so that the relative
weight is the integral of the product of the
profile of the other mark at $y+z$ and the
anchor profile at $y$, over $d^4y$. Keep the
order of the two marks in (1) even when the
second mark is chosen as anchor.

Make one **cross** contraction of the free
polynomials of short distance (4). Differentiate
the contracted kernel on the indicated argument
when that slot carries a difference. Use the
ordered $X$ covariance in source order, with
the sign for bringing the slots together.
Include $(-1)^{b(b-1)/2}$ for moving the $b$
odd label variables to the left in the
exponential, as in collisions §3. Leave all
remaining letters open. If their total dimension
is $d$, translate just the remaining unanchored
letters to the anchor by the homogeneous Taylor
term of order $w-d$. Thus for one such letter
the three possibilities are
$$
       1,\qquad z\cdot\partial,\qquad
                  \tfrac12(z\cdot\partial)^2 .                     \tag{4}
$$
The first entry in (4) means no translation
derivative. In a remaining triple the order
is zero. Use the symmetric derivatives, the
linear Bianchi projection and the original
slot ordering in writing the answer in $V_w$.
Integrate against the relative weight just
specified. Denote this vector by $v^0_w$.
If no cross contraction is possible the answer
is zero. This calculation keeps total derivatives
in the letter slots. It does not integrate a
differentiated letter by parts onto the profile.

**Theorem 2.** For the pairs (1), with
$K=\lceil(1+\log\log x_q)^3\rceil$ and
$N>q+K^2$,
$$
              |\sigma_q^{-1} c^{[q]}_{w,0}-v^0_w|
                               \le C L^{-K/2}.                       \tag{5}
$$
The estimate uses the full coordinates of
the top block before taking separated field
classes. Different choices of the anchor give
different coordinates. Only the field tested on
the chosen profile is approximated in (2).
In particular no claim of an independent physical
field for every coordinate follows from (5).

## 2. Reduction to the flat interval

Use $H=K^2$, $t=q+H$, $j=q-K$ as in columns
(11). Unlike the calculation of the first
interaction term, (5) will require only a
zeroth-order comparison. The raw stencil of
the flat comparison at $t$ can therefore be
used in place of the stationary column there.
We give the bounds needed for this change.

First the estimate in columns (6) holds also
for $d=4,5$, with the error $C L^{-cH}$ for
$j\le s\le q$ and any fixed positive $c$
sufficiently small. Use the same restart at
$\min(N,s+\lceil(1+\log\log x_s)^6\rceil)$
and the flat Wick operation of short distance
(13), keeping scalar extraction on every
single. To check the additional cases, the
two-curvature and two-slot terms give at most
a scalar and the two open arguments. In the
three-argument term $FXX$ the only possible
internal contraction would trace the alternating
color tensor. Hence in all cases propagate just
the open arguments for the nonscalar part of
a single. At each initial site the lower tests
are zero by stencils Lemma 1. A projected
polynomial slot test is carried to the scaled
projected polynomial of the same degree plus
lower tests by stencils §2, including through
degree two. The statement for a curl through
degree one is the stationary column calculation of odd
step §2, also obtained by differentiating
its principal alias twice. To be explicit, in
the principal alias at coarse momentum $p$
the linear potential multiplier is $L^{-1}$
at zero. A derivative on this multiplier
instead of on the wave lowers the degree
of a potential by one. Nonprincipal aliases
vanish with their first two derivatives.
Thus on a linear curl the highest term is
$L^{-3}$ and on a constant curl it is $L^{-2}$.
The extra ratio in the scaled units is exactly
$t_s/t_{s+1}$. Corrections from a change of
origin also lower the degree. Consequently
on all descendant paths the lower readings
stay zero, and on the constant profile the
top reading is multiplied by $L^{-d}H_d$
at each step. This includes the mixed test
with one curvature and two constant slots,
since the leading two-slot polynomials without
a curvature have no link derivative in the
flat comparison.

The exponential length estimates for single
terms in columns §2 apply with two curl rows,
two ends or one curl row and two ends.
At the initial level a finite difference is
a fixed list of shifted coefficients. A link
derivative of a transport on that stencil
costs $p_s t_s$ on a regular chart. The first
or second centered difference of a slot or
a curvature therefore uses its ordinary flat
difference there to the accuracy of columns
(4). For two curls use also the contraction
of the noises in short distance (13). Its
constant part goes entirely to the scalar.
A closed slot pairing on the identity chart
is removed in the same way. The change in
the contraction on the chart costs at most
$p_s t_s$ by the proof of short distance
(14), also in the cubic norm as in columns
§2. In $FXX$ a change of the otherwise
traceless pairing can be estimated at this
same price. Thus the two errors of the
restart proof of columns (6) are again
$C L^{-(r-s-2)/20}$ when restarted at $r<N$,
zero for this part if $r=N$, and
$p_s^{C(1+r-s)}x_s^{-1/2}$.
This proves the stated bound. In particular
the top product going from $q$ down to $j$
has matrix
$$
          L^{(4-w)K}\big(1+O(L^{-c H})\big).                        \tag{6}
$$
The product of the $H_w$ differs from the
identity by at most $p_q/x_q$, by telescoping
as in columns (7). We decrease $c$ to absorb
the interval length. Constants $c>0$ below
can decrease finitely often.

For all single comparison columns in (3)
at $s=j$, use a common start at $t$ with
the compact regular stencils. Replace
$D_j^{(e)}(1)$ by the flat columns normalized
as above. The error in the readings is at most
$$
              C L^{-c H}+p_q^{C(1+H+K)}x_q^{-1/2}.                  \tag{7}
$$
Indeed profile derivatives (10) compares
the two actual starts, and the flat estimate
just proved compares the second with its
model through $H+K$ steps. Here and below
when referring to a flat column we use
its full cover reading, setting a link
derivative of a zero-curvature term to
zero. The difference of an actual
covariantization is included in the second
bound of (7). The inverse in (3) is bounded
for the actual columns. The same is true
for these flat columns by (7) and finite
triangular inversion. For a bare input
use its first-step interpretation in
columns §2.

Next compute $K_j$ starting at $t$ with
these compact regular stencils, setting
its mixed input there to zero and fixing
the same single directions **at $q$**.
The error in the true mixed array is at
most $p_q L^{-cH+C K}$. Here are details.
The difference of the two starts in their
normalized columns is bounded by profile
derivatives (10), with the single-variable
scale of columns (1). Above $q$ the changed
lift of each single through level $s<t$
therefore costs at most
$$
       C p_q L^{51(s-q)/100} L^{-(t-1-s)/20}.
$$
In the proof of (2) this extra factor is
retained up to the midpoint $q+\lfloor H/2\rfloor$.
Beyond the midpoint use the cover bound of
higher action (4) on both calculations. At
the midpoint $E_s$ there exceeds every
fixed multiple of $H$. Between the midpoint
and $q+K_0$ the cover gain pays both growth
factors as in columns (14). The remaining
$K_0$ steps cost a scale polynomial. From
$q$ down to $j$ the linear cost on the
mixed bound after summing the centers is
at most $CL$ at each step. The two single
differences propagate by the ordinary
linear total estimate, with the same
factor $L^{-cH}$ at $q$. Thus the forcing
costs at most $p_q L^{-cH-9(q-s)/5}$
at level $s<q$. This proves the error.

Finally replace this restarted pair by
the **flat** logarithm with the compact
stencils at $t$. Its initial weight per
site of each mark of dimension $d$ is
$$
       L^{(d-4)H}                                                    \tag{8}
$$
on the gluino slots and the curl of
$\sqrt{\beta_q}\log U$, all in level-$t$
lattice units. An initial centered
difference still acts in those units.
Indeed the flat top inverse uses (18)
of short distance, and the $t_t$ and
$h$ factors cancel on the stencils.
All lower inverse terms vanish in the flat
calculation. The difference of the two
sets of inverse factors, including the
true lower triangular terms in profile
derivatives (8), is bounded by telescoping
with the one-step comparisons just proved
on the restarted interval. This costs
$p_q^{C(1+H+K)}x_q^{-1/2}$, allowing all
powers $L^{C(H+K)}$ here. The variable
test is locally constant in (3). The
relative cutoffs of the pair remain
in place. At the fine end the lower
profile-derivative terms of a changed lift
also obey this estimate because $a_t/a_q\le1$.

For this last comparison one must propagate
the mixed logarithm as well. At fixed center,
use the total norms and the proof of short
distance (13a)–(14b). For two marks from
(1) every nonempty cross matching leaves
a scalar, a quadratic or a cubic. The
only extra cases in that proof are a
three-slot term against two slots or
one curl and a slot. There is at most
one surviving crossing in positive degree:
two crossings in the first case trace two
indices of the alternating color tensor.
The open three-letter terms have that
tensor and cannot contract internally
at the next flat step. The length estimate
uses the two or three output distances,
each paid by a fixed multiple of the
incoming length divided by $L$ and by
the exponential row sums on the outgoing
side. One crossing kernel joins the two
positions, with both roots summed in
the total estimate. The elementary estimates
on the actual unmarked occurrences, changed
masks, scalar extraction, conditional law
and covariance over tags are those of
short distance (14), now with at most five
initial letters. The extra factors for the
cubic directions and weights are paid
as in columns (4). In particular there is
no replacement of the gauge noise by zero.
At the next step the mixed error is estimated
by the ordinary marked linear estimate, and
a product error by the true bilinear bound
with one changed single. Consequently
the single comparisons obey linear
recursions with factor $p_q$ and the mixed
comparison has also a product of the two
single bounds times $p_q$, after division
of each error by $x_q^{-1/2}$. The initial
root counts are at most $C L^{4H}$ per
mark. The center count at $j$ costs at
most $C L^{4K}$ times a scale polynomial
with a spare cover. This gives the same
bound $p_q^{C(1+H+K)}x_q^{-1/2}$ in the
per-root readings of $K_j$.

All these comparisons remain negligible
after multiplication by $p_q L^{C K}$ for
any fixed $C$. Indeed $H=K^2$ and
$(H+K)\log p_q=o(\log x_q)$. The true
$K_j$ costs at most $p_q L^{C K}$ by
(2) and the triangular forward steps.
Thus the error in (3) caused by all the
replacements of this section, also after
the inverse of (6), is bounded by
$C L^{-c' H}$ for some $c'>0$.

## 3. Completing the crossing contraction

For the nonscalar part of the flat two-mark
logarithm, sum the possible levels of the one
surviving crossing. The result is obtained by
the following rule.

* At $t$ make the cross contraction with the
  **full** free covariance there, sending all
  the remaining slots and curls to $j$ by
  the composed open maps.
* Subtract the same term in which both marked
  tensors are sent entirely by the open maps
  to $j$ before making the crossing there
  with the level-$j$ covariance.

Indeed the free covariance of two arguments
is the covariance of their open images plus
the fixed-output contraction. This is short
distance (15)–(16) on two arguments. For
curls use the independent Gaussian in (1)
of the response calculation, equivalently
the covariance decomposition in short distance
Lemma 4. For projected slots apply rectangular
(7) and the preserved bra in chain (2) to
these two arguments. The latter identity holds
with any creation and removal tests, by
evaluation of rectangular (2) on the filled
test. Take the cover limit. The remaining
massless symbol has bound $C(1+|k|^{-1})$.
Iterate the covariance difference while sending
the other open arguments linearly. Internal
pairings of a single give a scalar already
removed, or zero in an alternating tensor.
For two bilinears two crossings give only a
scalar. For three against two letters the
two-crossing alternative is zero by color,
as seen in §2. Any internal pairing of the
last two letters of a surviving quadratic
also gives only a scalar. Thus this telescoping
identity applies to every positive-degree
reading in (3). It preserves the sign of
bringing the two slots together in the
original order. The assignment of the final
root to the anchor gives the same parent at
$j$ irrespective of the level of the crossing.

For a projected initial slot the full crossing
can be replaced by the raw centered free
crossing at the cost of an exponentially
small kernel at the separation in question.
For precision, a raw creation on the reference
wedge equals its empty-band creation, and a
raw removal equals its occupied-band removal.
In a product the discarded parts must first be
moved through the other letters. Their terms
are the canonical anticommutators, entries
of the band projection or its complement.
They have exponential position decay by bands
(3)–(4). At the flat point the reference
displacement is zero. The initial stencils
have bounded extent. A discarded contraction
between the two marks is therefore bounded
by $C e^{-c_L\delta_1 L^H}$ for support
distance at least $2\delta_1 a_q$. The
possible loss $p_q^{C(1+H+K)}$ is harmless.
Internal changes in the two-slot mark are
scalar and the ones in a triple vanish
by the alternating color tensor. On the
remaining open arguments a preceding
projection is the identity on the open
row. There is no contact added between
the marks.

The second term of the rule has per-root
readings at most
$$
                         p_q L^{-9K/5}.                            \tag{9}
$$
To verify it, fix the center. The two full
open single tensors at $j$, with the joint
position moments up to degree two needed
for (3), separately cost at most
$p_q L^{-29K/10}$ in absolute sum. Here
are the details of extracting these bounds.
At $q$ the restarted true singles have total
cost at most $p_q$. The ordinary one-root
bound used in Lemma 1 applies thereafter.
The last comparison of §2 on each single
at a fixed center has error at most
$p_q^{C(1+H+K)}x_q^{-1/2}$. On the short
entries at $j$ take at identity the tensor
with the required slots, and for a curvature
argument its first link variation, for two
curvatures the mixed second variation of the
scalar. Vary the logarithms in units
$\beta_q^{-1/2}$, bounded by $C t_j$.
For the curl this gives its **link**
kernel. The scalar extraction did not
change the Hessian. On the projected slots
take the absolute coefficients with the
free band projections. They have bounded
moments. These operations cost at most
$p_q$ times the cubic norm by the argument
of short distance (12c): the number of
directions and the fixed position powers
on cover $n$ cost a polynomial in
$(1+n)(1+b_j)$, paid by a spare exponent
and $p_q$. One can cut each ideal
tensor first at connected length
$\delta_L b_j$. Its discarded moments
cost $p_q^{C(1+H+K)}e^{-c_L b_j}$ by
the kernel bound of §2. On this ball the
derivatives of the covariant realizations
give just the desired tensors to the stated
accuracy, since an inverse transport
variation acting on an explicit zero curl
is zero and the remaining changes of
the ordinary slot kernels cost $p_q t_j$.
These two errors are smaller than
$L^{-10K}$. This proves the single bounds.
No exponential kernel bound proportional
to $L^{-29K/10}$ is required.

At $j$ an internal propagator has bounded
position entries by the integrability of
$1+|k|^{-1}$ for the slots and of
$1+|k|^{-2}$ for the link covariance.
The two roots are descendants' parents
of marks within $C a_q$ of one center,
hence at most a fixed number of sites
apart in level-$j$ units. Their combined
moments thus cost at most the product of
the single estimates up to a constant.
There are at most $C L^{4K}$ centers per
root in the integral units. This proves
(9). The inverse of (3) is bounded, so
(9) after lifting costs at most
$p_q L^{-(9/5-(w-4))K}$.

## 4. The descendant average and the letter derivatives

It remains to read the **first** term of the
rule in §3. Put $M=L^{H+K}$ and
$\delta=L^{-H}$. Work first at fixed
relative displacement $l$ in the level-$t$
lattice, from the anchor at $u$ to the other
mark at $u+l$. The variable profile is
constant for this calculation. The integral
over the centers in the units $a_q^{-4}d^4x$
is exactly the relative weight at $\delta l$
of §1, independent of $u$. The free contracted
coefficient depends on $l$ only, including
the fixed shifts of the stencils on that
line. At a given level-$j$ root all the
$M^4$ possible anchor descendants occur
with the **same** multiplier. This statement
is on the cover after the paid replacement,
with no assumption of constant physical
spin profiles on the torus.

On the open letters expand the unanchored
factor at $u+l$ around $u$ through degree
$w-d$. For one remaining curvature this
is at most a first difference. For a slot
this can be a second difference. This is
an exact replacement **in the readings
through $w$**:

1. The composed open slot rows send projected
   polynomial tests of degree at most two
   to projected polynomials of no higher
   degree, by differentiating the principal
   alias, as in §2. The centered first and
   symmetric second differences on the fine
   grid agree with the polynomial derivatives
   through this degree. A constant added by
   the band projection on a quadratic is
   retained in the constant term. A slot
   already differentiated on the stencil
   has degree reduced by one. With two
   tested slots use the joint total degree,
   at most two for slots in a bilinear.
2. The clover applied to the open image
   of a test for the curvature gives a
   constant or affine curl at its fine site.
   The oriented leaves have zero average
   displacement of their centers. A first
   centered difference therefore gives the
   derivative of that curl. A cyclic sum is
   zero by closure, so the stated Bianchi
   projection preserves this test. In the
   leading flat calculation the neighboring
   transports have no link derivative except
   the explicit curvature argument. The
   omitted derivatives on the actual comparison
   were bounded in §2.
3. For all remaining triples only constant
   tests are needed. In dimensions $9/2,5$
   they are already at the top. For $FXX$
   use one constant curvature and two
   constant slots. There is no translation
   derivative of the relative positions.

For clarity, at a residual undifferentiated
pair $X_\alpha(u) X_\beta(u+l)$ the replacement
on these tests is the color contraction with
$X_\alpha(u)$ of
$$
 X_\beta(u)+
 \sum_{\substack{\mu=1,\ldots,4\\\mathrm{axes}}}
                  l_\mu\nabla_\mu X_\beta(u)
 +\frac12
 \sum_{\substack{\mu,\nu=1,\ldots,4\\\mathrm{axes}}}
                  l_\mu l_\nu\nabla_{(\mu}\nabla_{\nu)}X_\beta(u).
                                                                    \tag{10}
$$
The two orders of distinct axes combine
with the stated half factor. For a derivative
on the anchor use only the first two terms.
For $\nabla_\nu X_\beta(u+l)$ on the moving
letter the terms are $\nabla_\nu X_\beta(u)$
and the first sum in (10) applied to this
derivative. Products of flat differences
commute on the tests. When the factor order
is reversed use exterior alternation for
the actual slots. This includes a possibly
vanishing constant product of equal spin.

Each term of this expansion is now a compact
stencil at **one original site**, including
the lower terms. Apply the uniform descendant
average. In dimension $e$ its images at $j$
are exactly the restarted flat column
$D_j^{(e),0}(1)$ times
$M^{-e}(t_j/t_t)^{n_F}$ in the original
stencil units. This is the single-column
recursion of §2 on the constant profile,
since the lower multipliers vanish. In
unweighted letters and curl of
$\sqrt{\beta_q}\log U$ the multiplier is
$M^{-e}$, with the output stencil weights
$h^{n_\lambda}(t_j\sqrt{\beta_q})^{n_F}$
restored. Forms with a residual scalar
are discarded. Consequently (3), using
these **same** flat columns, deletes every
term with $e<w$ exactly. For example the
constant term of (10) may have a nonzero
quadratic moment after the descendant
average. It is precisely the moment in
$P_5 D_j^{(3),0}(1)$, removed by the
dimension-three column in (3). Dropping
that moment without this subtraction
could give an error growing like $L^{2K}$
after the return to $q$. The linear term
uses the dimension-four column in the same
way. The calculation does not assert that
all the moments about the parent vanish.

## 5. Conversion back to the normalized coordinates

For a first contracted letter at $x$ and second
at $y$, put $r=x-y$, $n=r/|r|$, and use
$R_{\mu\nu}=\delta_{\mu\nu}-2n_\mu n_\nu$ for
the Euclidean reflection perpendicular to $n$.
The color factor is the identity in the given
basis. Suppressing it, the two ordered kernels
on distinct points are
$$
 \begin{aligned}
 \mathsf S(r)&=\frac{\slashed r C^{-1}}{\pi^2 |r|^4},\\
 \langle F_{\mu\nu}(x) F_{\rho\sigma}(y)\rangle_0
 &=\frac{4}{\pi^2 |r|^4}
    (R_{\mu\rho}R_{\nu\sigma}-R_{\mu\sigma}R_{\nu\rho}).
 \end{aligned}                                                       \tag{11}
$$
Here $C$ is charge conjugation in the fixed
spin basis. Indeed the kernel of $K_0 C^{-1}$
of pole (2)–(3) uses the wave
$e^{\mathrm i k\cdot r}$ and multiplier
$-2\mathrm i\slashed k C^{-1}/|k|^2$
at leading order. Apply
$-2\slashed\partial$ to $1/(4\pi^2|r|^2)$.
For the second formula apply both curls to
the vector covariance in short distance (4).
A derivative at $x$ and one at $y$ give
$2(\delta_{\mu\rho}-4n_\mu n_\rho)/(\pi^2|r|^4)$
before the two antisymmetrizations. The quartic
term in $n$ cancels in the displayed determinant.
The derivative of a contracted slot in (1)
uses this same order, with the minus on the
second argument. In particular interchanging
the two slot arguments changes the sign after
transposition. Reordering an open exterior
product also carries its own sign. For the
third row of (1) the exponential coefficient
has an additional minus since both input
labels are odd. Indeed moving the second
source through the first monomial gives
this sign. The field-order conversion
$\mathrm i^{b\bmod 2}$ of collisions §3
then agrees with that of the one output
label, so (3) needs no extra phase.

Let $d_1,d_2$ be the input dimensions and
$d$ the dimension of the uncontracted letters
before the translation. The contracted line
has dimension $m=d_1+d_2-d$. Thus $m=3$
for two slots, $4$ with a derivative on
one of them, and $4$ for two curls.
For each fixed choice of contracted slots,
in the level-$t$ units its value at $l$ is
$\delta^m$ times the corresponding kernel
in (11) or its derivative, at $r=\delta l$
or $-\delta l$ in source order, with error
at most $C\delta^{m+1}$ on the relative support.
To see this uniformly, the symbol remainders
of short distance §6 are of degree at least
$m-3$ at zero in the sense that derivatives
of order $b$ cost $C_b|k|^{m-3-b}$.
A stencil shift multiplies by a phase equal
to one at zero, and the first centered
difference has symbol $\mathrm i\sin k_\mu$.
The clover averages have unit multiplier on
a constant curl. Hence these remainders
include the shifts and averages with the
same bounds. Integrating by parts six times
on dyadic annuli of radii $u$ gives a bound
$C u^{m+1}(1+u|l|)^{-6}$ per annulus.
Summing below and above $|l|^{-1}$ costs
$C'|l|^{-m-1}$. For the homogeneous continuum
term outside a fixed small ball use instead
$u^m(1+u|l|)^{-6}$ with $u$ bounded below.
The other periodic terms are smooth there.
This proves the estimate on the compact
support separated from zero.

Each surviving Taylor term of degree $w-d$
contributes $L^{(w-d)H}$ times the polynomial
in (4) at $z=\delta l$. The sum on $l$ has
factor $L^{4H}$, with an error $C\delta$
after the Riemann weights since the relative
weight times each of these smooth functions
has bounded first derivatives on its compact
support. With the two site weights of (8),
the $M^4$ descendants, the top reading of
§4 and the inverse in (6), the total power is
$$
 \begin{aligned}
 &L^{(d_1+d_2-8)H}\, L^{4(H+K)}\,L^{4H}
       L^{-(d_1+d_2-d)H} L^{(w-d)H}
                  L^{-w(H+K)}L^{(w-4)K}\\
 &\hspace{18mm}=L^{(d_1+d_2-8+4+4-d_1-d_2+d+w-d-w)H
                           +(4-w+w-4)K}=1 .                        \tag{12}
 \end{aligned}
$$
On the remaining curvature factors the exact
flat top product in (6) uses $(t_j/t_q)^{n_F}$.
Its inverse changes $(t_j\sqrt{\beta_q})^{n_F}$
to $\widehat S_q^{n_F}$. These and the
$h^{n_\lambda}$ of §4 are removed by
$\sigma_q^{-1}$. This proves the claimed
coefficient $v^0_w$, including the second
factorial in (4).

Combining (2), (7), (9), (12) and the
comparison bounds of §2 gives the error
$$
 C p_q\big(
   L^{-(\eta-w+4)K}
  +L^{-(9/5-w+4)K}
  +L^{-c'H}+L^{-H}\big).
$$
The first two exponents in units of $K$
are $9/10,13/10$ and $7/10,4/5$ respectively
for $w=9/2,5$. Since $\log p_q=o(K)$ this
implies (5), enlarging the constant on any
bounded initial range where the comparison
is defined. $\square$

The calculation concerns separated pairs on
the specified sequence. Passing from this
coefficient estimate to the closed span of
words requires a bound in the presence of
all the other labels and of the reflected
pair. No claim about the spectral gap follows
from the ranks of the open coefficients.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
