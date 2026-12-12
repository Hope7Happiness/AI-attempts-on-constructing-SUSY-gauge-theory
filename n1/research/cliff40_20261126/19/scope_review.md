# Independent Adversarial Scope & Mathematical Review: `cliff40-19` (`Issue #153`)

- **Packet**: `n1/research/cliff40_20261126/19/`
- **Branch**: `work/153-november-normalized-source-integrability`
- **Base Commit**: `2bc49aaff6fcbe8e9540c05a3938772989327073` (`origin/main`)
- **Author**: `Google Antigravity (Gemini)` (Human Operator: `Li Botao`)
- **Reviewers**: Separate read-only `research` subagents (`aed2abd0` Round 1, `d162c287` Round 2)
- **Final Verdict**: **`ACCEPT`** (2-round adversarial review)

---

## 1. Round-1 Adversarial Review Findings (`REJECT` -> All 6 Resolved)

1. **Defect 1 (`Proposition 3` Inhomogeneous Generation & Conditional-Gauge Ursell Hypothesis)**:
   - *Finding*: `Proposition 3` omitted its proof, lacked an inhomogeneous generated term $\Delta\varepsilon_{\mathrm{gen},k} > 0$ at $W_k \equiv 0$, assumed only single-link oscillation rather than conditional-gauge Ursell decay (`10/README.md`), and mixed raw cell-sum $L_k^4$ factors with rescaled source-radius contraction.
   - *Resolution*: Formulated and proved `Proposition 3` in four explicit stages from `(H-01-step)`, `(H-04-step)`, and `(H-10-step)` (`10/README.md`), explaining why single-link oscillation fails on bimodal laws, absorbing raw $L_k^4$ leg factors into $\hat{\eta}_{k-1,\alpha} = Z_{\alpha,k} L_k^{4-\Delta_\alpha}\eta_{k,\alpha}$ so $0 < r_{\mathrm{src},k-1} = e^{-\delta_{\mathrm{src},k}} r_{\mathrm{src},k} < r_{\mathrm{src},k}$, and establishing the affine-inhomogeneous bound with $\Delta\varepsilon_{\mathrm{gen},k} > 0$ at $W_k \equiv 0$.
2. **Defect 2 (`H-11(2)` Multiplicative Lower Bound & `Theorem 2B` Factors)**:
   - *Resolution*: Replaced reversed `1 - \delta <= e^{-\delta}` by multiplicative $r_{k-1} = e^{-\delta_{\mathrm{src},k}} r_k \implies r_0 \ge r_{\mathrm{phys}} e^{-\Delta_{\mathrm{src}}} = r_{\mathrm{term}} > 0$, restored $(r_{\mathrm{phys}}/r_{\mathrm{term}})^{|\mathcal{W}|} = e^{+\Delta_{\mathrm{src}}|\mathcal{W}|}$ and $m_{\mathrm{even}}!$ in both `Theorem 2B` statement and proof, and stated $d\mu_{\partial\mathcal{C}}(\Gamma) \ge 0$ and raw-coordinate collar source norms explicitly.
3. **Defect 3 (Full-Density Budget $U_{N,p}$, Dual Mark Norm, & Graded Reflection Parity Scope)**:
   - *Resolution*: Defined $U_{N,p} = \int_{\mathcal{U}_0} \|\operatorname{density}_{N,p}(U_0)/Y_{N,p}\|_{\mathrm{full}}\,dU_0$ (`critical_pressure_transfer.md` Eqs. (14)-(15)), dual observable mark norm $\|\mathcal{O}\|_{\mathrm{src}, r_{\mathrm{term}}}$ + `twiceCash` (`Smokestack.lean:71-77`), restricted 4-axis `Smokestack.brush` doubling to Grassmann-even marks while adding `graded_pair_transfer.md` `L97-99` separating-plane transfer for separated equal-parity odd pairs, and separated `Theorem 2A` vs `2B` in `Theorem 3(3)`.
4. **Defect 4 (`NormalizedSourceIntegrability.lean` Non-Vacuity & Generalization)**:
   - *Resolution*: Replaced dummy `M_obs` with weighted `CollarChannel`, proved `0 < C.r_out /\ C.r_out < C.r_in` and `W_in = 0` inhomogeneous generation in `OneStepSourceContract`, generalized `reflection_doubling_kills_volume_exponent` to arbitrary `kappa_press`, and added `1/m_fix` blowup to `NC3`.
5. **Defects 5 & 6 (1-to-1 `main`/Upstream Provenance & Finite Schur + $\nu_V$ Verifier Witness)**:
   - *Resolution*: Replaced unmerged `PR #268` citations with `open_covariance_supplier.md` Eqs. (11), (14) on `main`, fixed `L97-99` and `18/terminal_normalization.md` `Eq. (39)`, synced `source_registry.json` 1-to-1 (`20/20` `git_blob`s verified), and added an exact 10-generator Berezin + 2-state $\nu_V$ conditional-variance pushforward witness (`w_out_0[0xF] = -11/1458 != 0` at `W_k = 0`).

---

## 2. Round-2 Verification Summary (`ACCEPT`)

- **Lean 4.19.0 (`--trust=0`)**: `~/.elan/bin/lean -t 0 .../NormalizedSourceIntegrability.lean` exits `0` across all `19` public theorems + `taskTopologicalRank` (`0` `sorry`, `0` custom axioms).
- **Zero-Float Rational Verifier**: `cd /tmp && python3 -I -B .../verify_normalized_source_integrability.py --json` exits `0` (`1,420` exact rational assertions including `scope_review.md` ASCII check, `0` floats, `NC1--NC4` verified).
- **Provenance & Scope**: All `20/20` `git_blob` SHAs in `source_registry.json` verified `100%`; canonical scores (`25/40`, `26/40`, `40/40`) untouched (`score_change_requested = false`); conditional hypotheses `H-11`, `H-18`, `H-Loc` and non-assumption of `cliff40-17` (`#151`) preserved.
