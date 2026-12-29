# From the first master coefficient to individual physical contacts

Throughout use the massless regulator of [Centered](centered.md).
This section concerns the complete **finite** contact law. It starts
with [Ward (1),(11),(13),(15)–(19)](../overlap_adjoint_20261205/ward20_current_and_defect.md),
[Amputation (2),(3),(5),(7)–(18)](../overlap_adjoint_20261205/full_amputated_susy_contacts_dec07.md)
and the [all-axis spin transfer §5](../overlap_adjoint_20261205/overlap_spin_currents_dec25.md).
In particular the gauge coupling is $g=2/\sqrt\beta$, the exponent
is positive in the fermions, the spinors are antiperiodic on all
four axes, and transported endpoints include the transition signs.
Supersymmetry ghosts below are commuting four-component test
spinors. Values on the fundamental box are freely specified.

## 1. First coefficient before the gauge integral

Let $X_{e,a}U_e=T_aU_e$, $T_a=-\mathrm i\sigma_a/2$. With
$e=(x,\mu)$ set

$$
 v_{e,a}(\lambda)=\frac g2
 \left[\lambda_x^{aT}C\gamma_\mu\xi_x+
    (\operatorname{Ad}U_e)^{ab}\lambda_{x+\mu}^{bT}C\gamma_\mu\xi_{x+\mu}\right],
 \qquad
 u_x^a=\frac2g\gamma(F_x^a)\xi_x .
$$

Both spinors in the second summand have the same transition, so
their product has none. The shift $u$ has the required odd-field
boundary condition. In the bare coordinates the operator is
$Q=v_{e,a} X_{e,a}+u_i\partial_{\lambda_i}^L$. The sum
$\sum X_{e,a}v_{e,a}$ is zero by the repeated adjoint index in
(13) of Ward, and $\partial_{\lambda_i}u_i=0$. Thus the linear
term of [Master (4)](master.md) on densities at zero antifields
is precisely $Q$ in those coordinates. Its insertion on the
centered coefficient of an observable is

$$
 Q^\diamond=T^{-1}QT=v_{e,a}(\ell) X_{e,a}+u_i a_i .
 \tag{1}
$$

Distinguish the observable operation (1) from the density operation
$\mathcal L_Q$. Let $w$ denote the entire scalar gauge weight, $A$
the exponent in [Centered §2](centered.md) and set

$$
 \mathcal D_\xi=-g e^{-A} Q(w e^A)
  =-g\left[(X_{e,a}w)v_{e,a}
       +\tfrac{w}{2}v_{e,a}\lambda^T C(X_{e,a}D)\lambda
       +w u^T C D\lambda\right].
 \tag{2}
$$

For a bare multiplier $P$ write $\widehat P=P(\ell)$, respecting
the displayed order. Conjugating the divergence on the density
by $\mathcal T_D=e^A T$ gives

$$
\begin{split}
 \mathcal L_Q(wE)
  &=v_{e,a}(\ell)\nabla_{e,a}(wE)+u^T C L(wE)\\
  &=w Q^\diamond E-g^{-1}\widehat{\mathcal D_\xi}E .
\end{split}\tag{3}
$$

The $v$ multiplies the differentiated coefficient from the left.
In the first line the order follows either from the conjugation
or from differentiating $v$ in the opposite order and summing its
zero divergence. The $u^T C L$ term includes both $u^T a$ and
$u^T C D\ell$. By Ward (15)–(18), (2) is exactly the weighted
$\sum_x \xi_x^T C(\sum_\mu\partial_\mu^c S_\mu+B)(x)$, including
the collar derivative, mismatch with the central kinetic term,
and full cubic derivative of the sign function. This identity
extends over weight zeros by the undivided product rule (2).
For example the force term contains the derivative of one
plaquette factor times **all** other factors. No log of a
vanishing factor is evaluated.

Apply $\omega_D$ coefficientwise and integrate with the original
single Haar measure. The left side of (3) vanishes by the exact
divergence or [Marks (2)](marks.md) and $\omega_D L_i=0$.
Thus the first master coefficient gives exactly the weighted
Ward insertion ordered before $TE$. Discrete summation by parts
for the current uses the same spin transitions. Taking $E=T^{-1}O$
gives Amputation (5) for the original bare $O$.

## 2. Each marked slot

Write $R_{x\mu a}=X_{(x,\mu),a}+
(\operatorname{Ad}U_{x-\mu,\mu}^{-1})^{ac}X_{(x-\mu,\mu),c}$.
For an ordered bare word $O=h\prod_{j=1}^d(F_j\lambda)$ denote
by $O^{[j]}$ the word without slot $j$ and without $h$, and
by $O_{j,R}$ the product without $h$ in which only $F_j$ is
replaced by $R F_j$. With $O_0=\prod_j(F_j\lambda)$, (1) gives

$$
\begin{split}
 gQO=\sum_x \xi_x^T C\bigg[
 &\frac{g^2}{2}\sum_{\mu,a}\gamma_\mu\lambda_x^a
  \left((R_{x\mu a}h)O_0+
            h\sum_j O_{j,R_{x\mu a}}\right)\\
 &-2h\sum_{a,j}(-1)^{j-1}\gamma(F_x^a) C^{-1}
                       (F_j)_{x,a}^T O^{[j]}\bigg].
\end{split}\tag{4}
$$

Here $\gamma(F_x^a)$ uses the clover and $F_j$ denotes a test
row. In the first line use $(C\gamma_\mu)^T=C\gamma_\mu$.
The odd sign for reaching a row is canceled by transporting
the odd link coefficient back to the left. Every positive
occurrence of the link contributes $T_a U_e$, every inverse
occurrence contributes $-U_e^{-1}T_a$. This applies to all four
leaves and all six planes, as well as the endpoints, paths and
frames in a row. In the second line use
$\gamma(F)^T=-C\gamma(F)C^{-1}$. The left deletion retains the
displayed sign. This proves the individual terms of Amputation
(2),(3) even for coincident rows. In the centered formula replace
each bare letter of the result by $\ell$ acting on $1$, or on
the *whole* remaining test if that test is also present.

For literal centered multiplication there is an extra rule. Write
$v_{e,a}=v_{e,a;j}\lambda_j$, $D_j^0=(C^{-1}a)_j$. For homogeneous
$E$, the exact cross term of (1) is

$$
\begin{split}
 Q^\diamond(EF)-(Q^\diamond E)F-(-1)^{|E|}E Q^\diamond F
 =-v_{e,a;j}\big[ &(D_j^0 E)X_{e,a}F\\
 &+(-1)^{|E|}(X_{e,a}E)D_j^0 F\big].
\end{split}\tag{5}
$$

This follows by applying $D_j^0$ to both terms of $X_{e,a}(EF)$.
All higher products follow by the Leibniz rules for these two
derivatives, with at most two distinct factors hit in one action.
Alternatively $Q^\diamond$ is a derivation for
$E\star F=T^{-1}((TE)(TF))$. Conflating the two products would
give a wrong individual contact already for a gauge factor beside
a single centered letter.

For a retained physical block let $\chi_b=b^{-1/2} Q_b\lambda+\zeta$
with the exact signed coisometry and independent noise of left-source
contact $c_b C^{-1}$, $c_b=(1-b^{-1})/2$. This $\zeta$ is distinct
from the auxiliary variable used to define $T$. Hold $\zeta$ fixed.
Before integrating it the marked block insertion is

$$
 Q\chi_b=\frac{2}{g\sqrt b}Q_b\gamma(F)\xi
    +\frac{1}{\sqrt b} v_{e,a}(\lambda)(X_{e,a}Q_b)\lambda .
 \tag{6}
$$

The two letters in the second term are both bare. At $b=1$ only
the original field remains. For a product use (4) on the original
letters with every independent noise letter in its position.
The noise integral is linear and even, and its fixed coefficients
are untouched by the variation. Equivalently pull the entire word
through $T^{-1}$ and apply (1). This proves Amputation (7) and
keeps all mixed histories including derivatives of the lifted
rows. Applying (4) to the current itself gives the two terms
$(Q\gamma(F))\gamma_\nu\lambda$ and
$(2/g)\gamma(F)\gamma_\nu\gamma(F)\xi$ in their actual order,
so the $+4$ stress coefficient of
[Two-current (3)](../overlap_adjoint_20261205/double_current_legendre_contacts_dec08.md)
is unchanged in $gQ S_\nu$.

## 3. What can be recovered from a varied link?

There is a local test that distinguishes the bare spectator
measurements of [Measurements §2](measurements.md) even when
the literal centered products are degenerate. For a gauge
matrix $h$ let $M_h$ act by coefficient multiplication. Entrywise,

$$
 [Q^\diamond,M_h]=M_{X_{e,a}h}v_{e,a}(\ell).
$$

The identical commutator holds with $\mathcal L_Q$ since its
extra multiplication commutes with $M_h$. In particular

$$
 -2\operatorname{tr}\big(T_a[Q^\diamond,M_{U_e}]M_{U_e^{-1}}\big)
    =v_{e,a}(\ell). \tag{7}
$$

Here the second multiplier follows the commutator. Varying the
whole product $U_eU_e^{-1}$ would give zero. On a box with distinct
endpoints take $\xi$ supported just at the starting site and take
$\xi_x=(C\gamma_\mu)^{-1}e_\alpha$, with $e_\alpha$ a unit spin
column. Then (7) times $2/g$ is exactly the bare multiplier
$\ell_{x,a,\alpha}$. The extraction works on every coefficient
including previous marks. Composition of these *operators* in
the desired order thus recovers every $M_I$ after multiplication
by $-C$ on the labels and evaluation by $\omega_D$. This is not
iteration of $Q$ on an undifferentiated link word.

The test uses open covariant indices. It is equivariant before
contracting them, so simultaneous invariant contractions of the
recovered words are available when the corresponding open
marks and contractions are retained. It does not assert that a
single gauge-invariant number determines individual colored
matrix elements. The exact spin change has norm one and the
coupling cost per extracted bare letter is $2/g$ in (7), or
$2/g^2$ with $gQ^\diamond$ used throughout. Removing the
contractions from the resulting list has the separate cost
[Measurements (3)](measurements.md). For a vanishing coupling
or a growing list these costs cannot be treated as fixed
constants.

## 4. An operator bound before normalization

Use the Euclidean spin and color norm for $\xi$ (sum over sites)
and the exterior Hilbert norm of [Centered](centered.md) for
the source. Write $\|\partial_X E\|^2=\sum_{e,a}\|X_{e,a}E\|^2$.
Then

$$
 \|g Q^\diamond E\|
 \le \|\xi\|_2\left[
       \sqrt{24}\,g^2\|\partial_X E\|+24\sqrt3\,\|E\|\right].
 \tag{8}
$$

Indeed $\sum_{e,a}\|v_{e,a;\cdot}\|_2^2\le12g^2\|\xi\|_2^2$
by unitarity at the endpoints, $(a+b)^2\le2(a^2+b^2)$,
four axes and three colors. The CAR give
$\|\ell(r)\|\le\sqrt2\|r\|_2$, and Cauchy–Schwarz now bounds
the first term. Each clover has operator norm at most one from
its four differences with coefficient $1/8$. Thus each real
component in the $T_a$ basis has modulus at most two. The six
unit Clifford planes cost at most twelve per color. The deletion
row has norm at most its Euclidean length, proving (8).

For an ordered list $J$ of $m$ unit marks one may sum the following
over all splits into ordered sublists $I,K$ retaining multiplicity,

$$
 \|X_J(g Q^\diamond E)\|\le
 \|\xi\|_2 \sum_{I\sqcup K=J}
 \left[
 \sqrt{24}\,g^2
 \left(\sum_{e,a}\|X_K X_{e,a} E\|^2\right)^{1/2}
 + 24\sqrt3\,2^{|I|}\|X_K E\|\right] .\tag{9}
$$

The derivatives in $I$ land on the coefficients. Those of a
transported endpoint cost at most one per adjoint generator and
can only remove the constant endpoint. On a four-link leaf
there are at most $4^{|I|}$ assignments and each fundamental
generator costs $1/2$. This proves (9) for repeated, intersecting
or distinct marks without commuting them. These are unnormalized
finite-spacing estimates. For a weight-dressed coefficient the
derivatives also hit that weight. No sum over physical positions,
renormalization factor or reciprocal partition function is absorbed
in (8) or (9).

## 5. Nonlinear source transport and its exact inverse

See [Jets](jets.md) for the scalar subtraction, fixed-classical-field
responses and a two-sided norm comparison for the contact list at
every finite marked degree. Equations (1)–(9) supply the entries
before this transformation. The individual labels must be kept
through it.
