# Cliff40 07: Body `Rep` Regular Activities from the Full Fermionic Logarithm

## Integration correction (12 December 2026)

The older finite-range theorem needs the explicit support and summability
conditions in [the integration scope correction](integration_scope_correction_20261212.md).
Finite matrix propagation does not establish locality of gauge reads.
Per-vertex smallness does not bound a complete rooted sum. The corrected
`H-04` retains every jointly even interaction, including odd source degree
paired with odd internal degree, and requires the full supported residual
Pfaffian/forest supplier before its interacting cumulant conclusion is used.
That supplier is not proved in this packet. The flat-subtracted far-word
constant is also corrected by a factor of two.

The [supported Gaussian tail theorem](supported_tail_log.md) keeps its
separate explicit connected-atom hypotheses and remains a bounded
conditional result. No full generated-operator admission, interacting
iteration, or score increase follows. The new [exact negative-control
checker](check_gauge_read_scope_20261212.py) demonstrates the omitted
implications with all twelve spin-color coordinates retained.

## Packet Metadata

- **Task ID / GitHub Issue**: `cliff40-07` / Issue `#141` (`C15` constructive supplier, `wilson_majorana` route)
- **Human Operator**: `Li Botao`
- **AI System**: `Google Antigravity (Gemini)`
- **Branch**: `work/141-november-regular-majorana-log`
- **Base Commit SHA**: `2bc49aaff6fcbe8e9540c05a3938772989327073` (`origin/main`)
- **File Scope**: `n1/research/cliff40_20261126/07/`
- **Canonical Score Impact**: None (the pinned main assessment records native original `25/100`, native four-corner `26/100`, and active Wilson--Majorana `40/100`; this packet does not revise that assessment)

## Executive Summary

This packet constructs and bounds the **small-field regular body polymer activities** $A_{k,X}^{\mathrm{reg}}(U;\eta)$ produced by integrating out the fluctuation Wilson-Majorana fermion at RG block step $k$ in 4D $\mathcal{N}=1$ $SU(2)$ super-Yang-Mills, conditionally on explicit level-$k$ hypotheses `H-02`, `H-04`, `H-06` and **without** invoking any volume-global near-one assumption $|f_k(U) - 1| < 1$ or $|\mathrm{Tr}\,E_k(U)| < 1$.

Specifically, we combine:
1. **Two-Regime Volume-Free Gaussian Pfaffian Logarithm (`Theorem 1`, Steps 1--2)**: Adapting the ODE path-integral determinant identity (`OpenAI-QCD-20261104/proof/YM/QCD/Estimate/DetLog.lean`: `plank`, `planked`, `logdet`) to $T_k(U) = I - c_k^{-1} M_k(U)$ ($c_k = 2 M_{\max,k}^2 / \gamma_k$, $\|T_k\|_{\mathrm{op}} \le \rho_k < 1$):
   - **Near regime ($1 \le m \le k_1 := \lfloor B_k / R_{\mathrm{cell},k}\rfloor$)**: following `16_determinant_in_rep.md` R2.2--R2.7, each $(o,m)$ defines **one** root-diagonal activity $\tau_{o,m}(U)$ on the simply connected filled box $\Omega_m(o)$ (`coverNumber = 1`, multiplicity $1$, zero $81^m$ walk blowup) with full axial-gauge box Hessian subtraction $\mathcal{Q}_{\tau_{o,m}}(U) = \frac{1}{2}H_{\tau_{o,m}}[\mathcal{K}\mathcal{F}^U, \mathcal{K}\mathcal{F}^U]$ and ordered-`leftDerivs` Lagrange cubic remainder $O(m^p \rho_k^m t_k^3)$.
   - **Far regime ($m > k_1$, $B_k \ge 4 R_{\mathrm{cell},k}$, $s_B = \lfloor B_k / (4 R_{\mathrm{cell},k})\rfloor$)**: following `connected_far_determinant.md` Sections 2--5, coarse-box words $\Psi_{n,\ell,\mathbf{a}}$ paired with reversed words $Z_{n,\ell,\mathbf{a}}^{\leftarrow}$ on full link collars $X_{n,\ell,\mathbf{a}} = \bigcup_{r=0}^n Z_{a_r}$ (with nonwrapping root-plaquette affine Hessian subtraction) decay super-polynomially as $\rho_k^{s_B} = e^{-c(\log g_k)^2} \ll g_k^4$.
2. **Stationary Vacuum & Marginal $F^2$ Curvature Routing in October Wilson Normalization (`Theorem 1`, `H-06`)**: Subtracting $E_{0,k} V_c$ and $Q_k^{\mathrm{ferm}}(U) = -\Delta\beta_{\mathrm{ferm},k}\frac{1}{2} S_{\mathrm{curv}}(U) + \Delta\mathrm{loop}_k(U)$ in October's $\beta = 4/g_a^2$ convention (`16_determinant_in_rep.md:223-226`, `06/determinant_curvature_comparison.md:320-326`), where $\Delta\beta_{\mathrm{ferm},k} = +\frac{2}{3\pi^2}\log L_k + \delta\beta_{\mathrm{rem},k} = +\frac{2}{11} s_G \log L_k + \delta\beta_{\mathrm{rem},k}$.
3. **Connected Majorana Interaction Cumulant with Physical $O(g_k^2)$ Vertices (`Theorem 1` Step 3 & `Theorem 2` Step 4)**: Expanding $L_{k,\mathrm{cum}}^{\mathrm{body}}(U;\eta) = \log \langle e^{-W_k(U,\psi;\eta)} \rangle_{M_k(U)}$ via forest interpolation (`Leaves.lean`, `connected_majorana_log.md`) with **physical $O(g_k^2)$ four-gluino vertices** (`16_determinant_in_rep.md:259` `C07`): at $\eta = 0$, $n = 1$ quadratic subtraction leaves $O(g_k^2 t_k^3) = O(g_k^5 M_k^3)$ and $n \ge 2$ trees give $O(g_k^4)$; for non-zero even external sources $|K| = 2m \ge 2$, the coupled source-radius condition $(C_{\mathrm{src}} r_{\mathrm{src},k})^2 \le \frac{1}{2} g_k$ gives $O(g_k^2 \cdot g_k) = O(g_k^3)$.
4. **Explicit `Rep/Intake` Producer Inequality (`Theorem 2`)**: Paying all ordered `leftDerivs` ($0 \le n \le N_{\mathrm{jet}}$), connected `B_k`-ball cover multiplicities, tree/Catalan factorials, and all even Grassmann source degrees:
   $$\|A_k^{\mathrm{reg}}\|_{\mathrm{Rep},h_k,r_{\mathrm{src},k}} \le C_{\mathrm{body}}(L_k,\gamma_k)\, g_k^3 (1 + |\log g_k|)^q \le \frac{1}{4}\varepsilon_{\mathrm{allow},k}$$
   against $\varepsilon_{\mathrm{allow},k} = g_k^{11/5}$ (`Intake.lean: incomingE`), with spare exponent margin $3 - \frac{11}{5} = \frac{4}{5} > 0$.

## Explicit Conditional Dependency Hypotheses (`H-02`, `H-04`, `H-06`)

Because upstream issues `#136` (`cliff40-02`), `#138` (`cliff40-04`), and `#140` (`cliff40-06`) remain open for general interacting steps on `main`, `cliff40-07` states them as explicit conditional level-$k$ hypotheses (anchored at the bare level by `W1`, `W2`, `15_majorana_block.md`, `16_determinant_in_rep.md`, `02/README.md`, and `06/determinant_curvature_comparison.md`):

| Hypothesis | Conditional Level-$k$ Contract Consumed | Role in `cliff40-07` |
| :--- | :--- | :--- |
| `H-02` (`#136`, `W1`, `W2`, `15_majorana_block.md`, `02/README.md`) | Skew-symmetric $C_k$, $\Gamma_5$-Hermiticity, $SU(2)$ gauge covariance, coarse-cell + 96-element thermal hypercubic + AP/P seam covariance (explicitly **not** unit fine-lattice `Moves`, obstructed in `02/README.md`), and $f_k(U) > 0$ | Guarantees $Z^{\leftarrow}(U) = \overline{Z(U)}$, exact reality $\overline{A_{k,X}^{\mathrm{reg}}(U)} = A_{k,X}^{\mathrm{reg}}(U)$, coarse/thermal covariance, and branch-free $\frac{1}{2}\log\det$ |
| `H-04` (`#138`) | Level-only $(\gamma_k, \mu_k, s_{0,k}, M_{\max,k}, C_{\mathrm{jet}})$ on ordered complex link tube $\mathcal{T}_k(s_{0,k})$, shell decay $S_k = \sum_{d \ge 0} S_k^{(d)}$, and physical $O(g_k^2)$ interaction bound $\varepsilon_{W,k}^{(0)} \le C_{W,0} g_k^2$ | Supplies uniform contraction $\rho_k < 1$, ordered Cauchy polydisc radii for `leftDerivs_n` ($0 \le n \le N_{\mathrm{jet}}$), shell decay, and $O(g_k^5 M_k^3) + O(g_k^4) + O(g_k^3)$ cumulant bounds |
| `H-06` (`#140`, `16_determinant_in_rep.md`, `06/`) | Stationary extraction $Q_k^{\mathrm{ferm}}(U) = -\Delta\beta_{\mathrm{ferm},k}\frac{1}{2} S_{\mathrm{curv}}(U) + \Delta\mathrm{loop}_k(U)$ in October $\beta = 4/g_a^2$ convention ($\Delta\beta_{\mathrm{ferm},k} = +\frac{2}{3\pi^2}\log L_k + \delta\beta_{\mathrm{rem},k} = +\frac{2}{11} s_G \log L_k + \delta\beta_{\mathrm{rem},k}$) | Routes the $O(g_k^2)$ quadratic curvature (which would violate $g_k^{11/5}$, see `NC2`) to running coupling + `loopBill`, leaving a cubic $O(g_k^3)$ body `Rep` remainder |

## Explicit Scope Boundary

- **Included**: Conditional small-field healthy/regular body polymer activities $A_{k,X}^{\mathrm{reg}}(U;\eta)$ under `H-02`, `H-04`, `H-06` ($B_k \ge 4 R_{\mathrm{cell},k}$) for all even physical Grassmann source degrees $|K| = 2m \ge 0$ at coupled source radius $(C_{\mathrm{src}} r_{\mathrm{src},k})^2 \le \frac{1}{2} g_k$, standalone Lean 4.19.0 formalization (`30` theorems), and exact zero-float rational finite-lattice verification (`--json` supported).
- **Excluded (Honest Non-Claims)**:
  - **No unconditional discharge of `#136`, `#138`, or `#140`**, and **no unit-fine-shift `Moves` claim** (only coarse-cell translations + 96-element thermal hypercubic group + AP/P seam covariance).
  - **No large-field / forced / bad-region claim**: Moving-Gaussian / forced defect reweighting invoices belong strictly to `cliff40-08` (`n1/research/cliff40_20261126/08/`).
  - **No volume-global near-one hypothesis**: Neither $|f_k(U) - 1| < 1$ nor $\|\mathrm{Tr}\,E_k(U)\| < 1$ is ever assumed (`NC1` explicitly tests $V_c |e_{\mathrm{cell}}| > 1$ and $|f_{\mathrm{ext}} - 1| > 1$).
  - **No standalone closure of `C15` or uniform-in-$k$ step synthesis**: Full `C15` assembly requires combining `cliff40-02`, `cliff40-04`, `cliff40-06`, `cliff40-07`, and `cliff40-08` in downstream step-closure packets (`cliff40-09` / `cliff40-15`).
  - **Pinned main scores**: native original `25/100`, native four-corner `26/100`, Wilson--Majorana `40/100`. Separate pending scoring revisions do not award this packet credit.

## Continuation: supported long-range Gaussian logarithm (2 December 2026)

Author: ChatGPT GPT-6 Astra Pro `/root/rg_supplier`, under Li Botao's
authorization, continuing the same Issue #141 / PR #275 workstream. The
original Gemini authorship and review above are retained.

[`supported_tail_log.md`](supported_tail_log.md) joins the actual connected
link-support atoms and inverse words of PR #273 to the Gaussian logarithm.
It restores every atom beyond a paired finite-range cutoff, with the exact
Majorana factor `1/2`, the original AP seam, and all quadratic, mixed, and
pure-fast source terms. Its per-root-box tail price is
`d_box,k * log(1/(1-q_bridge,k))/2`; the flat-normalized difference costs
twice this. Independent hit and polynomial-jet reserves are explicit.
The proof includes a mixed-axis box partition valid on anisotropic tori
and a constructive simultaneous choice of cutoff/grouping parameters.

The companion finite-range proof also receives three algebra corrections:
the contraction-square coefficient is `3 gamma_k^2/(4 M_max,k^2)` before
weakening; the invalid intermediate `C_body g_k log^q` comparison is
removed; and the alternative `exp((log log beta)^2)` monitor is retained
as a separate subpower budget, not asserted to be a fixed polylogarithm.

This continuation proves the supported Gaussian tail implication under
its actual atom, gap, tube, and weighted-word hypotheses. It does not
verify those hypotheses on the full interacting history or supply the
target `g_k^{11/5}` allowance without the further explicit invoice in
Section 7. The score is unchanged. The finite replay is
[`verify_supported_tail_log.py`](verify_supported_tail_log.py); separate
AI reviews are recorded with the continuation.

## Pinned Upstream November & Repository Inputs

All 23 pinned sources and exact 40-character git blob SHAs are indexed in [`source_registry.json`](./source_registry.json).

## Deliverables & Verification Commands

| File | Description |
| :--- | :--- |
| `README.md` | Packet overview, conditional dependency contract, scope boundary, and verification commands |
| `regular_majorana_body_activities.md` | Self-contained conditional mathematical proof of Theorem 1 and Theorem 2 |
| `RegularMajoranaLogRep.lean` | Standalone pure-core Lean 4.19.0 module (`30` public theorems, `0` `sorry`, `0` custom axioms) |
| `verify_regular_majorana_body_activities.py` | AST-audited zero-float (`int` / `Fraction` only) verifier + negative controls `NC1--NC4` (`--json` supported) |
| `source_registry.json` | Pinned upstream November and repository source manifest with git blob SHAs |
| `scope_review.md` | Independent cross-agent adversarial review record (Round 1 findings & Round 2 verification) |
| [`supported_tail_log.md`](supported_tail_log.md) | Supported long-range Pfaffian logarithm, exact source corrections, separate hit/jet reserves, and explicit admission limits |
| [`verify_supported_tail_log.py`](verify_supported_tail_log.py) | Exact rational noncommuting trace/Pfaffian and complete-source replay, including negative controls |
| [`supported_tail_log_receipt.json`](supported_tail_log_receipt.json) | Reproducible finite-verification receipt for the supported-tail continuation |
| [`supported_tail_log_sources.json`](supported_tail_log_sources.json) | Immutable upstream and repository inputs used by the continuation |
| [`supported_tail_log_review.md`](supported_tail_log_review.md) | Independent analytic, normalization, and complete-source review |
| [`supported_tail_budget_review.md`](supported_tail_budget_review.md) | Independent rooted-budget, cutoff-admission, and score-scope review |

Run from the repository root:

```bash
~/.elan/bin/lean -t 0 n1/research/cliff40_20261126/07/RegularMajoranaLogRep.lean
python3 -I -B n1/research/cliff40_20261126/07/verify_regular_majorana_body_activities.py --json
python3 -I -B n1/research/cliff40_20261126/07/verify_supported_tail_log.py --json
```
