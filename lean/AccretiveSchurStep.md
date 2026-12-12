# Strict Accretive Schur Complements, Cayley Wilson-Dirac Symbols, and Ratio-3 RG Centering

**Input and scope.** This note accompanies [`AccretiveSchurStep.lean`](AccretiveSchurStep.lean)
(which imports [`NovemberMassShooting.lean`](NovemberMassShooting.lean) and
[`CliffordMajoranaGW.lean`](CliffordMajoranaGW.lean)) and kernel-checks the
constructive complex-rational (`QComplex` over `QRat`) sesquilinear quadratic-form,
Schur-complement, Woodbury-resolvent, Cayley-parametrized Wilson-Dirac symbol,
and ratio-$L=3$ multiscale renormalization-group centering foundations for
Workstreams 1-2 (`cliff40-01` / `cliff40-03` / `cliff40-05` / `cliff40-16` on
merged `main` `2bc49aaf`, companion open-PR notes `PR #273` `cliff40-04` and
`PR #279` `cliff40-17` / `B08` not yet merged into `main`, and upstream
`OpenAI-QCD-20261104` `53f81ca`):
- constructive complex rationals `QComplex` (`re im : QRat`), conjugation,
  norm-squared multiplicativity $|z w|^2 = |z|^2 |w|^2$, proof-gated two-sided
  complex inverse, finite complex matrices `CMat m n`, canonical Hermitian /
  skew-Hermitian decomposition $M = H + K$, real quadratic form
  $\mathrm{Re}\langle u, M u\rangle$, complex Cauchy-Young and Cauchy-Schwarz
  inequalities, and strict accretive inverse coercivity
  $\mathrm{Re}\langle w, A^{-1} w\rangle = \mathrm{Re}\langle u, A u\rangle \ge \alpha \|u\|^2 \ge (\alpha / M_{\mathrm{sq}})\|w\|^2$
  (upstream `OpenAI-QCD-20261104` `53f81ca`:
  `proof/YM/AnalyticBridge/NONFLAT_COVARIANCE_LOCALITY/Inverse.lean:31-79`,
  `proof/YM/QCD/Grass/Schur.lean`, and
  `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130`; companion open-PR
  `PR #273`, branch `work/138-november-effective-inverse-jets`, commit `3bb55e9d`,
  not yet merged into `main`: `n1/research/cliff40_20261126/04/README.md`);
- complex block-$2\times 2$ LDU factorization, strict accretive Schur gain in the
  skew-adjoint Euclidean fermion/RG block-averaging coupling $C = -B^*$
  ($S = D + B^* A^{-1} B$, $\mathrm{Re}\langle y, S y\rangle \ge \delta\|y\|^2 + \alpha\|A^{-1} B y\|^2$),
  full-block accretivity inheritance via the Schur saddle $x = -A^{-1} B y$,
  curved gauge-covariant perturbation margin $C = -B^* + \Delta C$
  ($\mathrm{Re}\langle y, S y\rangle \ge (\delta - \beta_\Delta^2 / (4\alpha))\|y\|^2$
  independent of $\|B\|$), general asymmetric off-diagonal budget
  $\delta - \beta_C \beta_B / \alpha$, two-sided Woodbury block-matrix inverse,
  and the Sherman-Morrison-Woodbury coarse resolvent identity with isometric
  RG block-averaging specialization $I_n - Q(A + Q^* Q)^{-1} Q^*$
  (merged `main` commit `2bc49aaf`:
  [`n1/research/cliff40_20261126/03/admitted_curved_history.md` Eqs. (1)-(2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/cliff40_20261126/03/admitted_curved_history.md);
  companion open-PR `PR #273`, commit `3bb55e9d`, not yet merged into `main`:
  `n1/research/cliff40_20261126/04/README.md`);
- constructive Cayley rational circle parametrization
  $c(t) = (1 - t^2)/(1 + t^2)$, $s(t) = 2t/(1 + t^2)$ ($1 + t^2 > 0$,
  $c(t)^2 + s(t)^2 = 1$), lifting of the `4 x 4` Euclidean Hermitian Clifford
  matrices from [`CliffordMajoranaGW.lean`](CliffordMajoranaGW.lean) to `CMat 4 4`,
  exact normal modulus $D_0(m, t)^* D_0(m, t) = \bigl(m^2 + 2(1+m)(1 - c(t))\bigr) I_4$,
  strict positivity on every antiperiodic thermal Matsubara mode ($t \ne 0$)
  even at $m = 0$, exact rational inverse $D_0(m, t)^{-1}$ with the universal
  massless real-part identity $\mathrm{hermPart}(D_0(0, t)^{-1}) = \frac{1}{2} I_4$,
  full 4D Wilson-Dirac normal modulus, and Brillouin doubler corner separation
  ($(2 + m) I_4$ in 1D and $(8 + m) I_4$ at $(\pi, \pi, \pi, \pi)$ vs IR $m I_4$)
  (merged `main` commit `2bc49aaf`:
  [`n1/research/cliff40_20261126/05/covariant_dirac_reference.md` line 141](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/cliff40_20261126/05/covariant_dirac_reference.md);
  upstream `OpenAI-QCD-20261104` `53f81ca`:
  `proof/YM/QCD/Lattice/Stencil.lean` and
  `proof/YM/Massive/Finite/Core.lean:28-97`);
- ratio-$L = 3$ multiscale RG calendar algebra: composed Schur contact recursion
  $c_{j+1} = (1 + c_j)/3$ closed form $c_j = (1 - 3^{-j})/2$, explicit two-step
  contrast $c_2 = 4/9 \ne 1/9$, $j$-fold mass renormalization semigroup
  $m_j = 3^j m / (1 + c_j 3^j m)$, geometric step-budget sum
  $\sum_{j < N_{\mathrm{RG}}} 3^{-j} = \frac{3}{2}(1 - 3^{-N_{\mathrm{RG}}}) < \frac{3}{2}$,
  reference-operator centering
  $D_s - D^{(0)}_{N_{\mathrm{RG}}-s} = \mathcal{R}_{\mathrm{blk},s}(D_{s+1} - D^{(0)}_{N_{\mathrm{RG}}-s-1}) + \Delta^{\mathrm{curv}}_s$
  with exact UV vanishing $D_{N_{\mathrm{RG}}} - D^{(0)}_0 = 0$ on the massless
  slice $\mu_{N_{\mathrm{RG}}} = 0$ (where $D^{(0)}_0(V) = D_W(0; V)$ is massless)
  and the general massive/critical `B08` ($\mu_s \ne 0$) contracted multiscale
  error envelope carrying UV offset $\mathrm{err}_{N_{\mathrm{RG}}} = |\mu_{N_{\mathrm{RG}}}| \ge 0$
  and relevant-mass forcing $+ c_\mu \mu_{\max}$, plus the signed-mass single-step
  accretive floor $(1 - x/g) h - 2 L x \ge h/2$ across
  $0 \le x \le r_1 := \frac{h}{4L + 2h/g}$
  (merged `main` commit `2bc49aaf`:
  [`n1/research/cliff40_20261126/01/composed_kernel_and_gap.md` Eqs. (4)-(5), (10)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/cliff40_20261126/01/composed_kernel_and_gap.md),
  [`n1/research/cliff40_20261126/03/admitted_curved_history.md` Eqs. (5)-(7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/cliff40_20261126/03/admitted_curved_history.md),
  [`n1/research/cliff40_20261126/05/covariant_dirac_reference.md` Eqs. (1b), (21)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/cliff40_20261126/05/covariant_dirac_reference.md),
  and [`n1/research/cliff40_20261126/16/mass_response/joint_mass_coarse_domain.md`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaf/n1/research/cliff40_20261126/16/mass_response/joint_mass_coarse_domain.md);
  companion open-PR `PR #279`, branch `work/151-november-all-depth-calendar`, commit
  `aaa5fba9`, not yet merged into `main`:
  `n1/research/cliff40_20261126/17/all_depth_calendar_induction.md` lines 104-109, 165-186).

All 30 public theorems are kernel-checked in Lean 4.19.0 (`6caaee842e94`, no
Mathlib dependency) with `--trust=0`, using constructive `QRat` and `QComplex`.
Every public theorem depends solely on `[propext, Quot.sound]` (zero
`Classical.choice`).

**Scope boundary and non-claims.** These finite-dimensional sesquilinear
matrix, rational-symbol, and discrete multiscale recursion theorems establish
the exact algebraic identities, accretive quadratic-form margins, and ratio-$3$
bookkeeping recursions underlying single-step and composed RG Schur blocking.
They do not by themselves establish Combes-Thomas exponential spatial decay on
curved lattice gauge backgrounds, uniform small-field plaque-curvature bounds
$\|\Delta^{\mathrm{curv}}_s\| \le \varepsilon_{\mathrm{curv}}$, or continuum
limit convergence of interacting $\mathrm{SU}(2)$ lattice gauge theory.

## Upstream provenance map

Merged `main` (`2bc49aaf`) references and unmerged companion open-PR branches are
explicitly separated in every row below:

| Section in `AccretiveSchurStep.lean` | Merged `main` (`2bc49aaf`) / upstream release reference | Unmerged companion open-PR reference (not yet merged into `main`) | Core mathematical object formalized |
| --- | --- | --- | --- |
| Section 1 (`QComplex`, `CMat`, Theorems 1-8) | `OpenAI-QCD-20261104` `53f81ca`: `proof/YM/AnalyticBridge/NONFLAT_COVARIANCE_LOCALITY/Inverse.lean:31-79`, `proof/YM/QCD/Grass/Schur.lean`, `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130` | `PR #273` (`3bb55e9d` on `work/138-november-effective-inverse-jets`): `04/README.md` | `QComplex` field, $M = H + K$, Cauchy-Young/Schwarz, accretive norm floor & inverse coercivity |
| Section 2 (`CBlock2`, `schurComp`, Theorems 9-15) | `main` (`2bc49aaf`): `03/admitted_curved_history.md` Eqs. (1)-(2); `OpenAI-QCD-20261104` `53f81ca`: `proof/YM/QCD/Grass/Schur.lean`, `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130` | `PR #273` (`3bb55e9d` on `work/138-november-effective-inverse-jets`): `04/README.md` | Block LDU, $C = -B^*$ accretive Schur gain, saddle preservation, $C = -B^* + \Delta C$ margin, two-sided Woodbury & $I_n - Q(A + Q^* Q)^{-1} Q^*$ |
| Section 3 (`cayleyCos`, `wilsonCayley1D`, `wilsonSymbol4D`, Theorems 16-22 & `cayleyDen_pos`) | `main` (`2bc49aaf`): `05/covariant_dirac_reference.md` line 141; `CliffordMajoranaGW.lean`; `OpenAI-QCD-20261104` `53f81ca`: `proof/YM/QCD/Lattice/Stencil.lean`, `proof/YM/Massive/Finite/Core.lean:28-97` | -- | Cayley circle, $4\times 4$ 1D/4D Wilson-Dirac modulus, antiperiodic thermal inverse & $\mathrm{Re}\,D_0(0,t)^{-1} = \frac{1}{2}I_4$, doubler gap |
| Section 4 (`contactRatio3`, `rgMassIter3`, `signedMassRadius`, Theorems 23-28 & `rgMassStep3_nonneg`) | `main` (`2bc49aaf`): `01/composed_kernel_and_gap.md` Eqs. (4)-(5), (10), `03/admitted_curved_history.md` Eqs. (5)-(7), `05/covariant_dirac_reference.md` Eqs. (1b), (21), `16/mass_response/joint_mass_coarse_domain.md` | `PR #279` (`aaa5fba9` on `work/151-november-all-depth-calendar`): `17/all_depth_calendar_induction.md:104-109, 165-186` | Ratio-$3$ contact $c_j = \frac{1-3^{-j}}{2}$, mass semigroup, $\sum 3^{-j} < \frac{3}{2}$, massless/massive reference centering, signed-mass floor $h/2$ |

## Kernel-checked theorem inventory (30 public theorems)

1. **`QComplex` field, sesquilinear inner product, Hermitian split, & accretive inverse coercivity (Section 1: `qcomplex_conj_and_normSq_identities`, `qcomplex_normSq_pos_and_multiplicative`, `qcomplex_inv_two_sided_and_normSq`, `innerC_adjoint_and_vecNormSq_pos`, `hermitian_skewHermitian_matrix_decomposition`, `reQuadForm_hermitian_projection_and_skew_vanishing`, `cauchy_young_complex_inner_bound`, `accretive_inverse_coercivity_and_norm_floor`).**
   - Establishes conjugation involution/ring laws, $|z|^2 \ge 0$, $|z|^2 > 0 \iff z \ne 0$,
     $|z w|^2 = |z|^2 |w|^2$, and two-sided $z z^{-1} = 1 = z^{-1} z$ with $|z^{-1}|^2 = |z|^{-2}$.
   - Establishes $\langle u, M v\rangle = \langle M^* u, v\rangle$, unique decomposition
     $M = \mathrm{hermPart}(M) + \mathrm{skewHermPart}(M)$ with
     $\mathrm{Re}\langle u, \mathrm{skewHermPart}(M) u\rangle = 0$ and
     $\mathrm{Re}\langle u, M u\rangle = \mathrm{Re}\langle u, \mathrm{hermPart}(M) u\rangle$.
   - Proves constructive square-root-free complex Cauchy-Young
     $2|\mathrm{Re}\langle u, v\rangle| \le \varepsilon\|u\|^2 + \varepsilon^{-1}\|v\|^2$
     and full complex Cauchy-Schwarz $|\langle u, v\rangle|^2 \le \|u\|^2 \|v\|^2$.
   - Proves that $\mathrm{Re}\langle x, A x\rangle \ge \alpha \|x\|^2$ ($\alpha \ge 0$)
     implies $\|A x\|^2 \ge \alpha^2 \|x\|^2$, trivial kernel when $\alpha > 0$, and for
     $A R = I_m$:
     $$\mathrm{Re}\langle w, R w\rangle = \mathrm{Re}\langle R w, A(R w)\rangle \ge \alpha \|R w\|^2 \ge \frac{\alpha}{M_{\mathrm{sq}}}\|w\|^2 \ge 0.$$

2. **Strict accretive Schur preservation, curved perturbation margins, & Woodbury inverses (Section 2: `schur_ldu_complex_block_factorization`, `schur_skew_coupling_accretive_gain`, `schur_full_block_accretive_preservation`, `schur_curved_perturbation_accretive_margin`, `schur_general_offdiag_budget_margin`, `woodbury_block_inverse_two_sided`, `woodbury_coarse_resolvent_and_averaging_defect`).**
   - Proves exact $2\times 2$ complex block LDU factorization with two-sided triangular inverses.
   - For $C = -B^*$, proves $S = D + B^* R B$ satisfies
     $\mathrm{Re}\langle y, S y\rangle = \mathrm{Re}\langle y, D y\rangle + \mathrm{Re}\langle u, A u\rangle \ge \delta\|y\|^2 + \alpha\|u\|^2$
     ($u = R B y$, $A u = B y$) and $\ge \delta\|y\|^2 + (\alpha / M_{\mathrm{sq}})\|B y\|^2$.
   - Proves full-block $\mu$-accretivity inheritance $\mathrm{Re}\langle y, S y\rangle = \mathrm{Re}\langle (-R B y, y), M(-R B y, y)\rangle \ge \mu(\|R B y\|^2 + \|y\|^2) \ge \mu\|y\|^2$.
   - For curved gauge-covariant perturbations $C = -B^* + \Delta C$ ($\|\Delta C^* y\|^2 \le \beta_\Delta^2 \|y\|^2$, $\alpha > 0$),
     absorbs $\|u\|^2$ against $+\alpha\|u\|^2$ to prove
     $\mathrm{Re}\langle y, S y\rangle \ge (\delta - \beta_\Delta^2 / (4\alpha))\|y\|^2$
     independent of $\|B\|$, alongside the general off-diagonal budget
     $\mathrm{Re}\langle y, (D - C R B) y\rangle \ge (\delta - \beta_C \beta_B / \alpha)\|y\|^2$.
   - Proves two-sided Woodbury block inverse $M M^{-1} = I = M^{-1} M$, dual coarse
     resolvent $(D - C A^{-1} B)^{-1} = D^{-1} + D^{-1} C (A - B D^{-1} C)^{-1} B D^{-1}$,
     and isometric RG averaging $(I_n + Q A^{-1} Q^*)(I_n - Q(A + I_m)^{-1} Q^*) = I_n$
     when $Q^* Q = I_m$.

3. **Cayley rational circle & `4 x 4` 1D/4D Wilson-Dirac symbols (Section 3: `cayleyDen_pos`, `cayley_circle_unit_and_gap_identities`, `gammaC_hermitian_and_clifford`, `wilson_dirac_1d_normal_modulus_identity`, `wilson_cayley_normal_modulus_and_quadratic_form`, `antiperiodic_thermal_mode_positivity_and_inverse`, `wilson_symbol_4d_normal_modulus_identity`, `wilson_doubler_corner_separation`).**
   - Proves $1 + t^2 > 0$, $c(t)^2 + s(t)^2 = 1$, $1 - c(t) = 2t^2/(1 + t^2)$,
     $1 + c(t) = 2/(1 + t^2) > 0$, $-1 < c(t) \le 1$, and $1 - c(t) > 0 \iff t \ne 0$.
   - Lifts `CliffordMajoranaGW.gamma` to `CMat 4 4` and verifies $\gamma_\mu^* = \gamma_\mu$,
     $\gamma_\mu^2 = I_4$, and $\{\gamma_\mu, \gamma_\nu\} = 0$ ($\mu \ne \nu$).
   - Proves $D_0(m, t)^* D_0(m, t) = D_0(m, t) D_0(m, t)^* = \Delta(m, t) I_4$ with
     $\Delta(m, t) = m^2 + \frac{4(1+m)t^2}{1+t^2} > 0$ for all $t \ne 0$ and $1 + m > 0$,
     strict massless thermal positivity $\mathrm{Re}\langle \psi, D_0(0, t)\psi\rangle > 0$
     for $\psi \ne 0$, two-sided rational inverse $D_0 D_0^{-1} = I_4 = D_0^{-1} D_0$,
     and $\mathrm{hermPart}(D_0(0, t)^{-1}) = \frac{1}{2} I_4$ for every $t \ne 0$.
   - Proves the 4D normal modulus $D_{4\mathrm{D}}^* D_{4\mathrm{D}} = \bigl((m + \sum (1 - c_\mu))^2 + \sum s_\mu^2\bigr) I_4$
     and Brillouin doubler separation: IR $m I_4$ ($c_\mu = 1, s_\mu = 0$) vs 1D doubler
     $(2 + m) I_4$ (gap $4(1 + m)$) and 4D $(\pi, \pi, \pi, \pi)$ corner $(8 + m) I_4$
     (gap $(8 + m)^2 - m^2 = 16(4 + m) > 0$ for $m > -4$).

4. **Ratio-$L = 3$ multiscale RG calendar, reference centering, & signed-mass floor (Section 4: `ratio3_composed_contact_closed_form_and_bounds`, `rgMassStep3_nonneg`, `ratio3_effective_mass_rg_map_composition`, `ratio3_calendar_geometric_budget_sum`, `reference_operator_centering_step_and_uv_zero`, `reference_operator_centering_multiscale_envelope`, `signed_mass_single_step_accretive_floor`).**
   - Proves $c_j = \frac{1 - 3^{-j}}{2}$, $\frac{1}{3} \le c_j < \frac{1}{2}$ ($j \ge 1$),
     $c_2 = 4/9 \ne 1/9$, and the exact $j$-step mass renormalization semigroup
     $m_j = \frac{3^j m}{1 + c_j 3^j m}$ with two-step contrast $\frac{9m}{1 + 4m} \ne \frac{9m}{1 + m}$ ($m > 0$).
   - Proves $\sum_{j < N_{\mathrm{RG}}} 3^{-j} = \frac{3}{2}(1 - 3^{-N_{\mathrm{RG}}}) < \frac{3}{2}$
     and weighted scale-step budget $\sum_{s < N_{\mathrm{RG}}} b_s \le \frac{3}{2} B_0$.
   - Aligns reference-operator centering with `PR #279` (`cliff40-17`,
     `aaa5fba9:n1/research/cliff40_20261126/17/all_depth_calendar_induction.md:104-109, 165-186`),
     where $D^{(0)}_0(V) = D_W(0; V)$ is massless: `reference_operator_centering_step_and_uv_zero`
     proves centered single-step transport
     $D_s - D^{(0)}_{N_{\mathrm{RG}}-s} = \mathcal{R}_{\mathrm{blk},s}(D_{s+1} - D^{(0)}_{N_{\mathrm{RG}}-s-1}) + \Delta^{\mathrm{curv}}_s$
     and exact UV vanishing $D_{N_{\mathrm{RG}}} - D^{(0)}_0 = 0$ on the massless
     slice $\mu_{N_{\mathrm{RG}}} = 0$, while `reference_operator_centering_multiscale_envelope`
     proves along general massive/critical `B08` trajectories ($\mu_s \ne 0$, UV offset
     $\mathrm{err}_{N_{\mathrm{RG}}} \ge 0$ representing $|\mu_{N_{\mathrm{RG}}}|$, and
     relevant-mass forcing $c_\mu \mu_{\max} \ge 0$) from
     $\mathrm{err}_s \le \rho\,\mathrm{err}_{s+1} + \mathrm{curv}_s + c_\mu \mu_{\max}$:
     $$\mathrm{err}_s \le \rho^{N_{\mathrm{RG}}-s}\mathrm{err}_{N_{\mathrm{RG}}} + \frac{(\mathrm{curv}_{\max} + c_\mu \mu_{\max})(1 - \rho^{N_{\mathrm{RG}}-s})}{1 - \rho} \le \mathrm{err}_{N_{\mathrm{RG}}} + \frac{\mathrm{curv}_{\max} + c_\mu \mu_{\max}}{1 - \rho},$$
     recovering the pure-curvature bound at $\mathrm{err}_{N_{\mathrm{RG}}} = \mu_{\max} = 0$
     and $\mathrm{err}_s = 0$ on the massless flat slice
     $\mathrm{err}_{N_{\mathrm{RG}}} = 0 \land \mathrm{curv}_{\max} = 0 \land \mu_{\max} = 0$.
   - For $r_1 = \frac{h}{4L + 2h/g}$ ($h, g, L > 0$), proves $0 < r_1 < g/2$,
     $(1 - x/g) h - 2 L x = \frac{h}{2} + (r_1 - x)(2L + h/g)$, exact saturation $= h/2$
     at $x = r_1$, and uniform $(h/2)$-accretivity across $0 \le x \le r_1$.

## Reproduction

```sh
cd lean
lean -t 0 -o NovemberMassShooting.olean NovemberMassShooting.lean
lean -t 0 -o CliffordMajoranaGW.olean CliffordMajoranaGW.lean
LEAN_PATH=. lean -t 0 AccretiveSchurStep.lean
```

Every audited theorem reports `[propext, Quot.sound]`.
