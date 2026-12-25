# Products with a dimension-five insertion or a pair of dimension-nine-halves insertions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input [the profile derivatives (1)–(10)](overlap_composite_jets_dec25.md)
through **bb34921b9e0593486a1cea1426dee5446d33f79e**,
[products (1)–(18)](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[connected (1)–(3)](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**,
[collision (1)–(11)](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
[birth §§1–3](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**, and
[matching §§1–4](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**.
Use the same common trajectory, fixed reference length and convention
for the scalar, with a single choice of the step constants for all
fixed degrees. As there the conclusions use the cited integration inputs.

## 1. Which coincidences are included

Use the local fields of dimensions $3,7/2,4,9/2,5$ of
[one mark §1](overlap_composite_five_dec25.md).
We first allow any number of the old fields of dimension at most
four together with **either** one field of dimension five **or**
up to two fields of dimension $9/2$, with no restriction on any of
their positions. In §5 arbitrarily many of the new fields are allowed
in different groups. The rule on a coinciding set $I$ is
$$
    b(I)=\tfrac12\#\{i\in I:\Delta_i=9/2\}
                   +\#\{i\in I:\Delta_i=5\}\le1,                     \tag{1}
$$
where $\Delta_i$ is the dimension of label $i$ before moving
total derivatives to its profile. This count is distinct from
the cover width $b_s$. No condition is imposed on mixed terms with
a fixed buffered auxiliary word beyond the original buffers.

Fix the number $p$ of labels. Use smooth compactly supported
profiles of $C^6$ norm at most one, with joint tests as in
profile derivatives §1. The reference vectors have norm at most one.
At the bare end use the original stencil on the left of the ket
without an indicator. At a start $t<N$ use the actual $X$ on the
retained ket at $t$, with the good indicator of the stencil there.
In both cases use the centered prescription and keep every sign
of the ordered source variables. Products of raw slots use the
third list of birth §2. In particular a cubic odd stencil is an
**ordered three-slot word** with a single odd source on its left.

For sets with $b(I)=0$ take the old prescription unchanged.
For $b(I)>0$ take the highest retained dimension $w$ as follows.
$$
\begin{array}{c|c|c|c|c}
 b(I)&\text{parity}&w&
 \text{power after summing children on zero readings}&
 \text{allowed growth apart from }\kappa_k\\ \hline
 1/2&\text{even}&4&-4/5&13/25\\
 1/2&\text{odd}&9/2&-13/10&13/25\\
 1&\text{even}&5&-17/10&26/25\\
 1&\text{odd}&9/2&-13/10&26/25
\end{array}                                                         \tag{2}
$$
The fourth column adds four to the exponent of profile derivatives
(2). The last column is $26b(I)/25$. Choose
$$
           \delta=1/(40p),\qquad
           \kappa_k=(2k-1)\delta<1/20,\qquad
           \lambda_I=26b(I)/25+\kappa_{|I|}.                         \tag{3}
$$
These are bounds only. No counterterm uses $p$ or $\delta$.

## 2. The two orders of the recursion

For a single new label with vector $v$ at length $a_0$, take
$$
     J_s^o(f)=a_0^4 \big(\mathcal D_s^o[\mathcal L_{s,0} v]\big)(f).
                                                                        \tag{4}
$$
In this formula $v$ occupies $(w,0)$ only. Thus at level zero
its reading in (1) of profile derivatives is $a_0^4v$ with all
lower readings zero. The bare top stencil has the original
$h,t_N$ factors of one mark (1) or odd step (1). Its multiplier
is $a_N^4 (M_{N-1}^{(w)})^{-1}\cdots(M_0^{(w)})^{-1}v$.
The other terms of the lift are retained. In particular there is
no separate change in the wave of an individual letter.

For $k=|I|\ge2$ with $0<b(I)\le1$ assume that the arrays of
all proper subsets are known. With $\mathcal T_s,\mathcal N_s$
the linear and nonlinear parts of connected §2, take $Q_N=0$
and for $s$ decreasing put
$$
 \begin{aligned}
 A_s&=\mathcal T_s Q_{s+1}+[\mathcal N_s(G_{s+1})]_I,\\
 z_s^o&=(\mathcal P\mathcal D_s^o)^{-1}\mathcal P A_s^o,\qquad
 Q_s^o=A_s^o-\mathcal D_s^o[z_s^o].
 \end{aligned}                                                        \tag{5}
$$
Use the value of $w$ in (2) for all three maps on this set.
Starting at $v_0^o=0$ run in the opposite direction, at every
child $u$ of $o$ taking
$$
       v_{s+1}^u=L^{-4}\mathcal M_s^{-1}(v_s^o-z_s^o),\qquad
       G_s^o(I)=Q_s^o+\mathcal D_s^o[v_s^o].                           \tag{6}
$$
Use the same rule with top $t$ at a later start. Retain common
placements in the two runs, averaging among incident anchors
as in products §1. Every increment has even total parity after
adjoining its variables.

**Theorem 1.** These arrays satisfy the exact marked recursion
with initial coefficient $\mathcal D_N^o[v_N^o]$ for $k\ge2$.
At each prescribed root and level the norms of the arrays in
(4)–(6), including all $z_s,v_s$, are at most
$$
                           C_p L^{\lambda_I s}.                       \tag{7}
$$
For a second start $t<N$ their differences at $s<t$ are bounded
by (7) times $C_p\omega_s$, where $\omega_s=L^{-(t-1-s)/20}$.
The estimates are uniform in the cutoff and period.
**Proof.** By profile derivatives (8) the sum of the preimages
of $v_s-z_s$ is precisely $\mathcal D_s[v_s-z_s]$.
Adding $A_s$ proves the recursion, and $Q_N=0$ gives the stated
initial coefficient. The same identity proves
$\mathcal T_s J_{s+1}=J_s$. The bounds for (4) follow from
profile derivatives (9)–(10) since
$w-4+1/100\le26b(I)/25$ there.

Here are the norms needed for the nonlinear operation.

* The third power of the slot distance and the cubic direction
  power are restored at an output hit by one additional factor
  $C(1+b_s)(1+n)$ on each of at most six directions and one on
  the farthest slot. Use the spare cover exponent for the powers
  of $1+n$. Thus in connected (3) one can still use
  $p_s\le P_\delta L^{\delta s}$, after increasing $P_\delta$.
  This only uses polynomial losses on that **nonlinear** operation.
  The linear estimates are those of one mark and profile derivatives.
* For disjoint sets of positions the norm of a product is bounded
  by the product of the norms by step Lemma 3(a), now with six
  derivatives allowed per position. Indeed the concatenated
  derivative sequences with a given split are a subset of those
  summed by the norm. For repeated labels within a single
  Taylor subtraction use the diagonal estimate of profile
  derivatives §3 instead.
* At the raw end each high stencil has at most three slots.
  The list of the new letters anticommutes, so the same
  signed receiver count of birth §2 applies. A scalar stencil
  may be repeated. At fixed $p$ at most $p$ such occurrences
  can meet a flag. The price $t_N^{-2p}$ is paid by the
  flag gain for large $x_N$ and bounded at the earlier finitely
  many levels by a constant depending on $p$. In a filled torus
  the same argument uses the bounded number of cells meeting
  a fixed stencil. At the intermediate start the usual good
  indicator is already present. In particular a first integration
  at $t$ does not require projecting the new slots at the input.
  The open ends already have the needed fine range. Their
  estimates hold at dilation $L^{N-t}$ by one mark §2 and
  birth §2, including the stationary graph.
* The old bounds of products §§1–4 still apply in these norms.
  For the lower columns use profile derivatives (5) and the
  contracted pair estimate for their matrices. The latter
  concerns the same matrices computed from the same placements,
  independently of the norm used to bound them. The lower
  zero-reading steps use (2) of profile derivatives for $w=3,7/2,4$.
  For a fixed old set with only bilinears and currents, the
  constant-test subtraction in collision (4) uses the same
  first-order Taylor gain, including on joint tests by the
  product bound above. The exponents in collision (5),(8),(11)
  and matching (4)–(9) are unchanged. For sets containing
  dimension four, products (2),(5)–(8),(12) then work with
  (3) here in place of its choice of $\delta$, since the
  degree-four lifts have the bound for **every** positive
  exponent. In particular the old costs are at most
  $C_p L^{\kappa_k s}$, their differences at most this
  times $C_p\omega_s$. For a one-position lower derivative
  only the original test values are used inside $D_s^{(3)}$.
  Increasing the allowed test norm to six derivatives changes
  none of the actual subtractions.

A partition into $m\ge2$ proper subsets $I_j$ has
$\sum_j b(I_j)=b(I)$ by additivity of the count in (1), and
$(m-1)\delta+\sum_j\kappa_{|I_j|}=\kappa_k$, where the sums
run over the partition blocks. Hence the nonlinear contribution
in (5) is bounded by $C_p L^{\lambda_I s}$ by induction on $k$.
The fixed shifts by one level cost constants depending on $p$.
The finite number of partitions is absorbed only in the forcing.

In (5) the incoming $Q_{s+1}^u$ has zero readings separately at
each child. Use (2) and the uniform bounds of profile derivatives
§3 on both projections. Writing $-\xi$ for the fourth column
of (2), the sum of the norms of $Q_s,z_s$ is bounded by
$$
             C L^{-\xi}\|Q_{s+1}\|+C_p L^{\lambda_I s}.
$$
For all four rows
$$
   -\xi+\lambda_I+1/20
       \le\max\{-4/5+13/25+1/10,\ -13/10+26/25+1/10\}
       =-4/25 .                                                       \tag{8}
$$
Choose $C L^{-4/25}<1/2$ independently of $p$.
For (6) sum the lifts of $-z_j$ along the ancestors with $j<s$.
By profile derivatives (9) the exponent per intervening level
is $w-4+1/100$, strictly below $\lambda_I$ in every row.
The sum of the resulting geometric series proves (7).

For the difference start at $t-1$ with the two bounds. Below
that level the common linear operation acts on a difference
of zero reading. The changes of $\mathcal D_s$ and
$(\mathcal P\mathcal D_s)^{-1}$ are bounded by $C\omega_s$
by (6)–(10) of profile derivatives. In each nonlinear term
telescope one input at a time, obtaining the previous forcing
times $C_p\omega_{s+1}$. The ratio $\omega_{s+1}/\omega_s$
was included in (8). In the opposite direction use (10) of
profile derivatives and $\omega_j\le\omega_s$ for $j\le s$.
This proves the difference bound. $\square$
## 3. Scalar contacts and the bare product

For a single field subtract the complete extracted scalar as in
products §3. Use every old scalar subtraction unchanged on the
old sets. For $k\ge2$ with $0<b(I)\le1$ let $W_s(I)$ be the
scalar extracted in the integration from $s+1$ to $s$, including
the terms from (6) and the mask corrections. With the short lift of [scalar §2](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
namely $C_0(1+n)b_s a_s$ less than one eighth of the period,
apply $W_s(I)$ to the total Taylor polynomial of $\Phi$ through
order **five** at the central site of its root, using the common
lift of all descendants. Call the result $W_s^{\rm loc}(I)$.
Use zero for this subtraction when there is no short lift.
The order five here is a common subtraction choice, also when
a lower order would suffice. On odd sets the scalar is zero.

**Lemma 2.** For profiles of $C^6$ norm at most one supported
in a fixed physical box $B$,
$$
 \sum_{\substack{o\\\mathrm{roots\ at\ level}\ s}}
        |(W_s^o-W_s^{o,{\rm loc}})(I)|
      \le C_{p,B} L^{-31s/100}.                                      \tag{9}
$$
At common steps of the two starts the difference satisfies (9)
times $C_p\omega_s$. For $s=t-1$ this includes two different
types of input to that step.

**Proof.** The scalar parts of connected (2)–(3) applied as in
Theorem 1 have the bound (7). At a support of cover $n$
all the lifted positions are within $C(1+n)\rho_s$ of the
central site. Through order five the remainder after $j$
derivatives costs $C_p((1+n)\rho_s)^{6-j}$. All higher allowed
derivatives are bounded by $C_p$ before inserting the factors
$\rho_s$. This gives $C_p(1+n)^6\rho_s^6$ in the joint norm.
Without a short lift the diameter condition gives
$(1+n)\rho_s\ge c$, and one can use the direct bound.
If the short regularity cutoff $n<m_L$ alone fails while this
scalar lift still exists, retain the Taylor subtraction on this lift
as in products (9). The reading cutoff and the existence of
a lift for the scalar test are different conditions.
There are at most $C_B a_s^{-4}(1+n)^4$ possible roots.
Use the spare exponential to sum these powers and
$$
       4+\lambda_I-6\nu
           \le4+26/25+1/20-54/10=-31/100 .
$$
The subtraction is linear on each common record. Apply the same
argument to Theorem 1 for the difference and to both individual
bounds at $t-1$. $\square$

In the bare exponent (11) of products take the singles of (4),
the counterterms $\mathcal D_N^o[v_N^o]$ of (6) and the negatives
of these scalar subtractions, alongside the old terms. Take the
coefficient containing every label once and integrate against the
full undivided density, dividing by the original vacuum.
Every new nonscalar counterterm has one original site, with
derivatives on the profiles of order at most two in total by
profile derivatives (7). The scalar contacts have a single
center with derivatives of order at most five. The coefficients
of a set depend only on its labels, the root and the unmarked
calculation. With profiles of empty common intersection every
correction on that set vanishes. For the scalar this follows
also for differentiated profiles since the support of a derivative
is contained in the original closed support. Thus there is exact
agreement with the products of the single fields on pairwise
separated supports.

Total parity, the real signs of moving each variable to the
left, equivariant anchor averages and the original order
of the letters give graded permutation symmetry. Restricting
to a smaller label list leaves the corresponding coefficients
unchanged. A cubic stencil carries the source-order sign of
one odd label when moved past another label. Reversing the
three letters within it is a separate sign. Use current (2) for the coefficient
$H_I$ of the **exponential**, with all source variables moved to
the left in the exponent convention. Write $b_I$ for the number of odd labels
(distinct from the weight $b(I)$ in (1)). In field order the
half-operator is
$$
        A_I=\mathrm i^{b_I}(-1)^{b_I(b_I-1)/2}H_I
                         =\mathrm i^{b_I\bmod2}H_I .
$$
If a term of $H_I$ has coefficient $c$ and $k$ actual $X$ slots,
its coefficient on the corresponding ordered centered fields
is $\mathrm i^{b_I\bmod2-k}c$ by
[words (3)](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
Indeed the factor $\mathrm i^k$ in that identity then gives
exactly the displayed half-operator. For one odd label the
coefficients on the centered fields are $c$ for a single slot
and $-c$ for three slots. All columns and their inverses operate
in the fixed $X$ coordinates, without a further phase per term.

## 4. Fixed volume

**Theorem 2.** At fixed period and fixed observing level $s$
the densities with their unmarked normalization are bounded
in $L^\infty$ by $C_{p,s,d,B}$, and converge in $L^1$ on a
single further subsequence of cutoffs, for all these words,
levels and selected periods. The limit is unchanged when the
insertions start instead at $t(N)<N$, $t(N)\to\infty$.

**Proof.** At the stop each nonscalar factor in the finite
partition expansion costs at most $C_p V_s L^{109s/100}$,
where $V_s$ counts the sites. The extracted scalar remainders
above it are summable by (9) and the old bounds. The finitely
many pending scalar subtractions below it cost at most
$C_p\sum_{j<s}V_j L^{109j/100}$, summing over levels.
The polynomial in this bound has finite degree for each $p$.
Apply [density (1)–(3)](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.
The unmarked stop bound and the transfer of the full ket are
unchanged. The dense selection now uses the $C^6$ norm.
It is countable over all the specified periods, label choices
in a basis, boxes and observing levels. Linear extension uses
the bounds at the given stop.

For birth at $t$ use (7) for the difference at that stop.
In the scalar sum over common steps use
$$
   \sum_{j<t} L^{-31j/100}\omega_j+
                 \sum_{j\ge t}L^{-31j/100}
       \le C L^{-(t-1)/20},
$$
where both sums are over integration levels. The same
comparison holds for the old sets by products §4.
Telescope the finite partitions and the packing as in
matching §4. This bounds the stop difference by
$C_{p,s,d,B} L^{-(t-1-s)/20}$ for $s<t$. At a later start
the coefficient of the finite observation on the retained ket
has operator norm at most
$C_p(1+V_t L^{109t/100})^p$ by the stencil bounds, the
scalar estimates and $\|X_i\|\le1$. At fixed $p$ this is
bounded by $e^{C_p V_t}$. This is the estimate needed in
birth (2) and in the reflection comparison. $\square$
## 5. Any number of labels away from the remaining diagonals

Let $0<r\le1$ be a physical distance. For every set $I$ with
$b(I)>1$ require every tuple of points in the respective profile
supports to have diameter at least $r$. Only two kinds of tests
are needed. Test a field of dimension five with any other new
field, and test three fields of dimension $9/2$. This condition
imposes no separation inside an allowed pair of fields of
dimension $9/2$. Old fields may be anywhere.
On every set with $b(I)>1$ use **zero** additional term in the
bare exponent and zero scalar subtraction. On its proper subsets
continue to use the prescribed rule for each subset. Write $G_s(I)$
for the resulting evaluated arrays, including all terms generated
from the proper subsets.

**Proposition 3.** For $p$ labels supported in one fixed box
the fixed-period conclusions of Theorem 2 hold under this
separation. There is a bound by $C_{p,s,d,B}r^{-16p}$ at a
fixed observing level. The constants in the following bounds
on the arrays and scalars of the box are independent of $d$.

**Proof.** Choose
$$
         R=R_0+\left\lceil 2\log_L(1/r)\right\rceil ,
                   \qquad L^R\le L^{R_0+1}r^{-2}.                    \tag{10}
$$
Here $R_0$ depends on $p$ and the fixed constants, independently of
$r,d,N$. An evaluated nonscalar entry or extracted scalar with
$b(I)>1$ reads microscopic descendants meeting every profile
support. Derivatives have the same support property. By tests (1)
its cover at level $s$ satisfies
$$
                 1+n\ge c r L^{19s/20}.
$$
This also applies to the images of the lower subtractions.
If $s\ge R$, then $r\ge L^{-(R-R_0)/2}$ gives
$rL^{19s/20}\ge L^{9s/20+R_0/2}$. A spare output exponent
therefore gives $C\exp(-c' rL^{19s/20})$ on the whole
evaluated output at this level. Take any fixed additional
reserves needed for the next cell sum.

Here are details of the induction including the dependence on
$r$. Denote by $g_{k,s}$ the largest of the evaluated per-root
costs at a given size $k\le p$ in this box, before summing
over the finitely many sets. The estimates (7) on sets with
$b(I)\le1$ are at most $C_p L^{109s/100}$. On the remaining
sets start at zero and use the **unprojected** marked recursion.
At $s\ge R$ suppose the estimates at $s+1$ are at most
$K_p L^{109(s+1)/100}$. The linear part costs at most $CL$
times that bound. Each nonlinear product of $m$ terms costs at
most
$$
       C_p (P L^s)^{m-1} K_p^m L^{109m(s+1)/100},\qquad 2\le m\le p,
$$
by connected (3). The same bounds hold for the extracted scalar.
Choose $K_p$ first for the allowed sets. With $R_0$ large enough
half the spare exponential pays all these terms and $L^{6s}$.
Thus for $b(I)>1$ the output at $s\ge R$ costs at most
$$
                      L^{-6s} e^{-c'' r L^{19s/20}} .                \tag{11}
$$
This closes the induction. It also proves the bound for the
difference of two starts times $C_p\omega_s$ on the common
levels, after telescoping a product. At $t-1$ take the two
individual bounds. For the following steps a factor $m$
and $\omega_{s+1}/\omega_s=L^{1/20}$ fit the same choice
of $R_0$ enlarged by a fixed amount.

For $s\le R$ the bound needed is
$$
           g_{k,s}\le C_p L^{(4k-2)R+2k(R-s)}.                       \tag{12}
$$
It holds at $R$ by the preceding estimates or at $N<R$ by
the top conditions. For sets with $b(I)\le1$ it follows
directly from (7). For the others the linear multiplier on the
constant of (12) is $CL^{1-2k}$. For a nonlinear term with
sizes $k_j$ adding to $k$, the exponent from the factors and
the price of the product is at most
$$
      (4k-2m)R + 2k(R-s-1)+(m-1)R
          \le (4k-2)R + 2k(R-s)-(m-1)R .
$$
Induct first on $k$ to fix the forcing, then downwards on $s$.
Take $CL^{1-2k+1/20}<1/2$ also for the differences.
This proves (12) and the corresponding estimate for scalars
on $b(I)>1$. The comparison with $t$ only needs $t>R+1$ at
each fixed $r$.

In the scalar sum use the remaining cover reserve to sum
over possible roots of an entry meeting the box. This costs
$C_B L^{4s}$ by the counting argument of Lemma 2.
The sum above $R$ is bounded by (11). Below $R$ the bound is
$C_{p,B}L^{(6k+2)R}$ by (12), using $L^{4s}$ for the sum
and $L^{(6k-2)R}$ as the largest cost per root.
For the allowed sets use (9) and the original scalar bounds.
Thus each set of size $k$ has scalar cost at most
$C_{p,B} L^{8kR}$. At a fixed stop each nonscalar factor
costs at most this power times $C_{p,s,d,B}$. In a partition
the sizes add to $p$. This gives the stated power of $r$
by (10). For convergence of the difference at fixed $r$,
the lower set of levels is finite, and the upper scalar
sum for the common levels with $\omega_s$ converges to zero
by (11) after summing the roots. The remaining tail above $t$
also tends to zero. Apply the fixed-volume proof of Theorem 2.
$\square$
## 6. The reflected form and the cell sum

Use [current §§1–4](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**,
[volume (1)–(6)](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**, and
[the joint list §§1–5](overlap_antiperiodic_tags_dec25.md),
blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**.
Let $Y$ be a buffered auxiliary factor at level $s$ as in volume §1.
Use a cell of side $\ell$ as there, with margin $\delta_0>0$
for the profiles. The constants can depend on $s,p,\ell,\delta_0$.

**Theorem 3.** The products of §§1–5 on the stated test domains
have the time-reflected positivity of products Theorem 5 and,
with the auxiliary list, its positivity on each axis.
The bound at the cutoff limit is
$$
     |\omega_d(f_1,\ldots,f_p;Y)|
         \le C_{p,s,\ell,\delta_0}\,r^{-16p}\,\|Y\|_{L^1}
              \prod_{\substack{i\\\mathrm{labels}}}\|f_i\|_{C^6}.    \tag{13}
$$
Use $r=1$ if $b(I)\le1$ for the whole set. The constant is independent
of the selected period. The four-space limits on one further
subsequence of periods obey the same estimates, adjoints and positivity
on the prescribed planes. The order is cutoff first, then volume.

**Proof of positivity at fixed period.** Write $S=C\gamma_4$
for time reflection. The multiplicative antilinear action sends
each $X$ to $\mathrm i S X$ at the reflected site.
Each centered derivative carries its axis sign, each clover
the product of the two plane signs. To obtain the **physical**
action on a single label remove the common $\mathrm i$ on an
odd label as in current §1. Thus the color-alternating cubic
has $-S^{\otimes3}$ and the curvature pair of (1) in one mark
has $-S^{\otimes2}$ times the plane sign. On the quadratic
derivative stencils use $-S^{\otimes2}$ and both derivative signs.
The symmetric order of derivatives and the orthogonal removal
of the cyclic average commute with this operation. For another
axis conjugate by the signed permutation of the hierarchy.

The tests of one mark transform in those same coordinates, by
the band exchange, transformation of the radial forms and the
dual factorials. All derivatives in (1) of profile derivatives
carry their axis signs. Uniqueness in (4) there and transport
(8) there give the intertwining of the columns, the matrices and
their lifts. The array of a set with $b_I$ odd labels therefore
transforms with $\mathrm i^{b_I}$ times its conjugate label
array, as in current (1). This follows through (5)–(6) including
the real signs in the ordered products. The scalar Taylor operation
has the same property since all its orders are total orders.
The zero prescription on $b(I)>1$ is equivariant as well.
For two disjoint groups $I,J$ on the two sides of the plane
the exponent splits and gives
$H_{I,J}=(-1)^{b_I b_J}H_IH_J$, hence $A_{I,J}=A_I A_J$.
Reversal supplies $(-1)^{b_I(b_I-1)/2}$ on the reflected group.
The transformation of $H_I$ above now gives current (3),
$A_{\Theta I}=\mathrm i^{b_I\bmod2}\Theta_p A_I$,
where $\Theta_p$ on the right is the multiplicative antilinear
action at the chosen plane as in current §1.
At start $t$
the stencils and their pullbacks fit the chosen half by birth §1
for large $t$. Apply the comparison of current §4 with the bound
on the observation in Theorem 2 and the fixed-$r$ comparison of
Proposition 3. For finitely many words in a half, reflected
against one another, take the minimum of their admissible $r$'s
and twice the positive margin from the reflection boundaries.
This suffices for every product in the matrix. The argument
proves positivity after removing the cutoff in both parities.
Elementary and measured words enter on the time axis by the
joint list, using the same centered slot convention and the
gauge invariance of the new stencils.

**The filled torus.** Put $p$ labels in each of $M^4$ cells,
$M=d/\ell$. The within-cell arrays are computed on their own
labels. The estimates of Proposition 3 give cost at most
$C_p L^{8kR}L^{109j/100}$ at level $j$ per set of size $k$.
One additional cover exponent sums over the possible cells
at a given root as in volume §2. Choose the radii
$$
            r_j=r_* L^{-8R} L^{-2\max(j,s_0)}
                                                                    \tag{14}
$$
with $s_0$ depending on $p,\ell,\delta_0$ and the fixed
parameters only. The per-root sum $g_j$ of within-cell
costs with these radii satisfies
$g_j\le C_p r_* L^{-91j/100}$ for $r_*\le1$.
The sum of the scalar remainders within a cell at radius
$r_{s_0}$ is bounded uniformly by the scalar estimate of
Proposition 3, since $r_{s_0}^k L^{8kR}\le r_*^k$.

For a set meeting $m\ge2$ cells all additional bare terms on
that set are zero after evaluation. This includes the old
counterterms because the supports have empty common intersection.
The exact recursion has initial value zero. By products (13)
the output cover at $j\ge s_0$ is at least
$c_0(m-1)L^{19j/20}$. This count follows by joining the covering
balls and charging each of the separated cells a disjoint
initial length of the joining tree. Changing from $r_{j+1}$
to $r_j$ costs at most $L^{2pm}\le L^{4p(m-1)}$.
For the per-root sum $q_j$ over these sets one therefore has
$$
 q_j\le\sup_{m\ge2}
   L^{4p(m-1)}e^{-2c_0(m-1)L^{19j/20}}
       \big(CL q_{j+1}+p_j(g_{j+1}+q_{j+1})^2\big) .                 \tag{15}
$$
This is the sum in connected (2) with independent choices at
the different inputs. No factor proportional to the number of
cells is put into the smallness condition. Take
$p_j\le P L^{j/10}$. First choose $s_0$ so the prefactor times
$CL$ is at most $\tfrac14 e^{-c_0 L^{19j/20}}$. Then choose
$r_*$ so $p_j(g_{j+1}+q_{j+1})\le1/2$ under the induction
$q_j\le C r_* e^{-c_0 L^{19j/20}}$. This proves the induction
from the zero initial value. For $j<s_0$ the radius is constant,
so decrease $r_*$ once for those finitely many steps to keep
$q_j\le C_{s_0}r_*$. Neither choice depends on $R$.

For the intercell scalars the same computation applies with
the bound on the scalar map in connected (2). Passing to the
common radius $r_{s_0}$ at $j\ge s_0$ costs at most
$L^{4p(j-s_0)(m-1)}$. Increase $s_0$ first so a spare half
of the cover exponent pays this simultaneously for every $j$.
The sum of $V_j\exp(-c L^{19j/20})$ over levels is at most
$C d^4$. At the fixed observing level the remaining change of
radii costs a constant per cell by the same estimate. The
pending scalars below it have the same bound per cell since
there are only finitely many levels.

Thus the only new dependence on $R$ in the filled bound of
volume (4)–(5) is the extraction factor $L^{8RpM^4}$.
The joint law of the disjoint buffered reads gives the
product of the $L^1$ norms of $Y$ there. Use the reflected form
at fixed period at degree $pM^4$, which was proved before using
any cell estimate. The chessboard bound of volume (6) takes
the $M^4$-th root, leaving $L^{8Rp}\le C_p r^{-16p}$
by (10). This proves (13).
**Limits and joint tests.** Apply the dense selection of volume §4
and joint list §§2–4 on rational boxes with rational positive margins
and rational lower bounds on the distances. The definitions coincide
on intersections at finite cutoff since $r$ only enters the estimates.
Include on the same sequences every auxiliary level and the elementary
and measured list, with the latter's contact measure and buffers as
there. The estimate for their product with the marks is obtained by
applying (13) inside the joint list factorization. All signs are
preserved in that factorization. The support condition for reflection
uses the original buffer also for the extra reads of the elementary
observations. Passage of the inequalities to the selected limits
uses only convergence of finite matrices. The inherited translations
by $a_0\mathbb Z^4$ and signed permutations for the local and
auxiliary words pass through (4)–(6) and the Taylor prescriptions.
For these words the adjoint identity follows as in products (18)
by first taking a plane below the compact support. With elementary
and measured data keep the restriction immediately following (18)
there. $\square$

More explicitly, let a smooth joint test $\Phi$ be supported in
a fixed compact box where every prohibited subtuple has diameter
at least $r$. Here a prohibited subtuple means a set violating (1).
Tile a neighborhood by product cubes of side $r/64$ in each
coordinate and use a smooth partition of unity with fixed overlap
obtained by scaling a single partition. Keep the enlarged cubes
within the prescribed outer box and margins, reducing the side
by a fixed factor if necessary. On a twice enlarged product cube
meeting the support, each prohibited diameter remains at least
$r/2$. There are at most $C_{p,B}r^{-4p}$ cubes.
Expand each localized test on its scaled cube in Fourier modes,
extending by zero to a slightly larger periodic cube. Multiply
each mode by product cutoffs equal to one on the localized
support and supported in the enlarged cube. The coefficient
at frequency $n\in\mathbb Z^{4p}$ costs at most
$C_{p,B}\|\Phi\|_{C^{10p+2}}(1+|n|)^{-10p-2}$ by integration
by parts in a largest frequency coordinate. The product of
the $C^6$ norms of the cutoff modes costs at most
$C_p r^{-6p}(1+|n|)^{6p}$. Summing (13) therefore gives
$$
       |\omega_d(\Phi;Y)|
      \le C_{p,s,B,\delta_0}\|Y\|_{L^1}\,
                     r^{-26p}\|\Phi\|_{C^{10p+2}} .                  \tag{16}
$$
At fixed $d$ the finite-cutoff bound follows by the same expansion
using Proposition 3 with a period-dependent constant. Hence the
definition is independent of partition and includes the limit
of the actual cutoff distributions there. Within a half one uses
cutoffs staying in that half, so positivity extends to the joint tests.
If the full set satisfies (1) use $r=1$ everywhere.

This proves a distributional bound on the open set indicated in
§5, including arbitrary coincidences of old labels, one new field
with them, or two $9/2$ fields with them. It includes total derivatives
by moving those derivatives to the joint test. It gives no
operator identification of the resulting total derivatives with
other independently normalized coordinates. A polynomial bound on
approach to a remaining diagonal does not specify its local operator
counterterms. The first missing ones include a $5$ with a $9/2$
and three fields of $9/2$. No grade is claimed.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
