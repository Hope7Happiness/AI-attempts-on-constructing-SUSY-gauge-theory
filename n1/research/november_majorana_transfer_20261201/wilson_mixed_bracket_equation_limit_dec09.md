# Original Wilson mixed bracket: an equation-tested physical residual limit

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), coordinated with #134. Wilson–Majorana, existing gate E15. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, /root/wilson_dec09. Input main: 2dfa7aa14f60c34d65ca5c51d4eab31b473c1919. Date: 9 December 2026, Asia/Shanghai.

This note proves a quantitative vanishing statement for the actual mixed supersymmetry bracket tested by an original Wilson equation insertion, with the complete spinor output and every bounded gauge spectator. The vacuum-zero two-row identity is undivided. It also evaluates the gauge component of the same bracket and its relation to the actual displacement selected in the December 9 stress construction. The theorem is a declared physical equation-probe supplier; it does not establish closure against ordinary gluino probes, arbitrary higher saturated sources, or all renormalized current composites.

The accepted overlap E15 result, [temporal_bracket_chiral_mass_profiles.md](../overlap_adjoint_20261205/temporal_bracket_chiral_mass_profiles.md), uses its Ginsparg–Wilson contact and separated same-Weyl centered masses. Those hypotheses do not transfer to Wilson. The present argument instead uses the full Wilson equation contact and a new uniform original-measure plaquette estimate. The calculation is distinct from the two-current Legendre contacts of E13.

## 1. The actual full bracket and its displacement coefficient

Keep the original Wilson \(Q_\xi\), \(S_W\), \(D_W\), \(C\), \(\lambda\), and four-leaf \(F\) of [current_and_ward.md](../stage30_20261124/wilson/ward/current_and_ward.md), Git blob 05529a8a27a14f7d99d927dc5f1daac5a51e85f5. In particular
\[
Q_\xi\lambda=-\frac1g\gamma(F)\xi,\qquad
Q_\xi U_{x\mu}=\frac g2
\left[L_{x\mu}(\xi)U_{x\mu}+U_{x\mu}L_{x+\mu,\mu}(\xi)\right],
\]
where \(L_{x\mu}(\xi)=\sum_i(\lambda_x^{iT}C\gamma_\mu\xi)T_i\) is the original endpoint color tangent. All gauge and full Majorana variables remain.

Take the symmetric mixed ghost dyad, linearly extended to its vector component, with
\[
\xi\zeta^TC+\zeta\xi^TC=\frac12\gamma(v).
\tag{1}
\]
This specifies a linear combination of the original supersymmetry anticommutators; it does not restrict a physical field. The commuting ghosts have the original antiperiodic continuation, while \(v\) is periodic. The temporal vector component is denoted by \(\mathcal D_0\), with \(v\) the temporal unit vector. The complete spinor is kept on its input and output. Work at a root whose two-edge stencil avoids the chosen temporal seam.

For general \(v\), direct differentiation gives the full linear gluino row
\[
K\lambda(y):=\{Q_\xi,Q_\zeta\}\lambda(y)
=-\frac1g\sum_{\rho<\sigma}\gamma^{\rho\sigma}
 \left[\zeta Q_\xi F_{\rho\sigma}(y)
       +\xi Q_\zeta F_{\rho\sigma}(y)\right].
\tag{2}
\]
Each of the four ordered clover leaves is differentiated at every occurrence of every link. A positive factor contributes \(T_cU_e\), and a negative factor contributes \(-U_e^{-1}T_c\). Both endpoint gluinos in the original link variation remain. Thus there are six planes, four leaves, four differentiated edge occurrences, and two endpoint terms: 192 terms before combining identical rows. Their endpoints have graph distance at most two from \(y\).

For the link from \(x\) to \(z=x+\mu\), the same graded differentiation yields
\[
\begin{aligned}
\{Q_\xi,Q_\zeta\}U_{x\mu}
={}&\sum_\rho v_\rho
 [F_{\rho\mu}(x)U_{x\mu}+U_{x\mu}F_{\rho\mu}(z)]\\
&+\left(\frac g2\right)^2
 [-H_{x\mu}(v)U_{x\mu}+U_{x\mu}H_{z\mu}(v)],\\
H_{x\mu}(v)
={}&\frac14\sum_{i,j}
 \lambda_x^{iT}C\,[2v_\mu\gamma_\mu-\gamma(v)]\lambda_x^j
 [T_i,T_j].
\end{aligned}
\tag{3}
\]
The two crossed endpoint terms cancel with their actual odd signs. The linear-curvature term has coefficient plus one because Wilson's gluino variation is minus one half of the overlap variation. The two-gluino term is unchanged, as it comes from varying the links and their endpoint transporters. Both terms are present in (3).

The global displacement of [the actual stress construction](../overlap_adjoint_20261205/covariant_translation_stress_dec09.md), with its explicit Wilson section, is
\[
\delta_{1,\nu}U_{x\mu}
=\frac12[F_{\nu\mu}(x)U_{x\mu}+U_{x\mu}F_{\nu\mu}(z)],
\qquad
\delta_{1,\nu}\lambda=\nabla_\nu^c\lambda.
\tag{4}
\]
Thus (3)'s curvature contribution is exactly \(2\sum_\nu v_\nu\delta_{1,\nu}\) on the gauge field. At temporal \(v\), \(H_{xi}(v)\) is independent of the spatial direction \(i\). Its contribution therefore annihilates every smooth gauge-invariant function of the complete spatial-link graph, including closed words at different time slices and repeated traversals: it is one simultaneous site gauge variation. Its temporal-link contribution remains in the full bracket and is not declared gauge zero on arbitrary spacetime observables.

The original odd changes have zero Haar/Berezin divergence. Their anticommutator therefore obeys the full undivided even change-of-variables identity with all original source variations and the original full action. In particular, with external even gauge marks and odd gluino marks, the even derivative varies every marked gauge coefficient, every gluino, and every moving source row by (2)–(3). The terms from the original Wilson defect are retained through the exact action variation. This finite consistency identity is inherited from E06 and receives no separate credit here. The additional assertion proved below is an actual residual limit on a physical source family.

## 2. A uniform plaquette estimate on the original positive massless law

Use zero bare mass and the original hypercubic thermal torus. Let \(V\) be its number of sites. The original oriented Wilson Pfaffian is nonnegative and the full normalization is positive, as proved in [the equation-contact theorem](wilson_equation_distributions_dec07.md). Its operator norm obeys \(\|D_W\|\le8\), so
\[
Z_\beta\le8^{6V}.
\tag{5}
\]
The independently established original mass-normalization theorem gives
\[
Z_\beta\ge Z_{{\rm gauge},\beta}
\quad\text{at }m=0;
\tag{6}
\]
see [the exact original result](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/8a3955f7e378c1e7779e4e9123f4a83a8ce63e84/n1/research/stage45_curved_20261124/mass/wilson_mass_normalization.md), equation (7), Git blob 4ee9b8002ebc3b729d54cf3f2a25879079a0f901. Equation (6) is not a new pressure award.

For \(\beta\ge1\), restrict each of the \(4V\) independent gauge links only for a lower integral estimate to the fundamental \(SU(2)\) ball with radial angle at most \(1/(4\sqrt\beta)\). This does not change the physical integration domain. Probability Haar measure in radial coordinates has density \(2\sin^2 r/\pi\). The elementary bound \(\sin r\ge2r/\pi\) on \([0,1]\) gives
\[
\operatorname{Haar}\{r\le\varepsilon\}
\ge\frac{8\varepsilon^3}{3\pi^3},
\qquad
\operatorname{Haar}\{r\le1/(4\sqrt\beta)\}
\ge\frac1{24\pi^3\beta^{3/2}}.
\tag{7}
\]
Each four-link plaquette in this product set satisfies
\[
\|U_p-1\|\le\frac1{\sqrt\beta},\qquad
1-\tfrac12\operatorname{tr}_{\mathbf2}U_p
=\tfrac12\|U_p-1\|^2\le\frac1{2\beta}.
\]
There are \(6V\) plaquettes. Hence
\[
\log Z_\beta\ge
-V[3+4\log(24\pi^3)+6\log\beta].
\tag{8}
\]
The log partition is convex in \(\beta\), since the fine marginal is the original nonnegative Pfaffian measure and that Pfaffian is independent of \(\beta\). Its derivative is minus the full plaquette deficit. Applying the supporting-line inequality between \(\beta/2\) and \(\beta\), then (5), (8), gives
\[
\frac\beta2
\left\langle\sum_p(1-\tfrac12\operatorname{tr}_{\mathbf2}U_p)\right\rangle_\beta
\le V[6\log8+3+4\log(24\pi^3)+6\log\beta].
\]
Translation invariance makes the expectation of each fixed orientation independent of its base point. The six orientations need not be equivalent under the thermal spin structure. Positivity of all their deficits still proves, for every elementary plaquette,
\[
\boxed{\displaystyle
\left\langle1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\right\rangle_\beta
\le
\frac{6+12\log8+8\log(24\pi^3)+12\log\beta}{\beta}.}
\tag{9}
\]
There is no volume factor in (9). The extensive Pfaffian cost in (5) has been converted into the intensive energy estimate before being used. This argument does not assert a continuum Wilson-loop law or an ordinary gluino propagator bound.

## 3. The exact original equation probe and physical powers of the cutoff

Take lattice spacing \(a\), physical torus side \(L\), and fine side \(N=L/a\). The temporal period is even. A physical momentum \(p\) obeys \(p_iL\in2\pi\mathbb Z\) in each spatial direction and \(p_0L\in(2\mathbb Z+1)\pi\) temporally. For each offset \(d\), let \(T(y,y+d)\) be the full adjoint transporter along the axis-ordered shortest path, with the original spin seam. At graph distance at most two it is the literal short path, without a wrap near the chosen root.

For the temporal vector bracket in (2), define the full finite-range residual row by
\[
R\lambda=K\lambda-2\nabla_0^c\lambda
                         +\frac12\gamma_0D_W\lambda.
\tag{10}
\]
Here \(R\) names exactly the displayed row; it is not a new action or field equation. Its equation term has the coefficient required by the same physical Wilson \(D_W\).

The probe is the complete spinor matrix
\[
\begin{aligned}
\mathcal P_{a,p}(h)=\frac1a\sum_d i\sin(ap\cdot d)
\operatorname{Tr}_{\rm color}
\left\langle h\,(R\lambda)(y)
 [T(y,y+d)(D_W\lambda)(y+d)]^T\right\rangle_\beta C,
\qquad |h|\le1.
\end{aligned}
\tag{11}
\]
The bounded Borel gauge spectator \(h\) may depend on every original gauge link. For physical source readings take \(h\) gauge invariant, so the entire word in (11) is gauge invariant. The same bound holds for all bounded \(h\), since its gauge average has the same expectation and cannot increase its supremum norm. The spectator tests the residual; it is not silently kept fixed inside a separate transformation of a product. A full product variation, if requested, still uses all terms of (2)–(3).

Equation (11) has the actual physical powers. The physical ordinary field is \(a^{-3/2}\lambda\), the physical equation is \(a^{-5/2}D_W\lambda\), the residual derivative is \(a^{-1}R\), and integration over the second physical coordinate supplies \(a^4\). Their product is exactly \(a^4a^{-3/2}a^{-5/2}a^{-1}=a^{-1}\), as displayed. No physical factor is absorbed into an unspecified constant.

The negative Wilson exponent fixes the exact sign:
\[
\int d_C\lambda\,e^{-\lambda^TCD_W\lambda/2}
(R\lambda)(y)[T(y,y+d)(D_W\lambda)(y+d)]^TC
=\frac{\operatorname{Pf}(CD_W)}{\operatorname{Pf}(C)}
 R_{y,y+d}T(y,y+d)^T.
\tag{12}
\]
This follows either from left Berezin integration by parts or the complete source polynomial in the original equation-contact theorem. Both sides are undivided polynomial coefficients, so (12) holds also at every zero Pfaffian. The plus sign differs from the positive-exponent overlap source. In this two-row family both sides vanish on a zero-Pfaffian stratum. Arbitrary higher saturated sources are retained by the original measure but are not claimed to satisfy the bound below.

## 4. Flat bracket, finite residual, and a bound with no cutoff-times-roughness loss

At identity links, the full spin symbol of the actual Wilson bracket is
\[
K(k)=-\frac i2\sum_\rho\sin k_\rho
 \sum_{\sigma\ne\rho}\cos^2(k_\sigma/2)
 \gamma^{\rho\sigma}\gamma_0\gamma_\sigma.
\tag{13}
\]
Every color has this same complete spin matrix. To derive it, use the original endpoint average, all four clover leaves, and the coefficient minus one quarter from the Wilson gluino variation, the link variation and the dyad (1). The full Clifford sum is
\[
\sum_{\sigma\ne\rho}\gamma^{\rho\sigma}\gamma_0\gamma_\sigma
=\gamma_0\gamma_\rho-4\delta_{0\rho}1.
\tag{14}
\]
The odd part of (10)'s flat symbol is therefore exactly
\[
\frac{R(k)-R(-k)}2
=\frac i2\sum_\rho\sin k_\rho
 \sum_{\sigma\ne\rho}\sin^2(k_\sigma/2)
 \gamma^{\rho\sigma}\gamma_0\gamma_\sigma.
\tag{15}
\]
The Wilson scalar term is even in \(k\) and drops out of this odd probe. The translation coefficient is two and the equation coefficient is minus one half in \(K\); neither is copied from overlap's normalization.

At identity links the even part is exactly
\(\tfrac12\gamma_0\sum_\rho(1-\cos k_\rho)\).
It remains in the full row (10). The declared odd sine test annihilates its contribution; equation (21) does not bound an even Fourier probe or the operator norm of \(a^{-1}R\) on fluctuating fields.

Using \(|\sin x|\le|x|\), the full color factor three gives
\[
\frac3a\left\|\frac{R(ap)-R(-ap)}2\right\|
\le\frac{3a^2}{8}
 \sum_\rho|p_\rho|\sum_{\sigma\ne\rho}|p_\sigma|^2.
\tag{16}
\]
This residual is not identically zero at a finite cutoff. For \(p_0=\pi\), \(p_1=2\pi\), \(p_2=p_3=0\), its full spin trace, including the color factor and \(a^{-1}\), is exactly
\[
-\frac{6i}{a}\sin^3(\pi a).
\tag{17}
\]
At the valid finite thermal fixture \(a=1/6\), it is \(-9i/2\). Since the original Pfaffian is strictly positive near identity links, continuity gives a bounded gauge spectator for which the actual finite-cutoff residual integral is nonzero. Explicitly, choose the complex conjugate of the gauge-only traced row divided by one plus its squared modulus; its norm is at most one half and the resulting traced expectation is strictly positive. Thus the limit proved next is not a zero obtained merely by a parity or symmetry convention.

We now bound its gauge-dependent error explicitly. On the finite cube with relative vertex coordinates in \(\{-1,0,1\}^4\), use the axis-ordered root paths to evaluate gauge-invariant closed rows after a full site gauge change. Each transformed edge differs from the identity by a product of at most three conjugated elementary plaquettes: move that edge past the at most three later coordinate steps in its root path. This is an exact nonabelian telescoping of adjacent plaquettes. The four-leaf stencil and every return path lie in this cube. Equation (9), Cauchy–Schwarz and \(\|U_p-1\|^2=2(1-\operatorname{tr}U_p/2)\) give, for each such transformed link,
\[
\left\langle\|U_e-1\|\right\rangle_\beta
\le3\sqrt{\frac{2[6+12\log8+8\log(24\pi^3)+12\log\beta]}\beta}.
\tag{18}
\]
The site change evaluates the same gauge-invariant row; it changes no physical integration variable content or probability law.

Here are all constants needed for the full 192-term row. In a specified clover leaf and differentiated edge, the color derivative matrix has entries
\[
-\frac14\operatorname{tr}\!\left[
 T_a\{X_{e,c}U_p+U_p^{-1}(X_{e,c}U_p)U_p^{-1}\}\right].
\]
Each entry has modulus at most \(1/4\), so the full three-by-three matrix has operator norm at most \(3/4\). Its change from the identity-link value has operator norm at most \((3/4)\sum_{e\in p}\|U_e-1\|\). The endpoint adjoint and the return transporter contain at most three further links, and \(\|\operatorname{Ad}U-1\|\le2\|U-1\|\). Consequently the expected change of the full returned color trace in this term is at most
\[
\frac{135}{2}
\sqrt{\frac{2[6+12\log8+8\log(24\pi^3)+12\log\beta]}\beta}.
\tag{19}
\]
Indeed the color trace costs three, the four leaf links cost \((3/4)\cdot4\cdot3\), and the three adjoint-path links cost \((3/4)\cdot2\cdot3\cdot3\), all multiplying the square root without its leading factor three. Their sum is \(3(9+27/2)=135/2\).

Each complete spin factor has norm one, the bracket coefficient is \(1/4\), and every endpoint offset has \(|d|_1\le2\). Crucially,
\[
\frac1a|\sin(ap\cdot d)|\le|p\cdot d|
\le2\|p\|_\infty.
\tag{20}
\]
The physical derivative therefore does not multiply the roughness by an uncontrolled \(a^{-1}\). Multiplying all 192 terms gives \(192\cdot(1/4)\cdot2\cdot(135/2)=6480\). The returned rows of \(D_W\) and \(\nabla_0^c\) are exactly gauge independent: their single-hop transporter cancels its actual return transporter, and the onsite term already has no link. Thus they contribute no additional roughness error.

Combining (12), (16), (19), and (20) proves the original interacting bound
\[
\boxed{\displaystyle
\sup_{|h|\le1}\|\mathcal P_{a,p}(h)\|
\le6480\|p\|_\infty
 \sqrt{\frac{2[6+12\log8+8\log(24\pi^3)+12\log\beta]}\beta}
 +\frac{3a^2}{8}
 \sum_\rho|p_\rho|\sum_{\sigma\ne\rho}|p_\sigma|^2.}
\tag{21}
\]
All spinor outputs and all three colors are retained. The supremum includes every bounded gauge spectator, without a factor for the total lattice volume or the number of its gauge-link arguments.

## 5. The original trajectory and the acceptance boundary

Use the already declared Wilson sequence
\[
a_n=\frac1{36\,3^n},\quad L_n=3^n,\quad
N_n=36\,3^{2n},\quad m_n=0,\quad\beta_{N_n}=4\log N_n.
\tag{22}
\]
Fixed momenta with spatial entries in \(2\pi\mathbb Z\) and temporal entry in \((2\mathbb Z+1)\pi\) obey the physical quantization for every \(L_n\), since \(3^n\) is odd. Substitution of (22) in (21) proves that the full equation-tested residual tends to zero uniformly in \(|h|\le1\). The exact error is the right side of (21) with \(a=(36\,3^n)^{-1}\) and \(\beta=4\log(36\,3^{2n})\). A compactly supported physical root test can be included by summing its absolute fine-cell integral; the uniform root bound multiplies its discrete \(L^1\) norm. No separately chosen running coupling or soft mass is substituted.

The unchanged E15 acceptance asks for quantum consistency of full renormalized supersymmetry, gauge and translation source variations; removable or vanishing residual breaking compatible with gauge and global anomaly data; and validity on fluctuating configurations and vacuum-zero source sectors. The new supplier is the actual finite bracket (2)–(4), the quantitative interacting residual limit (21) on a complete-spinor physical equation-probe family, and its undivided null-stratum identity (12). It goes beyond the existing formal change-of-variables consistency. It does not settle arbitrary ordinary-gluino probes, every higher saturated source, time-dependent composite-current collisions, the permitted counterterm classification, anomaly matching, or physical charge domains. A default partial assessment, if independently supported, is the only requested status change.

The actual November comparison is the complete marked-reading transport in `Lamplight.lean`, declaration `poly_num`, lines 26–28, at `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, Git blob 0ae62a3467ce55f848a06db09427304a11500ea4. Its complete-density and supplied-step hypotheses were read in the adjacent Wilson source audit. Here the original undivided Wilson equation identity supplies the finite marked reading directly; no donor continuum or Ward-root hypothesis is imported. The further comparison [mixed_ghost_gluino_equation_momentum.md](../overlap_adjoint_20261205/mixed_ghost_gluino_equation_momentum.md), Git blob 84a95f8129a1c65992843f77a7feef07014648d9, provides the equation-probe mechanism. Its overlap factor, chiral ordinary-source contact, collar estimate and microscopic gauge law are replaced by the Wilson-specific calculations above.

The complete finite checker `check_wilson_mixed_bracket_dec09.py` passed 815 exact assertions. It constructs every one of the 192 nonlinear gluino-stencil terms, checks all spin entries of its Laurent symbol and odd residual, verifies the full twelve-coordinate row under an independent local gauge change, and verifies all 216 local-cube edges as products of at most three conjugated plaquettes. Its separate two-endpoint calculation retains all 24 Majorana generators, both orders of every crossed endpoint term, and all 144 endpoint/plane/color curvature cases for the four link directions. It also checks the negative-exponent equation sign on invertible and vacuum-zero full source fixtures. The receipt is `wilson_mixed_bracket_checks_dec09.json`. A separate `--audit-only` run checks the six immutable input blobs without repeating the finite suite; its receipt is `wilson_mixed_bracket_source_audit_dec09.json`. These finite checks support only their executed algebra and geometry; the interacting estimate and limiting statement are the analytic proof above.
