# The contacts of several supercurrents, with all terms that contain a field

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E15.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **262baa0898d80e85ebe41daffcd4daa0c3c03bd5**. Use
[the note on coinciding points](overlap_coinciding_ward_dec25.md),
blob **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**,
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**, and
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**.

The note on coinciding points proves that the divergence of a current $J$ or $\bar J$ inside a product of
currents and bilinears is a finite sum of local terms. It gives their values where the current meets one
label. Where it meets two or three labels it gives the possible dimensions only. This note computes these
terms, and compares products that are defined in different ways.

* For any number of currents $J,\bar J$ and bilinears, **all local terms with a field are
  determined** (Theorem 1). There are terms for one, two and three labels at the point of the
  current and no others. They are fixed tensors, times $a$ for one and two labels and times $a^2$
  for three. The terms for one and two labels are written down, and the term for three labels is
  given by a finite recursion.
* The products of three or more labels need no counterterm with a field. In a product of any number
  of currents and bilinears the only such counterterm is one bilinear for each pair of currents. In
  nested limits the order of the collisions and the shape of the cutoff do not matter (Theorem 2).
* Any other prescription with the same bound on dimensions differs from the standard one of this note by
  this pair term and by numbers. The pair term can be read off from its own Ward identity (Theorem 3).
* The numbers in the divergences of $T(\bar JJ)$ can be removed (Proposition 1).

The numbers for three and more labels are not determined, so all statements on contacts are up to
numbers. The nonlinear contact of the original lattice functional is not used here. [A separate
note](overlap_marked_identity_dec26.md) treats a part of that comparison. Products with two labels
of dimension four, and the flux at infinity, are not treated. The result is conditional on the
packets cited and on their November inputs. Spin is antiperiodic on all four axes. No grade is
changed here.

## 1. Notation

**Labels.** Use §1 of the note on coinciding points. We consider the bilinears
$\varphi,\bar\varphi,R_\lambda$, the currents $J_{\mu\alpha},\bar J_{\mu\dot\alpha}$, and at most
one component of $\Theta$. To avoid signs we multiply each odd label by an odd parameter. These
parameters anticommute with each other and with the odd fields. For odd
$\varepsilon^\alpha,\bar\varepsilon^{\dot\alpha},\psi^{\mu\alpha},\bar\psi^{\mu\dot\alpha}$ let
$$
 J_{\mu,\varepsilon}=\varepsilon^\alpha J_{\mu\alpha},\quad
 J_{\mu,\bar\varepsilon}=\bar\varepsilon^{\dot\alpha}\bar J_{\mu\dot\alpha},\quad
 J(\psi)=\psi^{\mu\alpha}J_{\mu\alpha},\quad
 J(\bar\psi)=\bar\psi^{\mu\dot\alpha}\bar J_{\mu\dot\alpha},\quad
 \Theta(h)=h^{\mu\nu}\Theta_{\mu\nu}
$$
with symmetric $h$. Repeated indices are summed. A bar on the parameter selects $\bar J$. All
labels are now even, and $T$ is symmetric. The two scalars are used in the normalization
$$
   \chi=\bar r\,\varphi,\qquad\bar\chi=r\,\bar\varphi ,
$$
which is possible because $r,\bar r\ne0$, by Theorem 3 of the algebra note.

**Symbols.** A local term $\sum_kO(c_k;(\partial^k\Phi)|)$ is written as a polynomial. $p$ stands
for $\partial^x$ on the position of the divergent current, $l_i$ for $\partial^{y_i}$ on the
position of $A_i$. A derivative $\partial_\nu$ of the field in the result is $-P_\nu$, where $P$
is the sum of all these symbols. So (9) of the note on coinciding points reads
$$
  T\big(p\!\cdot\!J_\varepsilon\;A_1\cdots A_n\big)=\sum_{\varnothing\ne I}T\big(C_\varepsilon(p;A_I)\,A_{I^c}\big)+\text{numbers},
      \qquad p\!\cdot\!J_\varepsilon=p_\mu J_{\mu,\varepsilon} .                                        \tag{1}
$$
$C_\varepsilon(p;A_I)$ is a polynomial in $p$ and $l_I$ with values in the fields. For one label
it contains the flux. We write $C_\xi$ for the contacts of $\xi^\nu\Theta_{\mu\nu}$ with constant
$\xi$. If a contact has no symbol in it we omit $p$. *Numbers* are terms
$n_k\int(\partial^k\Phi)|$ times the product of the other labels. They are left out until §6.

Two such polynomials can define the same field. Write them in $P$ and the symbols of all labels
but one. The latter are independent. So a relation between fields holds for the coefficient of
each monomial in them. In $V_3$ and $V_{7/2}$ there are no null fields, so a coefficient of this
kind that does not contain $P$ vanishes there as a vector.

**Tensors.** Let $t^\mu,\epsilon,\mathsf S_{\mu\nu},\varsigma$ be as in the algebra note. For a
quantity $Q_\lambda$ with a vector index put
$$
\begin{aligned}
 c^\circ_{\mu\nu;\alpha\dot\alpha}(Q)&=\tfrac12\big(t^\mu_{\alpha\dot\alpha}Q_\nu-t^\nu_{\alpha\dot\alpha}Q_\mu\big),\\
 E^{\pm}_{\lambda\rho;\nu}(Q)&=\pm\tfrac12\big(\delta_{\nu\rho}Q_\lambda-\delta_{\lambda\rho}Q_\nu\big)
     +\tfrac\varsigma4\sum_\sigma\epsilon_{\lambda\rho\nu\sigma}Q_\sigma ,\\
 G_{\lambda\rho;\nu,\beta}&=-\tfrac12\big(\mathsf S_{\lambda\nu}J_\rho+\mathsf S_{\rho\nu}J_\lambda\big)_\beta .
\end{aligned}                                                                                    \tag{2}
$$
By (5) and (33) of the algebra note
$\pm\frac12\mathcal C^1_{\lambda\rho}+\frac\varsigma4\mathcal C^3_{\lambda\rho}=\sum_\nu\partial_\nu E^\pm_{\lambda\rho;\nu}(R)$
and $\mathsf q_\beta\Theta_{\lambda\rho}=\sum_\nu\partial_\nu G_{\lambda\rho;\nu,\beta}$. The
fields $\mathsf q_\beta R_\lambda$ and $\bar{\mathsf q}_{\dot\beta}R_\lambda$ are combinations of
the components of $J$ and of $\bar J$ alone. This is (17) of the algebra note, where the second
term is $\frac43$ times the antisymmetric part of the current.

## 2. The standard scheme

**Lemma 1.** *There is a scheme $T^u$ with the following properties.*

* *(S1) In (13) of the note on coinciding points $c=c'=a\,c^\circ(R)$. In $T(JJ)$ and
  $T(\bar J\bar J)$ the terms of this kind are zero.*
* *(S2) $s_{\mu\nu}(O)=\frac12\Sigma_{\mu\nu}O$ for $O=\varphi,\bar\varphi,R,J,\bar J$.*
* *(S3) $\Theta_\nu$ has no contact with two or more currents and bilinears: $C_\xi(p;A_I)=0$ for
  $|I|\ge2$.*

*On products of currents and bilinears $u_B$ contains a field only if $B$ is a pair of currents.
This term is determined uniquely by (S1).*

*Proof.* *(S1)* is Theorem 2 there. A change $e_{\mu\nu}$ of $T(\bar J_\mu J_\nu)$ gives $c+e$ and
$c'-e$, so $e=\frac12(c'-c)$ is the only choice. In $T(JJ)$ it is $e=-c$. For the other sets $B$
of currents and bilinears take $u_B=0$. A value of $u_B$ with dimension $w'$ and $k$ derivatives
needs $w'+k\le4-\sigma_B$, by (4) there. So for these sets a field is not allowed at all.

*(S2)* is Theorem 3 there, with a change of $T(\Theta O)$ that is symmetric in $\mu\nu$.

*(S3)* Let $O_I$ be the labels. By (10) there a term with a field of dimension $w'$ and $k$
derivatives has $w'+k\le5-\sigma_I$. First let $\Phi=f(x)\Psi$ with $f=1$ near
$\operatorname{supp}\Psi$. The left side of (9) there is the flux of $\Theta_\nu$ around the
composite $E=T(O_I)(\Psi)$. By (19) there it is $\partial_\nu E$, since improvements have no flux.
The terms with one label give the same. So all terms without $\partial^x$ cancel, and as $\Psi$ is
arbitrary they are zero. Thus $k\ge1$ and $\sigma_I\le1$, so $O_I$ is a pair $A,B$ of currents,
and there remains $s_{\mu\nu}(A,B)\big((\partial^x_\mu\Phi)|\big)$ with bilinears
$s_{\mu\nu}(A,B)$. The part symmetric in $\mu\nu$ is removed by a change $u(\Theta_{\mu\nu},A,B)$,
which has $w'=3=4-\sigma_I$.

For the antisymmetric part repeat the proof of (17) there with $\Phi=x_\rho f(x)\Psi$. The flux
$\mathsf M_{\rho\sigma}$ around $E$ is the rotation of the function $\Psi$ and of the indices of
$A$ and $B$, plus $(s_{\rho\sigma}-s_{\sigma\rho})(A,B)(\Psi|)$. Let $A=j_\mu$ be a current and
$\Psi=\partial^{y_1}_\mu\Psi'$, summed over $\mu$. Then $E$ is a combination of single fields of
$\mathfrak M$ by (13) there and (S1). $\mathsf M_{\rho\sigma}$ acts on them by (38) of the algebra
note. All coefficients in these contacts are invariant tensors of the rotation group. So the flux
is the contact of the rotated labels with the rotated function, and there is nothing else. Hence
$(s_{\rho\sigma}-s_{\sigma\rho})(j_\mu,B)\big((\partial_\mu^{y_1}\Psi')|\big)=0$ for all $\Psi'$.
The four functions $(\partial_\mu^{y_1}\Psi')|$ are arbitrary, so the bracket is zero.

By Theorem 5 there (9) holds in the new scheme, because all values of $u$ are bilinears or, for
$T(\Theta O)$, elements of $V_3$ and $V_{7/2}$. $\square$

From now on $T$ is this scheme. It respects the proper signed permutations and reflections.

**One label.** In the present notation (13)–(18) of the note on coinciding points are, with
$R$-terms from (2),
$$
\begin{aligned}
 C_{\bar\varepsilon}(p;J(\psi))&=-a\,\bar\varepsilon^{\dot\alpha}\psi^{\nu\alpha}\Big[t^\rho_{\alpha\dot\alpha}
    \big(\Theta_{\nu\rho}-P_\kappa E^+_{\nu\rho;\kappa}(R)\big)+p_\mu c^\circ_{\mu\nu;\alpha\dot\alpha}(R)\Big],\\
 C_\varepsilon(p;J(\bar\psi))&=-a\,\varepsilon^\alpha\bar\psi^{\mu\dot\alpha}\Big[t^\rho_{\alpha\dot\alpha}
    \big(\Theta_{\mu\rho}-P_\kappa E^-_{\mu\rho;\kappa}(R)\big)+p_\nu c^\circ_{\mu\nu;\alpha\dot\alpha}(R)\Big],\\
 C_\varepsilon(p;\Theta(h))&=h^{\rho\sigma}\varepsilon^\alpha\big[-P_\kappa G_{\rho\sigma;\kappa,\alpha}+p_\mu c_{\mu;\rho\sigma,\alpha}\big],\\
 C_\xi(p;A)&=-(\xi\!\cdot\!P)A+\tfrac12p_\mu\xi^\nu\,\Sigma_{\mu\nu}A .
\end{aligned}                                                                                    \tag{3}
$$
Here $c_{\mu;\rho\sigma}=s_{\rho\sigma}(J_\mu)$ plus the right side of (18) there, with (S2). On
$J(\psi)$ and on the bilinears $C_\varepsilon$ is the flux. $\Sigma_{\mu\nu}$ acts on the fields,
not on the parameters.

## 3. The relation of two divergences

Let $j_1,j_2$ be two of the currents, with parameters $\varepsilon_1,\varepsilon_2$ and symbols
$p,k$. Write $C_1,C_2$ for their contacts. By (3)
$$
   C_1(p;k\!\cdot\!j_2)-C_2(k;p\!\cdot\!j_1)=(p+k)_\nu\,\xi^\rho\,\Theta_{\nu\rho},\qquad
   \xi^\rho=-a\,\bar\varepsilon^{\dot\alpha}\varepsilon^\alpha t^\rho_{\alpha\dot\alpha} ,                     \tag{4}
$$
if $j_1=\bar J_{\bar\varepsilon}$ and $j_2=J_\varepsilon$. For two currents of one kind the left
side is zero, and $\xi=0$. This is (14) of the note on coinciding points. It is an identity
between vectors, not only between fields.

**Lemma 2.** *Let $K$ be a set of one or two currents and bilinears. There are odd parameters
$\eta_i$ for its elements, such that up to numbers*
$$
\begin{aligned}
 &\sum_{\varnothing\ne I\subset K}\Big[C_2\big(k;C_1(p;A_I),A_{K\setminus I}\big)-C_1\big(p;C_2(k;A_I),A_{K\setminus I}\big)\Big]
      +C_\xi(p+k;A_K)\\
 &\quad+\sum_{i\in K,\,K\ne\{i\}}C_{\eta_i}(P_i;A_{K\setminus i})
      +C_1(p;k\!\cdot\!j_2,A_K)-C_2(k;p\!\cdot\!j_1,A_K)=
      \begin{cases}P\!\cdot\!J_{\eta_i}&K=\{i\},\\0&|K|=2.\end{cases}
\end{aligned}                                                                                    \tag{5}
$$
*For $|K|=1$ this holds between vectors, and for $|K|=2$ between fields. $P_i=p+k+l_i$. For a
bilinear $\eta_i=0$. For a current*
$$
\begin{aligned}
 (\bar J_{\bar\varepsilon},J_\varepsilon)\text{ on }J(\psi):&\quad
   \eta=a\big[\tfrac12(\bar\varepsilon t^\mu\varepsilon)\,\psi_\mu-\tfrac14(\bar\varepsilon t^\mu\psi_\mu)\,\varepsilon\big],\\
 (\bar J_{\bar\varepsilon},J_\varepsilon)\text{ on }J(\bar\psi):&\quad
   \bar\eta=a\big[\tfrac12(\bar\varepsilon t^\mu\varepsilon)\,\bar\psi_\mu+\tfrac14(\varepsilon t^\mu\bar\psi_\mu)\,\bar\varepsilon\big],\\
 (J_{\varepsilon_1},J_{\varepsilon_2})\text{ on }J(\bar\psi):&\quad
   \eta=\tfrac a4\big[(\varepsilon_1t^\mu\bar\psi_\mu)\,\varepsilon_2-(\varepsilon_2t^\mu\bar\psi_\mu)\,\varepsilon_1\big] ,
\end{aligned}                                                                                    \tag{6}
$$
*with the mirror image of the last line for two $\bar J$. $(J,J)$ on $J(\psi)$ and
$(\bar J,\bar J)$ on $J(\bar\psi)$ give zero. In (6)
$(\bar\varepsilon t^\mu\varepsilon)=\bar\varepsilon^{\dot\alpha}\varepsilon^\alpha t^\mu_{\alpha\dot\alpha}$,
and in the same way for the others, in the order in which they are written.*

*Proof.* Evaluate $T(p\!\cdot\!j_1\,k\!\cdot\!j_2\,A_K)$ twice by (1), first for $j_1$ and then
for $j_2$, and in the other order. After the first step there is at most one label $\Theta$, so
(1) applies again. The terms in which $j_1$ and $j_2$ meet disjoint sets of labels at two points
are the same in both orders. The rest is $\sum_{I\subset K}T(F_IA_{K\setminus I})$. Here
$F_\varnothing$ is (4), and for $I\ne\varnothing$ $F_I$ is the first bracket of (5), summed, plus
the last two terms on the left, with $I$ in place of $K$. $F_\varnothing$ is a divergence of
$\Theta$, and (1) for $\Theta_\xi$ gives
$\sum_{I\neq\varnothing}T(C_\xi(p+k;A_I)A_{K\setminus I})$.

Let $K=\{A\}$. Then the left side of (5) is a local field that vanishes in all words. If $A$ is a
current, each term is $V_{7/2}$ with one symbol, by (10) of the note on coinciding points. Use the
symbols $p,k,P$. By §1 the coefficients of $p$ and of $k$ vanish as vectors. The coefficient of
$P$ contains no contact of two labels. It is computed from (3) and the fluxes, and this gives (6).
If $A$ is a bilinear, the terms are $\Theta$ without a symbol and $V_3$ with one symbol. By (3)
the $\Theta$ cancel, and so do the coefficients of $P$.

Let $|K|=2$. By the case of one label $F_{\{i\}}+C_\xi(p+k;A_i)=P_i\!\cdot\!J_{\eta_i}$ as a
vector. If $\eta_i\ne0$ this is a divergence of a current, and (1) gives
$C_{\eta_i}(P_i;A_{K\setminus i})$ at the other label. So the left side of (5) is what remains at
one point. Terms that are a number times the other label $A_j$ cancel separately, by the numbers
in the relation for one label. What is left is a field that vanishes in all words. $\square$

The parameters (6) say that two supersymmetries close on the currents only up to a third one,
whose parameter is a product of the first two and of the source $\psi$. This does not contradict
$\{\mathsf q,\bar{\mathsf q}\}=a\,\partial$. For a flux $p=k=0$, and $P\!\cdot\!J_\eta$ is the
divergence of a current, which is zero as a field.

**The same with the tensor.** Let $j_1=J_\varepsilon$, and let the second divergence be that of
$\Theta_\xi$. By (18) of the note on coinciding points, with
$(\varepsilon\mathsf S)_\alpha=\varepsilon^\beta\mathsf S_{\beta\alpha}$,
$$
  C_\varepsilon(p;\Theta(k\xi))-C_\xi(k;p\!\cdot\!J_\varepsilon)=(p+k)\!\cdot\!J_{\eta},\qquad
  \eta=(p\!\cdot\!\xi)\,\varepsilon-\tfrac12k_\mu\xi_\nu\,\varepsilon\mathsf S_{\mu\nu} ,                                  \tag{7}
$$
where $\Theta(k\xi)=k_\mu\xi_\nu\Theta_{\mu\nu}$. As in Lemma 2, for a current $A$, with (S3),
$$
   C_\xi(k;C_\varepsilon(p;A))-C_\varepsilon(p;C_\xi(k;A))+C_\eta(p+k;A)+C_\varepsilon(p;\Theta(k\xi),A)=0                        \tag{8}
$$
as fields. If $A$ is $\bar J$ the first term is a contact of $\Theta$ with $\Theta$.

**Lemma 3.** *There is a scheme for $T(\Theta\Theta)$ in which, up to numbers,*
$$
   C_\xi(p;\Theta(h))=-(\xi\!\cdot\!P)\,\Theta(h)+p_\mu\xi^\nu s_{\mu\nu}(\Theta(h)),\qquad
   s_{\mu\nu}(\Theta_{\rho\sigma})=\tfrac12\Sigma_{\mu\nu}\Theta_{\rho\sigma}
        +\tfrac12\big(\delta_{\mu\nu}\Theta_{\rho\sigma}-\delta_{\rho\sigma}\Theta_{\mu\nu}\big) .                              \tag{9}
$$

*Proof.* Two divergences of $T(\Theta_{\mu\nu}\Theta_{\rho\sigma})$ give, as in (4), one relation
between the contacts in the two orders. (9) satisfies it, up to a divergence of $\Theta$. By (17)
of the note on coinciding points the true contact differs from (9) by
$$
     p_\mu\xi^\nu h^{\rho\sigma}\big(g_{\mu\nu;\rho\sigma}+p_\lambda d_{\lambda\mu\nu;\rho\sigma}\big),
$$
where $g$ is in $\mathcal V/\mathcal N$ and symmetric in $\mu\nu$ and in $\rho\sigma$, and $d$ is
in $V_3$, symmetric in $\lambda\mu$ and in $\rho\sigma$. The relation gives
$$
   p_\mu k_\rho\big[g_{\mu\nu;\rho\sigma}-g_{\rho\sigma;\mu\nu}+p_\lambda d_{\lambda\mu\nu;\rho\sigma}-k_\lambda d_{\lambda\rho\sigma;\mu\nu}\big]=0,
       \qquad k=P-p .                                                                                   \tag{10}
$$
Allowed changes are
$u(\Theta_{\mu\nu},\Theta_{\rho\sigma})=e_{\mu\nu;\rho\sigma}+p_\lambda b_{\lambda\mu\nu;\rho\sigma}+k_\lambda b_{\lambda\rho\sigma;\mu\nu}$,
with $e$ in $\mathcal V$ and $e_{\mu\nu;\rho\sigma}=e_{\rho\sigma;\mu\nu}$, and $b$ in $V_3$.

Split $g$ into its part in the $\partial_\lambda R_\tau$ and a part in a complement of them in
$\mathcal V/\mathcal N$. In the complement the terms of order two in $p$ say that
$g_{\mu\nu;\rho\sigma}-g_{\rho\sigma;\mu\nu}$ is antisymmetric in $\mu\rho$. It is symmetric in
$\mu\nu$. So it is zero, and $e=-g$ removes this part. The other terms are linear equations for
the $400$ numbers in $d$ and the $400$ numbers in the coefficients of $\partial_\lambda R_\tau$,
for each $\tau$. The $\partial_\lambda R_\tau$ are independent. For their curl this is (9) and
(19) of the algebra note, and for $\partial\!\cdot\!R$ it is Theorem 3 there. The symmetric
traceless part is one irreducible representation. It is not zero in the free limit
$\Phi_q(R)\to R^0$ of Theorem 2 there, where the free $R^0$ has a two-point function with a
nonzero symmetric traceless derivative. The orders three and two in $p$ have a space of solutions
of dimension $400$, and the changes $b$ span a space of solutions of the same dimension. This is a
finite computation in the checker. So all solutions are removed by $b$. $\square$

## 4. The contacts of two and three labels

By (10) of the note on coinciding points $C_\varepsilon(p;A_I)$ with $|I|\ge2$ is nonzero only for
the following sets: two currents, with values in $V_{7/2}$; a current and a bilinear, with values
in $V_3$; three currents, with values in $V_3$. There is no symbol in any of them.

**Theorem 1.** *Let $T$ be the standard scheme and $A_1,\dots,A_n$ any currents and bilinears. For
all words $W$ separated from the support of $\Phi$*
$$
\boxed{\;T(p\!\cdot\!J_\varepsilon\,A_1\cdots A_n)=\sum_iT\big(C_\varepsilon(p;A_i)A_{\{i\}^c}\big)
    +\sum_{i<j}T\big(C_\varepsilon(A_i,A_j)A_{\{i,j\}^c}\big)+\sum_{i<j<k}T\big(C_\varepsilon(A_i,A_j,A_k)A_{\{i,j,k\}^c}\big)\;}      \tag{11}
$$
*up to numbers. All contacts are determined by (3), (5), (8) and (9).*

*(a) Two currents. For $J_\varepsilon$ with $J(\psi),J(\psi')$ it is zero. Written without
parameters, as the local terms without derivative in the divergence of the first current, the
others are*
$$
\begin{aligned}
 T(\bar J_{\mu\dot\alpha}J_{\nu\beta}J_{\lambda\gamma}):\ &
   a\,t^\rho_{\gamma\dot\alpha}\big[c_{\nu;\lambda\rho,\beta}+E^+_{\lambda\rho;\nu}(\mathsf q_\beta R)\big]-a\,t^\rho_{\beta\dot\alpha}\,s_{\nu\rho}(J_{\lambda\gamma}),\\
 T(J_{\mu\alpha}J_{\nu\beta}\bar J_{\lambda\dot\gamma}):\ &
   a\,t^\rho_{\alpha\dot\gamma}\big[c_{\nu;\lambda\rho,\beta}-G_{\lambda\rho;\nu,\beta}\big]
   -a\,t^\rho_{\beta\dot\gamma}\big[G_{\lambda\rho;\nu,\alpha}+E^-_{\lambda\rho;\nu}(\mathsf q_\alpha R)\big]\\
   &+a\,c^\circ_{\lambda\nu;\beta\dot\gamma}(\mathsf q_\alpha R)+\tfrac a4\big(t^\lambda_{\alpha\dot\gamma}J_{\nu\beta}+t^\lambda_{\beta\dot\gamma}J_{\nu\alpha}\big),
\end{aligned}                                                                                    \tag{12}
$$
*and their mirror images, in which dotted and undotted indices, $J$ and $\bar J$, and $E^+$ and
$E^-$ are exchanged, and $c^\circ_{\lambda\nu}$ becomes $c^\circ_{\nu\lambda}$. The first line is
antisymmetric under $(\nu\beta)\leftrightarrow(\lambda\gamma)$.*

*(b) A current and a bilinear. The nonzero ones are*
$$
\begin{aligned}
 T(J_{\mu\alpha}J_{\nu\beta}\,\chi):\ & \phantom{-}a\big[\tfrac34\delta_{\nu\sigma}\epsilon_{\alpha\beta}+\tfrac12(\mathsf S_{\nu\sigma}\epsilon)_{\alpha\beta}\big]R_\sigma,\\
 T(\bar J_{\mu\dot\alpha}\bar J_{\nu\dot\beta}\,\bar\chi):\ & -a\big[\tfrac34\delta_{\nu\sigma}\epsilon_{\dot\alpha\dot\beta}+\tfrac12(\mathsf S_{\nu\sigma}\epsilon)_{\dot\alpha\dot\beta}\big]R_\sigma,\\
 T(J_{\mu\alpha}\bar J_{\nu\dot\beta}R_\lambda):\ & a\big[\tfrac12\delta_{\nu\sigma}t^\lambda+\tfrac13\delta_{\lambda\sigma}t^\nu-\tfrac13\delta_{\nu\lambda}t^\sigma
      -\tfrac\varsigma6\epsilon_{\nu\lambda\sigma\rho}t^\rho\big]_{\alpha\dot\beta}R_\sigma,\\
 T(\bar J_{\mu\dot\alpha}J_{\nu\beta}R_\lambda):\ & a\big[\tfrac12\delta_{\nu\sigma}t^\lambda+\tfrac13\delta_{\lambda\sigma}t^\nu-\tfrac13\delta_{\nu\lambda}t^\sigma
      +\tfrac\varsigma6\epsilon_{\nu\lambda\sigma\rho}t^\rho\big]_{\beta\dot\alpha}R_\sigma .
\end{aligned}                                                                                    \tag{13}
$$

*(c) Three currents. The only nonzero ones are those of $J_\varepsilon$ with
$J(\psi),J(\bar\psi),J(\bar\psi')$ and the mirror image. They are combinations of the $R_\sigma$,
and they are not zero. For $\psi^{\nu\beta}=\delta_{\nu\nu_0}\varepsilon_2^\beta$ the value is
minus the coefficient of $k_{\nu_0}$ in (5) for $j_1=J_\varepsilon$, $j_2=J_{\varepsilon_2}$ and
$K=\{J(\bar\psi),J(\bar\psi')\}$, without the last two terms on the left and with the symbols
$p,k,l_i$. The contacts of a current with $\Theta$ and a second current that are needed there are
the solution of (8).*

*All contacts are covariant under all rotations, and not only under the signed permutations.*

*Proof.* *Two labels.* Take (5) with one label $A$. The contacts $C_1(k\!\cdot\!j_2,A)$ and
$C_2(p\!\cdot\!j_1,A)$ have no other symbol. So with the symbols $p,k,P$ they are fixed by the
coefficients of $k$ and of $p$. If $A$ is a current this gives the contacts for all pairs
$(j_2,A)$. If $A$ is a bilinear it gives those of (b). The evaluation is a finite calculation with
the tensors in (3) and (6). We give the result, (12) and (13), and the checker does the
calculation from (5).

*The tensor and a current.* In (8) the last term is linear in $h=\frac12(k\xi+\xi k)$. By (10) of
the note on coinciding points it has the form
$$
   C_\varepsilon(p;\Theta(h),A)=h^{\nu\rho}\big[z_{\nu\rho}+p_\sigma x_{\sigma\nu\rho}+k_\sigma y_{\sigma\nu\rho}\big]
$$
with $z$ in $\mathcal V/\mathcal N$, where terms with $P$ are included, and $x,y$ in $V_3$, all
symmetric in $\nu\rho$. (8) gives $z$ and $x$ as coefficients of $k_\nu\xi_\rho$ and
$p_\sigma k_\nu\xi_\rho$. For $y$ it gives $Y_{\sigma\nu;\rho}$, the part of $y_{\sigma\nu\rho}$
symmetric in $\sigma\nu$. Then
$$
    y_{\sigma\nu\rho}=Y_{\sigma\nu;\rho}+Y_{\sigma\rho;\nu}-Y_{\nu\rho;\sigma} .                                                            \tag{14}
$$
So the contact is determined. The change of the scheme of $T(\Theta\Theta)$ in Lemma 3 does not
act on products with at most one $\Theta$.

*Three labels.* In (5) with two currents in $K$ the terms are $V_3$ with one symbol and $\Theta$
without a symbol. The coefficients of $k$ and $p$, with $P$ as the third symbol, vanish as
vectors, because $V_3$ has no null fields. The contacts of three currents are in these two
coefficients, and all other terms are known from the first two steps. If $K$ contains a bilinear
there is no new contact.

*Consistency.* The same contact is obtained from several relations, and the coefficients of the
other symbols have to vanish. This must be so, because all relations come from one functional, and
the checker confirms it. The tensors in (3)–(9) are invariant under rotations, and the steps are
linear and covariant. For the power of $a$ multiply $J$ and $\bar J$ by $\kappa$. This multiplies
$a$ by $\kappa^2$ and leaves $R$, $\Theta$, $\chi$ and $\bar\chi$ unchanged. So a contact of
$J_\varepsilon$ with $m$ currents and with values in $R$ has $a^{(m+1)/2}$, and one with values in
a current has $a^{m/2}$. $\square$

So in the standard scheme the coupling and the cutoff enter the contacts only through $a$ and
through the normalization of $\chi$ and $\bar\chi$. The contacts depend on all of (S1)–(S3). For
example the allowed change $u(\Theta_{\lambda\rho},J_\nu)=x\,\delta_{\lambda\rho}J_\nu$ keeps (S1)
and changes the first line of (12), because $T(\Theta J)$ occurs on the right of (11). The
products of currents and bilinears themselves depend on (S1) only. The lattice has only the signed
permutations, but no term that breaks the rotations is left. (12) contains the terms by which the
rotation in (17) of the note on coinciding points and the improvement in (14) there act on a third
label.

**Corollary 1 (composites).** *Let $E=T(A_1\cdots A_n)(\Phi)$ with currents and bilinears. The
flux of $J_\varepsilon$ around $E$ is the right side of (11) with $p=0$. So in (20) of the note on
coinciding points the terms $C^0_I$ for two currents, for a bilinear and a current, and for three
currents are (12), (13) and Theorem 1 (c), up to numbers. With these terms (19) there holds on all
composites.*

## 5. The order of the collisions, and other prescriptions

Let $A_K$ be a set of $n\ge2$ currents and bilinears. For $\varnothing\ne I\subsetneq K$ let $U_I$
be the set of positions where all distances between $I$ and $K\setminus I$ are positive. Each
point that is not on the total diagonal is in some $U_I$. For $\Phi$ with support away from the
total diagonal, and a partition of unity $\theta_I$ subordinate to the $U_I$, put
$$
         S_K(\Phi)=\sum_I\big(T(A_I)\,T(A_{K\setminus I})\big)(\theta_I\Phi) .                                                        \tag{15}
$$

**Theorem 2.** *(a) $S_K(\Phi)=T(A_K)(\Phi)$ for each partition of unity. So away from the total
diagonal the product depends only on the products of fewer labels, and not on the order in which
the labels are brought together.*

*(b) Let $\eta\in C_c^\infty$ be a function of the differences of the positions that is one near
zero, and $\eta_q(y)=\eta(y/a_q)$. If $K$ is not a pair of currents, then for all $\Phi$ and
separated $W$, with $\omega^{\rm c}$ as in the note on coinciding points,*
$$
   \big|\,\omega^{\rm c}\big(S_K((1-\eta_q)\Phi);W\big)-\omega^{\rm c}\big(T(A_K)(\Phi);W\big)\big|\le C\,L^{-q/20} .                                     \tag{16}
$$
*If $K$ is a pair of currents this holds after adding $O(v_q;\Phi|)$ with bilinears $v_q$ that do
not depend on $\Phi$ and $W$.*

*Proof.* (a) is the factorization in §1 of the note on coinciding points, extended from products
of functions by (2) there.

(b) By (a) the difference is $T(A_K)(\eta_q\Phi)$. Lemma 2 there is stated for the minimal scheme.
By (4) there $T(A_K)$ is a sum over partitions $\pi$ of $K$ of minimal products of the labels
$u_B(A_B)$, $B\in\pi$. A bilinear for a pair of currents has $4-w'=1=\sigma_B$. A number for a
block $B$ has at most $4-\sigma_B$ derivatives. On $\eta_q$ they cost $a_q^{-(4-\sigma_B)}$, and
the integral over the position of the block gives $a_q^4$ if other labels remain. So a block costs
at least the power $\sigma_B$ in all cases, and the total power is $\sigma_K$, as for single
labels. A number for $B=K$ drops out of $\omega^{\rm c}$. Now expand
$\Phi$ at one position as in the proof of Theorem 1 there. By Lemma 2 there, applied to
$\eta\,(y-y_1)^k$ after a partition into translates, $T(A_K)(\eta_q\Phi)$ is
$\sum_kO(v_{q,k};(\partial^k\Phi)|)$ plus numbers, up to $C a_q^{\sigma_K}L^{-q/20}$. The
component of $v_{q,k}$ of dimension $w'$ is at most $p_qL^{q/4}a_q^{\sigma_K+k-(4-w')}$. The
exponents are multiples of $\frac12$. So it tends to zero, faster than $L^{-q/20}$, unless
$w'+k\le4-\sigma_K$. Now $w'\ge3$, and the parity of $2w'$ is that of the number of currents. So
the exception is $\sigma_K=1$, $w'=3$, $k=0$, and $K$ is a pair of currents. $\square$

So a product of many supercurrents has no overall field counterterm at nested or total
coincidences beyond those of its pairs. Overlapping subtractions do not interfere, because by (a)
each of them is fixed on the common domain. These are statements on **nested** limits: in (15) the
limits of the products with fewer labels have been taken before $q\to\infty$. A cutoff such as
$\prod_{i<j}(1-\eta_q(y_i-y_j))$ on all pairs at once, with the pair terms at the same $q$, needs
a bound that is uniform when a third label is at a distance between $a_q$ and one. We do not prove
it.

**Prescriptions.** A *prescription* $T'$ assigns to each set of currents and bilinears a
functional $\omega_\infty(T'(A_K)(\Phi)W)$ on separated words, and in the same way for several
sets at positive distances. $T'(A)=A$. For $|K|\ge2$ let $S'_K$ be (15) with $T'$ in place of $T$.
We ask that $S'_K$ does not depend on the partition of unity, and that along some sequence of $q$,
for some $\eta$ and all $\Phi$, $W$
$$
     \omega_\infty\big(T'(A_K)(\Phi)W\big)=\lim_q\,\omega_\infty\Big(\Big[S'_K((1-\eta_q)\Phi)+\sum_kO(v'_{q,k};(\partial^k\Phi)|)+\sum_kn'_{q,k}\!\int(\partial^k\Phi)|\Big]W\Big) ,   \tag{17}
$$
where the vectors $v'_{q,k}$ have $w'+k\le4-\sigma_K$ and the numbers have $k\le4-\sigma_K$. They
are multilinear in the labels, covariant under proper signed permutations, and have the signs of
permutations. So at each stage $T'$ may use any cutoff function of the differences and any local
subtractions of the right dimension, chosen separately for each set and each scale. The stages are
nested as in (15).

**Theorem 3.** *(a) Each prescription is $T'=T^u$, where $u_B$ contains a field only for pairs of
currents. For $\bar JJ$ it is $e_{\mu\nu;\alpha\dot\alpha}(\Phi|)$ with one of five covariant
combinations of the $R_\lambda$, or a sum of them. For $JJ$ and for $\bar J\bar J$ there are two
combinations with $\varphi$ and two with $\bar\varphi$.*

*(b) Let $c,c'$ be the terms (13) of the note on coinciding points for $T'$. The change
$u(\bar J_\mu,J_\nu)=\frac12(c'-c)_{\mu\nu}$, $u(J_\mu,J_\nu)=-c_{\mu\nu}$ and the same for
$\bar J\bar J$ gives the standard scheme, up to numbers. In particular all prescriptions with (S1)
have the same products of all currents and bilinears, up to numbers.*

*Proof.* (a) Use induction. Let $T'=T^u$ for fewer labels, and let $T''(A_K)$ be the sum over the
partitions of $K$ into at least two blocks in (4) of the note on coinciding points. Then
$S'_K=T''(A_K)$ away from the total diagonal, and
$S'_K((1-\eta_q)\Phi)=T''(A_K)(\Phi)-T''(A_K)(\eta_q\Phi)$. Each term of $T''$ is a product $T$ of
labels $u_B(A_B)$, which are bilinears or numbers. So the estimate in the proof of Theorem 2 (b)
holds with the same $\sigma_K$. Hence $T'(A_K)-T''(A_K)$ is a limit of local fields with
$w'+k\le4-\sigma_K$, plus numbers. As in the proof of Theorem 1 of the note on coinciding points
this is a local field of the same kind. Fields occur only for a pair of currents, with $w'=3$ and
$k=0$, as above. The number of combinations is the multiplicity of the trivial representation, by
characters of the double cover of the $192$ proper signed permutations. $R_\lambda$ transforms
like a vector, and $\varphi,\bar\varphi$ are invariant. In charge the products $JJ$ and
$\bar J\bar J$ are equal modulo four.

(b) By Theorem 5 there (9) holds for $T'$, and $c$, $c'$ change by $+e$ and $-e$. So the stated
$u$ gives (S1). By (a) and Lemma 1 the pair terms are then those of the standard scheme, and there
are no others. $\square$

(17) contains the minimal scheme of the note on coinciding points and all its schemes (4) with the
bound on dimensions that are covariant. It does not say that a given lattice prescription has the
form (17).

## 6. The numbers of two currents

For $T(\bar JJ)$ the numbers in (13) of the note on coinciding points are, besides the flux,
$n(\Phi)=\int\big(n_\nu(\partial^x)\Phi\big)|$ and
$n'(\Phi)=\int\big(n'_\mu(\partial^x)\Phi\big)|$, with polynomials $n_\nu,n'_\mu$ with parts of
degree $d=2$ and $d=4$. The indices $\alpha\dot\alpha$ are omitted. $\partial^y$ is $-\partial^x$
under the integral.

**Proposition 1.** *There is a finite renormalization of $T(\bar JJ)$ by numbers with $n=n'=0$.
With it and (S1) the two divergences of $T(\bar JJ)$ are (16) of the note on coinciding points,
where the only number is that of the flux, (23) of the algebra note.*

*Proof.* Two divergences in the two orders give
$\sum_\nu k_\nu n_\nu(k)=\sum_\mu k_\mu n'_\mu(k)$, since the fields and the numbers of the flux
cancel, as in the proof of (14) there. A change by $\int(u_{\mu\nu}(\partial^x)\Phi)|$ adds
$\sum_\mu k_\mu u_{\mu\nu}$ to $n_\nu$ and $\sum_\nu u_{\mu\nu}k_\nu$ to $n'_\mu$. For the part of
degree $d$ let
$$
   m_\mu=n'_\mu-\frac1d\sum_\nu k_\nu\,\partial_\mu n_\nu,\qquad
   u_{\mu\nu}=-\frac1d\,\partial_\mu n_\nu-\frac{d\,\partial_\nu m_\mu+\partial_\mu m_\nu}{d^2-1} .                                  \tag{18}
$$
Here $\partial_\mu$ is the derivative in $k$. By Euler's formula
$\sum_\mu k_\mu\partial_\mu n_\nu=d\,n_\nu$. So $\sum k_\mu m_\mu=0$, and hence
$\sum_\mu k_\mu\partial_\nu m_\mu=-m_\nu$. This gives $\sum_\mu k_\mu u_{\mu\nu}=-n_\nu$ and
$\sum_\nu u_{\mu\nu}k_\nu=-n'_\mu$. The degree $d-1\le3$ is allowed, and (18) is covariant.
$\square$

For $T(JJ)$ there are no numbers, by charge. For three and more labels at one point the numbers
form a finite list, with at most $4\frac12-\sigma_I$ derivatives. They do not occur in the
contacts of Theorem 1, but they multiply the products of the other labels in (11). They are a
local functional of the parameters. We do not determine it.

## 7. What this gives

* **E13.2.** The Ward identity of any number of currents $J,\bar J$ and bilinears with all
  coincidences, nested or total, with all terms that contain a field. The contact of two currents
  supplies the tensor, the improvement and the term with a derivative of the other position. All
  further contacts are (12), (13) and Theorem 1 (c). After (S1)–(S3) there is no choice left in
  them. Different orders of nested collisions give the same product, and different prescriptions
  of the form (17) differ by one bilinear for each pair of currents and by numbers. All of this is
  for the functional $\omega_\infty$ on the target trajectory.
* **E12.2.** The transformation of products with coincidences is explicit up to numbers, with the
  three kinds of nonlinear terms.
* **E15.2.** The algebra on composites is that of Theorem 4 of the note on coinciding points. Now
  the local terms with a field in it are known. By (6) it closes on sources with a parameter that
  depends on the source.

It does not give the following.

* The numbers for three and more labels at one point.
* Cutoffs on all pairs at once, as explained after Theorem 2.
* A comparison with the nonlinear contact of the original marked lattice functional at a finite
  cutoff, with its exchange term and its gauge response. (17) is a condition on the prescription,
  and it is not verified here for that functional. The separate note named above gives a part of it.
* Products with $F,\bar F$, with two $\Theta$ and a further label, or with fields outside the
  multiplet.
* The flux at infinity and so global charges. Uniqueness of the limit.

## 8. Finite check

    python3 -I -B -W error check_overlap_current_contacts_dec26.py

The [checker](check_overlap_current_contacts_dec26.py) represents (3) and (9) on labels with
coefficients in a Grassmann algebra, at random complex symbols.

* (4) and (7) as identities of vectors. (5) for all pairs of currents and one label, with the
  parameters (6) and at general symbols.
* The contacts of two labels from (5) against the closed forms (12), (13) and their mirror images,
  for two values of $a$, the exchange of the two labels, and the agreement of the values from
  different relations.
* (8) with (14), for both kinds of currents, and the relation for (9). The dimension $400$ of both
  spaces in the proof of Lemma 3.
* The contacts of three currents, for both kinds of the divergent current: the same value from the
  three relations that contain it, no change in one other scheme of $T(\Theta\Theta)$ with values
  in $\Theta$, covariance under a complex rotation, the factor $a^2$, that they are not zero, and
  that the other combinations vanish. (5) for all pairs of labels in $K$ that are currents, at
  general symbols.
* The list of sets in §4 and in Theorem 2, the numbers five and two in Theorem 3, and (18).
* **One test that does not use the relation.** In the free theory the connected part of
  $T(\bar JJJ)$ between a gluino and a field strength is a sum of two tree diagrams. The changes
  of $T(\bar JJ)$ and $T(\Theta J)$ to (S1) and (S2) are computed from diagrams with one line.
  Then the divergence of $\bar J$, minus the contacts with one label, does not depend on the
  symbols, and equals the first line of (12). Three numbers are fitted: the normalization of the
  gluino line, and the weights of the two diagrams in $T(\Theta J)$, from the flux of $\Theta$ on
  $J$.

It does not test an estimate of the packets, a limit, or an interacting integral. In the free
theory the part of $J$ with the spin of one spinor vanishes. So the last test does not see the
terms with it.

## 9. Review

A separate agent of the same model family read this note against its sources. With its own
program, which uses no code of the checker, it confirmed (4), (6)–(9), (12), (13) with all signs
and mirror images, Theorem 1 (c), the count in Lemma 3, the numbers in Theorem 3 and (18), and by
hand the arguments for Lemmas 1–3 and Theorem 2. It found two false sentences. The first draft
said that no choice is left in the contacts after (S1), and that all contacts are linear in $a$.
It found that simultaneous cutoffs were claimed and not proved, two gaps in the proofs of Theorems
2 (b) and 3 (a), and inaccuracies in §§7 and 8. All are repaired above. The repairs were not read
again. It took the theorems of the sources as given, and did not recompute the test in the free
theory.

All of $82$ deliberate changes of the checker were caught. A reading by another model family is
asked for.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
