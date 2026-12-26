# Local generation and the action of translations through dimension five

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**.

* [Pair transfer (1)–(8)](overlap_cubic_transfer_dec26.md)
  **6f13d2be78c429b30bcdad94ad9b430f1252cc27**.
* [Open coefficients (1)–(12)](overlap_cubic_free_dec26.md)
  **cdc484029482ca828068618869083b2abf31f522**.
* [Columns (1)–(15)](overlap_cubic_columns_dec26.md)
  **9bff64316881f4171cb42c547ecae0c6d7ffc640**.
* [First coefficient (1)–(10)](overlap_cubic_coefficient_dec26.md)
  **5ef98bbbccf89d5a6b9372edb1aeba3d74eadfd1**.
* [Higher energy §§1–4](overlap_higher_energy_dec26.md)
  **f8490c1abc22a1e9a8aaee643c0ce6dfb6d84128**.
* [Higher action §§1, 4–5](overlap_higher_action_dec26.md)
  **291da9587c301e16e86a6a5c23bbd411f8a86413**.
* [Generation (1)–(4), (19)–(20) and §7](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Stencils §§1–2](overlap_composite_five_dec25.md)
  **887396f0de5db114c2be7fd4cd506b53b65eb821**.
* [Odd stencils (1)–(2)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Profile derivatives (1)–(10)](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621**.
* [Collisions §§3–6](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.
* [Short distance (1)–(5)](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.

Assume the cited bounds and identities on the same
massless four-axis antiperiodic sequence, including
[November Theorem 8.1 and §122.2, pp. 47–48 and 992–994](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use the common refinement for the coefficients
of pair transfer. All fields in this note are
centered in the original four-space functional
$\omega$, with that centering kept in a component.
We allow the identity. The argument concerns
gauge-invariant local fields at separated points.
It uses no hypothesis on the vacuum energy.

## 1. Statement

Let $\mathfrak G$ be the six bilinear directions
and the conserved currents of generation (1).
Use all the separated words through dimension
five of higher energy §1. In particular all
$6+24+85+196+460$ stencil directions are retained
before taking relations. Write
$\overline O(v;g)$ for a centered field on a
smooth compact profile $g$ with the one-position
coordinates $v$ of higher action §1, including
the indicated derivatives on $g$. A word $E$
in the open positive time half-space has class
$[E]$ in its completed reflection space.
An old word below uses only $\mathfrak G$.
A linear combination can always be taken in
the parity of the field to be replaced.

**Theorem 1.** Fix any such field, an open
positive-time neighborhood $U$ of the support
of $g$ and any finite list of positive-time
words $W_i$ supported at positive distance
from $U$. For every $\epsilon>0$ there is a
finite linear combination $E$ of old words
in $U$ such that
$$
       \max_i\ \big\|[\overline O(v;g)W_i]-[E W_i]\big\|
                                                    <\epsilon .      \tag{1}
$$
All fields through five therefore generate the
same completed space as $\mathfrak G$. In
addition, for every exterior word $W$, every
test $g$ and every smooth compact $f$ equal
to one near its support and supported away
from $W$, one has
$$
 \omega\big(\Theta_{\mu\nu}(\partial_\mu f)
                     \overline O(v;g) W\big)
          =-\omega\big(\overline O(v;\partial_\nu g) W\big).           \tag{2}
$$
Here $\Theta$ is the centered stress tensor of
higher action §5. The repeated coordinate
$\mu$ uses the sum with the Euclidean metric
over the four axes. The statement includes
$W=1$. There is no half-space restriction
in (2). Both assertions hold also in almost
every enlarged component of higher energy §4.

The obstruction in generation §7 is the
alternating triple of gluinos. A product of
two old fields has no such term at leading
free order. We use the first interaction
coefficient for the eight equal-chirality
directions. To use one of these as an input
in another product we will need a statement
about **exact** subspaces at a finite scale.

## 2. A finite-dimensional argument

Work first in the original functional. For
top dimension $w$ and its parity, use the
finite-dimensional coefficient space of
profile derivatives (1) at one position and
level zero. Denote by $G$ its linear subspace
on which (1) and (2) both hold for all tests.
This definition includes any vectors defining
zero fields. No dimension for a null space
above four is assumed. The following tests
have common kernel $G$.

* For each choice in (1), use the distance
  of the tuple $([\overline O(v;g)W_i])_i$
  from the closed linear span of the tuples
  $([E W_i])_i$ with a **common** old word
  in $U$. Use the maximum of the component
  norms.
* For each choice in (2), use the absolute
  value of the difference of its sides.

These are continuous seminorms by linearity and
the fixed-test bounds of higher energy. There
is a finite sublist governing the distance to
$G$. Indeed start with the whole coefficient
space. Whenever the intersection of kernels
already chosen contains a vector outside
$G$, choose a test nonzero on this vector.
The dimension strictly decreases. On a
complement of the eventual kernel the maximum
of this finite list has a positive minimum
on the unit sphere. Thus, writing the chosen
seminorms as $p_i$,
$$
                    \operatorname{dist}(v,G)
                              \le C\max_i p_i(v).                   \tag{3}
$$
For $G$ equal to the whole space use the zero
bound. The tests and the constant in (3) are
fixed at level zero, independently of $q$.

The properties are stable under the following
operations.

1. An already obtained field on any allowed
   derivative of the profile still has both
   properties. Use the derivative as test and
   commute the partial derivatives in (2).
2. A product of two fields with these properties,
   supported in disjoint open subsets compactly
   inside $U$, satisfies the approximation in
   (1). First replace one using the other
   and the $W_i$ as spectators, then replace
   the other with every term of the finite
   first approximation as spectators. Use
   disjoint smaller neighborhoods with positive
   margins. Graded exchange gives the same
   sign before and after a replacement. For
   a finite sum take the later errors small
   compared with its finite coefficients.
   For the integral of generation (4), at
   each fixed sufficiently large $q$ take
   finite sums first. Each integrand has
   separated compact supports inside $U$,
   and the tuple depends continuously on the
   center by higher energy §1. The integral
   belongs to the same closed span. Its
   scalar subtraction uses the empty word.
3. The corresponding centered integral obeys
   (2) whenever the fixed plateau contains the
   two supports in its interior. This is the
   two-cutoff argument of pair transfer §4,
   using (2) on the two inputs and differentiating
   their common translation. Only the anchor's
   $g$ is differentiated after the change of
   integration variable. This requires the
   actual center integral.

Pair transfer Corollary 2 and generation (19)
now give both properties through dimension
four. In (1) use the same $q$ for the finite
list, first on the $7/2$ approximants and
then on the dimension-four approximants,
using item 2. In a single approximation to
a dimension-four field the inner $7/2$
replacements are chosen after the outer
products have been fixed. In particular
$G$ at either new top contains every lower
field coordinate, including those with
profile derivatives.

Use the normalized coordinates at $q$ of
open coefficients §1. Thus a lifted field
with coefficient $v$ has normalized vector
$$
                 a_0^4\sigma_q^{-1}\mathcal L_{q,0}v .
$$
On each coordinate $\sigma_q$ contains the
letter factors of its underlying stencil,
and the profile derivative units are $a_q$
as in pair transfer. Let $G_q\subset V_w$
denote the top projection of the image of
$G$ under this invertible map. By profile
derivatives (8) the lower coordinates are
carried bijectively onto the lower coordinates.
The induced map on the top is invertible.
Since all lower coordinates belong to $G$,
every $u\in G_q$ can be used as a **pure**
normalized top input with lower coordinates
zero. The corresponding level-zero field has
(1) and (2). Also
$$
 G_q=V_w\quad\Longrightarrow\quad G
       \text{ is the full coefficient space}.                       \tag{4}
$$

**Lemma 2.** Use any pair of the required
parity and input dimensions through $9/2$
with bounded normalized coefficients, each
input satisfying (1) and (2) exactly. For
the pair coefficient $c^{[q]}$ of transfer
(1), with $w=9/2$ or $5$,
$$
   \operatorname{dist}\big(\sigma_q^{-1} c^{[q]}_{w,0},G_q\big)
        \le C p_q L^{-(\zeta-w+4-1/100)q}.
                                                                     \tag{5}
$$
The exponents are $69/100,49/100$, respectively.
The constants can depend on the fixed relative
profiles of the pair.

**Proof.** For the finite tests in (3) take
$q$ so large that the excess of the supports
of the pair over the anchor test, at most
$C a_q$, fits every prescribed margin. For
the first kind, transfer (1) and item 2
bound each seminorm on $v_q$ by
$C p_q L^{-\zeta q}$. For the second kind
translate once into the positive half-space.
Use transfer (1) on $g$ with shell and $W$
as spectators, and on $\partial_\nu g$ with
$W$. Pair with the unit vacuum and use item
3 on the exact integral. These seminorms have
the same bound. Therefore (3) gives
$\operatorname{dist}(v_q,G)\le C p_q L^{-\zeta q}$.
Lift the difference to $q$. By profile
derivatives (9) in columns §1 and the bounded
conversion at zero, the cost is at most
$C p_q L^{(w-4+1/100)q}$. Project to the
top. This proves (5). $\square$

In particular the projection in (5) has
an exponentially small error in $q$ even
after multiplication by $\sqrt{\beta_q}$,
since $\beta_q\le 2x_q$ and $x_q$ grows
linearly. No rate of approximation of a
$q$-dependent input by old words has been
used. The input must already satisfy the
two exact properties.

## 3. The 196 coordinates

For the free expressions use open coefficients
(4), (11). First work with point separations.
Place the anchor at zero, the moving mark at a
real unit vector $n$, by translating the points
$-n/2,n/2$. Thus the moving derivative is
$n\cdot\partial$, with the Euclidean scalar
product. In the ordered covariance write
$r$ for the point of the first mark minus
the point of the second. The matrix
$\mathsf S(r)=\slashed r C^{-1}/(\pi^2|r|^4)$
is symmetric at fixed $r$ and invertible,
with zero equal-chirality blocks. Indeed
$\gamma_\mu C^{-1}$ is symmetric and
$(\slashed r)^2=|r|^2$. Each opposite block
is invertible. Through this section and the
next, tensor products used for the ranks are
over the complex component spaces.

Whenever a finite list of point outputs has
a nonzero minor, use smooth bumps of integral
one on two balls of sufficiently small fixed
radius about those points. The corresponding
integrals converge to the point outputs by
continuity away from zero as the radius goes
down to zero. Fix the radius with the minor
still nonzero **before** taking $q$ large.
The bounds of transfer and open coefficients
are then for a fixed finite list. This does
not require point fields at the interacting
level.

**The two derivative blocks.** In the pair
$F_p\cdot X_\alpha,\ X_\beta\cdot X_\gamma$,
$p$ is an increasing coordinate plane. The
open contraction at spin $\gamma$ has multiplier
$\mathsf S_{\alpha\beta}(r)$ and the one at
spin $\beta$ has multiplier
$-\mathsf S_{\alpha\gamma}(r)$. Given
$\gamma$, take $\alpha$ of its chirality and
$\beta$ of the opposite chirality with
$\mathsf S_{\alpha\beta}(r)\ne0$. Only the
first term survives. Choosing the first or
second mark as anchor gives respectively
$$
 \mathsf S_{\alpha\beta}(-n)\, F_p\cdot(n\cdot\partial)X_\gamma,
 \qquad
 \mathsf S_{\alpha\beta}(n)\,((n\cdot\partial)F_p)\cdot X_\gamma .
                                                                     \tag{6}
$$
These are the coordinates in the free reading
prior to the Bianchi projection. Take the four
axis directions. The first family has dimension
$6\cdot4\cdot4=96$. In the second, the four
cyclic sums on three distinct axes are independent,
since each uses a different set of slots, and
the projection is onto their complement. Its
dimension is $(4\cdot6-4)\cdot4=80$.

**Eight triples.** Now take precisely the
profiles of first coefficient (9) and both
actual orientations of columns Lemma 3.
They are bounded vectors of the old dimensions,
so (5) applies. Multiply the coefficient by
$\sqrt{\beta_q}$. Write $T_{\alpha\beta\gamma}$
for the ordered unit triple of that note,
with indices within a single chirality. After
division by its positive common profile factor
$c$, the limiting outputs for planes $23,13$
and $\alpha=1,2$ are
$$
 \begin{pmatrix}
 -\mathrm i&0&\mathrm i&0\\
 -1&0&-1&0\\
 0&-\mathrm i&0&\mathrm i\\
 0&-1&0&-1
 \end{pmatrix}
 \begin{pmatrix}
  T_{111}\\ T_{112}\\ T_{122}\\ T_{222}
 \end{pmatrix}.                                                     \tag{7}
$$
The determinant is $4$ in each chirality.
Use the inverse on the nearby vectors in
$G_q$ furnished by (5). By first coefficient
(2), the resulting **exact elements** of
$G_q$ differ from the eight pure triple
vectors in the full normalized space by
at most $C L^{-K/2}$, with
$K=\lceil(1+\log\log x_q)^3\rceil$.
Indeed $\sqrt{2x_q}\,p_q L^{-69q/100}$
is smaller. By the observation before (4)
take these elements with lower coordinates
zero. They can contain small errors among
the other top coordinates.

**The other twelve triples.** Let $u$ be a
nonzero linear combination of spin components
of one chirality, writing $X_u$ for that
combination. Write $T(u,u,u)$ for the direction
of the alternating color contraction of three
$X_u$, and $T(u,u,v)$ with the third replaced
by $X_v$. Use the multilinear extension of the
stencil of odd stencils (1), with the multiplicity
normalization of stencils §1 on the dual tests.
Take $X_1\cdot X_2$ of the **other** chirality
as the second mark. The open contraction of
the ideal triple in this pair is
$$
  3\big(\mathsf S_{u1}(r)T(u,u,2)
                     -\mathsf S_{u2}(r)T(u,u,1)\big).               \tag{8}
$$
Here $\mathsf S_{u j}$ means the same linear
combination of the first spin entries as
in $X_u$. To see the sign, contract the first
of the three slots with the first bilinear
slot. The two intervening slots give sign
plus, and the remaining colors are a cyclic
permutation. Contracting with the second slot
of the bilinear instead gives sign minus.
The two other choices among the three slots
give the same result by cancellation of the
permutation signs in spin slots and color.

For fixed $u\ne0$ the two-component row
$\mathsf S_{u\,\cdot}(r)$ spans the entire
opposite row space as $r$ ranges over the
four axes. The opposite blocks of the four
$\gamma_\mu C^{-1}$ span the two-by-two
matrices since they are the identity and the
three Pauli matrices up to nonzero factors,
signs and a common invertible right multiplier.
Thus (8) spans both choices for the last
spin. The squares of $u$ span the symmetric
square of the two-dimensional spin space by
polarization. The rank is $3\cdot2=6$ for
this chirality and $6$ for its mirror.

For actual inputs replace $T(u,u,u)$ by
the linear combination of exact elements
obtained from (7). By bilinearity and the
unit-ball bound of transfer (1), the change
of the normalized output at $q$ is at most
$C p_q L^{-K/2}$, including all top blocks.
This tends to zero since $\log p_q=o(K)$.
Use open coefficients (5) on the ideal
inputs and (5) of the present note on the
actual ones. The inputs of (6) already
satisfy (1) and (2). Therefore $G_q$ contains
vectors converging to a spanning set of
$$
                    96+80+8+12=196                                  \tag{9}
$$
directions in the top space, in the sense
of the fixed nonzero minor above. For every
sufficiently large $q$ that minor is still
nonzero. Thus (4) proves (1) and (2) through
dimension $9/2$. In particular **all** pure
triple inputs at $q$ are now available for
the next dimension.

## 4. The 460 coordinates

In this section the first mark is the anchor
and $r=-n$. We display the signs in the
exponential coordinates of open coefficients
§1. A matrix acting on the spin or plane labels
is written with ordinary matrix multiplication
in the specified ordered bases.

**One curvature and two slots.** Use a triple
$T(u,u,u)$ for any spin combination $u$ of
the four components, and $F_p\cdot X_\alpha$.
A contraction with the last slot gives
$$
      -3\mathsf S_{u\alpha}(-n)
                       \epsilon_{ijk}F_p^i X_u^j X_u^k .             \tag{10}
$$
The color indices $i,j,k$ are contracted with
the original alternating color tensor. The
three equal contributions have the sign of
the first contraction in (8) before moving the
odd sources. Here both marks are odd, giving
the minus in (10). There is no other crossing.
For any nonzero $u$ some $\alpha$ has a nonzero
entry by invertibility of $\mathsf S(-n)$.
Polarization in the four spin components gives
the whole symmetric square at each plane.
This gives $6\cdot10=60$.

**Two curvatures.** In the order of the six
planes write $C_F(r)$ for their covariance
matrix in open coefficients (11). It is
$4/(\pi^2 |r|^4)$ times the exterior square
of the reflection there, hence invertible.
Use arbitrary $F\cdot F$ at the two marks.
For each take the Hessian of its quadratic
polynomial on one color as its symmetric
matrix, respectively $A,B$. Thus one
off-diagonal stencil has two entries one
and a square has diagonal entry two. The
one-crossing coefficients of
$F_p\cdot(n\cdot\partial)F_{p'}$ form the
matrix
$$
                            A C_F(-n) B.                             \tag{11}
$$
Indeed the two choices of a differentiated
slot in each polynomial give its ordinary
gradient for the contracted variable, leaving
the other slot. For any fixed $n$, choosing
rank-one symmetric matrices with columns
$u,v$ gives
$(u^T C_F(-n)v)u v^T$. On a dense set of
pairs the scalar multiplier is nonzero.
The linear span in finite dimension is
closed and hence contains every $u v^T$.
Variation of $n$ over the axes and the
Bianchi projection on the second letter
give $6(24-4)=120$ directions.

**A constant slot and two derivatives.** Use
bilinears $X\cdot X$ with skew matrices $A,B$,
where the strict upper triangle is the list
of stencil coefficients. The contraction
of slot two with slot three in a product of
four ordered slots has sign plus. The other
three contractions have the corresponding
signs after exchanging the two slots in one
or both bilinears. Hence the coefficients on
the residual spin pair are
$$
                              A\mathsf S(-n) B .                     \tag{12}
$$
The second letter carries
$(n\cdot\partial)^2/2$. No first derivative
acts on the anchor. For fixed $n$ the middle
matrix in (12) is symmetric and nonsingular.
Write it as $P P^T$ by congruence over the
complex numbers. Then (12) is
$P^{-T}(P^T A P)(P^T B P)P^{-1}$, with
$P^{-T}=(P^T)^{-1}$. Products of skew
matrices span the full four-by-four space.
Indeed for the matrix units $E_{ij}$ put
$K_{ij}=E_{ij}-E_{ji}$. For distinct $i,j,k$,
$$
 K_{ij} K_{jk}=E_{ik},\qquad
 K_{ij}^2=-E_{ii}-E_{jj},\qquad
 -\tfrac12(K_{ij}^2+K_{ik}^2-K_{jk}^2)=E_{ii}.
$$
Here $i,j,k$ are spin labels. Thus every
residual matrix is obtained in the span at
each fixed $n$. The squares of the four axes
and the six normalized pairwise sums span
the ten symmetric second derivatives. This
gives $16\cdot10=160$.

**Two first derivatives.** Use
$X_\alpha\cdot\nabla_\mu X_\beta$ and the
second bilinear of (12). Contracting the
undifferentiated slot gives on
$\partial_\mu X_\beta\cdot(n\cdot\partial)X_\delta$
the coefficient
$$
                      -(\mathsf S(-n) B)_{\alpha\delta}.             \tag{13}
$$
The minus is the exchange past the anchored
derivative. Contracting the derivative itself
gives instead the row of
$(\partial_\mu\mathsf S)(-n)B$, now on
$X_\alpha\cdot(n\cdot\partial)^2 X_\delta/2$.
This is in the preceding block, so take the
quotient by that block in the free span.
For each fixed $\beta,\mu,n$ vary $\alpha$
and use any invertible skew $B$, for example
$K_{12}+K_{34}$. All four spin rows in (13)
are spanned. Taking the four axes gives all
ordered first-derivative pairs, with the
exterior sign on exchange. Their dimension
is $16\cdot15/2=120$.

This proves the free rank
$$
                       60+120+160+120=460 .                         \tag{14}
$$
Choose the smooth profiles as in §3, keeping
one nonzero minor on this **whole** space.
All inputs now have the exact properties of
§2. Apply open coefficients (5) and Lemma 2
for $w=5$. The same minor remains nonzero
in $G_q$ for all sufficiently large $q$.
By (4) this finishes (1) and (2) in the
original functional. The full ranks (9) and
(14) are prior to null relations. In particular
the proof does not use a count of independent
physical equations of motion at these two
dimensions.

## 5. Word spaces and components

For a product in the positive half-space,
replace its first factor in a small neighborhood
by (1), taking the remaining factors as
spectators. In every term of the finite
approximation replace one more original
factor, keeping the old spectators already
present. Choose disjoint neighborhoods with
strict margins. Induction gives approximation
of the word by old words, with arbitrarily
small total norm error. Thus the closed spans
agree. The same argument, after translation
and pairing with the vacuum, permits testing
a fixed insertion with just old spectator
words for any separated linear identity
already involving a fixed finite list of
additional exterior marks. In this statement
the replacement of each variable spectator
is simultaneous in that finite list.

For (2) in the components apply condition (e)
of the decomposition of higher energy §4
to the entire difference inside the support
of $f$, with exterior the complement of that
support. This permits all $W$ in (2), and
the original centering is retained. For (1)
we give an argument that controls the change
of spectators. Convergence on a dense set
of spectators alone would not suffice when
the approximating words vary.

In pair transfer (1) and its corollary using
generation (19), take the **original**
differences of words, including the
original scalar subtractions. Use just the
finitely many relative profiles fixed above
and in generation (19), with input bases for
pair transfer. For each $q$ these word
differences applied to a spectator are
continuous multilinear maps of the profiles
of $g$ and the individual spectator marks
to the reflection space. Use compact sets
inside disjoint open sets with strict margins
and take $q$ above a fixed threshold for
the supports. For the transfer bound denote
the rate by $\zeta$ as in (1) there, and
use $\zeta=1/5$ for generation (19).

For clarity write $Y_q(f_1,\ldots,f_b)$ for
any such difference including its spectator,
with the $b$ variable smooth profiles on
these compact sets. Pointwise in these tests,
$$
        \sup_q L^{(\zeta-1/100)q}\|[Y_q(f_1,\ldots,f_b)]\|
                                                               <\infty .
$$
The scale polynomials are absorbed and the
finitely many initial terms above the support
threshold are harmless. Consequently this
supremum is bounded by
$C\prod_{i=1}^b\|f_i\|_{C^m}$ for some
finite integer $m$, where the product runs
over the test profiles. Indeed the spaces
of smooth functions supported on the fixed
compact sets are Fréchet. The closed sets
on their product where the supremum is
bounded by an integer cover it. One contains
a product of nonempty open sets by the Baire
theorem. Taking the successive differences
in each variable at a point of that product
gives a bound on a product of zero
neighborhoods by multilinearity. Rescaling
gives the assertion.

Take smooth cutoffs equal to one on smaller
sets, vanishing outside the indicated compact
sets. On a box containing them let $f_{i,l}$
be the $l$-th Fourier wave multiplied by the
$i$-th cutoff, $l\in\mathbb Z^4$. For
$k=(k_1,\ldots,k_b)$ of these mode labels
write $Y_{q,k}$ for the resulting word and
$|k|$ for their joint Euclidean length.
The component decomposition of higher energy
Proposition 4 gives
$$
 \begin{aligned}
 &\int \sum_{\substack{q\ge q_0\\\mathrm{levels}}}
        \sum_{\substack{k\in\mathbb Z^{4b}\\\mathrm{Fourier\ modes}}}
 \frac{L^{2(\zeta-1/20)q}\|[Y_{q,k}]_\lambda\|^2}
      {(1+|k|)^{2mb+4b+2}}\,d\mu(\lambda)\\
 &\qquad\le C
     \sum_{\substack{q\ge q_0\\\mathrm{levels}}}L^{-2q/25}
     \sum_{\substack{k\in\mathbb Z^{4b}\\\mathrm{Fourier\ modes}}}
                          (1+|k|)^{-4b-2}<\infty .                  \tag{15}
 \end{aligned}
$$
Here $\mu$ is the component measure and
$[\,\cdot\,]_\lambda$ the corresponding word
class. For the center integrals first pass
from finite sums in this identity by the
common continuity bounds of higher energy
(2), at fixed $q$ and with finitely many
subdivisions of the center range. Each
term is the norm square in the original
functional after integration.

For almost every $\lambda$ the left sum is
finite. Each individual norm is then bounded
by $C_\lambda L^{-(\zeta-1/20)q}$ times the
polynomial of half the denominator degree.
Expand arbitrary smooth tests on the smaller
sets into the cut-off waves using their
rapidly decreasing Fourier coefficients.
The bound sums absolutely, and continuity
in the component identifies the result with
the required difference. Use countably many
nested rational support neighborhoods,
cutoffs, numbers and types of spectators,
and bases of the finite coordinate spaces.
Thus on **one** set of full measure, for all
fixed tests, the original (19) and transfer
(1) hold in component norm with the loss
$1/20$ in each exponent. Bilinearity gives
the latter also on bounded sequences of
input coefficients.

Now repeat §§2–4 for (1) in that component.
Use the already transferred (2) for all
inputs, or omit its seminorms in (3).
Generation (19) starts the argument with
the positive exponent $1/5-1/20$. In (5)
the smaller of the two new margins is
$49/100-1/20=44/100>0$. The coefficient
maps, including (7), are still the original
ones. The projections onto the subspace
in (3) can now depend on the component.
The normalized perturbation estimate in
(8) uses only the original bounded bilinear
map. Subtract the original means as
multiples of the empty word throughout.
The same two full ranks therefore prove
(1) in the component. This completes the
proof of Theorem 1. $\square$

In particular (2) identifies the local
stress flux even on the last dimension
without applying an individual supercharge
to a new field of dimension $11/2$.
The argument uses no simultaneous limit of
all the separation scales. It gives no
estimate at coinciding supports or in
unbounded dimension, and no lower bound on
positive energies.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
