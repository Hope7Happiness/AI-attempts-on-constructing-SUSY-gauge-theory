# Full Source-Radius Transport, Repeated-Insertion Contact Preservation, and Division-Free Saturation Control Across One Conditional RG Step

- **Task:** `cliff40-11` ([Issue #145](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/145); umbrella `#134`, parent `#119`; Workstream 3 in `NOVEMBER-CONSTRUCTION-PRIORITY.md`)
- **Frozen gates:** `C14` (one-step source transport + saturation/near-zero control), `C18` (downstream interface boundary to `cliff40-19` / `#153`)
- **Human operator:** Li Botao
- **AI system:** Google Antigravity (Gemini)
- **Branch:** `work/145-november-source-radius-saturation`
- **Base commit SHA:** `2bc49aaff6fcbe8e9540c05a3938772989327073` (declared issue baseline `8a3955f7e378c1e7779e4e9123f4a83a8ce63e84`)
- **Date:** 2026-12-01
- **Integration correction:** 2026-12-12, ChatGPT / GPT-6 Astra Pro, independent read-only review of original head `085e02ba8ee538ee36cd33da09bffbf7f9bf0789`; original authorship retained. See `integration_scope_correction_20261212.md`.

---

## 1. Scope, Physical Source Book, and Explicit Conditional Supplier Interfaces

### 1.1 Exact Problem Statement and Scope Boundary

At renormalization-group step $k \to k-1$ with odd block ratio $L_k = 3^{j_k} \ge 3$ ($j_k \ge 1$), let $\Lambda_k$ be a finite four-dimensional torus with lattice spacing $a_k = L_k^{-1} a_{k-1}$ and volume $|\Lambda_k| = L_k^4 |\Lambda_{k-1}|$, carrying compact $SU(2)$ link variables $U \in SU(2)^{E(\Lambda_k)}$ (with temporal antiperiodic or periodic spinor seam signs absorbed into real orthogonal signed adjoint transports; the gauge adjoint itself lies in $SO(3)$, while an antiperiodic seam multiplies it by $-I_3$ and gives an $O(3)$ transport of determinant $-1$) and Majorana gluino Grassmann generators $\psi_i$ indexed by
$$
\mathcal{I}_k = \Lambda_k \times \{1,2,3\} \times \{1,2,3,4\}, \qquad n_k = |\mathcal{I}_k| = 12|\Lambda_k|,
$$
with coarse retained Majorana generators $\chi_p$ indexed by $\mathcal{I}_{k-1}$ ($n_{k-1} = 12|\Lambda_{k-1}|$).

Milestones `C14` and `C18` (`n1/milestones/catalog.md`) split physical source control into two distinct stages:
1. **Local one-step conditional source transport (`cliff40-11` / Issue `#145`, this packet):** Track every original physical source tag (gauge observables, linear odd Majorana spinor and spin-$3/2$ supercurrent rows, composite scalar/pseudoscalar/vector/axial gluino bilinears, explicit Wilson chiral/SUSY-breaking defects, and stress/supercurrent contact terms) together with all retained Grassmann degrees through **one coupled conditional RG step when every supplier below is discharged for that actual step** (fluctuation Berezin Schur integration followed by conditional gauge integration against $\nu_{k,V}(\mathrm{d}U)$), keeping:
   - canonical physical field and source rescalings, explicit one-step source-radius loss $r_{\mathrm{src},k-1}$ vs $r_{\mathrm{src},k}$, and the full conditional denominator response $-\log Z_{k,\mathrm{cond}}(V;0)$;
   - pure-fluctuation quadratic contacts, mixed coarse-fluctuation Schur propagations, repeated-insertion coincidence/collision contacts, and the exact linear-fermion axial / chiral-breaking Ward identity with the complete original source book; the joint gauge-and-gluino supersymmetry variation is a separate obligation;
   - all exterior source degrees up to finite-lattice Grassmann saturation $2r \le 12|\Lambda_k|$, division-free transfer of near-zero Majorana skew-quartets and topological zero modes into the retained coarse Berezin algebra, and an explicit cofactor-weighted low-mode criterion for terminal normalization.
2. **Terminal normalized signed-Pfaffian integrability (`cliff40-19` / Issue `#153`, downstream):** Discharge the signed vacuum screen lower bound $|\mathbb{E}_{\mu_0}[W_{\mathrm{low}}]| \ge \delta_{\mathrm{sign}} > 0$ and cofactor envelope integrability at the terminal scale along the actual all-depth trajectory.

Nothing in this packet treats unmerged sibling packets (`cliff40-01`, `cliff40-04`, `cliff40-10`, `cliff40-17`, `cliff40-18`, `cliff40-19`) as unconditional theorems on `main`. Instead, the inputs from `cliff40-01`, `cliff40-04`, and `cliff40-10` enter strictly as named hypotheses `H-01`, `H-04`, and `H-10` stated in Section 1.3.

### 1.2 Spinor-Reality Conventions and Original Physical Source Book

Following `n1/research/october_route_20261125/w1_body_soul/README.md` (Lemma R.0--R.5) and `w2_fermion_block/body_soul/reality_and_complete_sources.md` (Eqs. (8)--(20)):
- $C = \sigma_1 \otimes \varepsilon$ is real antisymmetric orthogonal: $C^T = -C$, $C^2 = -I_4$, $C^T C = I_4$, $\operatorname{Pf}(C) = -1$; $\gamma_5 = -\sigma_1 \otimes I_2 = \gamma_5^T$, $C\gamma_5 = \gamma_5 C$; $B := C\gamma_5 = -I_2 \otimes \varepsilon$ is real orthogonal skew-involutive: $B^T B = I_4$, $B^2 = -I_4$, $\det B = +1$, $B^T C B = C$.
- On $\Lambda_k$, $C_k = I_{3|\Lambda_k|} \otimes C$ and $B_k = I_{3|\Lambda_k|} \otimes B$ satisfy $\operatorname{Pf}(C_k) = (-1)^{3|\Lambda_k|} = (-1)^{|\Lambda_k|}$ and $\det B_k = +1$.
- For any $n_k \times n_k$ antisymmetric matrix $A$, $\Omega_A(\psi) := \frac{1}{2}\psi^T A \psi = \sum_{i<j} A_{ij}\psi_i\psi_j$. Since $n_k = 12|\Lambda_k|$ has $n_k/2 = 6|\Lambda_k|$ even, the Berezin Gaussian normalization is
  $$
  Z_A := \int \mathrm{d}\psi\, e^{-\Omega_A(\psi)} = (-1)^{n_k/2}\operatorname{Pf}(A) = \operatorname{Pf}(A),
  $$
  and with the oriented measure $\mathrm{d}_{C_k}\psi := \operatorname{Pf}(C_k)^{-1}\,\mathrm{d}\psi$, $\int \mathrm{d}_{C_k}\psi\, e^{-\frac{1}{2}\psi^T C_k M \psi} = \operatorname{Pf}(C_k M)/\operatorname{Pf}(C_k)$.

The **original physical source book** $\mathcal{B}_{\mathrm{src}} = (\mathcal{A}_{\mathrm{odd}}, \mathcal{A}_{\mathrm{even}})$ carries fixed physical tags throughout the RG flow (matching the immutable bare label transport discipline of `Calibration.Transported` in `OpenAI-QCD-20261104/proof/YM/Massive/Target/Calibration.lean:167-171` and `BareMeasurementsOnOnePath` in `OpenAI-chiral-20261115/GaugeFieldConstruction/ContinuumIngredients.lean:134-168`, adapted to `SU(2)` Majorana fermions):

1. **Left-ordered odd physical sources $\eta = (\eta_a)_{a \in \mathcal{A}_{\mathrm{odd}}}$:** Grassmann generators placed to the left of $(\chi, \psi)$ in $\mathcal{G}(\eta, \chi, \psi)$, coupling linearly at scale $k$ via $\eta^T F_k(U)\psi$ and nonlinearly inside $W_k(U, \psi; \eta, J_{\mathrm{comm}})$. Here $\mathcal{A}_{\mathrm{odd}}$ includes:
   - fundamental gluino spinor probes ($\Delta_\lambda = 3/2$, $F^{(\lambda)}_k(U) = a_k^{5/2} Z_{\lambda,k} \Phi_{\lambda,k}$),
   - spin-$3/2$ lattice supercurrent probes $\zeta^\mu$ ($\Delta_S = 7/2$, $F^{(S_\mu)}_k(U) = a_k^{1/2} Z_{S,k} \Sigma_{\mu,k}(U)$ where $\Sigma_{\mu,k}(U)\psi$ is the gauge-covariant clover-spinor supercurrent row).
   Each odd family carries a real orthogonal skew-involution $B_{\mathrm{odd}}$ ($B_{\mathrm{odd}}^T B_{\mathrm{odd}} = I$, $B_{\mathrm{odd}}^2 = -I$) such that $\overline{F_k(U)} = B_{\mathrm{odd}} F_k(U) B_k^{-1}$. Extending the quaternionic involution $J = \mathfrak{c} \circ \sigma_{B_{\mathrm{odd}} \oplus B_{k-1} \oplus B_k}$ makes $\eta^T F_k(U)\psi$ strictly $J$-real:
   $$
   J\bigl(\eta^T F_k(U)\psi\bigr) = (B_{\mathrm{odd}}\eta)^T \overline{F_k(U)}(B_k\psi) = \eta^T B_{\mathrm{odd}}^T B_{\mathrm{odd}} F_k(U) B_k^{-1} B_k \psi = \eta^T F_k(U)\psi. \tag{1}
   $$
2. **Commuting physical and composite sources $J_{\mathrm{comm}} = (t_\alpha)_{\alpha \in \mathcal{A}_{\mathrm{even}}}$:** Real/complex source coordinates (with $J(t_\alpha) = \overline{t_\alpha}$ so real $t_\alpha$ preserve $\mathcal{J}$) indexing:
   - pure-gauge plaquette / topological / stress-tensor bosonic terms ($\Delta_{F^2} = 4$),
   - local and smeared Majorana bilinears $\frac{1}{2}\psi^T C_k \Gamma_{\alpha,k}(U)\psi$ with $(C_k \Gamma_{\alpha,k}(U))^T = -C_k \Gamma_{\alpha,k}(U)$ and $\overline{\Gamma_{\alpha,k}(U)} = B_k \Gamma_{\alpha,k}(U) B_k^{-1}$ (gluino scalar $\Gamma_S = I$, pseudoscalar $\Gamma_P = \gamma_5$, $\Delta_{\bar\psi\psi} = 3$; semi-chiral / Konishi / supercurrent-divergence bilinears),
   - explicit axial / chiral-breaking / lattice-SUSY defect insertions $\Delta_{\mathrm{brk},\xi,k}(U)$ ($\Delta_{\mathrm{brk}} = 4$ after subtraction, or horizon-weighted lattice defects as in `QCD/docs/mass-current-normalization.md:9-31`).
3. **Canonical physical vs dimensionless lattice source parameterization:** A continuum test profile $\varphi_\alpha$ smeared at fixed physical scale $a_{\mathrm{phys}}$ defines the physical source coupling $s_\alpha$ via the canonical lattice insertion
   $$
   \mathcal{I}_{\alpha,k}(U,\psi) = s_\alpha\,a_k^{4 - \Delta_\alpha} Z_{\alpha,k}\,\mathcal{O}^{\mathrm{lat}}_{\alpha,k}[\varphi_{\alpha,k}](U,\psi). \tag{2}
   $$
   Equivalently, one may introduce dimensionless scale-$k$ source coordinates $\tilde{s}_{\alpha,k} := a_k^{4-\Delta_\alpha} Z_{\alpha,k}\,s_\alpha$. Since $a_{k-1} = L_k a_k$, the conversion between step-$k$ and step-$(k-1)$ dimensionless source coordinates is
   $$
   \tilde{s}_{\alpha,k} = \sigma_{\alpha,k}\,\tilde{s}_{\alpha,k-1}, \qquad \sigma_{\alpha,k} := L_k^{-(4-\Delta_\alpha)}\frac{Z_{\alpha,k}}{Z_{\alpha,k-1}}. \tag{3}
   $$
   Both conventions are tracked simultaneously below: keeping original physical tags $s_\alpha$ fixed makes the generating functional identically scale-independent across exact RG steps while shrinking the physical analyticity radius only by connected interaction/conditional losses; re-expressing norms in dimensionless lattice radii $\tilde{r}_{\alpha,k}$ multiplies by $\sigma_{\alpha,k}^{-1} = L_k^{4-\Delta_\alpha}(Z_{\alpha,k-1}/Z_{\alpha,k})$.

### 1.3 Joint Source-Extended Norm and Conditional Hypotheses (`H-01`, `H-04`, `H-10`)

Let $\mathcal{F}(U, \psi; \eta, J_{\mathrm{comm}})$ be an element of $\mathcal{G}(\eta, \psi)[[J_{\mathrm{comm}}]]$ decomposed into locally supported polymers $(X, K)$ on $\Lambda_k$:
$$
\mathcal{F}(U, \psi; \eta, J_{\mathrm{comm}}) = \sum_{X \subset \Lambda_k}\sum_{I \subset \mathcal{I}_k,\, A \subset \mathcal{A}_{\mathrm{odd}},\, \mathbf{m} \in \mathbb{N}_0^{\mathcal{A}_{\mathrm{even}}}} K_{X; I, A, \mathbf{m}}(U)\,\eta_A \psi_I\,J_{\mathrm{comm}}^{\mathbf{m}},
$$
where $X$ contains the lattice supports of $I$, $A$, $\mathbf{m}$, and the gauge-link reads of $K_{X;I,A,\mathbf{m}}$. Given fluctuation Grassmann radius $h_k > 0$, odd source radii $\boldsymbol{\rho}_k = (\rho_{a,k})_{a \in \mathcal{A}_{\mathrm{odd}}}$, commuting source radii $\mathbf{r}_k = (r_{\alpha,k})_{\alpha \in \mathcal{A}_{\mathrm{even}}}$, tree-decay rate $\alpha_k \ge 0$, and ordered Lie-derivative jet order $r_{\mathrm{jet}} \ge 0$ at increment threshold $t_{\mathrm{jet}} > 0$ (`open_covariance_supplier.md` Eqs. (15)--(17)), define:
1. **Global source-extended norm (at fixed $U$ or uniform over a gauge tube $\mathcal{T}_k$):**
   $$
   |\mathcal{F}|_{h_k, \boldsymbol{\rho}_k, \mathbf{r}_k} := \sum_{I, A, \mathbf{m}} \sup_{U \in \mathcal{T}_k} \bigl|F_{I, A, \mathbf{m}}(U)\bigr|\,h_k^{|I|} \boldsymbol{\rho}_k^A \mathbf{r}_k^{\mathbf{m}}, \qquad \boldsymbol{\rho}_k^A := \prod_{a \in A}\rho_{a,k},\quad \mathbf{r}_k^{\mathbf{m}} := \prod_{\alpha} r_{\alpha,k}^{m_\alpha}. \tag{4}
   $$
2. **Rooted connected polymer-jet norm (`connected_majorana_log.md` Eq. (5), `L86--92` & `L107`, with degree sums outside $\max_{x \in \Lambda_k}$):**
   $$
   \|\mathcal{F}\|_{h_k, \boldsymbol{\rho}_k, \mathbf{r}_k;\, \alpha_k, \mathcal{J}_k} := \sum_{p=0}^{n_k}\sum_{q=0}^{\infty}\max_{x \in \Lambda_k}\sum_{X \ni x} e^{\alpha_k \tau_k(X)}\sum_{\substack{I, A, \mathbf{m}: \\ |I| = p,\; |A| + |\mathbf{m}| = q}} \bigl\|K_{X; I, A, \mathbf{m}}\bigr\|_{\mathcal{J}_k(X)}\,h_k^p \boldsymbol{\rho}_k^A \mathbf{r}_k^{\mathbf{m}}, \tag{5}
   $$
   where $\tau_k(X)$ is the minimal spanning-tree link length on $\Lambda_k$, $\|\cdot\|_{\mathcal{J}_k(X)}$ is the ordered `leftDerivs` gauge-jet norm on $X$, and multi-species fluctuation/coarse norms such as $\|\widehat{W}_k\|_{h_{\mathrm{int},k};\, h_{k-1}, \boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1};\, \alpha'_k, \mathcal{J}_k}$ likewise place all degree sums $\sum_{p', m_1, q' \ge 0}$ outside $\max_{z \in \Lambda_k}$.

We state our three external one-step supplier hypotheses explicitly. The complete gauge-read and forest clauses added to `H-04` below are additional conditional obligations, not consequences of a matrix gap or endpoint decay.

- **Hypothesis `H-01` (Composed Ratio-$L_k$ Majorana Kernel, `cliff40-01`):** For every $U \in \mathcal{U}_k$, the composed fermion blocking kernel is
  $$
  K^{\mathrm{f}}_{L_k}(\chi, \psi; U) = \det\bigl(c_{L_k}(U)\bigr)^{1/2}\exp\!\left[-\frac{1}{2}\bigl(\chi - L_k^{-1/2} Q_{L_k}(U)\psi\bigr)^T C_{k-1} c_{L_k}(U)^{-1}\bigl(\chi - L_k^{-1/2} Q_{L_k}(U)\psi\bigr)\right], \tag{6}
  $$
  where $Q_{L_k}(U) = Q_{j_k}\cdots Q_1$ is real spin-trivial with $\|Q_{L_k}(U)\|_{\mathrm{op}} \le 1$, $c_{L_k}(U)$ is site-diagonal real symmetric spin-trivial satisfying $\frac{1}{3}I \le c_{L_k}(U) \le \frac{1-L_k^{-1}}{2}I$ ($2I \le c_{L_k}(U)^{-1} \le 3I$), $\int \mathrm{d}_{C_{k-1}}\chi\, K^{\mathrm{f}}_{L_k}(\chi,\psi;U) = 1$, and $J(K^{\mathrm{f}}_{L_k}) = K^{\mathrm{f}}_{L_k}$.
- **Hypothesis `H-04` (Admitted Fluctuation Gap and Supported Open Covariance, `cliff40-04`):** On the admitted scale-$k$ gauge domain $\mathcal{U}_k$ (and complexified link tube $\mathcal{T}_k$ of radius $s_{0,k} > 0$), the lifted fluctuation operator
  $$
  M_k(U) := D_k(U) + L_k^{-1} Q_{L_k}(U)^T c_{L_k}(U)^{-1} Q_{L_k}(U) \tag{7}
  $$
  satisfies $(C_k M_k(U))^T = -C_k M_k(U)$, $\overline{M_k(U)} = B_k M_k(U) B_k^{-1}$ for real $U \in \mathcal{U}_k$, and the uniform accretive gap
  $$
  \operatorname{Re} M_k(U) \ge \gamma_k I > 0 \implies \|M_k(U)^{-1}\|_{\mathrm{op}} \le \gamma_k^{-1}, \qquad \Gamma_k := \gamma_k^{-1/2}, \tag{8}
  $$
  together with an absolutely summable open-word decomposition $M_k(U)^{-1} = \sum_w A_{k,w}(U)$ (`open_covariance_supplier.md` L500--506), where each open word $w$ has connected lattice link-path support $S(w) \subset \Lambda_k$ containing the sites $x(i), x(j)$ of its nonzero entries and $S_{k,w}(U) := A_{k,w}(U) C_k^{-1}$ ($S_k(U) := (C_k M_k(U))^{-1} = \sum_w S_{k,w}(U)$) satisfies the open-word jet-and-tree-weighted row bound
  $$
  \|S_k\|_{1,\alpha_k;\,\mathcal{J}_k} := \max_{i \in \mathcal{I}_k}\sum_{w,\, j \in \mathcal{I}_k} e^{\alpha_k \tau_k(S(w))}\,\bigl\|(S_{k,w})_{ij}\bigr\|_{\mathcal{J}_k(S(w))} \le \mathcal{C}_{S,k} < \infty
  $$
  (which automatically bounds the fixed-$U$ scalar row sum $\|S_k\|_{1,\alpha_k} := \max_{i\in\mathcal{I}_k}\sup_{U\in\mathcal{T}_k}\sum_{j\in\mathcal{I}_k}|S_k(U)_{ij}|e^{\alpha_k \tau_k(\{x(i),x(j)\})} \le \mathcal{C}_{S,k}$).
  **Complete gauge-read clauses required for the rooted gauge-jet conclusions:** Each coefficient in the open-word representation is independent of every gauge link outside its declared support. Products with $Q_{L_k}$, $c_{L_k}^{-1}$, and every original source row in $F_k$ must have absolutely summable supported representations with all their gauge reads included, including block transport paths and coefficient dependence. For the complete products $R_k=\sum_w R_{k,w}$ and $S_kF_k^T=\sum_w H_{k,w}$ in (17), their endpoint row sums at rate $\alpha_k$, with the same ordered gauge-jet norms, must be finite uniformly in the fine volume. The resulting constants may depend on $L_k$, the admitted gauge tube, the jet order and threshold, and the source book. Uniform control of those dependencies along an actual trajectory remains a separate supplier obligation.

  **Paid common-root product supplier:** The supported shift/product prices used in (5) and (17) must already cover moving every ordered derivative direction from its word or vertex origin to the common origin of the full support union. The constant-one factorially weighted jet product estimate is valid on a common origin and common gauge domain; the original polynomial-growing direction bounds require an additional transport price when origins differ. That price, the common regularity domain and normal differentiability, and a separate positive support-exponent reserve must be supplied before the Step 1 root-branch estimate is used. The coefficient norm bounds and numerical majorants in (5), (17), and (18) must be the resulting paid common-root prices, and must satisfy the weighted product majorization used in Step 1 for each connected union and every root placement. The physical coefficient values remain unchanged. The endpoint-to-site exponential count following (17) pays only the count of origins; it cannot be reused to pay derivative-direction transport. This additional hypothesis applies to the shift step independently of the residual-forest clause. The precise original distinction is in `n1/research/october_route_20261125/w5_soul_step/gauge/complete_grassmann_cluster_bounds.md`, Eqs. (7) and (11)--(12), at commit `2bc49aaff6fcbe8e9540c05a3938772989327073`, blob `f108388de21c0fa1cf7688ce0e691f41c31aa36f`. No availability of these separate reserves on the physical trajectory is asserted here.

  **Complete forest gauge-jet supplier:** Every interpolated residual Pfaffian in the connected Grassmann forest expansion, including the one-vertex term with no tree edge, must admit an absolutely normally convergent decomposition into supported coefficient atoms. Its atoms retain all gauge reads of all residual covariance factors, all source and interaction coefficients, and all ordered gauge derivatives. The assigned connected support contains their union, with every required connecting path paid in its tree weight. After absolute summation over these atoms and all root placements, the per-forest majorants of `connected_majorana_log.md` Sections 3--4, Eqs. (18)--(22) must remain valid in the rooted gauge-jet norm (5), with the stated $\Gamma_k$ and $\mathcal C_{S,k}$. This is an explicit additional hypothesis for (25), (26), and the rooted version of (44). The pointwise Gram-Pfaffian bound alone supplies neither this support statement nor its jet and tree-weight budget. The support audit in `../07/integration_scope_correction_20261212.md` exhibits the omitted gauge-read mechanism. All vertices are jointly even in the complete physical and retained Grassmann algebra; vertices odd in the fluctuation variables and odd in exterior source variables remain included.

- **Hypothesis `H-10` (Source-Stable Tagged Conditional Gauge Chart, `cliff40-10`):** Let $\rho_k(U) > 0$ be the incoming scale-$k$ gauge body, let $f_k(U) > 0$ be the source-free fluctuation Pfaffian-interaction factor (Lemma 2.1 below), and let
  $$
  \rho_{k-1}(V) := \int K^{\mathrm{g}}_k(U, V)\,\rho_k(U) f_k(U)\,\mathrm{d}U > 0, \qquad \nu_{k,V}(\mathrm{d}U) := \frac{K^{\mathrm{g}}_k(U, V)\,\rho_k(U) f_k(U)}{\rho_{k-1}(V)}\,\mathrm{d}U \tag{9}
  $$
  be the normalized source-free conditional gauge law at coarse field $V$. Whenever a polymer-decomposed exponent $\mathcal{E}(U; \chi, \eta, J_{\mathrm{comm}})$ has zero source-free body $\mathcal{E}(U; 0, 0, 0) = 0$ and satisfies $\|\mathcal{E}\|_{h_{k-1}, \boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1};\, \alpha'_k, \mathcal{J}_k} \le \delta_{\mathrm{cond},k}$ inside the conditional cluster-expansion budget, the conditional cumulant generating functional satisfies the exact two-gas logarithm subtraction identity
  $$
  \log \int \nu_{k,V}(\mathrm{d}U)\,\exp\!\bigl(\mathcal{E}(U; \chi, \eta, J_{\mathrm{comm}})\bigr) = \operatorname{Log}\bigl(\mathcal{R}_k, w_k(V; \chi, \eta, J_{\mathrm{comm}})\bigr) - \operatorname{Log}\bigl(\mathcal{R}_k, w_k(V; 0, 0, 0)\bigr), \tag{10}
  $$
  and obeys the rooted coarse polymer-jet bound
  $$
  \Bigl\|\log \int \nu_{k,V}(\mathrm{d}U)\,e^{\mathcal{E}(U; \cdot)}\Bigr\|_{h_{k-1}, \boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1};\, \alpha_{k-1}, \mathcal{J}_{k-1}} \le C_{\mathrm{cond},k}\,\|\mathcal{E}\|_{h_{k-1}, \boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1};\, \alpha'_k, \mathcal{J}_k} \tag{11}
  $$
  (with $C_{\mathrm{cond},k} = 8/3$ on the affine-difference stability disc of `cliff40-10` Eq. (21)).

---

## 2. Theorem 1: Coefficientwise Norm Transport, Canonical Rescalings, One-Step Radius Loss, and Full Denominator Response

Write the incoming scale-$k$ joint generating functional as
$$
\mathcal{Z}_k(U, \psi; \eta, J_{\mathrm{comm}}) = \rho_k(U)\,\exp\!\Bigl(-\frac{1}{2}\psi^T C_k D_k(U)\psi + \eta^T F_k(U)\psi - W_k(U, \psi; \eta, J_{\mathrm{comm}})\Bigr), \tag{12}
$$
where $W_k(U, \psi; \eta, J_{\mathrm{comm}}) = W^{\circ}_k(U, \psi) + \Delta W^{\mathrm{src}}_k(U, \psi; \eta, J_{\mathrm{comm}})$ splits into the source-free interaction $W^{\circ}_k(U, \psi) := W_k(U, \psi; 0, 0)$ (with $\flat W^{\circ}_k = 0$) and the source-carrying remainder $\Delta W^{\mathrm{src}}_k(U, \psi; 0, 0) \equiv 0$.

Define the coarse-to-fine Schur prolongation $R_k(U)$, fluctuation skew covariance $S_k(U)$, Gaussian coarse operator $D'_{k-1,\mathrm{Gauss}}(U)$, and odd source-field translation $\Psi_{\mathrm{shift},k}(U; \chi, \eta)$ by
$$
\begin{aligned}
R_k(U) &:= L_k^{-1/2} M_k(U)^{-1} Q_{L_k}(U)^T c_{L_k}(U)^{-1}, \qquad S_k(U) := \bigl(C_k M_k(U)\bigr)^{-1} = M_k(U)^{-1} C_k^{-1}, \\
D'_{k-1,\mathrm{Gauss}}(U) &:= c_{L_k}(U)^{-1} - L_k^{-1} c_{L_k}(U)^{-1} Q_{L_k}(U) M_k(U)^{-1} Q_{L_k}(U)^T c_{L_k}(U)^{-1}, \\
\Psi_{\mathrm{shift},k}(U; \chi, \eta) &:= R_k(U)\chi - S_k(U) F_k(U)^T \eta.
\end{aligned} \tag{13}
$$

### Lemma 2.1 (Exact Fluctuation Schur Pushforward and Reality Preservation)

Assume `H-01` and `H-04`, and assume that on $\mathcal{U}_k$ the source-free fluctuation expectation satisfies $\langle e^{-W^{\circ}_k(U, \psi')}\rangle_{M_k(U)} > 0$ (which holds automatically whenever $|W^{\circ}_k(U)|_{\Gamma_k} \le w_k < \log 2$ by `w1_body_soul` Corollary S.7, or under the rooted tree-forest smallness condition $8 e \mathcal{C}_{\mathrm{tree},k}\|W^{\circ}_k\|_{h_{\mathrm{int},k}; \alpha_k} < 1$ of `connected_majorana_log.md` Sections 3--4, Eqs. (18)--(22) & (24) with strict Cauchy collar $h_{\mathrm{int},k} \ge 2\Gamma_k = 2\gamma_k^{-1/2}$). Then:

1. The source-free fluctuation density factor
   $$
   f_k(U) := \det\bigl(c_{L_k}(U)\bigr)^{1/2}\,\frac{\operatorname{Pf}(C_k M_k(U))}{\operatorname{Pf}(C_k)}\,\bigl\langle e^{-W^{\circ}_k(U, \psi')}\bigr\rangle_{M_k(U)} \tag{14}
   $$
   is strictly positive on $\mathcal{U}_k$, with $\operatorname{Pf}(C_k M_k(U))/\operatorname{Pf}(C_k) = (\det M_k(U))^{1/2} \ge \gamma_k^{6|\Lambda_k|} > 0$ **regardless of whether $\det D_k(U)$ vanishes**.
2. Coefficientwise in all degrees of $(\chi, \eta, J_{\mathrm{comm}})$, the fluctuation Berezin integral equals
   $$
   \int \mathrm{d}_{C_k}\psi\, K^{\mathrm{f}}_{L_k}(\chi, \psi; U)\,\mathcal{Z}_k(U, \psi; \eta, J_{\mathrm{comm}}) = \rho_k(U) f_k(U)\,\exp\!\Bigl(-\Phi^{\mathrm{fluc}}_{k-1}(U; \chi, \eta, J_{\mathrm{comm}})\Bigr), \tag{15}
   $$
   where $\Phi^{\mathrm{fluc}}_{k-1}(U; 0, 0, 0) = 0$ and
   $$
   \begin{aligned}
   -\Phi^{\mathrm{fluc}}_{k-1}(U; \chi, \eta, J_{\mathrm{comm}}) &= -\frac{1}{2}\chi^T C_{k-1} D'_{k-1,\mathrm{Gauss}}(U)\chi + \eta^T F_k(U) R_k(U)\chi - \frac{1}{2}\eta^T F_k(U) S_k(U) F_k(U)^T \eta \\
   &\quad + \log \frac{\bigl\langle \exp\!\bigl(-W_k(U, \psi' + \Psi_{\mathrm{shift},k}(U; \chi, \eta); \eta, J_{\mathrm{comm}})\bigr)\bigr\rangle_{M_k(U)}}{\bigl\langle \exp\!\bigl(-W^{\circ}_k(U, \psi')\bigr)\bigr\rangle_{M_k(U)}}.
   \end{aligned} \tag{16}
   $$
3. If $W_k \in \mathcal{J}$ (for real $J_{\mathrm{comm}}$), then $\Phi^{\mathrm{fluc}}_{k-1}(U; \cdot) \in \mathcal{J}(\eta, \chi)$ for every real $U \in \mathcal{U}_k$.

**Proof.** Expand the quadratic and linear terms in $\psi$ inside $K^{\mathrm{f}}_{L_k}(\chi, \psi; U)\,\exp(-\frac{1}{2}\psi^T C_k D_k\psi + \eta^T F_k\psi)$. Since $c_{L_k}$ is symmetric spin-trivial ($c_{L_k} C_{k-1} = C_{k-1} c_{L_k}$) and $Q_{L_k}^T C_{k-1} = C_k Q_{L_k}^T$, the matrix $A_c := C_{k-1} c_{L_k}^{-1}$ is antisymmetric and the two cross terms in $-\frac{1}{2}(\chi - L_k^{-1/2} Q_{L_k}\psi)^T A_c (\chi - L_k^{-1/2} Q_{L_k}\psi)$ are equal:
$$
\frac{1}{2}\chi^T A_c (L_k^{-1/2} Q_{L_k}\psi) + \frac{1}{2}(L_k^{-1/2} Q_{L_k}\psi)^T A_c \chi = (L_k^{-1/2} Q_{L_k}\psi)^T A_c \chi = \psi^T \bigl(C_k L_k^{-1/2} Q_{L_k}^T c_{L_k}^{-1}\chi\bigr),
$$
because $x^T A_c y = y^T A_c x$ for odd columns $x, y$ and antisymmetric $A_c$. Meanwhile $\eta^T F_k \psi = -\psi^T F_k^T \eta$ since $\eta$ and $\psi$ are odd. Thus the combined Gaussian+linear exponent is
$$
-\frac{1}{2}\psi^T A_k \psi + \psi^T \xi - \frac{1}{2}\chi^T C_{k-1} c_{L_k}^{-1}\chi, \qquad A_k := C_k M_k(U), \quad \xi := C_k L_k^{-1/2} Q_{L_k}^T c_{L_k}^{-1}\chi - F_k^T \eta.
$$
By translation invariance of Berezin integration (`w1_body_soul` (B1)), substituting $\psi = \psi' + A_k^{-1}\xi$ gives $A_k^{-1}\xi = M_k^{-1} C_k^{-1}(C_k L_k^{-1/2} Q_{L_k}^T c_{L_k}^{-1}\chi - F_k^T \eta) = R_k\chi - S_k F_k^T \eta = \Psi_{\mathrm{shift},k}(U;\chi,\eta)$, cancels the linear $\psi'$ term, and adds $-\frac{1}{2}\xi^T A_k^{-1}\xi$ to the exponent. Writing $\xi = \xi_1 + \xi_2$ with $\xi_1 = C_k L_k^{-1/2} Q_{L_k}^T c_{L_k}^{-1}\chi$ and $\xi_2 = -F_k^T \eta$:
- $-\frac{1}{2}\xi_1^T A_k^{-1}\xi_1 - \frac{1}{2}\chi^T C_{k-1} c_{L_k}^{-1}\chi = -\frac{1}{2}\chi^T C_{k-1} D'_{k-1,\mathrm{Gauss}}(U)\chi$ since $C_k^T M_k^{-1} C_k^{-1} C_k = -C_k M_k^{-1}$ and $Q_{L_k} C_k = C_{k-1} Q_{L_k}$;
- $-\frac{1}{2}(\xi_1^T A_k^{-1}\xi_2 + \xi_2^T A_k^{-1}\xi_1) = -\xi_2^T A_k^{-1}\xi_1 = (F_k^T \eta)^T M_k^{-1} L_k^{-1/2} Q_{L_k}^T c_{L_k}^{-1}\chi = +\eta^T F_k(U) R_k(U)\chi$ since $A_k^{-1} = S_k$ is antisymmetric and $\xi_1, \xi_2$ are odd;
- $-\frac{1}{2}\xi_2^T A_k^{-1}\xi_2 = -\frac{1}{2}(-F_k^T \eta)^T S_k (-F_k^T \eta) = -\frac{1}{2}\eta^T F_k(U) S_k(U) F_k(U)^T \eta$.

Factoring out $\det(c_{L_k})^{1/2}\,[\operatorname{Pf}(C_k M_k)/\operatorname{Pf}(C_k)]\,\langle e^{-W^{\circ}_k}\rangle_{M_k} = f_k(U)$ yields (15)--(16), where strict positivity of $\operatorname{Pf}(C_k M_k)/\operatorname{Pf}(C_k) = (\det M_k)^{1/2} \ge \gamma_k^{6|\Lambda_k|}$ follows from `w1_body_soul` Lemma S.9 (`H-04` supplies $\operatorname{Re} M_k \ge \gamma_k I > 0$ and $\overline{M_k} = B_k M_k B_k^{-1}$). Notice that at $(\chi, \eta, J_{\mathrm{comm}}) = (0, 0, 0)$, the ratio inside the logarithm in (16) has body $1$, so its logarithm is a well-defined power series in $(\chi, \eta, J_{\mathrm{comm}})$ vanishing at the origin. Reality preservation $J(\Phi^{\mathrm{fluc}}_{k-1}) = \Phi^{\mathrm{fluc}}_{k-1}$ follows from (1) and `w1_body_soul` Proposition R.5(b),(d) extended to $\mathcal{G}(\eta, \chi, \psi)$. $\square$

---

### Theorem 1 (One-Step Coefficientwise Source-Radius Transport and Zero Omitted Denominator Response)

Assume `H-01`, `H-04`, and `H-10` at step $k \to k-1$. Split the fluctuation radius $h_k = h_{\mathrm{int},k} + h_{\mathrm{shift},k}$ with **strict Cauchy collar** $h_{\mathrm{int},k} \ge 2\Gamma_k = 2\gamma_k^{-1/2}$ and $h_{\mathrm{shift},k} > 0$, fix an intermediate tree-decay rate $0 \le \alpha'_k < \alpha_k$, and use the complete supported product representations $R_k(U) = \sum_w R_{k,w}(U)$ and $S_k(U) F_k(U)^T = \sum_w H_{k,w}(U)$ required by the strengthened `H-04`. Their supports contain the source and block coefficient reads as well as the covariance words. Define the **open-word gauge-jet and tree-decay shift constants** on $\mathcal{T}_k$ as the maximum of the endpoint-anchored and site-pinned open-word jet sums at decay rate $\alpha'_k$:
$$
\begin{aligned}
\kappa^{\mathrm{jet}}_{R,k} &:= \max\!\left(\max_{i \in \mathcal{I}_k}\sum_{w,\, p \in \mathcal{I}_{k-1}} e^{\alpha'_k \tau_k(S(w))}\bigl\|(R_{k,w})_{ip}\bigr\|_{\mathcal{J}_k(S(w))},\; \max_{z \in \Lambda_k}\sum_{\substack{w : S(w) \ni z \\ i \in \mathcal{I}_k,\, p \in \mathcal{I}_{k-1}}} e^{\alpha'_k \tau_k(S(w))}\bigl\|(R_{k,w})_{ip}\bigr\|_{\mathcal{J}_k(S(w))}\right), \\
\kappa^{\mathrm{jet}}_{SF,k} &:= \max\!\left(\max_{i \in \mathcal{I}_k}\sum_{w,\, a \in \mathcal{A}_{\mathrm{odd}}} e^{\alpha'_k \tau_k(S(w))}\bigl\|(H_{k,w})_{ia}\bigr\|_{\mathcal{J}_k(S(w))},\; \max_{z \in \Lambda_k}\sum_{\substack{w : S(w) \ni z \\ i \in \mathcal{I}_k,\, a \in \mathcal{A}_{\mathrm{odd}}}} e^{\alpha'_k \tau_k(S(w))}\bigl\|(H_{k,w})_{ia}\bigr\|_{\mathcal{J}_k(S(w))}\right),
\end{aligned} \tag{17}
$$
These constants dominate the fixed-$U$ row constants $\kappa_{R,k}:=\sup_{U\in\mathcal T_k}\|R_k(U)\|_{\infty,1}$ and $\kappa_{SF,k}:=\sup_{U\in\mathcal T_k}\|S_k(U)F_k(U)^T\|_{\infty,1}$, where $\|A\|_{\infty,1}:=\max_i\sum_j|A_{ij}|$. Their volume-uniform finiteness uses the complete product-row hypothesis, not only the covariance row bound. For example, on the four-dimensional fine torus,
$$
\begin{aligned}
&\max_{z\in\Lambda_k}\sum_{\substack{w:S(w)\ni z\\i\in\mathcal I_k,\,p\in\mathcal I_{k-1}}}
 e^{\alpha'_k\tau_k(S(w))}\|(R_{k,w})_{ip}\|_{\mathcal J_k(S(w))}\\
&\quad\le
12\left(\frac{1+e^{-(\alpha_k-\alpha'_k)}}{1-e^{-(\alpha_k-\alpha'_k)}}\right)^4
\max_{i\in\mathcal I_k}\sum_{w,p}
 e^{\alpha_k\tau_k(S(w))}\|(R_{k,w})_{ip}\|_{\mathcal J_k(S(w))}.
\end{aligned}
$$
Indeed, $z,x(i)\in S(w)$ implies $\tau_k(S(w))\ge\tau_k(\{z,x(i)\})$. The sum over the twelve spin-color rows at each fine site is bounded by twelve times the four-dimensional integer-lattice exponential distance sum, which is the displayed fourth power. The identical argument applies to $H_{k,w}$ with the complete sum over original source labels $a$. No translation invariance is needed. The earlier estimate using only $(\tau+1)e^{-(\alpha_k-\alpha'_k)\tau}$ omitted this site count and was not valid as stated.

Assume the incoming interaction $W_k$ satisfies the connected tree-forest bound (`connected_majorana_log.md` Sections 3--4, Eqs. (18)--(22))
$$
\varepsilon_{W,k} := \|W_k\|_{h_k, \boldsymbol{\rho}_k, \mathbf{r}_k;\, \alpha_k, \mathcal{J}_k} < \frac{1}{16 e\,\mathcal{C}_{\mathrm{tree},k}}, \qquad \mathcal{C}_{\mathrm{tree},k} := \max\bigl(1,\, h_{\mathrm{int},k}^{-2}\mathcal{C}_{S,k}\bigr). \tag{18}
$$
Let $(h_{k-1}, \boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1})$ be scale-$(k-1)$ radii satisfying the **rooted polymer-jet one-step shift and conditional-loss admissibility inequalities**:
$$
2\Bigl(\kappa^{\mathrm{jet}}_{R,k}\,h_{k-1} + \kappa^{\mathrm{jet}}_{SF,k}\sup_{a \in \mathcal{A}_{\mathrm{odd}}} \rho_{a,k-1}\Bigr) \le h_{\mathrm{shift},k}, \tag{19}
$$
(whereas in the unrooted global fixed-$U$ norm Eq. (4) without polymer re-rooting or gauge jets, the factor-$1$ condition $\kappa_{R,k} h_{k-1} + \kappa_{SF,k}\sup_{a \in \mathcal{A}_{\mathrm{odd}}} \rho_{a,k-1} \le h_{\mathrm{shift},k}$ suffices),
$$
\rho_{a,k-1} \le (1 - \eta_{\mathrm{loss},k})\,\rho_{a,k} \quad (\forall a \in \mathcal{A}_{\mathrm{odd}}), \qquad r_{\alpha,k-1} \le (1 - \eta_{\mathrm{loss},k})\,r_{\alpha,k} \quad (\forall \alpha \in \mathcal{A}_{\mathrm{even}}), \tag{20}
$$
with $\eta_{\mathrm{loss},k}\in[0,1)$ and with the complete exponent admitted to `H-10`. An explicit sufficient condition, in the same rooted gauge-jet norm at the selected radii, is
$$
\|\mathcal E^{\mathrm{Gauss}}_k\|_{h_{k-1},\boldsymbol\rho_{k-1};\alpha'_k,\mathcal J_k}
+4\varepsilon_{W,k}\le\delta_{\mathrm{cond},k},
$$
where $\mathcal E^{\mathrm{Gauss}}_k$ is the entire quadratic Schur exponent in (16), including every gauge-dependent local $\chi$-quadratic coefficient. The supported product bounds and this budget are explicit conditional requirements. A source monomial of degree $|A|+|\mathbf m|\ge1$ contracts by at least $1-\eta_{\mathrm{loss},k}$, but shrinking source radii does not shrink source-free $\chi$-terms. Their admission must be paid at the chosen $h_{k-1}$.

Then the coarse joint generating functional after conditional gauge integration,
$$
\mathcal{Z}_{k-1}(V, \chi; \eta, J_{\mathrm{comm}}) := \int K^{\mathrm{g}}_k(U, V)\,\mathrm{d}U \int \mathrm{d}_{C_k}\psi\, K^{\mathrm{f}}_{L_k}(\chi, \psi; U)\,\mathcal{Z}_k(U, \psi; \eta, J_{\mathrm{comm}}), \tag{21}
$$
satisfies all of the following:

1. **Exact Factorization with Un-Omitted Conditional Denominator:** For every $V \in \mathcal{U}_{k-1}$,
   $$
   \mathcal{Z}_{k-1}(V, \chi; \eta, J_{\mathrm{comm}}) = \rho_{k-1}(V)\,\exp\!\Bigl(-\Phi_{k-1}(V, \chi; \eta, J_{\mathrm{comm}})\Bigr), \qquad \Phi_{k-1}(V, 0; 0, 0) = 0, \tag{22}
   $$
   where $\rho_{k-1}(V) = Z_{k,\mathrm{cond}}(V; 0, 0, 0) = \int K^{\mathrm{g}}_k(U,V)\rho_k(U)f_k(U)\,\mathrm{d}U > 0$ is strictly positive and independent of $(\chi, \eta, J_{\mathrm{comm}})$, while
   $$
   \begin{aligned}
   \Phi_{k-1}(V, \chi; \eta, J_{\mathrm{comm}}) &= -\Bigl[\log Z_{k,\mathrm{cond}}(V; \chi, \eta, J_{\mathrm{comm}}) - \log Z_{k,\mathrm{cond}}(V; 0, 0, 0)\Bigr] \\
   &= -\Bigl[\operatorname{Log}\bigl(\mathcal{R}_k, w_k(V; \chi, \eta, J_{\mathrm{comm}})\bigr) - \operatorname{Log}\bigl(\mathcal{R}_k, w_k(V; 0, 0, 0)\bigr)\Bigr].
   \end{aligned} \tag{23}
   $$
   In particular, for every ordered coarse gauge derivative $D_V^{\boldsymbol{A}}$ (`leftDerivs`), differentiating (23) retains the **complete conditional denominator response**: for example, at first order in a chart log-density derivative $\ell_V(U) := D_V^A \log(K^{\mathrm{g}}_k(U,V)\rho_k(U)f_k(U))$,
   $$
   D_V^A \Phi_{k-1}(V, \chi; \eta, J_{\mathrm{comm}}) = \frac{\mathbb{E}_{\nu_{k,V}}\bigl[(D_V^A \Phi^{\mathrm{fluc}}_{k-1} - \ell_V)\,e^{-\Phi^{\mathrm{fluc}}_{k-1}}\bigr]}{\mathbb{E}_{\nu_{k,V}}\bigl[e^{-\Phi^{\mathrm{fluc}}_{k-1}}\bigr]} + \mathbb{E}_{\nu_{k,V}}[\ell_V], \tag{24}
   $$
   whose linearization in $\mathcal{S} := -\Phi^{\mathrm{fluc}}_{k-1}$ is $-\mathbb{E}_{\nu_{k,V}}[D_V^A \mathcal{S}] - \operatorname{Cov}_{\nu_{k,V}}(\ell_V, \mathcal{S})$, cancelling disconnected volume terms via $+\mathbb{E}_{\nu_{k,V}}[\ell_V]$ (`-\log Z_{k,\mathrm{cond}}(V;0)`).

2. **Explicit Coefficientwise Transport Bound:** Split $-\Phi^{\mathrm{fluc}}_{k-1} = \mathcal{E}^{\mathrm{Gauss}}_k + \mathcal{E}^{\mathrm{int}}_k$, where $\mathcal{E}^{\mathrm{Gauss}}_k$ is the quadratic $(\chi, \eta)$ Schur exponent in (16) (decomposed with all gauge reads under the strengthened `H-04`, including the local contact $-\frac{1}{2}\chi^T C_{k-1} c_{L_k}(U)^{-1}\chi$) and $\mathcal{E}^{\mathrm{int}}_k$ is the connected fluctuation log-ratio in (16). Under (18)--(20):
   $$
   \|\mathcal{E}^{\mathrm{int}}_k\|_{h_{k-1}, \boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1};\, \alpha'_k, \mathcal{J}_k} \le \frac{2\varepsilon_{W,k}}{1 - 8 e\,\mathcal{C}_{\mathrm{tree},k}\varepsilon_{W,k}} \le 4\varepsilon_{W,k}, \tag{25}
   $$
   and after conditional gauge integration (`H-10` Eq. (11)), the scale-$(k-1)$ effective action $\Phi_{k-1}(V, \chi; \eta, J_{\mathrm{comm}}) = \frac{1}{2}\chi^T C_{k-1} D_{k-1}(V)\chi - \eta^T F_{k-1}(V)\chi + W_{k-1}(V, \chi; \eta, J_{\mathrm{comm}})$ has its complete coefficient norm bounded by
   $$
   \|\Phi_{k-1}\|_{h_{k-1},\boldsymbol\rho_{k-1},\mathbf r_{k-1};\alpha_{k-1},\mathcal J_{k-1}}
   \le C_{\mathrm{cond},k}\Bigl(
   \|\mathcal E^{\mathrm{Gauss}}_k\|_{h_{k-1},\boldsymbol\rho_{k-1};\alpha'_k,\mathcal J_k}
   +4\varepsilon_{W,k}\Bigr). \tag{26}
   $$

3. **Canonical Physical Rescaling Law:** In dimensionless scale-$k$ lattice source coordinates $\tilde{s}_{\alpha,k} = a_k^{4-\Delta_\alpha} Z_{\alpha,k} s_\alpha$ (Eq. (3)), the corresponding dimensionless source radii $\tilde{r}_{\alpha,k} := a_k^{4-\Delta_\alpha} |Z_{\alpha,k}|\,r_{\alpha,k}$ obey the following exact recurrence when equality is chosen in (20), assuming $Z_{\alpha,k}$ and $Z_{\alpha,k-1}$ are nonzero
   $$
   \tilde{r}_{\alpha,k-1} = L_k^{4 - \Delta_\alpha}\,\frac{|Z_{\alpha,k-1}|}{|Z_{\alpha,k}|}\,(1 - \eta_{\mathrm{loss},k})\,\tilde{r}_{\alpha,k}, \tag{27}
   $$
   giving canonical RG dilation factors $L_k^{5/2}$ ($\Delta_\lambda = 3/2$), $L_k^1$ ($\Delta_{\bar\psi\psi} = 3$), $L_k^{1/2}$ ($\Delta_{S_\mu} = 7/2$), and $L_k^0$ ($\Delta_{T_{\mu\nu}} = \Delta_{\mathrm{brk}} = 4$), while in fixed physical continuum units the selected radius satisfies $r_{\alpha,k-1} = (1 - \eta_{\mathrm{loss},k}) r_{\alpha,k}$. For smaller admissible radii in (20), both equalities are replaced by the corresponding upper bounds.

**Proof.**
*(Step 1: Submultiplicative open-word translation bound and rooted $(1 + m)$ re-rooting factor $2$.)* In the global fixed-$U$ norm Eq. (4), each fine component $\Psi_{\mathrm{shift},k}(U; \chi, \eta)_i = \sum_p R_k(U)_{ip}\chi_p - \sum_a (S_k(U)F_k(U)^T)_{ia}\eta_a$ obeys $|\Psi_{\mathrm{shift},k}(U; \chi, \eta)_i|_{h_{k-1}, \boldsymbol{\rho}_{k-1}} \le \kappa_{R,k} h_{k-1} + \kappa_{SF,k}\sup_a \rho_{a,k-1}$ directly (`SourceRadiusTransportSaturation.lean` Theorem `shift_substitution_budget_admissible`). For the **rooted polymer-jet norm Eq. (5)** (with degree sums outside $\max_{x \in \Lambda_k}$), fix incoming degrees $(p, q)$ first and write $\varepsilon_{p,q}$ for the $(p, q)$ degree-slice norm of $W_k$, so $\sum_{p=0}^{n_k}\sum_{q=0}^{\infty} \varepsilon_{p,q} = \|W_k\|_{h_k, \boldsymbol{\rho}_k, \mathbf{r}_k;\, \alpha_k, \mathcal{J}_k} = \varepsilon_{W,k}$. Expanding each $(p, q)$ polymer term $(X, K_{X; I, A, \mathbf{m}})$ ($|I| = p$, $|A| + |\mathbf{m}| = q$) under $(\psi' + \Psi_{\mathrm{shift},k})_I = \sum_{I_1 \sqcup I_2 = I} \pm \psi'_{I_1}(\Psi_{\mathrm{shift},k})_{I_2}$ and fixing the shifted $(\chi, \eta)$ leg counts $(m_1, m_2)$ ($m_1 + m_2 = m = |I_2| \le p$, leaving $p' = p - m$ fluctuation legs and $q' = q + m_2$ source legs) *before* taking $\max_{z \in \Lambda_k}$, expanding the $m$ shifted factors into open words $w_1, \dots, w_m$ forms polymers supported on the connected union $\widetilde{X} := X \cup \bigcup_{r=1}^m S(w_r)$, with $\tau_k(\widetilde{X}) \le \tau_k(X) + \sum_{r=1}^m \tau_k(S(w_r))$ and the paid common-root product majorization explicitly assumed in the strengthened `H-04`. The bare word-root jet norms in `open_covariance_supplier.md` do not supply that estimate without the separate origin-transport payment. Setting $\Delta_{\mathrm{shift},k} := \kappa^{\mathrm{jet}}_{R,k} h_{k-1} + \kappa^{\mathrm{jet}}_{SF,k}\sup_a \rho_{a,k-1}$, a lattice root $z \in \widetilde{X}$ belongs either to $X$ (**branch $0$**: fix $X \ni z$ first at slice cost $\le \varepsilon_{p,q}/h_k^p$, then sum all $\binom{p}{m}\binom{m}{m_1}$ choices of shifted legs and endpoint-anchored open words) or to $S(w_r)$ for some $1 \le r \le m$ (**branch $r$**: sum $(w_r, i_r, p_r\text{ or }a_r)$ over $S(w_r) \ni z$ via the site-pinned clause of (17), pinning $x(i_r) \in X$, then sum $X \ni x(i_r)$ at slice cost $\le \varepsilon_{p,q}/h_k^p$ and sum the remaining $m - 1$ endpoint-anchored legs). Each of the $(1 + m)$ root-pinning branches contributes at most $\binom{p}{m}\binom{m}{m_1} h_{\mathrm{int},k}^{p-m}(\kappa^{\mathrm{jet}}_{R,k} h_{k-1})^{m_1}(\kappa^{\mathrm{jet}}_{SF,k}\sup_a \rho_{a,k-1})^{m_2}(\varepsilon_{p,q}/h_k^p)$ to the $(p - m, m_1, q + m_2)$ degree-slice maximum over $z \in \Lambda_k$. Summing over the $(1 + m) \le 2^m$ branches (`SourceRadiusTransportSaturation.lean` Theorem `rooted_shift_branch_budget_admissible`), then over $m_1 + m_2 = m$ (giving $(1 + m)\Delta_{\mathrm{shift},k}^m \le (2\Delta_{\mathrm{shift},k})^m \le h_{\mathrm{shift},k}^m$ by (19)), then over $0 \le m \le p$ (using $\sum_{m=0}^p \binom{p}{m} h_{\mathrm{int},k}^{p-m} h_{\mathrm{shift},k}^m = (h_{\mathrm{int},k} + h_{\mathrm{shift},k})^p = h_k^p$), and finally over $(p, q)$ together with (20) on explicit $(\eta, J_{\mathrm{comm}})$ legs proves that $\widehat{W}_k(\psi'; \chi, \eta, J_{\mathrm{comm}}) := W_k(U, \psi' + \Psi_{\mathrm{shift},k}; \eta, J_{\mathrm{comm}})$ satisfies
$$
\|\widehat{W}_k\|_{h_{\mathrm{int},k};\, h_{k-1}, \boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1};\, \alpha'_k, \mathcal{J}_k} \le \sum_{p=0}^{n_k}\sum_{q=0}^{\infty} \varepsilon_{p,q} = \|W_k\|_{h_k, \boldsymbol{\rho}_k, \mathbf{r}_k;\, \alpha_k, \mathcal{J}_k} = \varepsilon_{W,k}.
$$

*(Step 2: Connected fluctuation cumulant difference under strict Cauchy collar $h_{\mathrm{int},k} \ge 2\Gamma_k$.)* By `connected_majorana_log.md` Sections 3--4, Eqs. (18)--(22) (pointwise, and in full supported gauge jets only under the complete forest clause of the strengthened `H-04`), the strict Cauchy collar $h_{\mathrm{int},k} \ge 2\Gamma_k$ guarantees $h_{\mathrm{int},k} - \Gamma_k \ge \frac{1}{2} h_{\mathrm{int},k} > 0$ -- avoiding any division by zero at $h_{\mathrm{int},k} = \Gamma_k$ -- and yields $h_{\mathrm{int},k}(h_{\mathrm{int},k} - \Gamma_k) \ge \frac{1}{2} h_{\mathrm{int},k}^2$. Consequently, the geometric tree-series ratio of `connected_majorana_log.md` Eq. (19) satisfies across all exterior degrees:
$$
q := \frac{4\,\varepsilon_{W,k}\,\|S_k\|_{1,\alpha'_k;\,\mathcal{J}_k}}{h_{\mathrm{int},k}(h_{\mathrm{int},k} - \Gamma_k)} \le \frac{8\,\mathcal{C}_{S,k}\,\varepsilon_{W,k}}{h_{\mathrm{int},k}^2} \le 8\,\mathcal{C}_{\mathrm{tree},k}\,\varepsilon_{W,k} < 8 e\,\mathcal{C}_{\mathrm{tree},k}\,\varepsilon_{W,k} < \frac{1}{2}.
$$
Hence both $\log\langle e^{-\widehat{W}_k}\rangle_{M_k}$ and $\log\langle e^{-W^{\circ}_k}\rangle_{M_k}$ expand into absolutely convergent connected tree series (`connected_majorana_log.md` Eqs. (20)--(22), each bounded by $\frac{\varepsilon_{W,k}}{1 - q} \le \frac{\varepsilon_{W,k}}{1 - 8 e\,\mathcal{C}_{\mathrm{tree},k}\varepsilon_{W,k}}$). Subtracting the $(\chi, \eta, J_{\mathrm{comm}}) = (0,0,0)$ evaluation cancels all pure-body $(\chi=\eta=J_{\mathrm{comm}}=0)$ trees identically and bounds the remaining difference $\mathcal{E}^{\mathrm{int}}_k$ by (25). Moreover, every term in $\mathcal{E}^{\mathrm{Gauss,src}}_k$ and in the pure-source part of $\mathcal{E}^{\mathrm{int}}_k$ has source degree $d_{\mathrm{src}} \ge 1$, so shrinking $(\boldsymbol{\rho}_{k-1}, \mathbf{r}_{k-1})$ by $(1 - \eta_{\mathrm{loss},k})$ multiplies its norm by at most $(1 - \eta_{\mathrm{loss},k})$, reducing the source-carrying contribution. The source-free retained-field contribution is separately covered by the complete input budget following (20); source shrinking alone does not imply that budget.

*(Step 3: Conditional gauge integration and denominator response.)* Integrating (15) against $K^{\mathrm{g}}_k(U,V)\,\mathrm{d}U$ and dividing and multiplying by $\rho_{k-1}(V) = \int K^{\mathrm{g}}_k(U,V)\rho_k(U)f_k(U)\,\mathrm{d}U > 0$ gives (22) and the first line of (23). Applying `H-10` Eqs. (10)--(11) to $\mathcal{E} = -\Phi^{\mathrm{fluc}}_{k-1}$ yields the second line of (23) and the coarse polymer-jet bound (26). Differentiating $\Phi_{k-1}(V) = -\log Z_{k,\mathrm{cond}}(V; \chi,\eta,J_{\mathrm{comm}}) + \log Z_{k,\mathrm{cond}}(V; 0,0,0)$ along an ordered direction $A$ immediately yields (24), where $+\mathbb{E}_{\nu_{k,V}}[\ell_V] = D_V^A \log Z_{k,\mathrm{cond}}(V; 0,0,0)$ is the exact conditional denominator derivative. Finally, for equality in (20), (27) follows from (3):
$$
\frac{\tilde{r}_{\alpha,k-1}}{\tilde{r}_{\alpha,k}} = \frac{a_{k-1}^{4-\Delta_\alpha}|Z_{\alpha,k-1}|\,r_{\alpha,k-1}}{a_k^{4-\Delta_\alpha}|Z_{\alpha,k}|\,r_{\alpha,k}} = L_k^{4-\Delta_\alpha}\frac{|Z_{\alpha,k-1}|}{|Z_{\alpha,k}|}(1 - \eta_{\mathrm{loss},k}). \quad \square
$$

> **Obstruction Remark (`NC1` -- Omitting the Conditional Denominator Response):** If one replaces $\Phi_{k-1}(V)$ by $-\log \int K^{\mathrm{g}}_k(U,V)\rho_k(U)f_k(U)e^{-\Phi^{\mathrm{fluc}}_{k-1}}\,\mathrm{d}U$ without subtracting $\log Z_{k,\mathrm{cond}}(V;0,0,0)$ (or differentiates $\int \nu_{k,V}(\mathrm{d}U)(\cdots)$ while ignoring the $V$-dependence of the denominator $\rho_{k-1}(V)$ in $\nu_{k,V}$), then for a fluctuation observable $\mathcal{S}(U)$ and log-density derivative $\ell_V(U)$, one replaces the connected covariance $\operatorname{Cov}_{\nu_{k,V}}(\ell_V, \mathcal{S}) = \mathbb{E}[\ell_V \mathcal{S}] - \mathbb{E}[\ell_V]\mathbb{E}[\mathcal{S}]$ by the unsubtracted product $\mathbb{E}[\ell_V \mathcal{S}]$, introducing an extensive error $\mathbb{E}[\ell_V]\mathbb{E}[\mathcal{S}] = O(|\Lambda_k|)$ that destroys polymer locality and fails even for spatially separated supports (`SourceRadiusTransportSaturation.lean` Theorem `nc1_omitted_denominator_obstruction` and Python check `NC1`).

---

## 3. Theorem 2: Mixed/Quadratic Contacts, Repeated-Insertion Collisions, and Exact Preservation of the Axial/Breaking Source Identity

### 3.1 Exact Contact and Repeated-Insertion Collision Formula for Composite Bilinears

To exhibit all composite-operator contacts explicitly, isolate a family of $m$ commuting bilinear sources $\mathbf{t} = (t_1, \dots, t_m)$ coupling to local/covariant Majorana bilinears $\frac{1}{2}\psi^T C_k \Gamma_{\alpha,k}(U)\psi$ (with $(C_k \Gamma_{\alpha,k}(U))^T = -C_k \Gamma_{\alpha,k}(U)$, such as scalar $\Gamma_S = I$, pseudoscalar $\Gamma_P = \gamma_5$, supercurrent-divergence bilinears, and axial-breaking defects):
$$
\mathcal{B}_{\mathbf{t},k}(U) := \sum_{\alpha=1}^m t_\alpha \Gamma_{\alpha,k}(U), \qquad M_k(U; \mathbf{t}) := M_k(U) + \mathcal{B}_{\mathbf{t},k}(U), \tag{28}
$$
so the fine exponent contains $-\frac{1}{2}\psi^T C_k\bigl(D_k(U) + \mathcal{B}_{\mathbf{t},k}(U)\bigr)\psi + \eta^T F_k(U)\psi - \widetilde{W}_k(U, \psi; \eta, J'_{\mathrm{comm}})$.

### Proposition 3.1 (Complete Pure, Mixed, and Repeated-Insertion Collision Contacts)

Assume `H-01` and `H-04`. On the composite-source polydisc $\sum_{\alpha=1}^m |t_\alpha| \sup_{U\in\mathcal{T}_k}\|\Gamma_{\alpha,k}(U)\|_{\mathrm{op}} \le \frac{1}{2}\gamma_k$, $\operatorname{Re} M_k(U; \mathbf{t}) \ge \frac{1}{2}\gamma_k I > 0$ and the exact fluctuation Berezin integral of the Gaussian+linear+bilinear sector ($\widetilde{W}_k = 0$, with $\widetilde{W}_k \ne 0$ shifting by $M_k(U;\mathbf{t})^{-1}$ via Lemma 2.1) equals $\rho_k(U)\det(c_{L_k})^{1/2}[\operatorname{Pf}(C_k M_k)/\operatorname{Pf}(C_k)]\,\exp\bigl(-\Phi^{\mathrm{fluc,bilin}}_{k-1}(U; \chi, \eta, \mathbf{t})\bigr)$, where:
$$
\begin{aligned}
-\Phi^{\mathrm{fluc,bilin}}_{k-1}(U; \chi, \eta, \mathbf{t}) &= -\frac{1}{2}\chi^T C_{k-1} D'_{k-1,\mathrm{Gauss}}(U)\chi + \eta^T F_k(U) R_k(U)\chi - \frac{1}{2}\eta^T F_k(U) S_k(U) F_k(U)^T \eta \\
&\quad + \frac{1}{2}\operatorname{Tr}\operatorname{Log}\!\Bigl(I + M_k(U)^{-1}\mathcal{B}_{\mathbf{t},k}(U)\Bigr) \\
&\quad - \frac{1}{2}\chi^T R_k(U)^T C_k\,\mathcal{B}_{\mathbf{t},k}(U)\bigl(I + M_k(U)^{-1}\mathcal{B}_{\mathbf{t},k}(U)\bigr)^{-1} R_k(U)\chi \\
&\quad - \eta^T F_k(U) M_k(U)^{-1}\mathcal{B}_{\mathbf{t},k}(U)\bigl(I + M_k(U)^{-1}\mathcal{B}_{\mathbf{t},k}(U)\bigr)^{-1} R_k(U)\chi \\
&\quad + \frac{1}{2}\eta^T F_k(U) M_k(U)^{-1}\mathcal{B}_{\mathbf{t},k}(U)\bigl(I + M_k(U)^{-1}\mathcal{B}_{\mathbf{t},k}(U)\bigr)^{-1} S_k(U) F_k(U)^T \eta.
\end{aligned} \tag{29}
$$
Expanding (29) to first and second order in $\mathbf{t}$ at $\eta = 0$ exhibits every physical composite-source contact:
1. **First-order ($O(t_\alpha)$) tadpole + coarse-bridge pullback:**
   $$
   -\frac{\partial \Phi^{\mathrm{fluc,bilin}}_{k-1}}{\partial t_\alpha}\bigg|_{\mathbf{t}=0, \eta=0} = \underbrace{\frac{1}{2}\operatorname{Tr}\!\bigl(M_k(U)^{-1}\Gamma_{\alpha,k}(U)\bigr)}_{\text{pure-fluctuation tadpole}} \;-\; \underbrace{\frac{1}{2}\chi^T R_k(U)^T C_k \Gamma_{\alpha,k}(U) R_k(U)\chi}_{\text{transported coarse bilinear}}. \tag{30}
   $$
2. **Second-order ($O(t_\alpha t_\beta)$) repeated-insertion collision contact + resolvent bridge:**
   $$
   -\frac{\partial^2 \Phi^{\mathrm{fluc,bilin}}_{k-1}}{\partial t_\alpha \partial t_\beta}\bigg|_{\mathbf{t}=0, \eta=0} = \underbrace{-\frac{1}{2}\operatorname{Tr}\!\bigl(M_k(U)^{-1}\Gamma_{\alpha,k}(U) M_k(U)^{-1}\Gamma_{\beta,k}(U)\bigr)}_{\text{fermionic bubble collision contact}} \;+\; \underbrace{\chi^T R_k(U)^T C_k \Gamma_{\alpha,k}(U) M_k(U)^{-1}\Gamma_{\beta,k}(U) R_k(U)\chi}_{\text{symmetrized in }(\alpha,\beta):\text{ coarse-fluctuation-coarse bridge}}. \tag{31}
   $$

**Proof.** Apply Lemma 2.1 with $D_k \mapsto D_k + \mathcal{B}_{\mathbf{t},k}$, so $M_k \mapsto M_k(\mathbf{t}) = M_k(I + M_k^{-1}\mathcal{B}_{\mathbf{t},k})$. Since $\operatorname{Re} M_k(\mathbf{t}_s) \ge \frac{1}{2}\gamma_k I > 0$ along the straight segment $\mathbf{t}_s = s\mathbf{t}$ ($s \in [0,1]$), the Pfaffian ratio is the analytic branch equal to one at $\mathbf t=0$. Its square is the determinant ratio, and the convergent matrix logarithm at $\|M_k^{-1}\mathcal B_{\mathbf t,k}\|_{\mathrm{op}}\le1/2$ gives
$$
\frac{\operatorname{Pf}(C_k M_k(U;\mathbf{t}))}{\operatorname{Pf}(C_k M_k(U))} = \exp\!\left(\frac{1}{2}\operatorname{Tr}\operatorname{Log}\bigl(I + M_k(U)^{-1}\mathcal{B}_{\mathbf{t},k}(U)\bigr)\right),
$$
where the analytic branch is continued from one, rather than evaluated by taking the principal scalar square root of the determinant at the endpoint. With Taylor series $\frac{1}{2}\operatorname{Tr}\operatorname{Log}(I + X) = \frac{1}{2}\operatorname{Tr}(X) - \frac{1}{4}\operatorname{Tr}(X^2) + \frac{1}{6}\operatorname{Tr}(X^3) - \dots$ for $\|X\|_{\mathrm{op}} \le 1/2$ (producing the negative fermionic loop sign $-\frac{1}{2}\operatorname{Tr}(M_k^{-1}\Gamma_\alpha M_k^{-1}\Gamma_\beta)$ in $\partial_{t_\alpha}\partial_{t_\beta}$). For the matrix differences in the Schur exponent, use the resolvent identity
$$
M_k(\mathbf{t})^{-1} - M_k^{-1} = -M_k^{-1}\mathcal{B}_{\mathbf{t},k}\bigl(I + M_k^{-1}\mathcal{B}_{\mathbf{t},k}\bigr)^{-1} M_k^{-1}.
$$
Since $(C_k M_k)^T = -C_k M_k$ and $C_k^T = -C_k$, we have $M_k^T C_k = C_k M_k$, hence $(M_k^{-1})^T C_k = C_k M_k^{-1}$. Using $Q_{L_k} C_k = C_{k-1} Q_{L_k}$ and $c_{L_k}^{-1} C_{k-1} = C_{k-1} c_{L_k}^{-1}$, we compute
$$
R_k^T C_k = L_k^{-1/2} c_{L_k}^{-1} Q_{L_k} (M_k^{-1})^T C_k = L_k^{-1/2} C_{k-1} c_{L_k}^{-1} Q_{L_k} M_k^{-1}. \tag{32}
$$
Substituting $M_k(\mathbf{t})^{-1} - M_k^{-1}$ into $D'_{k-1,\mathrm{Gauss}}(U;\mathbf{t})$, $\eta^T F_k R_k(U;\mathbf{t})\chi$, and $-\frac{1}{2}\eta^T F_k S_k(U;\mathbf{t}) F_k^T \eta$ and applying (32) yields every line of (29), and differentiating once and twice at $\mathbf{t} = 0$ gives (30)--(31) (noting that for $X_{\alpha\beta} := R_k^T C_k \Gamma_\alpha M_k^{-1}\Gamma_\beta R_k$, $(X_{\alpha\beta})^T = -X_{\beta\alpha}$, so $-\frac{1}{2}\chi^T(-X_{\alpha\beta} - X_{\beta\alpha})\chi = +\chi^T X_{\alpha\beta}\chi$ when $\alpha = \beta$ and $+\frac{1}{2}\chi^T(X_{\alpha\beta} + X_{\beta\alpha})\chi$ in general). $\square$

---

### 3.2 Theorem 2 (Exact Linear-Fermion Ward Identity with Every Original Source Retained)

Let $\mathcal{A}_\xi(U) \in \mathbb{C}^{n_k \times n_k}$ be any linear fine-field variation matrix (for example, the local axial transformation $\mathcal{A}^{\mathrm{ax}}_\xi = \sum_{x \in \Lambda_k} \xi(x)(\mathbf{1}_x \otimes I_3 \otimes \gamma_5)$ with $\operatorname{Tr}(\mathcal{A}^{\mathrm{ax}}_\xi) = 0$). The gauge links are held fixed in this variation. The full supersymmetry Ward identity also varies the links and includes the inhomogeneous gluino variation; it requires the corresponding Haar, blocking-kernel, source-row, and gauge-dependent coefficient responses and is not supplied by this theorem. Every original supercurrent and defect source remains present in the generating functional. Define the $C_k$-symmetrized quadratic breaking kernel
$$
\{D_k(U), \mathcal{A}_\xi\}_C := \frac{1}{2}\Bigl(D_k(U)\mathcal{A}_\xi + C_k^{-1}\mathcal{A}_\xi^T C_k D_k(U)\Bigr), \tag{33}
$$
(so for $\mathcal{A}^{\mathrm{ax}}_\xi$ with $\mathcal{A}^{\mathrm{ax}\,T}_\xi C_k = C_k \mathcal{A}^{\mathrm{ax}}_\xi$, $\{D_k(U), \mathcal{A}^{\mathrm{ax}}_\xi\}_C = \frac{1}{2}\{D_k(U), \mathcal{A}^{\mathrm{ax}}_\xi\}$ is the exact Wilson mass + chiral-breaking anticommutator; in particular, at constant $\xi \equiv 1$, $\{D_W(m;U), \gamma_5\}_C = m\gamma_5 + \frac{1}{2}\{D_{\mathrm{Wil}}(U), \gamma_5\}$).

On the complete incoming scale-$k$ functional $\mathcal{Z}_k(U, \psi; \eta, J_{\mathrm{comm}})$ of (12), define the **complete fine Ward defect-and-contact insertion**
$$
\mathcal{W}_{\xi,k}(U, \psi; \eta, J_{\mathrm{comm}}) := -\psi^T C_k \{D_k(U), \mathcal{A}_\xi\}_C \psi + \eta^T F_k(U)\mathcal{A}_\xi \psi - \bigl(D_{\mathcal{A}_\xi \psi} W_k\bigr)(U, \psi; \eta, J_{\mathrm{comm}}) - \operatorname{Tr}(\mathcal{A}_\xi), \tag{34}
$$
where $(D_{\mathcal{A}_\xi\psi} G)(\psi) := \frac{\mathrm{d}}{\mathrm{d}s}\big|_{s=0} G(e^{s\mathcal{A}_\xi}\psi) = \sum_{i=1}^{n_k} (\mathcal{A}_\xi\psi)_i \frac{\overrightarrow{\partial} G}{\partial\psi_i}$ is the left Grassmann derivation generated by $\mathcal{A}_\xi\psi$. For any fine insertion $\mathcal{O}(U, \psi; \eta, J_{\mathrm{comm}})$, denote its conditional block pushforward by
$$
\bigl(\mathcal{T}_k \mathcal{O}\bigr)(V, \chi; \eta, J_{\mathrm{comm}}) := \int K^{\mathrm{g}}_k(U, V)\,\mathrm{d}U \int \mathrm{d}_{C_k}\psi\, K^{\mathrm{f}}_{L_k}(\chi, \psi; U)\,\mathcal{O}(U, \psi; \eta, J_{\mathrm{comm}})\,\mathcal{Z}_k(U, \psi; \eta, J_{\mathrm{comm}}). \tag{35}
$$

**Theorem 2 (Exact One-Step Preservation of the Linear-Fermion Axial/Breaking Source Identity).**
For every finite torus $\Lambda_k$, every linear generator $\mathcal{A}_\xi(U)$, every coarse gauge configuration $V$, and every formal or convergent evaluation of $(\chi, \eta, J_{\mathrm{comm}})$:

1. **Exact Pre-Coarse-Integration Divergence Identity at Arbitrary $\chi$:** Define the coarse transported odd current $v_{\xi,k}(U, \psi) := L_k^{-1/2} Q_{L_k}(U)\mathcal{A}_\xi(U)\psi \in \mathcal{G}^{(1)}(\psi)^{n_{k-1}}$ and the blocking contact scalar
   $$
   \mathcal{C}^{\mathrm{blk}}_{\xi,k}(\chi, \psi; U) := \bigl(\chi - L_k^{-1/2} Q_{L_k}(U)\psi\bigr)^T C_{k-1} c_{L_k}(U)^{-1}\,v_{\xi,k}(U, \psi). \tag{36}
   $$
   Then at **every** retained coarse field $\chi$ (prior to $\chi$-integration),
   $$
   \bigl(\mathcal{T}_k \mathcal{W}_{\xi,k}\bigr)(V, \chi; \eta, J_{\mathrm{comm}}) = -\bigl(\mathcal{T}_k \mathcal{C}^{\mathrm{blk}}_{\xi,k}\bigr)(V, \chi; \eta, J_{\mathrm{comm}}) = -\sum_{p \in \mathcal{I}_{k-1}} \frac{\overrightarrow{\partial}}{\partial\chi_p}\Bigl(\bigl(\mathcal{T}_k\bigl[(v_{\xi,k})_p\bigr]\bigr)(V, \chi; \eta, J_{\mathrm{comm}})\Bigr). \tag{37}
   $$

2. **Exact Integrated Coarse Ward Identity with Arbitrary Coarse Spectator $G(\chi)$:** For every coarse Grassmann polynomial $G(\chi) \in \mathcal{G}(\chi)$,
   $$
   \int \mathrm{d}_{C_{k-1}}\chi\, G(\chi)\,\bigl(\mathcal{T}_k \mathcal{W}_{\xi,k}\bigr)(V, \chi; \eta, J_{\mathrm{comm}}) = \int \mathrm{d}_{C_{k-1}}\chi \sum_{p \in \mathcal{I}_{k-1}} (-1)^{|G|}\Bigl(\frac{\overrightarrow{\partial} G}{\partial\chi_p}\Bigr)\,\bigl(\mathcal{T}_k\bigl[(v_{\xi,k})_p\bigr]\bigr)(V, \chi; \eta, J_{\mathrm{comm}}), \tag{38}
   $$
   (on homogeneous parity $|G|$, extended linearly). In particular, at $G(\chi) = 1$,
   $$
   \int \mathrm{d}_{C_{k-1}}\chi\,\bigl(\mathcal{T}_k \mathcal{W}_{\xi,k}\bigr)(V, \chi; \eta, J_{\mathrm{comm}}) = 0 \qquad \text{identically in }(V, \eta, J_{\mathrm{comm}}), \tag{39}
   $$
   matching the unblocked fine identity $\int \mathrm{d}_{C_k}\psi\,\mathcal{W}_{\xi,k}(U, \psi; \eta, J_{\mathrm{comm}})\,\mathcal{Z}_k(U, \psi; \eta, J_{\mathrm{comm}}) = 0$ integrated against $K^{\mathrm{g}}_k(U,V)\,\mathrm{d}U$.

3. **Explicit Coarse-Action Representation via Coupling to a Tagged Defect Source:** Couple a scalar parameter $t_{\mathrm{brk}}$ via $\mathcal{Z}^{\mathrm{ext}}_k(t_{\mathrm{brk}}) := \mathcal{Z}_k \exp(t_{\mathrm{brk}}\mathcal{W}_{\xi,k})$ and apply Theorem 1 to obtain $\mathcal{Z}^{\mathrm{ext}}_{k-1}(V, \chi; \eta, J_{\mathrm{comm}}, t_{\mathrm{brk}}) = \rho_{k-1}(V)\exp(-\Phi^{\mathrm{ext}}_{k-1})$. Differentiating at $t_{\mathrm{brk}} = 0$ expresses $\mathcal{T}_k \mathcal{W}_{\xi,k} = -\rho_{k-1}(V)(\partial_{t_{\mathrm{brk}}}\Phi^{\mathrm{ext}}_{k-1}|_0)\,e^{-\Phi_{k-1}}$ strictly inside the retained coarse source algebra, where the Gaussian contribution to $-\partial_{t_{\mathrm{brk}}}\Phi^{\mathrm{ext}}_{k-1}|_0$ retains the tadpole $\operatorname{Tr}(M_k^{-1}\{D_k,\mathcal{A}_\xi\}_C)$, the pure-fluctuation source contact $\eta^T F_k(S_k C_k \{D_k,\mathcal{A}_\xi\}_C S_k F_k^T - \mathcal{A}_\xi S_k F_k^T)\eta$, the mixed Schur bridge, and the coarse bilinear pullback. The minus sign in the last source contact follows directly from $\Psi_{\mathrm{shift},k}=R_k\chi-S_kF_k^T\eta$. For nonzero $W_k$, the complete shifted interaction and its variation in (34) are retained as well. The tagged source must satisfy the same full input budget for an analytic-radius assertion; the algebraic Ward identity itself is coefficientwise exact. Dropping these terms generally violates (37)--(39) (`NC3`).

**Proof.**
*(Step 1: Fine Berezin change of variables.)* For any invertible $G \in GL(n_k, \mathbb{C})$ and any $F \in \mathcal{G}(\eta, \chi, \psi)$, the top $\psi$-monomial transforms by $(G\psi)_1\cdots(G\psi)_{n_k} = (\det G)\,\psi_1\cdots\psi_{n_k}$, so $\int \mathrm{d}_{C_k}\psi\, F(G\psi) = (\det G)\int \mathrm{d}_{C_k}\psi\, F(\psi)$. Setting $G(s) = e^{s\mathcal{A}_\xi}$ ($s \in \mathbb{R}$) gives
$$
\frac{\mathrm{d}}{\mathrm{d}s}\bigg|_{s=0} \Bigl[\det(e^{-s\mathcal{A}_\xi})\int \mathrm{d}_{C_k}\psi\, F(e^{s\mathcal{A}_\xi}\psi)\Bigr] = 0 \implies \int \mathrm{d}_{C_k}\psi\,\Bigl(D_{\mathcal{A}_\xi\psi} F(\psi) - \operatorname{Tr}(\mathcal{A}_\xi)\,F(\psi)\Bigr) = 0. \tag{40}
$$
Applying (40) to $F(\psi) = K^{\mathrm{f}}_{L_k}(\chi, \psi; U)\,\mathcal{Z}_k(U, \psi; \eta, J_{\mathrm{comm}})$:
- $D_{\mathcal{A}_\xi\psi}\bigl(-\frac{1}{2}\psi^T C_k D_k \psi\bigr) = -\frac{1}{2}(\mathcal{A}_\xi\psi)^T C_k D_k \psi - \frac{1}{2}\psi^T C_k D_k (\mathcal{A}_\xi\psi) = -\frac{1}{2}\psi^T(\mathcal{A}_\xi^T C_k D_k + C_k D_k \mathcal{A}_\xi)\psi = -\psi^T C_k \{D_k, \mathcal{A}_\xi\}_C \psi$;
- $D_{\mathcal{A}_\xi\psi}\bigl(\eta^T F_k \psi\bigr) = +\eta^T F_k \mathcal{A}_\xi \psi$ (since $D_{\mathcal{A}_\xi\psi}$ is an even derivation, $\frac{\mathrm{d}}{\mathrm{d}s}\big|_0 (\eta^T F_k e^{s\mathcal{A}_\xi}\psi) = \eta^T F_k \mathcal{A}_\xi \psi$);
- $D_{\mathcal{A}_\xi\psi}(-W_k) = -D_{\mathcal{A}_\xi\psi} W_k$.
Together with $-\operatorname{Tr}(\mathcal{A}_\xi)$ from (40), the contribution from $\mathcal{Z}_k$ and the Berezin Jacobian is precisely $\mathcal{W}_{\xi,k}(U, \psi; \eta, J_{\mathrm{comm}})$ of (34).

*(Step 2: Blocking kernel variation as an exact $\chi$-divergence.)* Differentiating $K^{\mathrm{f}}_{L_k}(\chi, e^{s\mathcal{A}_\xi}\psi; U)$ at $s = 0$ gives
$$
D_{\mathcal{A}_\xi\psi} K^{\mathrm{f}}_{L_k}(\chi, \psi; U) = -\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}s}\bigg|_{s=0}\bigl(\chi - L_k^{-1/2} Q_{L_k} e^{s\mathcal{A}_\xi}\psi\bigr)^T A_c \bigl(\chi - L_k^{-1/2} Q_{L_k} e^{s\mathcal{A}_\xi}\psi\bigr)\,K^{\mathrm{f}}_{L_k} = +\mathcal{C}^{\mathrm{blk}}_{\xi,k}(\chi, \psi; U)\,K^{\mathrm{f}}_{L_k}(\chi, \psi; U),
$$
where $A_c = C_{k-1} c_{L_k}(U)^{-1}$ is antisymmetric and $v_{\xi,k} = L_k^{-1/2} Q_{L_k}\mathcal{A}_\xi\psi$ is odd, using $v_{\xi,k}^T A_c \delta = \delta^T A_c v_{\xi,k}$ for $\delta := \chi - L_k^{-1/2} Q_{L_k}\psi$. On the other hand, for each $p \in \mathcal{I}_{k-1}$, since $(v_{\xi,k})_p$ is independent of $\chi$ and odd,
$$
\frac{\overrightarrow{\partial}}{\partial\chi_p}\Bigl((v_{\xi,k})_p\,K^{\mathrm{f}}_{L_k}(\chi, \psi; U)\Bigr) = -(v_{\xi,k})_p\,\frac{\overrightarrow{\partial}}{\partial\chi_p} K^{\mathrm{f}}_{L_k}(\chi, \psi; U) = -(v_{\xi,k})_p\Bigl(-\sum_{q} (A_c)_{pq}\delta_q\Bigr) K^{\mathrm{f}}_{L_k} = (v_{\xi,k})_p (A_c \delta)_p\,K^{\mathrm{f}}_{L_k}.
$$
Summing over $p \in \mathcal{I}_{k-1}$ gives
$$
\sum_{p \in \mathcal{I}_{k-1}} \frac{\overrightarrow{\partial}}{\partial\chi_p}\Bigl((v_{\xi,k})_p\,K^{\mathrm{f}}_{L_k}(\chi, \psi; U)\Bigr) = \bigl(v_{\xi,k}^T A_c \delta\bigr)\,K^{\mathrm{f}}_{L_k}(\chi, \psi; U) = \mathcal{C}^{\mathrm{blk}}_{\xi,k}(\chi, \psi; U)\,K^{\mathrm{f}}_{L_k}(\chi, \psi; U). \tag{41}
$$
Since $n_k = 12|\Lambda_k|$ is even, $\frac{\overrightarrow{\partial}}{\partial\chi_p}$ commutes with $\int \mathrm{d}_{C_k}\psi$ and with $\int K^{\mathrm{g}}_k(U,V)\,\mathrm{d}U$. Combining (40) with (41) yields (37). Finally, for any homogeneous $G(\chi) \in \mathcal{G}^{(|G|)}(\chi)$, the graded Leibniz rule $\frac{\overrightarrow{\partial}}{\partial\chi_p}\bigl(G(\chi) H_p(\chi)\bigr) = \bigl(\frac{\overrightarrow{\partial} G}{\partial\chi_p}\bigr) H_p(\chi) + (-1)^{|G|} G(\chi)\frac{\overrightarrow{\partial} H_p}{\partial\chi_p}$ and $\int \mathrm{d}_{C_{k-1}}\chi\,\frac{\overrightarrow{\partial}}{\partial\chi_p}(\cdots) = 0$ give (38) and (39). $\square$

---

## 4. Theorem 3: High-Degree Grassmann Saturation, Near-Zero Majorana Skew-Quartets, and the Cofactor-Weighted Low-Mode Criterion for `cliff40-19`

### 4.1 All-Degree Exterior Source Saturation vs Local Connected Bounds

In Theorem 1 and Lemma 2.1, no truncation in the exterior degree $|A|$ of $\eta_A$ is made: $\mathcal{Z}_{k-1}(V, \chi; \eta, J_{\mathrm{comm}})$ retains every Grassmann monomial up to full saturation of $\mathcal{A}_{\mathrm{odd}}$ (in particular, when $F_k = I_{n_k}$ has one odd source $\eta_i$ per fine spin-color coordinate, up to top degree $2r_{\max} = n_k = 12|\Lambda_k|$).

### Theorem 3A (Exact High-Degree Saturation Control Without Degree Truncation)

Assume `H-01` and `H-04` at scale $k$, with $F_k(U)$ bounded by $\|F_k(U)\|_{\mathrm{op}} \le M_{F,k}$.

1. **Gaussian All-Degree Gram-Pfaffian Bound and Exact Top Saturation:** In the Gaussian fluctuation contact $\exp(-\frac{1}{2}\eta^T F_k(U) S_k(U) F_k(U)^T \eta)$, for **every** even tuple $A = (a_1 < \dots < a_{2r})$ of odd sources ($0 \le 2r \le |\mathcal{A}_{\mathrm{odd}}|$), the coefficient $c_A(U)$ of $\eta_A$ equals $(-1)^r \operatorname{Pf}\bigl([F_k(U) S_k(U) F_k(U)^T]_{AA}\bigr)$ and obeys
   $$
   \bigl|c_A(U)\bigr| \le \bigl(M_{F,k}\,\Gamma_k\bigr)^{2r} = M_{F,k}^{2r}\,\gamma_k^{-r}. \tag{42}
   $$
   When $\mathcal{A}_{\mathrm{odd}} = \mathcal{I}_k$ and $F_k = I_{n_k}$, the top-degree saturated coefficient ($2r = n_k = 12|\Lambda_k|$) is non-zero and equals
   $$
   c_{\mathcal{I}_k}(U) = (-1)^{6|\Lambda_k|}\operatorname{Pf}\bigl(S_k(U)\bigr) = \operatorname{Pf}\bigl((C_k M_k(U))^{-1}\bigr) = \frac{1}{\operatorname{Pf}(C_k M_k(U))}, \tag{43}
   $$
   so multiplying by the prefactor $\operatorname{Pf}(C_k M_k(U))/\operatorname{Pf}(C_k)$ in (14) recovers $\operatorname{Pf}(C_k)^{-1}\cdot 1$ identically at $\chi = 0$ (matching $\int \mathrm{d}_{C_k}\psi\, e^{\eta^T\psi} = \operatorname{Pf}(C_k)^{-1}(-1)^{6|\Lambda_k|}\eta_{\mathcal{I}_k} = \operatorname{Pf}(C_k)^{-1}\eta_{\mathcal{I}_k}$).

2. **Interacting All-Degree Forest-Gram Saturation Bound:** Under (18)--(20), including the shift and source-radius budgets and the complete forest clause of the strengthened `H-04`, every connected fluctuation cumulant coefficient $K^{\mathrm{conn}}_{A, I, \mathbf{m}}(U)$ of $\eta_A \chi_I J_{\mathrm{comm}}^{\mathbf{m}}$ up to full lattice saturation ($|A| \le |\mathcal{A}_{\mathrm{odd}}|$, $|I| \le 12|\Lambda_{k-1}|$) is finite and satisfies the global polynomial/series bound
   $$
   \sum_{A, I, \mathbf{m}} \bigl|K^{\mathrm{conn}}_{A, I, \mathbf{m}}(U)\bigr|\,h_{k-1}^{|I|} \boldsymbol{\rho}_{k-1}^A \mathbf{r}_{k-1}^{\mathbf{m}} \le |\Lambda_k|\Bigl(\|\mathcal{E}^{\mathrm{Gauss}}_k\|_{h_{k-1}, \boldsymbol{\rho}_{k-1};\,\alpha'_k,\mathcal J_k} + 4\varepsilon_{W,k}\Bigr) < \infty. \tag{44}
   $$
   **Explicit Distinction Between Fixed-Correlation Bounds and Top Saturation:** For any fixed source order $2r$ independent of $|\Lambda_k|$, (26) is independent of the torus volume only when every strengthened supplier constant and the complete input budget are volume-uniform. This uniformity is conditional, not established by the finite-dimensional checks. By contrast, top-degree saturation ($2r = 12|\Lambda_k|$) has degree proportional to $|\Lambda_k|$ and its bound includes $M_{F,k}^{12|\Lambda_k|}\Gamma_k^{12|\Lambda_k|}$; this fixed-volume saturation bound is **not** claimed to be cutoff-uniform without normalizing against the extensive body prefactor.

**Proof.** The full source matrix obeys $\|F_kS_kF_k^T\|_{\mathrm{op}}\le M_{F,k}^2\gamma_k^{-1}$. Every principal $2r$ by $2r$ submatrix therefore has the same operator-norm bound. Hadamard's determinant bound and $\operatorname{Pf}^2=\det$ give $|\operatorname{Pf}([F_kS_kF_k^T]_{AA})|^2\le(M_{F,k}^2\gamma_k^{-1})^{2r}$, hence (42), also for complex source rows. Every source label remains in the original matrix. At $2r = n_k = 12|\Lambda_k|$ ($n_k/2 = 6|\Lambda_k|$ even), `w1_body_soul` Lemma S.2 applied to $A_k = C_k M_k$ gives $\operatorname{Pf}(S_k) = \langle \psi_1\cdots\psi_{n_k}\rangle_{A_k} = Z_{A_k}^{-1}\cdot 1 = 1/\operatorname{Pf}(C_k M_k)$, proving (43). Finally, (44) follows from `w1_body_soul` Lemma N.1(iv) ($|\mathcal{F} - \flat\mathcal{F}| \le |\Lambda_k|\,\|\mathcal{F} - \flat\mathcal{F}\|_{\text{rooted}}$) combined with the complete supported forest hypothesis in `H-04` and `connected_majorana_log.md` Lemma 2 Eq. (7) (where the convex forest interpolation $s^F_{u_a u_b} \ge 0$ preserves the Gram-Pfaffian bound $|\operatorname{Pf}[s^F_{u_a u_b} S_k(U)_{i_a i_b}]| \le \Gamma_k^{2q}$ at every internal contraction degree) and Theorem 1 Eq. (25). $\square$

---

### 4.2 Near-Zero Majorana Skew-Quartets and Division-Free Cofactor Transfer

Consider a gauge configuration $U \in \mathcal{U}_k$ where the **physical** scale-$k$ Dirac operator $D_k(U)$ has near-zero or exact zero modes -- for instance:
- an explicitly invariant four-dimensional Majorana block compatible with the restricted $C_k$ and quaternionic reality structure, with all four singular values equal to $\varepsilon\ge0$; in that balanced case its determinant is $\varepsilon^4$ and its real Pfaffian is $\pm\varepsilon^2$. This equality is an illustrative special case, not a claim that arbitrary near-zero quartets have one common singular value,
- a **thermal holonomy mode** (`composed_kernel_and_gap.md` Section 2, where $U_{\mathrm{seam}} = i\sigma_3$ has $\operatorname{Ad}(U_{\mathrm{seam}}) = \operatorname{diag}(-1,-1,1)$ and the signed seam transport is $-\operatorname{Ad}(U_{\mathrm{seam}})=\operatorname{diag}(1,1,-1)$ with covariantly constant zero-momentum sections in two adjoint color directions), or
- a **topological instanton-like sector** ($r_+ - r_- = -4 q_{\mathrm{top}}$ chiral modes in `n1/physical_gluino_block.md` Section 5, where $\det D_k(U) = 0$ at the chiral zero crossing).

### Theorem 3B (Division-Free Cofactor Transfer Across Singular and Near-Zero Physical Modes)

Assume `H-01` and `H-04` at scale $k$ (in particular, assume the uniform accretive gap of $M_k$ independently even when $\det D_k(U)=0$; a nonzero block average of each zero mode by itself is not a proof of that quantitative gap). Then:

1. **Exact Schur Pfaffian Factorization Without Division by $\operatorname{Pf}(C_k D_k)$:** For every real $U \in \mathcal{U}_k$ (including $\det D_k(U) = 0$),
   $$
   \frac{\operatorname{Pf}\bigl(C_k D_k(U)\bigr)}{\operatorname{Pf}(C_k)} = \det\bigl(c_{L_k}(U)\bigr)^{1/2}\,\frac{\operatorname{Pf}\bigl(C_k M_k(U)\bigr)}{\operatorname{Pf}(C_k)}\,\frac{\operatorname{Pf}\bigl(C_{k-1} D'_{k-1,\mathrm{Gauss}}(U)\bigr)}{\operatorname{Pf}(C_{k-1})}. \tag{45}
   $$
   Since $\det(c_{L_k}(U))^{1/2} \ge 3^{-6|\Lambda_{k-1}|} > 0$ and $\operatorname{Pf}(C_k M_k(U))/\operatorname{Pf}(C_k) \ge \gamma_k^{6|\Lambda_k|} > 0$, **the complete zero-mode kernels are isomorphic, while all source cofactors remain division-free through near-zero configurations**:
   $$
   \det D_k(U) = 0 \iff \det D'_{k-1,\mathrm{Gauss}}(U) = 0, \qquad \dim\ker D_k(U) = \dim\ker D'_{k-1,\mathrm{Gauss}}(U). \tag{46}
   $$
   Specifically, on an invariant transported mode where $Q_{L_k} Q_{L_k}^T = I$, $c_{L_k} = c_0 I$ ($c_0 = \frac{1-L_k^{-1}}{2}$), and $D_k$ acts as $\varepsilon>-2/(L_k-1)$ within the admitted fluctuation-gap domain, the fluctuation eigenvalue is $m_{\mathrm{fluc}}(\varepsilon) = \varepsilon + (L_k c_0)^{-1} = \varepsilon + \frac{2}{L_k - 1} > 0$ while the coarse eigenvalue is
   $$
   d'_{k-1}(\varepsilon) = c_0^{-1} - L_k^{-1} c_0^{-2}\bigl(\varepsilon + (L_k c_0)^{-1}\bigr)^{-1} = \frac{L_k\,\varepsilon}{1 + L_k c_0\,\varepsilon} = \frac{L_k\,\varepsilon}{1 + \frac{L_k - 1}{2}\,\varepsilon}, \tag{47}
   $$
   which is smooth across $\varepsilon = 0$ with $d'_{k-1}(0) = 0$ and $d'_{k-1}{}'(0) = L_k$.

2. **Division-Free Principal Pfaffian Cofactor Expansion:** Let $A'_c(U) := C_{k-1} D'_{k-1,\mathrm{Gauss}}(U)$ and $Y_k(U) := F_k(U) R_k(U)$. Integrating the Gaussian coarse functional over $\chi$ yields the **exact division-free cofactor expansion**
   $$
   \begin{aligned}
   \int \mathrm{d}_{C_k}\psi\, e^{-\frac{1}{2}\psi^T C_k D_k(U)\psi + \eta^T F_k(U)\psi} &= \det(c_{L_k})^{1/2}\frac{\operatorname{Pf}(C_k M_k)}{\operatorname{Pf}(C_k)}\,e^{-\frac{1}{2}\eta^T F_k S_k F_k^T \eta} \\
   &\quad \times \operatorname{Pf}(C_{k-1})^{-1}\sum_{r=0}^{6|\Lambda_{k-1}|}\sum_{\substack{I \subset \mathcal{I}_{k-1} \\ |I| = 2r}} \varepsilon(I, I^c)\,\operatorname{Pf}\!\bigl((A'_c)_{I^c I^c}\bigr)\prod_{q \in I}^{\to}\bigl(\eta^T Y_k\bigr)_q,
   \end{aligned} \tag{48}
   $$
   where $\varepsilon(I, I^c) \in \{\pm 1\}$ is the shuffle sign $\chi_I \chi_{I^c} = \varepsilon(I, I^c)\chi_{\mathcal{I}_{k-1}}$ and $\prod_{q \in I}^{\to} (\eta^T Y_k)_q := (\eta^T Y_k)_{i_1}\cdots (\eta^T Y_k)_{i_{2r}}$ for $I = \{i_1 < \dots < i_{2r}\}$ (with no $(-1)^r$ prefactor because the Grassmann rearrangement sign $(-1)^{2r(2r-1)/2} = (-1)^r$ and the Berezin cofactor sign $(-1)^{(n_{k-1}-2r)/2} = (-1)^r$ multiply to $+1$). When $\dim\ker D_k(U) = 2\nu > 0$ (e.g. $\nu = 2$ for one exact Majorana zero quartet), $\operatorname{Pf}((A'_c)_{I^c I^c}) = 0$ for all $|I| < 2\nu$, whereas the **cofactor terms with $|I| \ge 2\nu$ remain smooth and bounded as $\varepsilon \to0$** at fixed volume with the admitted operator and source bounds without ever forming $D_k(U)^{-1}$ or $(A'_c)^{-1}$. Individual cofactors and their complete source contractions can vanish. Rank $n_{k-1}-2\nu$ guarantees at least one nonzero principal Pfaffian of that size, hence at least one nonzero matrix cofactor with $|I|=2\nu$; a nonzero observable contribution additionally depends on the original rows $F_kR_k$. No source row is removed or replaced.

**Proof.** Evaluate (15) at $\eta = 0, J_{\mathrm{comm}} = 0, W_k = 0$ and integrate over $\chi$ using $\int \mathrm{d}_{C_{k-1}}\chi\, K^{\mathrm{f}}_{L_k}(\chi,\psi;U) = 1$ (`composed_kernel_and_gap.md` Eq. (14)): the left-hand side is $\operatorname{Pf}(C_k D_k)/\operatorname{Pf}(C_k)$ and the right-hand side is (45). For the kernel equality in (46), the two maps
$$
\ker D_k\ni\phi_0\longmapsto L_k^{-1/2}Q_{L_k}\phi_0\in\ker D'_{k-1,\mathrm{Gauss}},
\qquad
\ker D'_{k-1,\mathrm{Gauss}}\ni\chi\longmapsto R_k\chi\in\ker D_k
$$
are inverse. Indeed $D_k\phi_0=0$ gives
$$
M_k\phi_0=L_k^{-1}Q_{L_k}^Tc_{L_k}^{-1}Q_{L_k}\phi_0,
\qquad R_kL_k^{-1/2}Q_{L_k}\phi_0=\phi_0,
$$
and $D'_{k-1,\mathrm{Gauss}}\chi=0$ gives
$$
L_k^{-1/2}Q_{L_k}R_k\chi=\chi,
\qquad D_kR_k\chi=0.
$$
These identities use only (7), (13), and invertibility of $M_k$ and $c_{L_k}$; they do not require a symmetric Dirac matrix or discard any field. They prove (46). Direct scalar algebra gives (47). Finally, in $\int \mathrm{d}_{C_{k-1}}\chi\, e^{-\Omega_{A'_c}(\chi) + \eta^T Y_k \chi}$, setting $\zeta_q := (\eta^T Y_k)_q \in \mathcal{G}^{(1)}(\eta)$ makes each $\zeta_q \chi_q$ even, so $\exp\bigl(\sum_{q\in\mathcal{I}_{k-1}} \zeta_q \chi_q\bigr) = \prod_{q \in \mathcal{I}_{k-1}}^{\to}(1 + \zeta_q\chi_q) = \sum_{I \subset \mathcal{I}_{k-1}} (-1)^{|I|(|I|-1)/2}\bigl(\prod_{q \in I}^{\to} \zeta_q\bigr)\chi_I$. Integrating $\chi_I e^{-\Omega_{A'_c}(\chi)}$ over $\chi$ vanishes for odd $|I|$ and yields $(-1)^{(n_{k-1}-2r)/2}\varepsilon(I, I^c)\operatorname{Pf}((A'_c)_{I^c I^c})$ for even $|I| = 2r$; because $n_{k-1}/2 = 6|\Lambda_{k-1}|$ is even, the rearrangement sign $(-1)^{2r(2r-1)/2} = (-1)^r$ and Berezin cofactor sign $(-1)^{(n_{k-1}-2r)/2} = (-1)^{6|\Lambda_{k-1}| - r} = (-1)^r$ multiply to $(-1)^r(-1)^r = +1$, establishing (48) (`verify_source_radius_transport_saturation.py:1268-1273`). Since $M_k(U)^{-1}$, $R_k(U)$, $S_k(U)$, and $A'_c(U)$ are smooth polynomials/resolvents bounded by $\gamma_k^{-1}$, every cofactor term in (48) is bounded through $\varepsilon = 0$ at fixed dimension and with the admitted source bounds. This establishes regularity, not nonvanishing of every term or a cutoff-uniform terminal denominator bound. $\square$

---

### 4.3 Theorem 3C: Division-Free Cofactor-Weighted Low-Mode Criterion for `cliff40-19` (`#153`)

Suppose Theorem 1 is iterated down to a terminal low-mode scale $k_{\mathrm{term}} = 0$ on a coarse lattice $\Lambda_0$ of bounded terminal dimension $N_{\mathrm{low}} := 12|\Lambda_0|$ (such as the unit-physical-box coarse torus of `cliff40-18`), producing
$$
\mathcal{Z}_0(V, \chi; \eta, J_{\mathrm{comm}}) = \rho_0(V)\,\exp\!\Bigl(-\Phi_0(V, \chi; \eta, J_{\mathrm{comm}})\Bigr), \qquad \rho_0(V) > 0, \quad \Phi_0(V, 0; 0, 0) = 0, \tag{49}
$$
analytic in $(\eta, J_{\mathrm{comm}})$ on the positive physical source polydisc $\mathcal{D}_{\mathrm{src},0} := \{|\eta_a| \le \rho_{a,0},\, |t_\alpha| \le r_{\alpha,0}\}$ at retained coarse field radius $h_0 > 0$. Define the **positive** terminal reference probability measure $\mu_0$ and the **signed / cofactor-weighted** terminal Berezin integrals:
$$
\mu_0(\mathrm{d}V) := \frac{\rho_0(V)\,\mathrm{d}V}{\int \rho_0(V')\,\mathrm{d}V'}, \qquad W_{\mathrm{low}}(V) := \int \mathrm{d}_{C_0}\chi\, e^{-\Phi_0(V, \chi; 0, 0)}, \qquad \mathcal{N}_{\mathrm{low}}(V; \eta, J_{\mathrm{comm}}) := \int \mathrm{d}_{C_0}\chi\, e^{-\Phi_0(V, \chi; \eta, J_{\mathrm{comm}})}. \tag{50}
$$
Then the physical partition function and unnormalized physical source generating functional satisfy the exact ratio identity
$$
\frac{Z_{\mathrm{phys}}(\eta, J_{\mathrm{comm}})}{Z_{\mathrm{phys}}(0, 0)} = \frac{\mathbb{E}_{\mu_0}\bigl[\mathcal{N}_{\mathrm{low}}(V; \eta, J_{\mathrm{comm}})\bigr]}{\mathbb{E}_{\mu_0}\bigl[W_{\mathrm{low}}(V)\bigr]}. \tag{51}
$$

### Theorem 3C (Weighted Low-Mode Cofactor Interface Criterion for `cliff40-19`)

Assume (49) holds with uniform terminal coarse bound $M_{\Phi,0}(V) := |\Phi_0(V, \cdot; \eta, J_{\mathrm{comm}})|_{h_0, \boldsymbol{\rho}_0, \mathbf{r}_0}$ on $\mathcal{D}_{\mathrm{src},0}$.

1. **Pointwise Division-Free Cofactor Majorant (Unconditional at Scale $0$):** For every $V \in \mathcal{U}_0$, expanding $\mathcal{N}_{\mathrm{low}}(V; \eta, J_{\mathrm{comm}}) = \sum_{A, \mathbf{m}} \mathcal{N}_{A, \mathbf{m}}(V)\,\eta_A J_{\mathrm{comm}}^{\mathbf{m}}$ gives
   $$
   \sum_{A, \mathbf{m}} \bigl|\mathcal{N}_{A, \mathbf{m}}(V)\bigr|\,\boldsymbol{\rho}_0^A \mathbf{r}_0^{\mathbf{m}} \le h_0^{-N_{\mathrm{low}}}\,\exp\!\bigl(M_{\Phi,0}(V)\bigr), \tag{52}
   $$
   and separating $\Phi_0(V, \chi; \eta, J_{\mathrm{comm}}) = \frac{1}{2}\chi^T C_0 D_0(V)\chi + \widetilde{\Phi}_0(V, \chi; \eta, J_{\mathrm{comm}})$ yields the sharper **principal Pfaffian cofactor majorant**
   $$
   \sum_{A, \mathbf{m}} \bigl|\mathcal{N}_{A, \mathbf{m}}(V)\bigr|\,\boldsymbol{\rho}_0^A \mathbf{r}_0^{\mathbf{m}} \le \Bigl(\max_{I \subset \mathcal{I}_0,\, |I|\text{ even}} h_0^{|I^c|}\,\bigl|\operatorname{Pf}\bigl((C_0 D_0(V))_{I^c I^c}\bigr)\bigr|\Bigr)\,h_0^{-N_{\mathrm{low}}}\,\exp\!\bigl(|\widetilde{\Phi}_0(V)|_{h_0, \boldsymbol{\rho}_0, \mathbf{r}_0}\bigr), \tag{53}
   $$
   which remains finite on $\Sigma_{\mathrm{zero}} := \{V : \det D_0(V) = 0\}$.

2. **Two-Clause Interface Criterion for Normalized Physical Source Analyticity (`cliff40-19` / `#153`):** Suppose $\mu_0$ satisfies:
   - **Clause `(L1)` (Signed Vacuum Screen Lower Bound, cf. `ContinuumIngredients.lean:165`):** There exists a measurable good set $\Omega_{\mathrm{good}} \subset \mathcal{U}_0$ and constants $\delta_+ > \delta_- \ge 0$ such that
     $$
     \mathbb{E}_{\mu_0}\bigl[W_{\mathrm{low}}\mathbf{1}_{\Omega_{\mathrm{good}}}\bigr] \ge \delta_+, \qquad \mathbb{E}_{\mu_0}\bigl[|W_{\mathrm{low}}|\mathbf{1}_{\Omega_{\mathrm{good}}^c}\bigr] \le \delta_-, \qquad \delta_{\mathrm{sign}} := \delta_+ - \delta_- > 0; \tag{54}
     $$
   - **Clause `(L2)` (Cofactor Envelope $L^1(\mu_0)$ Bound):** $\mathcal{K}_{\mathrm{cof}} := \mathbb{E}_{\mu_0}\bigl[h_0^{-N_{\mathrm{low}}}\exp(M_{\Phi,0}(V))\bigr] < \infty$.

   Then for every sub-radius factor $\lambda \in \bigl(0,\, \frac{\delta_{\mathrm{sign}}}{2\mathcal{K}_{\mathrm{cof}}}\bigr]$, on the scaled physical source polydisc $\lambda \mathcal{D}_{\mathrm{src},0} := \{(\lambda \boldsymbol{\rho}_0, \lambda \mathbf{r}_0)\}$:
   $$
   \bigl|\mathbb{E}_{\mu_0}[W_{\mathrm{low}}]\bigr| \ge \delta_{\mathrm{sign}} > 0, \qquad \sum_{(A,\mathbf{m}) \ne (\emptyset, \mathbf{0})} \frac{\bigl|\mathbb{E}_{\mu_0}[\mathcal{N}_{A,\mathbf{m}}]\bigr|}{\bigl|\mathbb{E}_{\mu_0}[W_{\mathrm{low}}]\bigr|}(\lambda\boldsymbol{\rho}_0)^A (\lambda\mathbf{r}_0)^{\mathbf{m}} \le \frac{\lambda\,\mathcal{K}_{\mathrm{cof}}}{\delta_{\mathrm{sign}}} \le \frac{1}{2}, \tag{55}
   $$
   so the normalized physical cumulant functional $\log\bigl(Z_{\mathrm{phys}}(\eta, J_{\mathrm{comm}})/Z_{\mathrm{phys}}(0,0)\bigr)$ is analytic on $\lambda\mathcal{D}_{\mathrm{src},0}$ with total series norm at most $\log 2$, **even if $W_{\mathrm{low}}(V)$ vanishes or changes sign on $\Omega_{\mathrm{good}}^c$**.

**Proof.** In $\exp(-\Phi_0) = \sum_{I \subset \mathcal{I}_0} G_I(V; \eta, J_{\mathrm{comm}})\chi_I$, the Berezin integral $\int \mathrm{d}_{C_0}\chi = \operatorname{Pf}(C_0)^{-1}\int \mathrm{d}\chi$ extracts $\pm G_{\mathcal{I}_0}(V; \eta, J_{\mathrm{comm}})$ (`|\operatorname{Pf}(C_0)| = 1`). Since $h_0^{N_{\mathrm{low}}} \sum_{A,\mathbf{m}} |G_{\mathcal{I}_0; A, \mathbf{m}}| \boldsymbol{\rho}_0^A \mathbf{r}_0^{\mathbf{m}} \le |\exp(-\Phi_0)|_{h_0, \boldsymbol{\rho}_0, \mathbf{r}_0} \le \exp(M_{\Phi,0}(V))$ (`w1_body_soul` Lemma N.1(iii)), multiplying by $h_0^{-N_{\mathrm{low}}}$ gives (52). Writing $e^{-\Phi_0} = e^{-\frac{1}{2}\chi^T C_0 D_0 \chi} e^{-\widetilde{\Phi}_0}$ and pairing each $\chi_I$ from $e^{-\widetilde{\Phi}_0} = \sum_{I, A, \mathbf{m}} \widetilde{G}_{I; A, \mathbf{m}}\chi_I \eta_A J_{\mathrm{comm}}^{\mathbf{m}}$ with the complementary top coefficient $\pm\operatorname{Pf}((C_0 D_0)_{I^c I^c})$ of $e^{-\frac{1}{2}\chi^T C_0 D_0 \chi}$ gives
$$
\sum_{A,\mathbf{m}} |\mathcal{N}_{A,\mathbf{m}}| \boldsymbol{\rho}_0^A \mathbf{r}_0^{\mathbf{m}} \le \sum_I \Bigl(h_0^{|I|}\sum_{A,\mathbf{m}}|\widetilde{G}_{I;A,\mathbf{m}}|\boldsymbol{\rho}_0^A \mathbf{r}_0^{\mathbf{m}}\Bigr)\Bigl(h_0^{|I^c|}\bigl|\operatorname{Pf}\bigl((C_0 D_0)_{I^c I^c}\bigr)\bigr|\Bigr)\,h_0^{-N_{\mathrm{low}}},
$$
using $|I| + |I^c| = N_{\mathrm{low}}$, which proves (53). Finally, under `(L1)`, $|\mathbb{E}_{\mu_0}[W_{\mathrm{low}}]| \ge \mathbb{E}_{\mu_0}[W_{\mathrm{low}}\mathbf{1}_{\Omega_{\mathrm{good}}}] - \mathbb{E}_{\mu_0}[|W_{\mathrm{low}}|\mathbf{1}_{\Omega_{\mathrm{good}}^c}] \ge \delta_+ - \delta_- = \delta_{\mathrm{sign}} > 0$. Since $W_{\mathrm{low}}(V) = \mathcal{N}_{\emptyset, \mathbf{0}}(V)$ is the $(\emptyset, \mathbf{0})$ summand of (52), $\delta_{\mathrm{sign}} \le \delta_+ \le \mathbb{E}_{\mu_0}[|W_{\mathrm{low}}|] \le \mathcal{K}_{\mathrm{cof}}$, so every $\lambda \in \bigl(0,\, \frac{\delta_{\mathrm{sign}}}{2\mathcal{K}_{\mathrm{cof}}}\bigr]$ automatically satisfies $\lambda \le \frac{1}{2} < 1$; every non-vacuum term $(A, \mathbf{m}) \ne (\emptyset, \mathbf{0})$ has degree $|A| + |\mathbf{m}| \ge 1$, hence acquires at least one factor of $\lambda \in (0, 1]$ on $\lambda\mathcal{D}_{\mathrm{src},0}$, giving
$$
\sum_{(A,\mathbf{m})\ne(\emptyset,\mathbf{0})} \bigl|\mathbb{E}_{\mu_0}[\mathcal{N}_{A,\mathbf{m}}]\bigr|(\lambda\boldsymbol{\rho}_0)^A(\lambda\mathbf{r}_0)^{\mathbf{m}} \le \lambda\,\mathbb{E}_{\mu_0}\!\left[\sum_{(A,\mathbf{m})\ne(\emptyset,\mathbf{0})} |\mathcal{N}_{A,\mathbf{m}}|\boldsymbol{\rho}_0^A \mathbf{r}_0^{\mathbf{m}}\right] \le \lambda\,\mathcal{K}_{\mathrm{cof}},
$$
which proves (55) and bounds $|\log(1 + \Delta)| \le \sum_{m\ge 1} |\Delta|^m/m \le \log 2$ for $|\Delta| \le 1/2$. $\square$

---

## 5. Summary of Negative Controls and Upstream November Cross-Walk

| Control ID | Omitted / Broken Mechanism | Resulting Mathematical Failure | Formal / Exact Verification |
|---|---|---|---|
| `NC1` | Omit conditional denominator subtraction $-\log Z_{k,\mathrm{cond}}(V;0)$ in gauge-jet / source derivatives | Replaces $\operatorname{Cov}_{\nu_{k,V}}(\ell_V, \mathcal{S})$ by $\mathbb{E}_{\nu_{k,V}}[\ell_V \mathcal{S}]$, leaving an extensive $O(|\Lambda_k|)$ disconnected error $\mathbb{E}[\ell_V]\mathbb{E}[\mathcal{S}]$ | Lean `nc1_omitted_denominator_obstruction` + Python `NC1` |
| `NC2` | Drop pure-fluctuation quadratic contact $-\frac{1}{2}\eta^T F_k S_k F_k^T\eta$ or repeated-insertion bubble $-\frac{1}{2}\operatorname{Tr}(M_k^{-1}\Gamma_\alpha M_k^{-1}\Gamma_\beta)$ | Violates exact Berezin pushforward at coincident/overlapping composite bilinear or current insertions | Lean `nc2_omitted_collision_contact_obstruction` + Python `NC2` |
| `NC3` | Drop source-row contact variation $+\eta^T F_k \mathcal{A}_\xi \psi$ or mixed Schur bridge in blocked axial/breaking Ward identity | Coarse integrated axial/breaking Ward identity $\int \mathrm{d}_{C_{k-1}}\chi\,(\mathcal{T}_k \mathcal{W}_{\xi,k}) = 0$ fails identically at $\eta \ne 0$ | Lean `nc3_omitted_source_contact_ward_obstruction` + Python `NC3` |
| `NC4` | Complete the square on physical $D_k(U)^{-1}$ instead of lifted fluctuation $M_k(U)^{-1}$ + retained coarse cofactors | Propagator and normalized moments blow up as $\varepsilon^{-1}, \varepsilon^{-2}$ across a near-zero Majorana quartet $\varepsilon \to 0$, whereas `M_k` Schur + coarse cofactor is smooth through $\varepsilon = 0$ | Lean `nc4_naive_physical_inverse_blowup` + Python `NC4` |

### Alignment with Pinned November Archives

1. **`OpenAI-QCD-20261104` (`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`):**
   - `Target/Calibration.lean` (`Transported`, L167--171; `SectionLaws.mesons`, L189--191): Carries immutable bare source labels along the exact vacuum RG sequence `Carried f (P.base d)`, matching our fixed-tag physical source book $\mathcal{B}_{\mathrm{src}}$ and canonical conversion (2)--(3).
   - `VStages/MirrorW.lean` (`Tavern`, L56--60; `LinkT`, L60), `VStages/FullRun.lean` (`Melt.chamber`, L142--162), `Massive/Kindred/Studio.lean` (`Camera`, L59--62; `Launch`, L71--72), `AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/Intake.lean` (`Intake`, L42--50): Enforce one-step parameter relays and connected-activity intake caps along a single trajectory.
   - `Massive/Aperture/Mass.lean` (`flux`, L44; `prized`, L72--77) and `QCD/docs/mass-current-normalization.md` (L35--55): Exhibit exact Grassmann bilinear source factorization and spectator-retaining finite-lattice Ward contact identities (`PCAC.axialWard`, `PCAC.charge`), directly mirrored for `SU(2)` Majorana fermions by Proposition 3.1 and Theorem 2 Eqs. (37)--(39).
2. **`OpenAI-chiral-20261115` (`986dd35e0c0c930b90b0cd5886fb066ff7126be0`):**
   - `GaugeFieldConstruction/ContinuumIngredients.lean` (`IntegralReadOnTorus`, L127--130; `BareMeasurementsOnOnePath.on_elected`, L157--167, specifically `1/2 < ||IntegralReadOnTorus process k Y||` on L165): Isolates the terminal vacuum-screen denominator bound from step-by-step bare source transport, matching our separation between Theorem 1 (local one-step transport) and Theorem 3C Clause `(L1)` (`cliff40-19` / `#153`).
   - `YM/SU5/Reconstruction/AllGrades/Crown.lean` (`tariff_leg`, L118; `story_lives`, L142--143) and `YM/SU5/Aria/Legion.lean` (`duo_positive`, L90--93): Track both bosonic and fermionic parity grades (`b : Bool`) on a single trajectory, reinforcing the requirement in Theorem 1 and Theorem 2 to retain odd linear spinor/supercurrent sources $\eta$ alongside even composite sources $J_{\mathrm{comm}}$.
