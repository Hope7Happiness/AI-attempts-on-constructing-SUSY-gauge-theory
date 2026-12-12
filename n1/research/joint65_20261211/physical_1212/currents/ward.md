# The local Ward identity through overlapping diagonals

Li Botao (李博滔), human operator. ChatGPT GPT-6 /root/currents,
internal AI author. Same links, tasks, date and input as the
[extension proof](extension.md). All formulas are in the **four-space free
limit**. For the connection to each complete lattice integral, including
its actual breaking, see [the marked estimates](lattice.md).

## 1. Variation and the equation contacts

To display the two results together let $\sigma$ in a scalar coefficient
mean $1$ for Wilson and $-2$ for overlap. Thus
$\langle\lambda(x)\lambda(y)^T\rangle=\sigma\gamma\cdot\partial_x G(x-y)C$
per color, without any field rescaling. Spacetime indices on a gamma
matrix range over the four original directions. With a commuting spinor
test $\xi$, the local rule on one vertex is the odd derivation
\[
 Q_\xi\lambda^a=-\sigma\gamma(F^a)\xi,\qquad
 Q_\xi F^a_{rs}
  =\partial_r(\lambda^{aT}C\gamma_s\xi)
    -\partial_s(\lambda^{aT}C\gamma_r\xi).                     \tag{1}
\]
Apply each jet derivative to the **whole** right side. The sign of a hit
is $(-1)$ to the number of preceding odd slots. In a Wick vertex take
the resulting Wick vertex, with no internal pairing. The normalization
is measured by the separated singlet $\sum_a\lambda^a(y)F^a_{rs}(z)$.
The [Wilson uniqueness proof §5](../../seventy_1212/wilson/ward.md)
and [overlap proof §4](../../graded_1212/ward/README.md) resolve all
planes and all spin matrices in this class. They apply here since the
extension agrees with their elementary distributional contact and
separated values. For instance at $z-y$ temporal the six diagonal
curvature pairings have absolute value $1/(\pi^2|z-y|^4)$. Thus there
is no spectator chosen to fit the remaining Wick words.

Write the equation slots as $\gamma\cdot\partial\lambda$ and
$-\partial_\alpha F_{\alpha\nu}$. Their only elementary nonzero
contractions are, besides the diagonal color matrix,
\[
 \begin{aligned}
 \langle(\gamma\cdot\partial\lambda)(x)\lambda(y)^T\rangle
 &=\sigma\Delta G(x-y)C=\sigma C^{-1}\delta(x-y),\\
 \langle-\partial_\alpha F_{\alpha\nu}(x)F_{rs}(y)\rangle
 &=(\delta_{\nu s}\partial_{y_r}-\delta_{\nu r}\partial_{y_s})
       \delta(x-y).                                           \tag{2}
 \end{aligned}
\]
Indeed $\gamma_\alpha\gamma_\beta\partial_\alpha\partial_\beta=\Delta$
and $C^{-1}=-C$. The longitudinal term in the curl vanishes by the
commuting $y$ derivatives. With jets differentiate (2) at the other end.
For a single independent equation mark $x$ beside arbitrary vertices
these contacts multiply the remaining graph on its own $y$ variables,
using $x-y$ as an independent variable. There is no change of this rule
when the other vertices collide. The extra factor $1/2$ in the linear
overlap equation $D\lambda$ makes its actual contact $-C^{-1}$ as in
[the original Berezin calculation (7)](../../../overlap_adjoint_20261205/ward20_current_and_defect.md).
Wilson gives $+C^{-1}$.

For an equation **inside** a Wick vertex the following is the precise
composite Schwinger–Dyson rule. Sum over every allowed hit as in (2)
with no self hit. Instead of multiplying a delta by an undefined
restricted graph, use for delta on that edge
\[
 -\Delta G_t(z)=
 \frac{4t(1-t)\mu^{2t}}{4\pi^2}|z|^{2t-4}.
\]
Use the displayed derivatives of that kernel, including all jet
derivatives. Multiply by the other regulated edges and take the common
averaged constant term. This follows by differentiating the two
regulated contractions for large real parameters then continuing. It
determines every cycle contact by Taylor moments in extension §1,
including any higher collision term. It is supported on the equation
edge diagonal, because on every patch away from this diagonal its own
variable is independent and its value at zero is zero. Thus reduction
by a field equation keeps precisely these terms. No on-shell replacement
has been made inside a time-ordered insertion.

## 2. Arbitrary products and derivative contacts

Use $S_\mu=\sum_a:\gamma(F^a)\gamma_\mu\lambda^a:$ and the stress density
\[
 T_{\mu\nu}=\sum_a:\left(
  F^a_{\mu\rho}F^a_{\nu\rho}
 -\tfrac14\delta_{\mu\nu}F^a_{\alpha\beta}F^a_{\alpha\beta}
 +\frac1{2\sigma}\lambda^{aT} C\gamma_\mu\partial_\nu\lambda^a
 \right):.                                                     \tag{3}
\]
The last coefficient is $1/2$ on Wilson and $-1/4$ on overlap.
The ordinary local transformation for the divergence of (3), tested
with $f^\nu$, is
\[
 \begin{aligned}
 \lambda&\longmapsto -f^\nu\partial_\nu\lambda
                            -\tfrac12(\partial_\nu f^\nu)\lambda,\\
 F_{rs}&\longmapsto -\partial_r(f^\nu F_{\nu s})
                            +\partial_s(f^\nu F_{\nu r}).
 \end{aligned}                                                \tag{4}
\]
For a constant $f$ these are minus the translation derivatives. The
minus sign corresponds to putting the divergence on the insertion side.

For any ordered list $O$ of Wick vertices, including currents and
stress tensors, the identity for the supercurrent is
\[
 -\int d^4x\,(\partial_\mu\xi)^TC
          \langle S_\mu(x) O\rangle_R
       =\langle Q_\xi O\rangle_R+
            \text{derivative contacts of (5) below}.
\]
For $\partial_\mu T_{\mu\nu}$ use the same formula with the even
variation (4). The following finite calculation specifies all contacts,
also for joint tests of the vertex positions.

1. Select the two external slots hit by the two legs of the current,
   keeping the matching of the rest. Call their vertex positions $y_i,y_j$,
   possibly at the same vertex. Include both assignments of the two
   current legs and all spin, color and derivative terms, with zero
   contractions omitted. For a fermion contraction move its right end
   to its left end over the intervening odd slots. Form the distribution
   in $x$ and the external variables by taking the divergence **after**
   extension of this sum. For distinct vertices subtract the two
   single variations in which the varied slot pairs to the other
   selected slot. Put the parameter at that hit with all its Leibniz
   derivatives by (1) or (4). For the same vertex subtract nothing,
   since self contraction is absent. In the following formula call the
   resulting distribution $D_{ij}$, with the parameter component left
   open. It is computed from scalar derivatives and the radial Taylor
   integrals of extension §1, without solving a Ward identity for any
   unknown coefficient.
2. For each component $h$ of the parameter take the following sum,
   where $u$ denotes the test on all external variables:
   \[
     \sum_{1\le|\alpha|\le M}
        \left\langle D_{ij},
        \frac{(x-y_i)^\alpha}{\alpha!}\,
        \chi(x-y_i)\,(\partial^\alpha h)(y_i)u\right\rangle .
                                                               \tag{5}
   \]
   Use a smooth compact cutoff $\chi=1$ near zero. If the list including
   the mark has $m$ vertices and total engineering dimension $P$, take
   $M=(2m+2)(\lceil P\rceil+10)$, which exceeds the orders from
   extension §1, the divergence and every indicated derivative on
   the parameter. Sum over the selected pairs and matchings. For a
   nonfactorized test Taylor-expand only the $x$ argument, with the
   external variables held fixed.

Here is the proof that the omitted zeroth term is zero and (5) is local.
Away from the two hits, each current edge is smooth and the ordinary
equations and Bianchi identity give zero divergence. Near just one hit,
the current edge to that hit is an independent distribution in $x-y_i$,
and the other is smooth there. This factorization holds even if other
external vertices collide. The remaining edges depend only on the external
variables and have independent parameters. For the supercurrent use
\[
 \partial_\mu S_\mu
 =\sum_a:\!\left[-\gamma_\nu\partial_\mu F_{\mu\nu}^a\lambda^a
              +\gamma(F^a)\gamma\cdot\partial\lambda^a\right]\!:
\]
with the products interpreted by the same extension. The second equation
contact gives
$\sigma\xi^TC\gamma(F)C^{-1}=-\sigma(\gamma(F)\xi)^T$ on a spinor hit.
The first gives the curl of the full coefficient in (1), because
$C\gamma_\nu$ is symmetric. The crossed odd rows give exactly the signs
of that hit. For (3) the Bianchi identity gives
$\partial_\mu(F_{\mu\rho}F_{\nu\rho}-\delta_{\mu\nu}F^2/4)
=(\partial_\mu F_{\mu\rho})F_{\nu\rho}$.
For the fermion the two terms before the factor $1/(2\sigma)$ are
\[
 -(\gamma\cdot\partial\lambda)^TC\partial_\nu\lambda
   +\lambda^TC\partial_\nu(\gamma\cdot\partial\lambda).
\]
Against an external gluino they give $-\sigma f^\nu\partial_\nu\lambda$
and $-\sigma\partial_\nu(f^\nu\lambda)$ by (2). This proves (4).
Differentiating the selected slot uses the same argument for every jet.
Consequently $D_{ij}$ is supported on $x=y_i=y_j$, or $x=y_i$ for
one composite. Extra subdiagonals are allowed there.

For the zeroth term integrate against a parameter constant on growing
balls. The integrated divergence tends to zero. On a large shell of
radius $b$ the two current legs together decay at least as $b^{-7}$,
also after the finite external derivatives needed to test the rest.
The differentiated cutoff costs $C/b$ and the shell $C b^4$.
The sum of the two subtracted variations vanishes for constant parameters
even on their collision. For (4) use translation invariance of each edge.
For (1) the only pair to check is a gluino and a curvature. The two
variations of $\lambda(x)F_{rs}(y)$, with one and the same parameter
$t$ on the edge, give
\[
 \begin{aligned}
 &-\sigma\sum_k(\gamma^{ks}\partial_{x_k}\partial_{y_r}
                -\gamma^{kr}\partial_{x_k}\partial_{y_s})G_t\,\xi\\
 &+\sigma\sum_k(\gamma_k\gamma_s\partial_{x_k}\partial_{y_r}
                -\gamma_k\gamma_r\partial_{x_k}\partial_{y_s})G_t\,\xi\\
 &=\sigma(\partial_{x_s}\partial_{y_r}
                 -\partial_{x_r}\partial_{y_s})G_t\,\xi=0 .
 \end{aligned}
\]
The plus sign in the second line uses the odd Leibniz sign and $C^2=-1$.
Pairing through any intervening rows gives the same relative sign.
The identity survives all jet derivatives, multiplication by all other
regulated edges and joint constant extraction. At one vertex both
subtracted terms were absent. Thus each zeroth transverse coefficient
vanishes as a distribution on the remaining variables. Taylor's formula,
the finite order and the support just proved give (5). In particular
(5) does not hide a possible zeroth-order anomaly in an uncomputed
extension.

For separated elementary spectators the extra contacts vanish. For
composites, even when other vertices meet, (5) only tests derivatives
of the parameter at the hit. A locally constant transformation on a
separated cluster is exactly (1) or (4) on that cluster with all signs.
The same statement for a smooth parameter requires (5). This distinction
is visible in the [current pair example](pair.md).

## 3. Algebra, stress and consistency

Put $v_\rho=\xi^TC\gamma_\rho\eta$ and $X=(\xi\eta^T+\eta\xi^T)C$
as in the [Wilson action proof §3](../../seventy_1212/action/README.md).
Earlier Euclidean insertions stand on the left. Thus outward flux
(later minus earlier) gives the negative graded commutator with the
positive temporal integral. Equation (1) denotes the outward Ward
variation throughout. The following contact is displayed with the
**operator** orientation, including the minus sign on its left.
With locally constant parameters its single Wick vertex is
\[
 \begin{aligned}
 &-\tfrac12\left(Q_\xi(\eta^T C S_\mu)+Q_\eta(\xi^T C S_\mu)\right)\\
 &=2\sigma v_\nu T_{\mu\nu}
    +\tfrac12\sum_a:
      (\gamma\cdot\partial\lambda^a)^T C
           [X-\gamma(v)]\gamma_\mu\lambda^a: .                 \tag{6}
 \end{aligned}
\]
There is no on-shell reduction in (6). In fact (1) gives the Ward term
$-\sigma\eta^TC\gamma(F)\gamma_\mu\gamma(F)\xi$,
so the operator term has the positive sign. The identity
$\gamma(F)\gamma_\mu\gamma(F)=
2\sum_\nu\gamma_\nu(F_{\mu\rho}F_{\nu\rho}
-\delta_{\mu\nu}F_{\alpha\beta}^2/4)$ follows by rotating to two
orthogonal planes and polarizing as in the cited proof. The spinor
part before reordering is
\[
 \begin{aligned}
 &-\tfrac12\sum_{\rho,s}
 :(\partial_\rho\lambda)^TC\gamma_s X\gamma^{\rho s}\gamma_\mu\lambda:\\
 &=-\tfrac12\sum_\rho
 :(\partial_\rho\lambda)^TC\,[2v_\rho+\gamma_\rho(X-\gamma(v))]
 \gamma_\mu\lambda: .
 \end{aligned}
\]
Indeed $\gamma^{\rho s}=\delta_{\rho s}-\gamma_s\gamma_\rho$ and
$\sum_s\gamma_s X\gamma_s=-\gamma(v)$ from the vector and bivector
decomposition of $X$. Moving $\gamma_\rho$ through $C$ gives the last
term of (6). The first gives $v_\rho:\lambda^TC\gamma_\mu
\partial_\rho\lambda:$ by odd exchange. For variable parameters apply
(1) to the two factors before polarizing, with the extra terms
$\lambda^TC\gamma_s\partial_\rho\xi$ in the differentiated curl, and
include (5). This specifies the unsymmetrized contact as well. Same
chirality gives $v=0$, still leaving the equation contacts of §1.

In the free waves the equation term does vanish. There the temporal
integral of (3) is fixed by the same reconstructed translation
generators, since the action proofs give (6) integrated as
$-2(v_0H+i\sum_jv_jP_j)$ on
[Wilson](../../seventy_1212/action/README.md) and with the literal
[overlap signs and coordinates](../../graded_1212/algebra/README.md)
on overlap. Division of the corresponding Euclidean expressions by
$2\sigma$ gives the translation with the **same** sign on both.
The unit reflected mixed coefficients are still two and four respectively.
Normal ordering gives zero vacuum value of (3), and its associated
translation annihilates the reconstructed vacuum. A nonzero multiple
of the identity added to (3) would violate (6) and that normalization.
An improvement $\partial_\rho K_{[\rho\mu]}$ contributes zero divergence
by antisymmetry if its derivative is taken on the extended product.
An accompanying change of contact scheme has to be propagated to all
its markings. We choose no improvement. There is no surface term in
the tested vacuum sector with compact parameters or the universal
charge profiles of those proofs. This says nothing about domain walls.

For rigid transformations on jets the anticommutator acts on the potential
by $2\sigma v_\rho F_{\rho i}$, which is a translation plus the gradient
$-2\sigma\partial_i(v_\rho A_\rho)$. Taking the curl gives a pure
translation. On the gluino one obtains
\[
 -\sigma\sum_{\rho,s}\gamma^{\rho s}X\gamma_s\partial_\rho\lambda
 =2\sigma v_\rho\partial_\rho\lambda
   +\sigma [X-\gamma(v)]\gamma\cdot\partial\lambda .
\]
These formulas follow by applying (1) twice and the same gamma contraction.
They extend by the graded Leibniz rule. Each equation replacement uses §1.
Global color rotations commute with the variations and all pairings,
and local abelian gradients drop out in the curvature description.
Ordinary translations commute with rigid variations. For local tests the
commutator with translations differentiates the parameter as well.

For precision about overlapping contacts, the consistency test in this
scheme is on **the full list of coefficients**. To mark a list by a
divergence prepend the current with its test and take its distributional
derivative. Applying (1), (4) and (5) computes exactly that same operation
for every list including already marked vertices. Two changes of ordering
of the divergence marks therefore agree with their graded sign, by
permutation of the extended list and commuting coordinate derivatives.
Equivalently, for two odd marks the sum of the two contact reductions
with opposite order is zero. This includes their variations on each
other, their derivative contacts and their contacts on the other
vertices. The same argument with the ordinary commutator holds for
one or two translation marks. For more marks first form the entire
marked product. When reducing a contact with a graph containing a
further mark, retain that mark **inside** the constant term and the
test derivatives in (5). Iterating this identity, or taking any order
of coordinate derivatives on the common extended product, gives the
same answer. It would be incorrect to multiply separately extended
contact distributions. Thus there is no residual rigid SUSY breaking
on this singlet hierarchy. A possible anomaly problem for additional
background sources, especially a nontrivial center background, or the
interacting measure has not been settled here.
