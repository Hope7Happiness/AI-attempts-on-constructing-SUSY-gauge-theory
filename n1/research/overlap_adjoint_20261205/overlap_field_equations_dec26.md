# The two field equations and their contacts

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2 and E12.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **aa5daab0888b72211b8011925c89fa66ad3d0ad8**. Use
[the words note](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**,
[the supercurrent note](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[the note on composite contacts](overlap_composite_contacts_dec25.md),
blob **02e29204efe6f5ff3735143eb36d3046fb870056**,
[the step note](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the collisions note](overlap_composite_collisions_dec25.md),
blob **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**,
[charged powers](overlap_charged_powers_dec25.md),
blob **0becea78f48aaa7516c8513f9be4e1d338b00cfa**,
[the witness note](overlap_running_witness_dec25.md),
blob **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**,
[the phase note](overlap_current_phase_dec25.md),
blob **74ff4c73469dbef9ecc1b11e5e54a8da1c763000**,
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**,
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the note on coinciding points](overlap_coinciding_ward_dec25.md),
blob **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**,
[the note on contacts](overlap_current_contacts_dec26.md),
blob **45912f1080e1fef6680f00a638a5fa509117777d**, and
[the note on conserved currents](overlap_conserved_currents_dec26.md),
blob **615d342cca4de3ea3dff06cbdcb0570065708cfa**.

The lattice theory has two field equations, of the gluino and of the gauge field.
[The supercurrent note](overlap_supercurrent_separated_dec25.md) uses one combination of them at separated points. Here we follow each of them into the one functional $\omega_\infty$ on four-space, and ask for the contacts beside products of bilinears and currents that can coincide. For the gluino equation multiplied by a gluino, and for the divergence of the current, we have answers at coincidences. For the gauge equation by itself we have them at separated points only.

* **One functional.** At the cutoff both equations, with all their contacts, are integrations by parts in one integral. The
  contacts are the variations of the fields (Lemma 1).
* **The gluino equation counts gluinos.** Contract the gluino equation with the gluino and insert it into a renormalized product of bilinears and
  currents. The value is the product with the number of gluinos of each field as a weight, plus explicit numbers. This holds at all coincidences. The insertion plus these numbers has the corresponding limit in $\omega_\infty$ (Theorem 1). For each chirality it holds if no two of the currents have the same charge.
* **Both equations survive in the channel of the supercurrent, at separated points.** The fields of dimension $\frac92$ in this channel that vanish at separated points
  form a space of dimension four, two of them by summation by parts and two from the two lattice equations. One of the
  latter is $\partial_\mu J_\mu=0$. The other one expresses the field with the quantum numbers of
  $(\nabla_\mu F_{\mu\nu})\gamma_\nu X$ by the divergence of the second current of the channel (Theorem 2).
* **Which contacts mean something.** At dimension four there are the gluino equation multiplied by a gluino and link identities. For an equation that contains a field without a total derivative the contacts beside bilinears and currents depend on the scheme, and in one scheme they are all zero. For a conserved current the contact without
  derivatives is the same in every scheme. By [the note on conserved currents](overlap_conserved_currents_dec26.md) these are only
  $J$, $\bar J$ and $\Theta$ (Theorem 3).

Equations with open color, the equations of dimension $\frac92$ with other spins, and products with several fields of
dimension four or more are not treated. The result is conditional on the packets cited and on their November inputs.
Spin is antiperiodic on all four axes. No grade is changed here.

## 1. One integral for both equations

**The letters.** By (2), (3) of the words note the centered letter $X$ is, in field order, the sum
$$
      \psi=\lambda+\chi,\qquad\text{with the weight}\qquad e^{\frac12\lambda^TCD(U)\lambda-\frac12\chi^TC\chi}\,d\lambda\,d\chi .                               \tag{1}
$$
$\chi$ is an auxiliary field without propagation. $C$ is site-diagonal, antisymmetric and
independent of the links, and $CD$ is antisymmetric. So for each polynomial $E(U,\psi)$ in the
letters with coefficients that depend on the links
$$
   \omega_{d,N}(E)=\mathcal Z^{-1}\int d\mu(U)\int d\lambda\,d\chi\ e^{\frac12\lambda^TCD\lambda-\frac12\chi^TC\chi}\,E(U,\lambda+\chi),                               \tag{2}
$$
where $d\mu$ is the gauge weight with the Haar measure. A product $\mathsf R\,E$ of a polynomial
$\mathsf R(U,\lambda,\chi)$ with $E$ is the integral with both factors. This is the prescription
for the insertion of the equations below. Nothing is changed in the definition of the products
$E$.

**Lemma 1.** *Let $E(U,\psi)$ be a polynomial, $\partial_i$ the left derivative with respect to
$\psi_i$ and $\mathcal X$ a link derivative as in (9) of the supercurrent note, at fixed letters.
For any function $q(U)$, any slot $i$ and any function $g$ of the sites*
$$
 \begin{aligned}
   &(a)&\omega_{d,N}\big(q\,(CD\lambda)_i\,E\big)&=-\,\omega_{d,N}\big(q\,\partial_iE\big),\\
   &(b)&\omega_{d,N}\big(\psi_i\,[\mathcal X\log\mu+\tfrac12\lambda^TC(\mathcal XD)\lambda]\,E\big)&=-\,\omega_{d,N}\big(\psi_i\,\mathcal XE\big),\\
   &(c)&\omega_{d,N}\big(\mathsf Y^\pm_N(g)\,E\big)&=\omega_{d,N}\big(\delta^\pm_gE\big),\qquad
        \mathsf Y^\pm_N(g)=-\lambda^TCP_\pm gD\lambda+\chi^TCP_\pm g\chi+2\operatorname{tr}(P_\pm g).
 \end{aligned}                                                                                                                                          \tag{3}
$$
*Here $\delta^\pm_g$ is the derivation that replaces each letter $\psi_j$ by $(P_\pm g\psi)_j$. In
(b) the link component is the same in $\psi_i$ and $\mathcal X$, as in the force there, and
$\mathcal X\log\mu$ stands for the derivative of the weight, also where the weight vanishes.*

*Proof.* (a) The integral of $\partial_{\lambda_i}(e^{\frac12\lambda^TCD\lambda}E)$ is zero, and
$\partial_{\lambda_i}\frac12\lambda^TCD\lambda=(CD\lambda)_i$. (b) Haar measure is invariant, the
letters are integration variables, and the derivative of the adjoint matrix vanishes at the
repeated index. (c) Since $CP_\pm=P_\pm^TC$ one has
$-\lambda^TCP_\pm gD\lambda=-\sum_i(P_\pm g\lambda)_i(CD\lambda)_i=\sum_i(CD\lambda)_i(P_\pm g\lambda)_i$.
By (a), with $\lambda$ in the polynomial, this gives
$-\sum_i\partial_{\lambda_i}(P_\pm g\lambda)_iE=-\operatorname{tr}(P_\pm g)E+\sum_i(P_\pm g\lambda)_i\partial_iE$.
For $\chi$ the exponent has the other sign, $(C\chi)_iE$ gives $+\partial_iE$, and
$\chi^TCP_\pm g\chi=-\sum_i(C\chi)_i(P_\pm g\chi)_i$ gives
$-\operatorname{tr}(P_\pm g)E+\sum_i(P_\pm g\chi)_i\partial_iE$. The sum acts on $\psi$. $\square$

*Relation to the rows of the packets.* In (b) $E$ is differentiable in the links. Take (a) with
$q=2(ht_N)^{-1}$ times the components of $\gamma(F)C^{-1}$ at the same site, summed over the
slots, and (b) with $\psi_i\to\lambda_i$, the factor $\frac{g^2}2(ht_N)^{-1}$ and $\gamma_\nu$.
The left sides are then the rows $\mathcal E_1,\mathcal E_2$ of (9) there in the letters
$\lambda$, **summed over both charges**. ((b) holds in the same way with $\lambda_i$ in place of
$\psi_i$ on both sides.) The rows of (9) are written in the centered letters and keep one charge.
The one-slot row (9a) there comes from the contractions of $\chi$ within the row. The two charges
can be separated only in the centered letters, where the charge is conserved modulo four. In the
letters $\lambda$ this rule fails at coinciding points, because the propagator $C^{-1}$ of $\chi$
connects equal chiralities. For example
$$
   \omega_{d,N}\big((P_+DP_-\lambda)_i\,E\big)=-\omega_{d,N}\big((P_+C^{-1}\partial E)_i\big)-\omega_{d,N}\big((P_+DP_+\lambda)_i\,E\big),
$$
and the last term is not zero for a word $E$ of charge $+1$ near $i$. So beside coinciding fields
(a) and (b) are used for the full rows. The factor $\mathrm i^k$ between operator and field order
for a word of $k$ letters is that of words (3). It is included in (2), which is in field order.
Beside words at a positive distance the contacts are zero, up to the exponentially small terms
with the kernel $D$ in (10) there. For words of $X$ at the same point the deletion equations (1)
and (4) of [the note on composite contacts](overlap_composite_contacts_dec25.md) have more terms.
They come from the contractions of $\chi$ between the row and $E$, and they are the difference of
the two prescriptions. Their kernels $(1-D)C^{-1}$, $\mathcal XD$ and $(\mathcal XD)C^{-1}$
decrease exponentially but are not confined to one site. The bracket
$\frac12\lambda^TC(\mathcal XD)\lambda$ is a sum over all slots, with such a kernel.

So in one integral the contact of the gluino equation removes a letter and puts the coefficient of
the equation in its place. The contact of the gauge equation varies the links. The combination (c)
is the infinitesimal change of scale of the letters of one chirality.

## 2. The gluino equation counts gluinos

Let $n_\pm(O)$ be the number of letters of chirality $\pm$:

| Field | $\varphi$ | $\bar\varphi$ | $R_\mu$ | elements of $V_{7/2}$ of charge $-1$, as $J$ | elements of charge $+1$, as $\bar J$ |
|---|---|---|---|---|---|
| $(n_+,n_-)$ | $(2,0)$ | $(0,2)$ | $(1,1)$ | $(0,1)$ | $(1,0)$ |

and $n=n_++n_-$. Let $T_N$ be the product of Lemma 1 of the note on coinciding points at the
cutoff $N$ and period $d$, and $T$ its limit.

**Theorem 1.** *Let $O_1,\dots,O_m$ be bilinears and elements of $V_{7/2}$ in the table, $g$
smooth with compact support, $\Phi$ as there and $W$ a word separated from both supports. Then*
$$
 \boxed{\ \omega_{d,N}\big(\mathsf Y_N(g)\,T_N(O_1\cdots O_m)(\Phi)\,W\big)
     =\omega_{d,N}\big(T_N(O_1\cdots O_m)(n_g\Phi)\,W\big)-\mathsf n_N\ },\qquad n_g=\sum_{i=1}^mn(O_i)\,g(y_i),                                                       \tag{4}
$$
*for $\mathsf Y_N=\mathsf Y^+_N+\mathsf Y^-_N$, exactly at each cutoff for which $a_N$ is small
against the distance of the supports. Here*
$$
   \mathsf n_N=\sum_{|B|\ge2}\epsilon_B\,\omega_{d,N}\big(T_N(O_{B^c})(\nu_B^N[n_g^B\Phi])\,W\big),\qquad n_g^B=\sum_{i\in B}n(O_i)g(y_i),
$$
*and $\nu^N_B$ is the number with which the set $B$ enters $T_N$, with its sign, as a functional
of the positions in $B$. $\mathsf n_N$ is zero if $\Phi$ vanishes near all coincidences. The right
side without $\mathsf n_N$ converges, on the subsequence of $\omega_\infty$, first in $N$ and then
in $d$. So*
$$
      \lim\Big[\omega_{d,N}\big(\mathsf Y_N(g)\,T_N(O_1\cdots O_m)(\Phi)\,W\big)+\mathsf n_N\Big]=\omega_\infty\big(T(O_1\cdots O_m)(n_g\Phi)\,W\big).                                        \tag{5}
$$
*For $\mathsf Y^\pm_N$ and $n_\pm$ the limit (5) holds, with other functionals $\nu_B^N$ in
$\mathsf n_N$ for the sets $B$ that contain $\varphi$ or $\bar\varphi$, if no two of the $O_i$ are
currents of the same charge.*

*Proof.* By (11) of the products note $T_N(O_1\cdots O_m)$ is a sum over partitions. Each set $B$
contributes a bare stencil, a number, or both, all evaluated at one site. The sets with one
element give the bare fields $O_i$, with mean zero: the mean of $\varphi,\bar\varphi$ and of the
currents vanishes by charge and parity, and that of $R_\mu$ by the signed permutations. A set with
$|B|\ge2$ gives a stencil of dimension $w'\le4-\sigma_B$, by Lemma 1 (a) of the note on coinciding
points. Here $\sigma_B$ is a sum of numbers $1$ and $\frac12$. So $w'\ge3$ is possible for
$\sigma_B=1$ only, that is for a pair of currents, and then the stencil is a bilinear on the
profile $\Phi|_B$.

The raw stencils of the bilinears and of $V_{7/2}$ have all their letters at the site $o$ at which
the profile is evaluated. So $\delta_g=\delta^+_g+\delta^-_g$ multiplies a bare field $O_i(f)$ by
its number of letters and by $g(a_No)$, that is $\delta_gO_i(f)=n(O_i)\,O_i(gf)$. For a pair of
currents the bilinear has two letters, and $2g(y)\,\Phi|_B=(n_g^B\Phi)|_B$, because each current
has one. For a set with a number $\delta_g$ gives zero, and the term $\nu_B^N[n^B_g\Phi]$ of the
product on the right of (4) is not there. $W$ contains no letter in $\operatorname{supp}g$. With
(3) (c) this is (4). The sum over the partitions of $B^c$ is again a product $T_N$. The numbers
are Taylor coefficients of $\Phi$ at coincidences, by Lemma 1 (b) there. The convergence is that
of the products.

*One chirality.* By charge an element of $V_{7/2}$ of charge $-1$ contains letters of minus
chirality only, and $R_\mu$ is a multiple of its raw stencil. By Lemma 2 of the algebra note
$\varphi=\mathsf M_+$, and by (15), (16) of the witness note its bare vector at the cutoff $N$ is
$A_N(v_++o(1)v_-)$. So $\delta^+_g\varphi(f)=2\varphi(gf)-2\varepsilon_N\,\mathsf v(gf)$, where
$\varepsilon_N\to0$ and $\mathsf v$ is the bounded label with the bare vector $A_Nv_-$. In (4) the
second term occurs in the ordinary product with the other factors. A set of $\mathsf v$ and other
labels has no subtracted field, because $\mathsf v$ is a bilinear. So this product is
$T_N(\mathsf v\cdots)$ minus products of $T_N$ with the numbers $\nu_B^N(\mathsf v,\ldots)$. The
first part is bounded and has the factor $\varepsilon_N$. The numbers can be large, and
$\varepsilon_N$ is only a power of $1/N$. So we put $\varepsilon_N\nu^N_B(\mathsf v,\ldots)$ into
$\mathsf n_N$. It vanishes too if $\Phi$ vanishes near coincidences. The bilinear that is
subtracted for two currents of opposite charge is neutral, so it is a multiple of $R$, with
$(1,1)$ letters. For two currents of the same charge it could contain both $v_+$ and $v_-$, and we
have no bound for the wrong one. $\square$

**The auxiliary field.** One can also insert the equation without the term of $\chi$.

**Lemma 2.** *(5) holds, with other functionals $\nu_B^N$ in $\mathsf n_N$ and with sets $B$ of
one element too, for $-\lambda^TCP_\pm gD\lambda+\operatorname{tr}(P_\pm g)$ in place of
$\mathsf Y^\pm_N(g)$, under the same condition on the currents.*

*Proof.* The difference is the insertion of $\chi^TCP_\pm g\chi+\operatorname{tr}(P_\pm g)$. By
the proof of Lemma 1 it replaces one letter $\psi_j$ of $E$ by $(P_\pm g\chi)_j$. The contraction
of $\chi$ with another letter $\psi_k$ is $(C^{-1})_{jk}$, which is a constant matrix at one site.
So the difference deletes two letters of $E$ at the same site, with a constant coefficient. If
both are in one bilinear the result is a number, a functional of $\Phi$ and $g$ with one set
$B=\{i\}$, or $B$ a pair of currents. If they are in two blocks $B,B'$ of a partition, the two
stencils are joined at one site. Two bilinears give a raw bilinear, a bilinear and a current a raw
current, and two currents a stencil $F_p\cdot F_{p'}$, on the profile $\Phi|_{B\cup B'}$. Let
$w,w'$ be the dimensions of the two labels. The joined one has the dimension $w''=w+w'-3$. By (12)
of the step note and (3) of charged powers the bare vectors of the two labels are at most
$C_\varepsilon L^{-(4-w-\varepsilon)N}$ and $C_\varepsilon L^{-(4-w'-\varepsilon)N}$ relative to
the raw stencils at each site. Since $(4-w)+(4-w')=(4-w'')+1$, and by the bound on the inverse
lifts in the proof of Lemma 1 of the note on coinciding points, the joined label is $a_N^{4/5}$
times a bounded vector $k_N$ at level zero of dimension $w''$, up to its mean. For
$F_p\cdot F_{p'}$ the inverse lift also gives a derivative of a bilinear, which costs $L^{N/10}$
more at most and is included in the exponent. A bilinear without derivative does not occur, by the
charge and the inversion.

The joined label $K$ is not subtracted against the others. By the definition of $T_N$ the ordinary
product is
$$
       K\cdot T_N(O_A)=T_N(K\,O_A)-\sum_{\varnothing\ne I\subset A}\pm\,c_N(K,O_I)\cdot T_N(O_{A\setminus I}),
$$
where $c_N(K,O_I)$ is the stencil and the number that $T_N$ subtracts for the set $\{K\}\cup I$. A
stencil of dimension $w'\ge3$ occurs only with $w'\le4-\sigma_K-\sigma_I$. With
$\sigma_K\in\{0,\frac12,1\}$, $\sigma_I\ge\frac12$ and the parity this is $w'=4-\sigma_K-\sigma_I$
in all cases. So by (5) there it is $L^{\kappa N}$ times a bounded label of dimension $w'$. Use
this identity again for the products on the right. After at most $m$ steps the difference is a sum
of products $T_N$ with at most one label of dimension four and coefficients at most
$C\,a_N^{4/5}L^{m\kappa N}$, and of numbers times $T_N(O_{B^c})$. The products are bounded
uniformly in $N$ by Theorem 2 of the products note. For small $\kappa$ the first part tends to
zero at each $d$, and it is zero in the double limit. $\square$

So the auxiliary field has no part in the limit, except in numbers.

## 3. Both equations in the channel of the supercurrent

**Rows.** Fix plus output spin. We use §§3–5 of the supercurrent note. A channel array has the
readings $c=(v,x)\in\mathbb C^2\oplus\mathbb C^3$ of (4) there: $v$ belongs to the currents
$S_\mu,T_\mu$ of (7) there on the profile $a\,\partial_\mu f$, and $x$ to the fields $O_1,O_2,O_3$
on $f$. There $O_1$ and $O_2$ are the lattice divergences of $S$ and $T$, and $O_3$ is
$\sum(\nabla_\mu F_{\mu\nu})\cdot\gamma_\nu X$. Let $O_N(c;f)$ be the bare field whose array has
the readings $c$ at level zero. By (8) there its array at the level $s$ is
$$
     \mathcal D_s\big[(\mathcal M_0\cdots\mathcal M_{s-1})^{-1}c\big],\qquad\text{of norm at most }K_A\,(2L^{1/2})^s\,|c| .                       \tag{6}
$$
After the cutoff limit its values with words $W$ separated from $\operatorname{supp}f$ are bounded
by $C_{f,W}|c|$ uniformly in $d$, and they converge on a further subsequence, by Theorem 3 of [the
collisions note](overlap_composite_collisions_dec25.md). Write $O(c;f)$ for the limit.
$O((v,0);f)$ is the current $J^v_\mu=v_1S_\mu+v_2T_\mu$, normalized at level zero, on the profile
$a_0\partial_\mu f$.

**Theorem 2.** *Let $\mathcal N_+\subset\mathbb C^5$ be the set of the $c$ with
$\omega_\infty(O(c;f)W)=0$ for all $f$ and all $W$ separated from $\operatorname{supp}f$.*

*(a) $\dim\mathcal N_+=4$. Along the subsequence $\mathcal N_+$ is the limit, first in $N$ and
then in $d$, of the spaces
$\mathcal P_{d,N}=\mathcal M_0\cdots\mathcal M_{N-1}\operatorname{span}\{w_1,w_2,n_1,n_2\}$. Here
$w_i=(0,x(\mathcal E_i))+O(1/L)$ are the vectors of the two field equations in the proof of
Theorem 3 there, and $n_j=(e_j;e_j,0)$ are the two identities of summation by parts.*

*(b) Let $u_\infty$ be the vector of $J$, and $J'=J^{v'}$ with $v'\notin\mathbb Cu_\infty$. There
is a linear form $\ell$ on $\mathbb C^3$ such that for all $x$, $f$ and separated $W$*
$$
   \partial_\mu J_\mu=0,\qquad \omega_\infty\big(O((0,x);f)\,W\big)=\ell(x)\,\omega_\infty\big(J'_\mu(\partial_\mu f)\,W\big) ,                                                    \tag{7}
$$
*and these four relations span $\mathcal N_+$. The same holds for minus output spin.*

*Proof.* *Four null vectors.* By the proof of Theorem 3 of the supercurrent note the array of
$\Delta^i=\mathcal E_i-\mathcal D_N[w_i]$ at the level $s$ is at most $K'(CL^{-3/2})^{N-s}$. By
(11) there $x(\mathcal E_1)\to(1,0,1)$ and $x(\mathcal E_2)\to(0,0,1)$. By (14) there, with the
correction in §5 of the note on composite contacts, $\sum_o\mathcal D_N^o[n_j]\,(f)$ consists of
currents on profiles of size $a_N^3$ relative to the stencils. The vectors $w_1,w_2,n_1,n_2$ are
linearly independent for $L$ large, and their Gram determinant is bounded from below.

Let $c\in\mathcal P_{d,N}$ with $|c|=1$. By $\|\mathcal M_s^{-1}\|\le2L^{1/2}$ the bare vector of
$O_N(c;f)$ is a combination of the four with coefficients at most $C(2L^{1/2})^N$. So $O_N(c;f)$
is a sum of three kinds of terms with these coefficients.

* The rows $\sum_of(a_No)\mathcal E_i(o)$. By (10) there they contribute at most
  $C(2L^{1/2})^Ne^{-c\delta_0/a_N}$.
* The differences $-\Delta^i(f)$. With the coefficient their arrays are at most
  $K''(2C/L)^N(L^{3/2}/C)^s$ at the level $s$. This is (17) there, and by the last part of the
  proof there they contribute at most $C_{W,d,f}(2C/L)^N$.
* The currents from summation by parts. Transported to level zero they have the size
  $C_f(2L^{1/2})^N\cdot a_N^3\cdot(2L^{1/2})^N$, that is $C_f'(4L^{-2})^N$.

So $|\omega_{d,N}(O_N(c;f)W)|\le C_{W,d,f}\,\epsilon_N$ with $\epsilon_N\to0$, uniformly on the
unit sphere of $\mathcal P_{d,N}$. Take limits of the subspaces first in $N$ and then in $d$. Each
limit point has dimension four and lies in $\mathcal N_+$. The limits in $N$ exist for large $d$:
see below.

*Not five.* By §4 of [the phase note](overlap_current_phase_dec25.md) the divergence of $J^v$
vanishes at separated points only for $v\in\mathbb Cu_\infty$. So $(v',0)\notin\mathcal N_+$ and
$\dim\mathcal N_+=4$. Take one pair $(f,W)$ with $\omega_\infty(J^{v'}_\mu(\partial_\mu f)W)\ne0$.
The same is true for $\omega_d$ and large $d$. So for these $d$ the space of the $c$ that vanish
in $\omega_d$ has dimension four as well, all limit points in $N$ are equal to it, and the limit
in $N$ exists. In the same way all limit points in $d$ are equal to $\mathcal N_+$.

*(b)* The projection of $\mathcal N_+$ to the coordinates $x$ has the kernel
$\{(v,0)\in\mathcal N_+\}=\mathbb C(u_\infty,0)$. So its image has dimension three. For each $x$
there is a vector $(v,x)\in\mathcal N_+$, unique up to $\mathbb Cu_\infty$. Write
$v=-\ell(x)v'/a_0$ modulo $u_\infty$. $\square$

So in the limit neither equation is lost, and they do not become one. In the classical theory
$O_3$ vanishes by the gauge equation. Here it is $\ell(e_3)\,\partial_\mu J'_\mu$. We do not
compute $\ell$.

## 4. The contacts of an equation

**Equations of dimension four.** Let $\mathcal V=V_3\oplus V_4\oplus(V_3\otimes\mathbb R^4)$ as in
the action note, and $\mathcal N\subset\mathcal V$ the null vectors. By Lemma 1 of the algebra
note $\dim\mathcal N=40$ and $\mathcal N\cap V_3=0$, and $\mathcal N$ is the limit of $24$ link
identities and of the $16$ spin components of the gluino equation multiplied by one letter, (10)
there for the charge zero and (22) of the action note for the charge $\pm2$. So these are all
equations at dimension four. The gauge equation is not among them. $\mathcal N$ is invariant under
the charge and under the rotation by $-1$. For each charge these have opposite signs on $V_3$ and
on $V_4\oplus(V_3\otimes\mathbb R^4)$. So $\mathcal N$ is the sum of its parts in the two spaces,
and the first part is zero. Write $n=(v,w)$ with $v\in V_4$ and $w\in V_3\otimes\mathbb R^4$, and
$n(f)=O(v;f)+O(w;f)$.

**Lemma 3.** *The projection $\mathcal N\to V_4$, $(v,w)\mapsto v$, is injective.*

*Proof.* If $v=0$, then a combination $\sum_{\rho,i}w_{\rho i}\,\partial_\rho O_i$ of the
derivatives of the six bilinears vanishes at separated points. By the proof of Lemma 2 of the note
on conserved currents the $24$ fields $\partial_\rho O_i$ are linearly independent modulo
$\mathcal N$. So $w=0$. $\square$

In the free theory this is false. There $\partial\!\cdot\!R^0=0$ is an equation with $v=0$.

**Theorem 3.** *Let $O_1,\dots,O_m$ be elements of $V_3$ and $V_{7/2}$, and $T$ the scheme of
Lemma 1 of the note on coinciding points. In (a) one of the $O_i$ can also be in $V_4$.*

*(a) For $n\in\mathcal N$, all $\Phi$ and all $W$ separated from its support*
$$
     \omega_\infty\big(T(n\,O_1\cdots O_m)(\Phi)\,W\big)=\sum_{\varnothing\ne I}\pm\,\omega_\infty\big(T(C_I\,O_{I^c})(\Phi)\,W\big) .                 \tag{8}
$$
*Here $C_I=C_I(n;O_I)$ is a local field on the diagonal of the positions of $n$ and $O_I$, of the
form (3) there, and a term of dimension $w'$ with $k$ derivatives has $w'+k\le4-\sigma_I$. So
besides numbers only the terms of the following table occur.*

| Labels at the point of $n$ | $4-\sigma_I$ | Local terms |
|---|---:|---|
| one bilinear | $3$ | bilinear |
| one current | $\frac72$ | field of $V_{7/2}$ |
| two currents | $3$ | bilinear |
| one field of $V_4$ | $4$ | field of $V_4$, bilinear with at most one derivative |
| one field of $V_4$ and one bilinear, or two currents | $3$ | bilinear |
| one field of $V_4$ and one current | $\frac72$ | field of $V_{7/2}$ |
| other sets | $\le\frac52$ | none |


*(b) There is a finite renormalization $T^u$ of $T$, in the sense of (4) there and with the bound
in (a), that changes only products with a label in $V_4$, and for which*
$$
              T^u(n\,O_1\cdots O_m)=0\qquad\text{for all }n\in\mathcal N,\ m\ge0\text{ and all }O_i .                                                  \tag{9}
$$

*(c) Let $j\in\mathbb C^4\otimes V$ with $V=V_{7/2}$ or $V=\mathcal V$ be conserved at separated
points. In every scheme the part of the contact of $\partial_\mu j_\mu$ with $O_i$ that has no
derivative on the position of $j$ is the flux $\mathsf q_jO_i$. If the flux vanishes on the
bilinears, then $j$ is an improvement $\partial_\rho\Sigma_{[\mu\rho]}$ up to null fields, and
$T^u(\partial_\mu j_\mu\,O_1\cdots O_m)=0$.*

*Proof.* (a) This is the proof of Theorem 1 of the note on coinciding points, with $n$ in place of
the divergence of $j$. We list the differences. For $m=0$ (8) is $n\in\mathcal N$. The support
argument and the localization are the same. The label $v$ has $\sigma=0$, and a derivative of a
bilinear has $\sigma=1$ and costs $a_q^{-1}$ on the localized function. So (11) there becomes
$e_k=\sigma_{\{1..m\}}+k\ge0$, also with one $O_i\in V_4$, and there are no exceptional cases. At
most two labels have dimension four, as Lemma 2 there requires. By the second part of (7) there
the component of dimension $w'$ is at most $p_qL^{q/8}a_q^{e_k-(4-w')}$. For a derivative of a
bilinear there is a further factor $L^{q/10}$. All exponents are multiples of $\frac12$, so it
tends to zero if $e_k>4-w'$. The step from the limits to a local field and the bound for numbers
are as there.

(b) Let $\mathcal N_4\subset V_4$ be the image of $\mathcal N$. By Lemma 3 each $v\in\mathcal N_4$
belongs to one $n(v)\in\mathcal N$. It depends linearly on $v$, and covariantly under $\mathsf G$
and the reflections. Choose an invariant complement of $\mathcal N_4$ in $V_4$. The
representatives of $F,\bar F$ and $\Theta_{\mu\nu}$ in $\mathcal V$ are a choice in the note on
coinciding points. Take them with the part in $V_4$ in the complement. This is possible, since
each class modulo $\mathcal N$ has one such vector. Then $T^u=T$ for products with one of these
fields. For a set $B$ that consists of one $v\in\mathcal N_4$ and of $O_I$, $I\ne\varnothing$, let
$u_B(v,O_I)$ be $C_I(n(v);O_I)$ with the opposite sign of that in (8). Let $u_B=0$ for $v$ in the
complement and for all other sets with at least two elements. The products of the $O_i$, and of
$w$ with the $O_i$, do not change, and neither does $T(C_I\,O_{I^c})$, because $w'\le4-\sigma_I<4$
in (a) for these $O_i$. So
$$
   T^u(n\,O_1\cdots O_m)=T(n\,O_1\cdots O_m)+\sum_{I\ne\varnothing}\pm\,T(u(v,O_I)\,O_{I^c})=0 .
$$

(c) The first statement is Corollary 4 (b) of the note on conserved currents, with the same proof
for each $j$. By Corollary 1 there $j$ is a combination of
$J_\alpha,\bar J_{\dot\alpha},\Theta_{\cdot\nu}$, an improvement and null fields. The flux of
$b_\nu\Theta_{\cdot\nu}$ on $\varphi$ is $b_\nu\partial_\nu\varphi$, which is zero only for $b=0$.
The flux of $\zeta^\alpha J_\alpha+\bar\zeta^{\dot\alpha}\bar J_{\dot\alpha}$ on $\varphi$ is
$\zeta^\alpha\Lambda_\alpha$, and on $\bar\varphi$ it is
$\bar\zeta^{\dot\alpha}\bar\Lambda_{\dot\alpha}$. The components of $\Lambda$ and of $\bar\Lambda$
are independent. So $j$ is an improvement up to null fields. The products of the improvement with
the $O_i$ are derivatives of products of bilinears and $O_i$. So its divergence is
$\partial^x_\mu\partial^x_\rho$ on an antisymmetric label, which is zero. For the null fields use
(9). $\square$

*The channel of §3.* For $c\in\mathcal N_+$ products of $O(c;\cdot)$ with bilinears and currents
at coinciding points exist in the scheme of the collisions note, where one label of dimension
$\frac92$ is allowed. We use only the following. Define, for $x\in\mathbb C^3$,
$$
       T\big(O((0,x))\,O_1\cdots O_m\big)(\Phi):=\ell(x)\,T(J'_\mu\,O_1\cdots O_m)(\partial_\mu\Phi) ,                                                          \tag{10}
$$
where the derivative acts on the position of the first field. By (7) this agrees with
$\omega_\infty$ whenever this position is different from the others. The right side is defined,
since the components of $J'$ are in $V_{7/2}$. After the products of $O_1,\dots,O_m$ are brought
to the scheme $T$, the difference of the two schemes is a distribution with support where the
first position meets another one. It has finite order by (13) of the collisions note. We do not
show that it consists of fields with a bound as in (a), and we do not need it. So (10) is a
**definition** of the products on its left side. It expresses nothing about the contacts of the
two bare rows. It also depends on the choice of $J'$: for $J'+J$ in place of $J'$ the right side
changes by $\ell(x)$ times the contacts of $J$.

*Summary.* Beside bilinears and currents the contacts of an equation $n\in\mathcal N$ can be
changed to zero. The divergences of $J$, $\bar J$ and $\Theta$ have contacts that no scheme
removes. Among these are the fluxes $\mathsf q$ in (c), and in the note on coinciding points the
field $c+c'$ in (14), which is the sum of the terms of the two orders, the difference
$s_{\mu\nu}-s_{\nu\mu}=\Sigma_{\mu\nu}O$ in (17), and the relation (18). We do not claim that the
list is complete. The count in Theorem 1 does not contradict (9). $\mathsf Y_N$ is a bare row in
the prescription (2), and Theorem 1 does not identify its limit with a product
$T^{u'}(n\,O_1\cdots O_m)$ of a vector $n\in\mathcal N$. For this one would have to control the
numbers $\mathsf n_N$ and the vector of $\mathsf Y_N$ at level zero.

## 5. The replacement in the current channel

**Corollary 1.** *Let $O_1,\dots,O_m$ be bilinears and currents. In $\omega_\infty$*
$$
      T(J_\mu\,O_1\cdots O_m)(\partial^x_\mu\Phi)=\sum_{\varnothing\ne I}\pm\,T(C_I\,O_{I^c})(\Phi),                                                                 \tag{11}
$$
*with the terms of [the note on contacts](overlap_current_contacts_dec26.md), up to numbers, for
the scheme $T$ given by (S1)–(S3) there. The scheme $T^u$ built on this $T$ has the same products
of bilinears, currents and $\Theta$, so (11) holds in it too, and in it all equations of dimension
four can be used inside the product without a further term.*

*Proof.* (11) is Theorem 1 of the note on coinciding points. The scheme of the note on contacts is
a finite renormalization of the one in Theorem 3 with the same bound on the dimensions, which
changes only products of two currents, of $\Theta$ with one field and of $\Theta$ with two
currents. The proof of Theorem 3 (b) uses only the bound, so it applies to this scheme. By the
choice of the representatives $T^u$ does not change a product with $\Theta$. $\square$

**The same at the cutoff.** Let $k,\Lambda_N,\Delta_N$ be as in §5 of the supercurrent note and
$\mathcal E=k_1\mathcal E_1+k_2\mathcal E_2$. As polynomials in the letters
$$
    J^u_\mu(\partial_\mu f)=-\frac{\theta}{a_N\Lambda_N}\Big[\sum_of(a_No)\,\mathcal E(o)-\Delta_N(f)\Big]+\text{currents on profiles }O(a_N^24^N),\qquad|\theta|=1 .                                 \tag{12}
$$
So this can be used beside any bare operator $E$. The first term gives an explicit local operator,
by the two deletion equations: a letter of $E$ is replaced by the curvature, or its links are
varied by the gluino, and there are terms with one or two deleted letters and the exponentially
decreasing kernels above. The second one vanishes at separated points in the limit, so its product
with $E$ is concentrated on coincidences too. The sum, with the counterterms of $T_N$, converges
to (11). We do **not** claim that the two parts converge separately. $\Delta_N$ is a field of
higher dimension, but at the distance $a_N$ we have no bound that makes its contact smaller than
that of $\mathcal E$. So we do not identify the flux $\mathsf q$ with the naive variation of the
bare field, and the replacement at the cutoff keeps both terms of (12).

## 6. What this gives and what it does not

* **E10.2, one functional.** Both equations hold in one functional on four-space, at separated
  points in the channel of the supercurrent (Theorem 2). With coinciding bilinears and currents we
  have the gluino equation multiplied by a gluino, and the one combination $\partial_\mu J_\mu$.
* **E10.2, contacts.** For the equations of dimension four the possible contacts beside bilinears,
  currents and at most one field of dimension four are listed in the table. For the contraction
  with the gluino they are computed in the prescription (2).
* **E10.2, replacement.** (11) and (9) can be used together in one scheme. (12) is an identity at
  the cutoff.
* **E12.2.** A change of the contacts of the equations of dimension four does not act on the
  transformation $\mathsf q$.

So this is a part of E10.2 only.

It does **not** give the following.

* A contact of the gauge equation by itself beside a coinciding field in $\omega_\infty$. For the
  channel of the supercurrent there is only the definition (10).
* The equations $D\lambda=0$ and $\nabla F=j$ with open color, beside elementary rows or measured
  links in $\omega_\infty$.
* The equations of dimension $\frac92$ with other spins, or of dimension five.
* A scheme without contacts for products with two or more labels of dimension four. Two equations
  of dimension four at one point would have to satisfy a consistency condition, which we did not
  study. Composites that contain labels of dimension above four at the same point.
* The numbers $\nu_B^N$, the form $\ell$, the matrix between the two bare rows and (7), or a
  formula for the contacts of the two bare rows in the limit.
* A bound on the dimension of the difference between (10) and the scheme of the collisions note.
* Statements at a finite cutoff that are uniform in the period.

## 7. Finite check

    python3 -I -B -W error check_overlap_field_equations_dec26.py

The [checker](check_overlap_field_equations_dec26.py) makes 129 comparisons. They are finite
statements only.

* *Lemma 1.* The two propagators against the exponential in (1), by Berezin integration at one
  site. With random matrices $CD$ on two and three sites with one color: the gluino equation in
  every slot, the count of the letters with a profile and for each chirality, and the derivative
  along a one-parameter family $D+hD'$ with the Pfaffian as weight. The pair deletions of Lemma 2.
  The example in §1 that the two charges do not separate in the letters $\lambda$. These matrices
  $D$ do not have the symmetries of the overlap operator.
* *Theorem 2.* The four vectors are independent, and the combination without $O_3$ is a divergence
  of $S$.
* *Lemma 3.* The free null space of dimension $40$, and the single free relation without a stencil
  of dimension four, which shows that the lemma fails in the free theory.
* *Lists.* The subtracted sets in Theorem 1, the dimensions of the joined labels in Lemma 2 and
  the table in Theorem 3 (a), from the bounds in the text.

It does not test Theorem 1 with its partitions and numbers, the limit of the spaces in Theorem 2,
an estimate of the packets or an interacting integral. In a mutation test $35$ of $36$ single
changes of the program were detected. The other one is a different admissible matrix $C$.

## 8. Review

A separate agent of the same model family as the author read the note against its cited sources,
with the task of finding errors. It is an AI review inside one family and supports no grade. With
its own programs it confirmed the signs in Lemma 1 and in the deletion formula of Lemma 2, the
integral (2) against a Fock-space computation, the row (9a), the identity (4) in a toy ensemble
with a subtracted pair, and the free count. It confirmed Lemma 2, Theorems 2 and 3 and Lemma 3 by
hand, given the packets.

It found no error in these statements, but errors around them. All of the following is repaired here.

* Gaps: for one chirality the numbers in (5) that come from the small admixture of the other
  chirality; the limit in $N$ in Theorem 2; the scheme on which Corollary 1 is built; the part in
  $V_3$ and the components of charge $\pm2$ before Lemma 3.
* A false identification: the rows of (9) of the supercurrent note, which keep one charge, were
  taken for the equations of Lemma 1. The size of the last term in (12) was wrong.
* Claims that were too strong: the definition (10) was presented as a result on the gauge equation
  beside coinciding fields, and the fluxes were called the whole content of the contacts.
* Most of the comparisons in the first checker could not fail. They are removed.

The same agent then read the repaired parts. It found the repairs sufficient, and three wrong
clauses and two imprecise ones in them, in the paragraph on the rows, in the summary of §4, in the
proof of Corollary 1 and before (6) and after (10). These are corrected, without a third reading.
It made $21$ changes of its own to the present checker, of which $19$ were detected and two change
nothing.

It judged that E10.2 stays partial, for the reasons listed in §6. It did not review the November
inputs, the estimates inside the packets or our mutation count, and it checked the Haar and collar
part of Lemma 1 (b) by hand only. A reading by another model family is needed.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
