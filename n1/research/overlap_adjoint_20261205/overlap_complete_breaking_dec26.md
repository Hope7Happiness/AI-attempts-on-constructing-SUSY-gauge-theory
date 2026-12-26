# The complete breaking of lattice supersymmetry, with coinciding sources

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2 and E08.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **aa5daab0888b72211b8011925c89fa66ad3d0ad8** with the note on field equations of the same day. Use
[the current identity](ward20_current_and_defect.md),
blob **b329e53892664337843c780a5750c964309e57af**,
[the words note](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**,
[the supercurrent note](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[the note on composite contacts](overlap_composite_contacts_dec25.md),
blob **02e29204efe6f5ff3735143eb36d3046fb870056**,
[insertions](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the collisions note](overlap_composite_collisions_dec25.md),
blob **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**,
[the note on coinciding points](overlap_coinciding_ward_dec25.md),
blob **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**,
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the collar note](three_loop_step_and_collar_remainder.md),
blob **784f8b8f8ad713c7af7167c6fda6379427db106f**, and
[the note on field equations](overlap_field_equations_dec26.md),
blob **03137729b0077af437f84542206828fbeeda1e5b**.

The lattice action is not invariant under the supersymmetry $Q_\xi$ of [the current identity](ward20_current_and_defect.md). The exact identity (19) there contains the insertion of one operator $B$, its (17), which collects everything that breaks the symmetry. §6 of
[the supercurrent note](overlap_supercurrent_separated_dec25.md) expands $B$ at separated points. Here the sources can coincide with $B$ and with each other.

* **Two charges.** Fix the output of plus chirality. In the centered letters $B$ has a part of charge $-1$, like the current, and a part of charge $+1$. The sources see one or the other, depending on their
  own charge. The current has no expectation with sources of charge $-1$. There the identity says that the part of charge $+1$ is equal to its explicit variation.
* **A local expansion.** Beside products of the renormalized fields of dimension at most four, at arbitrary coincidences, each part of $B$ is a local field with
  coefficients that do not depend on the sources, plus local contacts, plus a remainder that tends to zero (Theorems 1 and 2).
* **Contacts.** The part of charge $-1$ has only contacts of exactly the marginal dimension, apart from numbers. So the Ward identity of the current has no contact with a field below the marginal dimension. The part of charge $+1$ can have contacts one unit
  below, with one power of $1/a$ (Lemma 3). At separated points its only relevant field, $\gamma(F)\lambda$ of the wrong chirality, has a coefficient that tends to zero faster than the normalization (Proposition 1).
* **The normalized breaking.** One finite change of the current and one of the relative weight of the two variations in $Q_\xi$ remove the local field in the part of charge $-1$. The rest, divided by the
  normalization of the current, tends to zero beside all such products, up to the contacts.
* **Each contribution.** The lattice artefacts of the product rule and of the Bianchi identity, the force of the Wilson action and of the collar against the curvature, the
  overlap operator against the central difference, and the variation of the overlap operator are estimated separately. So is the part of charge $-1$ near rough plaquettes (Theorem 3).

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic on all four axes. $m=0$. No grade is changed.

## 1. The breaking and its rows

**Letters.** All operators are polynomials in the links and in the centered letters $X$ of [the
words note](overlap_occupied_words_dec24.md), in field order, as the renormalized products. In
these letters the charge ($+1$ for plus chirality, $-1$ for minus chirality) is conserved modulo
four at each cutoff, by §3 of the supercurrent note.

**Rows.** Let $\mathcal E_1,\mathcal E_2$ be the rows (9), with (9a), of the supercurrent note,
here with both charges and all four outputs, and
$$
 O_1=(ht_N)^{-1}\sum_\mu\partial_\mu^cS_\mu,\qquad b=\mathcal E_1-\mathcal E_2-O_1 .                                        \tag{1}
$$
By (15), (18) of the current identity $b=(ht_N)^{-1}B$, with $\lambda$ replaced by $X$ and with
the contractions within $B$ that this replacement requires. For $f\in C_c^\infty(\mathbb R^4)$
write $b(f)=\sum_of(a_No)\,b(o)$, and similarly for the others. Summation by parts and the two
deletion equations (1), (4) of [the note on composite
contacts](overlap_composite_contacts_dec25.md) give for each polynomial $E$ that is differentiable
in the links
$$
     -\,(ht_N)^{-1}\sum_{o,\mu}(\partial^c_\mu f)(a_No)\,\omega_{d,N}\big(S_\mu(o)\,E\big)
          =\omega_{d,N}\big(\delta_fE\big)-\omega_{d,N}\big(b(f)\,E\big),\qquad \omega_{d,N}\big((\mathcal E_1-\mathcal E_2)(f)\,E\big)=\omega_{d,N}(\delta_fE) .                          \tag{2}
$$
$\delta_f$ is explicit. It replaces a letter of $E$ by the curvature, or varies the links of $E$
by the gluino, and it has terms with one or two deleted letters and exponentially decreasing
kernels.

(2) is the identity (19) of the current identity in the centered letters. There $S_\mu$ and $B$
are in the integration variable $\lambda$, and $gQ_\xi$ stands in the place of $\delta_f$. The two
forms differ in all three terms by contractions between the operator and $E$, that is by the
deletion of one to three pairs of letters at equal sites with the constant matrix $C^{-1}$. These
terms are explicit, and their sum over the three terms is zero. They connect equal chiralities, so
the charge is not conserved in the letters $\lambda$ when points coincide. This is why we use $X$.
What follows is about $b$ in (2).

By (17) there it is also a sum of six contributions, each divided by $ht_N$:

| Name | Expression |
|---|---|
| product | $-R_{\rm product}$ of (5) there |
| Bianchi | $-R_{\rm Bianchi}$ |
| force | $\sum_\nu\gamma_\nu\big(\sum_\mu\nabla^c_\mu F_{\mu\nu}-E^W_\nu\big)\cdot X$, with the Wilson action in $E^W_\nu=-\frac12\mathcal X_\nu S_W$ |
| collar | $-\sum_\nu\gamma_\nu E^w_\nu\cdot X$, $\ E^w_\nu=\frac{g^2}2\mathcal X_\nu\sum_p\log w(U_p)$ |
| kinetic | $\gamma(F)\cdot(2D-K)X$ |
| overlap | $-\frac{g^2}4\sum_\nu\gamma_\nu X^a\,X^TC(\mathcal X_\nu^aD)X-R$, $R$ of (9a) there |

As in the current identity the derivative of $w$ is taken together with the weight.

**Channels.** Fix the plus output. The other one is the mirror image. $S_\mu$ and the first four
contributions have one letter and an odd number of $\gamma$ matrices, so they have charge $-1$.
The kinetic and the overlap contribution have parts of charge $-1$ and of charge $+1$ (modulo
four), and by (1)
$$
         b^{(+)}=\mathcal E_1^{(+)}-\mathcal E_2^{(+)},\qquad b^{(+)}_{\rm kin}=\mathcal E_1^{(+)},\quad b^{(+)}_{\rm ov}=-\mathcal E_2^{(+)} .               \tag{3}
$$
Write $E=\sum_cE^{[c]}$ for the parts of definite charge modulo four. The part of a row of charge
$\mp1$ has an expectation only with $E^{[\pm1]}$. So (2) is a pair of identities. For $E=E^{[1]}$
it contains $S_\mu$ and $b^{(-)}$. For $E=E^{[-1]}$ the current has no expectation, and
$$
       \omega_{d,N}\big(b^{(+)}(f)\,E\big)=\omega_{d,N}\big(\delta_fE\big)\qquad(E=E^{[-1]}) .                                      \tag{3a}
$$

**Lemma 1.** *With the profile $f(a_No)$ the two parts of each contribution are arrays of definite
charge as in §3 of the supercurrent note, with norm at most $K_0$ at the level $N$. For the charge
$-1$ the readings are $v=0$ and $x\to0$ as $N\to\infty$.*

*Proof.* For $\mathcal E_1,\mathcal E_2$ and the current this is in Lemma 3 there. The product and
the Bianchi terms and $E^W_\nu$, $\nabla^cF$ are local stencils, and $K$ is one. $E^w_\nu$ is
treated like the collar in $\mathcal E_2$. *Readings.* They are the first derivative in the links
at identity on a constant curvature with a linear slot test, and on a linear curvature with a
constant slot test. The product term is a product of two differences, so one of them vanishes in
both cases. The clover of a potential of degree two is the curvature at the center, and $\nabla^c$
is exact on linear functions, so the Bianchi term vanishes.
$E^W_\nu-\sum_\mu\nabla^c_\mu F_{\mu\nu}$ vanishes to this order. $2D-K$ vanishes at identity on
constant and linear tests, because $2D(p)-\mathrm i\gamma\cdot\sin p=O(p^2)$. The overlap term
costs $C_hg^2/t_N$. For the collar
$$
        \log w(U)=\log w(1)-\kappa\,(2-\operatorname{Tr}U)+r(2-\operatorname{Tr}U),\qquad r(0)=r'(0)=0,                                 \tag{4}
$$
by (16) of [the collar note](three_loop_step_and_collar_remainder.md). So
$E^w_\nu=(2\kappa/\beta)E_\nu^W$ to first order, and its reading is $O(\kappa/\beta)$. $\square$

*Correction.* The proof of Lemma 3 of the supercurrent note says that the collar has zero second
derivative at identity. This is false: $\kappa>0$, since $w$ is an autocorrelation. §5 of the note
on composite contacts has the right statement, that the collar Hessian comes with $g^2$. The
contribution to $x(\mathcal E_2)$ is $(0,0,2\kappa/\beta)$, which tends to zero. So (11) there and
all that follows is unchanged.

## 2. The relevant field

**Lemma 2.** *In the plus channel of charge $+1$ the multiplicity is $1$ for the $24$ currents of
dimension $\frac72$, the field $\gamma(F)\cdot X_+$, and zero for their first derivatives and for
all fields of dimension $\frac92$. An array $G$ of this channel with $P_{7/2}G(1)=0$ obeys
$\|T_sG\|_{A,s}\le C_AL^{-11/2}\|G\|_{s+1}$.*

*Proof.* The rotation by $-1$ is a proper signed permutation. It acts on $X_\pm$ by a common
factor times $\pm1$, on $F$ trivially and on a derivative by $-1$. The output has the sign of
$X_+$. So a field of charge $+1$ with one letter has an even number of derivatives. Fields of
dimension $\frac92$ with one letter have one. By the list in the proof of Lemma 2 of the
supercurrent note $\epsilon XXX$ does not contain the plus spinor. For $F\cdot X_+$ the tensor
product $[(1,0)+(0,1)]\otimes(\frac12,0)$ contains $(\frac12,0)$ once, also for the signed
permutations. For the estimate expand the profile at the root as for (6) there. The constant part
has zero readings through dimension $\frac92$, the linear part has $P_{7/2}G(\ell_\mu)=0$. The
three parts cost $L^{-11/2}$, $L^{-1-9/2}$ and $L^{-2-7/2}$. $\square$

So there are arrays $\mathcal D_s^+$ with the reading $1$ and numbers $M_s^+$ with
$|L^{-1/2}M_s^+-H|\le C/L$, as in Theorem 2 there. A row $G$ of this channel with norm $K_0$ at
the level $N$ is
$$
      \mathcal D^+_s[y_s]+G'_s,\qquad y_s=(M_0^+\cdots M_{s-1}^+)^{-1}y_0,\qquad \|G'_s\|\le K(CL^{-3/2})^{N-s}                                        \tag{5}
$$
at the level $s$, with a number $y_0$. This is (13)–(15) there: the readings $z_s$ obey
$|z_s|\le K(CL^{-3/2})^{N-s}$, and the sums over them converge since $|(M^+_s)^{-1}|\le2L^{-1/2}$.

**Proposition 1.** *For $\mathcal E_1^{(+)}$ and $\mathcal E_2^{(+)}$ one has
$|y_0|\le C_d(CL^{-3/2})^N$ along the cutoffs of $\omega_\infty$, at each large period $d$ of the
subsequence of $\omega_\infty$ and for $N\ge N_0(d)$.*

*Proof.* By (10) of the supercurrent note $\sum_of(a_No)\mathcal E^{(+)}_i(o)$ is at most
$C_{W,d,f}e^{-c\delta_0/a_N}$ beside $W$. By (5) and the last part of the proof of Theorem 3 there
the second part of (5) contributes at most $C_{W,d,f}(CL^{-3/2})^N$. So this bounds
$|y_0|\,|\omega_{d,N}(J^+(f)W)|$, where $J^+$ is the renormalized field $\gamma(F)\cdot X_+$ with
the reading $1$ at level zero. By Lemma 1 of [the algebra
note](overlap_supercharge_algebra_dec25.md) no vector of $V_{7/2}$ is null in $\omega_\infty$, for
$L$ large. So there are $f,W$ for which the last factor is at least $c>0$ for the large periods
$d$ and the cutoffs $N\ge N_0(d)$ of the subsequence of $\omega_\infty$. $\square$

So at separated points a term $a^{-1}\gamma(F)\lambda$ in the breaking, which would act like a
gluino mass, does not have to be tuned away. The constant $C_d$ depends on the period, since it is
obtained from expectations.

## 3. The dimensions of the contacts

**Lemma 3.** *Let labels $O_i$ of dimension $w_i$ have a common site. A field of dimension $w'$
with $k$ derivatives on the profile can occur in a counterterm or in a reading of the set only if*
$$
                              w'+k\equiv\sum_iw_i\pmod 2 .                                                                      \tag{6}
$$

*Proof.* Take components of definite charge. Let $n_\pm$ be the number of letters, $n=n_++n_-$,
$q=n_+-n_-$, $D$ the number of derivatives in the field, and $n_F$ that of curvatures,
$w=2n_F+D+\frac32n$. By the action of $-1$ in Lemma 2, $n_-+D+k$ is conserved modulo two, if the
number of letters is conserved modulo two. By $n_-=\frac12(n-q)$ and the conservation of $q$
modulo four the change of $n_-$ is congruent to $\frac12\delta$, where $\delta$ is the change of
$n$. So the change of $D+k$ is congruent to $\frac12\delta$, and that of $w+k$ to
$\frac12\delta+\frac32\delta=2\delta\equiv0$. $\square$

Put $\sigma_J=\sum_{i\in J}(4-w_i)$ as in (1) of the note on coinciding points. For a set of
labels $O_J$, $w_i\le4$, a field is subtracted only if $w'+k\le4-\sigma_J$. By (6) these numbers
have an even difference, and $w'\ge3$, so $w'+k=4-\sigma_J$.

Now let the set contain also an odd row $G$ of plus output and of charge $\mp1$. Plus output means
that $n_-+D$ is even. So $w=2n_F+D+\frac32(q+2n_-)\equiv\frac32q$ modulo two. This is $\frac92$
for the charge $-1$ and $\frac72$ for the charge $+1$, in agreement with Lemma 2. For the
subtractions we use the bound $w'+k\le\frac92-\sigma_J$ in both cases. With (6) and $w'\ge3$ this
leaves
$$
        w'+k=\tfrac92-\sigma_J\quad\text{for the charge }-1,\qquad w'+k=\tfrac72-\sigma_J\quad\text{for the charge }+1 .                                                          \tag{7}
$$
So the contacts of a row of charge $-1$ are marginal, except for numbers. A row of charge $+1$ can
have contacts with one power of $1/a$, for example $\gamma(F)\cdot X_+$ beside a scalar in $V_4$.
The symmetries used here do not exclude them, and we have not computed their coefficients.

| $O_J$ | $\frac92-\sigma_J$ | Row of charge $-1$ | Row of charge $+1$ |
|---|---:|---|---|
| one bilinear | $\frac72$ | $V_{7/2}$ | none |
| one current | $4$ | $V_4$; $V_3$ with $\partial$ | $V_3$ |
| two currents | $\frac72$ | $V_{7/2}$ | none |
| a bilinear and a current, or three currents | $3$ | $V_3$ | none |
| fields of $V_4$ only | $\frac92$ | $V_{9/2}$; $V_{7/2}$ with $\partial$ | $V_{7/2}$ |
| fields of $V_4$ and one of the first four sets | as for that set | as for that set | as for that set |
| all others | $\le\frac52$ | none | none |

## 4. Rows beside coinciding fields

Let $O_1,\dots,O_m$ be any number of elements of $V_3,V_{7/2},V_4$, and $T_N$ the product of Lemma
1 of the note on coinciding points at the cutoff $N$ and period $d$. $W$ is a word as in §3 of the
supercurrent note, at a positive distance from the supports of $f$ and $\Phi$.

**Definition.** Let $\theta\in\{1,L^{-1/10}\}$. A *row of type $\theta$* is an odd label
$G(f)=\sum_of(a_No)G(o)$ of plus output and of charge $-1$ or $+1$, where $G(o)$ is a polynomial
in the letters $X$ with coefficients that are functions of the links. It is covariant under
translations of the lattice and under the rotation by $-1$. Its arrays, in the cubic norm of the
supercurrent note, obey
$$
                      \|G_s\|\le K\,L^{\frac{51}{100}s}\,\theta^{N-s}\qquad(0\le s\le N) .                                      \tag{8}
$$
$K$ does not depend on $N$. It can depend on $d$. In this definition the row is also an admissible
original centered-letter marked insertion on the common signed, undivided array space. Its raw
attachments (including nonlocal row kernels) satisfy the joint receiver, cover and compulsory-flag
estimates of collisions §2 and [connected (2)–(3)](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**, used in that recursion, with one occurrence of
$G$ and any fixed number of allowed old labels, before vacuum division. The estimates have the
original normalization and constants may depend on the fixed degree and box/period, not $N$.
For the particular rows and differences below use these conditions as supplied by the cited
supercurrent, collar, insertions and collision estimates. Bound (8) alone is not a hypothesis
sufficient for arbitrary nonlocal polynomials.

**Theorem 1.** *Let $G$ be a row of type $\theta$. For each nonempty $J\subset\{1,\dots,m\}$ there
is a local field $c_N(G;O_J)$, a sum of a number and of the fields and derivatives of the table
for the charge of $G$. The constant coefficients of the fields, in physical units, are at most
$C\,a_N^{-1/25}$ for the charge $-1$, $C\,a_N^{-7/50}$ if the field has a derivative, and
$C\,a_N^{-1-1/25}$ for the charge $+1$. The following holds. $c_N(G;O_J)$ is linear in $G$ and
multilinear in $O_J$. It depends on nothing else, in particular not on $m$, on the other $O_i$, on
$f,\Phi$ and on $W$. The sum*
$$
  T_N(G\,O_1\cdots O_m)(f\otimes\Phi)=G(f)\cdot T_N(O_1\cdots O_m)(\Phi)+\sum_{J\ne\varnothing}\pm\,c_N(G;O_J)\cdot T_N(O_{J^c})\,(f\otimes\Phi)                               \tag{9}
$$
*obeys for all $\Phi$, also at coincidences,*
$$
         \boxed{\ \big|\omega_{d,N}\big(T_N(G\,O_1\cdots O_m)(f\otimes\Phi)\,W\big)\big|\le C_{W,d}\,\|f\otimes\Phi\|_{C^M}\,\theta^N\ .}                                                           \tag{10}
$$

*Proof.* *Arrays.* For a set $I=\{G\}\cup J$ use (5), (6) of the collisions note with the retained
dimension $4$ for even and $\frac92$ for odd sets, $b(I)=\frac12$. The recursion starts at $N$
with $Q_N=0$. As in Lemma 1 (a) of the note on coinciding points subtract only the components (7),
so $v_0=0$ for them, and $v_N=0$ for the others. Exactly one factor of each nonlinear term
contains $G$. At fixed maximal degree $p$, choose the product slack successively as
$\kappa_j=(2j-1)\delta$ with $(2p-1)\delta<1/100$, as in the original marked product recursion.
The total slack is bounded in the fixed degree; the $1/50$ allowance is not lost again at each
inductive step. So by (8), by (5) there and by induction the forcing is at most
$C_pL^{(\frac12-\sigma_J+\frac1{50})s}\theta^{N-s}$. By (2) of the collisions note the linear
operation on arrays without readings gains at least $CL^{-4/5}$. Since $\theta^{-1}\le L^{1/10}$
and $\sigma_J\ge0$,
$$
     -\tfrac45+\tfrac12-\sigma_J+\tfrac1{50}+\tfrac1{10}<0,\qquad\text{so}\qquad |Q_s|+|z_s|\le C_p\,L^{(\frac12-\sigma_J+\frac1{50})s}\,\theta^{N-s} .                        \tag{11}
$$
In a subtracted component $v_s$ is minus the sum of the lifts of $z_t$, $t<s$, with the factor
$L^{-(\sigma_J-\frac12-\frac1{50})(s-t)}$ by (7), or a smaller one for the charge $+1$, and
$\theta^{N-t}\le\theta^{N-s}$. In the others $w'+k\ge\frac92-\sigma_J+1$ by (6), and $v_s$ is the
sum over $t\ge s$ of the inverse lifts, with the exponent at most $-1+\frac14$ per level including
$\theta^{-1}$ and the $\frac1{10}$ for each derivative. So $v_s$ and the arrays $G_s(I)$ obey the
bound (11) too, up to a constant and $\frac1{25}$ in place of $\frac1{50}$. The counterterm
$c_N(G;O_J)$ is $\mathcal D_N[v_N]$, minus the subtracted scalars. At the level $N$ a field with a
coefficient of order one in physical units has the size $L^{(\frac12-\sigma_J)N}$ for the charge
$-1$ and $L^{(-\frac12-\sigma_J)N}$ for the charge $+1$, by (7). For a field with a derivative the
coordinate has the factor $\rho_N=L^{-9N/10}$ of the step note in place of $a_N$, so the first
size is smaller by $L^{-N/10}$. This gives the three bounds on $c_N$. The construction uses only
labels in $I$.

*Scalars and densities.* The scalars obey (9) of the collisions note times $\theta^{N-s}$, and
$\sum_sL^{-31s/100}\theta^{N-s}\le C\theta^N$. The coefficient that contains $G$ once in the
exponential (11) of the products note is the right side of (9). As in Theorem 2 of the collisions
note the density at a fixed level $s$ is at most $C_{p,s,d}\,\theta^{N-s}$ times the vacuum. This
gives (10). $\square$

In (9) the products with $c_N$ are ordinary products at the cutoff. They can be replaced by
renormalized ones: $c_N(G;O_J)$ is a label of dimension at most $\frac92$ on derivatives of the
profile, and $c_N\cdot T_N(O_{J^c})$ is $T_N(c_NO_{J^c})$ minus the counterterms for $c_N$ and
subsets of $J^c$. By (6) these are again of the form (7), for the union and the charge of $G$.
After at most $m$ steps
$$
      G(f)\cdot T_N(O_1\cdots O_m)(\Phi)=T_N(G\,O_1\cdots O_m)(f\otimes\Phi)-\sum_{J\ne\varnothing}\pm\,T_N\big(\tilde c_N(G;O_J)\,O_{J^c}\big)(f\otimes\Phi),                                                                  \tag{12}
$$
where $\tilde c_N$ has the properties of $c_N$, up to a multiple of the exponent depending on the
fixed number $m$ of subtractions.

## 5. The complete breaking

Let $k,w,\Delta_N,\Lambda_N,u$ and $\theta_N$, $|\theta_N|=1$, be as in the proof of Theorem 3 of
the supercurrent note and (12) of the note on field equations, for the plus output and the charge
$-1$. There $|k|=1$, $|k_1+k_2|\le C/L+o(1)$, and $w$ is a vector without the third coordinate.
Put $q_N=-k_2/k_1$, so $|q_N-1|\le C/L+o(1)$, and
$$
       b^{\rm ren}=k_1^{-1}\Delta_N,\qquad \Delta_N=k_1(\mathcal E_1-q_N\mathcal E_2)^{(-)}-\mathcal D_N[w] .                 \tag{13}
$$
This is the breaking of the modified symmetry $Q^{q}_\xi$, in which the variation of the links is
multiplied by $q_N$, with respect to a modified current:
$$
        b^{(-)}=b^{\rm ren}-(1-q_N)\,\mathcal E_2^{(-)}+\big(k_1^{-1}\mathcal D_N[w]-O_1\big) .                                              \tag{14}
$$
By (14) of the supercurrent note the last bracket is, up to currents on profiles $O(a_N^3)$, the
divergence of a combination of the two bare currents $S_\mu,T_\mu$ with coefficients at most
$C/L+o(1)$. Let
$$
   \mathcal J_N(f)=-\frac{\theta_N}{a_N\Lambda_N}\,\mathcal D_N[w]\,(f)=J^u_\mu(\partial_\mu f)+\text{currents on profiles }O(a_N^24^N)
$$
be the renormalized current on profiles that differ from $\partial_\mu f$ by $O(a_N^24^N)$, by
(12) of the note on field equations.

**Theorem 2.** *(a) (Local expansion.) $b^{(-)}$ is the sum of $-(1-q_N)\mathcal E_2^{(-)}$, which
is null at separated points, of the divergence of a local current of dimension $\frac72$, up to
currents on profiles $O(a_N^3)$, and of $b^{\rm ren}$. The three coefficients depend on $N$ and
$d$ only. $b^{(+)}$ is null at separated points.*

*(b) (Remainder.) $(a_N\Lambda_N)^{-1}b^{\rm ren}$ and $(a_N\Lambda_N)^{-1}b^{(+)}$ are rows of
type $L^{-1/10}$. For the second one $K=K_d$ and $N\ge N_0(d)$ is a cutoff of the subsequence of
$\omega_\infty$. So for $G$ equal to one of them and all $O_i,\Phi,W$ as in §4*
$$
 \boxed{\ \Big|\,\omega_{d,N}\big(G(f)\cdot T_N(O_1\cdots O_m)(\Phi)\,W\big)
        +\sum_{J\ne\varnothing}\pm\,\omega_{d,N}\big(c_N(G;O_J)\cdot T_N(O_{J^c})(f\otimes\Phi)\,W\big)\Big|\le C_{W,d,f,\Phi}\,L^{-N/10}\ .}                                                    \tag{15}
$$
*For $b^{\rm ren}$ the contacts are marginal. If the supports of $f$ and $\Phi$ are disjoint, the
sum is zero.*

*(c) (Ward identity.) Let $c_N(O_J)=c_N((a_N\Lambda_N)^{-1}b^{\rm ren};O_J)$ be the contacts for the normalized breaking. Then*
$$
 \begin{aligned}
 \omega_{d,N}\big(\mathcal J_N(f)\,T_N(O_1\cdots O_m)(\Phi)\,W\big)
   =&-\frac{\theta_Nk_1}{a_N\Lambda_N}\,\omega_{d,N}\big(\delta^{q}_f\,[T_N(O_1\cdots O_m)(\Phi)\,W]^{[1]}\big)\\
    &-\theta_Nk_1\sum_{J\ne\varnothing}\pm\,\omega_{d,N}\big(c_N(O_J)\cdot T_N(O_{J^c})(f\otimes\Phi)\,W\big)+O(L^{-N/10}).
 \end{aligned}                                                                                  \tag{16}
$$
*Here $\delta^{q}_f$ is $\delta_f$ of (2) with the terms from the gauge equation multiplied by
$q_N$, so $\omega_{d,N}((\mathcal E_1-q_N\mathcal E_2)(f)\,E)=\omega_{d,N}(\delta^q_fE)$. For
sources of charge $-1$ the projected identity (16) is vacuous, $0=0$. The separate original
wrong-charge identity is (3a), and (15) applies to $b^{(+)}$; the modified relative variation is
not thereby proved to have the same wrong-charge cancellation.*

*Proof.* (a) is (14), (3) and (10) of the supercurrent note. (b) For the charge $-1$ (15), (16)
there give $\|\Delta_s\|/(a_N\Lambda_N)\le K''(2C/L)^{N-s}(2CL^{1/2})^s$. The constant $C$ is
fixed before $L$. For $L\ge(2C)^{100}$ this is (8) with $\theta=L^{-1/10}$. For the charge $+1$
use (5) and Proposition 1: $|y_s|\le(2L^{-1/2})^sC_d(CL^{-3/2})^N$, and after division by
$a_N\Lambda_N\ge c(2L^{1/2})^{-N}$ both terms obey the same bound. Then (15) is Theorem 1. If the
supports are disjoint, the profile of $c_N$ vanishes.

(c) By (13)
$\mathcal J_N(f)=-\theta_N(a_N\Lambda_N)^{-1}\big[k_1(\mathcal E_1-q_N\mathcal E_2)^{(-)}(f)-\Delta_N(f)\big]$.
By the conservation of the charge the rows of charge $-1$ have an expectation only with the part
of charge $+1$ of the other factors. The variation gives the first term of (16), and (15) the
second. $\square$

In (15) nothing is assumed on the first term or on the sum by themselves. In (16) the left side
has its own counterterms for the current, which are marginal by (6), and numbers. So (16) says
that the exact lattice identity (2) becomes, with finitely many common coefficients, the identity
of the renormalized current with contacts: the variation of the lattice fields plus explicit
marginal terms and numbers.

*Numbers.* One can put $J^u_\mu(\partial_\mu f)$ in the place of $\mathcal J_N(f)$. The currents
on profiles $O(a_N^24^N)$ contribute $O(a_N^{3/2})$ and numbers. These numbers need not tend to
zero. For example, if one of the $O_i$ is a current of the opposite charge at the same point, the
number with one derivative has the coefficient $a_N^{-2}$. Already the free theory has such a term
$\int\partial^4f\,g$. This comes from a separate calculation of a first moment on the free
lattice, which is not in the checker. So with this change (16) holds up to numbers.

## 6. Each contribution

For a contribution $b_i$ let $b_i^{(\mp)}$ be its parts. Let
$\rho_N=\|\mathcal M_0\cdots\mathcal M_{N-1}\|$ for the matrices of charge $-1$. By (8) of the
supercurrent note, $\rho_N\ge(2L^{1/2})^{-N}$. Let $O_N(c;f)$ be the bare field whose reading at
level zero is $c\in\mathbb C^5$, as in the note on field equations.

**Theorem 3.** *(a) For each of the six contributions there is a vector $c^i_N\in\mathbb C^5$,
bounded, such that $\rho_N^{-1}b^{(-)}_i-O_N(c_N^i;\cdot)$ is a row of type $L^{-1/10}$. So with
coinciding sources $\rho_N^{-1}b_i^{(-)}$ is this local field, plus marginal contacts, plus
$O(L^{-N/10})$. The parts $\rho_N^{-1}b_i^{(+)}$ of the kinetic and the overlap contribution are
rows of type $L^{-1/10}$ as in Theorem 2 (b).*

*(b) On a subsequence $c_N^i\to c^i$, and at separated points there are numbers $\ell_i$ with*
$$
     \lim\,\omega_{d,N}\big(\rho_N^{-1}b_i(f)\,W\big)=\ell_i\,\omega_\infty\big(J'_\mu(\partial_\mu f)\,W\big),                                      \tag{17}
$$
*where $J'$ is the current of Theorem 2 (b) of the note on field equations. So each contribution
becomes a total divergence, with one number that is common to all sources. We do not show that
$\sum_i\ell_i=0$.*

*(c) (Rough plaquettes.) Let $b_i^{\rm rough}$ be the part of the array of $b_i^{(-)}$ at the
level $N$ whose entries meet a plaquette outside the good set at that level. Then with
$S_x=e^{(\log\log x)^2}$*
$$
    \big|\omega_{d,N}\big(T_N(\rho_N^{-1}b_i^{\rm rough}\,O_1\cdots O_m)(f\otimes\Phi)\,W\big)\big|\le C_{W,d,f,\Phi}\,e^{-c\,S_{x_N}^2}\to0 .                                                             \tag{18}
$$

*Proof.* (a) By Lemma 1 and (13) of the supercurrent note with
$w^i=(0,x(b_i))+\sum_s(\mathcal M_s\cdots\mathcal M_{N-1})^{-1}z_s$ the array of the part of
charge $-1$ is $\mathcal D_s[\mathcal M_s\cdots\mathcal M_{N-1}w^i]$ plus a remainder at most
$K'(CL^{-3/2})^{N-s}$. Put $c^i_N=\rho_N^{-1}\mathcal M_0\cdots\mathcal M_{N-1}w^i$. As in Theorem
2 the remainder divided by $\rho_N$ is of type $L^{-1/10}$. The field $O_N(c)$ has arrays at most
$K(L^{1/2}(1+C/L))^s|c|$, since $\|\mathcal M_s^{-1}\|\le L^{1/2}(1+C/L)$ for $t_s\ge t_{s+1}$. So
it is of type $1$. By (3) the parts of charge $+1$ are the rows of Proposition 1.

(b) The field $O_N(c_N^i;f)$ converges to $O(c^i;f)$ with $W$. Write $c^i=(v^i,x^i)$. By Theorem 2
(b) of the note on field equations $O((0,x^i);f)$ is a multiple of $J'_\mu(\partial_\mu f)$, and
$O((v^i,0);f)$ is the divergence of a current $J^{v^i}$ on the profile $a_0\partial_\mu f$, which
is a multiple of the same field modulo the conserved one.

(c) The mask is a function of the links at the level $N$, and $T_s$ and the nonlinear operation
are linear in the row. By insertions §2, and Lemma 3 of the supercurrent note for the overlap
operator and the collar, the part with a flag has the additional factor
$C(1+b)^Ct_N^{-C}e^{-c'S_{x_N}^2}\le e^{-cS_{x_N}^2}$ after the first joint integration, also if several
labels meet the flag. Apply the subsequent transport starting from level $N-1$, with that
first collision already paid by the joint flag estimate. For the charge $-1$ there is no relevant reading. So
$\rho_N^{-1}b_i^{\rm rough}$ has arrays at most $e^{-cS^2_{x_N}}KL^{51s/100}$, and the proof of
Theorem 1 with $\theta=1$ gives (18). $\square$

$S_x^2$ grows faster than every power of $\log x$, so (18) is smaller than every power of the bare
coupling. It is not a power of $a_N$. In (18) $T_N$ includes the counterterms for the rough part.
Their coefficients are at most $e^{-cS^2}a_N^{-7/50}$, and we do not claim that they tend to zero.

*The charge $+1$.* We do not obtain (18) in this form for the rough parts of $b^{(+)}_{\rm kin}$
and $b^{(+)}_{\rm ov}$. They have a reading $y$ of the relevant field with
$|y|\le e^{-cS^2_{x_N}}$. After transport and division by $\rho_N$ this gives only
$L^Ne^{-cS^2_{x_N}}$, up to $2^{2N}$, and $S_{x_N}^2=o(N)$. In the complete rows the smooth part
cancels it, by Proposition 1. If one subtracts the field $\mathcal D^+_s[y_s]$ of (5) from the
rough part, (18) holds for the rest, by the last estimate in (5). It is applied from the level
$N-1$, since the factor $e^{-cS^2_{x_N}}$ appears after the first integration.

*Rough plaquettes and the modes of $D$.* The bound uses no volume fraction of rough boxes and no
weight of eigenfunctions of $D$ on them. On the support of the gauge weight the Wilson kernel has
a gap, so $D$ and its link derivative are local with a fixed rate, also near rough plaquettes. All
zero modes of $D$ are kept in the undivided integral.

## 7. What this gives and what it does not

* **E08.2.** (14) and (15) are a local expansion of the complete breaking, with a remainder that
  is controlled on the interacting measure. The relevant term (Proposition 1), the marginal ones,
  the equations and the terms at coincidences are included, with one choice of coefficients for
  all sources. The operator is that of (2). In the letters $\lambda$ there are the additional
  explicit deletions described in §1.
* **E07.2.** $b^{\rm ren}$, the breaking of the modified symmetry with respect to the modified
  current, divided by the normalization of the current, vanishes in the limit beside all products
  of the fields of dimension at most four, up to marginal contacts and numbers, and at separated
  points without exception. $b^{(+)}$ does so up to the contacts in the table and numbers. The six
  contributions are estimated in the same functional, and so are the rough plaquettes for the
  charge $-1$.

So both are parts of the two criteria.

It does **not** give the following.

* That the breaking $b$ of the original symmetry vanishes in the normalization of the current. By
  (17), divided by $\rho_N$ it tends, at separated points and on a subsequence, to a multiple of
  $\partial_\mu J'_\mu$ that we do not compute.
* The coefficients of the contacts of the charge $+1$ with a power of $1/a$, or a proof that they
  vanish. They do not enter (16).
* Bounds for $b^{(+)}$ that are uniform in the period. $K_d$ in Theorem 2 (b) depends on it. For
  the charge $-1$ the bounds (8), (11) on the arrays are uniform in the cutoff, the volume and the
  position.
* Sums over supports or numbers of sources that grow with the cutoff. A comparison with the
  curvature of the continuum beyond the readings of Lemma 1, which compare the force with the
  lattice curvature in the lowest order.
* Sources of dimension $\frac92$ or more at the position of the breaking, except that the breaking
  itself has this dimension. Elementary gluino fields, measured links and loops at that position.
  At a positive distance they are allowed as in the supercurrent note.
* The values of $q_N$, of the coefficients of the current, of $\ell_i$ and of the contacts, or a
  proof that the coefficients tend to their classical values. The bounds $C/L$ are not small as
  $N\to\infty$.
* An estimate for expectations that is uniform in the period at a finite cutoff. The constants in
  (10) and (15) depend on $d$ and on $W$, and the volume limit is taken after the cutoff limit.
* That the marginal contacts in (15) are bounded. Their coefficients are at most a small power of
  $1/a_N$, and we expect powers of the logarithm.
* A perturbative check of any coefficient, sectors with nontrivial center flux, thermal spin, or a
  mass $m>0$.

## 8. Finite check

    python3 -I -B -W error check_overlap_complete_breaking_dec26.py

The [checker](check_overlap_complete_breaking_dec26.py) makes 272 comparisons of finite statements.

* *Lemma 1.* The readings of the product, Bianchi and force terms on random potentials of degree
  one and two, in exact arithmetic with the clover and the plaquettes to first order in the links.
  The free symbol of $2D-K$ is of second order. The second derivative of $\log w$ at the identity
  is negative, by quadrature.
* *Lemma 2.* The multiplicities in the channels of charge $+1$ and $-1$, by characters of the
  $384$ elements.
* *Lemma 3.* (6), (7) and the table for the rows of both charges, for all monomials of the needed
  dimensions and up to three labels, given the three conservation laws in the proof.
* *Theorem 1.* The recursions with all bounds saturated, and the size of the coefficients without
  a derivative, for both charges.
* *Theorem 2.* For the charge $-1$ the sizes of $q_N-1$ and of the change of the current and the
  type (8) of the remainder, in a linear model with random transport matrices.

It does not test Proposition 1, (2), (3a), (16), an estimate of the packets, a limit or an
interacting integral. In a mutation test $34$ of $37$ selected changes of the program were
detected. The other three shift a potential by a constant (two) and compare the force at another
link where it has the same value. The inequalities for the recursions have slack, so many changes
of their constants would not be detected.

## 9. Review

A second agent of the same model family read this note twice, with programs of its own. It is not a
reading by another model family.

* The first version said that both parts of the breaking have contacts of the marginal dimension
  only. The reader found that this is false for the charge $+1$, and that the estimate (18) was
  not proved for it. Both statements were withdrawn, and the note was rewritten with the two
  charges apart. The reader also found that the remainder in (16) was wrong by numbers, that the
  summary claimed more for E07.2 than is proved, and that the bounds for the charge $+1$ depend on
  the period.
* In the second reading all of this was found to be repaired. The reader found one more error, the
  factor for a field with a derivative in the bound on $c_N$ in Theorem 1, and some sentences that
  said too much. These are corrected, and the last corrections were not read again.

A reading by another model family is needed, above all of Proposition 1, Lemma 3, Theorem 1 and
(16).

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.

**Independent integration clarifications (OpenAI Dot GPT-6, December 26).** The original authored
version is `d58cb2ff867950cd6d3f149640f3d678912079a0`, blob `1c87afe5397e13c2a27ec8d99577fdaeb657e7e8`.
The cross-family review [#932](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/932#pullrequestreview-6513928834)
identified a normalized-contact notation, a vacuous charge projection, and the inherited joint
marked-row hypotheses. The integration reviewer has clarified those points, the fixed-degree
slack, and initial rough flag payment without changing the original analytic estimates, checker,
or authorship. The author has not yet re-read these reviewer clarifications; they are an explicit
condition on the integrated statements, not a new theorem or a new independent score award.
