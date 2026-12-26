# Smooth separated products, and the sign of the vacuum energy density

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D10.2, D12, E14.2 and F01.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **d5dc583752c14b0f4950823b161ec7f42333e421**. Use
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the step note](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[the note on translations](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
[the charges note](overlap_physical_charges_dec25.md),
blob **3748d6370edb846beba2f360eb611057151418b2**, and
[the energy note](overlap_energy_bounds_dec25.md),
blob **e5ce1550d18b6510a95680b5c2920a2690c8e831**.

The algebra note leaves one number open. The flux of $\bar J_{\dot\alpha}$ around one $J_{\mu\alpha}$
has the mean $m\,t^\mu_{\alpha\dot\alpha}$, by (23) there. With the normalization
$\{\mathsf q,\bar{\mathsf q}\}=a\,\partial$, $a>0$, the number
$$
                                     e=-\frac ma                                                    \tag{1}
$$
is formally the energy density of the vacuum, in the additive normalization that is fixed by
supersymmetry (see the end of §5). This note proves

* that all separated products of the fields of the multiplet are **smooth** functions of the
  positions, with bounds on all derivatives by powers of the smallest distance (Theorem 1);
* that $e\ge0$ (Theorem 2);
* that $H$ has no gap on the odd states if $e\neq0$ (Theorem 3).

In a theory with full rotation invariance the second statement follows from the spectral
representation. Rotation invariance of $\omega_\infty$ is not known. We use reflection positivity at the planes orthogonal to one axis only. Then a part of the flux can
leave through the sides, and our argument needs regularity of the two-point function *across* the
plane of reflection, of an order larger than one. Theorem 1 supplies it. It follows from the local translations: a derivative of a field is a flux
of $\Theta$ through a surface at a distance of order one, so it costs one more field and no power of a
small scale.

We do **not** show $e=0$. The result is conditional on the packets cited and on their November
inputs. Spin is antiperiodic on all four axes. No grade is changed here.

## 1. Fields and local translations

**Fields.** $\mathfrak M$ is the set of the components of
$\varphi,\Lambda,F,\bar\varphi,\bar\Lambda,\bar F,R,J,\bar J,\Theta$ of the algebra note. All have
mean zero, and the dimension of $O_i$ is $w_i\in\{3,\frac72,4\}$.

**Translations.** Let $O\in\mathfrak M$ and $g\in C_c^\infty$, let $f\in C_c^\infty$ be one near
$\operatorname{supp}g$, and let $W$ be a word separated from $\operatorname{supp}f$. Then
$$
      \omega_\infty\big(O(\partial_\nu g)\,W\big)=-\sum_\mu\omega_\infty\big(\Theta_{\mu\nu}(\partial_\mu f)\,O(g)\,W\big).      \tag{2}
$$
Indeed the flux of $\Theta_{\mu\nu}$ is $a^{-1}\mathsf D_\nu$ by (19) of the algebra note, since
improvements have no flux, and $\mathsf D_\nu=a\,\partial_\nu$ on $\mathfrak M$ by Theorem 4
there. These are equations of classes, so for $\omega^{\rm c}$. In $\omega_\infty$ there could be
in addition the number $\omega_\infty(\Theta_{\mu\nu}(\partial_\mu f)O(g))$. By charge, inversion
and the signed permutations it is zero unless $O=R$, and for $R$ it is zero by (37a) and (23b)
there.

All factors on the right of (2) have disjoint supports. So (2) can be applied again to $O(g)$ if
$g$ is a derivative, with $\Theta_{\mu\nu}(\partial_\mu f)$ as a part of $W$. For functions
$f_1,\dots,f_K$ such that $f_K=1$ near $\operatorname{supp}g$ and $f_{j}=1$ near
$\operatorname{supp}f_{j+1}$
$$
   \omega_\infty\big(O(\partial_\nu^Kg)\,W\big)
     =(-1)^K\sum_{\mu_1,\dots,\mu_K}\omega_\infty\Big(\prod_{j=1}^K\Theta_{\mu_j\nu}(\partial_{\mu_j}f_j)\,O(g)\,W\Big).         \tag{3}
$$

## 2. Labels that are finer than their distance

We use the notation of the short-distance note: levels $s$, $a_s=a_0L^{-s}$, the scale polynomials
$p_q$, the evaluated arrays $A_s(I)$ and scalars $W_s(I)$ of a set $I$ of labels, the total norm
$|\cdot|_1$, which is the sum over all roots, and $E_s=c_1L^{19(s-q)/20}/b_q$. There all labels
have the scale $a_q$ of their mutual distance. Here they may be finer.

**Labels.** Fix $k$, $\delta_1>0$ and a cell with margin $\delta_0$ as in the volume note. Let
$q\ge s_0$, where $s_0$ depends on $k,\delta_0$ and the packets only. It is the number of the
proof of Theorem 2 of the short-distance note, increased as stated after (7). The label
$i\in\{1,\dots,k\}$ is a field $O_i^{[q_i]}$ of one of the three kinds, normalized at a level
$q_i\ge q$, with a vector $|v_i|\le1$ and the profile $f_i((x-z_i)/a_{q_i})$, where $f_i$ has norm
at most one in $C^5$ and support in $|x|\le1$. The supports lie in the cell at distance at least
$\delta_0$ from the faces, and their mutual distances are at least $2\delta_1a_q$. Put $n_i=q_i-q$
and, for a fixed $\delta\in(0,\frac1{20k})$,
$$
          \lambda_i=L^{-\frac{29}{10}n_i},\qquad P_i=C_\delta\,p_q\,L^{\delta n_i},\qquad
          c(I)=\prod_{i\in I}P_i\lambda_i .                                                          \tag{4}
$$

**Lemma 1.** *There is $K_0\le C(1+\log\log x_q)$ such that, uniformly in the cutoff $N$, the period,
the $q_i$ and the $z_i$,*

* *(a) $|A_s(\{i\})|_1\le P_i\lambda_iL^{5(s-q)}$ for $s\ge q$, and
  $|A_s(\{i\})|_1\le P_i\lambda_iL^{-\frac{29}{10}(q-s)}$ for $s<q$;*
* *(b) for $|I|\ge2$ and $s\ge q$ one has $|A_s(I)|_1+|W_s(I)|_1\le p_q\,c(I)$, with the additional
  factor $e^{-E_s}$ if $s\ge q+K_0$;*
* *(c) for $|I|\ge2$ and $s<q$ one has
  $|A_s(I)|_1+|W_s(I)|_1\le p_q\,c(I)\,L^{-\frac{29}{10}(q-s)}$.*

*Proof.* (a) Apply Lemma 1 (a) of the short-distance note at the level $q_i$. For $s\ge q_i$ the
supremum over the roots is at most $p_{q_i}L^{\delta(s-q_i)}$ and at most $CL^{4(s-q_i)}$ roots
contribute. By (1) there $p_{q_i}\le C_\delta p_qL^{\delta n_i}$. So the total norm is at most
$P_iL^{(4+\delta)(s-q_i)}$, up to a constant, and this is less than the bound stated, because
$\lambda_iL^{5(s-q)}=L^{\frac{21}{10}n_i+5(s-q_i)}$. Below $q_i$ one label obeys the linear
recursion $|A_s|_1\le\frac12L^{-29/10}|A_{s+1}|_1$ of (c) there. This gives
$\lambda_iL^{\frac{29}{10}(s-q)}$, also for $s<q$.

(b) and (c). For $|I|\ge2$ the input at the level $N$ is zero, and no local subtraction occurs. The
recursion in the total norm is
$$
   |A_s(I)|_1+|W_s(I)|_1\le\tfrac12L^{-\frac{29}{10}}|A_{s+1}(I)|_1
          +\sum_{\{I_j\},\,m\ge2}p_s^{m}\prod_{j=1}^m|A_{s+1}(I_j)|_1 ,                                  \tag{5}
$$
by the proof of (c) there. It holds at all levels, since a supremum is at most the sum. For
$s\ge q$ a nonzero entry has descendants in two supports at a distance of at least $2\delta_1a_q$.
So its cover is at least $4E_s$ and one gains $e^{-8E_s}$, as in (b) there. The scales of the
profiles do not enter here. Let $s\ge q+K_0$ and assume (b) at $s+1$ and for smaller sets. By (a)
each product in (5) is at most $c(I)\,p_q^kL^{5k(s+1-q)}$. Since
$p_s\le C_\delta p_qL^{\delta(s-q)}$, the number $K_0$ can be chosen of the stated order such that
$e^{-7E_s}$ pays all these factors. For the remaining $K_0$ steps above $q$ the factor
$p_q^{2k}L^{5kK_0}$ is again a scale polynomial. The function $c$ is multiplicative, so $c(I)$
appears in each term. Below $q$ each product in (5) contains at least two factors
$L^{-\frac{29}{10}(q-s-1)}$, and $p_s\le p_q$. The induction is that of (c) there. $\square$

**Lemma 2.** *Let $c=1,\dots,n$ be different cells, and in each of them a set of labels as above
with the same $q$ and at most $k$ elements. Then for all selected periods $d\ge d_0$, after the
cutoff limit, and for $\omega_\infty$*
$$
      \Big|\,\omega_d\Big(\prod_iO_i^{[q_i]}(f_i)\Big)\Big|\le C\,p_q\prod_iP_i\lambda_i .                 \tag{6}
$$
*The product is over all labels in all cells. $C$ depends on $n,k,\delta_0,\delta_1$ and the
packets only. $d_0$ depends also on the distances of the cells.*

*Proof.* Replace the labels by $\widetilde O_i=(P_i\lambda_i)^{-1}O_i^{[q_i]}$. Then all bounds of
Lemma 1 hold with one in place of $P_i\lambda_i$. In one cell expand the product as in the proof
of Theorem 2 of the short-distance note: it is a sum over subsets $A$ of the labels of a word
$\mathcal W(A)$ with a coefficient that is a polynomial in the scalars $w_J=\sum_sW_s(J)$,
$|J|\ge2$. These are at most $p_q$ by Lemma 1. For $A=\varnothing$ the word is one. For
$A\ne\varnothing$ the word filled into all cells of the torus has the bound (12) there. The proof
is the same with the weight
$$
     \Omega_s(I)=\big(r\,L^{-6(s-q)}\big)^{|I|}\qquad(s\ge q)                                              \tag{7}
$$
in place of the second line of (9) there. For sets $I$ in one cell Lemma 1 gives
$\Omega_s(I)|A_s(I)|\le r\,p_qL^{-(s-q)}$ for $s\ge q$, and the bound (10) there for $s<q$. For
sets that meet $m\ge2$ cells the change of the weight in one step costs at most
$L^{(\frac{14}5+6k)m}$. The cover $n\ge c_0(m-1)L^{19s/20}$ pays this for $s\ge s_0$, with an
$s_0$ that does not depend on $q$. So (11) there closes. In that note the exponent has $4\delta k$
in place of $6k$, so $s_0$ has to be increased here. The normalization of the $\widetilde O_i$ is
not bounded in the $q_i$. This does no harm, since the recursion is multilinear in the labels, and
a small $r=p_q^{-C}$ is enough. The rest does not see the scales of the profiles.

For several cells the value of $\prod_c\mathcal W_c(A_c)$ is at most the product of the filled
values to the power $1/M^4$, by the chessboard estimate (6) of the volume note. The words are of
definite parity. Each factor is one if $A_c=\varnothing$ and at most $p_qa_q^{14/5}\le C$
otherwise. $\square$

**Fields of the multiplet as labels.** Let $O\in\mathfrak M$ have the dimension $w$. By the proof
of Theorem 6 of the algebra note there are for each level $p$ a null field $n_p$ and a sum $O'_p$
of a fixed number of fields normalized at the level $p$, with coefficients at most $p_p$, such
that $O=a_p^{4-w}O'_p+n_p$ as classes. In a bilinear with a differentiated profile the derivative
is measured in units of $a_p$ there, as in the definition of $\Phi_p$. (The bound (10)–(12) of the
step note alone has the unit $\rho_p=L^{-9p/10}$ in this place and would not be enough.) So $O'_p$
on the profile $f((x-z)/a_p)$ is a sum of labels as above, with $f$ or $\partial_\mu f$ as
profiles. For the second kind we need the norm of $f$ in $C^6$. All $O\in\mathfrak M$ have mean
zero, and a class determines $\omega^{\rm c}$. So in a word one may replace $O$ by
$a_p^{4-w}(O'_p-\omega_\infty(O'_p))$. The number is a value with one label, and it has the bound
(6). Let $\phi_i(x)=a_{q_i}^{-4}f_i((x-z_i)/a_{q_i})$ with norm of $f_i$ at most one in $C^6$.
Since $a_{q_i}=a_qL^{-n_i}$, $p_{q_i}\le C_\delta p_qL^{\delta n_i}$ and
$p_q\le C_\varepsilon a_q^{-\varepsilon}$, (6) with $\delta\le\varepsilon/2$ in (4) gives for
$O_i\in\mathfrak M$
$$
   \boxed{\ \Big|\,\omega_\infty\Big(\prod_iO_i(\phi_i)\Big)\Big|\le C_\varepsilon\,a_q^{-\sum_iw_i-\varepsilon}\,
              L^{\sum_i\kappa_in_i},\qquad\kappa_i=w_i-\tfrac{29}{10}+\varepsilon\ }                       \tag{8}
$$
for each $\varepsilon>0$. The power $\kappa_i\le\frac{11}{10}+\varepsilon$ is not optimal. We only
need that it does not depend on the other labels.

## 3. Smoothness

For points $x=(x_1,\dots,x_n)$ in $\mathbb R^4$ let $r(x)=\min\big(1,\min_{i\ne j}|x_i-x_j|\big)$.

**Theorem 1.** *Let $O_1,\dots,O_n\in\mathfrak M$. There is a $C^\infty$ function $G$ on
$\{x:\ x_i\neq x_j\text{ for }i\ne j\}$ with*
$$
     \omega_\infty\Big(\prod_iO_i(g_i)\Big)=\int G(x_1,\dots,x_n)\prod_ig_i(x_i)\,dx                         \tag{9}
$$
*for all $g_i\in C_c^\infty$ with disjoint supports. For each $\alpha$ and $\varepsilon>0$*
$$
    \boxed{\ |\partial^\alpha G(x)|\le C_{n,\alpha,\varepsilon}\;r(x)^{-\sum_iw_i-|\alpha|-\varepsilon}\ } .              \tag{10}
$$
*The constant does not depend on the distances of the points from each other or from the origin.*

*Proof.* *Mollifiers.* Let $K\ge1$. Take $\eta\in C_c^\infty(-1,1)$ with $\int\eta=1$ and
$\int t^j\eta=0$ for $1\le j<K$, and put $\eta_p(x)=\prod_\mu a_p^{-1}\eta(x_\mu/a_p)$ on
$\mathbb R^4$. The function $L\eta(Lt)-\eta(t)$ has vanishing moments of the orders $0,\dots,K-1$.
So it is the derivative of order $K$ of a function in $C_c^\infty(-1,1)$. Change the four factors
one after the other. This gives
$$
     \eta_{p+1}-\eta_p=a_p^K\sum_\nu\partial_\nu^K\zeta_{\nu,p},\qquad\zeta_{\nu,p}(x)=a_p^{-4}\zeta_\nu(x/a_p),            \tag{11}
$$
with fixed $\zeta_\nu\in C_c^\infty((-1,1)^4)$.

*Geometry.* Let $r_0\le a_{s_0}$ be a small number that depends on $n$ and $K$ only, with $s_0$
for $k=n(K+1)$. Given $x$ take $q$ with $a_q\le\min(r_0,r(x))<a_{q-1}$. Take cells of a fixed side
$\ell$, which is large depending on $n$, and choose the offset of the faces in the grid of the
volume note such that all $x_i$ have a distance of at least $\ell/(8n)$ from them. Let
$f_1,\dots,f_K$ be fixed functions as in (3) with support in $|x|\le\frac18$, with $f_K=1$ near
zero. The supports of the $\partial f_j$ are compact, disjoint and do not contain zero. Put
$f_j^i(y)=f_j((y-x_i)/a_q)$. For all $i,j$ the supports of the $\partial f_j^i$ and the balls of
radius $2a_p$ about the $x_i$ have mutual distances at least $2\delta_1a_q$, if $p\ge q+p_K$. Here
$\delta_1$ and $p_K$ depend on $K$ only. The functions $\eta_p$ and $\zeta_{\nu,p}$ have their
support in $|x|\le2a_p$, so they are used below as profiles of the level $p-1$.

*Differences.* For $p\ge q+p_K$ let
$G^{(p)}(x)=\omega_\infty\big(\prod_iO_i(\eta_p(\cdot-x_i))\big)$. This is a smooth function of
$x$, by the continuity of $\omega_\infty$ in the profiles. In $G^{(p+1)}-G^{(p)}$ change the
labels one after the other. By (11) each term has one label
$a_p^KO_i(\partial_\nu^K\zeta_{\nu,p}(\cdot-x_i))$, and the others have profiles $\eta_p$ or
$\eta_{p+1}$. Apply (3) with $f_j^i$. This gives $K$ more labels $\Theta(\partial f_j^i)$ at the
level $q$. Each of them is $a_q^3$ times a label $\Theta(\phi)$ as in (8), and so has the size
$a_q^{-1-\varepsilon}$. The derivatives $\partial_{x_i}$ are taken before (3) is applied, with
fixed functions $f_j^i$. So they fall on $\eta_p$, $\eta_{p+1}$ or $\zeta_{\nu,p}$ only, and each
costs $Ca_p^{-1}$. So by (8), with another $\varepsilon$,
$$
   \big|\partial^\alpha\big(G^{(p+1)}-G^{(p)}\big)(x)\big|\le C\,a_p^{K-|\alpha|}\,a_q^{-K-\sum_iw_i-\varepsilon}\,L^{\sum_i\kappa_i(p-q)}
       =C\,a_q^{-\sum_iw_i-|\alpha|-\varepsilon}\,L^{-(K-|\alpha|-\sum_i\kappa_i)(p-q)} .                             \tag{12}
$$
Take $K>|\alpha|+\sum_i\kappa_i$. The number $\kappa_i$ does not depend on $K$. Then the
differences are summable, and (8) bounds the first function $G^{(q+p_K)}$ in the same way. So
$G^{(p)}$ converges with its derivatives up to the order $|\alpha|$, uniformly on compact sets of
separated points, and the limit obeys (10). For $r(x)>r_0$ this is a constant.

*Identification.* By multilinearity and the joint continuity (16) of the products note
$\int G^{(p)}(x)\prod_ig_i(x_i)dx=\omega_\infty(\prod_iO_i(g_i*\eta_p))$ for large $p$. This tends
to $\omega_\infty(\prod_iO_i(g_i))$. So the limit is the distribution (9), and it does not depend
on $\eta$ or $K$. As $\alpha$ is arbitrary, $G$ is smooth. $\square$

*Consequences.* The equations of the algebra note hold pointwise at separated points. The
reflected form extends to fields at points and at sharp times: if $\phi_\epsilon\to\delta_y$, the
vectors $[O(\phi_\epsilon)]$, with $y_4>0$, form a Cauchy family by (3) of the note on
translations, because their scalar products are values of $G$ at separated points. By (16) and
(17) of the algebra note a field of dimension four is a double flux of a bilinear or a flux of a
current, up to derivatives of $R$ and a number. The surfaces can be taken in $x_4>0$. So these
vectors lie in the space $\mathcal H$ of the note on translations, which is generated by currents
and bilinears and contains $\Omega$.

## 4. The two-point function of the current

By Theorem 1 of the note on translations and Theorem 1 here there are smooth functions on
$\mathbb R^4\setminus0$ with
$\omega_\infty(\bar J_{\mu\dot\alpha}(x)J_{\nu\alpha}(y))=G_{\mu\nu;\alpha\dot\alpha}(x-y)$. Let
$\mathsf S=\mathsf C\gamma_4$ as in the charges note, and
$$
         g_\mu(x)=\sum_{\alpha\dot\alpha}\mathsf S_{\alpha\dot\alpha}\,G_{\mu4;\alpha\dot\alpha}(x) .                         \tag{13}
$$

**Lemma 3.** *(a) $\partial_\mu g_\mu=0$ and $g_\mu(-x)=-g_\mu(x)$ on $\mathbb R^4\setminus0$.*

*(b) $|\partial^\alpha g_\mu(x)|\le C_\alpha$ for $|x|\ge\frac12$, and
$|g_\mu(x)|\le C_\varepsilon|x|^{-7-\varepsilon}$ for $|x|\le2$.*

*(c) The outward flux of $g$ through a surface around zero is $\Phi=-2m$.*

*(d) Let $\phi\in C_c^\infty(\mathbb R^3)$ be real, and for $t>0$ let
$A(t)=\int\phi(\mathbf y)\phi(\mathbf y')\,g_4(t,\mathbf y-\mathbf y')\,d\mathbf y\,d\mathbf y'$.
Then $A\ge0$ and $A$ is not increasing.*

*Proof.* (a) $\bar J$ is conserved. Under the inversion $x\mapsto-x$ the two vector indices give the
factor $+1$ and the two spinor indices of opposite chirality the factor $-1$, by §1 of the algebra
note. (b) is (10).

(c) Let $f\in C_c^\infty$ be one near zero. By (23) of the algebra note
$\int G_{\mu\nu;\alpha\dot\alpha}\,\partial_\mu f\,dx=m\,t^\nu_{\alpha\dot\alpha}$. The matrix
$\mathsf S$ maps minus to plus spinors, and $\mathsf St^4=1$ by §1 of the charges note. So
$\sum_{\alpha\dot\alpha}\mathsf S_{\alpha\dot\alpha}t^4_{\alpha\dot\alpha}=2$, since $t^4$ is
symmetric. So $\int g_\mu\partial_\mu f=2m$. As $f$ decreases from one to zero outwards, this is
minus the outward flux.

(d) Let $F_\alpha=\int\phi(\mathbf y)J_{4\alpha}(\frac t2,\mathbf y)\,d\mathbf y$. The reflection
maps $J_{4\alpha}$ to $-\sum\mathsf S_{\alpha\dot\alpha}\bar J_{4\dot\alpha}$ at the reflected
point, by (21) of the energy note. So reflection positivity gives
$$
   0\le\sum_\alpha\omega_\infty\big((\Theta F_\alpha)F_\alpha\big)=-\int\phi(\mathbf y)\phi(\mathbf y')\,g_4(-t,\mathbf y-\mathbf y')=A(t) ,
$$
by (a) and with $\mathbf y,\mathbf y'$ exchanged. With $F_\alpha$ at a fixed time $\frac{t_0}2$
one has $A(t_0+\tau)=\sum_\alpha\langle F_\alpha,e^{-\tau H}F_\alpha\rangle$ for $\tau\ge0$, and
$H\ge0$ by Theorem 2 of the note on translations. $\square$

## 5. The sign

**Theorem 2.**
$$
                    \boxed{\ m\le0,\qquad e=-\frac ma\ \ge\ 0\ } .                                          \tag{14}
$$
*Moreover let $\phi\in C_c^\infty(\mathbb R^3)$ be real with $\int\phi^2=1$, let
$\chi=\phi*\phi(-\,\cdot)$, $\chi_R(\mathbf z)=\chi(\mathbf z/R)$ and
$A_R(t)=\int\chi_R(\mathbf z)\,g_4(t,\mathbf z)\,d\mathbf z$. For $t\ge1$, $R\ge1$ and each
$\varepsilon>0$, with $C_\varepsilon$ depending also on $\phi$,*
$$
                         0\le A_R(t)\le a\,e+C_\varepsilon\,R^{-\frac25+\varepsilon} .                                       \tag{15}
$$

*Proof.* The function $\chi$ is even, $\chi(0)=1$, and we may assume that it is supported in
$|\mathbf z|\le2$. So $|\partial_i\chi_R(\mathbf z)|\le C\min(R^{-1},|\mathbf z|R^{-2})$. Up to
the factor $R^{-3}$, $A_R(t)$ is $A(t)$ of Lemma 3 (d) with $\phi(\cdot/R)$. So $A_R\ge0$, and
$A_R$ is not increasing on $t>0$.

*The balance.* Let $Z=\{|x_4|\le1,|\mathbf z|\le1\}$ and $D_t=\{|x_4|<t\}$ with $t>1$. The field
$\chi_Rg$ has the divergence $\sum_ig_i\,\partial_i\chi_R$ outside zero. By (a) of Lemma 3 the
fluxes through the planes $x_4=\pm t$ are equal. The flux of $\chi_Rg$ through $\partial Z$ is
$\Phi+O(R^{-2})$. So
$$
     2A_R(t)-\Phi=\int_{D_t\setminus Z}\sum_ig_i\,\partial_i\chi_R\,dx+O(R^{-2}) .                                              \tag{16}
$$
For $s\ne0$ let $h(s)=\int\sum_ig_i(s,\mathbf z)\,\partial_i\chi_R(\mathbf z)\,d\mathbf z$, and
let $h^{\rm far}(s)$ be the same integral over $|\mathbf z|>1$. Both are even in $s$, because $g$
and $\partial_i\chi_R$ are odd. The integral in (16) is $2\int_0^1h^{\rm far}\,ds+2\int_1^th\,ds$.

*The sign of $h$.* For $s>0$ conservation gives
$$
     \frac{d}{ds}A_R(s)=\int\chi_R\,\partial_4g_4=-\int\chi_R\sum_i\partial_ig_i=h(s) .                                              \tag{17}
$$
So $h(s)\le0$ for $s\neq0$. This is all that positivity gives.

*Near and far.* The part of $h(s)$ from $|\mathbf z|\le1$ is at most
$CR^{-2}\int|\mathbf z|\,(s^2+\mathbf z^2)^{-(7+\varepsilon)/2}d\mathbf z\le C_\varepsilon R^{-2}s^{-3-\varepsilon}$
for $0<s\le1$. So
$$
             h^{\rm far}(s)\le C_\varepsilon R^{-2}s^{-3-\varepsilon}\qquad(0<s\le1) .                                         \tag{18}
$$
This bound is useless for $s\to0$. But in $h^{\rm far}$ one has $|x|\ge1$ also at $s=0$. So by
Lemma 3 (b) it is smooth on $|s|\le1$, and its second derivative is at most $CR^{-1}R^3$. As it is
even,
$$
             |h^{\rm far}(s)-h^{\rm far}(0)|\le C\,R^2s^2 .                                                              \tag{19}
$$
Let $0<s_1\le1$. For $0\le s\le s_1$ (18) at $s_1$ and (19) give
$h^{\rm far}(s)\le C_\varepsilon R^{-2}s_1^{-3-\varepsilon}+2CR^2s_1^2$. With (18) for $s\ge s_1$
$$
     \int_0^1h^{\rm far}(s)\,ds\le C_\varepsilon\big(R^{-2}s_1^{-2-\varepsilon}+R^2s_1^3\big) .                               \tag{20}
$$
For $s_1=R^{-4/5}$ both terms are at most $CR^{-\frac25+\varepsilon}$. Since $h\le0$ for $s\ge1$,
(16) gives
$$
                    0\le2A_R(t)\le\Phi+C_\varepsilon R^{-\frac25+\varepsilon} .
$$
Let $R\to\infty$. Then $\Phi\ge0$, and $\Phi=-2m=2ae$. $\square$

*Why this argument needs more than one derivative.* Suppose that $g$ is only Hölder continuous
across $x_4=0$, of the order $\gamma\le2$. Then $s_1^3$ in (20) becomes $s_1^{1+\gamma}$, and the
best choice $s_1=R^{-4/(3+\gamma)}$ gives the power $R^{(2-2\gamma)/(3+\gamma)}$. This tends to
zero for $\gamma>1$ only. The estimates of the packets alone give one power of the scale for each
label with a vanishing mean, up to $\varepsilon$, and only on the grid of the hierarchy. So this
argument uses the exact local translations in an essential way.

*Meaning.* By (17) of the algebra note with the numbers included,
$\bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}$ has the tensor
$a(\Theta_{\mu\nu}+\frac ma\delta_{\mu\nu})$ and an improvement. The flux of $\Theta_{\mu\nu}$ is
$+\partial_\nu$. In a product the smaller time stands on the left, so the integral of
$\Theta_{44}$ over space is formally $-H$ up to a number, and $-\Theta_{44}-\frac ma$ is the
energy density. Formally (14) is the positivity of $Q_\alpha Q_\alpha^*+Q_\alpha^*Q_\alpha$ in (5)
of the charges note, per volume. The proof does not use these operators, and no relation between
$H$ and the integral of $\Theta_{44}$ is proved here. What is proved is the sign of the number $m$
in (23) of the algebra note.

## 6. No gap if the energy density is not zero

**Theorem 3.** *Let $\mathcal H_{\rm odd}\subset\mathcal H$ be generated by the odd words. If
$e>0$, then the spectrum of $H$ on $\mathcal H_{\rm odd}$ has the infimum zero, and
$|x|^3|G_{\mu\nu}(x)|$ does not tend to zero as $|x|\to\infty$.*

*Proof.* If $G=o(|x|^{-3})$, the flux of $g$ through a large sphere tends to zero. So $\Phi=0$ and
$e=0$. Suppose now that $H\ge\mu>0$ on $\mathcal H_{\rm odd}$. Let $|x_4|=\max_\nu|x_\nu|=T\ge1$.
The inversion in the proof of Lemma 3 (a) holds for all $\mu,\nu$. So let $x_4=-T$. By §3 the vectors
$\Psi_{\nu\alpha}(\mathbf y)=[J_{\nu\alpha}(\frac12,\mathbf y)]$ exist, and their norm does not
depend on $\mathbf y$. So $|G_{\mu\nu}(x)|\le C\max\|\Psi\|^2e^{-\mu(T-1)}$. If the largest
coordinate is another one, use a proper signed permutation that maps its axis to the fourth. It is
a symmetry of $\omega_\infty$ and acts by bounded matrices on the indices. So $G$ decays
exponentially, and $e=0$. $\square$

This is the Goldstone theorem for supersymmetry, for the functional at hand. By the
algebra note the numbers $N,\widetilde N$ in $\bar{\mathsf q}_{\dot\alpha}\bar\Lambda_{\dot\beta}$
and $\mathsf q_\alpha\Lambda_\beta$ satisfy $rN=\bar r\widetilde N=-4m=4ae$ with $r,\bar r\ne0$.
So the order parameters $N$ and $\widetilde N$ of the anomaly multiplet vanish if and only if
$e=0$. In particular they vanish if $\mathcal H_{\rm odd}$ has a gap.

## 7. What is not shown

* $e=0$. The argument is about one functional in infinite volume, and gives one sign. One route to
  the other sign would be to compare the partition function with that of an ensemble that has
  exact supersymmetry in the box. This is not done here.
* A lower bound in (15). A part of the flux may leave through the sides.
* That supersymmetry is or is not broken, or the existence of a charge as an operator on
  $\mathcal H$.
* Rotation invariance at a fixed distance, or $H\ge|\mathbf P|$.
* Smoothness for fields outside $\mathfrak M$. For them (2) is not known. They may occur as
  smeared spectators.
* The growth of $C_{n,\alpha,\varepsilon}$ with $n$.
* An optimal power in (10) if some points are much closer than others.

For the gates: Theorem 1 bounds all derivatives of the separated functions of $\mathfrak M$ in
$\omega_\infty$ by powers of the smallest distance, uniformly in the positions otherwise. Lemma 2
is uniform in the volume. Theorem 1 is proved for $\omega_\infty$ only, since (2) is known there
only (D10.2). Theorem 2 concerns the "absolute physical vacuum-energy normalization" that the
review of E14.2 lists as open, and gives the sign of the number $m$ only. **No grade is proposed
here.**

## 8. Finite check

    python3 -I -B -W error check_overlap_vacuum_energy_sign_dec25.py

The [checker](check_overlap_vacuum_energy_sign_dec25.py) builds the matrices and tests
$\mathsf St^4=1$, the trace in (c) of Lemma 3 and the reflection of the current $\gamma_\mu X$. It
uses two free currents as models. For $\gamma_\mu X$, the current of a free Goldstone fermion,
$g_\mu=2\kappa\,x_\mu/|x|^4$. Its flux is positive, with the sign that belongs to positivity in
(d). There the number is $m=-2\pi^2\kappa<0$, and the flux is $-2m$, as in (c). For the free
supercurrent the flux is zero. For both it tests conservation, oddness, positivity and the balance
(16) by numerical integration, with a Gaussian $\phi$ in place of one of compact support, and the
inequality $h\le0$ for one $R$ and three times. It tests (11) for $K=1,\dots,6$, the exponents in
Lemma 1 (a), in (12) and in (20), and the statement on $\gamma$. The test of (12) is only
arithmetic of exponents, and holds by the choice of $K$. It does not test an estimate of the
packets, Lemma 2, or any interacting quantity. The sign of $m$ in the interacting functional is
the content of Theorem 2, and no finite test bears on it.

## 9. Review

A separate agent of the same model family as the author read the first version with the task of
finding errors. It is an AI review and shares blind spots with the author. It accepted Lemmas 1–3
and Theorems 1–3, given the cited packets. It rederived (2), (16), (17) and the exponents,
recomputed the signs in Lemma 3 with other matrices, and searched for a counterexample to Theorem
2 among $288$ radial conserved flows with a linear program. It took combinations with coefficients
of modulus at most one. The largest negative flux that is allowed by $A_R\ge0$ and $A_R'\le0$ for
$R\le R_{\max}$, on a finite grid, decreased from $3.2$ at $R_{\max}=1.5$ to below
$1.5\cdot10^{-4}$ for the values tried between $100$ and $1000$.

It found one gap. The first version took the sizes of the fields before (8) from the action note
and the step note, which do not give them for each $\varepsilon$, or for fields of dimension four.
The paragraph now uses the statement in the proof of Theorem 6 of the algebra note, and treats the
mean values. It also corrected a false sentence, that Theorem 1 is uniform in the volume, the
dependence of $s_0$ and $r_0$, the order of the derivatives in (12), and the wording on the
meaning of $e$ and on the checker.

It did not check the packets or their November inputs, nor the proofs of Theorems 1–4 of the
algebra note beyond the parts used here. In particular it did not check that $a>0$, which is
needed to pass from $m\le0$ to $e\ge0$, or that the conserved current is unique. It then read the
changed parts again, accepted them, and asked for small repairs of the wording. These are made.
The checker catches all of $37$ deliberate changes. A reading by another model family is asked
for, above all of Lemma 1, Lemma 2 and Theorem 1.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
