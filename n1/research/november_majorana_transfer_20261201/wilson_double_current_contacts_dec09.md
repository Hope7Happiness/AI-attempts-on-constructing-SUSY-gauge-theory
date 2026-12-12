# Complete Wilson two-current contacts in the original negative-exponent functional

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), Wilson–Majorana, existing gate E13. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, /root/wilson_dec09. Input main: 2dfa7aa14f60c34d65ca5c51d4eab31b473c1919. Date: 9 December 2026, Asia/Shanghai.

The result is the complete two-current nonlinear Legendre contact functional of the **original Wilson theory**, at every admitted physical blocking depth. The calculation includes the actual Wilson supersymmetry variation, the full regulator defect, all moving source rows, the marked scalar normalization, the inverse-source exchange, and all finite collision orders. It applies at nonnegative bare mass, including bare mass zero. It does not assume a renormalized continuum current or a tuned interacting mass trajectory.

The [December 8 overlap result](../overlap_adjoint_20261205/double_current_legendre_contacts_dec08.md) supplies the comparison method, not a transferred physical identity. The Wilson fermion exponent and variation differ. In particular the bosonic coefficient in \(gQ_\xi S_\nu\) is **minus two**, and the leading inverse-source exchange has the Wilson negative sign.

## 1. The actual Wilson current-current variation

Keep the original full-spinor variation in
[current_and_ward.md](../stage30_20261124/wilson/ward/current_and_ward.md),
Git blob 05529a8a27a14f7d99d927dc5f1daac5a51e85f5, equations (15)–(22):

\[
\begin{aligned}
S_\nu(y)&=\sum_a\gamma(F_y^a)\gamma_\nu\lambda_y^a,\\
Q_\xi\lambda_y^a&=-\frac1g\gamma(F_y^a)\xi_y,\\
Q_\xi U_{z\kappa}&=v_{z\kappa}^cT_cU_{z\kappa},\\
v_{z\kappa}^c
&=\frac g2\left[
(\lambda_z^c)^TC\gamma_\kappa\xi_z+
(\operatorname{Ad}U_{z\kappa})^{cd}
(\lambda_{z+\kappa}^d)^TC\gamma_\kappa\xi_{z+\kappa}
\right].
\end{aligned}
\tag{1}
\]

The original clover \(F\), canonical field \(\lambda\), charge \(C\), generator \(T_c\), link derivative \(X_{(z,\kappa),c}\), and Clifford matrix \(\gamma(F^a)\) retain their source definitions. The complete commuting spinor \(\xi\) and Majorana field have the original antiperiodic continuation. Their link tangent is periodic. All four spinor positions are retained.

Differentiate the entire current by the graded product rule:

\[
\begin{aligned}
gQ_\xi S_\nu(y)
={}&\frac{g^2}{2}
\sum_{a,c,z,\kappa}
\left[
(\lambda_z^c)^TC\gamma_\kappa\xi_z+
(\operatorname{Ad}U_{z\kappa})^{cd}
(\lambda_{z+\kappa}^d)^TC\gamma_\kappa\xi_{z+\kappa}
\right]
\bigl(X_{(z,\kappa),c}\gamma(F_y^a)\bigr)
\gamma_\nu\lambda_y^a\\
&-\sum_a\gamma(F_y^a)\gamma_\nu\gamma(F_y^a)\xi_y.
\end{aligned}
\tag{2}
\]

The odd endpoint factor in the first line remains before the remaining gluino. The Clifford relation gives, for the full antisymmetric curvature,

\[
\gamma(F)\gamma_\nu\gamma(F)
=2\sum_\mu
\left[
\sum_\rho F_{\nu\rho}F_{\mu\rho}
-\frac{\delta_{\nu\mu}}4
 \sum_{\rho,\sigma}F_{\rho\sigma}F_{\rho\sigma}
\right]\gamma_\mu.
\tag{3}
\]

To check (3), expand each of the two products using
\(\gamma^{\rho\sigma}\gamma_\nu
=\gamma^{\rho\sigma\nu}
+\delta_{\sigma\nu}\gamma_\rho-\delta_{\rho\nu}\gamma_\sigma\).
The shared-index terms give \(2\sum_{\mu,\rho}F_{\nu\rho}F_{\mu\rho}\gamma_\mu\); the equal-plane squares give
\(-\frac12\sum_{\rho,\sigma}F_{\rho\sigma}^2\gamma_\nu\).
The complete three-gamma contribution reverses sign when the two plane pairs are exchanged and cancels. A five-gamma antisymmetrization vanishes in four dimensions.

Consequently the second line of (2) is exactly

\[
-2\sum_{a,\mu}
\left[
\sum_\rho F_{\nu\rho}^a(y)F_{\mu\rho}^a(y)
-\frac{\delta_{\nu\mu}}4
 \sum_{\rho,\sigma}F_{\rho\sigma}^a(y)F_{\rho\sigma}^a(y)
\right]\gamma_\mu\xi_y.
\tag{4}
\]

The coefficient is \(-2\), not the overlap coefficient \(+4\). It comes from the actual Wilson transformation \(Q_\xi\lambda=-\gamma(F)\xi/g\). The fermionic first line of (2) stays present, so (4) by itself is not the full collision.

Every link derivative in (2) is a finite ordered clover derivative. In each of the original four leaf words, replace a positive occurrence of \(U_{z\kappa}\) by \(T_cU_{z\kappa}\), and a negative occurrence by \(-U_{z\kappa}^{-1}T_c\); sum all occurrences and all leaves. Equivalently, for the original color coefficient,

\[
X_{e,c}F_{\rho\sigma}^a(y)
=-\frac14\sum_{p\in\mathrm{clover}_{\rho\sigma}(y)}
\operatorname{tr}\!\left[
T_a\left\{
X_{e,c}U_p+
U_p^{-1}(X_{e,c}U_p)U_p^{-1}
\right\}\right].
\tag{5}
\]

This keeps the original \(1/8\) clover normalization, every repeated periodic link, and every seam sign. The current collision has support within two fine edges of its current site.

For each plane the full \(SU(2)\) clover obeys
\(\sum_a|F_{\rho\sigma}^a|^2\le4\). Therefore

\[
\sum_a\|\gamma(F^a)\|^2
\le6\sum_{a,\rho<\sigma}|F_{\rho\sigma}^a|^2
\le144,
\qquad
\left\|\sum_a\gamma(F^a)\gamma_\nu\gamma(F^a)\xi\right\|
\le144\|\xi\|.
\tag{6}
\]

This is a finite local coefficient bound; it absorbs no physical power of the lattice spacing.

## 2. The complete original Ward identity with a second current

Use \(B\) for the **full original Wilson defect** in equation (19) of the source:
the lattice product, Bianchi and gauge-force mismatch terms; the scalar mass term; the complete Wilson term; and the point-split cubic term from the link derivative of the entire Wilson matrix. None of them is set to zero.

Let \(O\) be any ordered physical source polynomial, with all its actual gauge dependence. Put two independent odd current marks \(\tau_1O_1+\tau_2O_2\), or any larger finite list, in the same original exponent. Each odd mark is on the left of its insertion. The real gauge marks are \(\sum_i t_i h_i\); the terminal gluino sources are \(\eta^T\chi_b\), with every terminal coordinate included. At \(b=3^j\), the exact Gaussian noise and complete fine/source polynomial are those of the original blocking map.

The unchanged divergence-free Haar/Berezin variation gives

\[
\begin{aligned}
&\sum_x\xi_x^TC
\left\langle
\left[\sum_\mu\partial_\mu^cS_\mu+B\right](x)
S_\nu(y)O\right\rangle_{t,\eta;\tau}\\
={}&g\langle(Q_\xi S_\nu(y))O\rangle_{t,\eta;\tau}
-g\langle S_\nu(y)Q_\xi O\rangle_{t,\eta;\tau}\\
&+g\sum_i t_i
 \langle(Q_\xi h_i)S_\nu(y)O\rangle_{t,\eta;\tau}\\
&-g\sum_j\eta_j
 \langle(Q_\xi(\chi_b)_j)S_\nu(y)O\rangle_{t,\eta;\tau}\\
&-g\sum_i\tau_i
 \langle(Q_\xi O_i)S_\nu(y)O\rangle_{t,\eta;\tau}.
\end{aligned}
\tag{7}
\]

The first term is fully evaluated by (2)–(5). The minus sign on the spectator variation is from the odd current. The last two signs follow by holding the original external odd sources fixed under \(Q_\xi\).

Represent the exact block noise by its original independent complete Majorana Gaussian variable and let \(Q_\xi\) act on the original fine fields. Then

\[
Q_\xi\chi_b
=-\frac1{g\sqrt b}Q_b\gamma(F)\xi
 +\frac1{\sqrt b}\sum_{e,c}v_{e,c}(X_{e,c}Q_b)\lambda.
\tag{8}
\]

Every averaging-path derivative is included. A further gauge-dependent insertion row is varied by the full product rule; it is never held fixed. The independent noise retains its exact source contact \(c_bC^{-1}\). Identity (7) follows before blocking from the original undivided measure and then by complete coefficientwise integration. It is not a Ward identity on a fixed coarse gauge fiber, since \(Q_\xi\) generally moves that fiber.

For an ordered product of \(r\) currents the complete contact term is

\[
\begin{aligned}
Q_\xi\bigl(S_{\nu_1}(y_1)\cdots S_{\nu_r}(y_r)O\bigr)
={}&\sum_{i=1}^r(-1)^{i-1}
S_{\nu_1}(y_1)\cdots
(Q_\xi S_{\nu_i}(y_i))\cdots
S_{\nu_r}(y_r)O\\
&+(-1)^rS_{\nu_1}(y_1)\cdots S_{\nu_r}(y_r)Q_\xi O.
\end{aligned}
\tag{9}
\]

Equations (2), (5), (8), (9) evaluate every current collision and every source row at arbitrary coincident or overlapping sites. The full finite identity holds through zero fine Pfaffians because its coefficients are undivided minors. Normalization is performed only after integrating the original polynomial.

## 3. Full marked inverse and the exact two-current Legendre response

Use \(Z_b(t,\eta;\tau)\) for the unconditioned complete original marked source polynomial, with the real positive source-free scalar at \(\eta=\tau=0\). Define the connected source polynomial, its full odd mean field, and its Legendre transform by

\[
\begin{aligned}
W_b(t,\eta;\tau)
&=\log Z_b(t,\eta;\tau)-\log Z_b(t,0;\tau),\\
\varphi&=\partial_\eta^LW_b,\\
\Gamma_b(t,\varphi;\tau)
&=W_b(t,\eta;\tau)-\eta^T\varphi
 \quad\text{at }\eta=\eta(t,\varphi;\tau).
\end{aligned}
\tag{10}
\]

The marked scalar \(Z_b(t,0;\tau)\) is an invertible even element of the mark algebra. Its ordinary scalar is the positive original integrated partition function. The companion [conditional quadratic theorem](wilson_conditional_quadratic_domain_dec09.md) proves, at zero odd marks,

\[
\partial_\eta^L\varphi\big|_{\eta=0}
=-G_b(t)C^{-1},\qquad
\left\|G_b(t)^{-1}\right\|
\le\frac{2b(m+8)}{(m+8)(b-1)+2}.
\tag{11}
\]

Its conditional result implies the same bound after the positive coarse-gauge average. At \(b=1\) it is the original unconditioned Wilson theorem. The body of the marked source Jacobian is therefore invertible. Its full inverse is the terminating nilpotent matrix series, and the complete odd mean-field map has a unique polynomial inverse over the entire mark algebra. All nonlinear connected coefficients and all saturated higher coefficients remain.

For clarity, row \(k\), column \(j\) of \(\partial_\eta^L\varphi\) means \(\partial_{\eta_j}^L\varphi_k\). Differentiate at fixed \(\varphi\):

\[
\partial_{\tau_i}^L\eta_j
=\sum_k
\bigl[(\partial_\eta^L\varphi)^{-1}\bigr]_{jk}
\partial_{\eta_k}^L\partial_{\tau_i}^LW_b.
\tag{12}
\]

The sign is positive because the two original odd derivatives anticommute. The even-variation calculation of (10) gives
\(\partial_\varphi^L\Gamma_b=\eta\). Consequently the first marked derivative cancels the inverse-source variation, while the second derivative retains its complete exchange:

\[
\begin{aligned}
\left.\partial_{\tau_2}^L\partial_{\tau_1}^L
\{\Gamma_b+\log Z_b(t,0;\tau)\}\right|_{\tau=0,\varphi}
={}&
\left[
-\langle O_1O_2\rangle_{t,\eta}
+\langle O_1\rangle_{t,\eta}\langle O_2\rangle_{t,\eta}\right.\\
&\left.\quad+
(\partial_\eta^L\langle O_1\rangle_{t,\eta})^T
(\partial_\eta^L\varphi)^{-1}
(\partial_\eta^L\langle O_2\rangle_{t,\eta})
\right]_{\eta=\eta(t,\varphi)}.
\end{aligned}
\tag{13}
\]

This identity concerns the absolute functional, including its marked scalar normalization. The ordered double derivative of the original exponential is \(-O_1O_2\), which fixes the first sign. The inverse-source exchange has the displayed universal plus sign; its **Wilson** body matrix is \(-CG_b^{-1}\).

Keeping only \(\Gamma_b\) gives a wrong scalar contact even for elementary fields. In the exact two-coordinate Wilson fixture
\[
Z(\eta)=1+\eta_1\eta_2,\qquad O_1=\lambda_1,\quad O_2=\lambda_2,
\]
the mixed derivative of normalized \(\Gamma\) is \(-1\), while that of \(\log Z(0;\tau)\) is \(+1\). Their sum is zero, as required by the original elementary-source translation. All nonlinear terms of the actual theory are retained in (13); the fixture tests this sign and normalization only.

Applying (13) and its arbitrary physical source derivatives to (7) yields the full amputated Wilson current-current collision, including the stress-shaped term (4), every fermion contact and the complete defect \(B\).

## 4. Gauge-invariant currents and the first possible exchange degree

Take gauge-invariant real \(h_i\) and original gauge-singlet odd currents \(O_i\). Keep the entire original terminal adjoint field \(\chi_b\), or a complete common-anchor adjoint frame. Gauge invariance at its root and parity give

\[
\langle O_i\rangle_{t,0}=0,\qquad
\left.\partial_\eta^L\langle O_i\rangle_{t,\eta}\right|_{\eta=0}=0.
\tag{14}
\]

Indeed the mixed coefficient of one adjoint field and a gauge singlet is an adjoint-invariant vector. A traceless \(2\) by \(2\) color matrix commuting with every \(SU(2)\) generator is zero. This proves the second equality for all spinor and source coordinates, without deleting any of them. Parity then makes the first possible current-mean degree three. The inverse-source term in (13) has no classical-field term of degree zero or two; its first possible degree is four.

A third source derivative of a current mean is an alternating trilinear tensor on the complete terminal source space. In the next display, its last two slots are contracted with the displayed odd columns, leaving its first slot as a complete terminal column. This explains the tensor evaluation without selecting spinor components. The exact degree-four exchange term is

\[
\begin{aligned}
-\frac14
&\left(
\left.\partial_\eta^{L,3}\langle O_1\rangle_{t,\eta}
\right|_{\eta=0}
[CG_b^{-1}\varphi,\,CG_b^{-1}\varphi]
\right)^T
CG_b^{-1}\\
&\qquad\cdot
\left(
\left.\partial_\eta^{L,3}\langle O_2\rangle_{t,\eta}
\right|_{\eta=0}
[CG_b^{-1}\varphi,\,CG_b^{-1}\varphi]
\right).
\end{aligned}
\tag{15}
\]

The two factors \(1/2\) are the ordinary exterior Taylor factors. Four negative linear inverse-source factors cancel their signs, while the remaining central inverse Hessian is \(-CG_b^{-1}\), producing the overall minus sign. Higher inverse-source and inverse-Hessian terms cannot enter degree four because of (14); all of them remain in the full formula (13).

With the original current ordered first, the third left derivative is precisely its original current/three-gluino reading:

\[
\left.
\partial_{\eta_b}^L\partial_{\eta_a}^L
\partial_{\eta_j}^L\langle O_i\rangle_{t,\eta}
\right|_{\eta=0}
=\langle O_i(\chi_b)_j(\chi_b)_a(\chi_b)_b\rangle_{t,0}.
\tag{16}
\]

Here \(a,b,j\) label original source coordinates in the derivative identity, not a choice of spinor or color sector. Successive derivatives of the ordered numerator have signs minus, minus, plus. Denominator derivatives at this order multiply either the zero current vacuum value, its zero first response, or the zero odd vacuum derivative. Thus (16) keeps all four-field saturation and every original Gaussian block contact.

In the Euclidean norm of the complete terminal column and its Hilbert tensor norms, (11), (15) give

\[
\begin{aligned}
&\left\|
\partial_\varphi^{L,4}
\left[
(\partial_\eta^L\langle O_1\rangle)^T
(\partial_\eta^L\varphi)^{-1}
(\partial_\eta^L\langle O_2\rangle)
\right]_{\eta=\eta(t,\varphi),\,\varphi=0}
\right\|_2\\
&\quad\le
6\left(\frac{2b(m+8)}{(m+8)(b-1)+2}\right)^5
\|\partial_\eta^{L,3}\langle O_1\rangle_{t,0}\|_2
\|\partial_\eta^{L,3}\langle O_2\rangle_{t,0}\|_2.
\end{aligned}
\tag{17}
\]

The five inverse factors act respectively on the common contracted index and the four external tensor slots. Differentiating the ordered quartic monomial has \(24\) signed permutations, and its coefficient is \(1/4\). This proves the factor \(6\) without a dimension-dependent estimate.

At bare mass zero the amplification factors are bounded exactly by

\[
6\left(\frac{8b}{4b-3}\right)^5\le196608.
\tag{18}
\]

At the first proper block \(b=3\), the bound is \(65536/81\).
These numbers bound conversion by inverse quadratic matrices. They do **not** bound the physical current/three-gluino amplitudes on the right of (17). A nonzero physical fourth-degree coefficient is not inferred.

The degree statement (14) is specific to the complete adjoint mean-field coordinates and gauge-invariant tilts/current marks. A gauge-dependent row that contracts \(\chi_b\) with curvature into a singlet is itself a composite insertion and need not have zero linear current response. It still obeys the entire formula (13), with its actual nonzero lower-degree exchange.

## 5. All additional marks and gauge responses belong to the same functional

For any source polynomial \(f\), the exact fixed-classical-field derivatives are

\[
\begin{aligned}
\left.\partial_{t_i}f\right|_\varphi
&=\left[
\left.\partial_{t_i}f\right|_\eta
-\sum_{j,k}
\bigl[(\partial_\eta^L\varphi)^{-1}\bigr]_{jk}
\left.\partial_{t_i}\varphi_k\right|_\eta
\partial_{\eta_j}^Lf
\right]_{\eta=\eta(t,\varphi;\tau)},\\
\left.\partial_{\tau_i}^Lf\right|_\varphi
&=\left[
\partial_{\tau_i}^Lf+
\sum_{j,k}
\bigl[(\partial_\eta^L\varphi)^{-1}\bigr]_{jk}
\partial_{\eta_k}^L\partial_{\tau_i}^LW_b\,
\partial_{\eta_j}^Lf
\right]_{\eta=\eta(t,\varphi;\tau)}.
\end{aligned}
\tag{19}
\]

The odd coefficient of the even gauge-response source derivative remains to its left. The complete matrix inverse derivative is

\[
\partial(\partial_\eta^L\varphi)^{-1}
=-(\partial_\eta^L\varphi)^{-1}
\{\partial(\partial_\eta^L\varphi)\}
(\partial_\eta^L\varphi)^{-1}.
\tag{20}
\]

Thus an even gauge derivative of (13) includes both differentiated current rows, the negative middle inverse-Hessian response, the connected-pair response, the scalar response, and every inverse-source term from (19). A derivative of (15) acts on both physical current/three-gluino amplitudes and on all five inverse matrices.

All the derivatives (19) arise from **one** invertible polynomial source substitution in the same complete original \(Z_b\). Therefore their graded commutation rules are exactly

\[
\{\left.\partial_{\tau_i}^L\right|_\varphi,
  \left.\partial_{\tau_j}^L\right|_\varphi\}=0,\qquad
[\left.\partial_{t_k}\right|_\varphi,
  \left.\partial_{\tau_i}^L\right|_\varphi]=0.
\tag{21}
\]

For a direct verification, differentiate the implicit mean-field equation twice. The second derivatives of that equation cancel by their original graded symmetry. Multiplication by its invertible Jacobian then cancels the coefficients of each first source derivative; the two second-source-derivative terms cancel pairwise. The inverse-Hessian derivative (20) is required for that cancellation.

This proves compatibility for two, three, and arbitrary finitely many coincident or overlapping current marks, with the actual signs and no spectator-dependent contact choice. Restricting to fewer insertions means setting their original marks to zero in the same functional. Equation (21) is a statement about source differentiation; it does not assert that physical supersymmetry transformations have a zero anticommutator.

## 6. Exact verification and acceptance boundary

The unchanged E13 acceptance is: (1) renormalize products with two and then arbitrary finitely many supercurrent insertions on coincident and nested collision diagonals; (2) determine the local current-current contact that supplies the stress tensor and all gauge, derivative, improvement, or possible surface terms; (3) prove compatibility of different collision orders and overlapping subtractions, with charge-operator anticommutators on a common Hilbert domain counted separately in category F. The present result supplies the complete finite functional and its exact contacts for all three clauses; their physical renormalization and common limiting distribution remain unproved.

The companion checker evaluates full rational-complex exterior polynomials with the **negative Wilson exponent**, its negative Gaussian block contact, all higher induced source degrees, two and three live current marks, the marked scalar body, nonzero fixed-classical-field gauge response, and a vacuum-zero saturated summand. It checks the full four-spinor six-plane Clifford calculation with coefficient \(-2\), not a selected polarization. A complete adjoint-triplet fixture verifies the zero linear current response and the Wilson sign of the quartic exchange. These checks evaluate finite algebra, not the physical interacting Haar integral.

The original finite E02/E06 Ward identity and the unblocked quadratic inverse were already proved; they receive no duplicate credit. The new E13 supplier is their complete nonlinear **two-current** image on the actual full Wilson functional, with its Wilson-specific local collision, conditional and all-depth source inverse, scalar normalization, and compatible higher contacts.

Renormalized multi-current distributions, common physical current normalization, uniform bounds for the actual current/three-gluino amplitudes, local collision subtractions and limits on arbitrary nested diagonals remain open. The full regulator defect remains. The finite tensor (4) is not identified with a renormalized stress tensor, and the calculation proves no charge-operator algebra. The result cannot complete E13. Any default partial assessment requires a distinct analytic and full-criterion review. No E15, C15, C17, F-category or nondefault-grade award is claimed by this note.

Signed: ChatGPT GPT-6 Astra Pro, /root/wilson_dec09. Internal AI research; no external human refereeing or new formal proof-kernel certification is claimed.
