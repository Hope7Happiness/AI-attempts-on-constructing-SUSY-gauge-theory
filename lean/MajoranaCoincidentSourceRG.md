# Undivided Majorana Schur Blocking, Coincident Stress Contacts, and Coupled Source-Radius RG

**Input and scope.** This note accompanies [`MajoranaCoincidentSourceRG.lean`](MajoranaCoincidentSourceRG.lean)
(which imports [`NovemberMassShooting.lean`](NovemberMassShooting.lean)) and
kernel-checks the exact rational (`QRat`) matrix, three-sector (`Block3 p m n`)
source-collision, dual-number jet, multiscale source-radius contraction,
conditional-gauge variance, and two-regime Pfaffian logarithm foundations for
undivided skew-Majorana / Berezin RG blocking with simultaneous commuting
stress/composite-bilinear source $h$ and odd Majorana/supercurrent sources
$\eta = (\eta_x, \eta_y)$:
- skew-symmetric Majorana inverse ($R^T = -R$ from $D^T = -D$ and one-sided
  $D R = I_n$) and block-$2\times 2$ triangular Schur congruence integrating out
  the bottom-right fast sector $D$ ($D R = I_n = R D$) into the top-left slow
  Schur complement $S = A + B R B^T$ via
  $L_{\mathrm{shift}}^T K L_{\mathrm{shift}} = \mathrm{diag}(S, D)$ over
  arbitrary finite dimensions $(m, n)$
  (companion open-PR research notes `PR #268`, pinned at commit `fe2a0293`, not
  yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/finite_interfaces/NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` Sections 1-2, lines 13-88](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/fe2a0293/n1/research/openai_november_reproduction_20261201/finite_interfaces/NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md#L13-L88)
  and [`n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_native_majorana_collision.py` lines 43-82](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/fe2a0293/n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_native_majorana_collision.py#L43-L82));
- three-sector $(p + m + n)$ skew-matrix congruence
  $L_{\mathrm{ext}}^T M_{\mathrm{in}} L_{\mathrm{ext}} = \mathrm{exteriorOut}(S, D, J_{\mathrm{out}}, F_{\mathrm{coll}})$
  on `Block3 p m n`, the $S^{-1}$-free two-slot polarized `QRat` bilinear square
  completion
  $\mathrm{quadIn} + \mathrm{linIn} = x_1^T S x_2 + \tilde{y}_1^T D \tilde{y}_2 + (\theta_1^T x_2 - x_1^T \theta_2) + \eta_{y1}^T R \eta_{y2}$,
  and the $-C_f L_{\mathrm{op}}$ convention bridge
  (merged `main` commit `2bc49aaf`:
  [`n1/research/october_route_20261125/w5_soul_step/conditional_measure/operator/open_covariance_supplier.md` Section 4 Eq. (11), lines 188-206](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/october_route_20261125/w5_soul_step/conditional_measure/operator/open_covariance_supplier.md#L188-L206)
  and [`n1/research/cliff40_20261126/01/composed_kernel_and_gap.md` Section 3 Eqs. (12)-(14), lines 131-170](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/cliff40_20261126/01/composed_kernel_and_gap.md#L131-L170));
- simultaneous first-order stress/clover/composite-bilinear jets
  $(A + h\,\delta A, B + h\,\delta B, D + h\,\delta D)$ with exact resolvent jet
  $\delta R = -R_0\,\delta D\,R_0$, the explicit $2\times 2$ $\delta D$-omission
  failure witness, two-sided two-stage sequential fast Schur Fubini, and undivided
  polynomial continuation across an isolated singular root $h = -7/2$
  (companion open-PR `PR #268`, commit `fe2a0293`, not yet merged into `main`:
  [`NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md` Sections 3-5, lines 89-168](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/fe2a0293/n1/research/openai_november_reproduction_20261201/finite_interfaces/NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md#L89-L168)
  and [`verify_native_majorana_collision.py` lines 84-119](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/fe2a0293/n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_native_majorana_collision.py#L84-L119),
  with upstream marked-operator and multi-family source context in `OpenAI-QCD-20261104`
  `53f81ca`: `proof/YM/Massive/Aperture/Mass.lean:44-82`,
  `proof/YM/Massive/Kindred/Studio.lean:59-100`, `proof/YM/VStages/FullRun.lean:80-120`,
  and `OpenAI-chiral-20261115` `986dd35e`:
  `GaugeFieldConstruction/ContinuumIngredients.lean:93-152`,
  `YM/SU5/Reconstruction/AllGrades/Crown.lean:61-120`);
- multiscale coupled source-radius RG contraction
  $r_{k} \le (1 + \delta_{\mathrm{src},k})^{-1} r_{k+1}$, strict Pade-(1,1) /
  reciprocal-linear rational exponential bounds across $0 < \delta < 2$, extensive
  scalar normalization cancellation ($Y_N$ dropout in $Z(J)/Z(0)$ vs $V_N$-exponential
  unnormalized divergence), and the inhomogeneous $m$-step conditional-gauge
  variance generation recursion with an explicit 2-state skew-Majorana $W_k = 0$
  ($\frac{1}{2}\mathrm{varW} = 1/128 > 0$) counterexample witness
  (companion open-PR notes, not yet merged into `main`:
  `PR #280`, branch `work/145-november-source-radius-saturation`, commit `085e02ba`:
  `n1/research/cliff40_20261126/11/README.md`, and
  `PR #278`, branch `work/153-november-normalized-source-integrability`, commit `a0447cc4`:
  `n1/research/cliff40_20261126/19/README.md` Theorems 1-2 & Proposition 3);
- two-regime near-box + far-collar Majorana Pfaffian logarithm decomposition
  $-\frac{1}{2}\sum_{n \ge 1}\frac{x^n}{n}$, geometric far-collar bound for
  $|x| \le \rho < 1$, near-box quadratic curvature subtraction and even-parity
  quartic remainder $O(t^4)$, non-normal $\Gamma_5$-Hermitian $2\times 2$ paired
  determinant positivity, and the `Rep/Intake` $g^{11/5}$ coupled-source budget
  closure with `NC1` ($V_c = 17$ global Mercator divergence) and `NC2`
  (unsubtracted $O(g^2)$ failure) controls
  (companion open-PR `PR #275`, branch `work/141-november-regular-majorana-log`,
  commit `e1e26e63`, not yet merged into `main`:
  `n1/research/cliff40_20261126/07/README.md` Theorems 1-2 & negative controls,
  with upstream `OpenAI-QCD-20261104` `53f81ca`
  `proof/YM/QCD/Estimate/DetLog.lean` and
  `proof/YM/AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/Intake.lean:23`).

All 16 public theorems are kernel-checked in Lean 4.19.0 (`6caaee842e94`, no
Mathlib dependency) with `--trust=0`, using `NovemberMassShooting.QRat` whose
division `qdiv a b hb` requires an explicit nonzeroness proof `Ne b 0`. Every
public theorem depends solely on `[propext, Quot.sound]` (zero `Classical.choice`).

**Scope boundary and non-claims.** These finite-dimensional linear-algebraic,
three-sector block-congruence, polynomial-jet, discrete-probability, and
rational-series theorems establish the exact algebraic identities and multiscale
budget recursions used by the coincident Majorana stress-source and
normalized-source RG interface. They do not by themselves prove uniform lattice
Green's function decay on infinite-volume interacting $\mathrm{SU}(2)$ gauge
configurations, analytic convergence of infinite polymer series, continuum
Osterwalder-Schrader positivity, or an unconditional mass gap for $\mathcal{N}=1$
supersymmetric Yang-Mills.

## Upstream provenance map

Merged `main` (`2bc49aaf`) references and unmerged companion open-PR branches are
explicitly separated in every row below:

| Section in `MajoranaCoincidentSourceRG.lean` | Merged `main` (`2bc49aaf`) / upstream release reference | Unmerged companion open-PR reference (not yet merged into `main`) | Core mathematical object formalized |
| --- | --- | --- | --- |
| Sections 1-2 (`skew_inverse_is_skew`, `schur_block_congruence`) | `OpenAI-QCD-20261104` `53f81ca` `proof/YM/Massive/Aperture/Mass.lean:44-82` | `PR #268` (`fe2a0293`): `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md:13-62`, `verify_native_majorana_collision.py:43-82` | Skew-Majorana inverse $R^T = -R$ (from $D R = I_n$) and slow-first block congruence $L_{\mathrm{shift}}^T K L_{\mathrm{shift}} = \mathrm{diag}(A + B R B^T, D)$ |
| Section 3 (`exterior_source_transport`, `polarized_source_square`) | `main` (`2bc49aaf`): `open_covariance_supplier.md` Eq. (11), `01/composed_kernel_and_gap.md` Eqs. (12)-(14) | `PR #268` (`fe2a0293`): `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md:63-88` | $(p+m+n)$-sector congruence on `Block3 p m n`, $S^{-1}$-free two-slot polarized `QRat` square completion, and $-C_f L_{\mathrm{op}}$ bridge |
| Section 4 (`stress_jet_contacts`, `missing_deltaD_breaks_rg`, `sequential_block_fubini`, `undivided_singular_fixture`) | `OpenAI-QCD-20261104` `53f81ca` `proof/YM/Massive/Kindred/Studio.lean:59-100`, `proof/YM/VStages/FullRun.lean:80-120`; `OpenAI-chiral-20261115` `986dd35e` | `PR #268` (`fe2a0293`): `NATIVE_MAJORANA_COINCIDENT_STRESS_SOURCE.md:89-168`, `verify_native_majorana_collision.py:84-119` | Coincident $\delta S$ clover/stress contact ($-B_0 R_0\,\delta D\,R_0 B_0^T$), $\delta D$ negative control, two-sided sequential Fubini, undivided $h = -7/2$ continuation |
| Section 5 (`rational_exp_contraction_sandwich`, `coupled_source_radius_rg_contraction`, `extensive_scalar_ratio_invariance`, `conditional_variance_pairwise_nonneg`, `inhomogeneous_variance_and_zero_W_witness`) | -- | `PR #280` (`085e02ba` on `work/145-november-source-radius-saturation`): `11/README.md`; `PR #278` (`a0447cc4` on `work/153-november-normalized-source-integrability`): `19/README.md` Thms. 1-2 & Prop. 3 | Strict Pade-(1,1) sandwich ($0 < \delta < 2$), coupled source-radius contraction $r_0 \le (1 + \sum \delta_k)^{-1} r_N$, $Y_N$ cancellation, $m$-step variance generation & $W_k=0$ ($1/128$) witness |
| Section 6 (`two_regime_pfaffian_log_split_and_far_bound`, `near_box_quadratic_subtraction_and_even_parity`, `rep_intake_coupled_source_allowance_and_controls`) | `OpenAI-QCD-20261104` `53f81ca` `proof/YM/QCD/Estimate/DetLog.lean`, `proof/YM/AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/Intake.lean:23` | `PR #275` (`e1e26e63` on `work/141-november-regular-majorana-log`): `07/README.md` Thms. 1-2 & `NC1`/`NC2` | Near-box + far-collar $\frac{1}{2}\log\det$ split, $O(t^4)$ even-parity subtraction, $\Gamma_5$-paired determinant positivity, $g^{11/5}$ `Rep/Intake` closure |

## Kernel-checked theorem inventory (16 public theorems)

1. **`skew_inverse_is_skew` & `schur_block_congruence` (Sections 1-2).**
   - If $D$ is skew-symmetric ($D^T = -D$) with one-sided right inverse $R$
     ($D R = I_n$), then $R^T = -R$.
   - Integrating out the bottom-right fast sector $D$ ($D^T = -D$, two-sided
     $D R = I_n = R D$) of $K = \begin{pmatrix} A & B \\ -B^T & D \end{pmatrix}$
     ($A^T = -A$) into the top-left slow Schur complement
     $S = \mathrm{schurSlow}(A, B, R) = A + B R B^T$ proves $K^T = -K$,
     $S^T = -S$, $L_{\mathrm{shift}}^T K L_{\mathrm{shift}} = \mathrm{diag}(S, D)$
     for unit lower-triangular $L_{\mathrm{shift}} = \begin{pmatrix} I_m & 0 \\ R B^T & I_n \end{pmatrix}$,
     $U_{\mathrm{cong}} K U_{\mathrm{cong}}^T = \mathrm{diag}(S, D)$ for
     $U_{\mathrm{cong}} = L_{\mathrm{shift}}^T$, flat `Sum (Fin m) (Fin n)`
     matrix congruence, and fast-first permutation congruence
     $L_{yx} K_{yx} L_{yx}^T = \mathrm{diag}(D, S)$ for
     $K_{yx} = \begin{pmatrix} D & -B^T \\ B & A \end{pmatrix}$ and
     $L_{yx} = \begin{pmatrix} I_n & 0 \\ -B R & I_m \end{pmatrix}$.

2. **`exterior_source_transport` & `polarized_source_square` (Section 3).**
   - On the three-sector $(p + m + n)$ block matrix type `Block3 p m n`, for
     $M_{\mathrm{in}} = \mathrm{exteriorIn}(A, B, D, J_x, J_y)$ and unit
     lower-triangular $L_{\mathrm{ext}} = \mathrm{exteriorShift}(B, R, J_y)$,
     proves $M_{\mathrm{in}}^T = -M_{\mathrm{in}}$,
     $F_{\mathrm{coll}}^T = -F_{\mathrm{coll}}$ ($F_{\mathrm{coll}} = J_y R J_y^T$),
     skew-matrix congruence
     $L_{\mathrm{ext}}^T M_{\mathrm{in}} L_{\mathrm{ext}} = \mathrm{exteriorOut}(S, D, J_{\mathrm{out}}, F_{\mathrm{coll}})$
     with $J_{\mathrm{out}} = J_x + J_y R B^T$, propagated slow source vector
     $\theta = \eta_x + B R^T \eta_y = J_{\mathrm{out}}^T \zeta = \eta_x - B R \eta_y$
     ($\eta_x = J_x^T \zeta, \eta_y = J_y^T \zeta$), and
     $\theta^T x = \eta_x^T x + \eta_y^T R B^T x$.
   - `polarized_source_square` proves the $S^{-1}$-free two-slot polarized `QRat`
     bilinear completion of the square
     $$\mathrm{quadIn} + \mathrm{linIn} = x_1^T S x_2 + \tilde{y}_1^T D \tilde{y}_2 + (\theta_1^T x_2 - x_1^T \theta_2) + \eta_{y1}^T R \eta_{y2}$$
     where $\tilde{y}_i = y_i - R B^T x_i - R \eta_{yi}$, together with the
     operator-level $-C_f L_{\mathrm{op}}$ convention bridge
     ($D_{\mathrm{minus}} = -C_f L_{\mathrm{op}}$,
     $R_{\mathrm{minus}} = -L_{\mathrm{op}}^{-1} C_f^{-1}$,
     $D_{\mathrm{minus}} R_{\mathrm{minus}} = I_n = R_{\mathrm{minus}} D_{\mathrm{minus}}$,
     and $\mathrm{collisionMatrix}(J_y, R_{\mathrm{minus}}) = -J_y L_{\mathrm{op}}^{-1} C_f^{-1} J_y^T$).

3. **`stress_jet_contacts`, `missing_deltaD_breaks_rg`, `sequential_block_fubini`, & `undivided_singular_fixture` (Section 4).**
   - First-order dual-number perturbation $(A_0 + h\,\delta A, B_0 + h\,\delta B, D_0 + h\,\delta D)$
     characterizes $\delta R = -R_0\,\delta D\,R_0$, proves the exact finite-$h$
     resolvent identity
     $R_h - R_0 = -h R_0\,\delta D\,R_h = -h R_0\,\delta D\,R_0 + h^2 R_0\,\delta D\,R_0\,\delta D\,R_h$,
     and derives the effective slow Schur, source, and collision jets:
     $$\delta S = \delta A + \delta B\,R_0 B_0^T + B_0 R_0\,\delta B^T - B_0 R_0\,\delta D\,R_0 B_0^T,$$
     $$\delta J_{\mathrm{out}} = \delta J_x + \delta J_y R_0 B_0^T - J_{y0} R_0\,\delta D\,R_0 B_0^T + J_{y0} R_0\,\delta B^T, \qquad \delta F_{\mathrm{coll}} = \delta J_y R_0 J_{y0}^T + J_{y0} R_0\,\delta J_y^T - J_{y0} R_0\,\delta D\,R_0 J_{y0}^T.$$
   - `missing_deltaD_breaks_rg` establishes the general omission discrepancies
     $(-B_0 R_0\,\delta D\,R_0 B_0^T, -J_{y0} R_0\,\delta D\,R_0 B_0^T, -J_{y0} R_0\,\delta D\,R_0 J_{y0}^T)$
     and exhibits a concrete $2\times 2$ skew fixture ($D_{\mathrm{fix}} = 2 J_2$,
     $R_{\mathrm{fix}} = -\frac{1}{2} J_2$, $\delta D_{\mathrm{fix}} = J_2$,
     $B_0 = I_2$) where omitting $\delta D$ breaks both the resolvent jet and
     $(\delta S_{\mathrm{err}})_{01} \ne 0$.
   - `sequential_block_fubini` proves two-stage sequential fast blocking across
     $(p, m, n_1, n_2)$ (eliminating inner fast block $D_2$ then outer fast block
     $D_1' = D_1 + C_{12} R_2 C_{12}^T$) reproduces the two-sided joint inverse
     $D_{\mathrm{joint}} R_{\mathrm{joint}} = I = R_{\mathrm{joint}} D_{\mathrm{joint}}$,
     slow Schur operator $S_{\mathrm{seq}} = S_{\mathrm{joint}}$, propagated slow
     source $J_{\mathrm{seq}} = J_{\mathrm{joint}}$, and summed collision contact
     $F_{\mathrm{coll},2} + F_{\mathrm{coll},1} = F_{\mathrm{joint}}$.
   - `undivided_singular_fixture` proves on the explicit $2\times 2$ skew family
     $D(h, k) = (7 + 2h + 3k + 5hk) J_2$ ($R_0 = -\frac{1}{7} J_2$) that the
     mixed log-Pfaffian contact equals $\mathrm{logPfMixed} = 29/49$, the true vs
     $\delta D$-omitted source jet for $J_f(h) = [1 + 4h, 0], K_f = [0, 1]$
     satisfies $df_{\mathrm{true}} = -26/49 \ne -4/7 = df_{\mathrm{omit}}$, and
     while the divided observable $f_h = -(1 + 4h)/(7 + 2h)$ is singular at
     $h = -7/2$, the undivided Pfaffian-weighted product
     $\mathrm{pfDh}\cdot f_h = (7 + 2h) f_h = -1 - 4h$ continues smoothly across
     $h = -7/2$ to $+13 \ne 0$.

4. **`rational_exp_contraction_sandwich`, `coupled_source_radius_rg_contraction`, `extensive_scalar_ratio_invariance`, `conditional_variance_pairwise_nonneg`, & `inhomogeneous_variance_and_zero_W_witness` (Section 5).**
   - For $0 < \delta < 2$, proves strict positivity $0 < \rho_{\mathrm{pade}}$,
     strict rational exponential sandwich
     $\rho_{\mathrm{lin}} < \rho_{\mathrm{pade}} < \rho_{\mathrm{inv}} < 1$
     ($\rho_{\mathrm{lin}} = 1 - \delta$,
     $\rho_{\mathrm{pade}} = \frac{1 - \delta/2}{1 + \delta/2}$,
     $\rho_{\mathrm{inv}} = \frac{1}{1 + \delta}$), and exact algebraic gaps
     $\rho_{\mathrm{pade}} - \rho_{\mathrm{lin}} = \frac{\delta^2}{2 + \delta}$,
     $\rho_{\mathrm{inv}} - \rho_{\mathrm{pade}} = \frac{\delta^2}{(1 + \delta)(2 + \delta)}$,
     and $1 - \rho_{\mathrm{inv}} = \frac{\delta}{1 + \delta}$.
   - Across an $N$-step RG trajectory (`k = 0 .. N`), proves
     $(1 - \Delta_{\mathrm{tot}}) r_N \le r_0 \le (1 + \Delta_{\mathrm{tot}})^{-1} r_N$
     where $\Delta_{\mathrm{tot}} = \sum_{k=0}^{N-1} \delta_k$, positivity $r_0 > 0$ when
     $\Delta_{\mathrm{tot}} < 1$, strict shrinkage $r_0 < r_N$ when $\Delta_{\mathrm{tot}} > 0$,
     and one-step preservation of the coupled source-polymer smallness budget
     $(C_{\mathrm{src}} r_{\mathrm{out}})^2 \le \frac{1}{2} g_{\mathrm{out}}$ whenever
     $r_{\mathrm{out}} \le \rho r_{\mathrm{in}}$ and $\rho^2 g_{\mathrm{in}} \le g_{\mathrm{out}}$.
   - Proves exact cancellation of any nonzero extensive scalar normalization
     $Y_{\mathrm{ext}} = \prod_{k=0}^{N-1} s_k \ne 0$ in $Z(J)/Z(0) = \hat{N}/\hat{D}$
     while certifying strict exponential growth $(u/l)^V < (u/l)^{V+1}$ when $0 < l < u$.
   - Proves the discrete conditional variance identity
     $\mathrm{varW}(w, F) = \sum_a w_a F_a^2 - \mu^2 = \frac{1}{2}\sum_{a,b} w_a w_b (F_a - F_b)^2 \ge 0$
     and strict positivity whenever two positive-weight gauge states satisfy $F_{a_0} \ne F_{b_0}$;
     and for the $m$-step inhomogeneous variance recursion
     $\varepsilon_{t+1} \le \theta \varepsilon_t + \Delta_{\mathrm{gen}}$
     ($0 \le \theta < 1$, $\Delta_{\mathrm{gen}} \ge 0$), proves
     $\varepsilon_m \le \theta^m \varepsilon_0 + \Delta_{\mathrm{gen}}\frac{1 - \theta^m}{1 - \theta} \le \theta^m \varepsilon_0 + \frac{\Delta_{\mathrm{gen}}}{1 - \theta}$
     together with the explicit `PR #278` (`cliff40-19` Proposition 3) 2-state
     skew-Majorana witness ($D_0 = 2 J_2, R_0 = -\frac{1}{2} J_2$,
     $D_1 = 4 J_2, R_1 = -\frac{1}{4} J_2$, $w_2 = (\frac{1}{2}, \frac{1}{2})$,
     $F_2 = (-\frac{1}{2}, -\frac{1}{4})$, $\mathrm{meanW}(w_2, F_2) = -\frac{3}{8}$)
     where $W_k = 0$ ($\varepsilon_0 = 0$) generates
     $\mathrm{gen\_zero\_W} = \frac{1}{2}\mathrm{varW}(w_2, F_2) = \frac{1}{128} > 0$,
     strictly exceeding $C_{\mathrm{hom}}\cdot 0$ for every $C_{\mathrm{hom}}$.

5. **`two_regime_pfaffian_log_split_and_far_bound`, `near_box_quadratic_subtraction_and_even_parity`, & `rep_intake_coupled_source_allowance_and_controls` (Section 6).**
   - Splits the truncated Majorana Pfaffian logarithm $-\frac{1}{2}\sum_{n=1}^{k_1+d}\frac{x^n}{n}$
     into its near-box polynomial truncation ($n \le k_1$) and far-collar tail
     ($k_1 < n \le k_1 + d$), and proves for $|x| \le \rho < 1$ the uniform
     $d$-independent far-collar bound
     $$\left|\mathrm{pfLogFar}_{k_1, d}(x)\right| \le \frac{\rho^{k_1+1}}{2(k_1 + 1)(1 - \rho)}.$$
   - Proves that subtracting the constant, linear, and quadratic axial-gauge jets from a
     quartic near-box jet leaves $(t^3)(c_3 + c_4 t)$, that exact even parity
     $p(-s) = p(s)$ forces $c_1 = c_3 = 0$ leaving pure quartic remainder $c_4 t^4$,
     and that any non-normal $\Gamma_5$-Hermitian $2\times 2$ paired block
     $\begin{pmatrix} 1+a & b \\ -\bar{b} & 1+a \end{pmatrix}$ with $1 + a \ne 0$ has
     purely real strictly positive determinant $(1 + a)^2 + b_{\mathrm{re}}^2 + b_{\mathrm{im}}^2 > 0$.
   - Under the rational fractional-power substitution $g = s^{-5}$ ($s \ge 2$, so
     $g^2 = s^{-10}$, $\varepsilon_{\mathrm{allow}} = g^{11/5} = s^{-11}$, $g^3 = s^{-15}$,
     matching `proof/YM/AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/Intake.lean:23`),
     proves that for $0 \le u \le 1/2$ and $8(B_{\mathrm{near}} + B_{\mathrm{far}} + B_{\mathrm{cum}}) \le s^4$,
     the multiscale coupled-source remainder satisfies
     $(B_{\mathrm{near}} + B_{\mathrm{far}} + B_{\mathrm{cum}}) g^3 \sum_{m=0}^M u^m \le \frac{1}{4}\varepsilon_{\mathrm{allow}}$,
     while certifying `NC2` ($\frac{1}{4}\varepsilon_{\mathrm{allow}} < c_{\mathrm{quad}} g^2$
     for $c_{\mathrm{quad}} \ge 1$, so unsubtracted $O(g^2)$ curvature violates the
     $g^{11/5}$ allowance) and `NC1` ($(17/16)^{17} - 1 > 1$ via constructive Bernoulli,
     showing global unsplit Mercator divergence at $V_c = 17$).

## Reproduction

```sh
cd lean
lean -t 0 -o NovemberMassShooting.olean NovemberMassShooting.lean
LEAN_PATH=. lean -t 0 MajoranaCoincidentSourceRG.lean
```

Every audited theorem reports `[propext, Quot.sound]`.
