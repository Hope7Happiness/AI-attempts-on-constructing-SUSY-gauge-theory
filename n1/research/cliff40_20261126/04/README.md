# Cliff40 04: Effective inverse locality and supported analytic jets

**12 December 2026 integration correction.** The original acceptance below does not certify the corrected theorem statements. The original head `3bb55e9d8bcac47b470df4d5cfb77947ad13a632` had domain, anisotropic-torus, and Cauchy-tube gaps; [integration_scope_correction_20261212.md](integration_scope_correction_20261212.md) records them and the bounded repairs. All 12 physical components, the exact composed contact, and all three Gaussian source terms remain present. Admission to an actual physical history and all score changes remain unproved. A separate reviewer must review this correction before integration.

- **Task / Issue:** `cliff40-04` / [Issue #138](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/138); parent [#116](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/116); umbrella [#134](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/134).
- **Route / Frozen Gate:** `wilson_majorana` / `C15` (interfacing with `C14`, `C16`, `C17`).
- **Human Operator:** Li Botao (`lbotao399-stack`).
- **AI System:** Google Antigravity (`Gemini`, Blitz Pod A-1 constructive supplier builder).
- **Branch:** `work/138-november-effective-inverse-jets`.
- **Base Commit on `main`:** `85526eb1237315a51e674408f064023da3a32b7a` (incorporating declared baseline `8a3955f7e378c1e7779e4e9123f4a83a8ce63e84` and the 1 December 2026 November construction priority directive).
- **Date:** 1 December 2026.

---

## Executive summary

This packet upgrades the bare Wilson open-covariance supplier (`[OpenCov]`) and the November nonflat covariance/window-jet architecture (`[NovQCD]`, `[NovChiral]`) to the **effective admitted skew-Majorana operator class** $K_k(V; m) = C_k D_k(V; m) = -K_k(V; m)^T$ with quasi-local connected link-support atoms -- retaining generated next-nearest and third-order mixed-momentum stencils (`D_k != D_W`), the composed ratio-$3$-chain matrix contact $c_{L_k}(V)$ (`c_{L_k}(1) = (1 - L_k^{-1})/2` from `cliff40-01`), the curved fluctuation gap $\operatorname{Re} M_k(V_0; m_{0,k}) \ge \gamma_k I$ (`cliff40-03`), and all antiperiodic temporal seam signs across a changing $(L_k, B_k)$ calendar:

1. **Theorem 1 (`effective_inverse_locality_and_jets.md`, Section 2):** Constructs an explicit volume-independent common complex link/mass tube $\mathcal{T}_k(V_0; \varepsilon_k) \times \mathcal{D}_k(m_{0,k}; \delta_{m,k})$ around any `[C03]`-admitted real reference $(V_0, m_{0,k})$ and proves $1$-Lipschitz Combes-Thomas exponential conjugation bounds for $S_k(\widetilde{V}; m) = (C_k M_k(\widetilde{V}; m))^{-1}$ with level-only rate $\mu_k = \frac{\gamma_k \alpha_{1,k}}{\gamma_k + 4 M_{\mathrm{off},k}} > 0$ and prefactor $4/\gamma_k$, yielding simultaneous pointwise, subset off-diagonal $\ell^2$, weighted $\ell^2$-column/Gram, Pfaffian $(2/\gamma_k)^p$, and weighted $\ell^1$-row Banach bounds $\|(C_k M_k)^{-1}\|_{\mathrm{op},\sigma} \le \frac{4}{\gamma_k}(1 + \frac{2}{\mu_k - \sigma})^4$ with zero dependence on $|\Lambda_k|$.
2. **Theorem 2 (`effective_inverse_locality_and_jets.md`, Section 3):** Establishes both a symmetric-ellipsoid window resolvent approximation (Proposition 3.1, upgrading November `LocalJets.lean:117-130` to non-Hermitian skew-Majorana operators) and a linear-cover grouped-walk + long-atom Neumann polymer decomposition ($S_k = S_k^{\mathrm{near}} + S_k^{\mathrm{far}}$) for all three effective outputs:
   - the coarse Schur operator $D'_{k+1} = c_{L_k}^{-1} - L_k^{-1} c_{L_k}^{-1} Q_{L_k} M_k^{-1} Q_{L_k}^T c_{L_k}^{-1}$ (explicitly preserving the non-small composed contact $c_{L_k}^{-1}$ and exact skew-symmetry $(C_{k+1} D'_{k+1})^T = -C_{k+1} D'_{k+1}$),
   - the mixed source-leg transport kernel $Y_k = (C_k M_k)^{-1}(C_k Q_{L_k}^T c_{L_k}^{-1})$, and
   - the undivided pure-fast source contact $F_k = \frac{1}{2}\eta^T (C_k M_k)^{-1}\eta$,
   together with explicit fine-to-coarse connected-cover transfer inequalities across changing $(L_k, B_k, B_{k+1})$.
3. **Theorem 3 (`effective_inverse_locality_and_jets.md`, Section 4):** Proves explicit origin-to-hit, origin-to-anchor, and fine-to-coarse anchor movement inequalities (`1 + diam_inf(Y) <= (2 B_k + 1) cov_{B_k}(Y)`, `1 + sep_fine(x, L_k O_0) <= L_k(1 + sep_coarse(X, O_0))`, `exp(alpha d(x_0, y)) <= exp(alpha d(x_0, Y)) exp(alpha diam_1(Y))`) and derives ordered non-abelian Cauchy analytic jet bounds $\frac{\rho_{\mathrm{jet}}^n}{n!}\|\nabla^n_{[A_1,\dots,A_n]} A_{k,Y}\|$ in both October polynomial-direction norms (`dirBound`) and connected-cover polymer norms.

---

## Deliverables in `n1/research/cliff40_20261126/04/`

| File | Description |
|---|---|
| [effective_inverse_locality_and_jets.md](effective_inverse_locality_and_jets.md) | Complete mathematical proofs of Theorems 1--3, Lemma 2.1, Lemma 3.1, Proposition 3.1, and Lemma 4.1 with explicit volume-independent, level-only constants. |
| [EffectiveInverseJets.lean](EffectiveInverseJets.lean) | Standalone **Lean 4.19.0** module (`import Std`, zero `sorry`, zero custom axioms) kernel-checking 12 public theorems covering Combes-Thomas gap preservation, tube margins, weighted row Banach submultiplicativity, matrix Neumann telescoping, Schur skew-congruence contact preservation, near/far truncation, pure-fast contact non-vanishing, cover/anchor movement expenses, and $n^n \le 3^n n!$ Cauchy jet domination. |
| [verify_effective_inverse_jets.py](verify_effective_inverse_jets.py) | AST-verified zero-float (`fractions.Fraction` and `int` only) Python verifier checking 4D Clifford identities, curved non-nearest-neighbor + third-order mixed-momentum effective skew-Majorana matrices across multiple volumes, telescopic & grouped-word polymer identities, exact multilinear order-3 Taylor jets, and negative controls `NC1`--`NC4`. |
| [source_registry.json](source_registry.json) | Exact JSON manifest pinning immutable upstream November donor SHAs/files/lines and repository commits/blobs/hashes. |

---

## Pinned upstream November and repository inputs

### Upstream November archives (`NOVEMBER-CONSTRUCTION-PRIORITY.md`)

- **Massive QCD (`yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`):**
  - `proof/YM/AnalyticBridge/NONFLAT_COVARIANCE_LOCALITY/Inverse.lean:31-79` (blob `4966c51edae2b86838419dd77704c852b7f5bde0`: `PolePrices`, `price_steps`, `purchase`, `BoardPrices`, `BoardPrices.cap`).
  - `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130` (blob `71fc8f2f7d54f82c96211195a941c1b5235dc46b`: `slab`, `probe`, `err`, `covariance`, `columns_pay`, `defect_pay`, `error_eq`, `error_pay`).
  - `proof/YM/Massive/Finite/Core.lean:28-97` (blob `5d7023d99f5dd9d7de4e99da376785561095154a`: `Regulator`, `Regulator.D`, `Regulator.gaugeRate`, `Regulator.partition`).
  - `proof/YM/VStages/MeltQ.lean:98-140` (blob `6c0a109ab583d12ebe43eaa0d3970015e7fe7322`: `Supply`, `purchasing`, `token`, `keyWorth`, `Epitome`).
- **Chiral SU(5) (`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`):**
  - `GaugeFieldConstruction/BifoldPV.lean:77-118` (blob `4bab6115bdf272c0aa9f74f5a33a9a5cc4c54077`: `NboltPV`, `AcclimatedPV`, `bareViewPV`, `RaiseProjectPV`, `GrassRepresentationPV`, `DigramPV`).

### Repository contracts and neighboring suppliers

- `NOVEMBER-CONSTRUCTION-PRIORITY.md` (`85526eb1237315a51e674408f064023da3a32b7a`, blob `2291965f892ce36cbf42b84f2bae7d3afae8bd76`).
- `n1/milestones/catalog.md` (`b1ad828db63243a62941cc7416fe970710ffc654`, `C15`, blob `d2a6927ba4f102cfe3b3c1ca5ecd786b27b08886`).
- `n1/research/october_recovery_20261125/ROUTE.md` (`cfdabc5d342474f46eaf425c24367afaa7c2d2e3`, blob `afa5de471f474bf3beb66b2f3694ff5f44965bc6`) and `03_norms_induction.md` (blob `416d2d81ea105d5c5f67bdc2ee2aeddf33bc1e35`).
- `n1/research/october_route_20261125/w5_soul_step/conditional_measure/operator/open_covariance_supplier.md` (`a901387556ac578738baa8c5e0c5360bcc865656`, blob `d22e3ef62262c49bdce75d7f5fe1a6a9ae8e43f7`).
- `n1/research/october_route_20261125/w2_fermion_block/README.md` (`72cd7b4a952082f23555239bfa7ea9eef3b4bca4` / `85526eb1` blob `0bc0a81ab45038645f95770e81be53c757315991`).
- `n1/research/cliff40_20261126/01/composed_kernel_and_gap.md` (`cliff40-01`, blob `46b6cabb52ad06fee881aea3240013379db37a42`), `03/admitted_curved_history.md` (`cliff40-03`, blob `75ed57ac564ec4296b8d05c090e3c1bb965c16db`), and `05/covariant_dirac_reference.md` (`cliff40-05`, blob `c045b3de441d0ef35dae4a8c07339cdd7f517cb5`).
- `n1/research/november_majorana_transfer_20261201/README.md` (blob `abde3496f00b9d359d0ac8e335e355607fd3a47e`) and `adjoint_full_operator_audit.md` (blob `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8`).

---

## Reproducible verification commands

Run from the repository root (or from any working directory):

```sh
~/.elan/bin/lean -t 0 n1/research/cliff40_20261126/04/EffectiveInverseJets.lean
python3 -I -B n1/research/cliff40_20261126/04/verify_effective_inverse_jets.py
python3 -I -B n1/research/cliff40_20261126/04/verify_effective_inverse_jets.py --json
```

- **Lean 4.19.0 status:** `EffectiveInverseJets.lean` compiles cleanly under `~/.elan/bin/lean -t 0` with zero `sorry` and zero custom axioms; `#print axioms` on all 12 public theorems reports only `[propext, Quot.sound]`. This kernel-checks the finite-matrix and discrete-combinatorial core lemmas of Theorems 1--3; it is not a full formal build of the external October/November Lean repositories.
- **Python verifier status:** `verify_effective_inverse_jets.py` uses only standard-library `fractions.Fraction` and `int` (self-checked via `ast.parse`), verifying curved non-nearest-neighbor + third-order mixed-momentum skew-Majorana stencils across multiple volumes, exact telescopic and open-word polymer reconstructions of $D'_{k+1}$, $Y_k$, and $F_k$, exact multilinear order-$3$ ordered Lie-increment jets, and all four negative controls (`NC1`--`NC4`).

---

## Scope boundary and downstream obligations

- **Preserved invariants:** Official canonical route scores remain **`25 / 26 / 40`** (`score_change_requested = false`). The compact $\mathrm{SU}(2)$ Wilson gauge action, single adjoint Wilson-Majorana fermion, complete source polynomial, signed Pfaffian denominator, antiperiodic temporal seam, and thermal/cutoff quantifier order are preserved without projection or truncation.
- **What remains open downstream:**
  - `#141` (`cliff40-07`) / `#143` (`cliff40-09`) / `#144` (`cliff40-10`): conditional gauge expectation and marked cumulant integration against the posterior law $\nu_W(\mathrm{d}V)$ (together with rough-field warning invoices in `#142` / `cliff40-08`).
  - `#145` (`cliff40-11`) / `#152` (`cliff40-18`): renormalized physical source-radius transport along the critical trajectory and terminal signed Pfaffian normalization (`C14`, `C18`).
  - `#149` (`cliff40-15`) / `#146` (`cliff40-12`) / `#150` (`cliff40-16`): full next-input coupled closure (`C15`), two-parameter backward Ward-mass shooting (`C16`, `B08`), and downstream continuum supersymmetry restoration.
