# Single-Majorana Vacuum Compensation, Two-Knob Schur Shooting, and Three-Knob RG Contraction

**Input and scope.** This note accompanies [`NovemberMassShooting.lean`](NovemberMassShooting.lean)
and kernel-checks the exact rational arithmetic, $2 \times 2$ Ward determinant
scaling, two-knob gauge-constrained Schur shooting, and three-knob backward RG
contraction foundations for Workstream 1 / Gates `X2a` and `X2b` of
$\mathcal{N}=1$ $\mathrm{SU}(2)$ Wilson-Majorana supersymmetric Yang-Mills:
- single-species global vacuum-scalar compensation $r = \mathcal{Z}_* / \mathcal{Z}$,
  centered input parameter derivatives, invariance of blocked marked-to-unmarked
  ratios, and $r^2$-covariant $2 \times 2$ Ward determinant and supercurrent fit
  identities (companion open-PR research note `PR #268`, pinned at commit
  `91029a50`, not yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/finite_interfaces/majorana_single_mass_shooting.md` Sections 1-2, lines 7-40](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/finite_interfaces/majorana_single_mass_shooting.md#L7-L40),
  adapting the same-history marked-ratio transport pattern of
  `proof/YM/Massive/Target/Calibration.lean:98-105, 167-171` at
  [`OpenAI-QCD-20261104` `53f81ca`](https://github.com/yang-mills-group/OpenAI-QCD-20261104/tree/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7));
- finite two-knob gauge-constrained Schur complement slope, $\beta$-face and
  section $m$-face sign bracketing, root uniqueness, and root-tube localization
  (companion open-PR research notes `PR #268`, pinned at commit `91029a50`, not
  yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/finite_interfaces/majorana_single_mass_shooting.md` Section 3, lines 44-60](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/finite_interfaces/majorana_single_mass_shooting.md#L44-L60)
  and [`n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_majorana_single_mass_shooting.py` lines 14-69](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_majorana_single_mass_shooting.py#L14-L69));
- finite-depth three-knob $(b_s, z_s, \mu_s)$ backward RG shooting equivalence,
  endpoint running telescope, geometric relevant-mass weight bound, $3/8$-subbox
  self-mapping, and $Q$-Lipschitz Banach contraction
  (companion open-PR research note `PR #268`, pinned at commit `91029a50`, not
  yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/joint_rg/su2_same_history_three_knob.md` Sections 2-3, lines 21-59](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/joint_rg/su2_same_history_three_knob.md#L21-L59),
  ported from `proof/YM/VStages/MirrorW.lean:56-87` at
  [`OpenAI-QCD-20261104` `53f81ca`](https://github.com/yang-mills-group/OpenAI-QCD-20261104/tree/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7)
  and `SU5ExactJointSolution.lean:15-34` at
  [`OpenAI-chiral-20261115` `986dd35e`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0)).

All 86 public declarations (70 ordered-field and $2 \times 2$ determinant
foundations on `QRat` and `Vec2`, plus 16 main shooting and contraction theorems)
are kernel-checked in Lean 4.19.0 (`6caaee842e94`, no Mathlib dependency) with
`--trust=0`. Division `qdiv a b hb` requires an explicit kernel proof `Ne b 0`,
eliminating any totalized `0 / 0 = 0` division-by-zero convention. These finite
algebraic and Lipschitz theorems do not supply the interacting Haar/Berezin
estimates for $\partial_m F$, $\partial_\beta F$, $T$, or the multiscale error
budgets $(d^b_j, d^z_j, d^\mu_j)$; moreover, `three_knob_unit_box_self_map`
assumes per-step supremum bounds (`hSupErr`), whereas `three_knob_contraction_unique`
assumes per-step Lipschitz bounds $|\Delta(x)_j - \Delta(y)_j| \le d^b_j \operatorname{dist}(x, y)$
(and similarly for $\Xi, \Gamma$, `hLipErr`), with the complex-disk Cauchy
extraction from supremum to Lipschitz bounds remaining external to `QRat`. None
of these results authorize altering the fixed `B08` coupling schedule
$\beta_N = 4 \log N$, and no milestone score is changed.

## Kernel-checked results

1. **Exact ordered rational field `QRat` with proof-gated division and $2 \times 2$ Cramer algebra (`qadd_comm` .. `cramer2_identity`).**
   `QRat` is constructed as the quotient of integer pairs $(n, d)$ with $d > 0$
   by $n_1 d_2 = n_2 d_1$, with `qinv x hx` and `qdiv a b hb` gated on explicit
   nonzeroness proofs `Ne x 0` / `Ne b 0`. On `Vec2 = QRat x QRat`, `det2`
   satisfies alternating bilinearity, common-scalar homogeneity
   $\det(r u, r v) = r^2 \det(u, v)$ (`det2_scale_both`), and the two-dimensional
   Cramer identity $\det(c, d)\,x = \det(x, d)\,c + \det(c, x)\,d$ (`cramer2_identity`).

2. **Single-Majorana global vacuum-scalar compensation and Ward fit invariance (`vacuum_scalar_compensation_pos`, `vacuum_scalar_derivative_centering`, `linear_rg_ratio_invariance`, `ward_compensation_invariance`, `two_tau_planar_decomposition`, `ward_defect_coordinate_identities`, `ward_two_component_fit_closure`).**
   - For $\mathcal{Z} > 0$ and $\mathcal{Z}_* > 0$, $r = \mathcal{Z}_* / \mathcal{Z}$
     satisfies $r > 0$, $r \ne 0$, and $r \mathcal{Z} = \mathcal{Z}_*$ (`majorana_single_mass_shooting.md` lines 7-11).
     When $\partial\mathcal{R} = -\Sigma\mathcal{R}$ and $\partial\mathcal{Z} = -\widehat\Sigma$,
     the quotient-rule derivative of $\mathcal{R}^{\natural} = (\mathcal{Z}_*/\mathcal{Z})\mathcal{R}$
     equals $-(\Sigma - \widehat\Sigma/\mathcal{Z})\mathcal{R}^{\natural}$ (lines 13-19),
     and any scalar-homogeneous RG blocking map preserves marked-to-unmarked
     ratios (`B_mark(r x) / B_body(r y) = B_mark(x) / B_body(y)`, line 22).
   - Under $\mathcal{Z} > 0$, $\mathcal{Z}_* > 0$, $\widehat W = \det(c, d) > 0$,
     and $\widehat\delta = \det(c, \tau) \ne 0$, scaling $(c, \tau, d, b)$ by
     $r = \mathcal{Z}_* / \mathcal{Z}$ scales $P = \det(\tau, d)$, $\widehat W$,
     $\widehat\delta$, $\det(b, d)$, and $\det(c, b)$ by $r^2$ while leaving
     $$F = \frac{2 P}{\widehat W}, \qquad
       T = \frac{2 \widehat\delta}{\widehat W}, \qquad
       \mathfrak{m} = \frac{F}{T} = \frac{P}{\widehat\delta}, \qquad
       A = 2 - \frac{2}{T} = 2 - \frac{\widehat W}{\widehat\delta}$$
     strictly invariant (lines 22, 26-39).
   - For every $(c, \tau, d)$ with $\widehat W \ne 0$, $2\tau = F c + T d$.
     When $2\tau = d + m c + b$, $F = m + \det(b, d)/\widehat W$ and
     $T = 1 + \det(c, b)/\widehat W$ (lines 32-34); when $T \ne 0$ and $s = d - 2\tau$,
     $s + \mathfrak{m} c + A \tau = 0$, reducing at $F = 0$ to $\mathfrak{m} = 0$
     and $s + A \tau = 0$ (lines 36-40).

3. **Finite two-knob gauge-constrained Schur slope and rectangle bracketing (`two_knob_beta_face_bracketing`, `two_knob_pointwise_schur_slope`, `two_knob_section_root_bracketing`, `two_knob_shooting_sharp_fixture`).**
   On $|\beta - \beta_0| \le s$, $|m - m_0| \le r$ with $a > 0$, $b_g \ge 0$,
   $d_0 > 0$, $c_g \ge 0$, $|G(\beta_0, m_0)| \le E_\kappa$, $|F(\beta_0, m_0)| \le E_F$,
   $a s > E_\kappa + b_g r$, $\mu = d_0 - b_g c_g / a > 0$, and
   $\mu r > E_F + c_g E_\kappa / a$ (`majorana_single_mass_shooting.md` lines 44-60):
   - $G(\beta_0 - s, m) < 0 < G(\beta_0 + s, m)$ for every $|m - m_0| \le r$,
     any fixed-$m$ root of $G$ in $[\beta_0 - s, \beta_0 + s]$ is unique, and any
     implicit section $G(\beta(m), m) = 0$ satisfies $|\beta(m_0) - \beta_0| \le E_\kappa / a$,
     $|\beta(m_2) - \beta(m_1)| \le (b_g / a)|m_2 - m_1|$, and $|\beta(m) - \beta_0| < s$;
   - pointwise, $G_\beta \ge a$, $|G_m| \le b_g$, $F_m \ge d_0$, $|F_\beta| \le c_g$
     imply $|-G_m / G_\beta| \le b_g / a$ and $F_m - F_\beta G_m / G_\beta \ge \mu > 0$;
   - along the implicit section, $F(\beta(m_2), m_2) - F(\beta(m_1), m_1) \ge \mu(m_2 - m_1)$,
     $F(\beta(m_0 - r), m_0 - r) < 0 < F(\beta(m_0 + r), m_0 + r)$, any section
     root $m_*$ is unique and satisfies $|m_* - m_0| \le R_{\mathrm{tube}} < r$
     for $R_{\mathrm{tube}} = (E_F + c_g E_\kappa / a)/\mu$, and `two_knob_shooting_sharp_fixture`
     verifies exact saturation $|m_*| = R_{\mathrm{tube}} = 17/220 < 1/8$ at
     $(x_*, m_*) = (9/110, -17/220)$ with $A_* = 1362/1381 \ne 1$ as well as the
     constant-sign section $3/10 > 0$ of $m + 4 x + 1/20$.

4. **Three-knob $(b_s, z_s, \mu_s)$ backward shooting and Banach contraction (`three_knob_fixed_point_iff_rec`, `three_knob_running_telescope`, `relevant_mass_geom_weight_bound`, `three_knob_unit_box_self_map`, `three_knob_contraction_unique`).**
   At arbitrary finite depth $N \in \mathbb{N}$ (companion `PR #268` at `91029a50`,
   `su2_same_history_three_knob.md` Sections 2-3, lines 21-59):
   - a sequence $(b_s, z_s, \mu_s)_{s \le N}$ is a fixed point of Eq. (1) if and
     only if $(b_0 - \bar b_0, z_0 - \bar z_0, \mu_0 - \bar\mu_0) = (e_b, e_z, e_\mu)$
     and all three single-step backward RG recursions hold for $0 \le s < N$,
     yielding the endpoint running telescope
     $b_{s+k} - b_s = -\sum_{j=s}^{s+k-1} u_{g,j} - \sum_{j=s}^{s+k-1} u_{f,j} + \sum_{j=s}^{s+k-1} \Delta_j$;
   - when $a_u \ge a_* > 1$, $0 < A_{0:s}^{-1} \le 1$,
     $\sum_{j < s} A_{j:s}^{-1} \le 1 / (a_* - 1)$, and for constant mass radius
     $R > 0$ and $0 \le d^\mu_j \le D$,
     $R^{-1}\sum_{j < s} A_{j:s}^{-1} d^\mu_j \le D / [R(a_* - 1)]$;
   - when scaled reference displacements are $\le 1/8$ and
     $Q = \max(Q_b, Q_z, Q_\mu) \le 1/4$ (Eq. (2)), `three_knob_unit_box_self_map`
     proves from per-step supremum bounds (`hSupErr`) that the shooting operator
     maps the scaled unit box into its $3/8$-subbox ($1/8 + 1/4 = 3/8 \le 1$);
     `three_knob_contraction_unique` proves from per-step Lipschitz bounds
     $|\Delta(x)_j - \Delta(y)_j| \le d^b_j \operatorname{dist}(x, y)$ (and
     likewise for $\Xi, \Gamma$, `hLipErr`; the complex-disk Cauchy step from
     supremum to Lipschitz bounds is external to `QRat`) that
     $\operatorname{dist}(\mathcal{F}(x), \mathcal{F}(y)) \le Q\,\operatorname{dist}(x, y)$,
     $\operatorname{dist}(\mathcal{F}^t(x_0), x_{\mathrm{fix}}) \le Q^t \operatorname{dist}(x_0, x_{\mathrm{fix}})$,
     and fixed points in the unit box are unique.

## Reproduction

```sh
cd lean
lean -t 0 NovemberMassShooting.lean
```

Every audited theorem reports `[propext, Quot.sound]`.
