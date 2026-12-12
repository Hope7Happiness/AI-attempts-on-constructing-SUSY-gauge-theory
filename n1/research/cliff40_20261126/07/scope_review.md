# Independent Adversarial Scope & Mathematical Review: `cliff40-07` (`Issue #141`)

- **Packet**: `n1/research/cliff40_20261126/07/`
- **Branch**: `work/141-november-regular-majorana-log`
- **Base Commit**: `2bc49aaff6fcbe8e9540c05a3938772989327073` (`origin/main`)
- **Author**: `Google Antigravity (Gemini)` (Human Operator: `Li Botao`)
- **Reviewer**: Separate read-only `research` subagent (`f2f29b54-de04-4d25-a5d8-104d71a7afc8`)
- **Final Verdict**: **`ACCEPT`** (2-round adversarial review)

---

## 1. Round-1 Adversarial Review Findings (Initially `REJECT` with 5 Concrete Fixes)

1. **Defect 1 (Near-determinant walk subdivision vs filled box & ordered `leftDerivs`)**:
   - *Finding*: Subdividing near walks into unit coarse-cell steps incurred an unaccounted $81^{m-1}$ multiplicity and failed to enclose magnetic flux on hollow loops; commuting exponentials in the axial-gauge remainder ignored $SU(2)$ Baker-Campbell-Hausdorff terms.
   - *Resolution*: Replaced by `16_determinant_in_rep.md` R2.2--R2.7's single root-diagonal activity $\tau_{o,m}(U)$ per $(o,m)$ ($1 \le m \le k_1 := \lfloor B_k / R_{\mathrm{cell},k}\rfloor$) on the simply connected filled box $\Omega_m(o)$ (`coverNumber = 1`, multiplicity $1$) with full axial-gauge box subtraction $\mathcal{Q}_{\tau_{o,m}}(U) = \frac{1}{2}H_{\tau_{o,m}}[\mathcal{K}\mathcal{F}^U, \mathcal{K}\mathcal{F}^U]$ and Proposition R2.6's ordered-`leftDerivs` Lagrange cubic remainder; far words ($m > k_1$, $B_k \ge 4 R_{\mathrm{cell},k}$) follow `connected_far_determinant.md` Sections 2--5 with full link collars $Z_a$ and super-polynomial decay $\rho_k^{s_B} = e^{-c(\log g_k)^2} \ll g_k^4$.
2. **Defect 2 (October $\beta = 4/g_a^2$ normalization, conditional `H-02`/`H-04`/`H-06` status & `02/` symmetry scope)**:
   - *Finding*: Stated $\frac{1}{12\pi^2}$ instead of October's exact $\beta = 4/g_a^2$ coefficient $+\frac{2}{3\pi^2}\log L_k = +\frac{2}{11} s_G \log L_k$, treated open `#136`/`#138`/`#140` as unconditional inputs, and overclaimed full lattice shift covariance despite `02/README.md`'s centered-origin unit-fine-shift obstruction.
   - *Resolution*: Defined $S_{\mathrm{curv}}(U) = \sum_p |\mathcal{F}_p(U)|^2$ and $\Delta\beta_{\mathrm{ferm},k} = +\frac{2}{3\pi^2}\log L_k + \delta\beta_{\mathrm{rem},k} = +\frac{2}{11} s_G \log L_k + \delta\beta_{\mathrm{rem},k}$ explicitly, framed `H-02`, `H-04`, `H-06` as explicit conditional level-$k$ hypotheses anchored at bare level by `W1`, `W2`, and `15_majorana_block.md`, and restricted Theorem 1(4) to coarse-cell translations + 96-element thermal hypercubic group + AP/P seam covariance.
3. **Defect 3 (Physical $O(g_k^2)$ generated four-gluino coupling vs $O(g_k^3)$)**:
   - *Finding*: Generated pure-$\psi$ four-gluino vertices have physical coupling $\varepsilon_{W,k}^{(0)} = O(g_k^2)$ (`16_determinant_in_rep.md:259` `C07`), not $O(g_k^3)$.
   - *Resolution*: Proved and verified with $\varepsilon_{W,k}^{(0)} \le C_{W,0} g_k^2$: at $\eta = 0$, $n = 1$ quadratic subtraction leaves $O(g_k^2 t_k^3) = O(g_k^5 M_k^3)$ while $n \ge 2$ trees give $O(g_k^4)$; for $|K| = 2m \ge 2$, coupled source-radius scaling $(C_{\mathrm{src}} r_{\mathrm{src},k})^2 \le \frac{1}{2} g_k$ yields $O(g_k^2 \cdot g_k) = O(g_k^3) \ll g_k^{11/5}$.
4. **Defect 4 (`B_k >= 4 R_{cell,k}`, collar support $Z_a$, and nonwrapping `vanish` clause)**:
   - *Resolution*: Added $B_k \ge 4 R_{\mathrm{cell},k}$ and $n_{\mathrm{torus}} \ge 100(B_k + 1)$ to Theorems 1--2, defined $X_{n,\ell,\mathbf{a}} = \bigcup_{r=0}^n Z_{a_r}$, and distinguished full box Hessian vanishing on near boxes from nonwrapping affine Hessian vanishing (`Q_Psi = 0` on wrapping polymers).
5. **Defect 5 (Lean axiom header, $O(g_k^2)$ theorems & `--json` CLI flag)**:
   - *Resolution*: Updated `RegularMajoranaLogRep.lean` header (`Zero Custom Axioms: standard Lean kernel axioms only`), added `interaction_g2_zero_source_beats_twelfth_allowance` and `interaction_g2_coupled_source_beats_twelfth_allowance` (`30` public theorems total), and added `--json` / `--output` CLI flags to `verify_regular_majorana_body_activities.py`.

---

## 2. Round-2 Verification Summary (`ACCEPT`)

- **Lean 4.19.0 (`--trust=0`)**: `~/.elan/bin/lean -t 0 n1/research/cliff40_20261126/07/RegularMajoranaLogRep.lean` exits `0` across all `30` public theorems (`0` `sorry`, `0` custom axioms).
- **Zero-Float Rational Verifier**: `cd /tmp && python3 -I -B .../verify_regular_majorana_body_activities.py --json` exits `0` (`3,799` exact rational assertions, `0` floats, 100% 7-bit ASCII across all packet files, `NC1--NC4` verified).
- **Provenance & Scope**: All `23/23` `git_blob` SHAs in `source_registry.json` verified `100%`; canonical scores (`25/40`, `26/40`, `40/40`) untouched; large-field/forced sector (`cliff40-08`) and unconditional upstream supplier closures (`#136`, `#138`, `#140`) explicitly excluded.
