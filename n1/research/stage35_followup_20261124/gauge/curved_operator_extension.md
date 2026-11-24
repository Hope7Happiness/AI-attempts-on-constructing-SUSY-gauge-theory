# Assembly of the complete curved Wilson–Majorana small-field operator

**24 November 2026. Uniform small-field operator theorem for the complete
Wilson–Majorana route with the normalized averaged auxiliary gauge block.**

The full three-clause C11 scope is independently reviewed in
[curved_operator_independent_review.md](../compact/curved_operator_independent_review.md).
The actual source identities, normalization, composed-reference hypotheses
and final joint Haar step are independently checked in
[curved_operator_source_review.md](../sources/curved_operator_source_review.md).
The elementary full-coefficient product theorem has its own
[independent review](../compact/product_measure_cluster_independent_review.md).
The statement is on the declared intrinsic curved input class; propagation
of an interacting trajectory through that class remains a separate gate.

This extends the earlier fixed-flat-chart operator. The coarse field can
have nonzero small plaquette curvature and arbitrary compact holonomies.
The actual gauge block is the normalized 81-path kernel. All induced
interactions and original source coefficients are retained.

## 1. The exact current density and the input class

At step \(j\), use the complete compact gauge reference \(S_j\) in
curved_gauge_hessian.md and the complete covariant Majorana reference
\(D_j^{\rm cov}\) in curved_fermion_reference.md. Write the full current
Haar density as
\[
 \exp\left[-S_j(U)/g^2
       -\frac12\lambda^TC D_j^{\rm cov}(U)\lambda
       +V_j(U,\lambda)\right].                                \tag{1}
\]
Every scalar term, every even fermion degree, current mass coefficient and
declared marked interaction belongs to \(V_j\). The separate universal
linear Majorana source is retained exactly in the Gaussian identity below.
At \(j=0\), the two reference actions are exactly the physical Wilson
gauge and massless Wilson Majorana actions. Thus \(V_0=0\) is the actual
bare-zero Wilson input, not a newly chosen quadratic model.

At later steps (1) is an exact factorization of the density. The assertion
that a later physical output obeys the small norm required here is a
separate induction obligation. No generated term is set to zero to force
membership.

Use the exact forest/orbit change and the global staircase relative chart.
Let \(r_*\) be the radius in curved_stationary_mean.md after its constants
have been enlarged for the proved connected inverse norm. Define the input
norm by finite connected support representations on the common fine lattice,
with weight \(e^{1024a|Y|}\), full canonical exterior coefficient radius
\(h\), and fine relative-coordinate radius \(2r_*\).
The coarse analytic domain is the common domain of the connected mean,
inverse and square-root lemmas; take its complete coefficient norm too.
Supremize over all retained compact forest variables and arbitrary fixed
root gauge frames before the actual forest Haar integral. Denote the
resulting rooted norm by \(\epsilon\).
This strong norm dominates the corresponding full C10 exterior coefficient
norm. It is not asserted to be invariant in a canonical basis under a
unitary gauge rotation; the compact supremum supplies that control.

Choose \(a>0\) so that \(1024a\) lies below the common proved support
exponent and below \(\sigma_f/8\), where
\(\sigma_f=(2^{21}\pi^2)^{-1}\). All source marks have declared positive
radii. This defines a concrete nonempty input class uniformly in volume
and step label.

## 2. Exact stationary shift and full Gaussian whitening

Use the unique actual mean \(u_*(\bar U)\) constructed from the full
dimensionless action \(\mathcal S_j\), including the normalized kernel
denominator. Let
\[
 H_* =\mathcal S_j''(u_*;\bar U),\qquad
 T_* = H_*^{-1/2},
 \qquad u=u_*+gT_*\phi.                                      \tag{2}
\]
The square root is the positive one on real coarse fields and its analytic
continuation on the common complex domain. The actual composed Hessian
atoms and their common positive complex domain are established in
[composed_reference_atoms.md](composed_reference_atoms.md), using section 10
of the inverse theorem with its new connected supports after substitution.
Its finite connected support representation, not just off-diagonal decay,
is used here. Let
\(B_{\rm sqrt}\ge1\) be its proved complete weighted coefficient row and
column bound at exponent \(512a\). The connected stationary mean satisfies
\(\|u_*\|\le r_*/2\) in the same stronger norm after the declared threshold
reduction.

All 244 links per cell and all three coordinates of each link occur in (2).
It is an invertible change of the complete fine fluctuation coordinates.
Define the actual partial-integration set by
\[
 |\phi_e|_{\mathbb R^3}\le R,\qquad R=g^{-1/8},
                                                               \tag{3}
\]
for every nonforest edge. The larger complex component polydisc of radius
\(2R\) has fine increment coefficient radius
\[
 s_g=2B_{\rm sqrt}g^{7/8}.                                   \tag{4}
\]
Require \(s_g\le r_*/4\). The combined mean and increment then stay inside
the input radius with ratio at most \(3/8\).

The analytic Hessian is symmetric under transpose. Therefore its principal
analytic square root satisfies \(T_*^T=T_*\) and
\(T_*^TH_*T_*=\mathbf1\), also on the complex domain; this uses transpose,
not a Hermitian adjoint of complex arguments.
The exact quadratic action is \(\phi^T\phi/2\). The covariance is the
identity even on the analytic coarse extension; there is no unproved
extension of a theorem for normal covariances to a nonnormal complex
covariance. The exact coordinate Jacobian is
\(g^{3N_f}\det T_*\), where \(N_f=244V_c\) is the number of complete
nonforest links and \(V_c\) is the number of coarse sites.
The determinant and the full Haar Jacobian remain in the output.

Root gauge rotations act orthogonally on the complete link-color space.
Functional calculus gives the same equivariance for \(T_*\), so (2) and
the Euclidean product balls (3) are covariant. This is one declared GOOD
set for each coarse field. It does not compare cutoffs chosen around
different flat centers. The compact complement is retained by the exact
blocking identity.

Its relation to ordinary local link balls is also explicit. Let
\(B_{\rm half}\) be the complete scalar row bound of
\(H_*^{1/2}=H_*T_*\), obtained by multiplying the actual connected
coefficient bounds in composed_reference_atoms.md; for example
\(B_{\rm half}=144H_{\rm g,composed}B_{\rm sqrt}\) is sufficient.
Writing \(v=u-u_*\), the following real component-ball inclusions hold:
\[
 \left\{\sup_{e,a}|v_e^a|
       \le\frac{gR}{\sqrt3 B_{\rm half}}\right\}
 \subseteq {\rm GOOD}
 \subseteq
 \left\{\sup_{e,a}|v_e^a|\le B_{\rm sqrt}gR\right\}.
                                                               \tag{3a}
\]
The first follows from \(\phi=g^{-1}H_*^{1/2}v\), whose three components
then have Euclidean norm at most \(R\); the second uses
\(v=gT_*\phi\) and \(|\phi_e^a|\le R\).
Both matrices have proved connected support and exponential distance
control on the same fine graph. Thus these are uniform local coordinate
bounds for the exact GOOD image, even though the full whitening matrix
is not finite range.

## 3. Full Majorana completion at the actual mean

Write \(U_*=E(\bar U)e^{iu_*}\). Its intrinsic curvature satisfies the
proved fermion threshold. The actual forest coisometry \(Q_3\) is constant
in these forest coordinates for every fluctuation. Put
\[
 L_*=D_j^{\rm cov}(U_*)+Q_3^\dagger Q_3,
 \qquad G_*=L_*^{-1},\qquad
 D_{{\rm out},*}=3\mathbf1-3Q_3G_*Q_3^\dagger.
                                                               \tag{5}
\]
Every matrix is complete. For the universal odd source placed to the left,
the exact Majorana factor outside the remaining interaction is
\[
 \begin{aligned}
 &3^{-6V_c}\frac{\operatorname{Pf}(CL_*)}{\operatorname{Pf}C}\,
 \exp\left[-\frac12\chi^TCD_{{\rm out},*}\chi
     +\sqrt3\,\eta_*^TG_*Q_3^\dagger\chi
     -\frac12\eta_*^TG_*C^{-1}\eta_*\right],\\
 &\lambda=\xi+\sqrt3G_*Q_3^\dagger\chi-G_*C^{-1}\eta_* .
 \end{aligned}                                                  \tag{6}
\]
The normalized covariance of \(\xi\) is \(G_*C^{-1}\). Its full Pfaffian,
the vacuum term and all contact terms are retained. In general
\(D_{{\rm out},*}\) is not \(D_{j+1}^{\rm cov}(\bar U)\); that exact
difference is part of any later input comparison.
Formula (6) is the exact completion conditional on the forest orbit
variables. Its source-dependent exponential is not automatically a factor
outside their Haar integral. Section 5 places that complete source
polynomial inside the joint product integral when it depends on them.

Every variation
\[
 -\tfrac12\lambda^TC
  [D_j^{\rm cov}(U_*\text{ with the full increment (2)})
                  -D_j^{\rm cov}(U_*)]\lambda                 \tag{7}
\]
belongs to the complete interaction, along with \(V_j\). No
background-dependent quadratic coefficient is assumed small without this
subtraction and its full analytic estimate.

For an original gauge-dependent source row, \(\eta_*\) in (6) is its exact
value at the mean. Its full fluctuation difference stays inside the marked
interaction, including its gauge derivatives. A substituted source factor
which still depends on \(\phi\) is never moved outside the gauge integral.
The universal source is recovered by taking its row independent of \(U\).

## 4. Complete coefficient constants and support budgets

Let \(\Lambda\ge1\) bound the complete scalar-entry connected coefficient
row and column norms, at exponent \(128a\), of the actual composed kernels
\(G_*C^{-1}\), \(G_*\), and their required endpoint/source forms. This is
the finite-support inverse lemma composed with the connected mean; it is
not supplied by pointwise exponential decay alone. Set
\[
 \begin{aligned}
 Q&=9e^{1152a},\
 h&=1+2\sqrt\Lambda+\Lambda(2\sqrt3 Q+1),\\
 C_{\rm sub}&=2^{20}(1+a^{-1})^2e^{16a}
      \left(\frac{1+e^{-a}}{1-e^{-a}}\right)^8,\\
 B_f&=\frac{18\Lambda}{(8a)^2h^2}.
 \end{aligned}                                                  \tag{8}
\]
Here the output radius of \(\chi\) is two. The number \(h_{\eta,*}\) is
the actual complete induced coefficient row norm of the central source
\(\eta_*=F(U_*)\eta\), at its declared mark radii, including all retained
compact forest variables and arbitrary fixed root frames before the actual
forest Haar contraction. A universal
forest-frame source of radius one has \(h_{\eta,*}=1\). A larger constant
source row changes this term even if its fluctuation derivative is zero.
Thus the complete shift \(G_*C^{-1}\eta_*\) is bounded by
\(\Lambda h_{\eta,*}\). The explicit positive mark-radius choice in
section 5 verifies \(h_{\eta,*}\le1\), after which the fixed upper bound
in (8) is sufficient. Its value therefore does not depend circularly on
the later interaction smallness constants.
For the joint Haar step below the same central map norm also includes its
column and rooted support norms. Root frames are fixed norm parameters;
only the actual independent nonroot forest variables are Haar-integrated.
The factor \(Q\) bounds the full 81-site average with paths of
length at most eight and all endpoint support weights. The input fermion
radius is much larger than the output radius; its recurrence is not claimed.

The coefficient Gram lemma in analytic_majorana_gram.md bounds every
interpolated residual Wick coefficient by \((2\Lambda)^{n/2}\), with no
factor depending on the number of vertices. The chosen \(h\) also covers
the exact external shift. The base tree lemma is applied at parameter
\(8a\), which needs input support weight \(e^{64a|Y|}\). The actual
input has weight \(e^{1024a|Y|}\). The mean and square-root substitutions,
source attachment and residual-background rooting use this explicitly
reserved difference; they do not use an unstated same-radius assertion.

For clarity, a sufficient connected substitution factor is \(C_{\rm sub}\)
in (8). Each substituted coordinate piece contains its original endpoint.
Consequently support unions stay connected. If a final root lies on an
attached piece, charge its endpoint and spend an exponent \(a\) on the
root-to-endpoint distance. The four-dimensional position sum is
\(((1+e^{-a})/(1-e^{-a}))^4\). For bosonic legs the analytic ratio at most
\(3/8\) pays their count using \(n2^{-(n-1)}\le1\). For fermionic legs,
\(n\le12|Y|\) and \(12|Y|e^{-a|Y|}\le12/a\). Applying this conversion
once for the gauge substitution and once for the external source shift,
including all twelve local coordinate types, is bounded by (8).
The unused support exponents also pay the fixed root connectors of the
staircase. This states the counting and radius losses behind the factor.

With \(S_k(q)=(q\,d/dq)^k((1+q)/(1-q))^4\), define
\[
 C_D=10^6 C_{\rm sub}e^{2048a}
                   \sum_{k=0}^3S_k(e^{-\sigma_f/4}).            \tag{9}
\]
Reduce the common coarse analytic radius, if necessary, below
\(\sigma_f/384\). Together with \(r_*\le\rho_f/32\), this leaves at
least \(\sigma_f/2\) of the original Dirac path decay after all background
substitutions. In detail, the augmented original path has length at most
\(17\ell+16\); with (4) and the mean-radius selections, the total exponent
cost per path step is bounded by
\[
 17(128a)+3\rho_{\rm out}+\frac32r_*+3s_g
 \le\left(\frac{17}{64}+\frac1{128}
                     +\frac1{256}+\frac1{512}\right)\sigma_f
 =\frac{143}{512}\sigma_f<\frac{\sigma_f}{2}.
\]
The fixed extra sixteen support sites give the factor \(e^{2048a}\)
in (9). Mean and square-root pieces carry their own proved enlarged
supports; the original finite word support is not reused for them.
A path of length \(\ell\) has full adjoint variation
majorant \(e^{3s_g\ell}-1\le3s_g\ell e^{3s_g\ell}\).
The 144 complete spinor-color entry coefficients, the curvature-action
factor \(1/2\), path translate counts \(\ell+1\), and one additional
attachment/root count are bounded by (9). Thus (7) has complete rooted
norm at most
\[
 C_D h^2 s_g.                                                  \tag{10}
\]
The fourth sum in (9) is a conservative reserve for the marked attachment;
no path or spinor entry is omitted.

For a declared family of original gauge-dependent source rows, let
\(L_{\rm source}\) be its actual complete first-derivative marked norm in
this same chart, with all mark radii included. Its added interaction is
bounded by \(C_{\rm sub}L_{\rm source}h s_g\). This explicitly retains the
finite source list's induced norm. Put
\[
 c_D=2B_{\rm sqrt}
        (C_Dh^2+C_{\rm sub}L_{\rm source}h),\qquad
 \epsilon_F=C_{\rm sub}\epsilon+c_Dg^{7/8}.                     \tag{11}
\]

One sufficient constant for the complete Majorana/source integration is
\[
 \begin{aligned}
 C_F={}&C_{\rm sub}^2
   \left[32e^{16a}
       \left(\frac{1+e^{-8a}}{1-e^{-8a}}\right)^4\right]
   \left[\frac{16}{a}e^{4a}
       \left(\frac{1+e^{-2a}}{1-e^{-2a}}\right)^4\right]\\
 &\quad\cdot
   \left[1024(1+a^{-1})e^{4a}
       \left(\frac{1+e^{-a}}{1-e^{-a}}\right)^4\right].
 \end{aligned}                                                  \tag{12}
\]
The factors are respectively the base tree bound at \(8a\), the full mean
source substitution at its remaining exponent, and the additional residual
background rooting from the analytic Gram lemma. They are deliberately
larger than necessary. If \(16B_f\epsilon_F\le1\), the exact remaining
Grassmann logarithm, including its scalar term, has support weight
\(e^{4a|Y|}\) and norm at most
\[
 \frac{C_F\epsilon_F}{1-8B_f\epsilon_F}
                              \le2C_F\epsilon_F.              \tag{13}
\]

## 5. Gauge remainder, Haar factor and the ordinary product integral

The exact integral Taylor formula about the actual stationary mean gives
the complete gauge remainder after (2). At radius (4), its rooted norm
is bounded by
\[
 c_Gg^{5/8},\qquad
 c_G=8C_{\rm sub}B_3B_{\rm sqrt}^3.                            \tag{14}
\]
Here \(B_3\) is originally a derivative row bound anchored at a
differentiated edge. To place a scalar interaction root anywhere on its
original word, attach that root to the chosen derivative endpoint and
spend a reserved support exponent on their distance. Summing endpoint
positions and the twelve local edge-color coordinates costs at most
\(12((1+e^{-a})/(1-e^{-a}))^4\), which is already below
\(C_{\rm sub}\). Thus (14) includes the anchored-to-root conversion;
the row bound alone is not relabeled a scalar rooted bound.
The matrix \(H_*\), including every curvature and normalized-kernel
quadratic correction, has already been integrated into the whitening.
No quadratic correction divided by \(g^2\) remains in (14).

Factor the full Haar Jacobian at the mean outside the fluctuation
interaction. Its logarithmic difference is analytic on the retained
coordinate margin. The usual SU(2) Jacobian obeys the coefficient bound
\(\|\log J\|_s\le s^2\) on the small chart; differentiating at half the
available radius gives the sufficient bound \(16r_*\) on its first
derivative. All eight incident-edge and support counts are retained by
\[
 c_Hg^{7/8},\qquad
 c_H=256C_{\rm sub}r_*B_{\rm sqrt}e^{2a}.                       \tag{15}
\]
Its nonconstant scalar part is therefore included rather than canceled
against a changed normalization.

After the full Majorana integration, the remaining even exterior-valued
interaction \(W=\sum_YW_Y\), with all source marks, satisfies
\[
 \sup_x\sum_{Y\ni x}e^{4a|Y|}\|W_Y\|
 \le c_Gg^{5/8}+c_Hg^{7/8}+2C_F\epsilon_F.                     \tag{16}
\]
The norm is the complete coefficient norm at output fermion radius two
and the declared source radii. It includes a compact supremum over the
independent forest variables, with every such variable in its declared
support.

There are exactly \(80V_c\) independent nonroot forest variables, each with
normalized SU(2) Haar measure. The root frame is fixed. After the exact
simultaneous gauge and Berezin change, \(\mathcal S_j,H_*,T_*,L_*\) and the
\(\chi\)-only Gaussian in (6) are independent of these forest variables.
The central original source rows can depend on them. Put the complete
source polynomial
\[
 W_{\rm source}
   =\sqrt3\eta_*^TG_*Q_3^\dagger\chi
               -\tfrac12\eta_*^TG_*C^{-1}\eta_*
                                                               \tag{16a}
\]
inside the integration, rather than factoring it through Haar averaging.

Here is an explicit positive source-radius choice. At unit original mark
radii let \(N_\eta\) bound the central source map in row, column and rooted
connected coefficient norm, including the forest supremum. At a common
radius multiplier \(\zeta\), put \(r=\zeta N_\eta\). The connected product
rule bounds the complete norm of (16a) by
\[
 \|W_{\rm source}\|_{\rm root,\,4a}
       \le100C_{\rm sub}\Lambda(Q+1)(r+r^2).                  \tag{16b}
\]
Each two- or three-kernel product has at most three choices for its rooted
factor. The finite averaging kernel has rooted scalar-entry count at most
\(108e^{1152a}\), and its endpoint/path attachments are covered by
\(C_{\rm sub}\). More explicitly, \(Q\) has rooted bound at most \(12Q\).
The three possible placements in the source/propagator/average product give
\(2\sqrt3(1+1+12)\Lambda Qr=28\sqrt3\Lambda Qr\); the three placements
in the contact product give \(3\Lambda r^2/2\). These both fit (16b).
Thus the factor one hundred in (16b) retains all coordinate
and root placements; \(\Lambda\) includes the full source contact kernel.
For the universal original site source transformed by the forest,
\(N_\eta=144e^{128a}\) is a sufficient volume-independent bound: its
adjoint rotation has at most three per scalar row, all twelve initial
coordinates are retained, and its orbit variable is at that site.
Other declared rows use their actual induced \(N_\eta\).
For uniform source-class constants, \(N_\eta\) and
\(L_{\rm source}\) are declared uniform bounds across the admissible
volumes and step labels. The universal coordinate-source class just given
has such a bound and contains every original coordinate coefficient.
A further finite source substitution retains its exact induced norm;
an arbitrarily growing source norm is not called uniform by renaming it.

Let \(\epsilon_{\mathrm P}=\min\{a/16,1/16\}\), the threshold used in (17), and choose
\[
 r_{\eta,0}=
  \min\left\{1,
    \frac{\epsilon_{\mathrm P}}
       {800C_{\rm sub}\Lambda(Q+1)}\right\},\qquad
 \zeta=\min\{1,r_{\eta,0}/(N_\eta+1)\}>0.                    \tag{16c}
\]
Then \(h_{\eta,*}\le r\le r_{\eta,0}\) and (16b) is at most
\(\epsilon_{\mathrm P}/4\). The same positive multiplier is used for every
original mark in that list. This changes a norm radius, not the source
polynomial: every source coefficient and every degree remain recoverable.
The fluctuation source bound \(L_{\rm source}\) in (11) is evaluated at
these same declared radii.

Now use the single product measure consisting of all normalized real
Gaussian balls (3) and all \(80V_c\) normalized forest Haar measures.
It is independent between its actual coordinates. Integration is a norm
contraction, and disjoint declared supports depend on disjoint integrated
variables. The complete interaction is \(W+W_{\rm source}\); no mixture
of source-dependent reference factors is treated as if its logarithm were
automatically small.

The exact theorem in
[product_measure_cluster.md](../kernel_normalization/product_measure_cluster.md)
therefore applies once the
sum of the right side of (16) and (16b) is at most
\[
 \epsilon_{\rm P}=\min\{a/16,1/16\}.
                                                               \tag{17}
\]
The complete logarithm of the normalized product integral has a convergent
connected support representation at weight \(e^{a|Y|}\), of norm at most
twice the sum of (16) and (16b). It retains its scalar term and every source
coefficient. No normal-complex-covariance theorem is used.

A common rectangular parameter domain is explicit. In addition to all
previous geometric and reference thresholds, it is sufficient to choose
\[
 \begin{aligned}
 \epsilon_0&\le
  \min\left\{\frac1{32B_fC_{\rm sub}},
             \frac{\epsilon_{\rm P}}{16C_FC_{\rm sub}}\right\},\\
 g_0&\le\min\left\{
 \left(\frac{r_*}{8B_{\rm sqrt}}\right)^{8/7},
 \left(\frac1{32B_fc_D}\right)^{8/7},
 \left(\frac{\epsilon_{\rm P}}{8c_G}\right)^{8/5},
 \left(\frac{\epsilon_{\rm P}}{8c_H}\right)^{8/7},
 \left(\frac{\epsilon_{\rm P}}{16C_Fc_D}\right)^{8/7}
 \right\}.
 \end{aligned}                                                  \tag{18}
\]
These are fixed positive constants. For every \(0<g\le g_0\) and
\(0\le\epsilon\le\epsilon_0\), the two parts of (11) each cost at most
\(1/(32B_f)\), and the four contributions in (16) each cost at most
\(\epsilon_{\rm P}/8\). The central source polynomial costs at most
\(\epsilon_{\rm P}/4\). Their total is at most
\(3\epsilon_{\rm P}/4\), so the joint product theorem applies on the complete
rectangle, rather than along an unmentioned \(\epsilon(g)\) curve.

## 6. Exact normalization and what the output contains

For a three-dimensional identity Gaussian let
\[
 p_R=\operatorname{erf}(R/\sqrt2)
             -\sqrt{2/\pi}\,R e^{-R^2/2}.
                                                               \tag{19}
\]
This is its exact probability of the ball of radius \(R\). After the
single joint Gaussian-ball and nonroot forest Haar contraction, the full GOOD output is
the product of the following exact factors and the connected interaction
exponential supplied by the product-cluster theorem:
\[
 \begin{aligned}
 &\left[\frac{e^{4/g^2}}{Z(4/g^2)}\right]^{4V_c}
   \frac{g^{3N_f}}{(16\pi^2)^{N_f}}
   (2\pi)^{3N_f/2}\det T_*\,p_R^{N_f}
   e^{-\mathcal S_j(u_*;\bar U)/g^2}
   \prod_{e\ \mathrm{nonforest}}J(u_{*,e}),\\
 &3^{-6V_c}\frac{\operatorname{Pf}(CL_*)}{\operatorname{Pf}C}
   \exp\left[-\tfrac12\chi^TCD_{{\rm out},*}\chi\right].
 \end{aligned}                                                  \tag{20}
\]
Here \(\mathcal S_j\) is the complete conditional action from (6) of the
gauge Hessian note. The scalar notation \(J\) in (20) denotes the SU(2)
Haar Jacobian, not a source row. Its definition is fixed by
\(J(u)=[\sin(|u|/2)/(|u|/2)]^2\), analytically continued at zero.
The interaction exponential multiplying (20) is the connected logarithm
of the single joint product integral of \(W+W_{\rm source}\). Thus all
source cross and contact terms from (6), including their dependence on the
actual forest variables, are still present there. Every forest variable
undergoes its exact normalized Haar integration. Residual root gauge frames
remain arbitrary norm parameters; no additional root averaging identity is
assumed. The complete output estimate holds after this actual Haar
contraction, not only before it.

The physical density controlled here is the full density relative to
product Haar. The exact coarse Haar marginal \(\pi_{j+1}\) is not divided
out of a local estimate. The separate global C10 transport identity remains
the exact bridge for its reference-density normalization.

Equation (20) is a full coefficient identity. The classical coarse action,
bosonic determinant, Pfaffian, ball probability, source contacts and scalar
interaction are not removed. The source-space dimension can be any finite
one with its actual induced row norm retained.

The output is not claimed to lie in the same small input ball at the next
step. Its comparison with \(S_{j+1}\), \(D_{j+1}^{\rm cov}\), its running
coupling and relevant mass, and the iteration of analytic/fermion radii
belong to the separate induction. The complement of (3), the critical
mass trajectory, physical denominator bounds and the continuum limit
remain distinct obligations.
