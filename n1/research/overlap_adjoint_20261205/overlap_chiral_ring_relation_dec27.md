# The chiral ring relation for two colors

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao,
operator. Claude Opus 5.6 (Anthropic), 27 December 2026 UTC. Input main **374accfa9c65**. No mass gap is claimed. No
grade is changed here.

Pins, as blob hashes:

- Expansion `overlap_schedule_expansion_dec27.md`, in the same pull request, d30933e9051322c756825cefb24e514532ac7276
- Curl `overlap_curl_identity_dec27.md` f37f07a161c5b09b9a96e44e9a544a7c2a681d17, in [PR 1049](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1049)
- Symmetry `overlap_schedule_symmetry_dec26.md` 3d37f7dc1b91786a7556e9a66f32785911267f97
- Columns `overlap_schedule_columns_dec26.md` 0af3494e8e99bbc22130965f8848da43fbe0af50
- Charge `overlap_schedule_charge_equivariance_dec27.md` 774f7d196de902755b396a1c8f978bb5ead849b0
- Axial `overlap_schedule_axial_anomaly_dec27.md` d517f1289ea54951a6948ee0fa24ee3da62a02f3
- Short `overlap_schedule_short_distance_dec26.md` 405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2
- Phase `overlap_current_phase_dec25.md` 74ff4c73469dbef9ecc1b11e5e54a8da1c763000

**Summary.**

- Let $q=\bar{\mathsf Q}_-$ be one component of the supercharge, $\varphi$ the renormalized gluino bilinear and $e=0$.
  Then the product of two $\varphi$ at a small distance $r$, averaged over the directions, is a number $\xi$ plus a
  variation $qY_r$ of a local field, up to an error of the order $r^{1-\varepsilon'}$ (Theorem 2). This is the ring
  relation (4.6) of K. Xu, *The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang-Mills Theory*,
  [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), for two colors.
- There it is taken from the literature, where the relation is a statement on a formal local operator algebra. Here it
  is a theorem beside all separated words of the continuum functional.
- Behind it is a statement on local fields. Each neutral scalar field of dimension at most six that $q$ annihilates is
  a variation of a local field. Rotations of the undotted spinors act trivially on the cohomology of $q$ in every
  dimension (Theorem 1).
- The free theory has one class too many, the square of the free bilinear. In the interacting theory it is the
  variation of a field of dimension $\frac{11}2$. We prove this without any coefficient of perturbation theory. The
  input is the curl identity of the supercurrent, which rests on the anomaly, and representation theory of the free
  fields.

Nothing is shown on $\xi$. If $\xi=0$, the statement is true and does not help for a gap. The result is conditional on
the packets cited and on their November inputs. Spin is antiperiodic on all four axes. $m=0$.

## 1. Statement

**Notation.** We use $\omega=\omega_\infty$, $\mathcal V_{\bar w}$, $\mathcal N_{\bar w}$,
$\mathcal Q_{\bar w}=\mathcal V_{\bar w}/\mathcal N_{\bar w}$, words, and the maps
$\mathsf Q_\alpha,\bar{\mathsf Q}_{\dot\alpha},D(u)$ of Symmetry §1, always with $e=0$. All fields are centered. As in
Curl §1
$$
  q=\bar{\mathsf Q}_-,\qquad p_\alpha=\partial_{\alpha+},\qquad d_\alpha=\partial_{\alpha-},\qquad q^2=0,\qquad \{q,\mathsf Q_\gamma\}=\mathfrak c\,d_\gamma,\qquad
  \{\mathsf Q_1,\mathsf Q_2\}=0 ,                                                                              \tag{1}
$$
and $z_1,z_2$, $y_1,y_2$ are the complex coordinates with $p_\alpha z_\beta=d_\alpha y_\beta=\delta_{\alpha\beta}$,
$p_\alpha y_\beta=d_\alpha z_\beta=0$, and $s=z_1y_2-z_2y_1$ is a multiple of the square of the length.

If $V$ has a parity, $\bar w$ in $V\in\mathcal Q_{\bar w}$ is a dimension of this parity. Three commuting symmetries
act on $\mathcal Q_{\bar w}$: the group $\mathrm{SU}(2)_l$ of the undotted spinors, the right weight, and the charge
modulo four. The last one is defined on $\mathcal V_{\bar w}$, with charge $1$ for the plus gluino, and by the Theorem
of Charge §4 words of a charge that is not zero modulo four vanish. So it is defined on $\mathcal Q_{\bar w}$. $q$
commutes with $\mathrm{SU}(2)_l$, lowers the right weight by $\frac12$ and raises the charge by one. The last
statement holds because $\bar J$ has the charge one (Axial (6)). $\mathsf Q_\gamma$ lowers the charge by one. We write
$(j;n;c)$ for the *sector* of left spin $j$, right weight $n$ and charge $c$ modulo four.

**Theorem 1.** *Let $e=0$ and $V\in\mathcal Q_{\bar w}$ with $qV=0$.*

* *(a) For each $\bar w$ and each $\Sigma$ in the Lie algebra of $\mathrm{SU}(2)_l$ one has
  $\Sigma V\in q\,\mathcal Q_{\bar w-1/2}$. So if $V$ is in a sector with $j\ne0$, then
  $V\in q\,\mathcal Q_{\bar w-1/2}$.*
* *(b) If $\bar w=6$ and $V$ is in the sector $(0;0;0)$, then $V\in q\,\mathcal Q_{11/2}$.*

**The product.** Let $\varphi\in\mathcal Q_3$ be the bilinear of Algebra, as in Curl.
$q\varphi=\bar{\mathsf Q}_+\varphi=0$. Let $c_1\ne c_2$ be two points, and
$$
     \Phi_r(z)=\int_{\mathrm{SO}(4)}\!\mathrm du\ \overline O\big(\varphi;\delta_{z+ruc_1}\big)\,\overline O\big(\varphi;\delta_{z+ruc_2}\big) .        \tag{2}
$$

**Theorem 2.** *Let $e=0$. There is a number $\xi$ with
$\omega(\overline O(\varphi;\delta_x)\overline O(\varphi;\delta_y))=\xi$ for all $x\ne y$. For each $\varepsilon'>0$
and $0<r\le r_0$ there is $Y_r\in\mathcal Q_{11/2}$, a left scalar of right weight $\frac12$ and charge $-1$, with
$|Y_r|\le Cr^{-2-\varepsilon'}$ and*
$$
   \boxed{\ \Big|\,\omega\big(\Phi_r(z)\,W\big)-\xi\,\omega(W)-\omega\big(\overline O(q\,Y_r;\delta_z)\,W\big)\Big|\le C\,r^{1-\varepsilon'}\ }                    \tag{3}
$$
*for all $z$ in a bounded set and all words $W$ of a class as in Expansion §1. $Y_r$, $r_0$ and $C$ depend on
$\varepsilon'$. In the space $\mathcal H$ of the reflection positive form*
$$
   \big\|\,[\Phi_r(he_4)]-\xi\,\Omega-[\overline O(q\,Y_r;\delta_{he_4})]\,\big\|\le C\,r^{1-\varepsilon'}\,h^{-7-\varepsilon'}\qquad(r^{1-\varepsilon'}\le h\le h_0) .                 \tag{4}
$$

The bound on $Y_r$ allows for the singular terms. In perturbation theory the product has terms $g^2r^{-2}$ times
neutral scalars of dimension four, and these are variations as well.

## 2. Closed shells

Use the interior levels $q$ and $M=a_0/a_q$, $a_0=1$, the number $\epsilon=\frac1{100}$, the maps $I_q$ and the
profiles $h_z(x)=h((x-z)/a_q)$ as in Curl §2. The letter $q$ for the level occurs only as an index. Write
$\widehat V=I_q^{-1}V$, with the representatives of Curl §2. Then
$$
   |\widehat V|\le M^{\bar w-4+2\epsilon}|V|\quad(V\in\mathcal Q_{\bar w}),\qquad |(I_qu)_{w,\beta}|\le M^{4-w-|\beta|+2\epsilon}|u| .              \tag{5}
$$
By Symmetry, Theorem 3, $\widehat q:=e^{\mathrm i\vartheta_q}a_q^{1/2}I_q^{-1}qI_q\to q^0$, and similarly for
$\mathsf Q_\gamma$ and for the rotations. So $|I_q^{-1}\mathsf Q_\gamma V|\le CM^{1/2}|\widehat V|$.

*The charge.* $I_q$ commutes with the charge modulo four. By Symmetry, Theorem 3,
$I_q=a_r^{-4}\mathcal L_{q,r}^{-1}E_q$, and $\mathcal L_{q,r}$ is a product of the matrices of Charge, Lemma 4. $E_q$
is made from the vectors $e_q(v)$ of Short (8). The arrays there start with the lifts, which preserve the charge by
Charge, Lemma 3. The Wick order (6) there removes pairs of clovers, which are neutral, and pairs of letters of
opposite type. The regular letters are $a^\dagger((1-P)x)$ and $a(Py)$ with $x,y$ of all spin components (Phase §1).
So the projection changes the argument and not the type, and the charge counts the types. The array is transported by
steps, which preserve the charge by Charge, Lemma 1. By Lemma 4 there the operation
$G\mapsto\mathcal D_q(\mathcal P\mathcal D_q)^{-1}\mathcal PG$ preserves it, and so does $\mathcal D_q$, which is
injective. So $v\mapsto e_q(v)$ preserves it. The charge commutes with $\mathrm{Spin}(4)$, because $\Theta$ is neutral
(Axial (6)), $\omega$ is invariant and the maps in Symmetry (2) are unique. So $I_q^{-1}\Pi I_q\to\Pi^0$ for the
projections $\Pi$ onto the sectors.

**The shell.** Let $\chi,\theta\in C_c^\infty(\mathbb R^4)$ be radial, $\chi=1$ on $|x|\le2$,
$\operatorname{supp}\chi$ in $|x|\le3$, $\operatorname{supp}\theta$ in $|x|\le1$, $\int\theta=1$. Let $g$ be a
homogeneous polynomial of degree $m$ in $z_1,z_2$, and let $E$ and $V$ be local fields. Put
$$
  \mathcal S_g(E,V)(f)=a_q^{-4}\!\int\!\mathrm dz\!\int\!\!\int\!\mathrm dx\,\mathrm dy\ \theta_z(y)f(y)\,g\big(z(x-y)\big)\,
       \big[(d_1\chi_z)\,\mathsf Q_2E-(d_2\chi_z)\,\mathsf Q_1E\big]\,(x)\ V(y).                                     \tag{6}
$$
Here $V(x)$ stands for the field $\overline O(V;\cdot)$. The supports of the two factors are disjoint. Put
$$
   w_*=\bar w_E+\bar w_V-\tfrac52-m .
$$

**Lemma 1.** *Let $E_q\in\mathcal Q_{\bar w_E}$ and $V_q\in\mathcal Q_{\bar w_V}$ with
$\widehat E_q/|\widehat E_q|\to E^0$ and $\widehat V_q/|\widehat V_q|\to V^0$. Put
$\lambda_q=M^{3/2-m}|\widehat E_q||\widehat V_q|$. There are $v_q\in\mathcal V_{w_*}$ with*
$$
   \operatorname{cov}_W\big(\mathcal S_g(E_q,V_q)(f)\big)=\lambda_q\,\omega\big(\overline O(I_qv_q;f)\,W\big)+O\big(C_{f,W}\,\lambda_q\,M^{3-w_*+C\epsilon}\big) .        \tag{7}
$$
*Up to phases $v_q$ converges to $v^0=v^0_g(E^0,V^0)$. This is the part of dimension at most $w_*$ in the
short-distance expansion of the same shell with $a_q=1$ and slowly varying $f$ in the free theory. If $E^0$ and $V^0$
are homogeneous of the dimensions $\bar w_E$, $\bar w_V$, only graphs with at least one line between the two factors
contribute, since the others have a dimension of at least $\bar w_E+\bar w_V+\frac12>w_*$.*

*Proof.* Expand $g(z(x-y))=a_q^m\,g\big(z(\tfrac{x-z}{a_q})-z(\tfrac{y-z}{a_q})\big)$ into products of profiles, and
use $d_\gamma\chi_z=a_q^{-1}(d_\gamma\chi)_z$. So (6) is a finite sum of terms
$a_q^{m-1}\,a_q^{-4}\int\mathrm dz\,\overline O(\mathsf Q_\gamma E_q;h_z)\,\overline O(V_q;\theta'_zf)$. Expand
$\theta'_z(y)f(y)$ at $z$ in the terms $a_q^{|\gamma|}\partial^\gamma f(z)\,\theta'^\gamma_z(y)$. In terms of thin
fields the vectors are $I_q^{-1}\mathsf Q_\gamma E_q$ and $\widehat V_q$. Apply Expansion, Theorem 2, with the order
$w_*-|\gamma|$ to the terms with $\gamma$, and with a profile $\psi$ all of whose moments of the orders $1,\dots,2w_*$
vanish. If $w_*-|\gamma|$ is less than the lowest dimension $w_{\min}$ of the parity, take the order $w_{\min}-1$, for
which no field is subtracted. The error is $O(M^{-w_{\min}+3\epsilon})$, and $w_{\min}\ge w_*-|\gamma|+1$. In all
cases the error of the term with $\gamma$ is at most $M^{-(w_*+1)+3\epsilon}$, together with the factor
$a_q^{|\gamma|}$. The integral over $z$ costs $a_q^{-4}=M^4$. So the total error is
$$
        M^{1-m}\cdot M^{1/2}|\widehat E_q||\widehat V_q|\cdot M^4\cdot M^{-(w_*+1)+3\epsilon}=\lambda_q\,M^{3-w_*+3\epsilon} .
$$
The Taylor expansion of $f$ is continued to an order that depends on $W$, as in Symmetry before (15). By linearity
$$
   a_q^{-4}\int\mathrm dz\,a_q^{|\gamma|}\partial^\gamma f(z)\,\overline O(d,\psi)_z=\overline O^{[q]}\big(E_qd;a_q^{|\gamma|}\partial^\gamma(f*\widetilde\psi_q)\big),
$$
where $f*\widetilde\psi_q$ is the average of $f$ with $\psi$ at the scale $a_q$. It differs from $f$ by
$O(a_q^{2w_*})$ in each $C^k$ norm. This gives (7), where $v_q$ has the component $d^\gamma_q$ on $\partial^\gamma$.
The limit is that in (3) of Expansion with $\mu_\psi=1$. $\square$

**Lemma 2.** *If $qV=0$, then beside all words $\mathcal S_g(qT,V)(f)=-q\,\mathcal S_g(T,V)(f)$.*

*Proof.* Put $K_T=(d_1\chi_z)\mathsf Q_2T-(d_2\chi_z)\mathsf Q_1T$. By (1)
$q\mathsf Q_\gamma T=-\mathsf Q_\gamma qT+\mathfrak c\,d_\gamma T$. So
$qK_T=-K_{qT}+\mathfrak c\,[(d_1\chi_z)d_2T-(d_2\chi_z)d_1T]$. The last term is zero in (6) after an integration by
parts in $x$, because $d_1d_2\chi_z=d_2d_1\chi_z$ and $d_\gamma g(z(x-y))=0$. Since $qV=0$, the product rule gives
$q(K_TV)=(qK_T)V=-K_{qT}V$. $\square$

**Lemma 3.** *Let $E=qT\ne0$ with fixed $T\in\mathcal Q_{\bar w_E-1/2}$, and let*
$$
       |\widehat T|\le C\,M^{-\frac12+4\epsilon}\,|\widehat E| .                                                      \tag{8}
$$
*Let $V_q\in\mathcal Q_{\bar w_V}$ with $qV_q=0$. Let a subsequence of the interior levels be such that
$\widehat E/|\widehat E|\to E^0$, $\widehat V_q/|\widehat V_q|\to V^0$, and the subspaces
$I_q^{-1}q\,\mathcal Q_{w_*-1/2}$ of $\mathcal V_{w_*}/\mathcal N^0$ converge to a subspace $\mathcal B_\infty(w_*)$.
Then $v^0_g(E^0,V^0)\in\mathcal B_\infty(w_*)$. If $\Pi$ and $\Pi'$ are the projections onto the sectors $(j;n;c)$ and
$(j;n+\frac12;c-1)$, then $\Pi^0v^0_g(E^0,V^0)$ is in the limit of $I_q^{-1}q\,\Pi'\mathcal Q_{w_*-1/2}$. In
particular it is zero if $\Pi'\mathcal Q_{w_*-1/2}=0$.*

*Proof.* The dimension of $q\mathcal Q_{w_*-1/2}$ does not depend on the level. So there are convergent subsequences
of the subspaces. Apply (7) to $\mathcal S_g(E,V_q)$, and to $\mathcal S_g(T,V_q)$ with $w_*-\frac12$ in the place of
$w_*$, with vectors $v'_q$ and the factor
$\lambda'_q=M^{3/2-m}|\widehat T||\widehat V_q|\le CM^{-1/2+4\epsilon}\lambda_q$. For a word $W$ let $qW$ be the
graded sum of $q$ on its factors. By Symmetry (3)
$$
   \omega\big((q\,\mathcal S_g(T,V_q))\,W\big)=\mp\,\omega\big(\mathcal S_g(T,V_q)\,qW\big)=\lambda'_q\,\omega\big(\overline O(q\,I_qv'_q;f)\,W\big)+O\big(\lambda'_qM^{3-w_*+\frac12+C\epsilon}\big) ,
$$
and the same for $W=1$, where the left side is zero. With Lemma 2 and (7)
$$
     \lambda_q\,\omega\big(\overline O(I_qv_q;f)W\big)+\lambda'_q\,\omega\big(\overline O(q\,I_qv'_q;f)W\big)=O\big(C_{f,W}\,\lambda_qM^{3-w_*+C\epsilon}\big) .
$$
Finitely many pairs $(f,W)$ separate the points of $\mathcal Q_{w_*}$. So
$|I_qv_q+(\lambda'_q/\lambda_q)\,q\,I_qv'_q|\le CM^{3-w_*+C\epsilon}$ in $\mathcal Q_{w_*}$. Apply $I_q^{-1}$. By (5)
the distance of $v_q$ from $I_q^{-1}q\,\mathcal Q_{w_*-1/2}$ is at most $CM^{-1+C\epsilon}$. This gives the first
statement. For the second one use $\Pi q=q\Pi'$ and $I_q^{-1}\Pi I_q\to\Pi^0$. $\square$

The last exponent is $-1+9\epsilon<0$: (7) loses $3\epsilon$, (8) loses $4\epsilon$ and $I_q^{-1}$ loses $2\epsilon$.

**When (8) holds.** Let $E=qT$ be in a sector that does not occur in $\mathcal Q_{\bar w_E-1}$. The components of
$I_q\widehat E$ of total dimension less than $\bar w_E$ are in $\mathcal Q_{\bar w_E-1}$, and the projection onto the
sector removes them. So $|E|\le CM^{4-\bar w_E+2\epsilon}|\widehat E|$. With
$|\widehat T|\le CM^{\bar w_E-\frac12-4+2\epsilon}$ this is (8).

## 3. The free limit

**Free cohomology.** Let $q^0$ be the free map on the invariant polynomials in the jets of
$\lambda,\bar\lambda,F,\bar F$ modulo the free equations. The jets of order $n$ of the four letters are the
polynomials in two spinors $\mu,\bar\mu$ of the bidegrees $(n+1,n)$, $(n,n+1)$, $(n+2,n)$, $(n,n+2)$. By (6) of
Symmetry, up to nonzero factors, $q^0$ is the multiplication by $\bar\mu_-$, from $\bar\lambda$ to $\bar F$ and from
$F$ to $\lambda$. It is injective. So the cohomology on one letter is spanned by the polynomials without $\bar\mu_-$:
$$
     p_{\alpha_1}\cdots p_{\alpha_n}\lambda_\beta\ \ (\text{symmetric in all indices}),\qquad p_{\alpha_1}\cdots p_{\alpha_n}\bar F_{++} .                      \tag{9}
$$
By the Künneth formula, and since taking invariants of $\mathrm{SU}(2)$ is exact, the cohomology of $q^0$ is the
algebra $\mathcal A$ of invariant polynomials in the letters (9). Each class has exactly one representative in
$\mathcal A$. Write $\lambda_\alpha=p_\alpha c$ with a formal odd scalar $c$, and $b=\bar F_{++}$. The letters (9) are
the jets of $c$ of order at least one and the jets of $b$.

For a polynomial $E$ in the jets of $c,b$ with coefficients that are polynomials in $z$, let $\mathcal E_c$ and
$\mathcal E_b$ be the Euler operators, for example $\mathcal E_bE=\sum_A(-1)^{|A|}p^A\,\partial E/\partial(p^Ab)$,
where $p$ acts on the coefficients too.

**Lemma 4.** *In (a) and (b) let $E^0,V^0\in\mathcal A$ be homogeneous, with degrees $\bar w_E,\bar w_V$.*

* *(a) $v^0_g(E^0,V^0)$ is, up to a nonzero factor that depends only on the parities and the normalization of the
  letters, the value at $z=0$ of*
$$
   \{gE^0,V^0\}:=\text{the sum over the letters of }V^0,\ \text{with }p^Ac\to p^A\mathcal E_b(gE^0),\quad p^Ab\to-p^A\mathcal E_c(gE^0) .                     \tag{10}
$$
*The two rules have the relative sign shown if $E^0$ is odd and linear in $c$. For other $E^0$ we use only one of
them.*
* *(b) For $C^0=\mathrm{tr}\,p_\alpha c\,p^\alpha b$ the substitution (10) is the derivation of the letters along the
  vector field $v_g=(p_\alpha g)\,p^\alpha$, up to a nonzero factor. So linear $g$ give $p_\alpha V^0$, and quadratic
  $g$ give all left rotations of $V^0$.*
* *(c) Let $E^0$, $T^0$ be invariant polynomials in the jets, each with a parity, and not necessarily homogeneous. If
  $q^0E^0=0$, then $v^0_g(E^0,q^0T^0)$ is in the image of $q^0$.*

*Proof.* (a) $\mathsf Q^0_\delta$ acts on the letters of $E^0$ by $\lambda_\alpha\to k_1F_{\delta\alpha}$ and
$b\to k_2\,p_\delta\bar\lambda_+$. The letters of $\mathcal A$ have no contractions with each other. So there is
exactly one line, from the new letter to one letter of $V^0$. $F_{\delta\alpha}$ contracts with $b$ and
$\bar\lambda_+$ with $\lambda_\alpha=p_\alpha c$. Both contractions are multiples of $p_\delta p_\alpha s^{-1}$ at
$x-y$. The Ward identity of $\mathsf Q^0_\delta$ for $\lambda_\alpha(x)b(y)$ gives
$$
    \langle\mathsf Q^0_\delta\lambda_\alpha(x)\,b(y)\rangle=-\langle\mathsf Q^0_\delta b(y)\,\lambda_\alpha(x)\rangle .                                  \tag{11}
$$
If $\langle\mathsf Q^0_\delta b(x)\,\lambda_\alpha(y)\rangle=\kappa\,p_\delta p_\alpha s^{-1}(x-y)$, then
$\langle\mathsf Q^0_\delta\lambda_\alpha(x)\,b(y)\rangle=-\kappa\,p_\delta p_\alpha s^{-1}(x-y)$, because this
function is even.

Derivatives of the two letters give a further $p^A$ from $E^0$ and $(-1)^{|A'|}p^{A'}$ from $V^0$. Put $B$ for all
indices together, without $\delta$. The integral over $z$ replaces $\chi$ by a radial function $\widetilde\chi$ of
$u=x-y$ that is one near zero. So we need
$$
      \int\mathrm du\ \big[(d_1\widetilde\chi)\,p_2-(d_2\widetilde\chi)\,p_1\big]p^Bs^{-1}(u)\ G(u) .                                                \tag{12}
$$
Here $G$ is the product of $g$ and the remaining letters of $E^0$ at $y+u$. If $d_\gamma G=0$, integrate $d_\gamma$ by
parts. $s^{-1}$ is locally integrable, and $(d_1p_2-d_2p_1)s^{-1}$ is a nonzero multiple of $\delta$. So (12) is a
nonzero constant times $(-1)^{|B|}(p^BG)(0)$, since $\widetilde\chi=1$ near zero. The constant does not depend on $B$.
In general expand $G$ in Taylor series in $z(u)$ and $y(u)$. By the invariance of $s$ under $(z,y)\to(tz,t^{-1}y)$
only the terms contribute that have $|B|$ more factors $z$ than factors $y$. A term with $n$ factors $y$ has a
dimension larger by $2n$ than that with $n=0$. So these are above $w_*$. The term with $n=0$ has exactly the dimension
$w_*$. The signs $(-1)^{|A|+|A'|}(-1)^{|A'|}$ give the Euler operator. This is (10).

The sign: let $E^0$ be a sum of terms $\lambda\cdot(\dots)$ with $\lambda$ on the left and jets of $b$ in the
parentheses. Then $\mathsf Q^0_\delta E^0=(\mathsf Q^0_\delta\lambda)\cdots-\lambda\,(\mathsf Q^0_\delta\cdots)$. With
(11) the substitution for $b$ is $-\kappa$ times that from $\partial E^0/\partial\lambda$, and the one for
$\lambda_\beta$ is $-\kappa$ times $\lambda\cdots$ in the place of $\lambda_\beta$. We compute (b) directly.

(b) $C^0=\lambda_\alpha p^\alpha b$, summed over the color, with $p^\alpha=\epsilon^{\alpha\beta}p_\beta$,
$p^\alpha p_\alpha=0$. By the rule in (a) the substitution for $b$ is
$-\kappa\cdot(-1)\,p_\alpha(g\,p^\alpha b)=\kappa\,(p_\alpha g)\,p^\alpha b$, and that for $\lambda_\beta$ is
$-\kappa\,p_\beta p^\alpha(g\lambda_\alpha)=-\kappa\,p_\beta\big((p^\alpha g)\,p_\alpha c\big)=\kappa\,p_\beta\big((p_\alpha g)\,p^\alpha c\big)$.
Both are the derivative along $v_g$. For quadratic $g$ the fields $v_g$ are the linear Hamiltonian fields on
$\mathbb C^2$, that is $\mathfrak{sl}(2)$. The jets at $0$ transform under them as tensors.

(c) In the free theory $q^0K_{E^0}=-K_{q^0E^0}+\dots$, as in Lemma 2. So the shell of $E^0$ and $q^0T^0$ is $\pm q^0$
of the shell of $E^0$ and $T^0$. The expansion commutes with $q^0$. $\square$

## 4. Rotations act trivially on the cohomology

**Proof of Theorem 1 (a).** By Curl, Theorem 1, $C=qB_*\ne0$ with $B_*\in\mathcal Q_4$. $C$ is in the sector
$(0;\frac32;1)$. This does not occur in $\mathcal Q_{7/2}$. So (8) holds for $E=C$, $T=B_*$. The limits of
$\widehat C/|\widehat C|$ are in the kernel of $q^0$ in this sector. The sector $(0;2;0)$ in $\mathcal V_4$ is
$\mathbb C\,\mathrm{tr}\,b^2$, and $q^0b=0$. So this kernel is the free cohomology, which has the dimension one. So
the limit is a nonzero multiple of $C^0$.

Put $\mathcal Z=\ker q\cap\mathcal Q_{\bar w}$ and $\mathcal B=q\mathcal Q_{\bar w-1/2}$. Suppose that the left spin
$j>0$ occurs in $\mathcal Z/\mathcal B$. Let $\Pi_j$ be the projection onto left spin $j$. For each large interior
level take $u_q\in I_q^{-1}\Pi_j\mathcal Z$ with $|u_q|=1$, orthogonal to $I_q^{-1}\Pi_j\mathcal B$ in a fixed scalar
product on $\mathcal V_{\bar w}/\mathcal N^0$. Take a subsequence with $u_q\to u^0$ and
$I_q^{-1}\mathcal B\to\mathcal B_\infty$. Then $q^0u^0=0$, $\Pi_j^0u^0=u^0\ne0$, and $u^0$ is orthogonal to
$\Pi^0_j\mathcal B_\infty$. Since $\widehat q\to q^0$, the image of $q^0$ is contained in $\mathcal B_\infty$.

Apply Lemma 3 to $E=C$, $V_q=I_qu_q$ and quadratic $g$. Here $w_*=\frac92+\bar w-\frac52-2=\bar w$. So
$v^0_g(C^0,u^0)\in\mathcal B_\infty$. Write $u^0=u'+q^0T^0$ with $u'\in\mathcal A$. By Lemma 4 (c)
$v^0_g(C^0,q^0T^0)\in\operatorname{im}q^0\subset\mathcal B_\infty$.

*Parts of different dimension.* $u'$ need not be homogeneous. Let $u'_w$ be its part of dimension $w\le\bar w$. The
part of dimension $w$ of the shell of $C^0$ and $u'_w$ is given by Lemma 4 (b), and it runs over all left rotations of
$u'_w$. The shell also has parts of other dimensions that are at most $\bar w$: terms with factors $y$ in the proof of
Lemma 4 (a), and for low $w$ the graph without lines. We show that these are in the image of $q^0$. Since $q^0C^0=0$
and $q^0u'_w=0$, the whole shell is annihilated by $q^0$, as in Lemma 2, and so is each part of it with a dimension, a
right weight and a charge, which in the free theory is an integer. A component on a derivative of $f$ is a total
derivative and counts with its total dimension. The shell has the right weight and the integer charge of $u'_w$, since
$C^0$, $\mathsf Q^0_\gamma$, $d_\gamma$ and $g$ add up to zero in both. In (9) a letter of right weight $n$ and charge
$k$ has the dimension $2n+\frac32k$, so all elements of $\mathcal A$ with the numbers of $u'_w$ have the dimension
$w$. So the cohomology class of a part of another dimension is zero.

Hence for each $\Sigma$ a suitable $g$ gives $v^0_g(C^0,u')\in\Sigma u'+\operatorname{im}q^0$. A left rotation of
$q^0T^0$ is in the image of $q^0$. So $\Sigma u^0\in\mathcal B_\infty$ for all $\Sigma$. $\mathcal B_\infty$ is
invariant under left rotations, since $I_q^{-1}\Sigma I_q\to\Sigma^0$. Hence $j(j+1)u^0$, the Casimir operator on
$u^0$, is in $\Pi^0_j\mathcal B_\infty$. This contradicts the choice of $u^0$.

So $\mathcal Z/\mathcal B$ contains only the left spin zero. This is (a). $\square$

## 5. Scalars of dimension six

**Multiplicities.** By Symmetry, Theorem 3, and since $I_q$ commutes with the charge (§2), the multiplicity of a
sector in $\mathcal Q_{\bar w}$ is that in the free theory. The checker computes, for the multiplicity of the left
spin in $\mathcal Q_{\bar w}$ and in the cohomology of $q^0$,

| Name | Sector | $\bar w$ | in $\mathcal Q_{\bar w}$ | free cohomology | representatives in $\mathcal A$ |
|---|---|---|---|---|---|
| $\mathcal Z_4$ | $(\frac32;\frac12;2)$ | $4$ | 1 | 1 | $Z^0=\mathrm{tr}\,\lambda_{(\alpha}p_\beta\lambda_{\gamma)}$ |
| | $(\frac32;1;1)$ | $\frac72$ | 0 | 0 | |
| $\mathcal X$ | $(\frac32;0;3)$ | $\frac92$ | 4 | 1 | $X^0=\varepsilon_{abc}\lambda^a_\alpha\lambda^b_\beta\lambda^c_\gamma$ |
| $\mathcal T$ | $(1;\frac32;1)$ | $\frac92$ | 2 | 2 | $\mathrm{tr}\,\lambda_{(\alpha}p_{\beta)}b$, $\mathrm{tr}\,(p_{(\alpha}\lambda_{\beta)})b$ |
| | $(1;2;0)$ | $4$ | 0 | 0 | |
| $\mathcal V$ | $(1;1;2)$ | $5$ | 7 | 3 | $U^0$, $G^0$, $P^0$ |
| $\mathcal R$ | $(0;0;0)$ | $6$ | 24 | 1 | $S^2$ |

The sectors with the bounds $\bar w$ in the table do not occur in lower dimensions, except the last one. Here
$S=\mathrm{tr}\,\lambda^\alpha\lambda_\alpha$ and
$$
   U^0_{\alpha\beta}=\varepsilon_{abc}\,\lambda^a_\alpha\lambda^b_\beta\,b^c,\qquad G^0_{\alpha\beta}=p^\gamma Z^0_{\gamma\alpha\beta},\qquad P^0_{\alpha\beta}=p_\alpha p_\beta S .
$$

**Lemma 5.** *(a) $q$ is not zero on $\mathcal Z_4$, and $q\mathcal Z_4\subset\mathcal X$. For $Z\ne0$ in
$\mathcal Z_4$ the limits of $I_q^{-1}qZ/|I_q^{-1}qZ|$ are the corresponding components of $X^0$, up to nonzero
factors.*

*(b) $q$ is injective on $\mathcal T$. The limits of $I_q^{-1}q\mathcal T$ are subspaces of left multiplicity two in
the space spanned by $U^0,G^0,P^0$.*

*Proof.* (a) If $qZ=0$, then $Z\in q\mathcal Q_{7/2}$ by Theorem 1 (a), and the primitive can be taken in the sector
$(\frac32;1;1)$. This sector does not occur in $\mathcal Q_{7/2}$, so $Z=0$. The limits of $qZ$ are in the kernel of
$q^0$ on $\mathcal X$. The image of $q^0$ there comes from $Z^0$, and $q^0Z^0=0$. So the kernel is the free
cohomology. (b) In the same way $T\in\mathcal T$ with $qT=0$ would be in the image of the sector $(1;2;0)$ of
$\mathcal Q_4$. So $q\mathcal T$ has the multiplicity two. The limits are in the kernel of $q^0$ on $\mathcal V$. The
image of $q^0$ there comes from $\mathcal T$, where $q^0=0$ by the table. So the kernel is the free cohomology.
$\square$

**Lemma 6.** *(a) For cubic $g$ the projections of $\{gC^0,G^0_{\alpha\beta}\}$ onto the left spin $\frac32$ span the
components of $Z^0$.*

*(b) For linear $g$ one has $\{gX^0,G^0\}=\{gX^0,P^0\}=0$, and $\{z_\iota X^0_{\alpha\beta\gamma},U^0_{\mu\nu}\}$ is a
multiple of $S^2$ that is not zero for some indices.*

*Proof.* (a) Let $v_g$ be the vector field, with quadratic coefficients. On jets at zero
$v_g\,p^\gamma Z^0_{\gamma\alpha\beta}=[v_g,p^\gamma]Z^0_{\gamma\alpha\beta}+p^\gamma v_gZ^0_{\gamma\alpha\beta}$.
$v_g$ lowers the dimension by one, so $v_gZ^0$ is a multiple of $S$, and the second term is a multiple of a derivative
$p_\delta S$, of left spin $\frac12$. The first one is a left rotation of $Z^0$ for each $\gamma$. The checker finds
that these brackets span a space of dimension six, that of the components of $Z^0$ and of $p_\delta S$.

(b) $X^0$, $G^0$, $P^0$ contain only $\lambda$, and two $\lambda$ have no bracket. In $\{gX^0,U^0\}$ only $b^c$ is
replaced, by a multiple of $p^\alpha(z_\iota\,\partial X^0/\partial\lambda^{c\,\alpha})$ at zero. Here $p^\alpha$ must
act on $z_\iota$. This gives a multiple of $\varepsilon_{cde}\lambda^d_\beta\lambda^e_\gamma$ with a free index in
$X^0$ contracted with $\iota$. So the bracket is a multiple of
$$
     \varepsilon_{abc}\,\varepsilon_{cde}\,\lambda^a_\mu\lambda^b_\nu\lambda^d_\beta\lambda^e_\gamma .
$$
Since $\sum_c\varepsilon_{abc}\varepsilon_{cde}=\delta_{ad}\delta_{be}-\delta_{ae}\delta_{bd}$ and
$\sum_a\lambda^a_\mu\lambda^a_\beta$ is a multiple of $\epsilon_{\mu\beta}S$, this is a nonzero multiple of
$(\epsilon_{\mu\beta}\epsilon_{\nu\gamma}+\epsilon_{\mu\gamma}\epsilon_{\nu\beta})\,S^2$. $S^2$ is a nonzero multiple
of $\sum_{a<b}\lambda^a_1\lambda^a_2\lambda^b_1\lambda^b_2\ne0$. $\square$

**Proof of Theorem 1 (b).** Write $\mathcal B=q\,\mathcal Q_{11/2}\cap\mathcal R$ and
$\mathcal Z=\ker q\cap\mathcal R$. Take a subsequence of levels on which $I_q^{-1}\mathcal B\to\mathcal B_\infty$,
$I_q^{-1}\mathcal Z\to\mathcal Z_\infty$ and $I_q^{-1}q\mathcal T\to\mathcal T_\infty$. As before
$$
      \operatorname{im}q^0\cap\mathcal R^0\subset\mathcal B_\infty\subset\mathcal Z_\infty\subset\ker q^0\cap\mathcal R^0=(\operatorname{im}q^0\cap\mathcal R^0)\oplus\mathbb C\,S^2 .        \tag{13}
$$

*Step 1: $\mathcal T_\infty$ contains a vector $U^0+yG^0+y'P^0$.* If not, $\mathcal T_\infty$ is spanned by $G^0$ and
$P^0$, by Lemma 5 (b). Then there are $V_q\in q\mathcal T$ with $\widehat V_q\to G^0_{\alpha\beta}$. Apply Lemma 3 to
$E=C$ and cubic $g$. Here $w_*=\frac92+5-\frac52-3=4$. The sector $\mathcal Z_4$ has the primitives
$\Pi'\mathcal Q_{7/2}=0$, by the second line of the table. So the projection of $\{gC^0,G^0_{\alpha\beta}\}$ onto left
spin $\frac32$ vanishes for all cubic $g$. This contradicts Lemma 6 (a).

*Step 2: $S^2\in\mathcal B_\infty$.* Take $V_q\in q\mathcal T$ with
$\widehat V_q\to V^0=U^0_{\mu\nu}+yG^0_{\mu\nu}+y'P^0_{\mu\nu}$, and $E=qZ$ with a fixed component $Z\in\mathcal Z_4$.
$\mathcal X$ does not occur in $\mathcal Q_{7/2}$, so (8) holds. Apply Lemma 3 with linear $g$. Here
$w_*=\frac92+5-\frac52-1=6$. The right weight of (6) is that of $E$ and $V$ together minus $\frac12$ for $d_\gamma$
and minus $\frac12$ for $g$, that is $0+1-1=0$. The charge is $3+2-1\equiv0$. With Lemma 5 (a) and Lemma 6 (b) the
vector $\Pi^0v^0_g(X^0,V^0)$ is a nonzero multiple of $S^2$ for suitable indices.

*Step 3: dimensions.* By Step 2 and (13) $\mathcal B_\infty=\ker q^0\cap\mathcal R^0$. So
$\dim\mathcal B=\dim\mathcal B_\infty\ge\dim\mathcal Z_\infty=\dim\mathcal Z$. Since $\mathcal B\subset\mathcal Z$,
they are equal. $\square$

Step 2 needs the expansion of a product of two even fields of lowest dimension three through the order six. The method
of Generation and Symmetry reaches the order five. This is the reason for the Expansion note.

## 6. The product of two bilinears

**Proof of Theorem 2.** *The number.* $p_\beta\varphi=q\,\mathsf a_\beta$ by Curl (2). With $\bar{\mathsf Q}_+$ in the
place of $q$ also $d_\beta\varphi$ is a variation. Since $q\varphi=\bar{\mathsf Q}_+\varphi=0$, Symmetry (3) shows
that $\omega(\overline O(\varphi;f)\,\overline O(\varphi;\partial_\nu g))=0$ for separated supports. The same holds
for the first factor. So the function is constant on the connected set $x\ne y$.

*The expansion.* Apply Expansion, Theorem 1, to $k=2$, $V_1=V_2=\varphi$, $\varpi=6$ and the point masses at $c_1$,
$c_2$. It gives $D_r^1\in\mathcal V_6$ with the error $Cr^{7-6-\varepsilon'}$ and components $(w,\beta)$ of at most
$Cr^{w+|\beta|-6-\varepsilon'}$. For $u\in\mathrm{SO}(4)$ let $D_r^u=D(u)D_r^1$. By Symmetry (4), applied to the
rotated word $W$, and since $D(u)\varphi=\varphi$, $D_r^u$ satisfies (2) of Expansion for the points $uc_1,uc_2$, with
one constant for all $u$. The average of $D_r^u$ is $D_r=\Pi D_r^1$ with the projection $\Pi$ onto the scalars of
$\mathrm{Spin}(4)$. By Charge §4 the projection of $D_r$ onto the charge of $\varphi\varphi$, that is zero modulo
four, satisfies the same estimate. So we may take $D_r\in\mathcal R$. The neutral scalars have dimensions at least
four, so $|D_r|\le Cr^{-2-\varepsilon'}$.

*Variation.* By $q\varphi=0$ and Symmetry (3) $\omega(\Phi_r(z)\,qW)=0$, and $\omega(qW)=0$. Apply the expansion to
the words in $qW$, after smearing over $z$ with a test function $f$:
$$
     \omega\big(\overline O(qD_r;f)\,W\big)=-\omega\big(\overline O(D_r;f)\,qW\big)=O(C_{f,W}\,r^{1-\varepsilon'}) .
$$
Finitely many pairs $(f,W)$ separate the points of $\mathcal Q_{13/2}$. So $|qD_r|\le Cr^{1-\varepsilon'}$. $q$ is
injective on a complement of $\ker q\cap\mathcal R$ in $\mathcal R$. So there is $D'_r\in\ker q\cap\mathcal R$ with
$|D_r-D'_r|\le Cr^{1-\varepsilon'}$. By Theorem 1 (b) $D'_r=qY_r$, where $Y_r$ is a fixed linear function of $D'_r$ in
the sector $(0;\frac12;-1)$. This gives (3) and the bound on $Y_r$.

*The norm.* By Theorem 3 of Expansion, whose constant is the same for all pairs $uc_1,uc_2$, the error of the
expansion at $he_4$ is at most $Cr^{-6-\varepsilon'}(r/h)^7=Cr^{1-\varepsilon'}h^{-7}$ for a vector that satisfies (2)
there. By the uniqueness there it differs from $D^u_r$ in $\mathcal Q_6$ by at most $Cr^{1-\varepsilon'}$. The same
bounds hold for the change of $D_r$ by the projection onto the neutral part, again by the uniqueness, and for
$D_r-D'_r$. By (30) of Expansion a vector $V\in\mathcal Q_6$ has at $he_4$ a norm of at most
$Ch^{-6-\varepsilon'}|V|$. This gives (4). $\square$

## 7. What this gives and what it does not

* **Xu's list.** With Curl, all the local identities (4.3), (4.4) and (4.6) of Xu are theorems in our construction,
  beside separated words, for the vacuum energy zero. (4.6) has here the form (3), with an error that is a power of
  $r$, instead of a finite part. Theorem 1 (a) is the statement of Xu, App. B, that left rotations act trivially on
  the cohomology.
* **What is left for a gap.** One needs $\xi\ne0$ in the two-point function of $\varphi$ at one pair of points, and
  the operator part of Xu's argument. The latter uses local von Neumann algebras of the fields. We have not shown that
  the fields are affiliated to such algebras. We have not transferred the construction (5.4) of Xu to the relation
  (3).
* **$S^2$.** The free class $S^2$ becomes the variation of a field $Y$ of dimension $\frac{11}2$. In the free
  cohomology there is exactly one class for it: the sector $(0;\frac12;-1)$ has one, of dimension $\frac{11}2$ and of
  the integer charge three. In the same way $q$ connects $B^0$ with $C^0$, $Z^0$ with $X^0$, and two combinations of
  $U^0,G^0,P^0$ with $\mathcal T$.
* **Where the color group is used.** For a photon multiplet in addition $C$ is not a variation, see Curl §6. For more
  than two colors Theorem 1 (a) should hold with the same proof if Curl does. The analog of (b) concerns the power of
  $S$ equal to the number of colors, and we did not consider it.
* **Which $q$.** The relation holds for each single component $u\cdot\bar{\mathsf Q}$, by the rotations of the dotted
  spinors, with $Y_r$ depending on it.
* **Coincidences.** The product in (3) is that of separated points. Nothing is said on the completed products.

## 8. Finite check

    python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_chiral_ring_relation_dec27.py

[The checker](check_overlap_chiral_ring_relation_dec27.py) works with exact numbers. It tests

* the table in §5 by characters, that the sectors do not occur in lower dimensions, the numbers $6$, $24$, $69$ of the
  free fields of dimension $3$, $\frac72$, $4$, the free cohomology on one letter, and that the Euler characteristics
  of the free complex and of its cohomology agree on all complete lines through dimension $\frac{11}2$. As a control,
  without the charge there is a second scalar class, $S$ itself. The dimension of each class is $2n+\frac32k$ with an
  integer $k$ equal to the charge modulo four;
* (12) for all $|B|\le8$ by averages over the sphere, with the closed form of the derivatives of $s^{-1}$ and with one
  constant for all $B$;
* Lemma 4 (b) for the linear, quadratic and cubic monomials $g$ on all fields in the table, in a Grassmann algebra of
  jets for $\mathrm{SU}(2)$. The rules (10) with their sign are an input here. As a control, with the other sign the
  result is not a vector field;
* Lemma 6, and that the components of $U^0,G^0,P^0$ are linearly independent;
* the dimensions, weights and charges of the four shells that are used, and the powers of $M$ in Lemmas 1 and 3.

It tests no estimate of the packets and no statement on the interacting theory.

## 9. Review

A separate agent of the same model family as the author read the note against the cited files, and then read the changed
parts again. It shares blind spots with the author.

In the first reading it found no false theorem and one gap, in the proof of Theorem 1 (a). The limits there have parts
of different dimensions, and Lemma 4 was stated for homogeneous fields only. An example shows that a shell can have
parts of another dimension. The paragraph on these parts in §4 closes the gap. The other findings were smaller:

* the reason why $I_q$ commutes with the charge modulo four was missing (§2);
* the average over the rotations used an expansion for each $u$ and a measurable choice, which are not needed (§6);
* the norm of a point field and the order below the lowest dimension had no exact reference;
* the total loss in the powers was not stated;
* the checker covered only a part of the cases that the text named.

In the second reading it found no wrong step. It asked for the precise hypothesis of Lemma 4 (c), for the source of the
types of the regular letters, and for one more clause in the paragraph on the norm. These are in the text now, and they
have not been read again. It recomputed Lemma 2, the table, Lemma 4 (b), (c), Lemma 5, Lemma 6 and the steps of §5 with
its own programs. It took the theorems of Expansion as given, and it did not compare the statements with the text of Xu.

The note depends on two other notes that have not been reviewed by another model family: the curl identity and Expansion.
A review by another model family is needed, above all of Lemmas 1 and 3 and of the proof of Theorem 1. The note supports
no grade.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
