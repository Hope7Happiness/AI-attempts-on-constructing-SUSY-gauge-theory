# What bulk pressure and conditional link laws leave undetermined

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/currents, internal AI author.
Issue #305, adjoint overlap C14 and C18. Input main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`.

The obstruction here concerns inference from estimates. We exhibit
a **different** positive gauge density on the same admitted space.
It preserves the massless vacuum exactly, preserves every single-link
conditional law and has the same bulk pressure bounds specified below.
Yet a fixed four-row connected reading at distinct physical sites
diverges even at every prescribed coarse gauge field. In the
[bounded two-row test](occupation.md) one specified second step
approaches one. The comparison changes relative weights of disconnected
sectors. **The original plaquette product is fixed in #305. Its
terminal normalization remains open.**

## 1. Positive charged input with uniform pressure control

Use the original thermal $N=32b$, $b=3^j$, $V=N^4$,
$\beta=4\log N/K_0$, $K_0>0$ fixed, $r=12\cdot32^4$ and unfluxed
adjoint overlap. Write $d\mu$ for product fine Haar times the
[original plaquette product](../../overlap_adjoint_20261205/gauge_weight.md),
$p(D)$ for the oriented vacuum Pfaffian and $Z_0$ for its integral.
Use the prescribed straight terminal products $W$ and **unnormalized**
weighted fiber integrals from
[the charged pressure theorem](../../overlap_adjoint_20261205/conditional_charged_pressure.md).
Thus $Z_0(W)$ integrates to $Z_0$ against product terminal Haar.

Fix two distinct terminal sites and one real color coordinate at
each site. Take their two Weyl pairs of positive chirality in the
order of [the four-row proof](../../overlap_adjoint_20261205/prescribed_terminal_fibers.md).
Write $B(W)$ for the fiber integral there. Its integrand $B(U)$
against the original gauge weight is zero except on fields with
exactly four zero modes, all of this chirality. On those fields it is
\[
 p'(D)\sqrt{\det_{\ker D}(\Pi_0 Q_b^* P_{\rm rows} Q_b\Pi_0)} ,
\]
where $\Pi_0$ projects onto the kernel and $P_{\rm rows}$ onto the
chosen four terminal coordinates. The physical connected quartic with
the prescribed contacts subtracted is $b^{-2}B(W)/Z_0(W)$.
The chiral two-row contact is universal on the fiber, so the
unconditional reading is also $b^{-2}\int B(W)\,dW/Z_0$.
The factor $b^{-2}$ comes from four original physical means.
A fixed color component is sufficient. A gauge invariant reading
can sum each Weyl pair over its three colors, since the rotations
on real color coordinates are orthogonal. All nine terms have the
same nonnegative orientation.

Two signed inputs are important.

* The [prescribed-fiber construction](../../overlap_adjoint_20261205/prescribed_terminal_fibers.md)
  gives admitted representatives of index four with exactly four
  zero modes, uniform detection on these rows and a uniform lower
  bound on $N$ times the next singular value. In each sufficiently
  fine finite volume these properties, with reduced margins,
  persist on an open set. Indeed the Wilson gap gives continuity of
  the index and the next singular value. The index prevents lifting
  any of the four zero modes while the gap prevents extra zeros.
  The kernel projector and projected Gram determinant are then
  continuous. There are also invertible representatives. Hence
  both integrals are positive for every $W$.
* [Conditional charged pressure (1) and its two-site clause](../../overlap_adjoint_20261205/conditional_charged_pressure.md)
  give, uniformly in $W$ for sufficiently large $N$,
  \[
   \left|\log\frac{Z_0(W)}{Z_0}\right|
    +\left|\log\frac{b^{-2} B(W)}{Z_0}\right|
    \le C_r V(1+\log\beta)\beta^{-1/5}.                         \tag{1}
  \]
  The upper bound on the selected coefficient follows also from
  the full positive top on that sector, as shown in §3 below.
  Here $b^{-2}/[2/(b+1)]^2=c^2$ with $c=(1+b^{-1})/2$.
  The open-set statement by itself supplies no uniform estimate
  of the size in (1).

## 2. A smooth comparison and exact one-link conditionals

At large $N$ choose the single scalar
\[
 \lambda_N=1+N\sup_W\frac{Z_0(W)}{b^{-2} B(W)}.
\]
It is finite and
\[
 0\le\log\lambda_N\le
 \log(1+N)+C_r V(1+\log\beta)\beta^{-1/5}
 \le C'_r V(1+\log\beta)\beta^{-1/5}=o(V).                      \tag{2}
\]
Take $\lambda_N=1$ on any finite initial segment where (1) is
unavailable. The comparison multiplies $d\mu$ by $\lambda_N$ on
$|\operatorname{index}(D)|=4$ and by one elsewhere. Use a tilde
for its integrals. The multiplier is independent of the actual
field $W$ being evaluated. Both signs of the index receive the
same weight. It is gauge invariant and translation invariant since
the index is, including conjugation by scalar site signs on moving
the temporal seam.

The [support and Wilson gap](../../overlap_adjoint_20261205/gauge_weight.md)
give a smooth index on the larger open region of fundamental face
chords less than $1/100$. An integer there is locally constant.
The original density is smooth and supported where all chords are
at most $1/120$. Its product with the multiplier on the larger
region therefore extends by zero to a smooth density everywhere.
In particular there is no atom and no extra boundary derivative.
The Pfaffian vanishes on every modified sector, so the entire
unnormalized vacuum measure is unchanged on every fiber and
unconditionally. This applies to all gauge spectators of that
vacuum.

In fact fix all fine links except one. Identify $SU(2)$ with the
unit quaternions in $\mathbb R^4$. A plaquette containing that
link is a fixed left and right translate of it or of its inverse,
hence an orthogonal transformation of the quaternion coordinates.
The fundamental chord is the Euclidean chord. Each required
closed cap on the remaining unit quaternion $u$ has form
\[
 \langle u,v\rangle\ge1-\tfrac12(1/120)^2>0
\]
for some unit $v$. Given two allowed endpoints, their convex
interpolation has positive inner product with every such $v$.
Its length is at most one and normalizing it to unit length
preserves all the displayed inequalities. The path never leaves
the gapped region, so the two indices agree. This argument needs
only the caps, even if the density vanishes at some intermediate
points. Consequently every nonzero one-link conditional integral
of the gauge weight, normalized on that slice, is exactly the
same. The same holds after multiplying both densities by any
common nonnegative insertion wherever the conditional denominator
is positive. The proof also works for sets of links with at most
one varied link per plaquette. These conditionals concern the
full link space with the complementary links fixed.

**Corollary for differential identities.** Keep all regularity
assumptions of [the Haar identity §4](../../overlap_adjoint_20261205/gauge_weight.md),
[the complete source derivative §5](../../overlap_adjoint_20261205/ward20_source_derivative.md)
and [the regulated Ward functional §§4–6](../../overlap_adjoint_20261205/ward20_current_and_defect.md).
On the gapped neighborhood the multiplier has zero link derivatives
and carries no Grassmann variables. Hence a link or Berezin derivative
of a weighted coefficient with the multiplier inserted is the
multiplier times the **whole** original derivative, including the
original collar derivative, the derivatives of moving rows and all
source minors. For a link derivative the differentiated product
extends by zero as above. Integrating that total derivative against
product Haar still gives zero, and the analogous Berezin integral
of a total Grassmann derivative still vanishes. Thus those pointwise
differential operators, contact rules and Schwinger–Dyson and Ward
equations, with every original defect retained, apply to the
comparison with its own weighted integrals. There is no assertion
that individual terms of the integrated identities are unchanged.
This argument applies to componentwise identities with the stated
boundary regularity. It supplies no link differentiability of
arbitrary measurable spectators or of a sharp low-band cutoff.

## 3. A prescribed diverging connected reading and second deletion

In the comparison every field contributing to $B$ has index four.
The [rank-four contact identity](../../overlap_adjoint_20261205/prescribed_terminal_fibers.md)
applies with the new gauge factor as it is fieldwise before
integration. It has vacuum term $(1+t)^2 Z_0(W)$ and extra term
$t^2\lambda_N B(W)$ for the perturbation $t Q_b^*P_{\rm rows}Q_b$.
Thus on every $W$ the **increase** in the physical connected
coefficient is
\[
 (\lambda_N-1)b^{-2} B(W)/Z_0(W)\ \ge\ N .                       \tag{3}
\]
Integrating after multiplying by $Z_0(W)$ gives the same lower
bound without conditioning. Summing the two color traces cannot
reduce it.

For [occupation §3](occupation.md) start the flag with precisely
these two pairs. Use either $h=1$ or $h=\Lambda/b$ at fixed
$\Lambda>0$, and $\nu=(bc)^{-1}$. For any $0<t\le\nu$ give both
pairs strength $t$ and all others zero. The one-pair density is
$p(D)$ and the two-pair density is exactly
\[
 p(D)+t^2 B(U).                                                   \tag{4}
\]
Indeed for invertible $D$ the projected $J$ between rows of one
chirality vanishes, as $J$ is odd and $\Pi_h$ preserves chirality.
At a singular field the four rows can be injective on the kernel
only if it has dimension four in the chosen chirality, by the
multiple-of-four kernel count. In that case the four images fill
the row space and the remaining determinant in occupation (1)
is empty. Its kernel factor is exactly $t^2$ times the projected
volume above since $\Pi_h$ fixes every zero vector. Missed kernels
annihilate both terms. This argument also gives (4) for rank
deficient projected rows.

By nonnegative increments, (4) bounds the full density at strength
$t$ from below. In particular at $h=1,t=\nu$ the physical top
satisfies $T_b\ge c^{r/2}\nu^2 B(U)$, proving the upper comparison
used in (1). Under the changed weight, at $t=\nu$,
\[
 \frac{\widetilde Z_2(W)}{Z_0(W)}
 =1+\nu^2\lambda_N\frac{B(W)}{Z_0(W)}
 \ge1+c^{-2}N,\qquad
 \widetilde q_2(W)\ge1-\frac{1}{1+c^{-2}N}.
\]
Both bounds hold without conditioning as well. At any fixed
fraction $0<s\le1$, (4) and occupation (2)'s proof give
\[
 \frac{\widetilde Z(s\nu)}{Z_0}\ge1+s^2c^{-2}N,\qquad
 \widetilde{\mathbb E}_{s\nu} A(s\nu)
   \ge1-\frac{1}{1+s^2c^{-2}N}.
\]
Thus neither occupation criterion has the required uniform slack.
The full physical top ratio is at least $c^{r/2}(1+c^{-2}N)$.
All powers of $c$ are harmless only because $r$ is fixed.

## 4. Which estimates survive

Let $I$ be any finite nonnegative integral against the original
gauge weight, on the full space or on a prescribed terminal fiber.
Then $I\le\widetilde I\le\lambda_N I$. For two strictly positive
such integrals,
\[
 \left|\log\frac{\widetilde I_1}{\widetilde I_2}
             -\log\frac{I_1}{I_2}\right|\le\log\lambda_N .
\]
The bound holds also for positive normalized expectations.
Zero integrals stay zero. In particular the following conclusions
persist, allowing an enlarged constant at the stated precision.

* [Reflected pressure (1)](../../overlap_adjoint_20261205/mirror_join_pressure.md)
  and [conditional charged pressure (1)](../../overlap_adjoint_20261205/conditional_charged_pressure.md)
  retain their $C_r V(1+\log\beta)\beta^{-1/5}$ errors. Within
  any one index sector the normalized law is identical.
  The pointwise lower bound $T_b\ge c^{r/2}p(D)$ is unchanged. [Relative pressure (1)](../../overlap_adjoint_20261205/massless_relative_pressure.md)
  for all $0\le m\le M/N$ retains its $C_M V\beta^{-1/40}$
  precision since $(1+\log\beta)\beta^{-1/5}\le C\beta^{-1/40}$.
* The [energy law](../../overlap_adjoint_20261205/running_energy_law.md)
  has the same limiting scaled log moments and the same large
  deviation bounds at speed $V$, including the conditional laws
  covered by the charged pressure theorem. Apply the ratio
  inequality directly to the exponential observable and to each
  event. The global mean error $O_M(\beta^{-1/80})$ also persists.
  In detail at $|t|\le1/2$ the original global log moment per
  site for $e^{t\beta E}$ differs from $-(9/2)\log(1-t)$
  by at most $C_M\beta^{-1/40}$, by the common-box estimate in
  that proof. The new error is at most this plus (2) divided
  by $V$. The two convex slopes from zero at
  $t=\pm\beta^{-1/80}$ then differ from $9/2$ by at most
  $C'_M(\beta^{-1/80}+\beta^{-1/40}\beta^{1/80})$.
  Here the comparison multiplier is held fixed throughout the
  moment calculation.
* [Local Wilson loop concentration](../../overlap_adjoint_20261205/running_local_wilson_law.md)
  for the specified bounded Lipschitz site averages persists.
  Each fixed-deviation probability bounded by $e^{-aV}$ is
  now bounded by $e^{-aV/2}$ for sufficiently large $N$.
  The same sampled-site laws follow, and in the translation
  invariant vacua the site can again be fixed. The plaquette
  first moments follow by truncation as in that proof. Each
  orientation has limiting lower mean at least $3/4$ and the
  sum tends to $9/2$, forcing all six limits. This also gives
  uniform integrability for each fixed filled Wilson loop by
  the finite filling inequality there.

The multiplier uses a global topological label. No plaquette
factorization or positive transfer kernel is asserted for the
comparison. It preserves the listed information while changing
the relative normalization between components invisible to
single-link moves. An upper bound for the original measure
requires information sensitive to those weights or another
estimate beyond these retained conclusions.
