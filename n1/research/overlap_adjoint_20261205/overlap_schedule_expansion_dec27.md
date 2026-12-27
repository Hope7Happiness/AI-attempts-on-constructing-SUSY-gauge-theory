# Products of separated local fields have short-distance expansions of every order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao,
operator. Claude Opus 5.6 (Anthropic), 27 December 2026 UTC. Input main **374accfa9c65**. No grade is changed here.

Pins, as blob hashes:

- Short `overlap_schedule_short_distance_dec26.md` 405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2
- Generation `overlap_schedule_generation_dec26.md` 702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1
- Symmetry `overlap_schedule_symmetry_dec26.md` 3d37f7dc1b91786a7556e9a66f32785911267f97
- Columns `overlap_schedule_columns_dec26.md` 0af3494e8e99bbc22130965f8848da43fbe0af50
- Products `overlap_schedule_products_dec26.md` 6e9b4c707fe61b3e652d119cd70eb058fc749b41
- Fixed marks `overlap_order_marks_dec26.md` 8f15ec7cbb92f9f578b34d0b69d17cec24aed34b
- Limits `overlap_schedule_limits_dec26.md` 6cb1cb6755310124994ad9b99596bf95b2c66336
- Common `overlap_schedule_common_dec26.md` c07cdcd69795530093b3566ba10ce8640ca61923
- Integration `overlap_schedule_step_dec26.md` 6733e4b85872a5f19ef58c725d7b51242c4d2bd8

**Summary.**

- Let $k$ local fields of any dimensions sit at $k$ different points, or be smeared around them, all at distances of
  order $r$. For each order $\varpi$ their product is a local field of dimension at most $\varpi$, plus a number, up
  to an error with the power $\varpi+1$ of $r$. This holds beside all other separated fields and for all small $r$
  (Theorem 1).
- At interior levels the leading coefficients are those of the free theory (Theorem 2).
- The error is also small in the reflected norm when the reflection plane comes close. If its distance is $h$ and
  $r\ll h$, the error has the factor $(r/h)^{\varpi+1}$ (Theorem 3). With $h=\sqrt r$ this is the condition (D.6) of
  K. Xu, *The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang-Mills Theory*,
  [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), for every finite list of products.

Generation §5 has such expansions only if $\sum_j(\varpi_{I_j}+1)\ge\varpi_I+1$. For two fields of lowest dimension
three the order is then at most five. The reason is the way of counting: the connected arrays of the pair are fed at
each lower level by the product of the two single arrays, and this product decays only like the power six. Here the
product of the single arrays is kept together with the connected one from the level $q$ on. Below $q$ the pair is then **one**
label. Its flow is linear, nothing feeds it, and all orders can be subtracted. The price is that the volume estimate
has to treat cells in which only a part of the labels is used up by connections to other cells. One nilpotent variable
per cell does this.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic on all four axes.
$m=0$. Nothing is assumed on the vacuum energy.

## 1. Statements

Use $\omega=\omega_\infty$, $V_w$, $\mathcal V_{\bar w}$, $\mathcal N_{\bar w}$, centered fields $\overline O$ and
words as in Symmetry §1. $a_0$ is the last spacing.

**Point masses.** The value $\omega(\overline O(V;f)W)$ is continuous in $f$ in a $C^{\mathsf r}$ norm on compact sets
away from $\operatorname{supp}W$, and $\overline O(V;\partial^\alpha g)$ is a field of $\mathcal V_{\bar w+|\alpha|}$.
For each $\mathsf r$ the point mass is a finite sum $\delta_x=\sum_\alpha\partial^\alpha g_\alpha$ with
$g_\alpha\in C_c^{\mathsf r+1}$ supported near $x$. So
$\overline O(V;\delta_x):=\sum_\alpha\overline O(V;\partial^\alpha g_\alpha)$ is defined beside all words away from
$x$. It is the limit of $\overline O(V;f_n)$ for mollified point masses $f_n$, hence it does not depend on the choice.
In the following a *profile* is a function in $C_c^\infty$ or a point mass, written in this form with a fixed large
$\mathsf r$.

**Clusters.** Let $k\ge1$, $V_i\in\mathcal V_{\bar w_i}$, $\bar\sigma=\sum_i\bar w_i$, and let
$\varphi_1,\dots,\varphi_k$ be profiles with disjoint supports. For $0<r\le1$ and $z\in\mathbb R^4$ put
$$
   A_r(z)=\prod_{i=1}^k\overline O\big(V_i;\varphi_i^{r,z}\big),\qquad \varphi_i^{r,z}(x)=r^{-4}\varphi_i\big((x-z)/r\big) .      \tag{1}
$$
For $\varphi_i=\delta_{c_i}$ this is the product of the fields at the points $z+rc_i$. $W$ runs over words with a
fixed number of factors with fixed vectors, whose profiles have bounded norms and supports in a fixed ball, at
distances at least $\delta_0$ from each other and from $z$. $z$ runs over a bounded set.

**Theorem 1.** *Let $\varpi$ be a dimension of the parity of the cluster and $\varepsilon'>0$. For $0<r\le r_0$ there
are $D_r\in\mathcal V_\varpi$, linear in each $V_i$ and independent of $z$ and $W$, with*
$$
 \boxed{\ \big|\omega(A_r(z)W)-\omega(A_r)\,\omega(W)-\omega\big(\overline O(D_r;\delta_z)W\big)\big|\le C\,r^{\,\varpi+1-\bar\sigma-\varepsilon'}\ },\qquad
   |(D_r)_{w,\beta}|\le C\,r^{\,w+|\beta|-\bar\sigma-\varepsilon'} .                                                             \tag{2}
$$
*Here $(D_r)_{w,\beta}$ is the component in $V_w$ on the derivative $\partial^\beta$ of the profile. $r_0$ and $C$
depend on $\varepsilon'$, $\varpi$, the $V_i$, $\varphi_i$, the bounded set and the class of $W$. The class of $D_r$
in $\mathcal V_\varpi/\mathcal N_\varpi$ is unique up to $O(r^{\varpi+1-\bar\sigma-\varepsilon'})$.*

The numbers $\varpi$ and $\bar\sigma$ are not related. For $\varpi+1>\bar\sigma$ the error tends to zero. Integration
over $z$ with $g\in C_c^\infty$ gives the smeared form, with $\overline O(D_r;g)$.

**Theorem 2.** *Let $q\to\infty$ in the interior. Let $c_i\in V_{\le w}$ and let $\varphi_i$, $\psi$ be fixed
profiles, the $\varphi_i$ with disjoint supports, $\int\psi=1$. In the notation of Generation §2 there are
$d_q\in V_{\le\varpi}$, multilinear in the $c_i$, with*
$$
 \Big|\operatorname{cov}\Big(\prod_i\overline O(c_i,\varphi_i)_z\,,W\Big)-\omega\big(\overline O(d_q,\psi)_zW\big)\Big|\le C\prod_i|c_i|\,M_{0,q}^{-(\varpi+1)+3\epsilon},\qquad
 \big|d_q-\mu_\psi^{-1}(\widehat\tau^{\,0})_{\le\varpi}\big|\le P_q^CR^{-1/2}\prod_i|c_i| .                                          \tag{3}
$$
*Here $\operatorname{cov}(A,W)=\omega(AW)-\omega(A)\omega(W)$, and $\widehat\tau^{\,0}$ is the expansion at $0$ of the
product of the free Wick polynomials $\Phi(c_i;\varphi_i)$: the sum over **all** graphs without a line inside one
factor, including the one without lines, with the remaining letters expanded in Taylor series, without the constant.*

**Theorem 3.** *Let $V_i$, $\varphi_i$, $\varpi$, $D_r$ be as in Theorem 1. For $0<\varepsilon'\le\frac12$,
$0<r\le r_0$ and $r^{1-\varepsilon'}\le h\le h_0$ the norm of $\mathcal H$ satisfies*
$$
 \boxed{\ \big\|\,\big[A_r(he_4)\big]-\omega(A_r)\,\Omega-\big[\overline O(D_r;\delta_{he_4})\big]\,\big\|\le C\,r^{-\bar\sigma-\varepsilon'}\,(r/h)^{\varpi+1}\ } .                                    \tag{4}
$$
*The supports of $\varphi_i$ are arbitrary, for example $k$ different points of the hyperplane $x_4=0$.*

With $h=\sqrt r$ the right side is $r^{p}$ with $p=\frac{\varpi+1}2-\bar\sigma-\varepsilon'$. This is positive if
$\varpi\ge2\bar\sigma$. Let $\mathcal R_r$ be the cluster at $x_4=0$ minus its expansion of the order $\varpi$. Then
(4) is $\|\mathrm e^{-\sqrt r H}\mathcal R_r\Omega\|=O(r^p)$. This is Xu (D.6).

## 2. Small scales and thin labels

Use the notation of Generation §2: $\lambda=1+\log\log x_q$, $P_q=\mathrm e^{\lambda^3}$, $\varepsilon_q$,
$K_q=\lceil\lambda^5\rceil$, the window $q'$ with $R=M_{q',q}$, $\epsilon=\frac1{100}$, and thin fields
$O(d,\varphi)_o=O^{[q]}(E_qd;\varphi_o)$. Put
$$
        \Xi_q=\mathrm e^{\lambda^7} .                                                                                          \tag{5}
$$
Since $\log M_{0,q}\ge cx_q$, for each $C$ and each $\varepsilon'>0$ and large $q$
$$
        P_q^C+R^C\le\Xi_q,\qquad \Xi_q^C\le M_{0,q}^{\varepsilon'} .                                                            \tag{6}
$$

**All small $r$.** The levels that are not interior form blocks of at most $9K_q$ levels, where $q$ is the last
interior level before the block. Indeed by Short §1 such a level has distance at most $4K$ from the end of a plateau
or from the final segment on which $h_s$ is raised. The length of this segment is a number of the list (3) of
Integration, so we may take it less than $K_q$. The ratios there are at most $(1+\log\log x_s)^{1/10}$. So for each
small $r$ there is an interior level $q=q(r)$ with
$$
          r\le a_q\le r\,\Xi_q^{1/\lambda^{1/2}} .                                                                              \tag{7}
$$
We write $\sigma=r/a_q$. The bound $\sigma^{-C}\le\Xi_q$ holds for each $C$ and large $q$.

**Thin labels.** Let $o\in\Lambda_q$. A *sharp thin label* is $O(c,\varphi)_o$ with $c\in V_{\le w}$, $|c|\le1$, and
$\varphi(y)=\partial^\alpha_y\,\varphi^0(y/\sigma)$ with $|\alpha|$ bounded and a function $\varphi^0$ of a fixed
finite list in $C_c^{\mathsf r}$. The $\varphi^0$ of the labels of one cluster have disjoint supports. For $\sigma=1$
these are the thin labels of Generation. $M$ is short for $M_{0,q}$.

**Lemma 1.** *Let $I$ be a nonempty set of sharp thin labels of one cluster at $o$, and $A_s(I)$, $W_s(I)$ its arrays
and scalars. There is $K_0$ with $M_{q,q+K_0}\le\Xi_q$ such that for large interior $q$, uniformly in the regulators,*

* *(a) $|A_s(\{i\})|\le\Xi_q^C\,M_{q,s}^C$ for $s\ge q$, and $|A_s(I)|\le\Xi_q^C$ for $|I|\ge2$, $s\ge q$;*
* *(b) $|A_s(I)|\le\exp(-M_{q,s}^{9/10})$ for $|I|\ge2$, $s\ge q+K_0$;*
* *(c) the sum of the scalars $W_s(I)$ over all roots and all $s\ge q$, for $|I|\ge2$, and the sum of the $W_s(\{i\})$
  over all roots and all $s<q$ are at most $\Xi_q^C$.*

*For $\sigma=1$ one can replace $\Xi_q$ by $P_q$.*

*Proof.* This is Short, Lemma 1, with the sharper profiles. Their test norms are at most $\sigma^{-C}P_q^C$. The
supports have distances at least $c\sigma a_q$. So the cover of an entry that reads two supports is at least
$c\sigma a_q/(b_sa_s)\ge c\sigma M_{q,s}^{19/20}/b_q$. This exceeds each multiple of
$\log\Xi_q+\log M_{q,s}+M_{q,s}^{9/10}$ if $M_{q,s}\ge(\sigma^{-1}b_q\lambda^{8})^{C}$, and we define $K_0$ by this.
The induction from (10) there then gives (b). The $K_0$ steps below cost at most $(C_jL)^{K_0}\le M_{q,q+K_0}^2$, and
the factors in the products cost powers of $\Xi_q$. The bound for the scalars is that of the step, and (c) there for
$s<q$. $\square$

## 3. One label from several

Take a cluster of $k$ labels at $o$. As in Generation §3 give all entries of its arrays at the level $q$ the root $o$.
Let $a_J$, for $\varnothing\ne J\subset\mathbf k=\{1,\dots,k\}$, be the array $A_q(J)$ plus the number $n_q(J)$ that
belongs to $\eta_J$ in the exponent at the level $q$. For $|J|\ge2$ this is the sum of the scalars from the levels
$s\ge q$. For $J=\{i\}$ it is the part of the subtraction that cancels the scalars of the levels $s<q$. By Lemma 1
these numbers are at most $\Xi_q^C$. Put
$$
     \widehat a_S=\sum_{\pi}\pm\prod_{J\in\pi}a_J\qquad(\varnothing\ne S\subset\mathbf k),                                      \tag{8}
$$
with the sum over the partitions of $S$. The sign is that of the reordering of the odd labels, so
$\exp\big(\sum_J\eta_Ja_J\big)=1+\sum_S\eta_S\widehat a_S$. The product of arrays with the same root is the array of
the pairs of entries, with the concatenated lists of arguments and the union of the supports. By the product test
estimate of Fixed marks §3, used for Products (7), and since the cover of a union is at most the sum of the covers, up
to a constant,
$$
       |\widehat a_S|\le\Xi_q^C .                                                                                              \tag{9}
$$

**Lemma 2 (merging).** *Let $\tau$ be an even variable with $\tau^2=0$, and let $\Lambda$ be the linear map with
$\Lambda(1)=\Lambda(\tau)=1$. Then*
$$
   \exp\Big(\sum_{J}\eta_Ja_J\Big)=\Lambda\,\exp\Big(\eta_{\mathbf k}\,\widehat a_{\mathbf k}+\sum_{S\ne\mathbf k}\tau\,\eta_S\,\widehat a_S\Big) .    \tag{10}
$$

*Proof.* All terms in the exponents are even. On the right the products of two terms vanish, since $\tau^2=0$ and
$\eta_i^2=0$. So the right side is
$\Lambda\big(1+\eta_{\mathbf k}\widehat a_{\mathbf k}+\tau\sum_{S\ne\mathbf k}\eta_S\widehat a_S\big)$. $\square$

**The linear flow.** For $s<q$ let $\widehat G_s(S)=T_s\widehat G_{s+1}(S)$ with $\widehat G_q(S)$ the array part of
$\widehat a_S$, where $T_s$ is the linear step. If no other label is present, the integral of the coefficient of
$\eta_S$ is the integral of $\widehat G_s(S)$ plus a number, for each $s\le q$. This is exact: the step integrates one
insertion. In particular (4) of Generation holds with $B_s=0$. By Columns (2) at the lowest dimension
$$
        |\widehat G_s(S)|\le\Xi_q^C\,M_{s,q}^{-29/10}\qquad(s\le q) .                                                             \tag{11}
$$

**Lemma 3 (tuning).** *Let $\varpi$ be a dimension of the parity of the cluster, $\theta=\varpi+1-\epsilon'$ with
$0<\epsilon'\le\epsilon$, and $\psi$ a fixed profile with $\int\psi=1$, which may be a point mass. For large $q$ there
is exactly one $d\in V_{\le\varpi}$ such that $\ell_\varpi$ of Generation, Lemma 1, vanishes on
$\widehat G_s:=\widehat G_s(\mathbf k)-G_s^\psi(d)$, where $G^\psi_s(d)$ are the arrays of $O(d,\psi)_o$. Moreover*
$$
      |d|\le\Xi_q^C,\qquad |\widehat G_s|\le\Xi_q^C\,M_{s,q}^{-\theta}\quad(s\le q) .                                              \tag{12}
$$
*If $\sigma=1$, then $|d|\le P_q^C$ and $|d-\mu_\psi^{-1}(\widehat\tau^{\,0})_{\le\varpi}|\le P_q^CR^{-1/2}$.*

*Proof.* The arrays $\widehat G_s$ obey the hypotheses of Generation, Lemma 1, with $B_s=0$, for every $\varpi$. The
constants there depend on $\varpi$, and so does the first level $r_*$ from which the readings of the dimensions
$\le\varpi$ are defined. Let $\ell(d)$ be the value of $\ell_\varpi$ on $G^\psi_s(d)$. We claim
$|\ell(d)|\ge\Xi_q^{-1}|d|$. Let $|d|=1$. In the notation of (6), (7) there $B_s=0$ gives
$$
   |G^\psi_{q'}(d)|\le P_q^C\big(R^{-\theta}+|\ell(d)|\big),
$$
since the products $\mathsf M_{q'}\cdots\mathsf M_{q-1}$ are at most one. By (9) of Generation for this label, with
$\varpi$ in the place of $w$, the component of $\mu_\psi(d)$ in $V_{w'}$ is at most
$P_q^C(R^{w'-\theta}+R^{w'}|\ell(d)|+R^{-3}+R^{w'-2\varpi})$ for $w'\le\varpi$. $\mu_\psi$ is unipotent, so
$|\mu_\psi(d)|\ge c$. Hence $|\ell(d)|\ge P_q^{-C}R^{-\varpi}$, and (6) gives the claim. This is as (14) in the note
on coinciding products. With (9) it gives $d$ and its bound, and (5) of Generation gives (12).

*The coefficient for $\sigma=1$.* We show that (9) of Generation holds for the merged array:
$$
     \mathcal R\,\widehat G_{q'}(\mathbf k)=S\operatorname{diag}(R^{-w'})\,\widehat\tau+O(R^{-2\varpi}),\qquad |\widehat\tau-\widehat\tau^{\,0}|\le P_q^CR^{-3} .        \tag{13}
$$
Take the raw fields of Short §2 at the level $t=q+2K_q$. By the proof of Lemma 2 of Generation the arrays at $q$ of
the thin labels are $\mathcal CP_q(J)$ up to $P_q^C(\varepsilon_q^2+L^{-K_q/20})$. The covariantization is
multiplicative: the product of two covariantized monomials at the same root is the covariantized product, with the
union of the supports. So $\widehat a_S$ is $\mathcal C$ of the form
$$
 \sum_\pi\pm\prod_{J\in\pi}\big(P_q(J)+n^\flat_q(J)\big)
$$
up to such an error, with the flat scalars $n^\flat$ from the levels $\ge q$. By (18) of Short this is the image of
$\prod_i{:}p_i{:}_t$ under the composed flat step from $t$ to $q$: moments are sums over partitions of products of
cumulants. By Lemma 2 of Short, for one label, the linear steps from $q$ to $q'$ act on it as flat steps. By Lemma 3
(a), (b) there flat steps compose and map Wick polynomials to Wick polynomials. By Wick's theorem
$\prod_i{:}p_i{:}_t=\sum_g{:}p_g{:}_t$ over all graphs $g$ without a line inside one label, with lines $C_t$. So the
form at $q'$ is $\sum_g{:}p_g\circ\mathsf T{:}_{q'}$ up to a number. The reading $\mathcal R$ and the map $S$ are
those of Generation, Lemma 2. Here all lines are full lines $C_t$ between different labels. They are the continuum
contractions up to the relative error $C'_jL^{-2K_q}$. So the last part of the proof there, on lines
$\mathsf TC_{q'}\mathsf T^{\rm t}$, is not needed, and (13) follows. The estimate in Lemma 3 of Generation then gives
$|d-\mu_\psi^{-1}(\widehat\tau^{\,0})_{\le\varpi}|\le P_q^CR^{\varpi-\theta}\le P_q^CR^{-1/2}$. $\square$

The vector $d$ and the number that belongs to $\eta_{\mathbf k}$ know nothing of the other factors of a word. They are
bounded at finite regulators for each cluster. So for each cluster they converge on a further subsequence of the
regulators. $\omega$ does not change.

## 4. The volume estimate

Let $X_o=\prod_iO(c_i,\varphi_i)_o-O(d,\psi)_o-N$ with $d$ from Lemma 3. $N$ is the number for which the scalars that
belong to $\eta_{\mathbf k}$ cancel in one cell.

**Proposition 1.** *Let $W$ be a word with supports in $x_4>0$, in a class as in §1, at distances at least $\delta_0$
from $o$. Let the distance of $o$ from the plane be at least $\delta_0$. For large interior $q$*
$$
               \|[X_oW]\|\le C\,\Xi_q^C\,M_{0,q}^{-\theta+\epsilon'/2} .                                                          \tag{14}
$$
*For $\sigma=1$ one can replace $\Xi_q$ by $P_q$.*

*Proof.* This is the proof of Proposition 1 of Generation with other weights below $q$. As there it is enough to bound
the value of the torus in which all cells $c$ contain the reflected images of $X_oW$, by $\kappa^{M_{\rm c}^4}$ with
$\kappa$ the right side of (14). The *group* $c$ is the set of the $k$ labels of $X_o$ in the cell $c$. The labels of
$W$ are treated as there.

*Levels $s\ge q$.* Use the exponent (14) of Generation with $d_I=0$ for $I\ne\mathbf k$, the weights
$(\rho M_{q,s}^{-C_1})^{|I|}$ with $C_1$ larger than the exponents in Lemma 1, and $\rho=\Xi_q^{-C'}$. By Lemma 1 the
sum over the sets in one group is at most $\rho\,\Xi_q^CM_{q,s}^{-1/2}$. For sets $I$ that meet $m(I)\ge2$ groups (20)
of Generation holds. We use it with one more unit of cover on the output. An entry of such a set has a cover of at
least $c_0(m(I)-1)M_{0,s}^{19/20}$. So at $s=q$
$$
     \sup_{\text{roots}}\ \sum_{m(\mathbf I)\ge2}\Omega_q(\mathbf I)\,\mathrm e^{c_0(m(\mathbf I)-1)M_{0,q}^{19/20}}\,|A_q(\mathbf I)|\le r_*+\rho .                       \tag{15}
$$

*The change of variables at $q$.* In the exponent at the level $q$ collect the sets in one group, for each $c$, and
apply (10) with variables $\tau_c$ and maps $\Lambda_c$. The sets with $m(\mathbf I)\ge2$ stay as they are. All terms
are even, so the exponentials multiply. The $\Lambda_c$ commute with the integration of the levels $s<q$ and with
taking the coefficient of $\prod\eta_{c,i}$. So below $q$ we have an exponent in the nilpotent variables
$$
        \zeta_c=\eta_{c,\mathbf k},\qquad \sigma_{c,S}=\tau_c\,\eta_{c,S}\ (S\ne\mathbf k),\qquad \eta_{c,i}\ \text{ (from the sets with }m\ge2),              \tag{16}
$$
and the variables of $W$. The recursion (4) of Generation holds for it. Products of two variables that contain the
same label or two factors $\tau_c$ vanish. We may drop this information in the upper bounds, except in the next
remark.

*Remark.* A set of variables from one group without a variable $\eta_{c,i}$ is $\zeta_c$ or one $\sigma_{c,S}$. So its
arrays flow linearly: they are $\widehat G_s$ of Lemma 3, and $\widehat G_s(S)$ in (11).

*Weights for $s<q$.* Give a monomial the product of the weights
$$
  \Omega_s(\zeta_c)=\rho^kM_{\max(s,l_0),q}^{\theta-\epsilon'/2},\qquad \Omega_s(\sigma_{c,S})=\rho^{|S|},\qquad \Omega_s(\eta_{c,i})=\rho\,M_{0,q}^{\theta},         \tag{17}
$$
and $r_s$ of Limits (2) for the labels of $W$. The weight of a product is the product of the weights. At $s=q$ the new
weight of a set $\mathbf I$ in (15) is at most $M_{0,q}^{\theta k\,m(\mathbf I)}$ times the old one. Since
$m\le2(m-1)$, the exponential in (15) pays for this if $q$ is large. So the sum $h_q$ over the sets with $m\ge2$ is at
most $(r_*+\rho)\exp(-\frac{c_0}2M_{0,q}^{19/20})$.

*One group.* By (12) and (11) the sum over $\zeta_c$ and the $\sigma_{c,S}$ is at most
$\rho\,\Xi_q^C(M_{s,q}^{-\epsilon'/2}+M_{s,q}^{-2})$ for $l_0\le s<q$, and at most $\rho\,\Xi_q^C$ for $s<l_0$. One
spare unit of cover sums over the cells near a root. The labels of $W$ contribute as in (19) of Generation.

*Several groups.* The arrays of the sets that contain variables of more than one group obey the recursion with the
start $h_q$. The weights change in one step by at most $L^{C\,m}$. So (20) of Generation holds for $s<q$ with the same
proof, and $h_s\le(r_*+\rho)\,\mathrm e^{-c_0M_{0,s}^{19/20}/2}$ for $l_0\le s\le q$, if $\rho$ is a sufficiently
large negative power of $\Xi_q$ and $r_*$ is small. Below $l_0$ finitely many steps cost a constant.

*Scalars.* Those of $\zeta_c$ vanish in total by the choice of $N$, in each cell, by the covariance under reflections.
Those of one $\sigma_{c,S}$ sum to a number at most $\Xi_q^C$ by (11) and Lemma 1, so with the weight $\rho^{|S|}$
they contribute at most one per cell. All others are as in Generation. So the sum of the weighted scalars is at most
$Cd^4$.

*Value.* After the $\Lambda_c$ the coefficient of $\prod_{c,i}\eta_{c,i}$ is the sum of the coefficients of the
monomials in (16) in which each label occurs once and each $\tau_c$ at most once. In each cell the monomial contains
either $\zeta_c$, or at most one $\sigma_{c,S}$ and all $\eta_{c,i}$ with $i\notin S$, and there is at least one of
them. So there are at most $2^k$ possibilities per cell, and each has the weight of at least
$\rho^kM_{l_0,q}^{\theta-\epsilon'/2}$ at $s=0$. As for (6) of Limits the value of the torus is at most
$\kappa^{M_{\rm c}^4}$ with
$$
     \kappa=C\,2^k\rho^{-k}\,r_{l_0}^{-n(W)}M_{l_0,q}^{-\theta+\epsilon'/2} .
$$
This is (14). The corrected scalars are treated as in Generation. $\square$

The variable $\tau_c$ is needed for the following reason. If a set of labels connects a part of the group $c$ with
another cell, the merged array of $c$ cannot be used for the rest. Then the gain $M^{-\theta}$ of the cell is lost.
The connection was made at a level $s\ge q$ and is as small as an exponential of a power of $M_{0,q}$. The weight of
$\eta_{c,i}$ in (17) records that it has paid for the cell.

## 5. Proof of Theorems 1 and 2

**Theorem 2.** For $z=o\in\Lambda_q$ take the scalar product of (14) with $\Omega$, with $\sigma=1$ and
$\epsilon'=\epsilon$, for $W$ and for $W=1$. The number $N$ drops out in the difference. The labels in $X_o$ are not
centered. The centered product is the sum over the subsets of the cluster of products of labels with numbers
$-\omega(O(c_i,\varphi_i)_o)$, up to a number. So it is a combination of clusters with at most $k$ labels, and $d_q$
is the same combination of their vectors. The error in (3) follows, since $P_q^C\le M_{0,q}^\epsilon$. By Theorem 1 of
Short with one label $|\omega(O(c_i,\varphi_i)_o)|\le P_q^C\varepsilon_q$. So the smaller clusters change $d_q$ by at
most $P_q^C\varepsilon_q\le R^{-1}$, and the second part of (3) follows from Lemma 3. For other $z$ use the
translation of $W$, as at the end of the proof of Lemma 2 of Symmetry. $\square$

**Theorem 1.** Let $q=q(r)$ and $M=M_{0,q}$, $a_q=M^{-1}a_0$. Write
$\overline O(V_i;f)=\overline O^{[q]}(E_qI_q^{-1}V_i;f)$ with $I_q$ of Symmetry, Theorem 3. By (8) of Columns
$|I_q^{-1}V_i|\le M^{\bar w_i-4+2\epsilon'}|V_i|$, for each $\epsilon'>0$ and large $q$. The component of
$I_q^{-1}V_i$ in $V_w$ on $a_q^{|\gamma|}\partial^\gamma f$ with $f=\varphi_i^{r,z}$ is $r^{-4}$ times a sharp thin
label. So $A_r(z)$ is a sum of clusters of sharp thin labels with coefficients at most
$r^{-4k}M^{\bar\sigma-4k+2k\epsilon'}$. Apply (14) with $\psi$ the point mass at the origin, for $W$ and for $W=1$,
and center as before, where the numbers are now at most $\Xi_q^C$. The error is
$$
     r^{-4k}M^{\bar\sigma-4k+2k\epsilon'}\cdot\Xi_q^CM^{-(\varpi+1)+2\epsilon'}\le C\,r^{\varpi+1-\bar\sigma-\varepsilon'} ,
$$
by $r^{-1}\le Ca_q^{-1}\Xi_q$ and (6), if $\epsilon'$ is small against $\varepsilon'$. The field $O(d,\psi)_z$ has the
profile $\delta_0((x-z)/a_q)=a_q^4\delta_z$. So $D_r$ is the sum of the $a_q^4I_qd$, with the coefficients above. By
Lemma 3 (a) of Symmetry $I_qd\in\mathcal V_\varpi$ has components $(w,\beta)$ of at most
$M^{4-w-|\beta|+2\epsilon'}|d|$. This gives the second bound in (2). For fixed $r$ all vectors are limits on a
subsequence of the regulators that can depend on $r$. The inequality holds for every such limit.

*Uniqueness.* Let $D,D'$ both satisfy (2). Finitely many pairs $(g_j,W_j)$ separate the points of
$\mathcal V_\varpi/\mathcal N_\varpi$. Integrate the difference over $z$ with $g_j$. $\square$

## 6. The plane close to the cluster

**Proposition 2.** *Let $\epsilon'>0$, let the cluster be as in §4, without $W$, and let the distance $h$ of $o$ from
the plane satisfy $a_qM_{0,q}^{\epsilon'}\le h\le h_0$. For large interior $q$*
$$
             \|[X_o]\|\le C\,M_{0,q}^{\epsilon'}\,(a_q/h)^{\theta-\epsilon'/2} .                                                   \tag{18}
$$

*Proof.* Take cells of a fixed side as before. One face of the cell of $X_o$ is in the plane. All other faces have a
distance of at least $\delta_0$ from the cluster. In the filled torus each group $c$ has one partner $\bar c$ at the
distance $2h$ up to a constant times $a_q$, on the other side of the near face. All other distances between groups are
at least $2\delta_0$. A *pair of groups* is $\{c,\bar c\}$. Let
$$
         s_1=\min\big\{s:\ h/(b_sa_s)\ge(\log M_{0,q})^2\big\} .
$$
Then $M_{s_1,q}\ge(h/a_q)(\log M_{0,q})^{-C}$, because neighboring levels differ by ratios of at most $CL$.

*Levels $s\ge s_1$.* A set of labels with both partners reads two supports at the distance $h$, so its entries have a
cover of at least $c(\log M_{0,q})^2M_{s_1,s}^{19/20}$. This is larger than each multiple of $\log M_{0,q}+\log\Xi_q$.
So for these levels the proof of Proposition 1 applies without change, with $s_1$ in the place of $l_0$ in (17), where
$m(\mathbf I)$ counts groups, and with the cover $c(m-1)M_{0,s}^{19/20}$ for sets that meet more than one pair and
$c(\log M_{0,q})^2$ for one pair. The result at $s_1$ is: the weighted sums over the sets in one group are at most
$\rho\,\Xi_q^C$, and over the sets with $m\ge2$ at most $M_{0,q}^{-1}$.

*Levels $s<s_1$.* Keep the weights (17) constant, at their value at $s_1$. For the sets in one pair of groups use the
total norm, the sum over all roots. At $s_1$ an array of one group or of one pair has at most
$(\log M_{0,q})^C\Xi_q^C$ roots with an entry of a given cover $n$, up to a power of $1+n$. By the first line of
Columns (2) with $w=3$ the linear step has the factor $C_jL^{-3}\le L^{-29/10}$ in the total norm. This is Short,
Lemma 1 (c). The nonlinear terms are finite sums of products. So with $\rho=(\Xi_q\log M_{0,q})^{-C'}$ the weighted
total norms in one pair are at most $\rho^{1/2}M_{s,s_1}^{-29/10}$ for $s\le s_1$, by induction in the number of
labels. The scalars of one pair have the same bound. The scalars of $\zeta_c$ alone cancel with $N$. Sets that meet
several pairs obey (20) of Generation with $m$ the number of pairs, since different pairs have distances at least
$2\delta_0$, down to $l_0$, and the finitely many levels below cost a constant.

*Value.* Each cell pays $\rho^kM_{s_1,q}^{\theta-\epsilon'/2}$ as before. So
$\kappa\le C2^k\rho^{-k}M_{s_1,q}^{-\theta+\epsilon'/2}$. By (6) and $\log M_{0,q}\le M_{0,q}^{\epsilon''}$ this is
(18). $\square$

**Proof of Theorem 3.** Everything is invariant under translations. So we may take the cluster at $o\in\Lambda_q$ and
a plane of links of the grid at the distance $h$, or a slightly smaller one: the norm for the plane that is farther
away is smaller. Use (18) in place of (14) in the proof of Theorem 1. The vector $d$ is the same, since Lemma 3 does
not know the plane. The error is
$$
  r^{-4k}M^{\bar\sigma-4k+2k\epsilon'}\cdot M^{2\epsilon'}(a_q/h)^{\varpi+1-2\epsilon'}\le C\,r^{-\bar\sigma-(4k+4)\epsilon'}\,\Xi_q^C\,(r/h)^{\varpi+1} ,
$$
because $a_q\le r\,\Xi_q$ and $(a_q/h)^{-2\epsilon'}\le Cr^{-2\epsilon'}$. For small $\epsilon'$ this is at most the
right side of (4). The condition $h\ge r^{1-\varepsilon'}$ gives that of Proposition 2. The numbers: the vacuum value
of $X_o$ is at most $\|[X_o]\|$, and $\omega(\overline O(D_r;\cdot))=0$. So the number $N$ can be replaced by
$\omega(A_r)$ at the same cost. Clusters with fewer labels, which arise by centering, are treated in the same way.
$\square$

## 7. Remarks

* **Xu's hypothesis (B.5).** Xu App. D.4 derives (B.5), an expansion with a remainder in energy norm, from (D.6),
  polynomial energy bounds, and the affiliation of the fields to local von Neumann algebras. (D.6) is Theorem 3 with
  $h=\sqrt r$. The energy bounds are in `overlap_schedule_operators_dec26.md`. The affiliation is still open. In
  Euclidean form, as in Theorem 1, the expansion holds beside all separated words without it.
* **Coinciding products.** The completed products with coincidences are not treated. The note
  `overlap_schedule_coinciding_words_dec26.md` approximates them by separated words. Here the fields of the cluster
  are separated, and the expansion is in single fields.
* **No sharp power.** The numbers $\varepsilon'$ absorb the running of the fields. The true corrections are expected
  to be powers of logarithms. We do not show this.
* **Condition (5) of [PR
  1049](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1049)**, on the order of
  the product of two thin fields, is not needed with Theorem 2. That proof stays valid as it is.

## 8. Finite check

    python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_schedule_expansion_dec27.py

[The checker](check_overlap_schedule_expansion_dec27.py) uses exact numbers. It tests

* (8) and (10) for clusters of up to four labels, and the coefficient of all labels for two cells with sets of labels
  that connect them, with a control in which the condition $\tau^2=0$ is dropped;
* that the weights (17) are multiplicative, and the least weight per cell over all monomials with $k\le3$;
* a hierarchical Gaussian model, in which the step is $x\mapsto L^{-1}x+\zeta$ on polynomials. Two labels of lowest
  degree $n$ that are merged can be subtracted to every order, with the remainder $L^{-(\varpi+1)s}$. As a control,
  subtraction from the connected part alone leaves the decay $L^{-2ns}$;
* the powers in Theorems 1 and 3.

It tests no estimate of the packets.

## 9. Review

REVIEW_PLACEHOLDER

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
