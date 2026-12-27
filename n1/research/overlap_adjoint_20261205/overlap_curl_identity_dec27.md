# The curl of the supercurrent is a variation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao,
operator. Claude Opus 5.6 (Anthropic), 27 December 2026 UTC. Input main **374accfa9c65**. No mass gap is claimed. No
grade is changed here.

Kai Xu, *The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang-Mills Theory*,
[arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), derives a mass gap from a list of hypotheses. One of them is
the identity (4.4) there: the curl of the first descendant of the gluino bilinear is a variation of a local field. The
[comparison of Xu's hypotheses with our
construction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1046) shows that
this identity fails if a free photon is added, and that for us it is equivalent to one number $\kappa$ being nonzero.
Here we prove $\kappa\ne0$.

Pins, as blob hashes:

- Symmetry `overlap_schedule_symmetry_dec26.md` 3d37f7dc1b91786a7556e9a66f32785911267f97
- Generation `overlap_schedule_generation_dec26.md` 702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1
- Short `overlap_schedule_short_distance_dec26.md` 405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2
- Columns `overlap_schedule_columns_dec26.md` 0af3494e8e99bbc22130965f8848da43fbe0af50
- Algebra `overlap_supercharge_algebra_dec25.md` 5d6e73239bb2937d3225e85794f27910c7446791

**Summary.**

- Let the vacuum energy of the older functional be zero. For almost every coupling in an interval the sequences can be
  chosen so (Symmetry, Proposition 1). Then the curl $C$ of the supercurrent is $\bar{\mathsf Q}_-B_*$ with a local
  field $B_*$ of dimension four, in the free limit a multiple of $\mathrm{tr}\,\bar F_{++}\bar F_{++}$ (Theorem 1).
  This is Xu (4.4), beside all separated words.
- The argument is that of Xu, App. A.4. There the short-distance expansion with powers, the comparison with running
  fields and the free leading term are assumptions. In our construction they follow from Generation and Symmetry. Two
  steps of the iteration are enough, and no field has to be subtracted within one factor.
- The only input on the interaction is the anomaly: $\bar r\ne0$. No coefficient of perturbation theory is needed.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic on all four axes.

## 1. Statement

**Fields.** Use $\omega=\omega_\infty$, $\mathcal V_{\bar w}$, $\mathcal N_{\bar w}$,
$\mathcal Q_{\bar w}=\mathcal V_{\bar w}/\mathcal N_{\bar w}$, words and the maps
$\mathsf Q_\alpha,\bar{\mathsf Q}_{\dot\alpha},D(u)$ of Symmetry §1. The number $e$ there is zero throughout. Write
$\partial_\nu V=-Ve_\nu$, so $\overline O(\partial_\nu V;g)=-\overline O(V;\partial_\nu g)$. Put
$\partial_{\alpha\dot\alpha}=\sum_\nu t^\nu_{\alpha\dot\alpha}\partial_\nu$ and
$$
   q=\bar{\mathsf Q}_-,\qquad q'=\bar{\mathsf Q}_+,\qquad p_\alpha=\partial_{\alpha+},\qquad d_\alpha=\partial_{\alpha-} .
$$
Let $\mathfrak c>0$ be the constant called $a$ in Symmetry (5). Then
$$
   q^2=q'^2=\{q,q'\}=\{\mathsf Q_1,\mathsf Q_2\}=0,\qquad \{q,\mathsf Q_\gamma\}=\mathfrak c\,d_\gamma,\qquad
   \{q',\mathsf Q_\gamma\}=\mathfrak c\,p_\gamma .                                                             \tag{1}
$$
There are complex linear functions $z_1,z_2,y_1,y_2$ on $\mathbb R^4$ with
$p_\alpha z_\beta=d_\alpha y_\beta=\delta_{\alpha\beta}$ and $p_\alpha y_\beta=d_\alpha z_\beta=0$. The square of the
length is a multiple of $s=z_1y_2-z_2y_1$, and $d_1p_2-d_2p_1$ is a multiple of the Laplacian.

$D$ is a representation of $\mathrm{Spin}(4)=\mathrm{SU}(2)_l\times\mathrm{SU}(2)_r$. Undotted indices belong to
$\mathrm{SU}(2)_l$ and dotted ones to $\mathrm{SU}(2)_r$. A lower dotted index $+$ or $-$ has the *right weight*
$\pm\frac12$. So $q$ and $q'$ commute with $\mathrm{SU}(2)_l$ and change the right weight by $-\frac12$ and
$+\frac12$. A vector is a *left scalar* if $\mathrm{SU}(2)_l$ fixes it.

**The descendant.** $\varphi$, $R$ and $\bar J$ are the classes of Algebra in $\mathcal Q$, carried over by Symmetry,
Theorem 1. By Algebra (13) $q\varphi=q'\varphi=0$. By the formula for $\bar{\mathsf q}\bar J$ in (33) there with the
indices $\dot\gamma=-$, $\dot\beta=\dot\alpha=+$
$$
   p_\beta\varphi=q\,\mathsf a_\beta,\qquad \mathsf a_\beta=\frac{3}{2\bar r\,\mathfrak c\,\epsilon_{-+}}\,\bar J_{\beta++} ,\qquad\qquad
   C:=p_1\mathsf a_2-p_2\mathsf a_1 .                                                                          \tag{2}
$$
This uses $\bar r\ne0$, Algebra, Theorem 3. $C\in\mathcal Q_{9/2}$ is a left scalar of right weight $\frac32$, and
$qC=0$.

**Theorem 1.** *Let $e=0$.*

* *(a) The left scalars of right weight $2$ in $\mathcal Q_4$ form a line $\mathbb CB$. There is no such vector in
  $\mathcal Q_3$.*
* *(b) $qB\ne0$.*
* *(c) There is exactly one multiple $B_*$ of $B$ with*
$$
         \boxed{\ C=\bar{\mathsf Q}_-B_*\ }\qquad\text{in }\mathcal Q_{9/2} .                                       \tag{3}
$$
*So $\omega(\overline O(C;g)W)=\omega(\overline O(\bar{\mathsf Q}_-B_*;g)W)$ for all $g$ and all words $W$ away from
$\operatorname{supp}g$.*

*Proof of (a), and of (c) from (b).* By Symmetry, Theorem 3 (c), $D$ on $\mathcal Q_{\bar w}$ is equivalent to the
natural representation on the free invariant polynomials modulo the free equations. So multiplicities can be counted
there, and the checker does this.

(a) Among the fields of dimension at most four only
$\mathrm{tr}\,\bar F_{(\dot\alpha\dot\beta}\bar F_{\dot\gamma\dot\delta)}$ contains a left scalar of right weight two,
once.

(c) The type $(0,\frac32)$ occurs once in $\mathcal Q_{7/2}$, in the free limit as
$\mathrm{tr}\,\bar\lambda_{(\dot\alpha}\bar F_{\dot\beta\dot\gamma)}$. Let $\chi$ be its vector of weight $\frac32$.
Then $q'\chi$ is a left scalar of weight two. It is not zero. Indeed the projections onto a type converge by Symmetry,
Theorem 3 (a) and (c), and the type occurs once. So the normalized free limit of $\chi$ is a multiple of
$\mathrm{tr}\,\bar\lambda_+\bar F_{++}$, and by (b) there that of $q'\chi$ is a nonzero multiple of
$\mathrm{tr}\,\bar F_{++}\bar F_{++}$. So we may take $B=q'\chi$. Let $\Sigma_\pm$ be the raising and lowering
operators of $\mathrm{SU}(2)_r$, with $[\Sigma_+,q]=q'$, $[\Sigma_-,q']=q$ and $[\Sigma_+,\Sigma_-]=2\Sigma_3$. Put
$$
   E=3\,q\chi-q'\Sigma_-\chi .
$$
$E$ has weight one, and $\Sigma_+E=3q'\chi-q'\Sigma_+\Sigma_-\chi=0$. So $E$ is a highest weight vector of type
$(0,1)$ in $\mathcal Q_4$. This type occurs once there. The vector $R^-:=p_1R_{2+}-p_2R_{1+}$ is of the same kind. By
Algebra (17) $q'R_{\beta+}=-\bar J_{\beta++}$, because $\epsilon_{++}=0$. So $q'R^-$ is a nonzero multiple of $C$. $C$
is not zero. Indeed by the proof of Symmetry, Theorem 3 (b), the normalized free limit of $\bar J_{\beta++}$ is a
nonzero multiple of $\mathrm{tr}\,\lambda_\beta\bar F_{++}$. The free equation $p_1\lambda_2=p_2\lambda_1$ shows that
$p_1\,\mathrm{tr}\,\lambda_2\bar F_{++}-p_2\,\mathrm{tr}\,\lambda_1\bar F_{++}$ is $C_0$ in (12) below, and
$C_0\notin\mathcal N^0$. Since $I_q^{-1}\mathcal N\to\mathcal N^0$, it follows that $C\ne0$. So $R^-\ne0$, and
$E=\kappa R^-$ with a number $\kappa$. Then
$$
   -3\,qB=3\,q'q\chi=q'E=\kappa\,q'R^- ,                                                                        \tag{4}
$$
a multiple of $\kappa C$ with a nonzero factor. By (b) $\kappa\ne0$. This gives $B_*$, and it is unique, since
$qB\ne0$. $\square$

It remains to show (b). We assume $qB=0$ and derive a contradiction. The idea is this. Surround $\varphi(y)$ by a thin
shell that carries the descendants $\mathsf Q_\gamma B$. If $qB=0$, the shell is closed under $q$. By (2) the
derivative $p_i\varphi$ is a variation. So the shell integral can be written as a variation up to small terms, and by
(a) it vanishes. But its free limit is $C_0\ne0$.

## 2. Two thin fields

We use the notation of Generation §§2-6 and Symmetry §§3-5: interior levels $q$, the numbers $P_q$, $R$,
$\epsilon=\frac1{100}$, the profiles $\varphi_z(x)=\varphi((x-z)/a_q)$, the fields
$O(d,\varphi)_z=O^{[q]}(E_qd;\varphi_z)$ for $d\in V_{\le\varpi}$, and $\operatorname{cov}_W$. Put $M=a_0/a_q$ and
$a_0=1$. Then $P_q^C\le M^\epsilon$ and $P_q^C\le R^\epsilon$ for each fixed $C$, and $R\to\infty$, by (2) of
Generation. The letter $q$ for the level occurs only as an index. The words $W$ are as in Symmetry §3.

**Lemma 1.** *Let $w_1^0,w_2^0\in\{3,\frac72\}$ be the lowest dimensions in the parities of two labels, and let
$\varpi$, $\bar w_1$, $\bar w_2$ be dimensions in the parities of the pair and of the labels with*
$$
      \varpi+1\le w_1^0+w_2^0,\qquad \bar w_1,\bar w_2\le\varpi+1 .                                             \tag{5}
$$
*Let $h$, $\theta$ be from finite lists of functions in $C_c^\infty$ such that each $\operatorname{supp}h$ is disjoint
from each $\operatorname{supp}\theta$, and let $\int\psi=1$. For large interior $q$ there are bilinear maps
$(c_1,c_2)\mapsto d_{12}\in V_{\le\varpi}$ for $c_i\in V_{\le\bar w_i}$, independent of $z$ and $W$, with*
$$
 \begin{aligned}
  \Big|\operatorname{cov}_W\!\big(\overline O(c_1,h)_z,\overline O(c_2,\theta)_z\big)-\omega\big(\overline O(d_{12},\psi)_zW\big)\Big|
       &\le C\,|c_1||c_2|\,M^{-(\varpi+1)+5\epsilon},\\
  \big|d_{12}-\mu_\psi^{-1}(\tau^0_{12})_{\le\varpi}\big|&\le P_q^CR^{-1/2}|c_1||c_2| ,\qquad |d_{12}|\le P_q^C|c_1||c_2| .
 \end{aligned}                                                                                                   \tag{6}
$$
*Here $\tau^0_{12}$ is the free coefficient of Generation §4: the sum over the graphs with at least one line between
the two Wick polynomials $\Phi(c_1;h)$, $\Phi(c_2;\theta)$ and no line inside one of them, with the remaining letters
expanded in Taylor series at $0$.*

*Proof.* This is Lemma 2 of Symmetry with nothing subtracted from the second label. The arrays of a single label have
no readings below $w_i^0$. By the last line of the proof of Lemma 1 of Generation they are at most
$P_q^CM_{s,q}^{-w_i^0+\epsilon}$ for $s\le q$. Put $\theta_*=\varpi+1-3\epsilon$. By (5) the products of the two
arrays in (4) of Generation are at most $P_q^CM_{s,q}^{-\theta_*-\epsilon}$. So Lemma 3 there gives exactly one
$d_{12}$ for which $\ell_\varpi$ vanishes on the arrays of the pair minus those of $O(d_{12},\psi)$. It gives the last
two bounds of (6), since $P_q^CR^{\varpi-\theta_*}\le P_q^CR^{-1/2}$. $d_{12}$ is bilinear, because $\ell_\varpi$ is
linear. By Lemma 1 there the arrays of the difference are at most $P_q^CM_{s,q}^{-\theta_*}$.

The proof of Proposition 1 of Generation uses these bounds for $s\le q$, the inequality (15) there, which holds with
$\theta_i=w_i^0-\epsilon$, and Lemma 1 of Short for $s\ge q$. For the weight (18) there it needs
$\max(\bar w_i-4,0)+\frac12\le\varpi+\frac12$, and this follows from (5). The passage to centered fields, the number
$N_{12}$, the limits of the vectors in the regulators and the other centers $z$ are as in Lemma 2 of Symmetry.
$\square$

**The change of units.** $I_q$ is the map of Symmetry, Theorem 3: $O(I_qV;f)=O^{[q]}(E_qV;f)$. By (8) of Columns and
by Lemma 3 (a) of Symmetry
$$
   |I_q^{-1}V|\le M^{\bar w-4+2\epsilon}\,|V|\quad(V\in\mathcal V_{\bar w}),\qquad
   |(I_qV)_{w,\beta}|\le M^{4-w-|\beta|+2\epsilon}\,|V| .                                                        \tag{7}
$$
The second bound is for the component of $I_qV$ in $V_w$ on the derivative $\partial^\beta$ of the profile. Lemma 3
(a) treats the components $(w',0)$ of $V$. A component $(w',\delta)$ stands on $a_q^{|\delta|}\partial^\delta f$, and
this gives the missing factor $M^{-|\delta|}$. In $\mathcal Q$ choose the representatives of $I_q^{-1}V$ in a fixed
complement of $\mathcal N^0$, as in Symmetry §8.

**Lemma 2.** *Let (5) hold, let $V_i\in\mathcal V_{\bar w_i}$ be fixed, let $h,\theta$ be as in Lemma 1, and
$g\in C_c^\infty(\mathbb R^4)$. Put*
$$
     T_q(g)=a_q^{-4}\int\mathrm dz\ \overline O(V_1;h_z)\,\overline O(V_2;\theta_zg),\qquad n=\bar w_1+\bar w_2-4 .
$$
*(a) There are $D_q\in\mathcal V_\varpi$, independent of $g$ and $W$, with*
$$
    \operatorname{cov}_W(T_q(g))=\omega\big(\overline O(D_q;g)W\big)+O\big(C_{g,W}M^{n-\varpi-1+C\epsilon}\big),\qquad
    |(D_q)_{w,\beta}|\le C\,M^{n-w-|\beta|+C\epsilon} .                                                           \tag{8}
$$
*(b) Let $\varpi=\frac92$ and $\bar w_1,\bar w_2\le\frac92$. Suppose that $I_q^{-1}V_1=b_q(u_1+o(1))$ and
$I_q^{-1}V_2=f_q(u_2+o(1))$ with numbers $b_q,f_q$ and fixed $u_i$. Then one can take $D_q=b_qf_q\,I_qv_q$ with
$v_q\in\mathcal V_{9/2}$ and $v_q\to v^0$. Here $v^0$ is the part of dimension at most $\frac92$, counted with the
derivatives of $g$, in the expansion of*
$$
        \int\mathrm dz\ \Phi(u_1;h(\cdot-z))\,\Phi(u_2;\theta(\cdot-z)g)\Big|_{\text{at least one line between the factors}} .     \tag{9}
$$

*Proof.* (a) This is the part *Thin products* and the term $\mathsf A$ of Symmetry §5. Write
$\overline O(V_1;h_z)=\overline O^{[q]}(E_qI_q^{-1}V_1;h_z)$, and expand
$\theta_z(y)g(y)=\sum_{|\gamma|\le m}a_q^{|\gamma|}\partial^\gamma g(z)\,\theta^\gamma_z(y)+\dots$ with
$\theta^\gamma(y)=y^\gamma\theta(y)/\gamma!$. The components of $E_qI_q^{-1}V_i$ on derivatives of the profiles are
labels $O(c,\partial^\delta h)_z$ and $O(c,\partial^\delta\theta^\gamma)_z$. Their vectors are at most
$M^{\bar w_i-4+2\epsilon}$ by (7). Apply (6). The integral over $z$ costs $a_q^{-4}$. So the error is
$M^{4+(\bar w_1-4)+(\bar w_2-4)-(\varpi+1)+C\epsilon}$. The remainder of the Taylor sum is smaller than each power, if
$m$ is chosen after $W$, as in Symmetry before (15). Lemma 3 (b) there turns the integrals of
$\overline O(d_{12},\psi)_z$ into fields on $\partial^\beta g$. This gives the bound in (8). The components with
$w+|\beta|\ge\varpi+1$ belong to the error. So $D_q$ does not depend on $m$.

(b) Choose $\psi$ with $\int y^\kappa\psi\,\mathrm dy=0$ for $1\le|\kappa|\le4$. Then for each $d$
$$
    a_q^{-4}\int\mathrm dz\,a_q^{|\gamma|}\partial^\gamma g(z)\,\overline O(d,\psi)_z
           =\overline O^{[q]}\big(E_qd;a_q^{|\gamma|}\partial^\gamma g\big)+O(M^{-3})\,|d| .                    \tag{10}
$$
For $\gamma=0$ use Lemma 1 with $\varpi=\frac92$. For $|\gamma|=1$ use it with $\varpi=\frac72$ in place of $\frac92$.
The conditions (5) hold, and the factor $a_q$ makes up for the weaker error. The terms with $|\gamma|\ge2$ have
$w+|\beta|\ge\frac72+2$, so they belong to the error. What is left is
$b_qf_q\,\overline O^{[q]}(E_qv_q;g)=b_qf_q\,\overline O(I_qv_q;g)$ with $v_q\in\mathcal V_{9/2}$: the components
$(w,0)$, $w\le\frac92$, and $(\frac72,\gamma)$, $|\gamma|=1$. By (6) $v_q$ converges to the same expression with the
free coefficients. By the choice of $\psi$ one has $\mu_\psi=1$ in (8) of Generation. So this is the expansion of (9)
at $z$ through the total dimension $\frac92$. $\square$

In (b) the use of $\varpi=\frac72$ for $|\gamma|=1$ matters. A thin field of dimension $\frac92$ on $a_q\partial g$
has a component of dimension $\frac72$ at a fixed scale, and this is not smaller than the terms that we keep.

## 3. The identity for the shell

Let $\chi,\theta\in C_c^\infty(\mathbb R^4)$ be radial, $\chi=1$ on $|x|\le2$, $\operatorname{supp}\chi$ in $|x|\le3$,
$\operatorname{supp}\theta$ in $|x|\le1$ and $\int\theta=1$. ($\chi$ is no longer the field of §1.) Fix $i\in\{1,2\}$
and write $(x-y)_i=z_i(x)-z_i(y)$. For $m\ge0$ and $g\in C_c^\infty$ put
$$
 \begin{aligned}
  \mathcal A_m(g)&=a_q^{-4}\!\int\!\mathrm dz\!\int\!\!\int\!\mathrm dx\,\mathrm dy\ \theta_z(y)g(y)\,(x-y)_i^m\,
       \big[(d_1\chi_z)\,\mathsf Q_2B-(d_2\chi_z)\,\mathsf Q_1B\big]\,(x)\ \varphi(y),\\
  \mathcal U_m(g)&=a_q^{-4}\!\int\!\mathrm dz\!\int\!\!\int\!\mathrm dx\,\mathrm dy\ \theta_z(y)g(y)\,(x-y)_i^m\,
       \Big\{-\big[(d_1\chi_z)\,\mathsf Q_2B-(d_2\chi_z)\,\mathsf Q_1B\big]\,(x)\,\mathsf a_i(y)
         +\tfrac1{\mathfrak c}\,(p_i\chi_z)(x)\,(\mathsf Q_1\mathsf Q_2B)(x)\,\varphi(y)\Big\} .
 \end{aligned}
$$
Here $V(x)$ stands for the field $\overline O(V;\cdot)$. Expand $(x-y)_i^m$ in powers of $(x-z)_i$ and $(y-z)_i$. So
$\mathcal A_m$ and $\mathcal U_m$ are finite sums of terms $a_q^{m-1}T_q(g)$ as in Lemma 2. The supports of the two
factors are disjoint, since $d_\gamma\chi$ and $p_i\chi$ vanish for $|x|\le2$. $q$ acts on a product by the graded
product rule.

**Lemma 3.** *If $qB=0$, then beside all words $m\,\mathcal A_{m-1}(g)=\mathcal A_m(p_ig)+q\,\mathcal U_m(g)$ for
$m\ge1$. Hence*
$$
     \mathcal A_0(g)=\tfrac12\,\mathcal A_2(p_i^2g)+q\,\big(\mathcal U_1(g)+\tfrac12\,\mathcal U_2(p_ig)\big) .     \tag{11}
$$

*Proof.* Put $K=(d_1\chi_z)\mathsf Q_2B-(d_2\chi_z)\mathsf Q_1B$. In $\mathcal A_{m-1}$ use that $m(x-y)_i^{m-1}$ is
$-p_i$ of $(x-y)_i^m$ in the variable $y$, and integrate by parts in $y$. This gives three terms.

* The derivative on $g$ gives $\mathcal A_m(p_ig)$.
* The derivative on $\varphi$ gives $K(x)\,p_i\varphi(y)=K\,q\mathsf a_i=-q(K\mathsf a_i)+(qK)\mathsf a_i$. Since
  $qB=0$, $q\mathsf Q_\gamma B=\mathfrak c\,d_\gamma B$. The term with $qK$ is zero after an integration by parts in
  $x$, because $d_1d_2\chi_z-d_2d_1\chi_z=0$ and $d_\gamma(x-y)_i=0$.
* The derivative on $\theta_z$ is $-p_i$ of $\theta_z$ in the variable $z$. Integrate by parts in $z$. Then $\chi_z$
  is replaced by $-p_i\chi_z$ in $K$. Integrate by parts in $x$. This gives
  $(p_i\chi_z)(d_1\mathsf Q_2B-d_2\mathsf Q_1B)\varphi$. By (1) and $qB=0$
  $q\mathsf Q_1\mathsf Q_2B=\mathfrak c(d_1\mathsf Q_2B-d_2\mathsf Q_1B)$, and $q\varphi=0$.

For (11) use $m=1$, and then $m=2$ with $p_ig$ in place of $g$. All profiles are smooth, and the values of words are
continuous in them, so the integrals can be exchanged with $\omega$. $\square$

In the free theory $qB=0$ holds, but $p_i\varphi$ is not a variation. This is the only place where the interaction
enters.

## 4. The free limit of the shell

**Lemma 4.** *Let $B^0=\mathrm{tr}\,\bar F_{++}\bar F_{++}$, $\varphi^0=\mathrm{tr}\,\lambda^\alpha\lambda_\alpha$,
and let $\mathsf Q^0_\gamma$ be the free maps of Symmetry (6). For $u_1=\mathsf Q_2^0B^0$, $h=d_1\chi$, minus the same
with $1$ and $2$ exchanged, and $u_2=\varphi^0$, the vector $v^0$ of Lemma 2 (b) is modulo $\mathcal N^0$ a nonzero
multiple of*
$$
                C_0=\mathrm{tr}\,\big(\lambda_2\,p_1\bar F_{++}-\lambda_1\,p_2\bar F_{++}\big)\ \notin\ \mathcal N^0 .     \tag{12}
$$

*Proof.* If $u_1$ or $u_2$ is changed by an element of $\mathcal N^0$, the change of (9) vanishes order by order
modulo $\mathcal N^0$, because the supports are separated and the lines satisfy the free equations. So any
representatives can be used. $\mathsf Q^0_\gamma B^0$ is a nonzero multiple of
$\mathrm{tr}\,\bar F_{++}\,p_\gamma\bar\lambda_+$. The only possible line to $\varphi^0$ joins $\bar\lambda_+$ and one
$\lambda$. The contraction of $\bar\lambda_+(x)$ with $\lambda_\alpha(y)$ is a nonzero multiple of $p_\alpha s^{-1}$
at $x-y$. The integral over $z$ replaces $\chi$ by $\tilde\chi(x-y)$ with
$\tilde\chi(u)=\int\theta(v)\chi(u+v)\,\mathrm dv$. This is radial, and it is one near zero. So (9) is a nonzero
multiple of
$$
   \int\mathrm dy\,g(y)\int\mathrm du\ \sum_{\gamma,\delta}\epsilon^{\gamma\delta}(d_\gamma\tilde\chi)(u)\,(p_\delta p_\alpha s^{-1})(u)\
          \mathrm{tr}\,\lambda^\alpha(y)\,\bar F_{++}(y+u) .
$$
Expand $\bar F_{++}(y+u)$ at $y$. The dimension of $\mathrm{tr}\,\lambda\bar F$ is $\frac72$, so only the orders zero
and one are needed. Order zero is odd in $u$ and vanishes. For order one
$$
   \int\mathrm du\ \sum\epsilon^{\gamma\delta}(d_\gamma\tilde\chi)(p_\delta p_\alpha s^{-1})\,z_\beta=c_1\,\delta_{\alpha\beta},\qquad
   \int\mathrm du\ \sum\epsilon^{\gamma\delta}(d_\gamma\tilde\chi)(p_\delta p_\alpha s^{-1})\,y_\beta=0,\qquad c_1\ne0 .    \tag{13}
$$
Indeed $d_\gamma\tilde\chi=\tilde\chi'(s)\,d_\gamma s$. The integrands are $\tilde\chi'(s)$ times functions of degree
$-2$. So the integrals are $\int_0^\infty\tilde\chi'(s)\,\mathrm ds=-1$ times averages over the sphere, up to a common
nonzero factor. The averages are exact rational numbers, and the checker computes them: $-\delta_{\alpha\beta}$ and
zero. So $v^0$ is a nonzero multiple of $\mathrm{tr}\,\lambda^\alpha p_\alpha\bar F_{++}$, which is $C_0$ up to a
sign.

The amplitude of $C_0$ for a mode of $\lambda$ with the spinors $(u,\bar u)$ and a mode of $\bar F$ with $(w,\bar w)$
is $\pm(u_1w_2-u_2w_1)\,\bar w_+^3$. It is not zero, so $C_0\notin\mathcal N^0$. $\square$

## 5. Proof of Theorem 1 (b)

Suppose $qB=0$. The letters $C$ in exponents and bounds are constants.

**Step 1: the shell is a variation.** *There are $\alpha_q\in\mathcal Q_{9/2}$ and $P^\flat_q\in\mathcal Q_4$ with*
$$
    \operatorname{cov}_W(\mathcal A_0(g))=\omega\big(\overline O(\alpha_q;g)W\big)+O(C_{g,W}M^{-1+C\epsilon}),\qquad
    |\alpha_q-q\,P^\flat_q|\le C\,M^{-1+C\epsilon} .                                                             \tag{14}
$$
All pairs satisfy (5):

| Product | $\bar w_1$ | $\bar w_2$ | $\varpi$ | $w_1^0+w_2^0$ | $n$ |
|---|---|---|---|---|---|
| $\mathsf Q_\gamma B\cdot\varphi$ in $\mathcal A_m$ | $\frac92$ | $3$ | $\frac92$ | $\frac{13}2$ | $\frac72$ |
| $\mathsf Q_\gamma B\cdot\mathsf a_i$ in $\mathcal U_m$ | $\frac92$ | $\frac72$ | $4$ | $7$ | $4$ |
| $\mathsf Q_1\mathsf Q_2B\cdot\varphi$ in $\mathcal U_m$ | $5$ | $3$ | $4$ | $6$ | $4$ |

With the factor $a_q^{m-1}$ Lemma 2 (a) gives the following.

* $\mathcal A_0$: the error is $M^{1+\frac72-\frac{11}2}=M^{-1}$, up to $M^{C\epsilon}$. This defines $\alpha_q$.
* $\mathcal A_2$: the error is $M^{-3}$. A component $(w,\beta)$ is at most $M^{-1+\frac72-w-|\beta|}\le M^{-1}$,
  since $w\ge\frac72$. So $\operatorname{cov}_W(\mathcal A_2(p_i^2g))=O(M^{-1+C\epsilon})$.
* $\mathcal U_m$, $m=1,2$: the error is $M^{-m}$. A component $(w,\beta)$ is at most $M^{5-m-w-|\beta|}$. So
  $\mathcal U_1(g)$ gives an element of $\mathcal Q_4$. For $\mathcal U_2$ the components with $w+|\beta|=4$ belong to
  the error, and $\mathcal U_2(p_ig)$ gives an element of $\mathcal Q_3$ on $p_ig$, which is an element of
  $\mathcal Q_4$ on $g$.

Let $\mathcal U=\mathcal U_1(g)+\frac12\mathcal U_2(p_ig)$, and let $P^\flat_q\in\mathcal Q_4$ be its vector. Let $qW$
be the graded sum of $q$ on the factors of $W$. It is a sum of words, and $\omega(qW)=0$ by Symmetry (3). $\mathcal U$
is even. By the same equation
$$
   \omega\big((q\,\mathcal U)W\big)=-\omega(\mathcal U\,qW)=-\omega\big(\overline O(P^\flat_q;g)\,qW\big)+O(M^{-1+C\epsilon})
          =\omega\big(\overline O(q\,P^\flat_q;g)W\big)+O(M^{-1+C\epsilon}) .
$$
$\omega(q\,\mathcal U)=0$ too. With (11) this gives
$\omega(\overline O(\alpha_q-qP^\flat_q;g)W)=O(C_{g,W}M^{-1+C\epsilon})$. Finitely many pairs $(g_j,W_j)$ separate the
points of $\mathcal Q_{9/2}$, as in Symmetry §5. This proves (14).

**Step 2: rotations.** Let $\Pi_w$ be the projection of $\mathcal Q_{\bar w}$ onto the left scalars of right weight
$w$, that is the average of $D(u)$ over $\mathrm{SU}(2)_l\times\mathrm U(1)_r$ with the character of weight $w$ of the
second factor. $q$ commutes with $\mathrm{SU}(2)_l$ and lowers the right weight by $\frac12$. So
$\Pi_{3/2}\,q=q\,\Pi_2$. By (a) of the theorem $\Pi_2P^\flat_q$ is a multiple of $B$, and $qB=0$. So
$$
       |\Pi_{3/2}\,\alpha_q|\le C\,M^{-1+C\epsilon} .                                                            \tag{15}
$$

**Step 3: a lower bound.** By Symmetry, Theorem 3 (a) and (c), $I_q^{-1}\Pi_wI_q$ tends to the projection $\Pi_w^0$ in
the free theory.

*The field $B$.* $\Pi_2B=B$, and $\Pi^0_2$ on $\mathcal V_4/\mathcal N^0$ has the image $\mathbb CB^0$. So
$I_q^{-1}B=b_q(B^0+o(1))$. Apply $\Pi_2I_q$. The components of $I_q(\cdot)$ of total weight at most three lie in
$\mathcal Q_3$, where $\Pi_2=0$ by (a). The others are at most $M^{2\epsilon}$ by (7). So
$|B|\le C|b_q|M^{2\epsilon}$.

*The field $\varphi$.* It is a scalar in $\mathcal Q_3$ with $q\varphi=q'\varphi=0$. By Symmetry, Theorem 3 (b), each
limit point of $I_q^{-1}\varphi/|I_q^{-1}\varphi|$ is a free scalar of dimension three that is annihilated by
$\bar{\mathsf Q}^0$. So it is a multiple of $\varphi^0$, and $I_q^{-1}\varphi=f_q(\varphi^0+o(1))$. By (7)
$|\varphi|\le C|f_q|M^{1+2\epsilon}$. Hence
$$
       |b_q|\ge c\,M^{-2\epsilon},\qquad |f_q|\ge c\,M^{-1-2\epsilon},\qquad c>0 .                                  \tag{16}
$$

*The descendants.* By Symmetry, Theorem 3 (b),
$I_q^{-1}\mathsf Q_\gamma B=a_q^{-1/2}e^{\mathrm i\vartheta_q}b_q\,(\mathsf Q^0_\gamma B^0+o(1))$.

*The shell.* $\mathcal A_0$ is $a_q^{-1}$ times two terms as in Lemma 2 (b), with $h=d_1\chi$ and $h=d_2\chi$. So with
Lemma 4, up to the error in (14),
$$
     \alpha_q=\lambda_q\,I_qv_q,\qquad \lambda_q=a_q^{-1}\,a_q^{-1/2}\,e^{\mathrm i\vartheta_q}\,b_q\,f_q,\qquad
     v_q\to c_2C_0\ \text{ modulo }\mathcal N^0,\quad c_2\ne0 .                                                   \tag{17}
$$
$C_0$ is a left scalar of right weight $\frac32$. So $\Pi_{3/2}\alpha_q=\lambda_qI_qv'_q$ with
$v'_q=I_q^{-1}\Pi_{3/2}I_qv_q\to c_2C_0$. Since $C_0\notin\mathcal N^0$ and $I_q^{-1}\mathcal N\to\mathcal N^0$, the
class of $v'_q$ modulo $I_q^{-1}\mathcal N$ has a norm of at least $c>0$ for large $q$. By (7) with $\bar w=\frac92$
the class of $I_qv'_q$ in $\mathcal Q_{9/2}$ has a norm of at least $c\,M^{-\frac12-2\epsilon}$. With (16) and
$a_q=M^{-1}$
$$
     |\Pi_{3/2}\,\alpha_q|\ \ge\ c\,M^{1+\frac12}\cdot M^{-2\epsilon}\cdot M^{-1-2\epsilon}\cdot M^{-\frac12-2\epsilon}-C\,M^{-1+C\epsilon}
                \ \ge\ \tfrac c2\,M^{-6\epsilon} .                                                               \tag{18}
$$

The numbers $C$ in the exponents of Step 1 are at most $9$: $5$ from (6), and $2$ for each of the two labels from (7).
For the components it is $4$ from the labels, one from $|d_{12}|$ and two from Lemma 3 of Symmetry. Since
$\epsilon=\frac1{100}$, (15) is at most $CM^{-91/100}$, and (18) is at least $cM^{-6/100}$. This is a contradiction
for large $M$. So $qB\ne0$. $\square$

## 6. What this gives and what it does not

* **Xu's list.** (4.4) is now a theorem in our construction for all separated words, under the hypotheses above. With
  Algebra all three local identities (4.3), (4.4) of Xu hold, with $S=\varphi$ and $c_X\ne0$.
* **Where one simple color group is used.** With an additional free U(1) multiplet the curl of the total current is
  not a variation. The proof stops at three places. The letters of U(1) are gauge invariant themselves, with the
  dimensions $\frac32$ and $2$, so (5) fails. In Step 2 there are two left scalars of right weight two. And the types
  $(0,\frac32)$ in $\mathcal Q_{7/2}$ and $(0,1)$ in $\mathcal Q_4$ occur twice, so (4) does not follow.
* **$\kappa$.** (4) and (b) show $\kappa\ne0$. The value is not computed. In the free limit it is zero, and one
  expects $\kappa=\kappa_1\beta^{-1}(1+o(1))$ for fields normalized at a scale with the inverse coupling $\beta$.
* **Mirror image.** The reflection of one axis gives the same statement for $\bar\varphi$ and $\mathsf Q$.
* **Not shown.** The chiral ring relation (4.6), the condensate, the reflected test (D.6) and the local von Neumann
  algebras of Xu are open. Nothing is said on coinciding arguments. No mass gap follows from this note.

## 7. Finite check

    python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_curl_identity_dec27.py

[The checker](check_overlap_curl_identity_dec27.py) works with exact numbers. It tests

* Lemma 3 for $m\le6$ and (11), in a normal form for bilocal integrals modulo integration by parts in $x$, $y$ and
  $z$, with a control of the sign, and the additional terms that appear if $qB\ne0$;
* (13), by exact averages over the sphere, and that $d_1p_2-d_2p_1$ annihilates $s^{-1}$;
* the multiplicities in §1 by characters: one left scalar of weight two through dimension four, none through dimension
  three, the types $(0,\frac32)$ in dimension $\frac72$ and $(0,1)$ and $(0,2)$ in dimension four once each. The total
  numbers $6$, $24$ and $69$ of free fields of dimension $3$, $\frac72$ and $4$ agree with Short and Algebra. With an
  additional U(1) multiplet the multiplicities are two, as said in §6;
* that $E$ is a highest weight vector, and (4), in the exterior algebra of $q,q'$ over the spin $\frac32$ of $\chi$;
* the amplitude of $C_0$, and that $p_i\varphi^0$ is not a variation in the free theory;
* (5) for the three products and for $\varpi=\frac72$ in Lemma 2 (b), and the powers of $M$ in §§2 and 5, computed
  from (6), (7) and Lemma 3 of Symmetry.

It tests no estimate of the packets and no statement on the interacting theory.

## 8. Review

A separate agent of the same model family as the author read the note against the cited parts of the five pinned
notes. It shares blind spots with the author. It found no wrong step and no gap, given those notes. It verified Lemma
3 with plane waves and arbitrary polynomial kernels, (13) by numerical integration with a smooth cutoff, the
multiplicities with its own code, and the powers of $M$ by hand. It tried the free theory, the theory with an
additional U(1) multiplet and other fields annihilated by $q$ as counterexamples, and the proof gave nothing false.
Its corrections are made: the reasons why the proof stops for U(1), the reasons for $C\ne0$ and $q'\chi\ne0$, the
second bound in (7) for components on derivatives, the weighted average in Step 2, the choice of representatives in
Lemma 4, the wording on the choice of the sequences, and three comparisons of the checker that could not fail or were
not tied to the estimates. The changes were not read again.

This supports no grade. A reading by another model family is asked for, above all of Lemma 1, Lemma 2 (b) and Step 3
of §5.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
