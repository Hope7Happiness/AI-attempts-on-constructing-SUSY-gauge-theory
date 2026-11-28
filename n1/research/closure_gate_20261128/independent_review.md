# Independent Mathematical and Scope Review of Closure Dependency Table, Two-Cutoff Comparison, and Budget Gate (`Issue #180`)

- **Date:** 28 November 2026 (`America/Los_Angeles`).
- **Task / Issue:** `closure-and-budget-gate`, [Issue #180](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/180) (interfacing `#149`, `#150`, `#151`, `#153`).
- **Route:** `wilson_majorana` (`main` base `1393f147044ca7e3357b55e805cbdd4beca172c6`).
- **Human operator:** Li Botao (`lbotao399-stack`).
- **Reviewed author:** Google Antigravity (`Gemini`, main research agent).
- **Reviewer:** Separate internal AI review subagent (Google Antigravity `Gemini`, read-only adversarial mathematical and scope audit subagent). **Explicit disclosure:** This is a distinct-context internal AI mathematical and scope review, **not** external human refereeing and **not** formal Lean proof verification.
- **Reviewed scientific commit:** `43e17f6da4495fdb2dfa1904a00677b6307eeefc` (following Round-1 adversarial `REVISE` on `171eb38f9083784f1c9eac2771b43b2aaa4435ba`).
- **Decision:** **`ACCEPT`** at the stated scope (`score_change_requested = false`, zero milestone credit awarded).

---

## 1. Frozen Reviewed Artifacts

All paths below are relative to `n1/research/closure_gate_20261128/` at commit `43e17f6da4495fdb2dfa1904a00677b6307eeefc`:

| File | Bytes | Git Blob SHA-1 | SHA-256 |
|---|---:|---|---|
| [single_step_and_two_cutoff_closure.md](single_step_and_two_cutoff_closure.md) | 20,276 | `28cee546305a8ba48c112f5002d0123ba99096cf` | `465155c4c7c41611e0b224fe8cdff7099bbd68fd1e59f66f4b823b57ee8a4bc5` |
| [verify_closure_and_budget_gate.py](verify_closure_and_budget_gate.py) | 15,485 | `439efcaffeb597a85230cf68d315721fcfc16cf9` | `994786a3dd5590cdcbba05193275a9fd1f6502da12153f2e94828b271fa92948` |
| [budget_gate_example.json](budget_gate_example.json) | 1,157 | `c9df5999d43dc6122de2e34898f6f6fd5eedf480` | `ac5ea339bd240dcd3f31c6e7ff1555b9d425b355940d10694a65b1e8b2fd857c` |
| [exact_certificate.json](exact_certificate.json) | 1,629 | `6e1463c8cb68989b5e321a36cca9a8eecfa9dd28` | `7a14af35c1d25c689d2a155cd4a69acf7847c25ec36c7227b8bdbc2303d2e22e` |
| [source_registry.json](source_registry.json) | 2,038 | `3f60ecea9313ec7d396382835e6c42a679cc10e0` | `0f37583694b4dbcb89279b5beebce3385fbaec3205e3f0c5bc23f20ec738db74` |
| [README.md](README.md) | 2,792 | `83f856f10217747921d3a19854733e60c4bc95af` | `36c506518f57ff38bd6c7d4e851af1d4e16b1a8ee1d2baaaec09e90c0c182b4c` |

All 5 upstream source pins in [source_registry.json](source_registry.json) (including [catalog.md](../../milestones/catalog.md) at `d2a6927ba4f102cfe3b3c1ca5ecd786b27b08886`) were independently verified against repository history.

---

## 2. Two-Round Adversarial Audit Trail

In Round 1 (on `171eb38f9083784f1c9eac2771b43b2aaa4435ba`), I issued a `REVISE` decision identifying four algebraic and scaling issues:
1. **Cubic $c_p^{-3}$ denominator sensitivity in connected two-point differences:** Expanding $(N'_1/Z')(N'_2/Z') - (N_1/Z)(N_2/Z)$ produces $(Z'-Z)$ terms with denominators $Z(Z')^2$ and $Z^2 Z'$, so $\Delta_N^{\mathrm{tune}}$ and $\Delta_N^{\mathrm{bulk}}$ (where $Z' \ne Z$) require $c_p^{-3}$ rather than $c_p^{-2}$ (with $c_p \in (0,1]$ capped so $c_p^{-1} \le c_p^{-2} \le c_p^{-3}$), whereas $\Delta_N^{\mathrm{src/contact}}$ holds $Z' = Z$ and scales as $c_p^{-2}$.
2. **Extensive one-point UV divergence & observable renormalization in `(TC-1)`–`(TC-2)`:** Because $\langle 1 - \frac{1}{2}\operatorname{tr}_2 U_{x,\mu\nu}\rangle_{\theta_N} = \frac{3}{4\beta_N} + O(\beta_N^{-2}) \ne 0$, an unsubtracted one-point sum over $|\Lambda_{N,p}| = L_p^4 3^{4N}$ fine sites grows as $O(3^{4N}/\beta_N)$ unless $(U,\psi)$-independent scalar source cumulants $s_1 c_{N,1} + s_2 c_{N,2} + s_1 s_2 c_{N,12}$ are extracted into the vacuum prefactor at each RG step; likewise $\mathcal{O}_N(f_r;U)$ requires the $\beta_N Z_{F^2}(\beta_N)$ scaling (`D01` / `D06-Observables` §3) to avoid collapsing as $O(\beta_N^{-2})$.
3. **Cross-feedback matrix sign and small-gain threshold in `NC1-CrossFeedback`:** Distinguishing the single-step Picard matrix $T = \bigl(\begin{smallmatrix}0 & -\frac{1}{2}c_{12}\\ c_{21} & \frac{3}{4}\end{smallmatrix}\bigr)$ ($\rho(T) \ge 1 \iff -c_{12}c_{21} \ge \frac{1}{2}$ or $c_{12}c_{21} \ge 2$) from the multistep positive majorant $\widehat{T}_+ = \bigl(\begin{smallmatrix}1/2 & \frac{1}{2}|c_{12}|\\ |c_{21}| & 3/4\end{smallmatrix}\bigr)$ ($\det(I - \widehat{T}_+) \le 0 \iff |c_{12}c_{21}| \ge \frac{1}{4}$).
4. **Verifier/receipt alignment:** Renaming the $k=10$ jump key from `"sixth_step_jump"` to `"nc2_near_zero_denominator_tenth_step_jump"` and enforcing `denominator_lower_bound > 0` on all non-diagnostic receipts (`NC3d`).

Commit `43e17f6da4495fdb2dfa1904a00677b6307eeefc` resolves all four items completely and accurately.

---

## 3. Independent Mathematical Verification

### 3.1 Section 1: Single-Step Table `S1`–`S8` and `NC1-CrossFeedback`
- **Common regulator & domain discipline:** Rows `S1`–`S8` operate on one fixed compact $\mathrm{SU}(2)$ Wilson–Majorana model on $\Lambda_{N,p} = (\mathbb{Z}/L_p 3^N\mathbb{Z})^4$ with antiperiodic temporal seam, normalized October gauge kernel $K^{\mathrm{g}}_{\beta_k}$, ratio-$3$ centred Majorana kernel $K^{\mathrm{f}}$ (with $\chi = \sqrt{3}\,\chi'$ and constant Berezin Jacobian $3^{6|\Lambda_{k-1}|}$ absorbed into $\mathrm{e}^{\mathrm{vac}_{k-1}|\Lambda_{k-1}|}$), and candidate domain $\mathcal{D}_k$. Proved results (`S1` conditional on `S3`/`S5`; `S2` on admitted histories), finite-lattice certificates (`#160`, `N=36,42` intervals in `#166`), and open obligations (`S3`–`S8`) are strictly separated without cross-kernel conflation.
- **Exact cross-feedback algebra:**
  1. For $T = \bigl(\begin{smallmatrix}0 & -\frac{1}{2}c_{12}\\ c_{21} & \frac{3}{4}\end{smallmatrix}\bigr)$, $P(\lambda) = \lambda^2 - \frac{3}{4}\lambda + \frac{1}{2}c_{12}c_{21}$ satisfies $\rho(T) \ge 1$ over $\mathbb{R}$ if and only if $-c_{12}c_{21} \ge \frac{1}{2}$ (real root $\ge 1$) or $c_{12}c_{21} \ge 2$ (complex conjugate modulus $\ge 1$). At $c_{12} = -1, c_{21} = 1$, $P(1) = -\frac{1}{4} < 0 < P(\frac{5}{4}) = +\frac{1}{8}$, certifying $\lambda_+ = \frac{3+\sqrt{41}}{8} \in (1, \frac{5}{4})$, with $T^8(1,1)^{\mathsf T} = (\frac{69023}{32768}, \frac{324421}{65536})^{\mathsf T}$.
  2. For the multistep Perron–Frobenius majorant $\widehat{T}_+ = \bigl(\begin{smallmatrix}1/2 & \frac{1}{2}|c_{12}|\\ |c_{21}| & 3/4\end{smallmatrix}\bigr)$, $\det(I - \widehat{T}_+) = \frac{1}{8} - \frac{1}{2}|c_{12}c_{21}| \le 0 \iff |c_{12}c_{21}| \ge \frac{1}{4}$, evaluating to $-\frac{3}{8} < 0$ at $c_{12} = c_{21} = 1$.

### 3.2 Section 2: Exact Two-Cutoff Decomposition `(TC-1)`–`(TC-4)` and First Missing Estimates
- **Scalar-cumulant cancellation & even-Grassmann core integrals `(TC-2)`:** Extracting $\mathrm{vac}_{N,0}|\Lambda_0| + s_1 c_{N,1}(f_1) + s_2 c_{N,2}(f_2) + s_1 s_2 c_{N,12}(f) + O(s^3)$ into the $(V_0,\chi_0)$-independent prefactor ensures that $\mathrm{vac}_{N,0}|\Lambda_0| + s_1 c_{N,1} + s_2 c_{N,2}$ vanishes identically under $\frac{\partial^2}{\partial s_1\partial s_2}\big|_{s=0}\log Z_{N,p}$, while $\mathrm{e}^{\mathrm{vac}_{N,0}|\Lambda_0|}$ cancels in every ratio. Because $\mathcal{O}_N(f_r;U)$ is gauge-invariant and bosonic, $\widetilde{\mathcal{J}}_{N,0}^{(1)}(f_1)$ and $\widetilde{\mathcal{J}}_{N,0}^{(2)}(f_2)$ lie in $\mathcal{G}^{\mathrm{even}}(\chi_0)$ and commute, so $\mathcal{N}_{N,2}(f)$ in `(TC-2)` has no Grassmann permutation sign ambiguity.
- **Exact 5-term connected-ratio identity `(TC-4)` & $c_p^{-3}$ vs $c_p^{-2}$ exponents:** Direct algebraic expansion confirms
  \[
  \left(\frac{N'_{12}}{Z'} - \frac{N'_1 N'_2}{(Z')^2}\right) - \left(\frac{N_{12}}{Z} - \frac{N_1 N_2}{Z^2}\right)
  = \frac{N'_{12} - N_{12}}{Z'} - \frac{N_{12}}{Z}\frac{Z' - Z}{Z'}
  - \frac{(N'_1 - N_1)N'_2}{(Z')^2} - \frac{N_1(N'_2 - N_2)}{Z Z'}
  + \left(\frac{N_1 N'_2}{Z (Z')^2} + \frac{N_1 N_2}{Z^2 Z'}\right)(Z' - Z).
  \]
  With $c_p := \min(1, \inf_{N\ge N_0}|Z_{\mathrm{red},N}^{(0)}|) \in (0,1]$, sub-steps (i) $\Delta_N^{\mathrm{tune}}$ and (ii) $\Delta_N^{\mathrm{bulk}}$ vary $Z_{\mathrm{red}}^{(0)}$ ($Z' \ne Z$) and are controlled with **$c_p^{-3}$** (confirmed by the rational witness $c_p = \frac{1}{10}, \varepsilon = \frac{1}{1000}$, giving $(S'-S)/\varepsilon = \frac{20100000}{10201} \approx 1970.395 \to \frac{2}{c_p^3} = 2000$ as $\varepsilon \to 0$), whereas sub-step (iii) $\Delta_N^{\mathrm{src/contact}}$ holds $(\beta_0,\mu_0,z_0;\widetilde{\rho}_0,\Phi_0^{\mathrm{irr}})$ fixed ($Z' = Z$, so $Z' - Z = 0$) and is controlled with **$c_p^{-2}$** plus $|c_{N+1,12}(f) - c_{N,12}(f)|$.
- **`NC2-NearZeroDenominator` & first missing estimates:** With $N_k = 3^{-k}$ and $Z_k = 4^{-k}$, $|N_{k+1}-N_k| = 2\cdot 3^{-k-1} < 3^{-k}$ and $|Z_{k+1}-Z_k| = 3\cdot 4^{-k-1} < 3^{-k}$, yet $|N_{k+1}/Z_{k+1} - N_k/Z_k| = \frac{4^k}{3^{k+1}}$ grows strictly monotonically, reaching $\frac{4^{10}}{3^{11}} = \frac{1048576}{177147} > 5$ at $k = 10$. Pinpointing `Gap G1` (`#142` + `#138` $\to$ `#149`) and companion `Gap G2` (`#121`/`#153`) accurately reflects the critical path.

### 3.3 Section 3: Budget-Gate Validator & Negative Controls `NC3a`–`NC3d`
`validate_budget_receipt` in [verify_closure_and_budget_gate.py](verify_closure_and_budget_gate.py) enforces exact non-negative `Fraction` parsing across all four error channels, `denominator_lower_bound > 0` for all non-diagnostic receipts, `proved_margin > total_uncontrolled_error` for threshold closure, and zero `uncovered_domain_error` / `scale_mismatch_error` (plus absence of `"fixed period"` restrictions across `integration_domain`, `external_field_class`, and `common_units`) for cutoff-uniform continuum claims. All 4 invalid negative-control receipts (`NC3a`–`NC3d`) are rejected as required (noting the minor cosmetic text `3 negative-control` on docstring line 15 vs `4` asserted at line 255).

---

## 4. Independent Exact Replay

Executed read-only with bytecode generation disabled:

```sh
python3 -I -B n1/research/closure_gate_20261128/verify_closure_and_budget_gate.py --check
python3 -I -B n1/research/closure_gate_20261128/verify_closure_and_budget_gate.py --check-budget n1/research/closure_gate_20261128/budget_gate_example.json
```

Outputs (both exit code `0`, zero files modified):

```json
{"status": "PASS", "sources_verified": 5, "nc1_coupled_eigenvalue_interval": ["1", "5/4"], "nc2_tenth_step_jump": "1048576/177147", "nc3_rejected": 4}
```

```json
{
  "valid": true,
  "total_uncontrolled_error": "1/500000000",
  "safety_ratio_margin_over_error": "10000",
  "recommend_halt_precision_refinement": true
}
```

---

## 5. Scope Boundary

This packet delivers the architectural dependency table, exact adjacent-cutoff connected two-point decomposition `(TC-1)`–`(TC-4)`, first missing cutoff-uniform estimate specification (`Gap G1` + `Gap G2`), and machine-checked numerical budget gate required by `Issue #180`. It proves no open analytic bound in `S3`–`S8` (`#120`, `#121`, `#138`–`#153`), completes no milestone criterion (`B08`, `B09`, `C14`–`C18`, `D01`), and requests zero score change (`score_change_requested = false`).

**Signed:** Separate internal AI review subagent (`Gemini` read-only mathematical & scope reviewer), operating under Li Botao (`lbotao399-stack`), 28 November 2026.
