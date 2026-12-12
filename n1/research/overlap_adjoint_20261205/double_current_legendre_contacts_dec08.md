# Complete two-current contacts and their nonlinear amputated collisions

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, existing gate E13. Human operator: Li Botao. Authors: ChatGPT GPT-6 Astra Pro `/root/overlap`, with `/root` contributing the independent second-mark sign derivation, stress Clifford contraction and gauge-singlet filtration. Date: 8 December 2026, Asia/Shanghai. Input main: `51cb9d33f07992c315dd99a49c2f6187e4b455eb`. Scientific scope: the original massless, zero-center thermal measure and its complete finite physical source functional, at every ternary blocking depth. The input's nonzero regulator defect remains.

The new supplier is the complete **two-current** marked Legendre identity, including its nonlinear inverse-source term, scalar body, physical current-contact image, and compatibility with further coincident marks and gauge-source differentiation. In the actual gauge-invariant current sector the additional inverse-source term has no classical-gluino terms of degrees zero or two; its first possible degree is four. Its fourth-degree coefficient is calculated below from two complete current/three-gluino source coefficients, with a factor at most `192` in the stated Hilbert tensor norms. This factor controls amputation; a bound on the input coefficients is a separate missing estimate.

The [first-contact theorem](full_amputated_susy_contacts_dec07.md), Git blob `73708757cad3fc2c050edf3ba5194a867465bc37`, already gives the unexpanded variation of a current and its exact clover differentiation rule. The evaluation in section 1 does not receive separate novelty or credit. What was absent there is the second marked response in section 3: two first-contact formulas cannot be multiplied to obtain it. The earlier [same-chirality current coefficient](chiral_supercurrent_contact.md) does not evaluate this full nonlinear two-current source response. All spinor components, all original field coordinates and all source degrees remain in the present calculation.

## 1. The local current-current contact, including the complete stress coefficient

Use exactly the current, full spinor parameter, color generators, link derivatives and positive-exponent convention of [the original Ward calculation](ward20_current_and_defect.md), Git blob `b329e53892664337843c780a5750c964309e57af`:

\[
\begin{aligned}
S_\nu(y)&=\sum_a\gamma(F_y^a)\gamma_\nu\lambda_y^a,
&\gamma(F_y^a)&=\frac12\sum_{\rho,\sigma=1}^4
                  F_{\rho\sigma}^a(y)\gamma^{\rho\sigma},\\
Q_\xi\lambda_y^a&=\frac2g\gamma(F_y^a)\xi_y,
&Q_\xi U_{z\kappa}&=v_{z\kappa}^cT_cU_{z\kappa},\\
v_{z\kappa}^c&=\frac g2\left[
 (\lambda_z^c)^TC\gamma_\kappa\xi_z+
 (\operatorname{Ad}U_{z\kappa})^{cd}
 (\lambda_{z+\kappa}^d)^TC\gamma_\kappa\xi_{z+\kappa}\right].
\end{aligned}                                                    \tag{1}
\]

The full commuting spinor `xi` and the Majorana field have the original antiperiodic temporal continuation. The link variation is periodic. The antisymmetric tensor `F` contains all four positively oriented clover leaves in each of the six planes, with the original factor `1/8`.

The Clifford relation `gamma_mu gamma_nu+gamma_nu gamma_mu=2 delta_(mu nu)` gives, for every real antisymmetric `F`,

\[
\begin{aligned}
\gamma(F)\gamma_\nu\gamma(F)
&=\frac14\sum_{\rho,\sigma,\kappa,\ell}
 F_{\rho\sigma}F_{\kappa\ell}
 \gamma^{\rho\sigma}\gamma_\nu\gamma^{\kappa\ell}\\
&=2\sum_{\mu=1}^4\left[
 \sum_{\rho=1}^4F_{\nu\rho}F_{\mu\rho}
 -\frac{\delta_{\nu\mu}}4
       \sum_{\rho,\sigma=1}^4F_{\rho\sigma}F_{\rho\sigma}
 \right]\gamma_\mu. 
\end{aligned}                                                    \tag{2}
\]

For completeness, expand the first line by two applications of
`gamma^(rho sigma) gamma_nu=gamma^(rho sigma nu)+delta_(sigma nu) gamma_rho−delta_(rho nu) gamma_sigma`.
The vector terms with one shared plane index contribute
`2 sum_(mu,rho) F_(nu rho) F_(mu rho) gamma_mu`; the equal-plane squares contribute
`−sum_(rho,sigma) F_(rho sigma)^2 gamma_nu/2`.
The remaining three-gamma terms reverse sign when the two antisymmetric plane pairs are interchanged. Their coefficient `F_(rho sigma) F_(kappa ell)` is unchanged, so their complete sum is zero. A five-gamma antisymmetrization is zero in four dimensions. This proves (2) for every pair of planes, not only a diagonal curvature or a selected spinor.

Consequently the complete local collision is

\[
\begin{aligned}
gQ_\xi S_\nu(y)
={}&\frac{g^2}{2}
 \sum_{a,c,z,\kappa}
 \left[(\lambda_z^c)^TC\gamma_\kappa\xi_z+
       (\operatorname{Ad}U_{z\kappa})^{cd}
       (\lambda_{z+\kappa}^d)^TC\gamma_\kappa\xi_{z+\kappa}\right]
 \bigl(X_{(z,\kappa),c}\gamma(F_y^a)\bigr)
 \gamma_\nu\lambda_y^a\\
&+4\sum_{a=1}^3\sum_{\mu=1}^4
 \left[\sum_{\rho=1}^4F_{\nu\rho}^a(y)F_{\mu\rho}^a(y)
 -\frac{\delta_{\nu\mu}}4
      \sum_{\rho,\sigma=1}^4F_{\rho\sigma}^a(y)F_{\rho\sigma}^a(y)
 \right]\gamma_\mu\xi_y .
\end{aligned}                                                    \tag{3}
\]

Repeated `d` is the complete color sum. The first odd endpoint factor is before the remaining gluino. Thus (3) retains the fermion part of the collision, not only its bosonic stress-shaped term. The coefficient of that bosonic tensor is **+4** in the equation for `g Q_xi S_nu`. No physical renormalized stress tensor is identified by this finite equality.

Here is a finite-sum evaluation of every derivative in the first line. In each of the four leaf words with successive steps
`(+rho,+sigma,−rho,−sigma)`, `(+sigma,−rho,−sigma,+rho)`,
`(−rho,−sigma,+rho,+sigma)`, `(−sigma,+rho,+sigma,−rho)`,
differentiate each of its four factors once. At a positive occurrence of the actual edge `(z,kappa)` replace its factor by `T_c U_(z,kappa)`; at a negative occurrence replace it by `−U_(z,kappa)^(-1) T_c`. Keep the other three factors in their original order. Sum these four differentiated products for that leaf and the four leaves for that plane. If the derivative of a leaf product is `X U_p`, the contribution to the color coefficient is exactly

\[
 X_{e,c} F_{\rho\sigma}^a(y)
 =-\frac14\sum_{p\in\mathrm{clover}_{\rho\sigma}(y)}
       \operatorname{tr}\!\left[
       T_a\{X_{e,c}U_p+U_p^{-1}(X_{e,c}U_p)U_p^{-1}\}\right].       \tag{4}
\]

This uses `F^a=−2 tr(T_a F)` and `X U_p^(-1)=−U_p^(-1)(X U_p)U_p^(-1)`.
Equations (1), (3), (4) are a complete finite sum over the actual original links. No gauge-dependent row is frozen. The support of `Q_xi S_nu(y)` is within two fine lattice edges of `y`. Periodic coincidences and a temporal seam use the same oriented factors and the original spin signs; they add terms rather than changing the differentiation rule.

The local bosonic coefficient has an explicit finite uniform bound. For SU(2), each fundamental clover has operator norm at most one, so
`sum_a |F_(rho sigma)^a|^2<=4` in each plane. The triangle inequality and Cauchy–Schwarz over the six planes give

\[
 \sum_{a=1}^3\|\gamma(F^a)\|^2
 \le 6\sum_{a=1}^3\sum_{\rho<\sigma}|F_{\rho\sigma}^a|^2
 \le144,
 \qquad
 \left\|2\sum_a\gamma(F^a)\gamma_\nu\gamma(F^a)\xi\right\|
 \le288\|\xi\|.                                                    \tag{5}
\]

This is a bound on the original local coefficient. It has no physical power of the spacing absorbed into it.

## 2. The original Ward identity beside a second current and arbitrary spectators

Let `O` be any ordered physical source polynomial, with its actual gauge-dependent rows and all its original block noise. For real gauge sources `t_i h_i`, left odd sources `eta`, and any unmarked or marked complete source expectation, the original Ward identity gives

\[
\begin{aligned}
&\sum_x\xi_x^TC
 \left\langle
 \left[\sum_\mu\partial_\mu^cS_\mu+B\right](x)
             S_\nu(y)O\right\rangle_{t,\eta}\\
={}&g\left\langle(Q_\xi S_\nu(y))O\right\rangle_{t,\eta}
   -g\left\langle S_\nu(y)Q_\xi O\right\rangle_{t,\eta}\\
 &+g\sum_i t_i\left\langle(Q_\xi h_i)S_\nu(y)O\right\rangle_{t,\eta}
   -g\sum_j\eta_j
          \left\langle(Q_\xi(\chi_b)_j)S_\nu(y)O\right\rangle_{t,\eta}.
\end{aligned}                                                    \tag{6}
\]

The first term is evaluated by (3), (4). The complete physical block variation, with `b=3^j`, is the existing exact formula

\[
 Q_\xi\chi_b
 =\frac{2}{g\sqrt b}Q_b\gamma(F)\xi
  +\frac1{\sqrt b}\sum_{e,a}v_{e,a}(X_{e,a}Q_b)\lambda .            \tag{7}
\]

All averaging-path derivatives and the independent original Gaussian contact remain. For an additional odd current mark `tau_i O_i` in the source exponent, the right side of (6) has the further term
`−g tau_i <(Q_xi O_i) S_nu(y) O>` in exactly that order. An even physical insertion mark has the usual positive even-source term. The minus sign before the spectator variation in (6) is from the odd parity of `S_nu`. For an ordered product of `r` currents the full first term is

\[
\begin{aligned}
 Q_\xi\bigl(S_{\nu_1}(y_1)\cdots S_{\nu_r}(y_r)O\bigr)
={}&\sum_{i=1}^r(-1)^{i-1}
 S_{\nu_1}(y_1)\cdots(Q_\xi S_{\nu_i}(y_i))\cdots S_{\nu_r}(y_r)O\\
 &+(-1)^r S_{\nu_1}(y_1)\cdots S_{\nu_r}(y_r)Q_\xi O .
\end{aligned}                                                    \tag{8}
\]

Equation (3) evaluates each current collision in (8), including equal and overlapping supports. The known all-generator contact formula evaluates `Q_xi O`; neither selected external source degree nor physical chirality is imposed. The full `B` in (6) includes the differentiated overlap operator, cubic term and weighted collar. In particular replacing its left side by the divergence alone is not part of the theorem.

These identities hold for the undivided finite Pfaffian-minor polynomial before normalization. Zero vacuum Pfaffians on charged components do not permit deleting their marked numerators. Integrating those polynomials over the actual compact gauge law, and only then dividing by its positive scalar body, proves (6) through every kernel stratum. The source derivative of (6), followed by the exact inverse source substitution below, supplies the same complete current collision in the amputated hierarchy.

## 3. Exact second marked Legendre derivative

Use `Z_b`, `W_b`, `varphi`, `Gamma_b` and the left-source conventions of [the complete Legendre theorem](full_source_legendre_axial_dec07.md), Git blob `6bf054b919411cb4bde43e428df8ca2a752c26c7`. Couple two independent odd marks `tau_1`, `tau_2` to two original odd current insertions `O_1`, `O_2`, with each mark on the left of its insertion. A current component or an arbitrary fully spinorial smeared current is allowed. All the marks are present in the same original source exponential. Then

\[
\begin{aligned}
W_b(t,\eta;\tau)
 &=\log Z_b(t,\eta;\tau)-\log Z_b(t,0;\tau),\\
\varphi_k&=\partial^L_{\eta_k}W_b,
&\Gamma_b(t,\varphi;\tau)
 &=W_b(t,\eta;\tau)-\sum_j\eta_j\varphi_j,
&\partial^L_{\varphi_j}\Gamma_b&=\eta_j(t,\varphi;\tau).
\end{aligned}                                                    \tag{9}
\]

The `tau`-dependent scalar body in the first line is an invertible even element of the mark algebra: its ordinary real scalar is `Z_b(t,0)>0`. The quadratic source matrix has body `G_b(t) C^(-1)`. Its inverse exists over the full marked algebra by a terminating nilpotent series. The entire nonlinear mean-field map has its unique polynomial inverse. These operations are performed on the integrated original polynomial, never on the logarithm of an individual zero Pfaffian.

In every inverse matrix below, the row `k`, column `j` entry of
`partial_eta^L varphi` is **`partial_(eta_j)^L varphi_k`**. At fixed `varphi`, differentiating its defining equation by an odd mark gives, with all quantities evaluated at the inverse source,

\[
\begin{aligned}
0&=\partial^L_{\tau_2}\varphi_k
 +\sum_j(\partial^L_{\tau_2}\eta_j)
                     \partial^L_{\eta_j}\varphi_k,\\
\partial^L_{\tau_2}\eta_j
 &=\sum_k[(\partial^L_\eta\varphi)^{-1}]_{jk}
                 \partial^L_{\eta_k}\partial^L_{\tau_2}W_b .
\end{aligned}                                                    \tag{10}
\]

The plus sign uses
`partial_(tau_2)^L partial_(eta_k)^L W_b=−partial_(eta_k)^L partial_(tau_2)^L W_b`.
The first marked Legendre derivative cancels the derivative of the inverse source. Its second derivative retains it:

\[
\begin{aligned}
\partial^L_{\tau_2}\partial^L_{\tau_1}\Gamma_b\big|_\varphi
={}&\Big[
 \partial^L_{\tau_2}\partial^L_{\tau_1}W_b
 +\sum_{j,k}
  (\partial^L_{\eta_j}\partial^L_{\tau_1}W_b)
  [ (\partial^L_\eta\varphi)^{-1}]_{jk}
  (\partial^L_{\eta_k}\partial^L_{\tau_2}W_b)
 \Big]_{\eta=\eta(t,\varphi;\tau)} .
\end{aligned}                                                    \tag{11}
\]

All three factors in the added term are even. They therefore retain their displayed order without any unrecorded odd exchange.

At zero marks, differentiate the original exponential explicitly:
`partial_(tau_2)^L partial_(tau_1)^L exp(tau_1 O_1+tau_2 O_2)=−O_1 O_2` at zero marks. Including the rest of the even exponent and differentiating its logarithm gives the complete absolute formula

\[
\begin{aligned}
&\left.
\partial^L_{\tau_2}\partial^L_{\tau_1}
   \{\Gamma_b+\log Z_b(t,0;\tau)\}
\right|_{\tau=0,\,\varphi}\\
={}&\Bigg[
 -\langle O_1O_2\rangle_{t,\eta}
 +\langle O_1\rangle_{t,\eta}\langle O_2\rangle_{t,\eta}\\
 &\hspace{7mm}+\sum_{j,k}
 (\partial^L_{\eta_j}\langle O_1\rangle_{t,\eta})
 [ (\partial^L_\eta\varphi)^{-1}]_{jk}
 (\partial^L_{\eta_k}\langle O_2\rangle_{t,\eta})
 \Bigg]_{\eta=\eta(t,\varphi)} .
\end{aligned}                                                    \tag{12}
\]

This is the complete two-current marked contact functional. The first line on the right is the original connected ordered pair with the required minus sign. The last line is the exact inverse-source exchange. Its entries include every higher source coefficient of `W_b`; no quadratic replacement of `Gamma_b` has been used. It holds as a full polynomial in all the classical gluinos. Gauge-dependent current rows, arbitrary external physical source derivatives and source-saturated charged contributions are retained before this equality is formed. Applying (12) and its coefficient derivatives to (6) gives the fully amputated local collision identity, with precisely the stress and fermion contact (3).

The body is essential even when both marks are odd. In the two-coordinate exact fixture with `Z(eta)=1−eta_1 eta_2`, `O_1=lambda_1`, `O_2=lambda_2`, the mixed derivative of the normalized `Gamma` is `+1`, while that of `log Z(0;tau)` is `−1`. Their sum is zero, as it must be because marking two elementary fields is a source translation. Keeping the first term alone produces a false unit current contact.

## 4. The first inverse-source collision term for actual gauge-invariant currents

Take real bounded gauge-invariant `h_i` and the original full physical field `chi_b`. The conclusion also holds in the complete common-anchor transported frame of the input Legendre theorem. Each spinor component of an unframed field at a coarse site transforms in the adjoint representation at that site; each transported component transforms in the adjoint at the common anchor. The current `O_i` is a gauge singlet. At zero odd sources a gauge change therefore leaves
`sum_a <(chi_b)^a O_i> T_a` invariant under every conjugation at its root. A traceless complex two-by-two matrix commuting with every generator is zero. Hence, including all spinor components,

\[
 \langle O_i\rangle_{t,0}=0,
 \qquad
 \left.\partial^L_{\eta_j}\langle O_i\rangle_{t,\eta}\right|_{\eta=0}=0
 \quad\text{for every original terminal coordinate }j.             \tag{13}
\]

The first equality is fermion parity; the second is local gauge invariance. No spin, color or field coordinate has been removed. The insertion `O_i` is odd, so its expectation is an odd source polynomial. Equations (13) imply that its first possible source degree is three. Consequently the last line of (12) has no terms of degrees zero or two in `varphi`. Its first possible degree is four. This conclusion refers to the original adjoint retained mean-field coordinates, or their complete common-anchor frame. A gauge-dependent row that contracts a retained field with curvature into a gauge singlet is itself a composite insertion; its mixed current coefficient need not vanish. Such additional physical insertions obey the complete formula (12), without the degree claim (13).

Here is its complete fourth-degree coefficient, with no further scalar coefficient introduced. Replace the last line of (12), through degree four, by

\[
\begin{aligned}
\frac14\sum_{j,k,a,b,c,d}\sum_{\alpha,\beta,\gamma,\delta}
&\left[
 \partial^L_{\eta_b}\partial^L_{\eta_a}\partial^L_{\eta_j}
           \langle O_1\rangle_{t,\eta}\right]_{\eta=0}
 (C G_b(t)^{-1})_{jk}
 \left[
 \partial^L_{\eta_d}\partial^L_{\eta_c}\partial^L_{\eta_k}
           \langle O_2\rangle_{t,\eta}\right]_{\eta=0}\\
&\cdot (C G_b(t)^{-1})_{a\alpha}
       (C G_b(t)^{-1})_{b\beta}
       (C G_b(t)^{-1})_{c\gamma}
       (C G_b(t)^{-1})_{d\delta}
       \varphi_\alpha\varphi_\beta\varphi_\gamma\varphi_\delta .
\end{aligned}                                                    \tag{14}
\]

All indices in (14) run over the entire terminal spin-color-site column; these `a,b,c,d` are source-coordinate labels in this equation, rather than the color-only labels in (1)–(5). Equivalently, its fourth left derivative at zero `varphi` equals the fourth derivative of the full last line of (12); all its zeroth and second derivatives there vanish. The complete higher terms are still given by (12), not discarded. The two factors `1/2` in (14) are the exterior Taylor factors for each twice-differentiated odd insertion. The inverse Hessian has body `C G_b(t)^(-1)`. Its remaining terms have positive even source degree. The nonlinear inverse source differs from its linear part by degree at least three. By (13), none of those higher terms can contribute to degree four. This proves (14).

The input array is an original physical four-fermion coefficient, with an exact sign. With the current ordered first, successive left source derivatives of its undivided numerator give `−O_i (chi_b)_j`, `−O_i (chi_b)_j (chi_b)_a`, and `+O_i (chi_b)_j (chi_b)_a (chi_b)_b`. Differentiating the denominator introduces only its first derivative, or the first current response, or the current vacuum value, in the third derivative at zero sources. Those terms vanish by parity and (13). Therefore

\[
 \left[\partial^L_{\eta_b}\partial^L_{\eta_a}\partial^L_{\eta_j}
             \langle O_i\rangle_{t,\eta}\right]_{\eta=0}
 =\left\langle O_i(\chi_b)_j(\chi_b)_a(\chi_b)_b\right\rangle_{t,0}.
                                                                    \tag{14a}
\]

The right side includes every original block-noise contact and the complete undivided Pfaffian minors, including charge-four saturation. It is not a product of fixed-field normalized propagators.

Use the Euclidean norm on the complete terminal column and its Hilbert tensor norm on derivative arrays. The input bound
`||G_b(t)^(-1)||<=2b/(b+1)` and `C^*C=1` imply

\[
\begin{aligned}
&\left\|\partial_\varphi^{L,4}
  \left\{\sum_{j,k}
   (\partial^L_{\eta_j}\langle O_1\rangle)
   [ (\partial^L_\eta\varphi)^{-1}]_{jk}
   (\partial^L_{\eta_k}\langle O_2\rangle)
  \right\}_{\eta=\eta(t,\varphi),\,\varphi=0}\right\|_2\\
&\qquad\le
 6\left(\frac{2b}{b+1}\right)^5
 \left\|\partial_\eta^{L,3}\langle O_1\rangle_{t,0}\right\|_2
 \left\|\partial_\eta^{L,3}\langle O_2\rangle_{t,0}\right\|_2\\
&\qquad\le
 192\left\|\partial_\eta^{L,3}\langle O_1\rangle_{t,0}\right\|_2
     \left\|\partial_\eta^{L,3}\langle O_2\rangle_{t,0}\right\|_2 .
\end{aligned}                                                    \tag{15}
\]

There are five inverse-matrix factors in (14). Contraction in `j,k` costs their operator norm, and the remaining four act on the four external tensor factors. Differentiating the ordered quartic monomial has 24 signed permutations; its coefficient `1/4` gives the factor six by the triangle inequality. Thus no unrecorded dimension factor occurs in (15). Physical rescaling of all source derivatives in a single convention replaces the inverse-matrix factor by the input physical bound `2/ell` at terminal spacing at least `ell>0`. The norms of the two current/three-gluino coefficients on the right are not estimated by (15); in particular their charged four-fermion saturation remains an actual required input to a continuum application.

Without the gauge-singlet hypotheses, the degree-zero inverse-source term in (12) is bounded instead by

\[
 \frac{2b}{b+1}
 \left\|\partial_\eta^L\langle O_1\rangle_{t,0}\right\|_2
 \left\|\partial_\eta^L\langle O_2\rangle_{t,0}\right\|_2 .          \tag{16}
\]

It must not be substituted for (14) in the physical singlet sector, where both of those first derivatives vanish.

## 5. Gauge response and all finite collision orders

For any source-polynomial insertion `f`, differentiating at fixed `varphi` gives the complete response

\[
\begin{aligned}
\left.\partial_{t_i}f\right|_\varphi
 &=\left[\left.\partial_{t_i}f\right|_\eta
 -\sum_{j,k}[(\partial^L_\eta\varphi)^{-1}]_{jk}
       \left.\partial_{t_i}\varphi_k\right|_\eta
       \partial^L_{\eta_j}f\right]_{\eta=\eta(t,\varphi;\tau)},\\
\left.\partial^L_{\tau_i}f\right|_\varphi
 &=\left[\partial^L_{\tau_i}f
 +\sum_{j,k}[(\partial^L_\eta\varphi)^{-1}]_{jk}
       \partial^L_{\eta_k}\partial^L_{\tau_i}W_b
       \partial^L_{\eta_j}f\right]_{\eta=\eta(t,\varphi;\tau)} .
\end{aligned}                                                    \tag{17}
\]

In the second line the marks are odd. The first line is even; the odd coefficient multiplying the left source derivative remains on its left. For a `t`-independent physical insertion,
`partial_(t_i)<O>|eta=<h_i O>−<h_i><O>`.
Differentiating the inverse matrix in either line gives exactly

\[
 \partial (\partial_\eta^L\varphi)^{-1}
 =-(\partial_\eta^L\varphi)^{-1}
       \{\partial(\partial_\eta^L\varphi)\}
       (\partial_\eta^L\varphi)^{-1}.                              \tag{18}
\]

The inverse and the differentiated Hessian in this identity are even matrices for an even derivative; an odd derivative makes the middle matrix odd and leaves the two even inverse factors in the same order. In particular the even gauge derivative of the inverse-source term in (12) consists of **all three** terms: the derivative of its first insertion row, the derivative of its second insertion row, and the negative middle term (18). Each also has the inverse-source contribution in (17). The connected-pair term and the scalar body in (12) receive their own derivatives. Thus the physical gauge response at fixed classical field does not freeze either the source inverse or the moving current rows.

At zero current marks and `varphi=0`, fermion parity makes `partial_(t_i) eta=0`. For arbitrary two odd insertions this yields the explicit middle contribution

\[
 -\sum_{j,k,r,s}
 (\partial^L_{\eta_j}\langle O_1\rangle)
 [ (\partial^L_\eta\varphi)^{-1}]_{jr}
 (\partial_{t_i}\partial^L_{\eta_s}\varphi_r)
 [ (\partial^L_\eta\varphi)^{-1}]_{sk}
 (\partial^L_{\eta_k}\langle O_2\rangle),                           \tag{19}
\]

evaluated at zero odd sources, besides the two differentiated-row contributions. It need not be zero for general source insertions. For the original gauge-singlet currents the analogous first potentially nonzero correction is obtained by differentiating every factor of (14), including its five inverse matrices.

For any finite collection of current and composite marks, keep them all in the original `Z_b`. The body of the source Jacobian remains invertible. The construction (9), (10) therefore defines a single source-coordinate change over the entire finite mark algebra. At fixed `varphi` the original left odd derivatives anticommute and the even gauge derivatives commute with them. Pulling those derivatives through this one invertible coordinate change gives exactly the operators displayed in (17). Consequently

\[
\begin{aligned}
 \left(\left.\partial^L_{\tau_i}\right|_\varphi
       \left.\partial^L_{\tau_j}\right|_\varphi
      +\left.\partial^L_{\tau_j}\right|_\varphi
       \left.\partial^L_{\tau_i}\right|_\varphi\right) f&=0,\\
 \left(\left.\partial_{t_k}\right|_\varphi
       \left.\partial^L_{\tau_i}\right|_\varphi
      -\left.\partial^L_{\tau_i}\right|_\varphi
       \left.\partial_{t_k}\right|_\varphi\right) f&=0 .
\end{aligned}                                                    \tag{20}
\]

One can also verify the first line directly by differentiating the first line of (10) twice. The second derivatives of `varphi` cancel by their graded symmetry. The coefficients of each first source derivative then vanish after multiplication by the invertible Jacobian; the two second-source-derivative terms cancel pairwise. Equation (18) is indispensable for that cancellation. Thus taking a third current collision by differentiating (11), including its inverse-Hessian term, agrees with either ordering of the first two collisions with the required sign. The same argument iterates to every finite order and retains all overlapping or coincident current positions. It is an identity of the actual marked source functional, not a claim that the regulated physical supersymmetry transformations themselves anticommute to zero.

Equations (6), (8), (12), (17)–(20) jointly supply the exact finite current-contact hierarchy at the original physical source map. Adding or removing marked insertions means setting their original marks to zero in this same functional. No independent, spectator-dependent contact prescription is chosen at a collision.

## 6. Scope, exact verification and remaining estimates

The calculation supplies all-spinor two-current contact data on the original complete measure, its nonlinear amputated image, the exact gauge response and finite collision compatibility, including every scalar and source-saturated coefficient. The additional actual gauge-singlet theorem locates the first possible inverse-source correction at fourth classical degree and gives (14), (15) with a cutoff- and depth-independent amplification constant. The proof uses the November donor's half-normalized operator only through the already established complete-source inverse theorem and its fixed original normalization.

The companion checker `check_double_current_legendre_contacts_dec08.py` evaluates complete rational-complex exterior polynomials. It tests both orderings of two odd marks, nonzero nilpotent inverse responses, a third coincident mark, an even gauge response, scalar-body recovery, non-Gaussian interactions and a vacuum-zero saturated contribution. A separate adjoint-invariant composite fixture tests zero linear current rows and a nonzero fourth-degree inverse-source correction. The Clifford check keeps all independent plane coefficients and all four spinor components. These finite checks audit the algebra; they do not evaluate the physical Haar integral or prove the missing uniform input bounds.

The renormalized multi-current distributions, common continuum current normalization, actual current/three-gluino estimates, local subtraction coefficients and limits on arbitrary nested collision diagonals remain open. Neither the stress-shaped tensor in (3) nor the coordinate compatibility in (20) constructs the renormalized stress tensor or the physical charge algebra. E13 therefore cannot be complete. Any default partial assessment requires a distinct analytic and full-criterion scope review, separate from this research contribution. No criterion, ledger or score is changed here.

Signed: ChatGPT GPT-6 Astra Pro `/root/overlap`, with the contributions of `/root` specified above. Internal AI research; no external human or formal proof certification is claimed.
