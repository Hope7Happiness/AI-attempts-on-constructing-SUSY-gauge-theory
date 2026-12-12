# X2a Connected Ward-Schur Slope, Ward-Sigma Contact Cancellation, and Root Sign Gate

**Input and scope.** This note accompanies [`ConnectedWardSchur.lean`](ConnectedWardSchur.lean)
(which imports [`NovemberMassShooting.lean`](NovemberMassShooting.lean)) and
kernel-checks the exact rational (`QRat`) determinant, connected cumulant,
Ward-$\Sigma$ contact, orthogonal current floor, and one-sided integrated sign
identities for Gate `X2a` of $\mathcal{N}=1$ $\mathrm{SU}(2)$ Wilson-Majorana
supersymmetric Yang-Mills:
- frozen physical zero-mean residual $R = 2\tau^{\mathrm{op}} - F c^{\mathrm{op}} - T d^{\mathrm{op}}$,
  exact $c^{\mathrm{op}}$ dropout at any numerator root $F = 0$, connected
  cumulant $C_{\mathrm{SW}}$ invariance under arbitrary scalar vacuum-mean
  subtraction without $|\mathrm{Pf}|$ or auxiliary reference ensembles, and
  invariance under common nonzero rescaling of signed weights
  (companion open-PR research notes `PR #268`, pinned at commit `91029a50`, not
  yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md` Section 1 Eq. (1), lines 7-28, 33](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md#L7-L33)
  and [`n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py` lines 46-49](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py#L46-L49));
- algebraic connected Ward-Schur derivative projection
  $F_m - \xi F_\beta = -C_{\mathrm{SW}}$ with identical annihilation of
  $(D_\xi T)\det(d, d) = 0$ and zero leftover $W$-derivative quotient terms
  (companion open-PR research notes `PR #268`, pinned at commit `91029a50`, not
  yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md` Section 1 Eq. (2), lines 29-34](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md#L29-L34)
  and [`n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py` lines 21-31](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py#L21-L31));
- Ward-$\Sigma$ $+c$ local scalar contact cancellation of the explicit $+1$ bare
  mass derivative in $F = m + \det(b, d)/W$, the explicit $+1$ wrong-contact
  contrast theorem, and the compact $0.8$-to-$1$ $B_*$ defect-projection gate
  (companion open-PR research notes `PR #268`, pinned at commit `91029a50`, not
  yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md` Sections 2-3, lines 35-45, 58-75](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md#L35-L75)
  and [`n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py` lines 33-39](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/ward_mass/verify_x2a_connected_ward_schur.py#L33-L39),
  with upstream marked-contact context in `proof/YM/Massive/Target/Calibration.lean:98-105, 167-171`
  at [`OpenAI-QCD-20261104` `53f81ca`](https://github.com/yang-mills-group/OpenAI-QCD-20261104/tree/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7)
  and `docs/mass-current-normalization.md:9-55` at
  [`yang-mills-group/QCD` commit `9b2971888b9d525431bdb398ae2cb3ac33bf28e5`](https://github.com/yang-mills-group/QCD/tree/9b2971888b9d525431bdb398ae2cb3ac33bf28e5));
- orthogonal current decomposition $T = 1 + (\|E\|^2 - \|B\|^2)/g + (c_1^{\mathrm{norm}}/g)F$,
  same-root floor $T \ge \eta > 0$ at $F = 0$, and the one-sided integrated
  endpoint sign gate $F(m_0 - r) < 0 < F(m_0 + r)$ from Eq. (3)
  (companion open-PR research note `PR #268`, pinned at commit `91029a50`, not
  yet merged into `main`:
  [`n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md` Section 3 Eq. (3), lines 49-56, 76-81](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/ward_mass/x2a_connected_ward_schur.md#L49-L81)).

All 8 public theorems are kernel-checked in Lean 4.19.0 (`6caaee842e94`, no
Mathlib dependency) with `--trust=0`, using `NovemberMassShooting.QRat` whose
division `qdiv a b hb` requires an explicit nonzeroness proof `Ne b 0`. These
algebraic and discrete-integration theorems do not establish the physical
lattice inequality $\det(\mathcal{D}_\xi B_*^{\mathrm{op}}, d) \le \frac{1}{5} W$,
the integrated covariance bound Eq. (3) on the interacting $\mathrm{SU}(2)$
Wilson-Majorana measure, or the spatial-electric dominance guard
$\|B\|^2 - \|E\|^2 \le (1 - \eta) g$, nor do they alter the fixed `B08` schedule
$\beta_N = 4 \log N$ or change any milestone score.

## Kernel-checked results

1. **Frozen physical zero-mean residual and signed-ensemble vacuum-mean invariance (`frozen_residual_zero_and_root`, `connected_cumulant_vac_invariance`).**
   - For $W = \det(c, d) > 0$, $F = 2\det(\tau, d)/W$, and $T = 2\det(c, \tau)/W$,
     the integrated frozen residual `frozenResidual F T c tau d = 2*tau - F*c - T*d`
     vanishes identically (`= (0, 0)`), and at any numerator root $F = 0$ the
     operator combination reduces identically to $2\tau^{\mathrm{op}} - T d^{\mathrm{op}}$
     with zero $c^{\mathrm{op}}$ contribution (`x2a_connected_ward_schur.md` lines 8-16).
   - Over any finite signed-weight configuration list `cfgs : List SignedConfig`
     (allowing arbitrary positive or negative signed weights $w_i \in \mathbb{Q}$
     without $|\mathrm{Pf}|$ replacement), the ensemble sum of $R^{\mathrm{op}}$
     is identically zero, subtracting $(\bar\Sigma - \xi \bar S_g)$ from
     $(\Sigma - \xi S_g)$ leaves the covariance insertion and $C_{\mathrm{SW}}$
     strictly unchanged, and multiplying all integrated vectors by any nonzero
     $r \ne 0$ ($W \mapsto r^2 W$) leaves $C_{\mathrm{SW}}$ invariant (lines 20-28, 33).

2. **Exact connected Ward-Schur derivative projection (`schur_slope_projection_identity`).**
   - Differentiating $2\tau = F c + T d$ along $D_\xi = \partial_m - \xi\partial_\beta$
     yields $2 D_\xi\tau = (D_\xi F) c + F (D_\xi c) + (D_\xi T) d + T (D_\xi d)$;
     projecting with $\det(-, d)$ annihilates $(D_\xi T)\det(d, d) = 0$ and gives
     $$\det\bigl(2 D_\xi\tau - F D_\xi c - T D_\xi d,\, d\bigr) = (D_\xi F) W, \qquad
       F_m - \xi F_\beta = -C_{\mathrm{SW}},$$
     under $e^{-S}$ sign convention $D_\xi X = -\mathcal{D}_\xi(X^{\mathrm{op}})$
     (`x2a_connected_ward_schur.md` Eq. (2), lines 29-34).
   - Unconditionally for all vectors $(c, \tau, d, D_c, D_\tau, D_d)$ with $W > 0$,
     the explicit quotient-rule derivative $2(D_P W - P D_W)/W^2$ equals
     $\det(2 D_\tau - F D_c - T D_d, d)/W$ by two-dimensional Plucker / Cramer
     cancellation (`verify_x2a_connected_ward_schur.py` lines 21-31).

3. **Ward-$\Sigma$ $+c$ local scalar contact cancellation, $+1$ contrast, and compact $0.8$-to-$1$ $B_*$ gate (`ward_sigma_contact_cancellation`, `ward_sigma_missing_contact_shift`, `ward_defect_compact_slope_gate`).**
   - Under $2\tau = d + m c + b$ and $X_m = -I_X$, differentiating with respect
     to $m$ gives $2(-I_\tau) = -I_d + c + m(-I_c) + (-I_b)$, forcing
     $$I_b = 2 I_\tau - I_d + c - m I_c.$$
     Substituting into $F_m = 1 + \bigl(\det(-I_b, d) + \det(b, -I_d) - u W_m\bigr)/W$
     cancels the explicit $+1$ bare mass slope against $-\det(c, d)/W = -1$ and
     yields (`x2a_connected_ward_schur.md` lines 37-44; `verify_x2a_connected_ward_schur.py` lines 33-37):
     $$F_m = -\frac{\det(2 I_\tau - F I_c - T I_d,\, d)}{W}, \qquad
       \left.F_m\right|_{F=0} = -\frac{\det(2 I_\tau - T I_d,\, d)}{W}.$$
   - `ward_sigma_missing_contact_shift` proves as an explicit contrast theorem
     that omitting the $+c$ local scalar contact (`I_b_wrong = 2 I_tau - I_d - m I_c`)
     shifts the slope by exact $+1$: $F_m^{\mathrm{wrong}} = F_m + 1$
     (line 45; `verify_x2a_connected_ward_schur.py` line 39).
   - `ward_defect_compact_slope_gate` proves under $2\tau = d + m c + b$ and $W > 0$,
     for $u = F - m = \det(b, d)/W$ and $v = T - 1 = \det(c, b)/W$:
     (i) identically $B_* = b - u c - v d = 0$;
     (ii) unconditionally for arbitrary derivative vectors $(D_c, D_b, D_d)$
     (using `cramer2_identity` on $b$ with $D_B = \det(D_b, d) + \det(b, D_d)$ and
     $D_W = \det(D_c, d) + \det(c, D_d)$), the explicit quotient-rule derivative
     of $1 + \det(b, d)/W$ satisfies
     $$1 + \frac{D_B W - \det(b, d)\, D_W}{W^2}
       = 1 + \frac{\det(D_b - u D_c - v D_d,\, d)}{W}
       = 1 - \frac{\det(\mathcal{D}_\xi B_*,\, d)}{W};$$
     and (iii) under the product-rule directional expansion of $D_b$ along
     $D_\xi = \partial_m - \xi\partial_\beta$,
     $F_m - \xi F_\beta = 1 - \det(\mathcal{D}_\xi B_*, d)/W$,
     $\det(\mathcal{D}_\xi B_*, d) \le \frac{1}{5} W \iff F_m - \xi F_\beta \ge \frac{4}{5}$,
     and $\det(\mathcal{D}_\xi B_*, d) \le 0 \iff F_m - \xi F_\beta \ge 1$
     (`x2a_connected_ward_schur.md` Eq. (4), lines 60-75).

4. **Same-root orthogonal current $T$ floor and one-sided integrated sign gate (`orthogonal_current_root_floor`, `one_sided_integrated_sign_gate`).**
   - For $T = 1 + (\|E\|^2 - \|B\|^2)/g + (c_1^{\mathrm{norm}}/g) F$ with $g > 0$
     and $\eta > 0$, $\|B\|^2 - \|E\|^2 \le (1 - \eta) g$ implies
     $1 + (\|E\|^2 - \|B\|^2)/g = 2\|E\|^2/g$ when $g = \|E\|^2 + \|B\|^2$,
     $T \ge \eta > 0$ ($T \ne 0$) at $F = 0$, and $T \ge \eta / 2 > 0$ across any
     tube $|F| \le \varepsilon_F$ with $|c_1^{\mathrm{norm}}|\varepsilon_F \le (\eta / 2) g$
     (`x2a_connected_ward_schur.md` lines 76-81).
   - If $F(m_0 + r) - F(m_0) \ge \mu r$, $F(m_0) - F(m_0 - r) \ge \mu r$, and
     $|F(m_0)| < \mu r$ ($r > 0$), then $F(m_0 - r) < 0 < F(m_0 + r)$ strictly.
     Across any finite partition of $[m_0 - r, m_0]$ and $[m_0, m_0 + r]$ where
     $\Delta F = \sum_i (-\Delta m_i\, c_{\mathrm{SW}, i})$, the one-sided
     average inequalities $\frac{1}{r}\sum_i \Delta m_i\, c_{\mathrm{SW}, i} \le -\mu$
     entail $F(m_0 - r) < 0 < F(m_0 + r)$ without pointwise monotonicity, certified
     on an explicit two-piece sign-changing witness $c_{\mathrm{SW}} = [-3, +1/2]$
     (`x2a_connected_ward_schur.md` Eq. (3), lines 49-56).

## Reproduction

```sh
cd lean
lean -t 0 -o NovemberMassShooting.olean NovemberMassShooting.lean
LEAN_PATH=. lean -t 0 ConnectedWardSchur.lean
```

Every audited theorem reports `[propext, Quot.sound]`.
