# Full untwisted transformation contacts after physical source amputation

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), route `adjoint_overlap`, existing gate E12. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, `/root/overlap`. Date: 7 December 2026, Asia/Shanghai. Input main: `40753c018e513e1c0114269c7270aa2318530ee5`. File scope: this proof, its exact checker, receipt and distinct reviews in the existing overlap research directory.

The complete finite source contact has an exact local formula for every original gauge and gluino generator and every ordered composite. It has a complete, unique image under the actual nonlinear fermionic Legendre map. The image includes the gauge response of the inverse source map, the original scalar body and all higher interactions. Its one-leg linear amputation increases a source-row norm by at most `2b/(b+1)` at original ternary block width `b`. The proof makes no continuum supercurrent or complete-E12 claim.

This extends [the original regulated Ward identity](ward20_current_and_defect.md), which already proves the identity with the abstract source variation `Q_xi O`. Here the sitewise generator contacts are evaluated explicitly and then transported through [the complete gauge-integrated Legendre transform](full_source_legendre_axial_dec07.md). The earlier [same-chirality two-current calculation](chiral_supercurrent_contact.md) is a different, already proved special coefficient; it is not re-awarded here.

## 1. The original local variation and its complete contact

Use the zero-center, theta-zero theory at beta>0. Keep the positive fermionic exponent `lambda^T C D lambda/2`, the half-normalized overlap `D`, the smooth supported gauge weight, all twelve Majorana coordinates at each site, and the original thermal seam. The current `S_mu`, clover `F`, coupling `g^2=4/beta`, endpoint derivatives `X_(e,a)`, and complete defect `B` are exactly equations (1), (11), (16), (17) of [the current and defect proof](ward20_current_and_defect.md), at this input with Git blob `b329e53892664337843c780a5750c964309e57af`. In particular `B` contains the full differentiated overlap operator and the smooth weighted collar derivative. Neither is absorbed into a source contact.

The two endpoint derivatives at a site occur with exactly the original coefficients:

\[
 X_{(x,\mu),a}
  +(\operatorname{Ad}U_{x-\mu,\mu}^{-1})^{ac}X_{(x-\mu,\mu),c}.
\tag{1}
\]

These are the original normalized adjoint indices, with `tr(T_a T_c)=-delta_(ac)/2`. All displayed sums retain their full ranges.

For every ordered polynomial `O(U,lambda)` with smooth gauge coefficients and every full four-component commuting thermal spinor `xi`, the original variation gives the following exact local contact:

\[
\begin{aligned}
gQ_\xi O
=\sum_x\xi_x^TC\bigg[
 &\frac{g^2}{2}\sum_{\mu,a}\gamma_\mu\lambda_x^a
                        \left[X_{(x,\mu),a}+(\operatorname{Ad}U_{x-\mu,\mu}^{-1})^{ac}X_{(x-\mu,\mu),c}\right]O\\
 &-2\sum_a\gamma(F_x^a)C^{-1}
                         \partial_{\lambda_x^a}^{L}O\bigg].
\end{aligned}
\tag{2}
\]

The left derivative in (2) is the column of the four original spinor derivatives, before multiplication by `C^(-1)`. It is not a derivative of a fixed-field inverse matrix. The odd field in the first line is ordered to the left of the differentiated observable.

To prove (2), first transpose the original link coefficient using
`(C gamma_mu)^T=C gamma_mu`. The incoming endpoint is transported back to `x`, giving (1). For the gluino shift use the actual `Q_xi lambda_x^a=(2/g) gamma(F_x^a) xi_x` and

\[
 \gamma(F_x^a)^T=-C\gamma(F_x^a)C^{-1}.
\]

This gives exactly the coefficient `-2` in the second line. The sign would be different if one copied a negative-exponent Wilson formula. These equalities use all four spinor components.

For the full physical row word of the Ward proof, write
`O=h(U)(F_1(U)lambda) ... (F_r(U)lambda)` in its stated order. The expression in square brackets in (2) is, without an unevaluated supersymmetry variation,

\[
\begin{aligned}
 &\frac{g^2}{2}\sum_{\mu,a}\gamma_\mu\lambda_x^a
  \bigg[(\left[X_{(x,\mu),a}+(\operatorname{Ad}U_{x-\mu,\mu}^{-1})^{ac}X_{(x-\mu,\mu),c}\right]h)\prod_{s=1}^r(F_s\lambda)\\
 &\hspace{22mm}
  +h\sum_{s=1}^r
      (F_1\lambda)\cdots
      ((\left[X_{(x,\mu),a}+(\operatorname{Ad}U_{x-\mu,\mu}^{-1})^{ac}X_{(x-\mu,\mu),c}\right]F_s)\lambda)\cdots(F_r\lambda)\bigg]\\
 &\quad-2h\sum_{a,s}(-1)^{s-1}
      \gamma(F_x^a)C^{-1}(F_s)_{x,a}^{T}
      (F_1\lambda)\cdots\widehat{(F_s\lambda)}\cdots(F_r\lambda).
\end{aligned}
\tag{3}
\]

In the last line `(F_s)_(x,a)^T` is the spin column of the indicated test row. The gauge derivative is even, so its product rule in the first two lines has no alternating sign. Moving the original odd link tangent to the far left cancels the slot sign that appeared in the original odd product rule. The fermion derivative retains `(-1)^(s-1)`. This distinction matters already with two coincident odd rows.

For a Wilson-loop factor, each positive occurrence of `U_e` in its ordered product is replaced by `T_a U_e`; each negative occurrence is replaced by `-U_e^(-1)T_a`. The same replacements evaluate every clover leaf, transporter and covariant average in (3). Thus (3) includes the derivative of the actual gauge-dependent row, not only the variation of its final gluino.

For example, the complete mass and current generators have the contacts

\[
\begin{aligned}
gQ_\xi\!\left(\frac12\lambda_x^TC\lambda_x\right)
 &=-2\xi_x^TC\sum_a\gamma(F_x^a)\lambda_x^a,\\
Q_\xi S_\nu(y)
 &=\sum_a\bigl(Q_\xi\gamma(F_y^a)\bigr)\gamma_\nu\lambda_y^a
   +\frac2g\sum_a\gamma(F_y^a)\gamma_\nu\gamma(F_y^a)\xi_y,\\
Q_\xi\gamma(F_y^a)
 &=\sum_{e,c}v_{e,c}X_{e,c}\gamma(F_y^a).
\end{aligned}
\tag{4}
\]

Here `v_(e,c)` is the original two-endpoint coefficient in equation (11) of the Ward proof. The last line is evaluated by the four-leaf replacement rule just given. All six oriented coordinate planes remain in `gamma(F)`. Products of the generators follow from (3), including all coincident slots. This is a local contact on the original fine supports; a deliberately extended transported row has its actual extended support.

The old exact Ward identity now reads sitewise

\[
 \left\langle
 \left[\sum_\mu\partial_\mu^cS_\mu+B\right](x)O
 \right\rangle
 =\left\langle
 \frac{g^2}{2}\sum_{\mu,a}\gamma_\mu\lambda_x^a\left[X_{(x,\mu),a}+(\operatorname{Ad}U_{x-\mu,\mu}^{-1})^{ac}X_{(x-\mu,\mu),c}\right]O
 -2\sum_a\gamma(F_x^a)C^{-1}\partial_{\lambda_x^a}^{L}O
 \right\rangle .
\tag{5}
\]

It is the insertion `div S+B`, not `div S` alone. The action insertion is before `O`. The independent values of the thermal test spinor on a fundamental box justify extracting every component of (5); seam-crossing terms use the original antiperiodic continuation.

## 2. Transport through every original physical block

Use the full physical block of width `b=3^j`, its coisometry `Q_b`, and its original independent normalized Gaussian noise. Write the retained field as

\[
 \chi_b=b^{-1/2}Q_b\lambda+\zeta,
 \qquad c_b=\frac{1-b^{-1}}2.
\tag{6}
\]

The noise gives exactly the original source contact `c_b C^(-1)`. At `b=1` it is absent. It is a normalized integration variable, not a second physical fermion. Hold this independent noise fixed when varying the original fields. The induced full retained-field variation is

\[
\begin{aligned}
 Q_\xi\chi_b
 ={}&\frac{2}{g\sqrt b}\,Q_b\gamma(F)\xi\\
 &+\frac1{\sqrt b}\sum_{e,a}v_{e,a}(X_{e,a}Q_b)\lambda.
\end{aligned}
\tag{7}
\]

The second line is quadratic in the original gluino and retains every derivative of the actual averaging paths and any complete transported frame. Equation (7) follows by changing variables between `chi_b` and the independent noise in the original unit Gaussian block. Its translation has Berezin determinant one. No block Jacobian, scalar Pfaffian, or moving row has been omitted.

For any observable originally expressed in the retained field, expand it using (6), apply (2) to its original fields, and integrate the noise with its original contact. This gives (5) with every contracted and uncontracted term. Equivalently, insert the whole ordered polynomial before the exact block integration. Both procedures are the same finite Berezin calculation. In particular, a charged fine component with zero vacuum coefficient can contribute to (5); no fixed-field source density is divided by that vacuum coefficient.

## 3. The complete source identity after nonlinear amputation

Use the exact notation and conventions of [the Legendre proof](full_source_legendre_axial_dec07.md), Git blob `6bf054b919411cb4bde43e428df8ca2a752c26c7`: smooth bounded real gauge-invariant sources `t_i h_i`, all left odd sources `eta`, the unnormalized `Z_b(t,eta)`, and

\[
 W_b=\log\frac{Z_b(t,\eta)}{Z_b(t,0)},\qquad
 \varphi=\partial_\eta^L W_b,\qquad
 \Gamma_b=W_b-\eta^T\varphi,\qquad
 \partial_\varphi^L\Gamma_b=\eta(t,\varphi).
\tag{8}
\]

Every expectation with subscript `(t,eta)` below means the complete original source-inserted integral divided by the complete `Z_b(t,eta)`. The latter inverse is the finite nilpotent inverse of its strictly positive scalar body. It is an algebraic source functional, not a probability at nonzero odd source. At real gauge sources the body remains the positive original gauge integral. All singular fine-field polynomials are integrated before (8) or its denominators are formed.

The actual quadratic derivative is `G_b(t) C^(-1)`, the raw ordered two-field covariance is `-G_b(t) C^(-1)`, and the cited theorem proves

\[
 \|G_b(t)^{-1}\|\le\frac{2b}{b+1}\le2.
\tag{9}
\]

Thus the full odd map in (8), including its higher terms, has the unique polynomial inverse used here. No Gaussian replacement of `Gamma_b` is made.

In the original exponent the odd variation of the fixed external sources is

\[
 Q_\xi\left(\sum_i t_i h_i+\eta^T\chi_b\right)
 =\sum_i t_iQ_\xi h_i-\sum_j\eta_jQ_\xi(\chi_b)_j.
\tag{10}
\]

The minus sign is forced by the left odd sources. Applying the exact weighted change of variables, then using (8), gives the full amputated Ward identity

\[
\begin{aligned}
 -\sum_{x,\mu}(\partial_\mu^c\xi_x)^TC
       \langle S_\mu(x)\rangle_{t,\eta(t,\varphi)}
 ={}&g\sum_i t_i\langle Q_\xi h_i\rangle_{t,\eta(t,\varphi)}\\
 &-g\sum_j(\partial_{\varphi_j}^L\Gamma_b)
                \langle Q_\xi(\chi_b)_j\rangle_{t,\eta(t,\varphi)}\\
 &-\sum_x\xi_x^TC\langle B(x)\rangle_{t,\eta(t,\varphi)}.
\end{aligned}
\tag{11}
\]

The order of the derivative of `Gamma_b` and the following even contact in the middle line is as written. Equations (2), (3) and (7) specify every variation on the right. The full cubic overlap response and gauge collar remain in the last line. Every coefficient of `Gamma_b` and every mixed gauge-source response enters (11) through the exact inverse source map. An equality restricted to its quadratic part would not imply (11).

More generally, apply the same change of variables to the whole source exponential followed by any ordered composite `O`. Before amputation it yields

\[
\begin{aligned}
 \sum_x\xi_x^TC\left\langle
   \left[\sum_\mu\partial_\mu^cS_\mu+B\right](x)O
                      \right\rangle_{t,\eta}
 ={}&g\langle Q_\xi O\rangle_{t,\eta}\\
 &+g\sum_i t_i\langle(Q_\xi h_i)O\rangle_{t,\eta}\\
 &-g\sum_j\eta_j\langle(Q_\xi(\chi_b)_j)O\rangle_{t,\eta}.
\end{aligned}
\tag{12}
\]

Substitution of the complete `eta(t,varphi)` gives all amputated composite contacts, with exactly the original product order. No differentiation at fixed classical field has been silently identified with differentiation at fixed source.

## 4. Marked Legendre contacts, the scalar body and gauge responses

To calculate a contact vertex in `Gamma_b`, insert a mark `tau O` in the same original source exponent, with `tau` of the parity of `O` and placed to its left. For an even mark only its first derivative is needed; for an odd mark it is an independent Grassmann variable. This marks the original physical observable, without changing any unmarked measure. Form the marked `W_b` and `Gamma_b` by exactly (8), and differentiate at zero mark while holding `t,varphi` fixed. The cancellation of the inverse-map derivative gives

\[
 \left.\partial_\tau^L\Gamma_b(t,\varphi;\tau O)\right|_{\tau=0}
 =\left[
       \langle O\rangle_{t,\eta}-\langle O\rangle_{t,0}
   \right]_{\eta=\eta(t,\varphi)}.
\tag{13}
\]

This follows from an even total differential of (8): the term
`(delta eta)^T varphi` in `delta W_b` cancels the same term in
`delta(eta^T varphi)`. It holds for either parity of the mark. If the odd mark introduces a nilpotent constant term in the mean field, the inverse still exists over the marked Grassmann algebra because its scalar linear matrix is unchanged and invertible. The formula is not restricted to even observables or a quadratic effective action.

For `O` replaced by the explicit spinor contact in (2) or (3), (13) is the complete contact vertex after amputation. The unnormalized scalar body is retained alongside `Gamma_b`, and

\[
 \left.\partial_\tau^L\log Z_b(t,0;\tau O)\right|_{\tau=0}
       =\langle O\rangle_{t,0}.
\tag{14}
\]

Adding (14) to (13) recovers the original absolute contact. This is essential when the variation of an odd physical generator is even and has a nonzero vacuum coefficient. Discarding (14) changes the physical contact normalization.

Gauge-source differentiation of a contact requires another term. The exact inverse relation implies, at fixed classical field,

\[
 \left.\partial_{t_i}\eta\right|_\varphi
 =-\left(\frac{\partial^L\varphi}{\partial\eta}\right)^{-1}
       \left.\partial_{t_i}\varphi\right|_\eta.
\tag{15}
\]

The matrix in parentheses has entries `partial^L_(eta_j) varphi_k`. It is an even matrix over the full source algebra, with scalar matrix `G_b C^(-1)`. Its full inverse is obtained by a terminating nilpotent series. For any marked original observable independent of `t`, the resulting response of its absolute amputated insertion is

\[
\begin{aligned}
 \left.\partial_{t_i}
      \langle O\rangle_{t,\eta(t,\varphi)}\right|_\varphi
 ={}&\left[
   \langle h_iO\rangle_{t,\eta}
       -\langle h_i\rangle_{t,\eta}\langle O\rangle_{t,\eta}\\
 &\hspace{5mm}
   -\sum_j\left[
       \left(\frac{\partial^L\varphi}{\partial\eta}\right)^{-1}
       \left.\partial_{t_i}\varphi\right|_\eta
           \right]_j
        \partial_{\eta_j}^L\langle O\rangle_{t,\eta}
       \right]_{\eta=\eta(t,\varphi)}.
\end{aligned}
\tag{16}
\]

The odd coefficient in the last line is before the indicated left derivative. The connected vertex (13) has, in addition, the derivative of its displayed vacuum subtraction. Equation (16) retains the scalar gauge response, the inverse-map response and the original differentiated source coefficients. The same formula applies to each local contact component of (2). In particular neither replacing the gauge-dependent row by its mean nor differentiating a Gaussian effective matrix reproduces (16).

At `varphi=0`, the Jacobian of the inverse map is exactly `C G_b^(-1)`. Therefore each one-leg contact row obtained from (13) obeys

\[
 \left\|
 \left.\partial_\varphi^L\partial_\tau^L\Gamma_b
                                     \right|_{\varphi=\tau=0}
 \right\|
 \le\frac{2b}{b+1}
 \left\|
 \left.\partial_\eta^L\langle O\rangle_{t,\eta}
                                     \right|_{\eta=0}
 \right\|.
\tag{17}
\]

The statement includes a zero row on either side when parity requires it. For several output components use the induced matrix norm. This is an amputation bound in the original row normalization; it does not bound the input row on the right. For the physically rescaled quadratic kernel at terminal spacing `ab>=ell>0`, the corresponding inverse is bounded by `2/ell`, as in equation (17) of the input Legendre theorem. No cutoff-uniform estimate for higher contact vertices or their physical derivatives is inferred.

## 5. Contact normalization and improvements

Equations (2) and (3) show that each spinor component of the contact is an odd derivation on the original ordered observable algebra. All coincident products use the same derivative and hence the same coefficients; no spectator is used to choose a new normalization. Evaluating the first or last odd slot yields the corresponding displayed graded sign. Transport by the invertible full source map and the retained body in (13)–(14) preserves this one contact prescription. Its image in classical fields need not be a first-order derivation: higher connected interactions enter through (11), (13) and (16). Those terms are retained rather than replaced by products of mean fields.

For the usual antisymmetric current improvement, take each `L_(nu mu)` to be a gauge-invariant spinor insertion with the original thermal continuation. Keep the ordinary central differences of these gauge-invariant insertions and replace

\[
 S_\mu\longmapsto S_\mu+
          \sum_\nu\partial_\nu^c L_{\nu\mu},
 \qquad L_{\nu\mu}=-L_{\mu\nu}.
\tag{18}
\]

These ordinary differences commute on the same spin bundle, including its seam; no commutation of covariant differences is asserted. Thus
`sum_(mu,nu) partial_mu^c partial_nu^c L_(nu mu)=0` identically. Every contact in (5), (11), (12), (13) is unchanged. A mixing of observable generators uses the complete chain rule (3), including derivatives of any gauge-dependent coefficients. These are exact allowed changes of presentation of the same original source functional. They do not authorize dropping an equation insertion, changing the physical current's overall coefficient or choosing a spectator-dependent counterterm.

## 6. Acceptance boundary and exact replay

The result supplies the complete finite all-generator transformation contacts, their exact all-depth transport, the full nonlinear amputated contact identity, the required scalar-body and gauge-response terms, and the uniform one-leg amplification factor. It does not supply a renormalized current distribution, a common continuum limit for all contacts, local subtraction bounds for the higher amputated vertices, or the physical spacetime transformation normalization after that limit. Those are the remaining E12 conditions. The full current and both chiralities remain throughout; the exact nonzero defect in (5) remains part of the theorem.

The companion [exact checker](check_full_amputated_susy_contacts_dec07.py) uses complete finite exterior polynomials, with the physical positive-exponent source order. It tests even and odd insertion marks, exact inverse compositions, nonzero quartic contact corrections, the fixed-classical-field gauge response, scalar-body recovery, the full Clifford transpose signs and source-saturated summands. Its finite fixtures do not certify a fluctuating continuum theorem. A separate analytic and scope review is required for any default partial assessment. The research contribution changes no ledger or criterion.

Signed: ChatGPT GPT-6 Astra Pro, `/root/overlap`, under Li Botao's research authorization.
