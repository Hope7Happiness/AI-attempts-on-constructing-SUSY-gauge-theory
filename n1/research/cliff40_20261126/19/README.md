# Cliff40 19: Complete Normalized Physical-Source Integrability (`C14` / `C18` Conditional Bridge)

## Packet Metadata

- **Task ID / GitHub Issue**: `cliff40-19` / Issue `#153` (`NOVEMBER-CONSTRUCTION-PRIORITY.md` Workstream 3: Physical sources and signed normalization, frozen gates `C14` and `C18`)
- **Human Operator**: `Li Botao`
- **AI System**: `Google Antigravity (Gemini)`
- **Branch**: `work/153-november-normalized-source-integrability`
- **Base Commit SHA**: `2bc49aaff6fcbe8e9540c05a3938772989327073` (`origin/main`)
- **File Scope**: `n1/research/cliff40_20261126/19/`
- **Score Discipline**: `score_change_requested = false`; canonical route scores (`25/40`, `26/40`, `40/40`) remain unchanged per `AGENTS.md`.

## Executive Summary

This packet proves the **conditional physical-resolution normalized source integrability theorem** for untwisted 4D $\mathcal{N}=1$ $SU(2)$ Wilson-Majorana lattice gauge theory across arbitrary RG refinement depths $N \ge 1$, bridging the multiscale local source-radius transport interface (`H-11`, matching `cliff40-11` / Issue `#145`) and the terminal antiperiodic signed-Pfaffian denominator interface (`H-18`, matching `cliff40-18` / Issue `#152`, `n1/research/cliff40_20261126/18/README.md` and `18/terminal_normalization.md`).

1. **Exact Extensive Scalar Cancellation (`Theorem 1`, `NC1`)**: Proves that the fine Berezin orientation $\operatorname{Pf}(C_N)$ and all extensive multiscale blocking factors ($L_k^{-6 V_{k-1}}$ such as $3^{-6 V_c}$, Gaussian rescalings $c_k^{6 V_k}$, gauge kernel normalizers, and vacuum free-energy shifts $\exp(\sum_{k=1}^N \Delta E_{0,k} V_k)$) cancel **algebraically and identically** between numerator and signed denominator before taking absolute values, eliminating any $\exp(+c V)$ scalar mismatch.
2. **Absence of Exponential-in-Volume Absolute-to-Signed Blowup (`Theorem 2`, `NC2`)**:
   - At fixed physical period $L_p$ (`Theorem 2A`), `H-11` (with multiplicative rescaled source-radius transport $r_{k-1} := e^{-\delta_{\mathrm{src},k}} r_k \implies r_0 \ge r_{\mathrm{phys}} e^{-\Delta_{\mathrm{src}}} =: r_{\mathrm{term}} > 0$) + `H-18` eliminate all fine-volume $V_N = L_p^4 \prod_{k=1}^N L_k^4$ growth, giving an $N$-independent normalized generating bound.
   - Across arbitrarily large physical periods $L_p \to \infty$ (`Theorem 2B`), combining `H-11` + `H-18` with either **conditional collar sign isolation (`H-Loc-A`)** (with nonnegative boundary measure $d\mu_{\partial\mathcal{C}}(\Gamma) \ge 0$, raw-coordinate collar source norm, and combinatorial factor $m_{\mathrm{even}}!\, e^{+\Delta_{\mathrm{src}}|\mathcal{W}|}$) or **November four-axis reflection doubling + coarse-volume pressure floor (`H-Loc-B`)** (`critical_pressure_transfer.md` Eqs. (14)-(19), (22)-(24) with integrated full-density upper budget $U_{N,p}$, `Smokestack.lean:71-160` `twiceCash` / `brush` / `homestead` for Grassmann-even local marks, and `graded_pair_transfer.md` `L97-99` separating-plane transfer for separated equal-parity odd pairs) yields strictly $L_p$-independent physical-resolution bounds even when the naive global ratio $|\mathcal{Z}| / |\mathcal{Z}_{\mathrm{signed}}| \sim e^{+\alpha V_0}$ blows up exponentially.
3. **Complete Graded Source Hierarchy, Near-Zero / Holonomy Saturation & Collisions (`Theorem 3`, `NC3`)**: Retains all four spinors, three adjoint colors, Wilson plaquettes/loops, odd Majorana spinors, gluino bilinears, supercurrent/stress rows, repeated-insertion coincident Schur contacts $F_{\mathrm{coll}} = \frac{1}{2}\sum_k (\eta_y^{(k)})^{\mathsf{T}} R_k \eta_y^{(k)}$ (`open_covariance_supplier.md` Eq. (11)), near-zero modes, and exact topological zero-mode saturation (such as the 8-zero-mode flat temporal Polyakov holonomy $U_0 = \exp(i\pi\sigma_3/(2 L_p))$ where $\operatorname{Pf}(C_0 D) = 0$) via inverse-free complementary Pfaffian minors (`0^0 = 1` at full saturation, zero $D^{-1}$ or $1/m_{\mathrm{fix}}$ factors, no scalar/heavy-mass substitution).
4. **Proved Non-Circular Single-Step Affine-Inhomogeneous Source Interface for `cliff40-15` (`Proposition 3`, `NC4`)**: Proves a standalone four-stage single-step ($k \to k-1$) source-contraction and affine-inhomogeneous norm-propagation theorem from level-$k$ hypotheses `H-01-step`, `H-04-step`, and conditional-gauge Ursell decay `H-10-step` (`10/README.md` Eqs. (1)-(4)), explicitly distinguishing canonically rescaled physical source-radius contraction $r_{\mathrm{src},k-1} := e^{-\delta_{\mathrm{src},k}} r_{\mathrm{src},k} \in (0, r_{\mathrm{src},k})$ from raw fine-leg translation (`open_covariance_supplier.md` Eq. (28)) and bounding possible nonzero Gaussian-Schur + conditional-variance generation at $W_k \equiv 0$ by the positive envelope $\Delta\varepsilon_{\mathrm{gen},k} > 0$, consumable directly by `cliff40-15` (`Issue #149`) without circularly assuming `cliff40-17` (`Issue #151`).

Integration correction, 12 December 2026: the positive envelope permits zero for particular inputs. The explicit finite witness proves possible generation. This clarification supersedes universal nonvanishing language in the original pull request description and historical scope review.

## Conditional Dependency & Interface Table

| Interface / Hypothesis | Upstream / Downstream Task | Exact Role & Boundary |
| :--- | :--- | :--- |
| **`H-11` (Assumed Input)** | `cliff40-11` (`Issue #145`) | Supplies multiscale source-independent scalar telescoping $Z_{N,p}^{\mathrm{raw}}(\eta) = \operatorname{Pf}(C_N) e^{v_{N,p}} \widehat{Z}_{N,p}(\eta)$, multiplicative log-radius loss $r_{k-1} = e^{-\delta_{\mathrm{src},k}} r_k$ ($\sum_k \delta_{\mathrm{src},k} \le \Delta_{\mathrm{src}} \implies r_0 \ge r_{\mathrm{term}} > 0$), $R_0 > 0$, and terminal source envelope $M_p(r_{\mathrm{phys}})$ |
| **`H-18` (Assumed Input)** | `cliff40-18` (`Issue #152`, `18/`) | Supplies $N$-independent vacuum-subtracted signed denominator floor $|\widehat{Z}_{N,p}(0)| \ge c_p > 0$ (`18/terminal_normalization.md` Eq. (21), Eq. (33), or Eq. (39) (`L555-561`) under soul premise Eq. (38)) |
| **`H-Loc` (Assumed Input for $L_p \to \infty$)** | Workstream 1 / 3 (`#270`, `2bc49aaf`) | Supplies either conditional collar interface bound `(H-Loc-A)` ($d\mu_{\partial\mathcal{C}} \ge 0$, strong polymer-pinning interface) or 4-axis reflection + full-density pressure floor `(H-Loc-B)` ($U_{N,p}$, Grassmann-even `Smokestack.brush` + odd-pair `graded_pair_transfer.md` `L97-99`) removing $V_0 = L_p^4$ growth |
| **`Proposition 3` (Exported Output)** | Consumed by `cliff40-15` (`Issue #149`) | Proved single-step ($k \to k-1$) rescaled source-radius contraction $r_{\mathrm{src},k-1} = e^{-\delta_{\mathrm{src},k}} r_{\mathrm{src},k}$ and affine-inhomogeneous norm bound (positive generation envelope $\Delta\varepsilon_{\mathrm{gen},k} > 0$ at $W_k = 0$, without universal nonvanishing) from `H-01-step` + `H-04-step` + `H-10-step`, with **zero** `cliff40-17` or terminal step-0 dependency (`NC4`) |
| **Conditional `C14`/`C18` Bridge (Exported Output)** | Consumed by `cliff40-20` (`Issue #154`) | Ready to instantiate once `cliff40-16` and `cliff40-17` construct the actual tuned all-depth Wilson-Majorana history |

## Explicit Honest Non-Claims

- **Conditional bridge, not unconditional history existence**: This packet does **NOT** claim that the tuned all-depth interacting Wilson-Majorana RG history of `cliff40-16` / `cliff40-17` has already been constructed, nor does it prove unconditionally that `H-11`, `H-18`, `H-Loc`, or `H-10-step` hold on that still-open critical trajectory (actual same-witness instantiation belongs to `cliff40-20` / Issue `#154`).
- **No continuum / OS / supercharge claim**: Continuum limits (`D01`--`D12`), supercurrent restoration (`E01`--`E16`), and supercharge domains (`F01`--`F10`) are outside `cliff40-19`.
- **Canonical scores unchanged**: `score_change_requested = false`; official route scores remain `25/40`, `26/40`, `40/40`.

## Lean 4.19.0 Kernel Status & Zero-Float Verifier

- **`NormalizedSourceIntegrability.lean`**: Standalone pure-core **Lean 4.19.0** module verified with `~/.elan/bin/lean -t 0` (`19` public theorems + `1` rank definition, `0` `sorry`, **Zero Custom Axioms: standard Lean kernel axioms only** (`propext`, `Quot.sound`)).
- **`verify_normalized_source_integrability.py`**: 100% AST-audited zero-float (`int` and `fractions.Fraction` only) verifier checking multi-depth extensive cancellation (`N_RG = 1..4`), multi-volume coupled signed chains (`V in {5, 8, 12, 16, 24, 48}`), general-$\kappa_{\mathrm{press}}$ reflection doubling ($\kappa_{\mathrm{press}} \in \{2, 5\}$), 12-generator 8-zero-mode flat temporal holonomy saturation (`eps_z -> 0`), 10-generator Schur coincident collision contacts, an exact 10-generator single-step Schur + 2-state $\nu_V$ conditional-variance witness for `Proposition 3` (verifying $W_{k-1} \neq 0$ at $W_k = 0$ and the affine-inhomogeneous bound at $W_k \neq 0$), `Proposition 3` DAG acyclicity, and negative controls `NC1`--`NC4`.

Run from any working directory:

```bash
~/.elan/bin/lean -t 0 n1/research/cliff40_20261126/19/NormalizedSourceIntegrability.lean
python3 -I -B n1/research/cliff40_20261126/19/verify_normalized_source_integrability.py --json
```
