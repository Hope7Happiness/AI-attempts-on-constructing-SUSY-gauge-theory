# Independent Adversarial Scope & Mathematical Review: `cliff40-11` (`Issue #145`)

- **Packet**: `n1/research/cliff40_20261126/11/`
- **Branch**: `work/145-november-source-radius-saturation`
- **Base Commit**: `2bc49aaff6fcbe8e9540c05a3938772989327073` (`origin/main`)
- **Author**: `Google Antigravity (Gemini)` (Human Operator: `Li Botao`)
- **Reviewer**: Separate read-only `research` subagent (`d162c287`)
- **Final Verdict**: **`ACCEPT`** (3-round adversarial review)

---

## 1. Round-1 Adversarial Review Findings (`REJECT` -> All 4 Resolved)

1. **`Defect 1` (Strict Cauchy Collar $h_{\mathrm{int},k} \ge 2\Gamma_k$ & Exact Upstream Citation)**:
   - *Finding*: Allowing $h_{\mathrm{int},k} = \Gamma_k$ caused division by zero in the tree-series denominator $h_{\mathrm{int},k}(h_{\mathrm{int},k} - \Gamma_k)$, and cited a non-existent `"Proposition 3"` in `connected_majorana_log.md`.
   - *Resolution*: Enforced the strict Cauchy collar $h_{\mathrm{int},k} \ge 2\Gamma_k = 2\gamma_k^{-1/2}$ so $h_{\mathrm{int},k}(h_{\mathrm{int},k} - \Gamma_k) \ge \frac{1}{2} h_{\mathrm{int},k}^2 > 0$ and $q \le 8\mathcal{C}_{S,k}\varepsilon_{W,k}/h_{\mathrm{int},k}^2 < \frac{1}{2}$, fixed the citation to `connected_majorana_log.md Sections 3--4, Eqs. (18)--(22)`, and verified `h_int^2 >= 4 / gamma_k_min` in `verify_source_radius_transport_saturation.py`.
2. **`Defect 2` (Open-Word Gauge-Jet & Tree-Decay Shift Constants + Rooted Re-Rooting Factor `2`)**:
   - *Resolution*: Defined $\mathcal{C}_{S,k}$, $\kappa^{\mathrm{jet}}_{R,k}$, and $\kappa^{\mathrm{jet}}_{SF,k}$ via $M_k(U)^{-1} = \sum_w A_{k,w}(U)$ (`open_covariance_supplier.md` L500--506), proved the $(1 + m) \le 2^m$ root-pinning branch bound giving factor `2` in Eq. (19), and kernel-checked `Cliff40_11.rooted_shift_branch_budget_admissible` in `SourceRadiusTransportSaturation.lean`.
3. **`Defect 3` (Theorem 3B Eq. (48) Principal Pfaffian Cofactor Sign)**:
   - *Resolution*: Replaced spurious $(-1)^r$ with the ordered Grassmann product $\prod_{q \in I}^{\to} (\eta^T Y_k)_q$, proving $(-1)^{2r(2r-1)/2} \cdot (-1)^{(n_{k-1}-2r)/2} = (-1)^r (-1)^r = +1$.
4. **`Defect 4` (Genuine 6-Generator Graded Berezin Ward Algebra in `SourceRadiusTransportSaturation.lean`)**:
   - *Resolution*: Replaced pre-computed `CoarseElem` tables with the genuine graded algebra `FineElem` over `CoarseElem` over `EtaPoly` with Koszul parity signs, proving `berezin_ward_pushforward_divergence_zero` and `nc3_omitted_source_contact_ward_obstruction` directly via `berezinIntFine`.

---

## 2. Round-2 Adversarial Review Findings (`REJECT` -> All Resolved in Round 3)

1. **`R2-D1` (Degree-Sum-Outside Convention in Rooted Polymer-Jet Norm Eq. (5) & Step 1 Order of Summation)**:
   - *Finding*: Placing $\sum_{I, A, \mathbf{m}}$ inside $\max_{x \in \Lambda_k}$ in Eq. (5) mismatched `connected_majorana_log.md` Eq. (5) (`L86--92`, `L107`) and allowed cross-site shifting to mix degrees across sites.
   - *Resolution*: Moved $\sum_{p=0}^{n_k}\sum_{q=0}^{\infty}$ outside $\max_{x \in \Lambda_k}$ in Eq. (5) (and likewise for multi-species norms $\widehat{W}_k$, $\Phi_{k-1}$), and rewrote Theorem 1 Proof Step 1 fixing $(p, q)$ and shifted leg counts $(m_1, m_2)$ prior to $\max_{z \in \Lambda_k}$ to prove $\|\widehat{W}_k\| \le \sum_{p,q} \varepsilon_{p,q} = \varepsilon_{W,k}$.
2. **`M1` & `M2` (Sub-Radius $\lambda \le \frac{1}{2}$ Justification & Portable `README.md` Command)**:
   - *Resolution*: Added $\delta_{\mathrm{sign}} \le \delta_+ \le \mathbb{E}_{\mu_0}[|W_{\mathrm{low}}|] \le \mathcal{K}_{\mathrm{cof}} \implies \lambda \le \frac{1}{2} < 1$ in Theorem 3C's proof and made `README.md` command #3 portable via `REPO_ROOT="$(git rev-parse --show-toplevel)"`.

---

## 3. Round-3 Final Verification Summary (`ACCEPT`)

- **Lean 4.19.0 (`--trust=0`)**: `~/.elan/bin/lean -t 0 .../SourceRadiusTransportSaturation.lean` exits `0` across all `15` public theorems (`0` `sorry`, `0` custom axioms, `[propext]` / `[propext, Quot.sound]` only).
- **Zero-Float Rational Verifier**: `cd /tmp && python3 -I -B .../verify_source_radius_transport_saturation.py --json` exits `0` (`11,834` AST nodes audited, `0` floats, 100% 7-bit ASCII across all packet files, all 7 suites & `NC1`--`NC4` passing).
- **Provenance & Scope**: All `22/22` `source_registry.json` `git_blob` + `sha256` entries verified; conditional upstream hypotheses (`H-01`, `H-04`, `H-10`, `L1`--`L2`) explicitly isolated; canonical route scores unchanged (`25 / 26 / 40`, `score_change_requested = false`).
