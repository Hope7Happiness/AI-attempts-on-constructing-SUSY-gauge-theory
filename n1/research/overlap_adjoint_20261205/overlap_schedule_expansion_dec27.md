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
- Local `overlap_division_local_dec24.md` 4eaabd8fabdb19f3d377fe7701b94e11e091efe7
- Startup `overlap_occupied_startup_dec24.md` 71c4234fcddd2237c65bbe7ace0651e1700e4e4d
- Limits `overlap_schedule_limits_dec26.md` 6cb1cb6755310124994ad9b99596bf95b2c66336
- Common `overlap_schedule_common_dec26.md` c07cdcd69795530093b3566ba10ce8640ca61923
- Integration `overlap_schedule_step_dec26.md` 6733e4b85872a5f19ef58c725d7b51242c4d2bd8
- Operators `overlap_schedule_operators_dec26.md` 5fdc4007b02847b5bae766d53876d553a19fee4e
- Coinciding words `overlap_schedule_coinciding_words_dec26.md` 0fac319f7a4eb1078539d3226dc66b17090e126b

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

**Point masses.** For $V\in\mathcal V_{\bar w}$ and a point $x$ let $\overline O(V;\delta_x)$ be the limit of
$\overline O(V;f^{s,x})$ for $s\to0$, where $f\in C_c^\infty$, $\int f=1$ and $f^{s,x}(y)=s^{-4}f((y-x)/s)$. By
Proposition 3 the limit exists beside all other separated fields and does not depend on $f$. In the following a *profile*
is a function in $C_c^\infty$ or a point mass.

**Clusters.** Let $k\ge1$, $V_i\in\mathcal V_{\bar w_i}$, $\bar\sigma=\sum_i\bar w_i$, and let
$\varphi_1,\dots,\varphi_k$ be profiles with disjoint supports. For $0<r\le1$ and $z\in\mathbb R^4$ put
$$
   A_r(z)=\prod_{i=1}^k\overline O\big(V_i;\varphi_i^{r,z}\big),\qquad \varphi_i^{r,z}(x)=r^{-4}\varphi_i\big((x-z)/r\big) .      \tag{1}
$$
For $\varphi_i=\delta_{c_i}$ this is the product of the fields at the points $z+rc_i$. $W$ runs over words with a
fixed number of factors with fixed vectors, whose profiles have bounded norms and supports in a fixed ball, at
distances at least $\delta_0$ from each other and from $z$. $z$ runs over a bounded set.

The dimensions of one parity are $w_0,w_0+1,\dots$ with $w_0\in\{3,\frac72\}$. We also allow the order $\varpi=w_0-1$,
for which $\mathcal V_\varpi=0$.

**Theorem 1.** *Let $\varpi\ge w_0-1$ be in the parity of the cluster and $\varepsilon'>0$. For $0<r\le r_0$ there are
$D_r\in\mathcal V_\varpi$, linear in each $V_i$ and independent of $z$ and $W$, with*
$$
 \boxed{\ \big|\omega(A_r(z)W)-\omega(A_r)\,\omega(W)-\omega\big(\overline O(D_r;\delta_z)W\big)\big|\le C\,r^{\,\varpi+1-\bar\sigma-\varepsilon'}\ },\qquad
   |(D_r)_{w,\beta}|\le C\,r^{\,w+|\beta|-\bar\sigma-\varepsilon'} .                                                             \tag{2}
$$
*Here $(D_r)_{w,\beta}$ is the component in $V_w$ on the derivative $\partial^\beta$ of the profile. $r_0$ and $C$
depend on $\varepsilon'$, $\varpi$, the $\bar w_i$, bounds for the $|V_i|$, the bounded set and the class of $W$. On
the profiles they depend only through bounds for the supports, for the reciprocals of their distances, and for
finitely many derivatives of those that are functions. If $D_r$ and $D_r'$ obey (2) for all classes of $W$, then
$|D_r-D_r'|\le Cr^{\varpi+1-\bar\sigma-\varepsilon'}$ in $\mathcal V_\varpi/\mathcal N_\varpi$.*

The numbers $\varpi$ and $\bar\sigma$ are not related. For $\varpi+1>\bar\sigma$ the error tends to zero. Integration
over $z$ with $g\in C_c^\infty$ gives the smeared form, with $\overline O(D_r;g)$.

**Theorem 2.** *Let $q\to\infty$ in the interior. Let $c_i\in V_{\le w}$ and let $\varphi_i$, $\psi$ be fixed
functions in $C_c^\infty$, the $\varphi_i$ with disjoint supports, $\int\psi=1$. In the notation of Generation §2
there are $d_q\in V_{\le\varpi}$, multilinear in the $c_i$, with*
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
*The supports of $\varphi_i$ are arbitrary, for example $k$ different points of the hyperplane $x_4=0$. $C$ and $r_0$
depend on the same data as in Theorem 1.*

With $h=\sqrt r$ the right side is $r^{p}$ with $p=\frac{\varpi+1}2-\bar\sigma-\varepsilon'$. This is positive if
$\varpi\ge2\bar\sigma$ and $\varepsilon'<\frac12$. Let $\mathcal R_r$ be the cluster at $x_4=0$ minus its expansion of
the order $\varpi$. Then (4) is $\|\mathrm e^{-\sqrt r H}\mathcal R_r\Omega\|=O(r^p)$. This is Xu (D.6).

## 2. Small scales and labels

Use the notation of Generation §2: $\lambda=1+\log\log x_q$, $P_q=\mathrm e^{\lambda^3}$, $\varepsilon_q$,
$K_q=\lceil\lambda^5\rceil$, the window $q'$ with $R=M_{q',q}$, $\epsilon=\frac1{100}$, and thin fields
$O(d,\varphi)_o=O^{[q]}(E_qd;\varphi_o)$. Put
$$
        \Xi_q=\mathrm e^{\lambda^7} .                                                                                          \tag{5}
$$
For each $C$ and each $\varepsilon'>0$ and large $q$
$$
        P_q^C+R^C\le\Xi_q,\qquad \Xi_q^C\le M_{0,q}^{\varepsilon'},\qquad \Xi_s\le\Xi_qM_{q,s}^{\varepsilon'}\quad(s\ge q) .                      \tag{6}
$$
The second holds since $\log M_{0,q}\ge cx_q$. The third is proved as (2) of Short, since the derivative of
$(1+\log\log x)^7$ tends to zero.

**All small $r$.** The levels that are not interior form blocks of at most $9K_q$ levels, where $q$ is the last
interior level before the block. Indeed by Short §1 such a level has distance at most $4K$ from the end of a plateau
or from the final segment on which $h_s$ is raised. We require that the length of this segment is less than $K_q$. It
is a number of the list (3) of Integration, so this is a requirement of the kind in Common §1, like those in
Generation §2. The ratios there are at most $(1+\log\log x_s)^{1/10}$. So for each small $r$ there is an interior
level $q=q(r)$ with
$$
          r\le a_q\le r\,\Xi_q^{1/\lambda^{1/2}} .                                                                              \tag{7}
$$
For the same reason neighboring interior levels $q<q^+$ have $M_{q,q^+}\le\Xi_q^{1/\lambda^{1/2}}$.

**Admissible labels.** Let $o\in\Lambda_q$, $0<\sigma\le1$ with $\sigma^{-1}\le\Xi_q^{2/\lambda^{1/2}}$, and let
$B\subset\{|y|\le\varrho\}$ be a closed set. A label is *admissible* in $B$, if its entries at each level read only
descendants of points of $o+a_qB$, if all its scalars are subtracted, and if its arrays obey
$$
          |A_s(\{i\})|\le\Xi_q^C\,M_{q,s}^C\qquad(s\ge q).                                                                       \tag{8}
$$
$C$ is a number that does not depend on $q$, the regulators and the label. In a *cluster* of $k$ admissible labels at
$o$ the sets $B_1,\dots,B_k$ have distances at least $c\sigma$ from each other. $M$ is short for $M_{0,q}$. The first
examples are the *sharp thin labels* $O(c,\varphi)_o$ with $c\in V_{\le w}$, $|c|\le1$, and
$\varphi(y)=\partial^\alpha_y\,\varphi^0(y/\sigma)$ with $|\alpha|$ bounded and $\varphi^0$ in a bounded set of
$C_c^{\mathsf r}$. Their test norms are at most $\sigma^{-C}P_q^C$, so (8) is Short, Lemma 1 (a). For $\sigma=1$ they
are the thin labels of Generation. Other examples are in §6.

**Lemma 1.** *Let $A_s(I)$, $W_s(I)$ be the arrays and scalars of a nonempty set $I$ of labels of one cluster of
admissible labels. There is $K_0$ with $M_{q,q+K_0}\le\Xi_q$ such that for large interior $q$, uniformly in the
regulators,*

* *(a) $|A_s(I)|\le\Xi_q^C$ for $|I|\ge2$, $s\ge q$;*
* *(b) $|A_s(I)|\le\exp(-M_{q,s}^{9/10})$ for $|I|\ge2$, $s\ge q+K_0$;*
* *(c) the sum of the scalars $W_s(I)$ over all roots and all $s\ge q$, for $|I|\ge2$, and the sum of the $W_s(\{i\})$
  over all roots and all $s<q$ are at most $\Xi_q^C$.*

*For thin labels with $\sigma=1$ one can replace $\Xi_q$ by $P_q$.*

*Proof.* This is Short, Lemma 1. The cover of an entry that reads two of the sets $o+a_qB_i$ is at least
$c\sigma a_q/(b_sa_s)\ge c\sigma M_{q,s}^{19/20}/b_q$. This exceeds each multiple of
$\log\Xi_q+\log M_{q,s}+M_{q,s}^{9/10}$ if $M_{q,s}\ge(\sigma^{-1}b_q\lambda^{8})^{C}$, and we define $K_0$ by this.
With (8) the induction from (10) there gives (b). The $K_0$ steps below cost at most $(C_jL)^{K_0}\le M_{q,q+K_0}^2$,
and the factors in the products cost powers of $\Xi_q$. The bound for the scalars with $|I|\ge2$ is that of the step.
For one label and $s<q$ the scalar of a step is linear, and the first line of Columns (2), which includes the scalar,
bounds it in the total norm by $C_jL^{-3}|A_{s+1}(\{i\})|_1$. The total norm is at most $\Xi_q^C$ at $q$ by one unit
of cover, and it decays as in Short, Lemma 1 (c). $\square$

## 3. One label from several

**The density at a level.** The marked density at a level is not an exponential alone. By Startup (1), Local §1 and
Limits §3 it is $\mathrm e^{E}\mathcal P(K)$, up to numbers and an unmarked factor that does not depend on the labels,
and before the evaluation on the ket, with
$$
     E=E^0+\sum_I\eta_I(E^I+n^I),\qquad K=K^0+\sum_I\eta_IK^I ,                                                                \tag{9}
$$
where $I$ runs over the nonempty sets of labels. $E$ is a sum of regular entries, which are zero if there is a flag in
their support, and the $n^I$ are the numbers that belong to $\eta_I$ in the exponent. The exceptional entries of $K$
have a support $X$ and a nonempty set $J\subset X$ of flags. At an argument with the set $D$ of flags $\mathcal P(K)$
is the sum, over all finite sets of exceptional entries with pairwise disjoint supports whose sets $J$ have the union
$D$, of the product of these entries. The array $A(I)$ is the pair $(E^I,K^I)$. All terms with their variables are
even.

Let some of the labels form clusters $c$ of admissible labels, at the points $o_c\in\Lambda_q$, one or many. A set $I$
is *inner* if it is contained in one cluster, and otherwise *outer*. For $J\subset c$ the number $n^J$ at the level
$q$ is for $|J|\ge2$ the sum of the scalars from the levels $s\ge q$. For $J=\{i\}$ it is the part of the subtraction
that cancels the scalars of the levels $s<q$. By Lemma 1 these numbers are at most $\Xi_q^C$. For
$\varnothing\ne S\subset c$ put
$$
     \rho_{c,S}=\sum_{\pi}\pm\prod_{J\in\pi}(E^J+n^J),                                                                       \tag{10}
$$
with the sum over the partitions of $S$ and the sign of the reordering of the odd labels, so that
$\exp\big(\sum_{J\subset c}\eta_J(E^J+n^J)\big)=1+\sum_S\eta_S\rho_{c,S}$. A product of regular entries is the regular
entry of the pairs of terms, with the concatenated lists of arguments and the union of the supports. If one of its
factors vanishes at the identity, so does the product.

If exceptional entries are present, products cannot be formed entry by entry, because the support of a product
excludes other members of the packing. So we collect. A *clump* of $c$ with the label set $S\subset c$ consists of
$p\ge1$ exceptional entries of $K^{J_1},\dots,K^{J_p}$ with disjoint supports and disjoint sets $J_a\subset S$, and of
one term of $\pm\prod_{J\in\pi}(E^J+n^J)$ for a partition $\pi$ of the rest of $S$, if there is a rest. Its *core* is
$o_c$ with the supports of the regular entries. Its support is the union of the core and of the supports of the $p$
exceptional entries.

Let $\tau_c$ be even variables with $\tau_c^2=0$, and let $\Lambda$ be the linear map that puts all $\tau_c$ equal to
one, so $\Lambda(1)=\Lambda(\tau_c)=1$. Write $\zeta_c=\eta_c$ for the product of all variables of $c$ in the fixed
order, and $\sigma_{c,S}=\tau_c\eta_S$ for $\varnothing\ne S\subsetneq c$. For $S=c$ we also write $\sigma_{c,c}$ for
$\zeta_c$. Put
$$
     E'=E^0+\sum_{I\text{ outer}}\eta_I(E^I+n^I)+\sum_c\sum_{S}\sigma_{c,S}\,\rho_{c,S} .                                   \tag{11}
$$
The entries of $K'$ are the following. Take finitely many entries of $K^0$ and of the $K^I$ with outer $I$, and at
most one clump for each cluster, such that all exceptional entries in this collection, also those in the clumps, have
pairwise disjoint supports. Join two members of the collection if their supports meet. If this graph is connected, the
product of the members is an entry of $K'$. Its support and its set of flags are the unions. A clump with the label
set $S$ carries the variable $\sigma_{c,S}$. So a collection without a clump is a single entry of $K^0$ or $K^I$.

**Lemma 2 (merging).** $\mathrm e^{E}\mathcal P(K)=\Lambda\big(\mathrm e^{E'}\mathcal P(K')\big)$.

*Proof.* Fix the arguments and the set $D$ of flags. Entries are even, so their order plays no role. In a product of
variables the terms with two factors $\sigma_{c,S}$ of the same $c$ vanish, since $\tau_c^2=0$ and $\eta_i^2=0$. So on
the right, before $\Lambda$, each cluster $c$ occurs in one of three ways: with no $\sigma_{c,S}$, with one term
$\sigma_{c,S}\rho_{c,S}$ from the exponent, or with one clump in the packing. A packing for $K'$ is a collection as
above without the condition that the graph is connected: its connected components are the members of the packing,
their supports are disjoint, and conversely. On the left
$\mathrm e^{E}=\exp\big(E^0+\sum_{\rm outer}\eta_I(E^I+n^I)\big)\prod_c\big(1+\sum_S\eta_S\rho_{c,S}\big)$. Sort the
packings for $K$ by the inner entries that they contain. If a packing has no inner entry of $c$, the factor
$1+\sum_S\eta_S\rho_{c,S}$ gives the first two ways. If it has some, they form a clump together with one term of this
factor. This is the third way, and each clump arises once. After $\Lambda$ both sides are the same sum. $\square$

Without exceptional entries this is
$\exp(\sum_J\eta_Ja_J)=\Lambda\exp(\eta_c\widehat a_c+\sum_{S\ne c}\tau_c\eta_S\widehat a_S)$ with $\widehat a_S$ as
in (10).

**Bounds.** In Lemma 2 the supports and the conditions on flags are the original ones. Only afterwards the entries get
the root $o_c$, as in Generation §3. For a regular entry the point $o_c$ is then added to the set on which the cover
is counted, and not to the support. This costs a bounded number of balls. The estimates below use a fixed number of
spare units of cover at the level $q$. They are available: (8) at the level $s+1$ with the cover exponent two gives
(8) at $s$ with any fixed exponent, by one step of Columns (2) and Products (7), with another $C$. If $c$ is the only
cluster and there are no other labels, let $\widehat G_q(S)$ be the array of $\sigma_{c,S}$ in $(E',K')$, without its
number. The norm of a product is at most the product of the norms by the product test estimate of Fixed marks §3, used
for Products (7), and the cover of a connected union is at most the sum of the covers, up to a constant per member.
The members of the collection that are not in the clump are entries of $K^0$ that meet the core. A core of cover $n$
has at most $C(2b_q+1)^4n$ sites, and the hits of $K^0$ are at most $C\mathrm e^{-cS_q^2}$. So their sum costs at most
$\mathrm e^{n/8}$, and
$$
       |\widehat G_q(S)|\le\Xi_q^C .                                                                                           \tag{12}
$$
Only the value norm occurs for exceptional entries, as in Local §2.

**The linear flow.** For $s<q$ let $\widehat G_s(S)=T_s\widehat G_{s+1}(S)$, where $T_s$ is the linear step. If no
other label is present, the integral of the coefficient of $\eta_S$ is the integral of the insertion $\widehat G_s(S)$
plus a number, for each $s\le q$. This is exact, by Lemma 2 and because the step integrates one insertion. In
particular (4) of Generation holds with $B_s=0$. By Columns (2) at the lowest dimension
$$
        |\widehat G_s(S)|\le\Xi_q^C\,M_{s,q}^{-29/10}\qquad(s\le q) .                                                             \tag{13}
$$

**Lemma 3 (tuning).** *Let $\varpi$ be as in Theorem 1, $\theta=\varpi+1-\epsilon$, and $\psi\in C_c^\infty$ with
$\int\psi=1$. For large $q$ there is exactly one $d\in V_{\le\varpi}$ such that $\ell_\varpi$ of Generation, Lemma 1,
vanishes on $\widehat G_s:=\widehat G_s(c)-G_s^\psi(d)$, where $G^\psi_s(d)$ are the arrays of $O(d,\psi)_o$.
Moreover*
$$
      |d|\le\Xi_q^C,\qquad |\widehat G_s|\le\Xi_q^C\,M_{s,q}^{-\theta}\quad(s\le q) .                                              \tag{14}
$$
*For thin labels with $\sigma=1$ one has $|d|\le P_q^C$ and
$|d-\mu_\psi^{-1}(\widehat\tau^{\,0})_{\le\varpi}|\le P_q^CR^{-1/2}$.*

*Proof.* If $\varpi=w_0-1$, there is no $d$, and (14) follows from the first line of Columns (2) with $w=w_0$, as at
the end of the proof of Lemma 1 of Generation. Let $\varpi\ge w_0$. The arrays $\widehat G_s$ obey the hypotheses of
that lemma with $B_s=0$, for every $\varpi$. The constants there depend on $\varpi$, and so does the first level $r_*$
from which the readings of the dimensions $\le\varpi$ are defined. Let $\ell(d)$ be the value of $\ell_\varpi$ on
$G^\psi_s(d)$. We claim $|\ell(d)|\ge\Xi_q^{-1}|d|$. Let $|d|=1$. In the notation of (6), (7) there $B_s=0$ gives
$$
   |G^\psi_{q'}(d)|\le P_q^C\big(R^{-\theta}+|\ell(d)|\big),
$$
since the products $\mathsf M_{q'}\cdots\mathsf M_{q-1}$ are at most one. By (9) of Generation for this label, with
$\varpi$ in the place of $w$, the component of $\mu_\psi(d)$ in $V_{w'}$ is at most
$P_q^C(R^{w'-\theta}+R^{w'}|\ell(d)|+R^{-3}+R^{w'-2\varpi})$ for $w'\le\varpi$. $\mu_\psi$ is unipotent, so
$|\mu_\psi(d)|\ge c$. Hence $|\ell(d)|\ge P_q^{-C}R^{-\varpi}$, and (6) gives the claim. This is as (14) in Coinciding
words. With (12) it gives $d$ and its bound, and (5) of Generation gives (14).

*The coefficient for $\sigma=1$.* We show that (9) of Generation holds for the merged array:
$$
     \mathcal R\,\widehat G_{q'}(c)=S\operatorname{diag}(R^{-w'})\,\widehat\tau+O(R^{-2\varpi}),\qquad |\widehat\tau-\widehat\tau^{\,0}|\le P_q^CR^{-3} .        \tag{15}
$$
Take the raw fields of Short §2 at the level $t=q+2K_q$. By the proof of Lemma 2 of Generation the arrays at $q$ of
the thin labels are $\mathcal CP_q(J)$ up to $\varepsilon^*:=P_q^C(\varepsilon_q^2+L^{-K_q/20})$. The exceptional
entries are part of this error, so by (12) the clumps are too. The covariantization is multiplicative: the product of
two covariantized monomials at the same root is the covariantized product, with the union of the supports. The change
of the frame of an entry to the root $o$ costs $P_q^Ct_q$, which is also in the error of Lemma 2 there. So
$\widehat G_q(S)$ with its number is $\mathcal C$ of the form
$$
 \sum_\pi\pm\prod_{J\in\pi}\big(P_q(J)+n^\flat_q(J)\big)
$$
up to $P_q^C\varepsilon^*$, with the flat scalars $n^\flat_q(J)$ from the levels $\ge q$ for $|J|\ge2$ and
$n^\flat_q(\{i\})=0$. Indeed the number $n^{\{i\}}$ cancels the scalars of the levels $s<q$. For $q-K_q\le s$ the step
is flat up to $\varepsilon^*$, and a flat step maps the Wick polynomial of one label to a Wick polynomial without a
number. The levels $s<q-K_q$ give at most $P_q^CL^{-29K_q/10}$ by the decay of the total norm. By (18) of Short the
form above is the image of $\prod_i{:}p_i{:}_t$ under the composed flat step from $t$ to $q$: moments are sums over
partitions of products of cumulants. By Lemma 2 of Short, for one label, the linear steps from $q$ to $q'$ act on it
as flat steps. By Lemma 3 (a), (b) there flat steps compose and map Wick polynomials to Wick polynomials. By Wick's
theorem $\prod_i{:}p_i{:}_t=\sum_g{:}p_g{:}_t$ over all graphs $g$ without a line inside one label, with lines $C_t$.
So the form at $q'$ is $\sum_g{:}p_g\circ\mathsf T{:}_{q'}$ up to a number. The reading $\mathcal R$ and the map $S$
are those of Generation, Lemma 2. Here all lines are full lines $C_t$ between different labels. They are the continuum
contractions up to the relative error $C'_jL^{-2K_q}$. So the last part of the proof there, on lines
$\mathsf TC_{q'}\mathsf T^{\rm t}$, is not needed, and (15) follows. The estimate in Lemma 3 of Generation then gives
$|d-\mu_\psi^{-1}(\widehat\tau^{\,0})_{\le\varpi}|\le P_q^CR^{\varpi-\theta}\le P_q^CR^{-1/2}$. $\square$

The vector $d$ and the number that belongs to $\zeta_c$ know nothing of the other factors of a word. They are bounded
at finite regulators for each cluster. So for each cluster they converge on a further subsequence of the regulators.
$\omega$ does not change.

## 4. The volume estimate

Let $X_o$ be the product of the $k$ labels of a cluster of admissible labels at $o$, minus $(O(d,\psi)_o+N)$, with $d$
from Lemma 3. $N$ is the number for which the scalars that belong to $\zeta_c$ cancel in one cell.

**Proposition 1.** *Let $W$ be a word with supports in $x_4>0$, in a class as in §1, at distances at least $\delta_0$
from $o$. Let the distance of $o$ from the plane be at least $\delta_0$. For large interior $q$*
$$
               \|[X_oW]\|\le C\,\Xi_q^C\,M_{0,q}^{-\theta+\epsilon/2} .                                                          \tag{16}
$$
*For thin labels with $\sigma=1$ one can replace $\Xi_q$ by $P_q$.*

*Proof.* This is the proof of Proposition 1 of Generation with other weights below $q$. As there it is enough to bound
the value of the torus in which all cells contain the reflected images of $X_oW$, by $\kappa^{M_{\rm c}^4}$ with
$\kappa$ the right side of (16). There is one cluster in each cell, and we write $c$ for the cell and its cluster. A *group*
is a cluster, or one label of $W$ in one cell. $m(\mathbf I)$ is the number of groups that a set $\mathbf I$ meets.
The label $O(d,\psi)$ belongs to the variable $\zeta_c$.

*Levels $s\ge q$.* Use the exponent (14) of Generation with $d_I=0$ for $I\ne c$, the weights
$(\rho M_{q,s}^{-C_1})^{|I|}$ with $C_1$ larger than the exponents in (8) and Lemma 1, and $\rho=\Xi_q^{-C'}$. The sum
over the inner sets of one cluster is at most $\rho\,\Xi_q^CM_{q,s}^{-1/2}$. For sets that meet $m(\mathbf I)\ge2$
groups (20) of Generation holds. We use it with one more unit of cover on the output. An entry of such a set has a
cover of at least $c_0(m(\mathbf I)-1)M_{0,s}^{19/20}$. So at $s=q$
$$
     \sup_{\text{roots}}\ \sum_{m(\mathbf I)\ge2}\Omega_q(\mathbf I)\,\mathrm e^{c_0(m(\mathbf I)-1)M_{0,q}^{19/20}}\,|A_q(\mathbf I)|\le r_*+\rho .                       \tag{17}
$$

*The change of variables at $q$.* Apply Lemma 2 at the level $q$. $\Lambda$ commutes with the integration of the
levels $s<q$ and with taking the coefficient of all $\eta_{c,i}$. So below $q$ we have a density of the same kind in
the nilpotent variables
$$
        \zeta_c,\qquad \sigma_{c,S}=\tau_c\,\eta_{c,S}\ (S\ne c),\qquad \eta_{c,i}\ \text{ (from the outer sets)},              \tag{18}
$$
and the variables of $W$. The recursion (4) of Generation holds for it. Products of two variables that contain the
same label or two factors $\tau_c$ vanish. We may drop this information in the upper bounds, except in the next
remark.

*Remark.* A set of variables that belong to one cluster $c$, without a variable $\eta_{c,i}$, is $\zeta_c$ or one
$\sigma_{c,S}$. The variables $\eta_{c,i}$ only occur in sets that meet a second group, and this remains so in all
steps. So the arrays of the sets that belong to one cluster flow linearly: they are $\widehat G_s$ of Lemma 3, and
$\widehat G_s(S)$ in (13).

*Weights for $s<q$.* Give a monomial the product of the weights
$$
  \Omega_s(\zeta_c)=\rho^kM_{\max(s,l_0),q}^{\theta-\epsilon/2},\qquad \Omega_s(\sigma_{c,S})=\rho^{|S|},\qquad \Omega_s(\eta_{c,i})=\rho\,M_{0,q}^{\theta},         \tag{19}
$$
and $r_s$ of Limits (2) for the labels of $W$. The weight of a product is the product of the weights.

*Several groups at $q$.* The new weight of an outer set with $m\ge2$ in (17) is at most $M_{0,q}^{\theta km}$ times
the old one. Since $m\le2(m-1)$, half of the exponential in (17) pays for this if $q$ is large. The entries of $K'$
with variables of several groups are connected collections. Their sum is bounded by the sum over trees (1) of Fixed
marks, where the hits are those of $K^0$, at most $C\mathrm e^{-cS_q^2}$, those of the outer entries, those of the
clumps, at most $\rho\,\Xi_q^C$ in the new weights by (12), and those of the sets of labels in one group of $W$, at
most $Cr_*M_{0,q}^{-2\delta}$ by (19) of Generation. One spare unit of cover sums over the cells near a root. All hits
are small, also after multiplication with the powers of $b_q$ there, if $C'$ and $q$ are large. We take one more unit
of cover on the output. The support of an entry with variables of $m$ groups has a cover of at least
$c_0(m-1)M_{0,q}^{19/20}$, for the reason used in (17), since it contains the points $o_c$ of its clumps and points
near the other groups. So the sum $h_q$ over the sets with $m\ge2$ is at most
$(r_*+\rho)\exp(-\frac{c_0}2M_{0,q}^{19/20})$ at $s=q$.

*One group.* By (14) and (13) the sum over $\zeta_c$ and the $\sigma_{c,S}$ is at most
$\rho\,\Xi_q^C(M_{s,q}^{-\epsilon/2}+M_{s,q}^{-2})$ for $l_0\le s<q$, and at most $\rho\,\Xi_q^C$ for $s<l_0$. One
spare unit of cover sums over the cells near a root. The labels of $W$ contribute as in (19) of Generation.

*Several groups.* The arrays of the sets that contain variables of more than one group obey the recursion with the
start $h_q$. The weights change in one step by at most $L^{C\,m}$. So (20) of Generation holds for $s<q$ with the same
proof, and $h_s\le(r_*+\rho)\,\mathrm e^{-c_0M_{0,s}^{19/20}/2}$ for $l_0\le s\le q$, if $\rho$ is a sufficiently
large negative power of $\Xi_q$ and $r_*$ is small. Below $l_0$ finitely many steps cost a constant.

*Scalars.* Those of $\zeta_c$ vanish in total by the choice of $N$, in each cell, by the covariance under reflections.
Those of one $\sigma_{c,S}$ sum to a number at most $\Xi_q^C$ by (13) and Lemma 1, so with the weight $\rho^{|S|}$
they contribute at most one per cell. All others are as in Generation. So the sum of the weighted scalars is at most
$Cd^4$.

*Value.* After $\Lambda$ the coefficient of $\prod_{c,i}\eta_{c,i}$ is the sum of the coefficients of the monomials in
(18) in which each label occurs once and each $\tau_c$ at most once. In each cell the monomial contains $\zeta_c$, or
one $\sigma_{c,S}$ and all $\eta_{c,i}$ with $i\notin S$, or all $\eta_{c,i}$. So there are at most $2^k$
possibilities per cell, and each has at least the weight $\rho^kM_{l_0,q}^{\theta-\epsilon/2}$ at $s=0$. As for (6) of
Limits the value of the torus is at most $\kappa^{M_{\rm c}^4}$ with
$$
     \kappa=C\,2^k\rho^{-k}\,r_{l_0}^{-n(W)}M_{l_0,q}^{-\theta+\epsilon/2} .
$$
This is (16). The corrected scalars are treated as in Generation. $\square$

The variable $\tau_c$ is needed for the following reason. If a set of labels connects a part of the cluster $c$ with
another cell, the merged array of $c$ cannot be used for the rest. Then the gain $M^{-\theta}$ of the cell is lost.
The connection was made at a level $s\ge q$ and is as small as an exponential of a power of $M_{0,q}$. The weight of
$\eta_{c,i}$ in (19) records that it has paid for the cell.

## 5. Theorem 2, and a first form of Theorem 1

**Proof of Theorem 2.** For $z=o\in\Lambda_q$ take the scalar product of (16) with $\Omega$, with $\sigma=1$, for $W$
and for $W=1$. The number $N$ drops out in the difference. The labels in $X_o$ are not centered. The centered product
is the sum over the subsets of the cluster of products of labels with numbers $-\omega(O(c_i,\varphi_i)_o)$, up to a
number. These numbers are zero for odd labels. So it is a combination of clusters with at most $k$ labels and the same
parity, and $d_q$ is the same combination of their vectors. The error in (3) follows, since
$P_q^C\le M_{0,q}^\epsilon$. By Theorem 1 of Short with one label
$|\omega(O(c_i,\varphi_i)_o)|\le P_q^C\varepsilon_q$. So the smaller clusters change $d_q$ by at most
$P_q^C\varepsilon_q\le R^{-1}$, and the second part of (3) follows from Lemma 3. For other $z$ use the translation of
$W$, as at the end of the proof of Lemma 2 of Symmetry. $\square$

For $\psi\in C_c^\infty$, $\int\psi=1$ and a level $n$ let $\psi^{n,x}(y)=a_n^{-4}\psi((y-x)/a_n)$. The *weight* of
the component $(w,\beta)$ of $V\in\mathcal V_\varpi$ is $u=w+|\beta|$, and $V_u$ is the part of $V$ of weight $u$.
$\operatorname{cov}(A,W)$ is $\omega(AW)-\omega(A)\omega(W)$.

**Proposition 2.** *Let all $\varphi_i\in C_c^\infty$, and let $q$ be any large interior level with (7), for example
$q(r)$. There is $D\in\mathcal V_\varpi$, linear in each $V_i$ and independent of $z$ and $W$, such that for each
$\varepsilon'>0$*
$$
 \big|\operatorname{cov}(A_r(z),W)-\omega\big(\overline O(D;\psi^{q,z})W\big)\big|\le C\,r^{\varpi+1-\bar\sigma-2\epsilon},\qquad |D_u|\le C\,r^{u-\bar\sigma-\varepsilon'} .    \tag{20}
$$
*More generally let $\mathbf A$ be the product of the fields $b_iY_i$, where the $Y_i$ are the centered fields of a
cluster of admissible labels at $o=z$ and $|b_i|\le\Xi_q^Ca_q^{-\bar w_i-\varepsilon'/2k}$. Then (20) holds with
$\mathbf A$ for $A_r(z)$ and with a vector $D$ that is linear in each factor.*

*Proof.* Let $M=M_{0,q}$, $a_q=M^{-1}a_0$. Write $\overline O(V_i;f)=\overline O^{[q]}(E_qI_q^{-1}V_i;f)$ with $I_q$
of Symmetry, Theorem 3. By (8) of Columns $|I_q^{-1}V_i|\le M^{\bar w_i-4+\varepsilon''}|V_i|$ for each
$\varepsilon''>0$ and large $q$. The component of $I_q^{-1}V_i$ in $V_w$ on $a_q^{|\gamma|}\partial^\gamma f$ with
$f=\varphi_i^{r,z}$ is $r^{-4}$ times a sharp thin label with $\sigma=r/a_q$. So $A_r(z)$ is a sum of products as in
the second part, by (7). Apply (16) for $W$ and for $W=1$, and center as before, where the numbers are now at most
$\Xi_q^C$. The error is at most $\Xi_q^Ca_q^{-\bar\sigma-\varepsilon'/2}M^{-\theta+\epsilon/2}$. This is the first
bound in (20) for small $\varepsilon'$, by (6) and (7), and then for all. The field $O(d,\psi)_z$ has the profile
$\psi((x-z)/a_q)=a_q^4\psi^{q,z}$. So $D$ is the sum of the $a_q^4I_qd$, with the coefficients above. By Lemma 3 (a)
of Symmetry the component of $I_qd\in\mathcal V_\varpi$ of weight $u$ is at most $M^{4-u+\varepsilon''}|d|$. That
lemma is stated with $\epsilon$ in the place of $\varepsilon''$. Its proof gives each $\varepsilon''>0$, since the
losses there are powers of $x_q$ and factors that are at most $M^{\varepsilon''}$ for large $q$. This gives the second
bound. Other $z$ are treated with the translation of $W$. For fixed $r$ all vectors are limits on a subsequence of the
regulators that can depend on $r$. The inequality holds for every such limit. $\square$

## 6. Point masses and proof of Theorem 1

**The null fields.** $\mathcal N_\varpi$ need not be graded by the weight. Go through a basis of $\mathcal V_\varpi$
of vectors with a weight, in the order of increasing weight, and keep a vector if it is not in the span of
$\mathcal N_\varpi$ and the vectors kept before. Let $\mathcal V'$ be the span of the vectors that are kept. Then
$\mathcal V_\varpi=\mathcal V'\oplus\mathcal N_\varpi$, and the projection $\Pi$ to $\mathcal V'$ along
$\mathcal N_\varpi$ does not raise the weight: a vector that is not kept is a combination of vectors in $\mathcal V'$
of at most the same weight, up to a null field. So $\Pi$ preserves bounds of the kind $|V_u|\le Cr^{u-\kappa}$,
$r\le1$. Fix pairs $(g_j,W_j)$, with $W_j$ away from $\operatorname{supp}g_j$, such that the numbers
$\omega(\overline O(V;g_j)W_j)$ determine $V\in\mathcal V'$. Finitely many are enough.

**Change of the scale.** Let $n$ be a large interior level and $n^+$ the next one. Apply Proposition 2 to one label
$V\in\mathcal V_\varpi$ with the profile $\psi^{n^+,z}$ at the level $n$. There are linear maps $T_n$ of
$\mathcal V_\varpi$ with
$$
 \begin{aligned}
  &\big|\omega\big(\overline O(V;\psi^{n^+,x})W\big)-\omega\big(\overline O(T_nV;\psi^{n,x})W\big)\big|\le C\,a_n^{\varpi+1-u-2\epsilon}\,|V|,\\
  &|(T_nV)_{u'}|\le C\,a_n^{u'-u-\varepsilon'}|V|\qquad(V=V_u).
 \end{aligned}                                                                                                                 \tag{21}
$$
Put $T'_n=\Pi T_n$ on $\mathcal V'$. The first line also holds for $T'_n$. We claim that the block $(T'_n-1)_{u'u}$ is
at most
$$
      C\min\big(a_n^{1-2\epsilon},\,a_n^{u'-u-\varepsilon'}\big),\qquad\text{and the same for }(T'_n)^{-1}-1 .                   \tag{22}
$$
The second bound follows from (21) for $u'>u$, and otherwise it is weaker than the first. For the first integrate (21)
over $x$ with $g_j$, for $W=W_j$. The profile becomes $g_j$ up to an error at most $Ca_n$ with all derivatives, and
$\varpi+1-u\ge1$. So $|\omega(\overline O(T'_nV-V;g_j)W_j)|\le Ca_n^{1-2\epsilon}(|V|+|T'_nV-V|)$, and the choice of
the pairs gives the claim. The inverse is the Neumann series. A product of $m$ blocks from $u$ to $u'$ is at most
$C^m\min(a_n^{m(1-2\epsilon)},a_n^{u'-u-m\varepsilon'})$, because the steps that raise the weight raise it by $u'-u$
at least in total, and the others are at most one. Use the second number for $m\le2\varpi$ and the first for all
$m>2\varpi$, and change $\varepsilon'$. The same holds for a map $T_{(s)}$ that belongs to another function $f$,
$\int f=1$, in the place of $\psi$, with the profile $f^{s,x}$ at the level $n=q(s)$.

**Proposition 3.** *(a) Let $V\in\mathcal V_\varpi$. For all words $W$ of a class the limit
$\omega(\overline O(V;\delta_x)W)$ exists and does not depend on $f$. It is at most $C|V|$, and
$|\omega(\overline O(V;\psi^{n,x})W)-\omega(\overline O(V;\delta_x)W)|\le Ca_n^{1-2\epsilon}|V|$. Moreover
$\int g(x)\,\overline O(V;\delta_x)\,\mathrm dx=\overline O(V;g)$.*

*(b) Let $D\in\mathcal V_\varpi$ with $|D_u|\le r^{u}$ and $q=q(r)$. There is $D'\in\mathcal V_\varpi$, linear in $D$,
with $|D'_u|\le C\,r^{u-\varepsilon'}$ and*
$$
      \big|\omega\big(\overline O(D;\psi^{q,x})W\big)-\omega\big(\overline O(D';\delta_x)W\big)\big|\le C\,r^{\varpi+1-2\epsilon-\varepsilon'} .        \tag{23}
$$

*(c) For fixed $r$ the products $A_r(z)$ with point masses are limits of those in which each point mass $\delta_{c_i}$
is replaced by $f_i^{s_i,c_i}$, for $s_i\to0$ in any way. Proposition 2 holds for them.*

*Proof.* (a) Null fields contribute nothing, so let $V\in\mathcal V'$, $|V|\le1$. Let $B_n$ be the supremum of
$|\omega(\overline O(V;\psi^{n,x})W)|$ over these $V$, over $x$ in the bounded set and over the class of $W$. It is
finite for each $n$. By (21) and (22) $B_{n^+}\le(1+Ca_n^{1-2\epsilon})B_n+Ca_n^{1-2\epsilon}$. So the $B_n$ are
bounded. Using this in (21), (22) again, two neighboring values differ by at most $Ca_n^{1-2\epsilon}$, and
$a_{n^+}\le\frac13a_n$. So the values converge with the stated rate. The maps $T_{(s)}$ give the same limit for $f$.
The last statement follows by integration, since $\int g(x)\psi^{n,x}\mathrm dx\to g$ with all derivatives.

(b) Let $D^{(q)}=\Pi D$ and $D^{(n^+)}=(T'_n)^{-1}D^{(n)}$ for the interior levels $n\ge q$. By (22)
$$
   |D^{(n^+)}_{u'}-D^{(n)}_{u'}|\le C\sum_{u\ge u'}a_n^{1-2\epsilon}|D^{(n)}_u|+C\sum_{u<u'}a_n^{u'-u-\varepsilon'}|D_u^{(n)}| .
$$
Let $\mathsf N_n=\max_ur^{-u+2(u-w_0)\varepsilon'}|D^{(n)}_u|$. Since $u'-u\ge1$ in the second sum and
$a_q\le r\,\Xi_q$, the two sums give $\mathsf N_{n^+}\le(1+C(a_n/a_q)^{1/2})\,\mathsf N_n$. So the $\mathsf N_n$ are
bounded, since $a_{n^+}\le\frac13a_n$. This is $|D^{(n)}_u|\le Cr^{u-\varepsilon'}$ with a multiple of $\varepsilon'$
in the exponent, and the $D^{(n)}$ converge to a vector $D'$. The errors in (21) add up to at most
$C\sum_{n\ge q}\sum_ua_n^{\varpi+1-u-2\epsilon}r^{u-\varepsilon'}\le Cr^{\varpi+1-2\epsilon-2\varepsilon'}$. By (a)
the value of $\overline O(D^{(n)};\psi^{n,x})$ converges to that of $\overline O(D';\delta_x)$.

(c) Let $z=o\in\Lambda_q$, $x_i=z+rc_i$ for the point masses, and let $\bar q\ge q$ be the first interior level for
which the functions $\psi^{\bar q,x_i}$ have supports in balls about the $x_i$ that have distances at least $cr$ from
each other and from the supports of the other factors. So $M_{q,\bar q}\le\Xi_q^{2/\lambda^{1/2}}$ for large $q$. For
one of these fields let $V=V_i$, $\bar w=\bar w_i$. Work in $\mathcal V_{\varpi_1}$ with $\varpi_1=\bar w+2$. Let
$T_n$ be the maps (21) in this space that arise as limits from Lemma 3 at the point $x_i$, for all interior
$n\ge\bar q$, on a common subsequence of the regulators. The point need not be in $\Lambda_n$: take the next point of
$\Lambda_n$ and a shift of the profiles by at most one unit. Since $\omega$ is invariant under translations, (21) and
(22) hold for these maps at all $x$. For $m>\bar q$ let $V^{[m]}=\Pi V$ and $V^{[n]}=T'_nV^{[n^+]}$ for $n<m$. Then
beside all words with supports away from the ball
$$
   \overline O(V;\psi^{m,x_i})=\overline O(V^{[\bar q]};\psi^{\bar q,x_i})+\sum_{\bar q\le n<m}\mathsf Y_n,\qquad
   \mathsf Y_n=\overline O(V^{[n^+]};\psi^{n^+,x_i})-\overline O(T_nV^{[n^+]};\psi^{n,x_i}) ,                                      \tag{24}
$$
because $\overline O((1-\Pi)T_nV^{[n^+]};\cdot)$ is zero there. By (22) $|V^{[n]}|\le C|V|$, and in the same way as in
(b), with $\max_{u>\bar w}a_n^{-(u-\bar w)(1-2\varepsilon')}|V_u^{[n]}|$ in the place of $\mathsf N_n$, one has
$|V^{[n]}_u|\le C\min(1,a_n^{u-\bar w-\varepsilon'})|V|$. Here the parts of weight at most $\bar w$ feed those of a
higher weight $u$ at the level $n$ with at most $Ca_n^{u-\bar w-\varepsilon'}|V|$, and these numbers grow
geometrically from $m$ to $n$.

*Fine labels.* $\mathsf Y_n$ is the limit of labels at finite regulators, whose arrays obey Lemma 3 with $k=1$ at the
level $n$. In the units of thin labels at $n$ the coefficients are at most
$\sum_ua_n^{-u-\varepsilon'}|V_u^{[n^+]}|\le Ca_n^{-\bar w-2\varepsilon'}$. With $\theta_1=\varpi_1+1-\epsilon$ the
arrays are at most $a_n^{-\bar w-2\varepsilon'}$ times $\Xi_n^CM_{s,n}^{-\theta_1}$ for $s\le n$ and
$\Xi_n^CM_{n,s}^C$ for $s\ge n$. Put $\mu_n=M_{q,n}^{-\theta_1+1/2}$. Since $\Xi_n^C\le\Xi_q^CM_{q,n}^{1/2}$ and
$M_{s,n}=M_{q,n}/M_{q,s}$, the label $\mathsf Y_n/(a_n^{-\bar w-2\varepsilon'}\mu_n)$ obeys (8) with a constant that
does not depend on $n$. So it is admissible for the level $q$ in the ball of $x_i$, and
$$
     a_n^{-\bar w-2\varepsilon'}\mu_n\le a_q^{-\bar w-2\varepsilon'}M_{q,n}^{-1} .                                                \tag{25}
$$
The first term in (24) is a sum of sharp thin labels at $q$ with coefficients at most
$\Xi_q^Ca_q^{-\bar w-2\varepsilon'}$. So the product in which all point masses are replaced by $\psi^{m_i,x_i}$ is a
sum over clusters of admissible labels as in Proposition 2, and by (25) the sums over the $n_i$ converge uniformly in
the $m_i$. This gives (20) with constants that do not depend on the $m_i$.

*Convergence at fixed $r$.* Let $U\in\mathcal V_{\varpi_1}$. The same argument for $\overline O(U;\psi^{m,x_i})$, now
with $|U^{[n]}|\le C|U|$ only, gives coefficients at most
$|U|a_n^{-\varpi_1-\varepsilon'}\mu_n\le C_q|U|M_{q,n}^{-1/4}$, since $\theta_1-\frac12-\varpi_1>\frac14$. So beside
the other admissible labels of the cluster and beside $W$ the value of $\overline O(U;\psi^{m,x_i})$ is at most
$C_q|U|$, uniformly in $m$, by (16) with the order $w_0-1$ and the bound for $N$. For $m<m'$ the difference
$\overline O(V;\psi^{m',x_i})-\overline O(V;\psi^{m,x_i})$ is the sum of the $\mathsf Y_n$ with $m\le n<m'$ and of
$\overline O(V^{[m]}-V;\psi^{m,x_i})$ with $V^{[m]}$ formed from $m'$. By (22)
$|V^{[m]}-\Pi V|\le Ca_m^{1-2\epsilon}|V|$. So the values form a Cauchy sequence for each of the point masses,
uniformly in the others. The maps $T_{(s)}$ give the same limit for other functions $f_i$. The vectors $D$ converge on
a subsequence. $\square$

**Proof of Theorem 1.** Use Proposition 2 with the order $\varpi+1$ in the place of $\varpi$, with Proposition 3 (c)
if there are point masses. The error is at most $Cr^{\varpi+2-\bar\sigma-2\epsilon}$. Then use (23) for
$r^{\bar\sigma+\varepsilon'}D$, also with this order, which costs $Cr^{\varpi+2-\bar\sigma-3\epsilon}$. The result is
$D'\in\mathcal V_{\varpi+1}$ with $|D'_u|\le Cr^{u-\bar\sigma-2\varepsilon'}$. Drop its part of weight $\varpi+1$. By
Proposition 3 (a) this costs at most $Cr^{\varpi+1-\bar\sigma-2\varepsilon'}$. This is (2) with $2\varepsilon'$ for
$\varepsilon'$. The constants depend on the profiles only through the constants in (8) and in Lemma 1.

*Uniqueness.* Let $D_r,D_r'$ both satisfy (2) for all classes. Integrate the difference over $z$ with the functions
$g_j$ above, for $W=W_j$. By Proposition 3 (a) the numbers $\omega(\overline O(D_r-D_r';g_j)W_j)$ are at most
$Cr^{\varpi+1-\bar\sigma-\varepsilon'}$. $\square$

*A canonical choice.* Choose as many pairs as the dimension of $\mathcal V'$. Then there is exactly one
$D_r\in\mathcal V'$ with
$$
      \omega\big(\overline O(D_r;g_j)W_j\big)=\int g_j(z)\operatorname{cov}\big(A_r(z),W_j\big)\,\mathrm dz\qquad\text{for all }j .            \tag{26}
$$
By (2) it differs from any other choice by at most $Cr^{\varpi+1-\bar\sigma-\varepsilon'}$, and all statements remain
true for it. It is continuous in $r$, because the right side is. For smooth profiles this is clear, and for point
masses the limit in Proposition 3 (c) is uniform for $r$ in compact sets.

## 7. The plane close to the cluster

**Proposition 4.** *Let $\varepsilon'>0$, let the cluster be as in §4, without $W$, and let the distance $h$ of $o$
from the plane satisfy $a_qM_{0,q}^{\varepsilon'}\le h\le h_0$. For large interior $q$*
$$
             \|[X_o]\|\le C\,M_{0,q}^{\varepsilon'}\,(a_q/h)^{\theta-\epsilon/2} .                                                 \tag{27}
$$

*Proof.* Take cells of a fixed side as before. One face of the cell of $X_o$ is in the plane. All other faces have a
distance of at least $\delta_0$ from the cluster. In the filled torus each cluster $c$ has one partner $\bar c$ at the
distance $2h$ up to a constant times $a_q$, on the other side of the near face. All other distances between groups are
at least $2\delta_0$. A *pair of groups* is $\{c,\bar c\}$. Let
$$
         s_1=\min\big\{s:\ h/(b_sa_s)\ge(\log M_{0,q})^2\big\} .
$$
Then $M_{s_1,q}\ge(h/a_q)(\log M_{0,q})^{-C}$, because neighboring levels differ by ratios of at most $CL$.

*Levels $s\ge s_1$.* A set of labels with both partners reads two supports at the distance $h$, so its entries have a
cover of at least $c(\log M_{0,q})^2M_{s_1,s}^{19/20}$. This is larger than each multiple of $\log M_{0,q}+\log\Xi_q$.
So for these levels the proof of Proposition 1 applies without change, with $s_1$ in the place of $l_0$ in (19), where
$m(\mathbf I)$ counts groups, and with the cover $c(m-1)M_{0,s}^{19/20}$ for sets that meet more than one pair and
$c(\log M_{0,q})^2$ for one pair. This includes the change of variables at $q$. The result at $s_1$ is: the weighted
sums over the sets in one group are at most $\rho\,\Xi_q^C$, and over the sets with $m\ge2$ at most $M_{0,q}^{-1}$.

*Levels $s<s_1$.* Keep the weights (19) constant, at their value at $s_1$. For the sets in one pair of groups use the
total norm, the sum over all roots. At $s_1$ an array of one group or of one pair has at most
$(\log M_{0,q})^C\Xi_q^C$ roots with an entry of a given cover $n$, up to a power of $1+n$. By the first line of
Columns (2) with $w=3$ the linear step has the factor $C_jL^{-3}\le L^{-29/10}$ in the total norm. This is Short,
Lemma 1 (c). The nonlinear terms are finite sums of products. So with $\rho=(\Xi_q\log M_{0,q})^{-C'}$ the weighted
total norms in one pair are at most $\rho^{1/2}M_{s,s_1}^{-29/10}$ for $s\le s_1$, by induction in the number of
labels. The scalars of one pair have the same bound. The scalars of $\zeta_c$ alone cancel with $N$. Sets that meet
several pairs obey (20) of Generation with $m$ the number of pairs, since different pairs have distances at least
$2\delta_0$, down to $l_0$, and the finitely many levels below cost a constant.

*Value.* Each cell pays $\rho^kM_{s_1,q}^{\theta-\epsilon/2}$ as before. So
$\kappa\le C2^k\rho^{-k}M_{s_1,q}^{-\theta+\epsilon/2}$. By (6) and $\log M_{0,q}\le M_{0,q}^{\varepsilon''}$ this is
(27). $\square$

**The first form.** Everything is invariant under translations. So we may take the cluster at $o\in\Lambda_q$ and a
plane of links of the grid at the distance $h$, or a slightly smaller one: the norm for the plane that is farther away
is smaller. The vacuum value of $X_o$ is at most $\|[X_o]\|$, and centered fields have the vacuum value zero. So in
(27) the number $N$ can be replaced by the one that makes the vacuum value zero, at the same cost. Clusters with fewer
labels, which arise by centering, are treated in the same way. Lemma 3 does not know the plane. So the vector $D$ of
(20) also satisfies, for $r^{1-\varepsilon'}\le h\le h_0$ and with a multiple of $\varepsilon'$ in the exponent,
$$
   \big\|[A_r(he_4)]-\omega(A_r)\Omega-[\overline O(D;\psi^{q,he_4})]\big\|\le C\,r^{-\bar\sigma-\varepsilon'}\,(r/h)^{\varpi+1-2\epsilon} .          \tag{28}
$$
For clusters with point masses use (24), (25) and (27). The sums converge in the norm. The remaining fields
$\overline O(V^{[m]}-V;\psi^{m,x_i})$ go to zero in the norm at fixed $r$, by the last part of the proof of
Proposition 3 (c) with (27) for the order $w_0-1$ in the place of (16).

**Point masses.** The vector of a null field is zero. By (28) for one field $V=V_u$ and the maps $T'_n$ of §6
$$
   \big\|[\overline O(V;\psi^{n^+,he_4})]-[\overline O(T'_nV;\psi^{n,he_4})]\big\|\le C\,a_n^{-u-\varepsilon'}(a_n/h)^{\varpi+1-2\epsilon}|V|\qquad(a_nM_{0,n}^{\varepsilon'}\le h).   \tag{29}
$$
Let $n_h$ be the first interior level with $a_nM_{0,n}^{\varepsilon'}\le h$. There the norm of
$\overline O(V;\psi^{n_h,he_4})$ is at most $Ca_{n_h}^{-u-\varepsilon'}$, by (28) with the order $w_0-1$ for this one
field. For $n>n_h$ go down from $n$ to $n_h$ with (29) and the vectors $V^{[m]}$ of (24), which are at most
$C\min(1,a_m^{u'-u-\varepsilon'})$ in the weight $u'$. The errors add up to
$C\sum_ma_m^{-u-2\varepsilon'}(a_m/h)^{\varpi+1-2\epsilon}\le Ch^{-u-2\varepsilon'}$, because $\varpi+1-u\ge1$. Since
$a_{n_h}\ge h^{1+C\varepsilon'}$, this gives, with a multiple of $\varepsilon'$,
$$
        \big\|[\overline O(V;\psi^{n,he_4})]\big\|\le C\,h^{-u-\varepsilon'}|V|\qquad(V=V_u,\ n\ge n_h) .                              \tag{30}
$$
By (29), (30) and (22) the vectors on the left converge for $n\to\infty$. The limit is
$[\overline O(V;\delta_{he_4})]$, and it obeys (30).

**Proof of Theorem 3.** Use (28) with the order $\varpi+1$. The error is at most
$Cr^{-\bar\sigma-\varepsilon'}(r/h)^{\varpi+1}$, since $r\le h$. Replace $\overline O(D;\psi^{q,he_4})$ by
$\overline O(D';\delta_{he_4})$, with the vectors $D^{(n)}$ of the proof of Proposition 3 (b), for the order
$\varpi+1$. By (29) this costs at most
$$
   C\sum_{n\ge q}\sum_ur^{u-\bar\sigma-\varepsilon'}a_n^{-u-\varepsilon'}(a_n/h)^{\varpi+2-2\epsilon}\le C\,r^{-\bar\sigma-C\varepsilon'}(r/h)^{\varpi+1} ,
$$
because $u\le\varpi+1$. The part of $D'$ of weight $\varpi+1$ has by (30) a norm at most
$r^{\varpi+1-\bar\sigma-\varepsilon'}h^{-\varpi-1-\varepsilon'}$ and can be dropped. $D'$ without this part is the
vector $D_r$ of the proof of Theorem 1. For the canonical choice (26) the difference costs, by (30), at most
$r^{\varpi+1-\bar\sigma-\varepsilon'}h^{-\varpi-\varepsilon'}$. All this is at most the right side of (4), if one
starts with a small multiple of $\varepsilon'$. $\square$

## 8. Remarks

* **Xu's hypothesis (B.5).** Xu App. D.4 derives (B.5), an expansion with a remainder in energy norm, from (D.6),
  polynomial energy bounds, and the affiliation of the fields to local von Neumann algebras. (D.6) is Theorem 3 with
  $h=\sqrt r$ and $\varepsilon'<\frac12$. (B.5) also asks for locally integrable coefficients. The canonical choice
  (26) is continuous in $r$. The energy bounds are in Operators. The affiliation is still open. In Euclidean form, as
  in Theorem 1, the expansion holds beside all separated words without it. If the vacuum is not unique, $\mathcal H$
  is a direct integral, and Theorem 3 is a statement on the total norm. For a sequence $r_i$ that decreases like a
  geometric series it gives the same statement in almost all fibers, with a slightly smaller power.
* **Coinciding products.** The completed products with coincidences are not treated. Coinciding words approximates
  them by separated words. Here the fields of the cluster are separated, and the expansion is in single fields.
* **No sharp power.** The numbers $\varepsilon'$ absorb the running of the fields. The true corrections are expected
  to be powers of logarithms. We do not show this.
* **Condition (5) of [PR
  1049](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1049)**, on the order of
  the product of two thin fields, is not needed with Theorem 2. That proof stays valid as it is.

## 9. Finite check

    python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_schedule_expansion_dec27.py

[The checker](check_overlap_schedule_expansion_dec27.py) uses exact numbers. It tests

* Lemma 2 for two clusters of two labels on six sites, with random regular entries, numbers, exceptional entries with
  flags, unmarked exceptional entries and outer sets, for **every** set $D$ of flags. In the control the unmarked
  entries that meet a clump are not joined to it, and the identity fails;
* (10) with odd and even labels in a Grassmann algebra with explicit signs, and the identity after Lemma 2 for up to
  four labels, with a control in which the condition $\tau^2=0$ is dropped;
* the weights (19): it generates all monomials with $k\le3$ in which each label occurs once and $\tau$ at most once,
  and computes the powers of $\rho$ and $M$. In the control the weight of $\eta_{c,i}$ has no power of $M$;
* a hierarchical Gaussian model, in which the step is $x\mapsto L^{-1}x+\zeta$ on polynomials. Two labels of lowest
  degree two that are merged can be subtracted to the orders $0,\dots,6$, with the remainder $L^{-(\varpi+1)s}$. As a
  control, subtraction from the connected part alone leaves the decay $L^{-4s}$;
* the choice of $\mathcal V'$ for random null spaces: the projection $\Pi$ does not raise the weight;
* chains of the maps in (22) with random blocks of the size (22), without the small losses $\epsilon,\varepsilon'$ and
  divided by the number of blocks: the bounds for the inverse, for $D^{(n)}$ in Proposition 3 (b), and for $V^{[n]}$
  in (c);
* separately, elementary inequalities between the exponents in the proofs of Theorems 1 and 3 and in (25). They are
  arithmetic only.

It tests no estimate of the packets and not the estimates in Propositions 1 to 4.

## 10. Review

Two separate agents of the same model family as the author read the note against the cited files, one after the other.
They share blind spots with the author.

The first one read an earlier version. It found no false theorem, but three gaps: fields at a point were used without
a definition and without uniform bounds; the change of variables was made as if the density were an exponential, while
it has a factor with exceptional entries; and a lemma of Generation was used with a loss that its proof does not give.
§3 with Lemma 2, §6 and the parts of §7 on point masses were written after this reading.

The second one read the version with these repairs and tried to refute it. It found no error and no gap. It asked for
nine small additions: where the point $o_c$ is added, the spare units of cover, the hits of the labels of $W$, the
unmarked factor of the density, the level in Proposition 2, the convergence in the norm in §7, the sign of $N$, and
two points on the checker. These are in the text now, and they have not been read again. It verified Lemma 2 with its
own program on seven sites for all sets of flags, and by hand the bounds (12), (18), (19), Lemma 3, §5, §6 and §7.

The estimates of the cited packets were taken as given by both. A review by another model family is needed, above all
of Lemma 2, Propositions 1 to 4 and the treatment of point masses. The note supports no grade.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
