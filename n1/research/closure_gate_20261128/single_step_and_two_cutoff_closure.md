# Single-Step Closure Dependency Table, Two-Cutoff Cauchy Comparison, and Numerical Budget Gate (`#180`)

- **Issue:** [#180](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/180) (interfacing `#149` single-step assembly, `#150` trajectory/Ward matching, `#151` two-cutoff Cauchy summability, and `#153` level-$0$ denominator).
- **Route:** `wilson_majorana` (`main` base `1393f147044ca7e3357b55e805cbdd4beca172c6`; no milestone criterion or score change requested).
- **Human operator:** Li Botao (`lbotao399-stack`).
- **AI author:** Google Antigravity (`Gemini`, main research agent).
- **Separate reviewer:** Distinct internal AI review subagent (`independent_review.md`), explicitly labelled as an internal AI review, not external human refereeing or formal Lean verification.

---

## 1. One-Page Single-Step Closure Dependency Table (`#149` / `C15`)

### Fixed Common Object (No Switching Across Rows)
- **Regulator & Geometry:** Compact $\mathrm{SU}(2)$ Wilson plaquette weight $\mathrm{e}^{-\beta_N S_W(U)}$ + one adjoint Wilson–Majorana fermion $\frac{1}{2}\psi^{\mathsf T} C D_W(m_N; U)\psi$ on the thermal torus $\Lambda_{N,p} = (\mathbb{Z}/\ell_{N,p}\mathbb{Z})^4$, $\ell_{N,p} = L_p 3^N$ ($3 \mid L_p$, $L_p \ge 12$ fixed in physical reference units $L_{\mathrm{phys}} = L_p a_{\mathrm{ref}}$, fine spacing $a_N = a_{\mathrm{ref}} 3^{-N}$), periodic in space, antiperiodic on one temporal seam slice $\tau_c$.
- **Blocking Device & Normalization:** Exact normalized gauge kernel $K^{\mathrm{g}}_{\beta_k}(U,V) \ge 0$ ($\int K^{\mathrm{g}}_{\beta_k}(U,V)\,\mathrm{d}V = 1$) + ratio-$3$ centred Majorana kernel $K^{\mathrm{f}}(\chi,\psi;U)$ ($\int\mathrm{d}\chi\,K^{\mathrm{f}} = 1$, rescaled $\chi \mapsto \sqrt{3}\,\chi$), factoring $\mathcal{Z}_k(U,\psi; J) = \mathrm{e}^{\mathrm{vac}_k|\Lambda_k|}\,\widetilde{\rho}_k(U)\,\mathrm{e}^{-\frac{1}{2}\psi^{\mathsf T} C D_{\mu_k,z_k}(U)\psi - \Phi_k^{\mathrm{irr}}(U,\psi) + \mathcal{J}_k(U,\psi)}$ with unchanged fine partition $Z_{N,p} = \int\mathrm{d}U\int\mathrm{d}\psi\,\mathcal{Z}_N(U,\psi;0)$.
- **Candidate Inductive Domain $\mathcal{D}_k$ ($k \to k-1$):**
  \[
  \beta_k \ge \beta_{\min},\quad |\mu_k| \le \rho_k \le 2^{-18},\quad z_k \in [\tfrac{3}{4}, \tfrac{5}{4}],\quad
  \widetilde{\rho}_k \in \mathrm{Rep}(\beta_k, \hat{g}_k^{11/5}),\quad
  \|\Phi_k^{\mathrm{irr}}\|_{h_k,\alpha_k;\mathrm{jet}} \le \delta_k^{\mathrm{F}},\quad
  \|\mathcal{J}_k\|_{h_k,\alpha_k;\mathrm{src}} \le \eta_k^{\mathrm{src}}.
  \]

| # | Single-Step Component ($k \to k-1$ on the Same Object Above) | Input Consumed | Output Required to Re-Enter $\mathcal{D}_{k-1}$ | Status (`已证` / `有限证书` / `未证`) | Primary Gap / Responsible Issue |
|---|---|---|---|---|---|
| **S1** | Exact body/soul factorization, $\mathcal{J}$-reality, & finite-volume kernel positivity | $\mathcal{Z}_k \in \mathcal{J}$, $\widetilde{\rho}_k > 0$, $(\Gamma_k), (S'_k)$ | $\mathcal{Z}_{k-1} \in \mathcal{J}$, $\widetilde{\rho}_{k-1} > 0$, $\flat E_{k-1} = 1$ | **已证 (Proved)** (`W1` `#129`, `W5` on `main`, Gemini cross-family confirmed) | Conditional on **S3** (localized $(\Gamma_k)$) & **S5** ($(S'_k)$). |
| **S2** | Covariant reference $D_{\mu,z}(V)$ & flat/admitted-curved irrelevant bilinear contraction | $\|\mu_k\| \le 2^{-18}$, $z_k \in [\frac{1}{2},2]$, gapped curved history | $\mu'_{k-1} = 3\mu_k + \Delta\mu_k$, $O(3^{-j/2})$ decay in $\|\cdot\|_{\mathrm{op},\alpha_{\mathrm{out}}}$ | **已证 on admitted histories** (`W4` `#128`, `Bridge` on `main`, `Cliff40 03` `#156`, `Cliff40 05` `#177`) | Does **not** integrate over $\nu_V(\mathrm{d}U)$ or supply gauge-jet derivatives (**S3**, **S4**). |
| **S3** | **Localized effective fermion gap $(\Gamma_k)$ under $\nu_V(\mathrm{d}U)$** | $\widetilde{\rho}_k \in \mathrm{Rep}$, $\|\mu_k\| \le \rho_k$ | Aligned blocks gapped ($\ge \gamma_*/2$); misaligned/large-field blocks absorbed as polymer activities without inversion blowup | **未证 (OPEN)** *(pointwise all-$U$ gap at $m<0$ refuted by 8 zero modes in `#167`; bare small-collar checks in `#160` are **有限证书**)* | **FIRST BLOCKING GAP:** `#142` (`Cliff40 08`) + `#138` (`Cliff40 04`) $\to$ `Frontier C1`. |
| **S4** | Small-field body $\log f_k$ in October `Rep` + thermal hypercubic covariance | **S3** + ordered gauge-jet bounds on $(C M_k)^{-1}$ | $\log f_k = \delta\mathrm{vac}_k|\Lambda_k| - \delta\beta_k S_W(V) + A_k^{\mathrm{reg}}(V)$ within `allowance` $\hat{g}_{k-1}^{11/5}$ | **未证 (OPEN)** *(step-1 canonical 81-path domain in `#173` uses a different kernel; `N16` perturbative guide only)* | `#138` (`Cliff40 04`), `#140` (`Cliff40 06`), `#141` (`Cliff40 07` / `W3`). |
| **S5** | Connected soul & conditional gauge cluster step $\Phi_{k-1} = -\log\int\nu_V(\mathrm{d}U) R_k(U,\chi)$ | `W5` BKAR fermion log (proved for fixed $U$) + $\nu_V(\mathrm{d}U)$ cluster decay | $\|\Phi_{k-1}^{\mathrm{irr}}\|_{h_{k-1},\alpha_{k-1};\mathrm{jet}} \le \theta_{\mathrm{irr}}\delta_k^{\mathrm{F}} + C_{\mathrm{drive}}\hat{g}_k^2 \le \delta_{k-1}^{\mathrm{F}}$ | **部分已证 / 耦合步未证 (OPEN)** *(fixed-$U$ Grassmann log proved on `main`; $\nu_V(\mathrm{d}U)$ integration & $g$-independent misaligned cost open)* | `#142`, `#144` (`Cliff40 10`), `#146` (`Cliff40 12`) $\to$ `Frontier C2`. |
| **S6** | Exact source & contact pushforward $\mathcal{J}_k \mapsto \mathcal{J}_{k-1}$ in rooted norm | $\|\mathcal{J}_k\|_{h_k,\alpha_k;\mathrm{src}} \le \eta_k^{\mathrm{src}}$ | $\|\mathcal{J}_{k-1} - \mathcal{J}_{k-1}^{\mathrm{main}}\|_{h_{k-1},\alpha_{k-1};\mathrm{src}} \le e_k^{\mathrm{src}}$ with $\sum_k e_k^{\mathrm{src}} < \infty$ | **未证 at multistep critical window (OPEN)** *(`B10` algebraic identity proved; step-1 cap domain in `#173`)* | `#143` (`Cliff40 09`), `#145` (`Cliff40 11`), `#151` (`Cliff40 17`). |
| **S7** | Coupled $(\beta_k, \mu_k)$ parameter evolution & two-sided topological shooting | **S2**, **S4**, **S5** | Nonempty compact box mapped strictly across both coupling and mass faces (`N14` Cor. S2) | **部分已证 / 单侧条件界** *(`#169` conditional assembly; `#173` one-sided body face; opposite face & nonvacuity open)* | `#120` (`W6`), `#149` (`Cliff40 15`), `#150` (`Cliff40 16`) $\to$ `Frontier D2–D3`. |
| **S8** | Physical separated Ward denominator & current normalization | $3 \mid \ell$, $t = \ell/3$, $\|m\| \le 1/2592$, $\beta \ge 4$ | $\delta_N(m) \ne 0$ uniformly on critical window; actual-current moments vanish as $\beta_N \to \infty$ | **部分已证 + 有限证书** *(`PR #166` `5adae318` proves $W>0$, `(2-A)\delta=W`, & actual-current moments at `40.44`; `N=36, 42` intervals are **有限证书**; $\|A\|\le J_N$ & actual endpoint signs **未证**)* | `#149` / `#150` (`Frontier C4, D1, B08.3.3–3.5`). |

### Why Separate Module Checks Cannot Close `#149` (`NC1-CrossFeedback`)
Even in linear perturbation around $(\nu_k, K_k) = (0, 0)$, consider `#180`'s decoupled test where $\nu' = F(\nu, K) = 2\nu + K$ (relevant mass coordinate inverted backward at fixed $K$: $\nu = \frac{1}{2}(\nu' - K)$, contraction factor $\frac{1}{2} < 1$) and $K' = G(\nu, K) = \nu + \frac{3}{4}K$ (irrelevant remainder iterated forward at $\nu = 0$: factor $\frac{3}{4} < 1$). Along a two-point boundary problem fixing terminal $\nu_N = 0$ and initial $K_0$, eliminating $\nu_k$ gives the forward-backward operator; more directly, for the coupled system $\nu_{k+1} = 2\nu_k + K_k$, $K_{k+1} = \alpha_{\mathrm{fb}}\nu_k + \frac{3}{4}K_k$, or for backward-mass / forward-remainder Picard iteration $\nu^{(r+1)}_k = \frac{1}{2}(\nu^{(r)}_{k+1} - c_{12} K^{(r)}_k)$, $K^{(r+1)}_{k+1} = c_{21}\nu^{(r)}_k + \frac{3}{4}K^{(r)}_k$, the single-step Picard gain has spectral radius $\ge 1$ whenever $|c_{12} c_{21}| \ge \frac{1}{8}$ (e.g. $c_{12} = 1, c_{21} = 1$ gives two-step amplification $\frac{1}{2}\cdot 1 + \frac{3}{4} > 1$, verified in exact rationals in `verify_closure_and_budget_gate.py`). Thus **S2**, **S4**, **S5**, and **S7** must close simultaneously in **one fixed weighted norm tuple** on $\mathcal{D}_k$.

---

## 2. Exact Two-Cutoff Comparison Formula for a Gauge-Invariant Smeared Two-Point Function (`#150` / `#151`)

Fix a smooth continuum test pair $f = (f_1, f_2) \in C^\infty(\mathbb{T}^4_{L_{\mathrm{phys}}}) \times C^\infty(\mathbb{T}^4_{L_{\mathrm{phys}}})$ supported at positive physical separation $\operatorname{dist}(\operatorname{supp} f_1, \operatorname{supp} f_2) \ge r_0 > 0$ on the fixed physical torus $L_{\mathrm{phys}} = L_p a_{\mathrm{ref}}$. At UV level $N \ge 1$ (fine lattice spacing $a_N = a_{\mathrm{ref}} 3^{-N}$, fine torus $\Lambda_{N,p} = (\mathbb{Z}/L_p 3^N\mathbb{Z})^4$), define the centred gauge-invariant smeared plaquette-density observable
\[
\mathcal{O}_{N}(f_r; U) := a_N^4 \sum_{x \in \Lambda_{N,p}} f_r(a_N x)\,a_N^{-4}\!\sum_{0\le\mu<\nu\le 3}\!\Bigl(1 - \tfrac{1}{2}\operatorname{tr}_2 U_{x,\mu\nu}\Bigr)
= \sum_{x \in \Lambda_{N,p}} f_r(a_N x)\!\sum_{0\le\mu<\nu\le 3}\!\Bigl(1 - \tfrac{1}{2}\operatorname{tr}_2 U_{x,\mu\nu}\Bigr),
\]
and its connected physical two-point expectation at tuned bare parameters $\theta_N := (\beta_N, m_N)$ satisfying the **same** terminal coupling $\beta_N(0) = \bar\beta$ and **same** zero soft-gluino-mass condition $\mathcal{C}_{\mathrm{mass}}(\theta_N) = 0$:
\[
S_N(f) := \bigl\langle \mathcal{O}_N(f_1)\,\mathcal{O}_N(f_2)\bigr\rangle_{\theta_N}^{\mathrm{conn}}
= \left.\frac{\partial^2}{\partial s_1\,\partial s_2}\right|_{s=0} \log Z_{N,p}(\theta_N; s_1 f_1 + s_2 f_2),
\tag{TC-1}
\]
where $Z_{N,p}(\theta_N; s\cdot f) := \int_{\mathrm{SU}(2)^{\mathrm{links}}}\mathrm{d}U\,\mathrm{e}^{-\beta_N S_W(U) + s_1\mathcal{O}_N(f_1;U) + s_2\mathcal{O}_N(f_2;U)}\operatorname{Pf}\bigl(C_N D_W(m_N; U)\bigr)$.

Pushing $\mathcal{Z}_N(\,\cdot\,; s\cdot f)$ through $N$ exact RG steps (`Proposition P`, cancelling the scalar $\mathrm{e}^{\mathrm{vac}_{N,0}|\Lambda_0|}$ factor identically between numerator and denominator of (TC-1)) expresses $S_N(f)$ **on the fixed $N$-independent reference lattice $\Lambda_0 = (\mathbb{Z}/L_p\mathbb{Z})^4$**:
\[
S_N(f) = \frac{\mathcal{N}_{N,2}(f)}{Z_{\mathrm{red},N}^{(0)}} - \frac{\mathcal{N}_{N,1}(f_1)}{Z_{\mathrm{red},N}^{(0)}}\frac{\mathcal{N}_{N,1}(f_2)}{Z_{\mathrm{red},N}^{(0)}},
\qquad
Z_{\mathrm{red},N}^{(0)} := \int_{\mathrm{SU}(2)^{\Lambda_0}}\!\mathrm{d}V_0\,\widetilde{\rho}_{N,0}(V_0)\int\mathrm{d}\chi_0\,\mathrm{e}^{-\Omega_{C_0 D_{\mu_{N,0}, z_{N,0}}(V_0)}(\chi_0) - \Phi_{N,0}^{\mathrm{irr}}(V_0,\chi_0)}.
\tag{TC-2}
\]

### Exact Three-Part Adjacent-Cutoff Decomposition ($N+1$ vs $N$)
Let $\mathcal{W}_N := (\beta_{N,0}, \mu_{N,0}, z_{N,0};\, \widetilde{\rho}_{N,0}, \Phi_{N,0}^{\mathrm{irr}};\, \mathcal{J}_{N,0}^{(1)}, \mathcal{J}_{N,0}^{(2)})$ denote the pushed-down scale-$0$ state on $\Lambda_0$. Interpolating between $\mathcal{W}_{N+1}$ and $\mathcal{W}_N$ in three exact sub-steps—(i) terminal parameter retuning $(\beta_{N+1,0},\mu_{N+1,0},z_{N+1,0}) \to (\beta_{N,0},\mu_{N,0},z_{N,0})$ (nonzero whenever tuning uses separated Ward condition `RC'` rather than identical $\mu_0=0, z_0=z_*$), (ii) unmarked bulk density $(\widetilde{\rho}_{N+1,0}, \Phi_{N+1,0}^{\mathrm{irr}}) \to (\widetilde{\rho}_{N,0}, \Phi_{N,0}^{\mathrm{irr}})$ at matched terminal coordinates, and (iii) source/contact operators $(\mathcal{J}_{N+1,0}^{(1,2)}) \to (\mathcal{J}_{N,0}^{(1,2)})$ at fixed $(\widetilde{\rho}_{N,0}, \Phi_{N,0}^{\mathrm{irr}})$—gives the **exact identity**:
\[
\boxed{
S_{N+1}(f) - S_N(f) = \Delta_N^{\mathrm{tune}}(f) + \Delta_N^{\mathrm{bulk}}(f) + \Delta_N^{\mathrm{src/contact}}(f),
}
\tag{TC-3}
\]
where every ratio difference $\frac{A'}{Z'} - \frac{A}{Z} = \frac{A' - A}{Z'} - \frac{A}{Z}\frac{Z' - Z}{Z'}$ uses the **same signed denominator floor** $c_p := \inf_{N \ge N_0} |Z_{\mathrm{red},N}^{(0)}| > 0$:

1. **Terminal Mass/Coupling/Normalization Retuning Term $\Delta_N^{\mathrm{tune}}(f)$:**
   - *Controlled in:* $|\beta_{N+1,0} - \beta_{N,0}| + |\mu_{N+1,0} - \mu_{N,0}| + |z_{N+1,0} - z_{N,0}|$ times the scale-$0$ response norm $\sup_{\mathcal{D}_0} \|\partial_{(\beta_0,\mu_0,z_0)} S^{(0)}(f)\|$ (finite at fixed $L_p$ iff $|Z_{\mathrm{red}}^{(0)}| \ge c_p > 0$).
   - *Status:* Under exact `W6` shooting $\beta_N(0) = \bar\beta, \mu_N(0) = 0$, the $(\beta_0,\mu_0)$ mismatch vanishes identically while $|z_{N+1,0} - z_{N,0}|$ must contract along the flow (`#150` / `#151`); under Ward tuning `RC'`, $|\mu_{N+1,0} - \mu_{N,0}|$ requires the two-cutoff Ward remainder comparison (`#150`).
2. **Unmarked Coarse Bulk Propagation Difference $\Delta_N^{\mathrm{bulk}}(f)$:**
   - *Controlled in:* $\frac{C(L_p, \|f\|_{C^2})}{c_p^2}\Bigl(\|\widetilde{\rho}_{N+1,0} - \widetilde{\rho}_{N,0}\|_{\mathrm{Rep}(\bar\beta)} + \|\Phi_{N+1,0}^{\mathrm{irr}} - \Phi_{N,0}^{\mathrm{irr}}\|_{h_0,\alpha_0}\Bigr)$.
   - *Status:* **OPEN** — requires iterating single-step contraction (**S3–S5**, `#142`, `#144`, `#149`) across $N$ vs $N+1$ steps (`#151`) **plus** $c_p > 0$ (`#121`/`#153`).
3. **Accumulated Source-Transport & Coincident-Contact Difference $\Delta_N^{\mathrm{src/contact}}(f)$:**
   - *Controlled in:* $\frac{C'(L_p)}{c_p^2}\Bigl(\|\mathcal{J}_{N+1,0}^{(1)}(f_1) - \mathcal{J}_{N,0}^{(1)}(f_1)\|_{h_0,\alpha_0;\mathrm{src}} + \|\mathcal{J}_{N+1,0}^{(2)}(f_2) - \mathcal{J}_{N,0}^{(2)}(f_2)\|_{h_0,\alpha_0;\mathrm{src}} + \|\mathcal{J}_{N+1,0}^{(1,2)}(f) - \mathcal{J}_{N,0}^{(1,2)}(f)\|_{h_0,\alpha_0;\mathrm{src}}\Bigr)$.
   - *Status:* **OPEN** — requires all-depth source-radius transport and contact summability (`#143`, `#145`, `#151`) **plus** $c_p > 0$ (`#153`).

### Exact Pinpoint of the First Missing Cutoff-Uniform Estimate
- **First Missing Estimate (`Gap G1`):** **Localized conditional-measure fermion gap & misaligned-polymer bound at step $k \to k-1$** (`#142` `Cliff40 08` + `#138` `Cliff40 04`, feeding `#149` `Cliff40 15` / `Frontier C1–C2`).
  - *Required Certificate:* A volume- and depth-uniform theorem proving that for $\widetilde{\rho}_k \in \mathrm{Rep}(\beta_k, \hat{g}_k^{11/5})$ and $|\mu_k| \le \rho_k$, decomposing $\Lambda_k$ into aligned small-field collars (where $\operatorname{Re}(D_k + Q_3^{\mathsf T} Q_3) \ge \gamma_*/2$ via `Cliff40 03` `#156` + `Cliff40 05` `#177`) and misaligned/large-field polymer defects yields $\widetilde{\rho}_{k-1} \in \mathrm{Rep}(\beta_{k-1}, \hat{g}_{k-1}^{11/5})$ and $\|\Phi_{k-1}^{\mathrm{irr}}\|_{h_{k-1},\alpha_{k-1};\mathrm{jet}} \le \delta_{k-1}^{\mathrm{F}}$ with $g_{k-1}$-independent polymer weights.
- **Immediate Companion Denominator Gate (`Gap G2`):** **Uniform signed level-$0$ denominator floor** $|Z_{\mathrm{red},N}^{(0)}| \ge c_p > 0$ (`#121` `W7` / `#153` `Cliff40 19` / `Frontier C3`). `NC2-NearZeroDenominator` in `verify_closure_and_budget_gate.py` proves that even if unnormalized numerators and denominators converge exponentially ($|\mathcal{N}_{N+1} - \mathcal{N}_N| \le 3^{-N}$, $|Z_{N+1} - Z_N| \le 3^{-N}$), a decaying signed denominator $Z_N = 4^{-N}$ makes $|S_{N+1} - S_N| \to \infty$.

---

## 3. Mandatory Numerical Budget Gate & Stopping Criterion

Every future numerical certificate packet must pass `verify_closure_and_budget_gate.py --check-budget <receipt.json>`, which enforces in exact `Fraction` arithmetic:
1. Explicit binding to `(issue_id, target_inequality_id, integration_domain, external_field_class)`;
2. Explicit `common_units` and `denominator_interval_and_floor > 0` (unless `diagnostic_only = true`);
3. Separate non-negative rational bounds for all four error channels: `rounding_error`, `truncation_error`, `uncovered_domain_error`, and `scale_mismatch_error`, with `total_uncontrolled_error = sum of all four`;
4. Certified safety ratio `proved_margin / total_uncontrolled_error > 1` whenever `claims_threshold_closure = true` (rejecting any `diagnostic_only = true` or `uncovered_domain_error >= proved_margin` receipt that attempts to claim continuum/uniform progress, verified by `NC3-DiagnosticNotProof`);
5. Explicit `stopping_criterion` halting node/digit refinement once sign/threshold is decided or once `uncovered_domain_error + scale_mismatch_error` dominates `rounding_error + truncation_error`.
