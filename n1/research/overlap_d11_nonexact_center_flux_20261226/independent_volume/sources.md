# Physical tests and exactly what passes through the two volume prescriptions

At the [research pin](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/research/overlap_adjoint_20261205) retain every source coefficient, with the full signed contact polynomials of [physical_gluino_equation_contacts.md, lines 5–28](../../overlap_adjoint_20261205/physical_gluino_equation_contacts.md). The following uniform estimates concern specified readings of that polynomial. Use the notation of [pressure.md](pressure.md). In particular $m$ is the dimensionless bare mass. No interpretation as a renormalized gluino mass derivative is assumed.

## 1. Odd parity, an undivided pair and its exact price

Take $e=1$, $m=0$, $P=P_{B,0}=[m]p_m$ and $\Pi=1_{\ker D}$. Define $T_{ij}$ as the **ordered field insertion** $\int d\lambda\,\lambda_i\lambda_j e^{\lambda^T CD\lambda/2}$. Then
$$
 T_{ij}=-P(\Pi C^{-1})_{ij}.                                      \tag{1}
$$
For odd sources on the left in $\exp(\eta^T\lambda)$ the quadratic **source coefficient** has the opposite sign. Indeed at positive $m$ the ordered field insertion equals $-p_m(D_m^{-1}C^{-1})_{ij}$. The finite polynomial on the left continues to zero and $mD_m^{-1}\to\Pi$ by normality. Hence (1) holds even on higher strata, where this insertion vanishes. The formula is not a change of the integration polynomial. Six- and higher-slot saturations can be nonzero where $P=0$ and stay in it.

Under $\mathbb P^\#_{B,0}=P\,d\mu_B/Z^\#_{B,0}$ the kernel has dimension two almost surely and has one chirality at each contributing field. The sector distribution of $\operatorname{tr}\Pi_{xx}$ is stationary. Indeed a translation changes $B$ by a coboundary, whose compensating bond signs do not affect $\Pi$. AP cut movement acts by site signs. Since $\sum_x\operatorname{tr}\Pi_{xx}=2$ almost surely,
$$
  \mathbb E^\#\operatorname{tr}\Pi_{xx}=\frac2V,\qquad
  \frac{1}{Z^\#_{B,0}}\int |L T_{x\alpha,y\delta}|\,d\mu_B
      \le \frac{2\|L\|_\infty}{V}.                                  \tag{2}
$$
For the inequality use that $C^{-1}$ is unitary and onsite, the projection identity and Cauchy–Schwarz twice. It holds for every bounded spectator $L$, also if the two component rows are replaced by gauge-dependent unit covectors at those sites. Opposite chiralities give zero since $C$ preserves chirality. This is a saturation result only.

There is a nonzero normalization check. For a site projection $E_x$, the ordered insertion $\lambda^T E_x C\lambda/2$ has integral $P\operatorname{tr}(E_x\Pi)/2$ by (1). The same holds for $\lambda^T E_x C(1-D)\lambda/2$ by $D\Pi=0$. Its integrated reading in $Z^\#$ units is **exactly $1/V$**, including at a seam. Its sum over all sites is one. With $a=1/n$ and physical side $d=aN$, any smooth compact test $f$ supported inside the cell gives
$$
 \frac{1}{V}\sum_x f(ax)=\frac1{d^4}\int f(y)\,dy+O_f(a/d^4).           \tag{3}
$$
In particular this local bare-mass mark is visible at fixed period and its compact reading disappears when the period grows. No assumption on a typical eigenfunction profile is used.

## 2. Physical equation and ordinary rows

For the fine spacetime tests of [four_space_balanced_equations.md, lines 9–35](../../overlap_adjoint_20261205/four_space_balanced_equations.md) let $k$ equation sources precede $l$ ordinary sources, with powers $a^{3/2}$ and $a^{5/2}$ respectively. Subtract the **whole** equation-equation block as prescribed. With the force $D_m\lambda$ and the subtraction both following $m$, one has the mixed factor $\exp(\xi^T M\eta)$ with $M_{x\alpha,y\delta}=\delta_{xy}(C^{-1})_{\alpha\delta}$ independent of $m$. For the original reading at zero these are $D\lambda$ and the zero-mass subtraction. Before any division, $k>l$ vanishes and $k=l$ gives $(-1)^{k(k-1)/2}\det M$ on the two test lists times $p_m$. This is the finite square completion at positive mass followed by polynomial continuation. The sign is for ordered **sources**. Each paired position carries exactly $a^4$.

* When $e=0$ divide the zero-mass reading by the true sector $Z_{B,0}=Z^\#_{B,0}$. With bounded gauge spectators the balanced terms are bounded uniformly on compact physical supports. Without spectators the single contact converges to $\int f(x)C^{-1}g(x)^T\,dx$. For $l=k+2$ and ordinary rows of one chirality the extra pair is just the onsite source contact times $p_0$ at any field. On an invertible field the diagonal chiral compression of $D^{-1}$ equals the identity by the half-overlap relation. Otherwise at least four zeros must be saturated. Thus the extra pair contributes $O_\Phi(a)$ on a fixed smooth compact joint test $\Phi$, since its two weights give $a^5$ at one independent site.
* When $e=1$ the original massless balanced amplitude is **zero**. The coefficient of $m$ of the preceding mass-dependent balanced reading divided by $Z^\#_{B,0}$ gives the same contact formula under $\mathbb P^\#_{B,0}$. Taking this coefficient includes differentiating the force and the subtraction. It is a different reading from the undifferentiated polynomial at zero.
* When $e=1$ and $l=k+2$ keep the **undifferentiated massless** reading and divide only after Haar integration by $Z^\#_{B,0}$. The mixed exponential leaves (1) with the source sign on the remaining two slots. For any chiralities, the absolute value of each pairing against fixed smooth compact $\Phi$ and bounded gauge spectators is at most
$$
 C_\Phi \Big(\prod_i\|L_i\|_\infty\Big)
       a^5 a^{-8}\,\frac{2}{V}
 =2C_\Phi\Big(\prod_i\|L_i\|_\infty\Big)\frac a{d^4}.                \tag{4}
$$
  Indeed the two free positions cost at most $C_\Phi a^{-8}$, every mixed pair is a bounded Riemann sum after its delta, and each additional independent integrated gauge position already carries $a^4$. The finite number of assignments depends only on the row counts. If instead one explicitly chooses the coefficient of a parameter $\mu$ with $m=a\mu$, the new denominator is $a Z^\#_{B,0}$ and (4) then gives $O(d^{-4})$. This last rescaling is only a units check. No interchange of mass derivatives and limits is required.

Repeated rows, collision prescriptions and arbitrary higher unpaired terms retain their exact exterior definitions [measure_and_chiral.md, lines 233–269](../../overlap_adjoint_20261205/measure_and_chiral.md). The all-degree envelope in pressure section 7 covers them with its stated losses. For nested physical rows the exact mixed block is $(b_i/b_j)^{1/2}Q_{b_i}Q_{b_j}^TC^{-1}$, with the same blocking noise as [balanced_gluino_gauge_equation_limit.md, lines 5–25](../../overlap_adjoint_20261205/balanced_gluino_gauge_equation_limit.md). An unpaired odd-sector saturation with two such ordinary rows of widths $b_1,b_2$ is bounded on unit test rows by $(b_1b_2)^{-1/2}$ in the same $Z^\#$ units, by (1), coisometry and $\|\Pi\|\le1$. The ordinary noise term multiplies $p_0=0$ in this case. This does not treat arbitrary propagating words.

## 3. Common subsequences and the sheet convention

At fixed period use a fundamental cell with a specified cut on each axis and the sheet representative of anchors section 1. Keep continuous bounded cylinders of finitely many normalized fundamental polygon traces on the fixed grids, including prescribed products at one point as separate cylinders, and countably many anchored fundamental transports. Include the time and space spin transitions on charged spinor slots. On a contractible local chart where one wants translation-covariant loop tests, take polygon traces dressed by $(-1)^{\langle B,S_\gamma\rangle}$ for a chosen translated filling $S_\gamma$ of the polygon on the lift. This fixes a center convention, not a sum over fillings. Two fillings in the chart agree by closure. Wrapping and open paths retain the specified pullback and are not declared invariant. Undressed anchored links remain variables too.

Use the positive gauge probabilities $\mathbb P^\#_{B,0}$ for gauge readings and the indicated coefficient choices for balanced readings. The translated bounded fields lie in countably many weak-star unit balls of $L^\infty$ for a uniformly dense countable dictionary. This is a compact metrizable product on each torus or on exhausting compact sets. Include the compact factors for anchored SU(2) variables. Probability compactness and a diagonal extraction give common subsequences for all 64 classes. This extends to general continuous cylinders by uniform approximation and to joint $L^1$ tests by density of finite tensor products. Shared position products are taken before passing to this topology. Balanced contacts reduce to integration on their pairing diagonals with the same independent gauge variables. Replacing cell samples by averages costs $O_\Phi(a)$ on fixed supports regardless of the gauge configurations. Consequently all the indicated balanced distributions and bounds (3)–(4) hold together. In the growing boxes put the cuts outside any fixed support eventually. The dressed contractible loops then agree there with undressed ones, and their stationary joint moments give translation invariance of the limiting local laws by continuity of translations on $L^1$. Open anchored transport identities pass by continuity, separately from weak-star evaluations.

An extra compact dual surface with an explicit spanning chain changes any of these sectors by its exact cochain. It preserves $Z^\#$ and every adjoint source and multiplies undressed fundamental transports by their bond-intersection sign. The argument of [four_space_center_surfaces.md, lines 9–21](../../overlap_adjoint_20261205/four_space_center_surfaces.md) applies word for word to this **difference** of backgrounds. For translated loop tests the collisions of a two-face and an edge are a null set in the independent four-dimensional gauge variable even after the mixed pairing restrictions. The signs converge there in local $L^1$ and are eventually fixed for disjoint anchored loops. This convention preserves the distinction between fundamental and adjoint data.

For the odd sectors one can include the mass mark **jointly** with these gauge readings. Adjoin a point sampled conditionally at $ax$ with probabilities $\operatorname{tr}(E_x\Pi)/2$ under $\mathbb P^\#_{B,0}$. This is a probability by section 1 and its marginal is uniform on the fine torus. The output integrates one mass mark against a test of this point and every bounded gauge cylinder. At fixed period include the physical torus of points as one more compact factor in the preceding extraction. The marginal converges to normalized Lebesgue measure, without a claim of independence. A joint compact continuous test in the mark and the separately integrated gauge positions is covered by uniform approximation by sums of tensor products and the preceding $L^1$ argument. A compactly supported mass profile $f$ and bounded spectator $L$ have absolute integrated reading at most
$$
 \frac{\|L\|_\infty}V \sum_x |f(ax)|\le C_f\|L\|_\infty d^{-4}.
$$
Thus every such compact marked moment vanishes as the physical side grows, on the iterated prescription as well as on a joint sequence. Evaluation of a weak-star field at the sampled point is not used.

## 4. Trajectory ledger for the claims above

* For the **prescribed** logarithmic family of [overlap_spin_limits_dec25.md, lines 16–28](../../overlap_adjoint_20261205/overlap_spin_limits_dec25.md), use $a=1/(32\cdot3^j)$, $d=3^i$, $N=d/a$ and $\beta=3\log(1/a)/\pi^2+\xi e^{-(32\cdot3^{2j})^8}$ with the allowed displacement. The pressure theorem is uniform in these periods, down to zero mass, and applies separately at the stated positive masses. For the **D11 joint sequence** of lines 454–459 take $i=j$, $\xi=0$, $m=0$. The compact massless test results apply directly on that sequence.
* For the **fitted** family use precisely [overlap_ap_target_dec25.md, lines 31–68](../../overlap_adjoint_20261205/overlap_ap_target_dec25.md). With depth $p$ in place of the source's $N$, $a=(n_0 L^p)^{-1}$, $n_0=32\cdot3^{j_0}$, $L=3^{k_0}$, $d=3^i$, $N=d/a$, $\beta=\beta_p-2\kappa$, $m=0$. The matched pressure side is $n=n_0 L^p$. The bands $3x_p/4\le c_p\le3x_p/2$, $|\beta_p-c_p|\le x_p/(1+\log x_p)^{30}$ and $x_p=x+p\ell_{\rm run}$ give $\beta/\log n$ in a fixed compact positive interval after delay [overlap_occupied_trajectory_dec24.md, lines 115–145, 185–216, 316–336](../../overlap_adjoint_20261205/overlap_occupied_trajectory_dec24.md). Use the same actual fitted number at the specified depth and period for both integrals, including any finite-volume dependence. The $n$-side auxiliary estimates only require this ratio and keep that number. They do not refit the external sector or substitute the prescribed logarithm.
* In each ordered construction first extract at the fixed period, simultaneously over the countably many fixed sides by diagonal refinement if desired. Next extract as the sides grow for fixed compact tests. A prescribed earlier subsequence can be refined. For a joint diagonal approximating such a selected iterated limit, choose at side $3^i$ the depth past the first $i$ test thresholds for error $1/i$ simultaneously in the finite set of classes. This existence delay is not an effective cutoff rate. No equality of limits across trajectories or with a specific preassigned diagonal is inferred.

The remaining D11 issue includes finite relative pressure beyond the diverging error, comparison of nonlocal or genuinely propagating physical words, and preservation of the renormalization, interaction, covariance and reflection estimates in the same limiting theory. Neither the sheet move nor the low-count event supplies these.

## 5. First unresolved estimates in two directions

A concrete scalar target for the single period $b_{12}=1$ at fixed physical $d$ is tightness away from zero and infinity of the genuine ratio. For example one would like
$$
 \sup_{a<a_0(d)}\left|\log ( Z_{B,0}(a,d)/ Z_{0,0}(a,d) )\right|\le C(d)
$$
along the same bare prescription. This would give positive finite subsequential ratios at that $d$. It is stronger than the pressure bounds here and does not by itself determine the large-$d$ behavior. In particular the bound in pressure (1) contains $V=d^4/a^4$. A suggestion to pass to a physical pressure merely by changing the divisor loses $a^{-4}$. For odd periods even a conjecture of this form must name the external coefficient and its mass units.

A local target already missing for the even magnetic class is a cutoff- and volume-uniform distributional bound, after the prescribed contact treatment, for a gauge-invariant opposite-Weyl ordinary pair. For example, on a compact chart take unit rows of the two chiralities, contracting their colors by a specified adjoint transporter and spin by a fixed tensor. Denote the resulting ordered undivided insertion by $T^{+-}(x,y)$. For compact smooth $\Phi$ with support off the diagonal, seek a fixed order $r$ and constant depending on the chart and path prescription such that
$$
 \left|\frac{a^5}{Z_{B,0}}\sum_{x,y}\Phi(ax,ay)
      \int T^{+-}(x,y)\,d\mu_B\right|
 \le C\max_{|\alpha|\le r}\|\partial^\alpha\Phi\|_\infty .
$$
Here the same tensor prescription is used at each cutoff. There is no same-chirality algebraic reduction. A bound on the *number* of low slots has no direct control of their reciprocal size or of the signed integral. These are proposed estimates to investigate, without assuming either holds or folding them into the acceptance criterion.
