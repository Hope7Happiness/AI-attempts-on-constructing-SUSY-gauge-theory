# Local fields of every fixed dimension, in a scheme of sufficient order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **426348fd**, and [the gauge-row note](overlap_gauge_rows_dec25.md) of the same pull
request, blob **dfb7646472768599e21d88fb0d9a6865e7f97a21**. Use
[the step note](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[one mark](overlap_composite_five_dec25.md),
blob **887396f0de5db114c2be7fd4cd506b53b65eb821**,
[profile derivatives](overlap_composite_jets_dec25.md),
blob **d95219f72baf171408e50853456ffde982106621**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the collision note](overlap_composite_collisions_dec25.md),
blob **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**,
[linear](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
[insertions](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[tests](overlap_division_tests_dec24.md),
blob **91e6fc7d795a6984db065e1c4855a78dffcd575b**,
[connected](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**,
[scalar](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
[matching](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**,
[birth](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**,
[widths](overlap_division_widths_dec25.md),
blob **9bf16fb3d6a8b0ed05467a775553da470bc5698c**,
[ends](overlap_occupied_ends_dec24.md),
blob **3c27ff60b3809220492baf75556549295d15ff1b**,
[bands](overlap_occupied_bands_dec24.md),
blob **f7332454fb005e30cec2a97a8cb97eaced2631b5**,
[inherited](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**,
[wave](overlap_occupied_wave_dec24.md),
blob **98e52052436fd601bd05b5449c38bdfced0c89c0**,
[startup](overlap_occupied_startup_dec24.md),
blob **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**,
[components](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**,
[running](overlap_occupied_running_dec24.md),
blob **52565373e8e22a80c3396679b6485691534042a8**,
[inverse](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
[target](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**,
[density](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**,
[current](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**,
[hierarchy](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[volume](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[the scheme note](overlap_scheme_change_dec25.md),
blob **1daa6019ceb38486277facb8552e1b49c527b9f6**, and
[the scope review](overlap_composite_scope_dec25.md),
blob **9842289a3931dfeb4e4ad8aedaa5e4eaae945f34**.

The packets have renormalized fields of dimension three to five, and their products under a
restriction on the coincidences. The lists of readings and of surviving terms were made by hand
for each dimension. Here we give the argument for an arbitrary dimension $\Delta$ and an arbitrary
number $p$ of fields, with all coincidences.

The result has one more condition than the earlier notes. A field of high dimension needs a
smoother block column and more derivatives in the norms than the packets use. We state what is
needed as the definition of a *scheme of order $D$* in §2. For the flat rows of the fermion column
the required bounds are proved here, and for flat gauge rows in the gauge-row note. For the
packets of the
unmarked integration and for the general estimates of the packets on marked arrays they are
**assumed**. These are used for $D=5$. For $D>5$ one has to read them, and the November inputs, with
other values of their parameters. This has not been done.

So no gate is completed by this note, and no grade is changed. Spin is antiperiodic on all four
axes.

## 1. The fields

**Jets.** Let $\mathcal B_r$ be the space of closed two-forms on $\mathbb R^4$ whose components
are homogeneous polynomials of degree $r$, and $\mathcal X_l$ the homogeneous polynomials of
degree $l$ with values in the spinors $\mathbb C^4$. Write $\mathfrak g$ for the adjoint color
triplet. A form $B\in\mathcal B_r$ has the radial potential
$$
     \mathsf A_B(x)_\mu=\frac{x^\rho B_{\rho\mu}(x)}{r+2},\qquad \mathrm d\mathsf A_B=B,\qquad x^\mu\mathsf A_B(x)_\mu=0 .      \tag{1}
$$
A **type** $\tau$ is a list $(r_1,\dots,r_n;l_1,\dots,l_k)$. Its weight is
$w(\tau)=\sum_i(2+r_i)+\sum_j(\frac32+l_j)$. Let $V_w$ be the space of the forms
$$
   v=\sum_{w(\tau)=w}v_\tau ,\qquad v_\tau(B_1,\dots,B_n;\xi_1,\dots,\xi_k),\quad B_i\in\mathcal B_{r_i}\otimes\mathfrak g,\ \ \xi_j\in\mathcal X_{l_j}\otimes\mathfrak g,     \tag{2}
$$
that are multilinear, symmetric in the $B_i$, antisymmetric in the $\xi_j$, and invariant under
constant rotations of $\mathfrak g$.

**Lemma 1.** *$V_w$ is the space of gauge-invariant local polynomials of dimension $w$ in the
gauge field and the gluino, with curvature of dimension two, gluino $\frac32$, covariant
derivative one. Total derivatives are included and no field equation is used. It is zero for
$0<w<3$. The parity of a field is that of $2w$.*

*Proof.* A gauge-invariant local polynomial at $0$ can be evaluated in the radial gauge at $0$,
$x^\mu A_\mu(x)=0$. This gauge is reached by a rotation that is trivial at $0$, and constant
rotations remain. In this gauge the Taylor polynomials of $A$ of degree $r+1$ run through all
homogeneous potentials with $x\cdot A=0$. The map (1) is a bijection of $\mathcal B_r$ onto them,
with the inverse $\mathrm d$, by Euler's identity. The Taylor coefficients of the gluino are
arbitrary. So invariant local polynomials are the invariant polynomials in these independent
coefficients, and the dimension is the weight. An invariant needs at least two factors, so
$w\ge3$. The parity is that of $k$, and $2w\equiv k$ modulo two. $\square$

The dimensions of $V_3,V_{7/2},V_4,V_{9/2},V_5$ are $6,24,85,196,460$, as in the packets. They are
finite for each $w$.

**Readings.** Let $G$ be an array with a root $o$ at level $s$, of either parity, with the scalar
at identity extracted. On its short regular entries put
$$
  (P_wG)(B_1,\dots,B_n;\xi_1,\dots,\xi_k)=h^k\,\partial_{\epsilon_1}\cdots\partial_{\epsilon_n}\Big|_{\epsilon=0}
      \sum G^{(k)}\big(\exp t_s{\textstyle\sum_i}\epsilon_i\mathsf A_{B_i}\big)[\Pi\xi_1,\dots,\Pi\xi_k],                              \tag{3}
$$
for each type of weight $w$. Here $G^{(k)}$ is the coefficient of $k$ slots, a link is the
exponential of $t_s$ times the unit-edge integral of the potential about $o$, and $\Pi$ is the
projection to the free band of the slot, as in step §2. By the symmetry of (3) and the gauge
invariance of $G$ this is an element of $V_w$. For $w\le5$ these are the readings of the packets,
up to the choice of coordinates.

**Stencils.** Let $\nabla_\mu$ be the centered covariant difference. For a type $\tau$ and an
invariant color tensor $c$ take at $o$
$$
  h^{-k}t_s^{-n}\;c\big(\nabla^{(\boldsymbol\mu_1)}F_{p_1},\dots,\nabla^{(\boldsymbol\mu_n)}F_{p_n};\nabla^{(\boldsymbol\nu_1)}X_{\alpha_1},\dots,\nabla^{(\boldsymbol\nu_k)}X_{\alpha_k}\big),                 \tag{4}
$$
where $\boldsymbol\mu_i$ has $r_i$ indices, $\boldsymbol\nu_j$ has $l_j$, and the orders of the
differences are averaged. Below the bare level they carry the good indicator of all their paths.
At the bare level they do not.

**Lemma 2.** *The stencils of weight $w$ have $P_{w'}=0$ for $w'<w$. The map from their
combinations to $V_w$ by $P_w$ is onto. So there is a linear map $v\mapsto\mathsf G_v$ into
combinations of (4), bounded uniformly in $s$, $h$ and the period, with*
$$
                P_{w'}\mathsf G_v=0\quad(w'<w),\qquad P_w\mathsf G_v=v .                                                    \tag{5}
$$
*The first statement is exact. The same holds for the stencils without indicator. The map
$v\mapsto\mathsf G_v$ can be chosen to commute with the signed permutations that fix $o$, where
the improper ones act antilinearly as in current §2. The readings (3)
with $w\le D$, or $w\le D-\frac12$ in odd parity, are bounded by a norm with $D-2$ moments.*

*Proof.* Write each centered difference as
$\frac12\sum_{\epsilon=\pm1}\epsilon\,(\text{transport by }\epsilon e_\mu)$, and the clover as
$\frac18\sum_{\epsilon,\epsilon'=\pm1}\epsilon\epsilon'(U_{\epsilon\epsilon'}-U_{\epsilon\epsilon'}^{-1})$,
with $U_{\epsilon\epsilon'}$ the product along
$\epsilon e_\rho,\epsilon'e_\sigma,-\epsilon e_\rho,-\epsilon'e_\sigma$. So (4) is a sum over
signs $\epsilon_1,\dots,\epsilon_q$ with the factor $\prod\epsilon_i$, where
$q=\sum(2+r_i)+\sum l_j=w-\frac32k$. All vertices of the paths are $o$ plus sums of the
$\epsilon_ie_{\mu_i}$. A link along $\epsilon_ie_\mu$ from $y$ is the exponential of
$t_s\epsilon_i\int_0^1\mathsf A(y+u\epsilon_ie_\mu)_\mu\,\mathrm du$. For $B\in\mathcal B_{r'}$
this is a homogeneous polynomial of degree $r'+2$ in the signs. A slot with test
$\xi\in\mathcal X_{l'}$ gives a homogeneous polynomial of degree $l'$, and the projection $\Pi$
adds terms of lower degree. So for a type of weight $w'$ with $k$ slots each term in the
derivative (3) is a polynomial in the signs of degree at most $w'-\frac32k$. The sum with the
factor $\prod\epsilon_i$ keeps only monomials that contain every sign, and it vanishes if $w'<w$.
A stencil with $k$ slots has no reading with another number of slots.

For $w'=w$ the term must be $\prod\epsilon_i$, and the projection does not contribute. A type with
$n'<n$ derivatives gives zero, because a clover vanishes at identity. For $n'=n$ each clover is
differentiated once and no transport is. The result is $c$ applied to the numbers
$\partial_{\boldsymbol\mu_i}(B_i)_{p_i}$ and $\partial_{\boldsymbol\nu_j}(\xi_j)_{\alpha_j}$,
symmetrized. These are coordinates of $\mathcal B_{r_i}$ and $\mathcal X_{l_j}$, so all forms of
this type occur. For $n'>n$ there is a factor $t_s^{n'-n}$. So in the order of $n$ the map is
block triangular, its diagonal blocks are onto and do not depend on $s$, and a right inverse is
bounded uniformly for $t_s\le1$. The indicator is one near identity. In a reading the potentials
have degree $r+1\le D-3$ and the slot tests have total degree $l\le D-3$, and $\Pi$ has all
moments by bands §2.

The signed permutations act through a finite group, a double cover because of the spinors, on the
stencils of weight $w$ and on $V_w$. The readings (3) commute with this action. So the average of
$g^{-1}\mathsf G_{gv}$ over the group is again a right inverse with (5), and it is linear in $v$
also for the antilinear elements. We take this choice from now on. $\square$

At the bare level a raw slot reads its own chiral component of the projected test, as in Lemma 1
(c) of the step note. The diagonal block of $\Pi$ is one at zero momentum, and its Taylor
coefficients of higher order only lower the degree. This holds also for the measured letters of
width $M$, which occur if the marks are born at a later level: $P_M(0)=P_-$ by (4) of
[bands](overlap_occupied_bands_dec24.md), and $P_M$ is analytic in a strip that does not depend on
$M$.

## 2. Schemes of order $D$

Let $D\ge4$ be an integer. Even fields have $w_0=3$ as lowest dimension and odd ones
$w_0=\frac72$. We consider even dimensions $w\le D$ and odd ones $w\le D-\frac12$.

**Definition.** A scheme has order $D$ if the following holds, with constants $C$ that are fixed
before $L$.

* **(S1)** The supporting fermion column has $m\ge D-1$ box convolutions.
* **(S2)** The packets of the unmarked integration hold with $R\ge\max(6,D+1)$ link derivatives,
  with this column and with the gauge row of (S3). The packets on marked arrays, namely the
  reduction and the gradient argument in linear §§2–4, connected §§1–3, birth, scalar and
  matching, hold with these derivatives and with $D-2$ moments. So do those that the products note
  uses for the limits, the positivity and the volume: target (2), density §§1–3, current §§2–4,
  hierarchy §4 and volume §§1–4. The errors that they bound by a
  fixed power such as $L^{-10}$ are at most $L^{-D-2}$. For this the caps on the curved balls are
  fixed with $D$, and $x$ is chosen after them.
* **(S3)** The flat stationary gauge row $\mathsf A_s$ satisfies, for each product of $j\le D-2$
  fine differences,
$$
 \sum_{v}e^{c|v-\operatorname{parent}(u)|_1}\|\Delta^j\mathsf A_s(u,v)\|\le CL^{-1-j},                                                   \tag{6}
$$
its nonprincipal aliases vanish at zero coarse momentum with order $D-2$, and its principal alias
there is $L^{-1}$ times an analytic function that is one at zero.

The number $h$ is chosen after $L$ so that a contracted pair costs at most $L^{-D-3}$, and $x$
after $L$ and $h$.

For $D=5$ this is what [one mark](overlap_composite_five_dec25.md) uses, with $m=4$, $R=6$ and
three moments. (S1) is a choice. The gauge-row note proves (S3) for each $J\ge\max(6,D-1)$, with
constants that do not depend on $L$, for two explicit averages with a definite choice of the
minimizer. What is left is (S2) and the comparison of these rows with the row of the November
source, as in §6 there. §7 lists the places.

**Lemma 3.** *Under (S1) the flat open fermion rows $K$ satisfy, for $j\le D-2$,*
$$
  \sum_ve^{c|v-\operatorname{parent}(u)|_1}\|\Delta^jK(u,v)\|\le CL^{-\frac32-j}.                                                                       \tag{7}
$$
*A homogeneous band test of degree $l\le D-3$ about the output root is mapped to $L^{-\frac32-l}$
times the same band test about the input root $o$, plus $L^{-\frac32-l'}$ times band tests of
degree $l'<l$ with bounded coefficients.*

*Proof.* The proofs in ends and bands hold for each number $m\ge1$ of box convolutions, with
constants that depend on $m$. By (7) of [ends](overlap_occupied_ends_dec24.md) the alias $l$ of a
row is at most $C\sqrt L(1+|l|)^{-1}\prod_\mu(1+|l_\mu|)^{-m}$ in a fixed strip, and there is the
cell factor $L^{-2}$. A difference costs $C(1+|l|)/L$. Bound $(1+|l|)^{j-1}$ by a constant times
the sum of the powers $(1+|l_\mu|)^{j-1}$. The sum over $l$ is finite if $m-(j-1)>1$, that is
$j<m$. Displacement of the contour gives (7). By (2) of ends the nonprincipal aliases vanish at
zero with order $m$, which is more than $l$. The principal one is $L^{-\frac32}$ times an analytic
matrix in the band frame that is one at zero, by (5)–(6) there. Differentiate the image of a plane
wave $l$ times at $p=0$. A derivative of $e^{\mathrm ip\cdot u/L}$ gives $u/L$, and a derivative
of the matrix or of the phase of the origin gives a bounded factor. $\square$

## 3. One step

Let $T_s,u_s$ be the linear step at one prescribed root, as in linear §1, and
$H_w=(t_s/t_{s+1})^n$ on the forms with $n$ curvature arguments.

**Theorem 1.** *In a scheme of order $D$ let $w\equiv w_0$ modulo one with $w\le D+1$, and let $G$
have the parity of $w$ and $P_{w'}G=0$ for all $w'<w$. Then, for each fixed output exponent $A$,*
$$
   \|T_sG\|_A+|u_s(G)|\le C_AL^{-w}\|G\| .                                                                                    \tag{8}
$$
*If $w\le D$, or $w\le D-\frac12$ in odd parity, then also*
$$
   \|P_wT_sG-L^{-w}H_wP_wG\|+\sum_{w'<w}\|P_{w'}T_sG\|\le C_AL^{-w-1}\|G\| .                                                          \tag{9}
$$
*Both hold for the raw combinations $\mathsf G_v$ at the first step, with $|v|$ for $\|G\|$. The
constant is fixed before $L$ and $h$.*

*Proof.* *Reduction.* By (S2) all terms other than one regular principal occurrence on short
inputs cost at most $L^{-D-1}\|G\|$. Long inputs, with $n^3\ge L$, cost $e^{-cn}\le CL^{-D-1}$.
The same holds for each contracted pair, by the choice of $h$. A term with $k$ open slots costs
$C^kL^{-3k/2}$ by the row sums in (7) with $j=0$. This is enough if $\frac32k\ge w$. So consider
the short terms with $\frac32k<w$, all slots open, on one common good ball as in linear §2. The
color frame is that of linear §3.

*Expansion.* The coefficient of the output is the input tensor $f$, evaluated on the fine field
and on the product of the $k$ rows. Put $J_0=D-2$. Write the fine logarithm divided by $t_{s+1}$,
and each of its first derivatives in a normalized coarse direction, as
$$
         \sum_{j<J_0}\mathsf a_j+\mathsf a_*,\qquad |\mathsf a_j|\le CL^{-1-j},\quad|\mathsf a_*|\le CL^{-1-J_0},                                       \tag{10}
$$
up to an error with a factor $C_{L,h}(1+b)^Ct$ or $S^{-1}$ on the Gaussian coordinates. Here
$\mathsf a_j$ is the unit-edge integral of a homogeneous potential of degree $j$ about $o$, and
the bounds are in the direction norm. This is Newton interpolation with (6) for distances up to
$L$, and the separate bounds beyond, as in linear (4). A Newton polynomial of degree $i$ has
homogeneous parts of degree $j\le i$ with coefficients at most $CL^{-1-i}\le CL^{-1-j}$, and we
collect the parts of one degree. Write the product of the $k$ rows, as a function of the fine
positions, as its Newton polynomials of total degree $l<J_0$ about $o$ plus a remainder. By (7)
they cost $CL^{-\frac32k-l}$ and $CL^{-\frac32k-J_0}$. The powers of the distance are paid by the
moments in the norm. If $k=0$ there is no such expansion.

Expand $f$ at identity in its link arguments. Stop when $R$ arguments are on $f$, with Taylor's
remainder. That term costs $CL^{-R}\le CL^{-D-1}$, since each argument is at most $C/L$. The
segment stays in the regular domain by linear §4. In a term with fewer arguments all of them are
evaluated at identity.

*Gradients.* A homogeneous potential $\mathsf p$ of degree $j$ is $\mathsf A_B$ with
$B=\mathrm d\mathsf p$ of degree $j-1$ plus the gradient of a polynomial that vanishes at $o$, by
the homotopy formula. For $j=0$ there is only the gradient. The unit-edge integral of the gradient
is a lattice gradient. By linear §4 a derivative of $f$ at identity with an argument of this kind
is at most $C_L(1+b)^Ct$ times the bound of $f$. So up to such errors each argument is either
$\mathsf A_B$ with $B\in\mathcal B_r$, at the cost $CL^{-2-r}$ with $r\le D-4$, or $\mathsf a_*$,
at the cost $CL^{-D+1}$.

*Counting.* Call the first kind of argument *curved* and give it the weight $2+r$. A slot
polynomial of degree $l$ has weight $\frac32k+l$. So a term with only curved arguments and Newton
polynomials costs $CL^{-w'}$, with $w'$ the weight of its type $\tau$, and it is a component of
the form $P_{w'}G$, applied to the coefficients of the polynomials. For this insert the band
projections in the slots, which does not change the term. The Newton polynomials in the band frame
are combinations of the band tests of (3) of the same and of lower degree, by the argument with
the frame in [one mark §2](overlap_composite_five_dec25.md). So the term is a combination of the
numbers $P_{w''}G$ with $w''\le w'$ and the same number of slots. It vanishes if $w'<w$.

A term with an argument $\mathsf a_*$ or with the remainder of the slots costs at most $CL^{-w}$,
by the following cases.

* $k=0$. The value is extracted and the gradient of $f$ at identity vanishes by color invariance.
  So there are at least two arguments. With $\mathsf a_*$ the cost is at most
  $L^{-D+1-2}=L^{-D-1}$.
* $k=1$. The value of $f$ at identity vanishes by color invariance, so there is at least one
  argument. With $\mathsf a_*$ the cost is $L^{-\frac32-D+1}=L^{-D-\frac12}$. With the slot
  remainder and a curved argument it is at most $L^{-\frac32-(D-2)-2}$.
* $k\ge2$. The slot remainder costs at most $L^{-3-(D-2)}=L^{-D-1}$, and $\mathsf a_*$ at most
  $L^{-3-D+1}$.

An odd $w$ is at most $D+\frac12$. So (8) holds for each $w\le D+1$, for the terms without a
derivative of the output. Derivatives of the output in the coarse links fall on first derivatives
(10) of the arguments, up to errors with a factor $t$, so they do not change the count. In the
scalar case the same count bounds $u_s$.

*The readings.* Let $w\le D$, or $w\le D-\frac12$ for odd parity. Replace $G$ by $G-\mathsf G_v$
with $v=P_wG$. This array has zero readings up to $w$, and (8) with $w+1$ gives the bound of (9)
for it. For $\mathsf G_v$ apply the output test of a type of weight $w'\le w$: homogeneous
polynomials for the coarse curvatures and slots. By (S3) and Lemma 3 the coarse radial potential
of $B\in\mathcal B_r$ becomes, up to a gradient, $L^{-2-r}\,\mathsf A_B$ plus $L^{-2-r'}$ times
potentials of degree $r'<r$ with bounded coefficients, times $t_s/t_{s+1}$. The slots behave in
the same way. So the reading is a sum of terms $L^{-w''}(P_{w''}\mathsf G_v)(\dots)$ with
$w''\le w'$, and $w''=w'$ only for the leading parts. By (5) it is zero for $w'<w$, and it is
$L^{-w}H_wv$ for $w'=w$. The errors with a factor $t$ or $S^{-1}$ are below $L^{-w-1}$ for large
$x$. For a raw stencil the part outside the good set costs $Ct_N^{-n}$ and gains
$e^{-cS_{x_N}^2}$, as in insertions §2. $\square$

This is the proof of one mark (4), with the list of terms replaced by the count of weights. For
$D=5$ it gives that theorem.

## 4. Tests and columns

Fix $\nu<1$ with $(1-\nu)(D+2)\le\frac1{20}$ and put $\rho_s=L^{-\nu s}$. The bounds (1) of tests
hold with this $\nu$, since a power of $1+s$ is at most $C_\nu L^{(1-\nu)s}$. For a function
$\Phi$ of $k$ positions use the norm (5) of the step note with at most $D+1$ derivatives at each
position. For a root at $z$ let $\ell_{i\mu}=(y_i-z)_\mu/\rho_s$. For a multi-index $\alpha$ on
the pairs $(i,\mu)$ write $\ell^{[\alpha]}=\ell^\alpha/\alpha!$. For a top dimension $\bar w$ of
the parity of $G$, with $\bar w\le D$ or $\bar w\le D-\frac12$, let
$$
   \mathcal PG=\big(P_wG(\ell^{[\alpha]})\big)_{w+|\alpha|\le\bar w} .                                                             \tag{11}
$$

**Lemma 4.** *If $\mathcal PG=0$ at the input root, then*
$$
      \|T_sG\|_{A,s}+|u_s(G)|_s\le CL^{-\max(\bar w+1,w_0)+\frac1{20}}\|G\|_{2,s+1},                                             \tag{12}
$$
*with $C$ depending on $D$ and the number of labels. For $\bar w<w_0$ there is no condition.*

*Proof.* If $\bar w<w_0$ this is (8) with $w=w_0$. Otherwise expand $\Phi$ at the input root to
the order $\bar w-w_0$. The coefficient of $\ell^{[\alpha]}$, in the units of level $s+1$, is at
most $L^{-\nu|\alpha|}$. The array $G(\ell^{[\alpha]})$ has zero readings up to $\bar w-|\alpha|$.
By (8) it contributes $CL^{-(\bar w-|\alpha|+1)-\nu|\alpha|}$. The remainder has the norm
$CL^{-\nu(\bar w-w_0+1)}$ on a support of cover $n$, up to a power of $1+n$ that spare cover pays,
and (8) with $w_0$ gives $CL^{-w_0-\nu(\bar w-w_0+1)}$. All exponents are at least
$\bar w+1-(1-\nu)(D+1)$. The coefficients depend on $\Phi$, and the norm has the supremum over
$\Phi$ inside the sum over output entries. There are finitely many $\alpha$, and we estimate each
one with the supremum of its coefficient. $\square$

In the columns below the profile is differentiated at most $j_w=w-w_0+1$ times, and the norm
$\|D^{(w)}_s\|$ is the one with tests in this smaller number of derivatives.

**Theorem 2.** *There is $L_0(D)$ such that for $L\ge L_0$ there are unique columns $D^{(w)}_s$
over $V_w$ and matrices, for all $w\le D$ (odd: $w\le D-\frac12$), with
$D_N^{(w),o}(f)=\mathsf G^{o}f(a_No)$,*
$$
   L^{-4}\sum_{u}T_sD^{(w),u}_{s+1}(f)=\sum_{w'+|\gamma|\le w}D^{(w'),o}_s\big(\rho_s^{|\gamma|}\partial^\gamma f\big)\,M_s^{(w;w',\gamma)},                               \tag{13}
$$
$$
   P_wD_s^{(w)}(1)=1,\qquad P_{w'}D^{(w)}_s(\ell^{[\alpha]})=0\quad\text{for the other pairs with }w'+|\alpha|\le w ,                                    \tag{14}
$$
*where $w'\equiv w$ modulo one. The matrices $M_s$ are the same for all roots. With a constant $K$
fixed before $L$, uniformly in $s$, $N$ and the period,*
$$
  \|D^{(w)}_s\|\le K,\qquad \|L^wM^{(w;w,0)}_s-H_w\|\le L^{-\frac{9}{10}},\qquad \|M_s^{(w;w',\gamma)}\|\le L^{-w-\frac{9}{10}}\ \ ((w',\gamma)\ne(w,0)).                               \tag{15}
$$

*Proof.* Induction in $w$, and for each $w$ downwards in $s$. At level $N$ (14) holds by (5),
since $\ell(o)=0$ at the root. Let $B(f)$ be the left side of (13), and let $K$ bound
$D_{s+1}^{(w)}$ and the lower columns. The lifts and placements are the same at all roots, so the
matrices are, as in §1 of [the inverse note](overlap_division_inverse_dec24.md) and in profile
derivatives §2.

*The matrices.* By (14) for the columns of level $s$ and
$\rho_s^{|\gamma|}\partial^\gamma\ell^{[\alpha]}=\ell^{[\alpha-\gamma]}$, the reading
$(w',\alpha)$ of the term $(w'',\gamma)$ in (13) is
$P_{w'}D^{(w'')}_s(\ell^{[\alpha-\gamma]})M^{(w;w'',\gamma)}$. It is $M^{(w;w',\alpha)}$ for
$(w'',\gamma)=(w',\alpha)$. For another pair it is zero unless $\gamma\le\alpha$ and
$w'+|\alpha|>w''+|\gamma|$. So the readings of (13) with $w'+|\alpha|\le w$ determine all
matrices, in the order of increasing $w'+|\alpha|$. The columns with $w''<w$ are known, and the
pair $(w,0)$ is the only one with $w''=w$.

*Their size.* A monomial $\ell^{[\alpha]}$ of level $s$ about $o$ is, at a child $u$, a
combination of the $\ell^{[\gamma]}$, $\gamma\le\alpha$, of level $s+1$ about $u$ with
coefficients at most $CL^{-\nu|\gamma|}$. For $\gamma\ne0$ the array
$D_{s+1}^{(w),u}(\ell^{[\gamma]})$ has zero readings up to $w-|\gamma|$. By (9) with
$w-|\gamma|+1\le w$ its image has readings of dimension $w'\le w-|\alpha|\le w-|\gamma|$ at most
$CKL^{-(w-|\gamma|+1)-1}$. With the coefficient this is at most $CKL^{-w-2+\frac1{20}}$. For
$\gamma=0$ use (9) with $w$. So the readings of $B$ are $L^{-w}H_w+O(KL^{-w-1})$ for $(w,0)$ and
$O(KL^{-w-1})$ for the others. The triangular solution has a bounded number of steps. So the
errors are at most $K^CL^{-w-1}$, and this gives the last two bounds in (15) for large $L$.

*The norm.* Expand $f$ at $u$ as in Lemma 4. For the constant write
$D_{s+1}^{(w),u}(1)=\mathsf G^u+G'$, where $G'$ has zero readings up to $w$. This gives
$CL^{-w}(1+K/L)$. The other parts give $CKL^{-w-1+\frac1{20}}$. In (13) the lower columns cost
$CKL^{-w-\frac9{10}}$. The term $(w',\gamma)$ there uses $j_{w'}+|\gamma|\le j_w$ derivatives of
$f$. So $\|D_s^{(w)}\|\le C'(1+KL^{-\frac9{10}})$. Take $K\ge4C'$ and larger than the raw cost,
and then $L$ large. $\square$

**Lifts.** For a label set $I$ and a top dimension $\bar w$ let
$\mathcal V_I=\bigoplus_{w+|\alpha|\le\bar w}V_w$ with $\alpha$ on $I\times\{1,\dots,4\}$, the
maximum norm, and
$$
   (\mathcal D_sv)(\Phi)=\sum_{w+|\alpha|\le\bar w}D^{(w)}_s\big(\rho_s^{|\alpha|}(\partial^\alpha\Phi)^\Delta\big)v_{w,\alpha},\qquad\Phi^\Delta(y)=\Phi(y,\dots,y).                       \tag{16}
$$
This uses at most $\bar w-w_0+1$ derivatives of $\Phi$. The reading $(w',\alpha)$ of the component
$(w,\gamma)$ is a bounded number times $P_{w'}D^{(w)}_s(\ell^{[\pi(\alpha-\gamma)]})$, where $\pi$
is the sum over the labels. By (14) it is one for equal pairs. For other pairs it is zero unless
$\gamma\le\alpha$ and $w'+|\alpha|>w+|\gamma|$. So $\mathcal P\mathcal D_s$ is triangular with
unit diagonal, and it and its inverse are bounded. From (13)
$$
  L^{-4}\sum_uT_s\mathcal D_{s+1}^u[v]=\mathcal D_s[\mathcal M_sv],\qquad
  (\mathcal M_sv)_{w',\alpha}=\sum_{\substack{w,\ \gamma\le\alpha\\w'+|\alpha-\gamma|\le w}}L^{-\nu|\gamma|}\,c_{\alpha,\gamma}\,M_s^{(w;w',\pi(\alpha-\gamma))}v_{w,\gamma},                          \tag{17}
$$
with the numbers $c_{\alpha,\gamma}=(\pi(\alpha-\gamma))!/(\alpha-\gamma)!$. The component
$v_{w,\gamma}$ enters with $L^{-w-\nu|\gamma|}(H_w+O(L^{-\frac45}))$ on the diagonal and with
$O(L^{-w-\nu|\gamma|-\frac45})$ elsewhere. Since $H_w\ge1$ and $w+\nu|\gamma|\le\bar w$, for each
$\delta>0$ and $L\ge L(\delta,D,|I|)$
$$
   \|\mathcal L_{t,s}\|=\big\|L^{-4(t-s)}\mathcal M_{t-1}^{-1}\cdots\mathcal M_s^{-1}\big\|\le L^{(\bar w-4+\delta)(t-s)}\qquad(s\le t\le N).                                       \tag{18}
$$

## 5. Products

Let $p$ be a number of labels and $\Delta$ a bound of their dimensions $\Delta_i$. For a set $I$
of labels put
$$
     w_I=4+\sum_{i\in I}(\Delta_i-4) .                                                                               \tag{19}
$$
It has the parity of $I$, and $w_I-4$ is additive. Take a scheme of an order $D$ with $w_I\le D$
for the even sets $I$ of at most $p$ labels and $w_I\le D-\frac12$ for the odd ones. The number
$D=\max(5,4+\lceil p\max(\Delta-4,0)\rceil)$ is always enough. For one field of dimension five, or
for two of dimension $\frac92$, it is the order $D=5$ of the packets. Put
$$
   \delta=\frac1{40p},\qquad\kappa_I=w_I-4+(2|I|-1)\delta .                                                            \tag{20}
$$
Now $L$ is chosen large depending on $D$ and $p$, then $h$, then $x$.

**Arrays.** For one label with vector $v\in V_{\Delta_i}$ put
$J_s(f)=a_0^4\,\mathcal D_s[\mathcal L_{s,0}(v)]\,(f)$, with $\bar w=\Delta_i$ and $v$ in the
component $(\Delta_i,0)$. For $|I|\ge2$ use (5)–(6) of the products note with $\bar w=w_I$ and the
maps of §4:
$$
 \begin{aligned}
  A_s&=\mathcal T_sQ_{s+1}+[\mathcal N_s(G_{s+1})]_I,& z_s&=(\mathcal P\mathcal D_s)^{-1}\mathcal PA_s,& Q_s&=A_s-\mathcal D_s[z_s],\\
  v_{s+1}&=L^{-4}\mathcal M_s^{-1}(v_s-z_s),& G_s(I)&=Q_s+\mathcal D_s[v_s],& Q_N&=0,\ v_0=0 .
 \end{aligned}                                                                                                          \tag{21}
$$
If $w_I<w_0$ then $\mathcal D_s$, $z_s$ and $v_s$ are absent. For $\Delta\le4$ the products note
uses the top dimension four for each set with a new label. That is another allowed choice, with
$L$ independent of $p$.

**Theorem 3.** *The arrays obey the exact marked recursion
$G_s(I)=\mathcal T_sG_{s+1}(I)+[\mathcal N_s(G_{s+1})]_I$. At level $N$ they are the local
stencils $J_N$ and $\mathcal D_N[v_N]$. With $C_p$ independent of $s$, $N$, the root and the
period*
$$
     |G_s(I)|+|Q_s(I)|+|z_s(I)|+|v_s(I)|\le C_pL^{\kappa_Is}\qquad(0\le s\le N).                                               \tag{22}
$$

*Proof.* The recursion is the computation of Theorem 1 of the products note, with (17). For one
label (22) is (18). Let $|I|\ge2$. By connected (2)–(3) a product of $m\ge2$ factors with sets
$I_1,\dots,I_m$ costs at most $C_pL^{(m-1)\delta s}\prod_jL^{\kappa_{I_j}s}$. Since $w_I-4$ is
additive the exponent is $w_I-4+(m-1)\delta+(2|I|-m)\delta=\kappa_I$. The product estimate for the
norms is Lemma 3 (a) of the step note, and it does not depend on the number of derivatives.

$Q_{s+1}$ has zero readings at each root. With the $L^4$ children (12) gives
$|\mathcal T_sQ_{s+1}|\le CL^{4-\max(w_I+1,w_0)+\frac1{20}}|Q_{s+1}|$. Now
$\max(w_I+1,w_0)\ge w_I+1$. So with the growth $L^{\kappa_I}$ per level
$$
    4-(w_I+1)+\tfrac1{20}+\kappa_I=-1+\tfrac1{20}+(2|I|-1)\delta\le-\tfrac9{10}.                                                        \tag{23}
$$
For $L$ large the sum over the levels converges and $|Q_s|+|z_s|\le C_pL^{\kappa_Is}$. By (21)
$v_s=-\sum_{t<s}\mathcal L_{s,t}z_t$, at the ancestors. By (18) this is at most
$\sum_{t<s}L^{(w_I-4+\delta)(s-t)}C_pL^{\kappa_It}$. Since $\kappa_I\ge w_I-4+3\delta$ the sum is
at most $C_p'L^{\kappa_Is}$. $\square$

**Scalars.** For one label subtract the whole extracted scalar. For $|I|\ge2$ of even parity and
$w_I\ge0$ subtract the value on the Taylor polynomial of $\prod f_i(y_i)$ of total order at most
$w_I$ at the central site of the root. For $w_I<0$ subtract nothing. The rest at level $s$, summed
over the roots, is at most
$$
         C_{p,B}\,L^{4s}\,L^{\kappa_Is}\,\rho_s^{\,w_I+1}\le C_{p,B}L^{-\frac9{10}s},\qquad\text{or}\quad C_{p,B}L^{(4+\kappa_I)s}\le C_{p,B}L^{-\frac9{10}s}\ \text{ if }w_I<0 ,                                    \tag{24}
$$
for profiles in $C^{D+1}$ with support in a box $B$, by the proof of Lemma 1 of the products note.
Here $w_I$ is an integer.

**The renormalized product** of at most $p$ labels is defined by the exponent (11) of the products
note with these arrays and scalars. The four exact statements there hold with these changes: a
subtraction for the set $I$ is a sum of fields of dimension $w$ with derivatives of total order at
most $w_I-w$ on the profiles, or a multiple of the identity with at most $w_I$ derivatives. All
are at one site. So for pairwise disjoint supports the product is that of the single fields.

**More labels.** The order $D$ and the side $L$ depend on $p$, and (21) is defined for sets of at
most $p$ labels. Positivity and the chessboard estimate need words with more labels, but only with
a special position of the supports. A **grouped word** has finitely many labels, divided into
groups of at most $p$ labels, such that the supports of the profiles of two different groups have
at least the distance $2\delta_0>0$. For a set $I$ inside one group use (21) and the subtraction
above. A set $I$ that meets $m(I)\ge2$ groups gets no terms $\mathcal D_s$ and no subtraction. Its
arrays are evaluated on the profiles only, and they are defined by
$$
      G_N(I)=0,\qquad G_s(I)=\mathcal T_sG_{s+1}(I)+[\mathcal N_s(G_{s+1})]_I .                                               \tag{25}
$$

**Lemma 5.** *(a) The evaluated arrays of a grouped word obey the exact marked recursion. They and
the subtractions do not depend on the choice of the groups. For at most $p$ labels they are those
of Theorem 3, also if there are several groups.*

*(b) There are $s_0$, $c_0>0$ and $C$, which depend on $p$, $\Delta$, $\delta_0$, on the number of
groups and on the $C^{D+1}$ norms of the profiles, and not on $s$, $N$, the root or the period,
such that for $m(I)\ge2$*
$$
     |G_s(I)|\le C\exp\big(-c_0(m(I)-1)L^{19s/20}\big)\quad(s\ge s_0),\qquad |G_s(I)|\le C\quad(s<s_0).                                  \tag{26}
$$

*Proof.* (a) If the supports of the profiles of $I$ have no common point, then every term
$\mathcal D_s[z]$ vanishes on them, for each vector $z$. By (16) it reads $\prod f_i$ and its
derivatives at coinciding positions, and there one factor vanishes in a neighbourhood. For the
same reason the Taylor polynomial in the subtraction is zero. So on such profiles (21) is (25).
Two choices of the groups differ only on sets of this kind. By induction in $|I|$ and downwards in
$s$ the evaluated arrays agree.

(b) As for (13) of the products note, an evaluated entry with $m$ groups is zero unless its cover
is at least $c_0(m-1)L^{19s/20}$, for $s\ge s_0$. In (25) pass from the output exponent four to
the exponent two. This gains $\exp(-2c_0(m-1)L^{19s/20})$. The linear term costs $CL$ times the
bound of $G_{s+1}(I)$. The products contain proper subsets of $I$ only, and by (22), and by
induction in $|I|$, they cost at most $CL^{Cs}$. So for large $s_0$ the first bound follows
downwards from level $N$. Below $s_0$ there are finitely many steps with bounded factors.
$\square$

The renormalized product of a grouped word is defined with these arrays. By (a) it is a function
of the labels and profiles only.

## 6. Limits

**Theorem 4.** *Let the scheme have order $D$ as in §5. Let the trajectory be fitted in this
scheme, and let the sequences be selected as in the products note.*

* *(a) At each selected period the grouped words, with the buffered auxiliary words, converge
  along one subsequence of cutoffs, for all vectors and all profiles in $C^{D+1}$. The limits are
  the same if the marks are born at a level $t(N)\to\infty$, $t(N)<N$.*
* *(b) At each selected period and for each axis the limiting reflected matrix on grouped words at
  a positive distance from the two planes, with buffered auxiliary words, is positive semidefinite
  in both parities.*
* *(c) Let $A$ be a grouped word with at most $g$ groups and an auxiliary factor $Y$, in one cell
  as in products (16). Then*
$$
     |\omega_d(A)|\le\kappa(s,p,g,\Delta,\ell,\delta_0)\,\|Y\|_{L^1}\prod_i\|f_i\|_{C^{D+1}}                                       \tag{27}
$$
  *for all selected periods $d\ge2\ell$. The limit of the period exists on one subsequence. The
  products of at most $p$ labels extend to smooth test functions of all positions jointly.*
* *(d) The four-space functional has the positivity (b) in the half space above each plane
  $x_\mu\in(\mathbb Z+\frac12)a_0$. It is invariant under $a_0\mathbb Z^4$ and under proper signed
  permutations about the points of $((\mathbb Z+\frac12)a_0)^4$, acting on $V_w$ through its
  indices. For a word $F$ of at most $p$ labels with compact support, also with coinciding points,
  $\omega_\infty(\Theta F)=\overline{\omega_\infty(F)}$.*

*Proof.* (a) The coefficient of the labels is a finite sum over partitions. The factors obey (22)
and (26). The scalars obey (24), and those of sets with $m(I)\ge2$ cost at most
$C\sum_sV_s\exp(-c_0L^{19s/20})$ with the volume $V_s$ of the level. So the density at a level $s$
is bounded as in Theorem 2 of the products note, with a constant that may depend on the period.
For the compactness take a countable set of profiles that is dense in the norm of $C^{D+1}$, with
supports in slightly larger sets, so that different groups keep a positive distance. A diagonal
choice gives convergence for these profiles. The bounds are multilinear in the vectors and
profiles, so it follows for all of them.

For a birth at $t$ let $\omega_s=L^{-(t-1-s)/20}$. The columns with the two starts satisfy the
same conditions (14). So $\mathcal P$ vanishes on their difference on a single position, and Lemma
4 gives the factor $CL^{-1+\frac1{20}}$ after multiplication with $L^w$. By (9) the readings of the
difference of the two left sides of (13) are at most $CL^{-w-1+\frac1{20}}$ times the difference of
the columns at $s+1$. The other changes in the equations for the matrices are changes of lower
columns times the matrices in (15), and bounded readings times changes of matrices that come earlier
in the triangular order. This bounds the changes of all matrices, also that of
$M^{(w;w,0)}_s$. The factor $H_w$ is the same for both starts. At $s=t-1$ use (15) for each start
separately. By induction in $w$ and downwards in $s$ all
differences are at most $C\omega_s$, as in (10) of [profile
derivatives](overlap_composite_jets_dec25.md). The differences of $\mathcal D_s$ and of
$(\mathcal P\mathcal D_s)^{-1}$ have the same bound, and the products (18) telescope as in (12) of
the products note. The recursions (21) and (25) for the differences have a forcing with one
differenced factor, and (23) leaves room for the ratio $L^{\frac1{20}}$ of the $\omega_s$. In (25)
the gain of (26) is kept. The scalars differ by at most
$C\sum_{j<t}L^{-\frac9{10}j}\omega_j+C\sum_{j\ge t}L^{-\frac9{10}j}\le C\omega_0$, and those of
sets with $m(I)\ge2$ by less.

(b) Take the averaged placements of hierarchy §4. With them $T_s$ and $\mathcal N_s$ commute with
the signed permutations that fix a root, and so do the readings (3) and, by the choice in Lemma 2,
the raw columns. The conditions (14) are covariant and their solution is unique. So the columns,
the matrices, the lifts, $z_s$ and $v_s$ are covariant, and also the Taylor subtraction, since it
depends on the total order only. The reflection acts on $V_w$ by the reflection of the forms
$B_i$, of the polynomials $\xi_j$ and of the spinors, with the factor $\mathrm i$ for each slot,
as in (17) of the products note. Let $F_1,F_2$ be grouped words at the distance $\delta_0$ from
the planes. Then $(\Theta F_1)F_2$ is a grouped word, with the groups of both. No set inside one
group meets both sides of a plane, so no term $\mathcal D_s$ and no subtraction does. With this,
§6 of the products note applies. It uses the finite cutoff at a fixed number of labels and (a). At
the birth level $t=t(N)$ the operator bound of the marks is at most $C(V_tL^{Ct})^C$, with powers
that depend on $D$ and on the word. This is at most $e^{CV_t}$, which is what that proof needs.

(c) Put such a word in every cell. The profiles have the distance $\delta_0$ from the faces, so
the filled torus is one grouped word with at most $gM^4$ groups. For a set in one group use (22).
By (20) $\kappa_I\le|I|(\max(\Delta-4,0)+2\delta)$. So with $\kappa_*=\max(\Delta-4,0)+4\delta$
and the radii $r_s=rL^{-\kappa_*\max(s,s_0)}$ the rooted sum over these sets is at most
$CrL^{-2\delta\max(s-s_0,0)}$, with $C$ depending on $p$ and $g$. For the sets with $m(I)\ge2$ the
bound (26) is not enough, because its constant depends on the number of groups. The proof of
Theorem 3 of the products note gives a bound that does not, with groups in the place of the cells:
a set that meets $m$ groups gains $\exp(-2c_0(m-1)L^{19s/20})$, which pays the change
$L^{2\kappa_*p(m-1)}$ of the radii. The remaining proof of Theorems 3 and 4 there is unchanged. It
uses (b) for the filled torus. The array bounds do not use positivity, so there is no circle.

(d) If $F_1,F_2$ are words above the plane, $(\Theta F_1)F_2$ is a grouped word in one large cell,
and (c) gives the limit of (b) and the invariance as in §6 of the products note. For the last
statement take a plane below the support of $F$. Then $F$ and $\Theta F$ are two groups. The form
on $\{1,F\}$ is positive, so it is Hermitian. This is the relation for even $F$. For odd $F$ both
sides are zero. For the other planes use the translations, as in the
corollary there. $\square$

**One sequence.** Assume that for each $D$ there is a scheme of order $D$ for which also the
packets used in the [scheme note](overlap_scheme_change_dec25.md) hold. By Theorem 1 there one
sequence of microscopic functionals $\omega_{n,\mathsf b}$ is admissible for all of them, with the
lower bound of the vacuum. The proof of Theorem 2 there applies with Theorem 4 here in place of
the products note. So on one subsequence, a diagonal choice over the pairs, the products of at
most $p$ fields of dimension at most $\Delta$ exist for **all** pairs $(p,\Delta)$, each pair in
its own scheme. The reference length $a_0$ depends on the pair, and with it the lattice
$a_0\mathbb Z^4$ and the planes in (d), the cells and the terminal coupling. The normalized field
to one vector $v\in V_w$ is defined for each pair. We do not compare the fields of two pairs,
except for the bilinears and currents treated in the scheme note.

## 7. What is assumed for $D>5$

An agent of the author's model family went through the packets and noted where the numbers $m=4$,
$R=6$, $J\ge6$ and the number of moments enter. It found no inequality that fails for larger
values and no circular choice. This is an audit and not a proof. We give its list, with the
additions of the two referees of §10, so that a reader of the November source can check it.

| Input | Where the packets use it | What has to be read |
|---|---|---|
| Response of the links | inherited §§1–4, linear §§2–4 | November §§10–15 with the number $k$ of derivatives equal to $R$. They are cited with $k=6$ and two moments |
| Derivatives in the unmarked step | components §1 (through six) and §3 (through eight), startup (2); [reset](overlap_occupied_reset_dec24.md) (1) and (3), [local](overlap_division_local_dec24.md) §2, [rotation](overlap_occupied_rotation_dec24.md) (3), [regions](overlap_occupied_regions_dec24.md) §2, [generated](overlap_occupied_generated_dec24.md) §2 | the same statements through $R$ and $R+2$ |
| Number of boxes $m$ | bands (1), where the table has one and four; the comparison of graph and index in bands §3; stationary §1; curvature §1; step Lemma 2; one mark §2 | the same proofs with $m$ boxes. The paths become longer by the factor $m$, and the constants depend on $m$ |
| Error of the curved column | curvature §1, inherited §2 | the cap $L^{-200}$ becomes $L^{-(200+3P+D)}$ with $P=D-2$ moments |
| Derivatives of the wave | wave §2, widths §2 | the power $18$ of the length becomes $(P+1)R$ |
| First integrations | startup §1, birth, sites | the number of raw slots and of factors $t_N^{-1}$ grows with $D$ and is paid by $e^{-cS^2}$ |
| Gauge row, (S3) | stationary §1, where the predictor is fixed; linear (4), one mark (2), running §1 | the bounds are proved in the gauge-row note for the rows (5) and (17) there. November (8.18)–(8.19) has to be compared with them |
| Order of choices | components, first lines | $D$ and $p$; then $\nu,m,J,R$ and the moments; then $L$; then $h$ and the caps; then $x$ |

The first six rows belong to (S2). The seventh is a comparison that is left. The packets
themselves say of the startup lemma that its derivative orders may be increased before $L$ is
taken large.

## 8. What this gives and what it does not

* **D03.2.2.** Under (S1)–(S3) this is a part of the theorem that the [scope
  review](overlap_composite_scope_dec25.md) asks for in its §2, for each fixed $\Delta$ and $p$: a
  basis of all gauge-invariant local polynomials of dimension at most $\Delta$, triangular mixing
  into lower dimension and the same parity, a normalization by readings at one length,
  subtractions of dimension at most $w_I$ with $w_I=\sum\Delta_i-4(|I|-1)$, and explicit
  seminorms. It is the part for products of these fields with buffered auxiliary words, in a
  scheme that depends on $(p,\Delta)$.
* **D04.2, D07.2, D10.2.** Theorem 4 has the corresponding limits, positivity and symmetry, under
  the same condition.

These gates stay partial. It does not give the following.

* The condition (S2) for $D>5$, and the comparison of the gauge row. So nothing is proved here
  without a condition beyond the packets for fields of dimension above five, or for coincidences
  that contain a set $I$ with $w_I$ above five. For fields of dimension at most five the latter are
  the ones with $b>1$ on the whole coinciding set, which [the collision
  note](overlap_composite_collisions_dec25.md) excludes in its (1).
* Products with elementary fields, measured links or gauge averages. For fields of dimension at
  most four they are in the products note.
* One renormalization scheme for all $(p,\Delta)$. The gate D03.2.2 speaks of one fixed scheme.
  Here it changes with $(p,\Delta)$. In Theorem 4 the trajectory is fitted in the scheme of order $D$
  and not in the one of [common §1](overlap_antiperiodic_common_dec25.md). Under the assumption of
  "One sequence" in §6 the bare trajectory can be common to all pairs. The scheme, $a_0$ and the
  terminal coupling still change. A comparison
  of the lower fields in two schemes is proved in the scheme note for bilinears and currents at
  separated points only.
* A field equation. $V_w$ contains the polynomials that vanish by the equations of motion, and we
  do not say what their renormalized fields are.
* That the renormalized field of a total derivative in $V_w$ is the derivative of the renormalized
  lower field. The two may differ by a finite renormalization.
* A bound uniform in $\Delta$ or $p$. The constants grow with $D$, and so do $L$ and the threshold
  for $x$.

## 9. Finite check

    python3 -I -B -W error check_overlap_fields_all_dimensions_dec25.py

The [checker](check_overlap_fields_all_dimensions_dec25.py) tests finite statements only.

* The dimensions $6,24,85,196,460$ of $V_3,\dots,V_5$ from the characters of SU(2). It also prints
  $960$ and $2065$ for $V_{11/2}$ and $V_6$, which are not compared with another source. The
  bijection (1) for $r\le3$.
* Lemma 2 with SU(2) matrices, for eight stencils of dimension four to seven and random potentials
  (1) of degree up to three that do not commute, without the projection $\Pi$ and with the
  differences in one order: the zeros below the own weight and the value at the own weight. The
  factor $t$ for one more curvature is an identity of the algebra in this test. For random links of
  any size the same stencils are gauge invariant and transform by a sign and a permutation of the
  indices under signed permutations, also improper ones, and the clover has no trace. The slots are
  carried along without the action on spinors and without conjugation. Without the transports in the
  differences the stencils are not invariant. If the transports make a detour in a fixed direction,
  covariance fails in most of the cases.
* The count in the proof of Theorem 1 for $4\le D\le15$. It fails with one difference less, and it
  fails without the use of color invariance for zero slots or one slot.
* Lemma 3 for the $m$-fold box in one dimension, on the scalar box without the band matrices,
  $m=3,4,6$ and $L=9,27,81$: (7) holds for $j<m$ and fails for $j=m$.
* The exponents in (12), (15), (22), (23) and (24) in rational arithmetic, for $D\le13$ and for
  all sets of at most six labels of dimensions three to seven.
* Theorem 2 in a one-dimensional model with one slot, for $L=3,5,9$ and dimension up to three above
  the lowest. The flat step keeps polynomials and needs no counterterm. So one map of the size that
  (9) allows, made from a fixed seed, is added to it. The columns stay bounded and the counterterms
  are at most a constant times $L^{-w-\frac9{10}}$ with one constant for the three sides.
* The identity (17) in the same model with one label, $L=3$ and dimension up to two above the
  lowest: a bare field with the lifted coefficients flows to the normalized column. The bound (18)
  is not tested. The numbers $c_{\alpha,\gamma}$ are one for one label. They are checked for two
  and three labels, on one axis, as the coefficients of the chain rule on the diagonal.
* Lemma 5 (a) in a random model with one constant reading, three steps, $L=3$ and up to four
  labels, without scalar subtractions and without derivatives of the profiles. It is adapted from
  a program of the second referee. The evaluated arrays obey the exact recursion, and three
  choices of the groups agree. Three labels in one group with supports that meet in pairs and have
  no common point give (25), with vectors $v_s$ that are not zero. If two labels with overlapping
  supports are put in different groups the arrays change.

It does not test the condition (S2), the reduction in the proof of Theorem 1, the estimate in Lemma
5 (b), Theorem 4, or an estimate of the packets. The average over the group in Lemma 2 and the good
indicator are not in the model. (S3) has its own check in the gauge-row note.

## 10. Review

This is an AI review inside one model family, and not external refereeing. Two separate agents of
the author's family read the note against the cited packets and wrote their own programs.

*First referee.* It read the first version and found the count, the exponents and the triangular
solution right. The main defect was in Theorem 4. The estimate in the volume needs a torus filled
with more than $p$ labels, and the first version did not define such products. The groups in §5,
Lemma 5 and (25)–(26) were written to repair this. It also found that §8 claimed the whole theorem
of the scope review, that the conditions in §2 and the table in §7 were not complete, and that the
constant in (15) and one reason in §3 were wrong as stated. It changed the checker of that version
in 72 places. 50 changes were caught, and it counted ten of the others as blind spots.

*Second referee.* It read the rewritten version, derived Lemma 5 and Theorem 4, and found no wrong
estimate and no circle. It named thirteen points. The more important ones were the list of packets
in (S2), the condition on $D$, which excluded cases that the packets already cover, the change of
$M^{(w;w,0)}$ and the dense set of profiles in Theorem 4 (a), the order of the choices for the
covariance in Theorem 4 (b), and further places for the table in §7. All are repaired. In a second
reading it confirmed the repairs. It asked for the words on the earlier matrices in Theorem 4 (a)
and for a more exact description of three tests in §9, and gave the sharper number after (19). The
model for Lemma 5 is taken from its program.

*Changes of the checker.* Of the author's 47 changes of an earlier version 42 were caught. Of 15
changes in the parts written after the second report 12 were caught. One of the others gives the
number that now stands after (19), one drops the $\frac12$ for odd sets, and one is a lift that
reads neighboring positions, which the model allows. In its second reading the referee ran 21
changes and 17 were caught. Two of the four others are equivalent to the original, and two concern
the condition on $D$.

The packets were read for their statements and for the places where their constants enter. Their
proofs were not derived again. The November source has not been read for this note.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
