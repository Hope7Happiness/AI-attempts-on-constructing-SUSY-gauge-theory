# Effective inverse locality, connected link-support decompositions, and ordered analytic jets

Task `cliff40-04`, [Issue #138](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/138), parent [#116](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/116), umbrella [#134](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/134).
Route: `wilson_majorana`. Frozen gate: `C15` (interfacing with `C14`, `C16`, `C17`).
Human operator: Li Botao (`lbotao399-stack`).
AI system: Google Antigravity (`Gemini`, Blitz Pod A-1 constructive supplier builder).
Branch: `work/138-november-effective-inverse-jets`.
Base commit on `main`: `85526eb1237315a51e674408f064023da3a32b7a` (incorporating task baseline `8a3955f7e378c1e7779e4e9123f4a83a8ce63e84` and the 1 December 2026 November construction priority directive).
Date: 1 December 2026.

**Integration correction, 12 December 2026.** The original head `3bb55e9d8bcac47b470df4d5cfb77947ad13a632` had unsupported domain, small-torus, and Cauchy-tube statements. This corrected copy makes their restrictions and repairs explicit; see [integration_scope_correction_20261212.md](integration_scope_correction_20261212.md) for the original claims, exact controls, provenance, and remaining admission requirements. No actual renormalization-group trajectory or score is admitted here.

---

## 1. Pinned conventions, November donor interface, and scope boundary

### 1.1 Lattice geometry, spin-color-seam algebra, and changing calendar

All regulator, Grassmann, Clifford, charge-conjugation, quaternionic-reality, antiperiodic-seam, and composed-blocking conventions match `[ROUTE]`, `[03_norms]`, `[N15]`, `[W1]`, `[W2]`, `[OpenCov]`, `[C01]`, `[C03]`, `[C05]`, and `[NovAdj]` without modification:

1. **Fine and coarse tori on a changing odd calendar.** At renormalization step $k$ (written forward $k \to k+1$ along blocking as in `[C03]`, corresponding to fine-to-coarse level $m+1 \to m$ in `[03_norms]` Section 0), let
   \[
   \Lambda_k = \prod_{\nu=0}^{3} \mathbb{Z}/N_{k,\nu}\mathbb{Z},
   \qquad
   \Lambda_{k+1} = \prod_{\nu=0}^{3} \mathbb{Z}/N_{k+1,\nu}\mathbb{Z},
   \qquad
   N_{k,\nu} = L_k N_{k+1,\nu},
   \tag{1}
   \]
   where $L_k = 3^{j_k} \ge 3$ ($j_k \ge 1$; more generally any finite odd factor chain $L_k = L_{k,1}\cdots L_{k,j_k}$ with odd $L_{k,r} \ge 3$ as in `[C01]` Eq. (9)) is the level-$k$ odd block ratio and $B_k, B_{k+1} \ge 1$ are the level-$k$ and level-$(k+1)$ cover radii (`coverSize` in `YM/RG/History.lean:82`). Neither $L_k$ nor $B_k$ is assumed constant in $k$. On any torus $\Lambda_n$, write
   \[
   \operatorname{dist}_{1,\Lambda_n}(x,y) := \min_{\ell \in \mathbb{Z}^4} |x - y + n\ell|_1,
   \qquad
   \operatorname{sep}_{\Lambda_n}(x,y) := \min_{\ell \in \mathbb{Z}^4} \|x - y + n\ell\|_\infty,
   \tag{2}
   \]
   noting $\operatorname{sep}_{\Lambda_n}(x,y) \le \operatorname{dist}_{1,\Lambda_n}(x,y) \le 4\operatorname{sep}_{\Lambda_n}(x,y)$. Each coarse site $X \in \Lambda_{k+1}$ labels the disjoint centered fine cell
   \[
   \mathcal{C}_{L_k}(X) := \Bigl\{ x \in \Lambda_k : x - L_k X \equiv r \pmod{N_k},\; r \in \Bigl\{-\frac{L_k-1}{2},\dots,\frac{L_k-1}{2}\Bigr\}^4 \Bigr\},
   \qquad
   \Lambda_k = \bigsqcup_{X \in \Lambda_{k+1}} \mathcal{C}_{L_k}(X),
   \tag{3}
   \]
   with cell-projection map $\pi_k : \Lambda_k \to \Lambda_{k+1}$ sending $x \in \mathcal{C}_{L_k}(X)$ to $X$.

2. **Complete 12-component Majorana fiber and signed orthogonal links.** The fine and coarse Hilbert spaces are $\mathcal{H}_k := \mathbb{C}^{\Lambda_k} \otimes \mathbb{C}^3_{\mathrm{adj}} \otimes \mathbb{C}^4_{\mathrm{spin}}$ ($\dim \mathcal{H}_k = 12|\Lambda_k|$) and $\mathcal{H}_{k+1} := \mathbb{C}^{\Lambda_{k+1}} \otimes \mathbb{C}^3_{\mathrm{adj}} \otimes \mathbb{C}^4_{\mathrm{spin}}$. On $\mathbb{C}^4_{\mathrm{spin}}$ (`[N15]` Section 1.3, `[W1]` Lemma R.0):
   \[
   \gamma_0 = \sigma_3 \otimes I_2,\quad
   \gamma_a = -\sigma_2 \otimes \sigma_a\ (a=1,2,3),\quad
   C = \sigma_1 \otimes (\mathrm{i}\sigma_2),\quad
   \gamma_5 = \gamma_0\gamma_1\gamma_2\gamma_3 = -\sigma_1 \otimes I_2,\quad
   B = C\gamma_5 = -I_2 \otimes (\mathrm{i}\sigma_2),
   \tag{4}
   \]
   satisfying $\gamma_\nu^\dagger = \gamma_\nu$, $\{\gamma_\nu,\gamma_\rho\} = 2\delta_{\nu\rho} I_4$, $C^T = -C$, $C^2 = -I_4$, $C^\dagger C = I_4$, $C\gamma_\nu C^{-1} = -\gamma_\nu^T$, $B^T B = I_4$, $\det B = 1$, $B^T C B = C$, and $B\gamma_\nu B^{-1} = \overline{\gamma_\nu}$. Write $C_k := I_{\Lambda_k} \otimes I_3 \otimes C$ and $B_k := I_{\Lambda_k} \otimes I_3 \otimes B$.
   For a compact level-$k$ gauge configuration $V : \mathrm{Links}(\Lambda_k) \to \mathrm{SU}(2)$, its real adjoint representation $\operatorname{Ad}(V_{x,\nu})_{ab} = \frac{1}{2}\operatorname{tr}(\sigma_a V_{x,\nu}\sigma_b V_{x,\nu}^\dagger) \in \mathrm{SO}(3)$ combines with the field-independent antiperiodic temporal seam factor
   \[
   s_\nu(x) := \begin{cases} -1, & \nu = 0 \text{ and } x_0 = \tau_k, \\ +1, & \text{otherwise}, \end{cases}
   \qquad
   \widetilde{V}_{x \to x + e_\nu} := s_\nu(x)\operatorname{Ad}(V_{x,\nu}) \in \mathrm{O}(3),
   \qquad
   \widetilde{V}_{x + e_\nu \to x} := \widetilde{V}_{x \to x + e_\nu}^{-1} = \widetilde{V}_{x \to x + e_\nu}^T.
   \tag{5}
   \]
   Looping once around the temporal circle multiplies any flat or curved transport by $\prod_{x_0=0}^{N_{k,0}-1} s_0(x) = -1$; blocking by odd $L_k$ preserves this $-1$ coarse thermal holonomy (`(-1)^{L_k} = -1`, `[C01]` Section 4.3).

3. **Literal composed ratio-3 block and full positive matrix contact.** Following `[C01]` Eqs. (4)--(8) at precision $a = 1$, let $Q_{L_k}(V) := Q_{j_k}(V)\cdots Q_1(V) : \mathcal{H}_k \to \mathcal{H}_{k+1}$ be the collapsed composition of $j_k$ centered ratio-$3$ averages, with every coarse link inside $Q_r$ expanded into ordered fine links of $V$ in $\mathcal{C}_{L_k}(X)$ (each path having length $\le 2(L_k - 1)$ and fine-edge multiplicity $\le j_k$). Its accumulated site-diagonal spin-scalar contact matrix
   \[
   c_1 := 0,\qquad
   c_{3^{r+1}}(V) := \frac{1}{3} I + \frac{1}{3} Q_{r+1}(V)\,c_{3^r}(V)\,Q_{r+1}(V)^T,
   \qquad
   c_{L_k}(V) = \bigoplus_{X \in \Lambda_{k+1}} \bigl(c_{L_k,\mathrm{col}}(V; X) \otimes I_4\bigr)
   \tag{6}
   \]
   satisfies on every real compact gauge field $V$ (`[C01]` Eq. (7)):
   \[
   \frac{1}{3} I \le \frac{81}{242}(1 - 243^{-j_k}) I \le c_{L_k}(V) \le \frac{1 - L_k^{-1}}{2} I < \frac{1}{2} I,
   \qquad
   2 I < \frac{2}{1 - L_k^{-1}} I \le c_{L_k}(V)^{-1} \le 3 I,
   \tag{7}
   \]
   collapsing at the flat connection $V = \mathbf{1}$ to $c_{L_k}(\mathbf{1}) = \frac{1 - L_k^{-1}}{2} I$ (distinct from the direct ratio-$L_k$ contact $L_k^{-1} I$ whenever $j_k \ge 2$).

### 1.2 Upstream November donor declarations and exact Majorana adaptation

Per `NOVEMBER-CONSTRUCTION-PRIORITY.md` Steps 2--3, this supplier adapts two specific upstream November mechanisms while enforcing our untwisted single-gluino $\mathrm{SU}(2)$ Wilson-Majorana obligations:

- **Massive QCD (`yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`):**
  - `proof/YM/AnalyticBridge/NONFLAT_COVARIANCE_LOCALITY/Inverse.lean:31-79` (`PolePrices`, `price_steps`, `purchase`, `BoardPrices`, `BoardPrices.cap`, blob `4966c51edae2b86838419dd77704c852b7f5bde0`): prices nonflat inverse jets under a positive symmetric floor `FreeResolvent.Gap (F x) Y` and `F.IsSymm`.
  - `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130` (`slab`, `probe`, `err`, `covariance`, `columns_pay`, `defect_pay`, `error_eq`, `error_pay`, blob `71fc8f2f7d54f82c96211195a941c1b5235dc46b`): restricts a curved operator to local boxes `W.box j` and controls the resolvent truncation error `probe W A u V - eye A u V = eye A u V * err W A u V` with exponential decay `Real.exp (-spare p * N)` and smooth jet product bounds (`never let derivatives act on named hard indicators`).
  - `proof/YM/Massive/Finite/Core.lean:28-97` (`Regulator`, `Regulator.D`, `Regulator.gaugeRate`, blob `5d7023d99f5dd9d7de4e99da376785561095154a`) and `proof/YM/VStages/MeltQ.lean:98-140` (`Supply`, `purchasing`, `Epitome`, blob `6c0a109ab583d12ebe43eaa0d3970015e7fe7322`): defines the finite-volume Wilson regulator with antiperiodic temporal seams and post-ratio coupling-entrance purchasing.
- **Chiral SU(5) (`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`):**
  - `GaugeFieldConstruction/BifoldPV.lean:77-118` (`NboltPV`, `AcclimatedPV`, `bareViewPV`, `RaiseProjectPV`, `GrassRepresentationPV`, `DigramPV`, blob `4bab6115bdf272c0aa9f74f5a33a9a5cc4c54077`), audited in `[NovAdj]` Sections 2--5: uses finite-range polynomial approximations on acclimated backgrounds together with projected Weyl subspace operators (`IsStarProjection`).

**Crucial adaptation boundary.** In `NONFLAT_COVARIANCE_LOCALITY/Inverse.lean`, `BoardPrices` assumes `IsSymm` (self-adjoint/positive-definite Dirac normal operators), while `BifoldPV.lean` uses projected Weyl Fock subspaces. Under our standing rules (`NOVEMBER-CONSTRUCTION-PRIORITY.md`), we adopt **no subspace projection** and **never square the Majorana operator**: at every scale $k$, the quadratic fermion action is $\frac{1}{2}\psi^T K_k(V; m)\psi$ with $K_k(V; m) = C_k D_k(V; m) = -K_k(V; m)^T$, where $D_k(V; m)$ is **not** reset to bare nearest-neighbor $D_W(m; V)$, and the fluctuation operator
\[
M_k(V; m) := D_k(V; m) + P_k(V),
\qquad
P_k(V) := L_k^{-1} Q_{L_k}(V)^T c_{L_k}(V)^{-1} Q_{L_k}(V),
\tag{8}
\]
is **non-Hermitian accretive** ($\operatorname{Re} M_k(V_0; m_{0,k}) \ge \gamma_k I$) rather than Hermitian positive definite. All results below are preconditional gauge-local theorems on $V$ before conditional integration against $\nu_W(\mathrm{d}V)$; conditional gauge integration, rough-field warning invoices, and tuned Ward-mass shooting remain in downstream tasks `#141`, `#142`, `#143`, `#144`, `#145`, `#146`, `#149`, and `#150`. Canonical scores (`25/26/40`) and frozen acceptance texts are untouched.

---

## 2. Effective skew-Majorana operator class and Theorem 1 (Common tube and Combes-Thomas bounds)

### 2.1 Admitted effective operator class with connected link-support atoms

Unlike `[OpenCov]` (which treated only the bare nearest-neighbor Wilson operator $D_W$), an effective Majorana Dirac operator $D_k(V; m)$ after $k \ge 1$ blocking steps contains generated non-nearest-neighbor terms -- including straight next-nearest hops ($\pm 2 e_\mu$), corner/mixed-momentum third-order stencils ($\pm e_\mu \pm e_\nu$ generating $\mathrm{i}\gamma_\mu p_\mu p_\nu^2$), and quasi-local tails (`[W4]`, `[C05]` Theorem 3.1). We capture the entire effective class without ever resetting $D_k$ to $D_W$.

**Definition 2.1 (Admitted effective skew-Majorana class $\mathcal{A}_k(\alpha_k, M_{D,k})$).** Fix a spatial/link decay exponent $\alpha_k > 0$ and a finite constant $M_{D,k} \ge 0$. An operator family $D_k(V; m)$ on $\mathcal{H}_k$ belongs to $\mathcal{A}_k(\alpha_k, M_{D,k})$ if
\[
D_k(V; m) = m I_{\mathcal{H}_k} + \sum_{\omega \in \Omega_k} D_{k,\omega}(V),
\qquad
K_k(V; m) := C_k D_k(V; m) = m C_k + \sum_{\omega \in \Omega_k} C_k D_{k,\omega}(V),
\tag{9}
\]
where $\Omega_k$ is an index set of **connected link-support atoms** satisfying:

Connectivity and $|E_\omega|$ count the underlying unoriented edges; every maximum in (10) and (16) includes both oriented link matrices for each such edge.

1. **Connected link support and multilinear walk structure.** Each $\omega \in \Omega_k$ has endpoints $(x_\omega^-, x_\omega^+) \in \Lambda_k \times \Lambda_k$ with $D_{k,\omega}(V) = \mathbf{1}_{\{x_\omega^-\}} D_{k,\omega}(V) \mathbf{1}_{\{x_\omega^+\}}$, a finite connected unoriented edge set $E_\omega \subset \mathrm{Links}(\Lambda_k)$ whose vertex set $V(E_\omega) \subset \Lambda_k$ is $\ell^1$-connected and contains $\{x_\omega^-, x_\omega^+\}$ when $E_\omega$ is nonempty (an atom with $E_\omega=\emptyset$ and coincident endpoints has the single endpoint as its site support), and an integer link-degree $\ell(\omega) \ge |E_\omega| \ge \operatorname{dist}_{1,\Lambda_k}(x_\omega^-, x_\omega^+)$ ($\ell(\omega) = 0 \implies E_\omega = \emptyset$ and $x_\omega^- = x_\omega^+$) such that $D_{k,\omega}(\widetilde{V})$ is a finite sum of multilinear products of at most $\ell(\omega)$ oriented signed link matrices $\widetilde{V}_{e_1},\dots,\widetilde{V}_{e_s}$ ($e_r \in E_\omega$, $0 \le s \le \ell(\omega)$) with link-independent spin-color amplitude $w_\omega \ge 0$:
   \[
   \|D_{k,\omega}(\widetilde{V})\| \le w_\omega \bigl(\max_{e \in E_\omega} \|\widetilde{V}_e\|\bigr)^{\ell(\omega)},
   \qquad
   \|D_{k,\omega}(\widetilde{V}) - D_{k,\omega}(\widetilde{V}')\| \le w_\omega\,\ell(\omega)\,\Bigl(\max_{e \in E_\omega}\max\{\|\widetilde{V}_e\|,\|\widetilde{V}'_e\|\}\Bigr)^{\max(\ell(\omega)-1,0)} \max_{e \in E_\omega} \|\widetilde{V}_e - \widetilde{V}'_e\|
   \tag{10}
   \]
   for every assignment $\widetilde{V} : \mathrm{Links}(\Lambda_k) \to M_3(\mathbb{C})$ with $\widetilde{V}_{e^{-1}} := \widetilde{V}_e^{-1}$ (when invertible).
2. **Paired Majorana skew-symmetry and quaternionic reality.** There is an involution $\omega \mapsto \omega^*$ on $\Omega_k$ with $x_{\omega^*}^- = x_\omega^+$, $x_{\omega^*}^+ = x_\omega^-$, $E_{\omega^*} = E_\omega$, $\ell(\omega^*) = \ell(\omega)$, and $w_{\omega^*} = w_\omega$ such that whenever $\widetilde{V}_{e^{-1}} = \widetilde{V}_e^T$ for all $e$ (in particular on every real compact $V$ and on every complexified Lie-increment configuration $\widetilde{V}(\mathbf{z})$ below),
   \[
   \bigl(C_k D_{k,\omega}(\widetilde{V})\bigr)^T = - C_k D_{k,\omega^*}(\widetilde{V})
   \quad\Longrightarrow\quad
   K_k(\widetilde{V}; m)^T = - K_k(\widetilde{V}; m),
   \tag{11}
   \]
   and on every real compact $V$ and $m \in \mathbb{R}$, $\overline{D_{k,\omega}(V)} = B_k D_{k,\omega}(V) B_k^{-1}$.
3. **Volume-independent exponential atom budget.** Uniformly in the torus periods $N_{k,\nu}$,
   \[
   \max\Bigl\{
   \sup_{x \in \Lambda_k} \sum_{\omega \in \Omega_k : x_\omega^- = x} e^{\alpha_k \ell(\omega)} w_\omega,\;
   \sup_{y \in \Lambda_k} \sum_{\omega \in \Omega_k : x_\omega^+ = y} e^{\alpha_k \ell(\omega)} w_\omega
   \Bigr\} \le M_{D,k}.
   \tag{12}
   \]

*Remark 2.1 (Concrete inhabitants of $\mathcal{A}_k(\alpha_k, M_{D,k})$).*
- Bare Wilson $D_W(m; V)$ has $\ell \in \{0, 1\}$ with $M_{D,k} = 4 + 8 e^{\alpha_k}$ for any $\alpha_k > 0$.
- The covariant reference $D_{\mu,z}(V)$ of `[C05]` Theorem 3.1 (`|\mu| \le 2^{-16}`, $z \in [1/2, 2]$) lifts each displacement $r \in \mathbb{Z}^4$ along $|\mathcal{P}(r)|$ shortest paths of length $\ell = |r|_1$, giving $D_{\mu,z}(V) \in \mathcal{A}_k(\alpha_k, 3 S_4(2^{-24} - \alpha_k))$ for every $0 < \alpha_k < 2^{-24}$, where
  \[
  S_4(\eta) := \sum_{r \in \mathbb{Z}^4} e^{-\eta |r|_1} = \Bigl(\frac{1 + e^{-\eta}}{1 - e^{-\eta}}\Bigr)^4 \le \Bigl(1 + \frac{2}{\eta}\Bigr)^4 \qquad (\eta > 0),
  \tag{13}
  \]
  using $e^\eta - 1 \ge \eta \implies \frac{e^\eta + 1}{e^\eta - 1} = 1 + \frac{2}{e^\eta - 1} \le 1 + \frac{2}{\eta}$.
- Any curved third-order mixed-momentum / next-nearest stencil generated by ratio-$3$ blocking (such as symmetric shortest-path lifts of $\pm 2 e_\mu$ and $\pm e_\mu \pm e_\nu$ with symbol $2\mathrm{i} c_{\mathrm{mix}} \gamma_\mu \sin p_\mu (1 - \cos p_\nu) = \mathrm{i} c_{\mathrm{mix}} \gamma_\mu p_\mu p_\nu^2 + O(p^5)$, tested in `verify_effective_inverse_jets.py`) belongs to $\mathcal{A}_k(\alpha_k, M_{D,k})$ with $\ell(\omega) \in \{0, 1, 2, 3\}$ and $D_k \ne D_W$.

**Lemma 2.1 (Holomorphic skew-symmetry on ordered complex Lie increments).** Let $V_0 : \mathrm{Links}(\Lambda_k) \to \mathrm{SU}(2)$ be any real compact configuration with signed orthogonal links $\widetilde{V}_{0,e} \in \mathrm{O}(3)$. For any ordered list $[A_1, \dots, A_n]$ of $\mathfrak{su}(2)$-valued link directions and complex parameters $\mathbf{z} = (z_1, \dots, z_n) \in \mathbb{C}^n$, define
\[
\widetilde{V}_e(\mathbf{z}) := \exp(z_n \operatorname{ad} A_{n,e})\cdots \exp(z_1 \operatorname{ad} A_{1,e})\,\widetilde{V}_{0,e},
\qquad
\widetilde{V}_{e^{-1}}(\mathbf{z}) := \widetilde{V}_e(\mathbf{z})^{-1}.
\tag{14}
\]
Because $\operatorname{ad} X \in \mathfrak{so}(3)$ satisfies $(\operatorname{ad} X)^T = -\operatorname{ad} X$ for every $X \in \mathfrak{su}(2)$, each factor $\exp(z_r \operatorname{ad} A_{r,e})$ is complex orthogonal: $(\exp(z_r \operatorname{ad} A_{r,e}))^T = \exp(-z_r \operatorname{ad} A_{r,e}) = (\exp(z_r \operatorname{ad} A_{r,e}))^{-1}$. Consequently $\widetilde{V}_e(\mathbf{z})^T = \widetilde{V}_e(\mathbf{z})^{-1} = \widetilde{V}_{e^{-1}}(\mathbf{z})$ for all $\mathbf{z} \in \mathbb{C}^n$, so $K_k(\widetilde{V}(\mathbf{z}); m)^T = -K_k(\widetilde{V}(\mathbf{z}); m)$, $c_{L_k}(\widetilde{V}(\mathbf{z}))^T = c_{L_k}(\widetilde{V}(\mathbf{z}))$, and $(C_k M_k(\widetilde{V}(\mathbf{z}); m))^T = -C_k M_k(\widetilde{V}(\mathbf{z}); m)$ hold wherever the atom series converges locally uniformly and $c_{L_k}(\widetilde{V}(\mathbf{z}))$ is invertible, in particular on the common tube proved below. The exponential atom budget does not assert convergence for arbitrary complex increments in all of $\mathbb{C}^n$. $\square$

### 2.2 Common complex tube and weighted Combes-Thomas bounds

For any operator $A$ on $\mathcal{H}_k$ with $12 \times 12$ site blocks $A(x,y)$ and any $\sigma \ge 0$, write the weighted $\ell^1$-row / $\ell^\infty$-column Banach-algebra norm as in `[C05]` Eq. (2):
\[
\|A\|_{\mathrm{op},\sigma} := \max\Bigl\{
\sup_{x \in \Lambda_k} \sum_{y \in \Lambda_k} e^{\sigma \operatorname{dist}_{1,\Lambda_k}(x,y)} \|A(x,y)\|,\;
\sup_{y \in \Lambda_k} \sum_{x \in \Lambda_k} e^{\sigma \operatorname{dist}_{1,\Lambda_k}(x,y)} \|A(x,y)\|
\Bigr\},
\tag{15}
\]
satisfying $\|A\|_{\ell^2 \to \ell^2} \le \|A\|_{\mathrm{op},0} \le \|A\|_{\mathrm{op},\sigma}$ and $\|AB\|_{\mathrm{op},\sigma} \le \|A\|_{\mathrm{op},\sigma}\|B\|_{\mathrm{op},\sigma}$. Given a real compact reference link field $V_0$ and real reference mass $m_{0,k} \in \mathbb{R}$, define the complex link/mass tube
\[
\mathcal{T}_k(V_0; \varepsilon_k) := \Bigl\{
\widetilde{V} : \mathrm{Links}(\Lambda_k) \to M_3(\mathbb{C}) \;\Big|\;
\widetilde{V}_{e^{-1}} = \widetilde{V}_e^{-1},\;
\max_{e \in \mathrm{Links}(\Lambda_k)} \|\widetilde{V}_e - \widetilde{V}_{0,e}\| \le \varepsilon_k
\Bigr\},
\qquad
\mathcal{D}_k(m_{0,k}; \delta_{m,k}) := \{m \in \mathbb{C} : |m - m_{0,k}| \le \delta_{m,k}\}.
\tag{16}
\]

**Theorem 1 (Common complex tube and weighted row/Gram Combes-Thomas bounds for $(C_k M_k)^{-1}$).** Let $D_k \in \mathcal{A}_k(\alpha_k, M_{D,k})$ and suppose at $(V_0, m_{0,k})$ the fluctuation operator $M_k(V_0; m_{0,k}) = D_k(V_0; m_{0,k}) + P_k(V_0)$ satisfies the `[C03]` accretivity condition
\[
\operatorname{Re} M_k(V_0; m_{0,k}) := \frac{1}{2}\bigl(M_k(V_0; m_{0,k}) + M_k(V_0; m_{0,k})^\dagger\bigr) \ge \gamma_k I_{\mathcal{H}_k},
\qquad \gamma_k > 0.
\tag{17}
\]
Define the level-only constants (independent of the torus periods $N_{k,\nu}$):
\[
\begin{aligned}
\alpha_{1,k} &:= \min\Bigl\{\frac{\alpha_k}{2},\; \frac{1}{4(L_k - 1)}\Bigr\} > 0,
\qquad
L_{D,k} := \frac{4 M_{D,k}}{\alpha_k e},
\qquad
M_{\mathrm{off},k} := M_{D,k} + \frac{24 e}{L_k}, \\
\varepsilon_k &:= \min\Bigl\{
\frac{\alpha_k}{4},\;
\frac{1}{24(L_k - 1)},\;
\frac{\gamma_k}{4\bigl(L_{D,k} + 144\bigr)}
\Bigr\} > 0,
\qquad
\delta_{m,k} := \frac{\gamma_k}{4} > 0, \\
\mu_k &:= \frac{\gamma_k\,\alpha_{1,k}}{\gamma_k + 4 M_{\mathrm{off},k}} \in (0, \alpha_{1,k}).
\end{aligned}
\tag{18}
\]
Then for every $(\widetilde{V}, m) \in \mathcal{T}_k(V_0; \varepsilon_k) \times \mathcal{D}_k(m_{0,k}; \delta_{m,k})$:

1. **Common holomorphic tube and uniform accretive margin.** Every coarse block $c_{L_k}(\widetilde{V}; X)$ is invertible on its $12$-dimensional fiber with $\|c_{L_k}(\widetilde{V})^{-1}\| \le 6$, $\|Q_{L_k}(\widetilde{V})\| \le 2$, $\|M_k(\widetilde{V}; m) - M_k(V_0; m_{0,k})\|_{\ell^2 \to \ell^2} \le \frac{\gamma_k}{2}$, and
   \[
   \operatorname{Re} M_k(\widetilde{V}; m) \ge \frac{\gamma_k}{2} I_{\mathcal{H}_k},
   \qquad
   \|M_k(\widetilde{V}; m) - m I_{\mathcal{H}_k}\|_{\mathrm{op},\alpha_{1,k}} \le M_{\mathrm{off},k},
   \qquad
   \bigl\|\bigl(C_k M_k(\widetilde{V}; m)\bigr)^{-1}\bigr\|_{\ell^2 \to \ell^2} \le \frac{2}{\gamma_k},
   \tag{19}
   \]
   with $S_k(\widetilde{V}; m) := (C_k M_k(\widetilde{V}; m))^{-1} = M_k(\widetilde{V}; m)^{-1} C_k^{-1}$ jointly holomorphic in $(\widetilde{V}, m)$ and skew-symmetric ($S_k(\widetilde{V}; m)^T = -S_k(\widetilde{V}; m)$) whenever $\widetilde{V}_{e^{-1}} = \widetilde{V}_e^T$.
2. **$1$-Lipschitz exponential conjugation and weighted $\ell^2$/Gram bounds.** For **every** $1$-Lipschitz function $f : \Lambda_k \to \mathbb{R}$ ($|f(x) - f(y)| \le \operatorname{dist}_{1,\Lambda_k}(x,y)$ for all $x, y \in \Lambda_k$), let $(W_{\mu_k, f}\psi)(x) := e^{\mu_k f(x)}\psi(x)$. Then
   \[
   \operatorname{Re}\bigl(W_{\mu_k, f} M_k(\widetilde{V}; m) W_{\mu_k, f}^{-1}\bigr) \ge \frac{\gamma_k}{4} I_{\mathcal{H}_k},
   \qquad
   \bigl\|W_{\mu_k, f} S_k(\widetilde{V}; m) W_{\mu_k, f}^{-1}\bigr\|_{\ell^2 \to \ell^2} \le \frac{4}{\gamma_k}.
   \tag{20}
   \]
   In particular:
   - *(Pointwise and subset off-diagonal $\ell^2$ decay):* For all $x, y \in \Lambda_k$ and all $A, B \subseteq \Lambda_k$,
     \[
     \|S_k(\widetilde{V}; m)(x,y)\| \le \frac{4}{\gamma_k}\,e^{-\mu_k \operatorname{dist}_{1,\Lambda_k}(x,y)},
     \qquad
     \|\mathbf{1}_A S_k(\widetilde{V}; m) \mathbf{1}_B\|_{\ell^2 \to \ell^2} \le \frac{4}{\gamma_k}\,e^{-\mu_k \operatorname{dist}_{1,\Lambda_k}(A,B)}.
     \tag{21}
     \]
   - *(Weighted $\ell^2$-column/row and Pfaffian Gram bounds):* For every $(y, v) \in \Lambda_k \times \{1,\dots,12\}$,
     \[
     \Bigl(\sum_{x \in \Lambda_k} \sum_{u=1}^{12} e^{2\mu_k \operatorname{dist}_{1,\Lambda_k}(x,y)} \bigl|S_k(\widetilde{V}; m)_{(x,u),(y,v)}\bigr|^2\Bigr)^{1/2} \le \frac{4}{\gamma_k},
     \tag{22}
     \]
     and for every even index tuple $I = ((x_1, u_1), \dots, (x_{2p}, u_{2p}))$ on the $\widetilde{V}_{e^{-1}} = \widetilde{V}_e^T$ locus, Gram-Hadamard (`[W1]` Lemma S.3) gives
     \[
     \bigl|\operatorname{Pf}\bigl(S_k(\widetilde{V}; m)|_{I \times I}\bigr)\bigr| \le \Bigl(\frac{2}{\gamma_k}\Bigr)^p.
     \tag{23}
     \]
3. **Weighted $\ell^1$-row and $\ell^\infty$-column Banach bounds.** For every $0 \le \sigma < \mu_k$,
   \[
   \boxed{
   \bigl\|\bigl(C_k M_k(\widetilde{V}; m)\bigr)^{-1}\bigr\|_{\mathrm{op},\sigma}
   \le \frac{4}{\gamma_k}\,S_4(\mu_k - \sigma)
   \le \frac{4}{\gamma_k}\,\Bigl(1 + \frac{2}{\mu_k - \sigma}\Bigr)^4,
   }
   \tag{24}
   \]
   and at the midpoint exponent $\sigma = \mu_k / 2$, $\|(C_k M_k(\widetilde{V}; m))^{-1}\|_{\mathrm{op},\mu_k/2} \le \frac{4}{\gamma_k}\bigl(1 + \frac{4}{\mu_k}\bigr)^4$, with zero dependence on $|\Lambda_k|$.

*Proof.*
**(1)** For $\widetilde{V} \in \mathcal{T}_k(V_0; \varepsilon_k)$, every link satisfies $\|\widetilde{V}_e\| \le 1 + \varepsilon_k$ since $\|\widetilde{V}_{0,e}\| = 1$. Because $12(L_k - 1)\varepsilon_k \le \frac{1}{2}$, `[C01]` Eqs. (21)--(23) apply verbatim to each cell $\mathcal{C}_{L_k}(X)$: $\|Q_{L_k}(\widetilde{V})\| \le 2$, $\|c_{L_k}(\widetilde{V})^{-1}\| \le 6$, and $\|P_k(\widetilde{V}) - P_k(V_0)\|_{\ell^2 \to \ell^2} \le 144\frac{L_k - 1}{L_k}\varepsilon_k \le 144\varepsilon_k$. Moreover, for $x, y \in \mathcal{C}_{L_k}(X)$, each $12 \times 12$ block $Q_{L_k}(\widetilde{V})(X,x)$ is $L_k^{-2}$ times a convex average of path products of length $\le 2(L_k - 1)$, so $\|Q_{L_k}(\widetilde{V})(X,x)\| \le (1 + \varepsilon_k)^{2(L_k-1)} L_k^{-2} \le 2 L_k^{-2}$ and $\|P_k(\widetilde{V})(x,y)\| \le L_k^{-1}(2 L_k^{-2})\cdot 6 \cdot (2 L_k^{-2}) = 24 L_k^{-5}$. Since $|\mathcal{C}_{L_k}(X)| = L_k^4$, $\operatorname{dist}_{1,\Lambda_k}(x,y) \le 4(L_k - 1)$, and $4(L_k - 1)\alpha_{1,k} \le 1$, summing over $y \in \mathcal{C}_{L_k}(X)$ gives
\[
\|P_k(\widetilde{V})\|_{\mathrm{op},\alpha_{1,k}} \le L_k^4 \cdot e^{4(L_k - 1)\alpha_{1,k}} \cdot 24 L_k^{-5} \le \frac{24 e}{L_k}.
\tag{25}
\]
For $D_k(\widetilde{V}; m) - m I = \sum_{\omega \in \Omega_k} D_{k,\omega}(\widetilde{V})$, (10) and $\varepsilon_k \le \frac{\alpha_k}{4}$, $\alpha_{1,k} \le \frac{\alpha_k}{2}$ give:
- $e^{\alpha_{1,k}\ell(\omega)} \|D_{k,\omega}(\widetilde{V})\| \le w_\omega e^{(\alpha_{1,k} + \varepsilon_k)\ell(\omega)} \le w_\omega e^{\frac{3}{4}\alpha_k \ell(\omega)} \le w_\omega e^{\alpha_k \ell(\omega)}$, so $\|D_k(\widetilde{V}; m) - m I\|_{\mathrm{op},\alpha_{1,k}} \le M_{D,k}$ by (12); combining with (25) yields $\|M_k(\widetilde{V}; m) - m I\|_{\mathrm{op},\alpha_{1,k}} \le M_{\mathrm{off},k}$.
- Including the weight needed for the following norm, $e^{\alpha_k\ell(\omega)/2}\|D_{k,\omega}(\widetilde{V}) - D_{k,\omega}(V_0)\| \le \varepsilon_k w_\omega \ell(\omega)e^{3\alpha_k\ell(\omega)/4} = \varepsilon_k w_\omega e^{\alpha_k\ell(\omega)}\ell(\omega)e^{-\alpha_k\ell(\omega)/4} \le \frac{4}{\alpha_k e}\varepsilon_k w_\omega e^{\alpha_k\ell(\omega)}$ (using $\sup_{t \ge 0} t e^{-t} = e^{-1}$ at $t = \alpha_k \ell(\omega)/4$), so Schur's test and (12) give
  \[
  \|D_k(\widetilde{V}; m) - D_k(V_0; m_{0,k})\|_{\ell^2 \to \ell^2} \le |m - m_{0,k}| + \|D_k(\widetilde{V}; m_{0,k}) - D_k(V_0; m_{0,k})\|_{\mathrm{op},\alpha_k/2} \le \delta_{m,k} + L_{D,k}\varepsilon_k.
  \tag{26}
  \]
Adding $\|P_k(\widetilde{V}) - P_k(V_0)\|_{\ell^2 \to \ell^2} \le 144\varepsilon_k$ gives $\|M_k(\widetilde{V}; m) - M_k(V_0; m_{0,k})\|_{\ell^2 \to \ell^2} \le \delta_{m,k} + (L_{D,k} + 144)\varepsilon_k \le \frac{\gamma_k}{4} + \frac{\gamma_k}{4} = \frac{\gamma_k}{2}$. Since $\operatorname{Re}(A + E) \ge \operatorname{Re} A - \|E\|_{\ell^2 \to \ell^2} I$, (17) implies $\operatorname{Re} M_k(\widetilde{V}; m) \ge \frac{\gamma_k}{2} I$. Accretivity $\operatorname{Re}\langle\psi, M_k\psi\rangle \ge \frac{\gamma_k}{2}\|\psi\|_2^2$ gives $\|M_k^{-1}\|_{\ell^2 \to \ell^2} \le \frac{2}{\gamma_k}$, and unitarity of $C_k$ gives $\|S_k\|_{\ell^2 \to \ell^2} \le \frac{2}{\gamma_k}$. When $\widetilde{V}_{e^{-1}} = \widetilde{V}_e^T$, $(C_k M_k)^T = -C_k M_k$ gives $(S_k)^T = ((C_k M_k)^T)^{-1} = -S_k$.

**(2)** Let $f : \Lambda_k \to \mathbb{R}$ satisfy $|f(x) - f(y)| \le \operatorname{dist}_{1,\Lambda_k}(x,y)$. Because $W_{\mu_k, f}$ is site-diagonal, $W_{\mu_k, f}(m I) W_{\mu_k, f}^{-1} - m I = 0$. For $x, y \in \Lambda_k$, $|e^{\mu_k(f(x)-f(y))} - 1| \le e^{\mu_k |f(x)-f(y)|} - 1 \le e^{\mu_k \operatorname{dist}_{1,\Lambda_k}(x,y)} - 1 \le \frac{\mu_k}{\alpha_{1,k} - \mu_k} e^{\alpha_{1,k}\operatorname{dist}_{1,\Lambda_k}(x,y)}$ (since for all $0 < a < b$, $\frac{e^a - 1}{e^b} = \sum_{n=1}^\infty \frac{a^n}{n!} e^{-b} \le \sum_{n=1}^\infty \bigl(\frac{a}{b}\bigr)^n \frac{b^n}{n!} e^{-b} \le \bigl(\sum_{n=1}^\infty (a/b)^n\bigr)\bigl(\sum_{m=0}^\infty \frac{b^m}{m!} e^{-b}\bigr) = \frac{a}{b - a}$). Applying Schur's test to $W_{\mu_k, f}(M_k - m I)W_{\mu_k, f}^{-1} - (M_k - m I)$ therefore gives
\[
\bigl\|W_{\mu_k, f} M_k(\widetilde{V}; m) W_{\mu_k, f}^{-1} - M_k(\widetilde{V}; m)\bigr\|_{\ell^2 \to \ell^2}
\le \frac{\mu_k}{\alpha_{1,k} - \mu_k}\,\|M_k(\widetilde{V}; m) - m I\|_{\mathrm{op},\alpha_{1,k}}
\le \frac{\mu_k}{\alpha_{1,k} - \mu_k}\,M_{\mathrm{off},k} = \frac{\gamma_k}{4},
\tag{27}
\]
proving $\operatorname{Re}(W_{\mu_k, f} M_k W_{\mu_k, f}^{-1}) \ge \frac{\gamma_k}{2} I - \frac{\gamma_k}{4} I = \frac{\gamma_k}{4} I$ and $\|W_{\mu_k, f} S_k W_{\mu_k, f}^{-1}\|_{\ell^2 \to \ell^2} \le \frac{4}{\gamma_k}$ (since $W_{\mu_k, f} C_k^{-1} = C_k^{-1} W_{\mu_k, f}$). Choosing $f(z) := \min\{\operatorname{dist}_{1,\Lambda_k}(z, B),\, \operatorname{dist}_{1,\Lambda_k}(A, B)\}$ gives (21); choosing $f(z) := \operatorname{dist}_{1,\Lambda_k}(z, y)$ and applying $W_{\mu_k, f} S_k W_{\mu_k, f}^{-1}$ to $\delta_y \otimes e_v$ ($f(y) = 0$) gives (22); writing $S_{i_r, i_s} = \langle e_{i_r}, S_k e_{i_s}\rangle$ (in the real Euclidean bilinear pairing on $\mathbb{C}^{12|\Lambda_k|}$: $u_r = e_{i_r}$, $v_s = \overline{S_k^T} e_{i_s}$ has $\|u_r\|_2 = 1$ and $\|v_s\|_2 \le \|S_k\|_{\ell^2 \to \ell^2} \le \frac{2}{\gamma_k}$) and applying `[W1]` Lemma S.3 gives (23).

**(3)** For fixed $x \in \Lambda_k$, choosing minimal-$\ell^1$ integer-lattice lifts $r^*(y) \in \mathbb{Z}^4$ of $y - x \pmod{N_k}$ injects $\Lambda_k \hookrightarrow \mathbb{Z}^4$ with $|r^*(y)|_1 = \operatorname{dist}_{1,\Lambda_k}(x,y)$, so (21) and (13) yield
\[
\sum_{y \in \Lambda_k} e^{\sigma \operatorname{dist}_{1,\Lambda_k}(x,y)} \|S_k(\widetilde{V}; m)(x,y)\|
\le \frac{4}{\gamma_k} \sum_{r \in \mathbb{Z}^4} e^{-(\mu_k - \sigma)|r|_1}
= \frac{4}{\gamma_k}\,S_4(\mu_k - \sigma)
\le \frac{4}{\gamma_k}\Bigl(1 + \frac{2}{\mu_k - \sigma}\Bigr)^4,
\]
and identically for column sums, proving (24). $\square$

*Remark 2.2 (Why spectral norm or unweighted endpoint decay fails -- `NC1`).* By Cauchy-Schwarz, the spectral bound $\|S_k\|_{\ell^2 \to \ell^2} \le 2/\gamma_k$ alone gives only $\sum_{y \in \Lambda_k} e^{\sigma \operatorname{dist}_1(x,y)} \|S_k(x,y)\| \le |\Lambda_k|^{1/2} e^{\sigma \operatorname{diam}_1(\Lambda_k)} (2/\gamma_k)$, which diverges both polynomially and exponentially with torus volume. Similarly, any power-law endpoint bound $(1 + \operatorname{dist}_1(x,y))^{-p}$ fails to control $\|S_k\|_{\mathrm{op},\sigma}$ for every $\sigma > 0$. `NC1` in `verify_effective_inverse_jets.py` exhibits explicit finite witnesses of this failure.

---

## 3. Theorem 2: Connected link-support decompositions, contact preservation, and near/far split

We establish **two** exact localization tools for $S_k(\widetilde{V}; m) = (C_k M_k(\widetilde{V}; m))^{-1}$:
1. **Proposition 3.1 (Symmetric-ellipsoid window resolvent truncation):** the direct Majorana upgrade of November `CURVED_GAUSSIAN_JETS/LocalJets.lean:117-130` (`error_eq` / `error_pay`), giving a closed finite-window approximant at any window radius $d$ with exponential error $O(e^{-\tilde{\mu}_k d})$ and exact termwise skew-symmetry; and
2. **Theorem 2 (Grouped-walk + long-atom Neumann polymer decomposition):** an exact infinite/finite-terminating polymer expansion whose fine and coarse connected-cover numbers $\operatorname{cov}_{B_k}^{\Lambda_k}(X_\Gamma)$, $\operatorname{cov}_{B_{k+1}}^{\Lambda_{k+1}}(X_\Gamma^{\mathrm{coarse}})$ grow **linearly** (never as $d^4$) in word length, preserving the exact Schur contact $c_{L_k}(V)^{-1}$, the mixed source leg $Y_k$, the undivided pure-fast contact $F_k$, and all antiperiodic temporal seam signs across changing $(L_k, B_k, B_{k+1})$.

### 3.1 Spanning-tree cover bound and fine-to-coarse changing-$L_k, B_k$ cover transfer

Recall October's connected cover number (`YM/Lattice/Support.lean:43-71`, `[03_norms]` Section 1): for $B \ge 1$ and $X \subseteq \Lambda_n$, $\operatorname{cov}_B^{\Lambda_n}(X)$ is the minimum cardinality $|D|$ ($D \subseteq \Lambda_n$) such that $X \subseteq \mathrm{halo}_B(D) := \{z \in \Lambda_n : \exists d \in D,\; \operatorname{sep}_{\Lambda_n}(z, d) \le B\}$ and $\mathrm{halo}_B(D)$ is $\operatorname{sep}_{\Lambda_n} \le 1$-connected (for $X = \emptyset$, $\operatorname{cov}_B(\emptyset) = 0$; for nonempty $X$, $\operatorname{cov}_B(X) \ge 1$).

**Lemma 3.1 (Connected-walk linear cover bound and changing-$(L_k, B_k, B_{k+1})$ transfer).**
1. *(Spanning-tree cover of connected edge supports):* Let $E \subset \mathrm{Links}(\Lambda_k)$ be a finite nonempty connected set of $|E| = \ell \ge 1$ lattice links with vertex set $V(E) \subset \Lambda_k$. Then for every $B_k \ge 1$,
   \[
   \operatorname{cov}_{B_k}^{\Lambda_k}\bigl(V(E)\bigr) \le \Bigl\lfloor \frac{2\ell}{B_k} \Bigr\rfloor + 1 \le \frac{2\ell}{B_k} + 1.
   \tag{28}
   \]
2. *(Exact diameter bound from connected cover):* For every nonempty $X \subseteq \Lambda_k$ and $B_k \ge 1$,
   \[
   1 + \operatorname{diam}_{\infty,\Lambda_k}(X) \le (2 B_k + 1)\,\operatorname{cov}_{B_k}^{\Lambda_k}(X),
   \qquad
   \operatorname{diam}_{1,\Lambda_k}(X) \le 4\bigl[(2 B_k + 1)\,\operatorname{cov}_{B_k}^{\Lambda_k}(X) - 1\bigr].
   \tag{29}
   \]
3. *(Fine-to-coarse cover transfer across changing $L_k, B_k \to B_{k+1}$):* For every $x, y \in \Lambda_k$, $\operatorname{sep}_{\Lambda_{k+1}}(\pi_k(x), \pi_k(y)) \le \bigl\lceil \operatorname{sep}_{\Lambda_k}(x,y) / L_k \bigr\rceil$. Consequently, if $\mathrm{halo}_{B_k}(D)$ is $\operatorname{sep}_{\Lambda_k}\le 1$-connected on $\Lambda_k$, its coarse image $\pi_k(\mathrm{halo}_{B_k}(D))$ is $\operatorname{sep}_{\Lambda_{k+1}}\le 1$-connected on $\Lambda_{k+1}$, and for **every** nonempty $X \subseteq \Lambda_k$ and its cell-completed support $\widetilde{X} := \bigcup_{Z \in \pi_k(X)} \mathcal{C}_{L_k}(Z)$:
   \[
   \operatorname{cov}_{B_{k+1}}^{\Lambda_{k+1}}\bigl(\pi_k(X)\bigr)
   \le \Lambda_{\mathrm{cov}}(L_k, B_k, B_{k+1})\,\operatorname{cov}_{B_k}^{\Lambda_k}(X),
   \qquad
   \Lambda_{\mathrm{cov}}(L_k, B_k, B_{k+1}) :=
   \begin{cases}
   1, & \text{if } B_k \le L_k B_{k+1}, \\
   \Bigl(2\Bigl\lceil \dfrac{\lceil B_k / L_k \rceil}{2 B_{k+1}} \Bigr\rceil + 1\Bigr)^4, & \text{if } B_k > L_k B_{k+1},
   \end{cases}
   \tag{30}
   \]
   while enlarging $X$ to $\widetilde{X}$ on $\Lambda_k$ satisfies $\operatorname{cov}_{B_k}^{\Lambda_k}(\widetilde{X}) \le \bigl(2\lceil (L_k - 1)/(2 B_k)\rceil + 1\bigr)^4 \operatorname{cov}_{B_k}^{\Lambda_k}(X)$ (equal to $\operatorname{cov}_{B_k}^{\Lambda_k}(X)$ whenever $B_k$ covers $B_k + \frac{L_k-1}{2}$ via box collars below).

*Proof.*
**(1)** Pick a spanning tree $T$ of $(V(E), E)$ ($|V(E)| - 1 \le \ell$). A depth-first walk $v_0, v_1, \dots, v_{2(|V(E)|-1)}$ around $T$ visits every vertex of $V(E)$ with $\operatorname{sep}_{\Lambda_k}(v_t, v_{t+1}) = 1$ and $M := 2(|V(E)| - 1) \le 2\ell$. Set $D := \{v_{q B_k} : 0 \le q \le \lfloor M / B_k \rfloor\}$. Then $|D| = \lfloor M / B_k \rfloor + 1 \le \lfloor 2\ell / B_k \rfloor + 1$. Every $v_t$ ($0 \le t \le M$) satisfies $0 \le t - B_k \lfloor t / B_k \rfloor < B_k$, so $\operatorname{sep}_{\Lambda_k}(v_t, v_{B_k \lfloor t/B_k\rfloor}) \le B_k$ and $V(E) \subseteq \mathrm{halo}_{B_k}(D)$. For $0 \le q < \lfloor M / B_k \rfloor$, $\operatorname{sep}_{\Lambda_k}(v_{q B_k}, v_{(q+1)B_k}) \le B_k$, so $v_{(q+1)B_k} \in \mathrm{halo}_{B_k}(v_{q B_k})$, making $\mathrm{halo}_{B_k}(D)$ connected.
**(2)** Let $|D| = N_{\mathrm{cov}}$ with $X \subseteq \mathrm{halo}_{B_k}(D)$ connected. In the adjacency graph on $D$ where $d \sim d'$ iff $\exists u \in \mathrm{halo}_{B_k}(d), v \in \mathrm{halo}_{B_k}(d')$ with $\operatorname{sep}_{\Lambda_k}(u,v) \le 1$, adjacent centers satisfy $\operatorname{sep}_{\Lambda_k}(d, d') \le 2 B_k + 1$, and connectedness of $\mathrm{halo}_{B_k}(D)$ implies connectedness of $(D, \sim)$. Any $x \in \mathrm{halo}_{B_k}(d_0)$ and $y \in \mathrm{halo}_{B_k}(d_r)$ are connected by a simple path of $r \le N_{\mathrm{cov}} - 1$ steps in $D$, giving $\operatorname{sep}_{\Lambda_k}(x,y) \le B_k + (2 B_k + 1)(N_{\mathrm{cov}} - 1) + B_k = (2 B_k + 1)N_{\mathrm{cov}} - 1$.
**(3)** For $x \in \mathcal{C}_{L_k}(X)$ and $y \in \mathcal{C}_{L_k}(Y)$, each coordinate lift satisfies $L_k |X_\nu - Y_\nu| \le |x_\nu - y_\nu| + (L_k - 1)$; dividing by $L_k$ and taking integer parts yields $|X_\nu - Y_\nu| \le \lfloor (|x_\nu - y_\nu| + L_k - 1)/L_k \rfloor = \lceil |x_\nu - y_\nu| / L_k \rceil$. At $\operatorname{sep}_{\Lambda_k}(x,y) \le 1$, $\lceil 1/L_k \rceil = 1$, preserving $\operatorname{sep}\le 1$-connectedness. Each fine ball $\mathrm{halo}_{B_k}(d)$ projects into $\mathrm{halo}_{\lceil B_k / L_k \rceil}(\pi_k(d))$, which lies in $\mathrm{halo}_{B_{k+1}}(\pi_k(d))$ when $B_k \le L_k B_{k+1}$ and is covered by at most $\bigl(2\lceil \lceil B_k/L_k\rceil / (2 B_{k+1}) \rceil + 1\bigr)^4$ connected $B_{k+1}$-balls around $\pi_k(d)$ when $B_k > L_k B_{k+1}$. $\square$

### 3.2 Symmetric-ellipsoid window resolvent identity (November `LocalJets.lean` upgrade)

For any cutoff range $R \ge 4 L_k$, define the global atom-truncated fluctuation operator
\[
M_k^{[R]}(\widetilde{V}; m) := m I_{\mathcal{H}_k} + \sum_{\omega \in \Omega_k : \ell(\omega) \le R} D_{k,\omega}(\widetilde{V}) + P_k(\widetilde{V}),
\qquad
\Delta M_k^{> R}(\widetilde{V}) := M_k(\widetilde{V}; m) - M_k^{[R]}(\widetilde{V}; m) = \sum_{\omega \in \Omega_k : \ell(\omega) > R} D_{k,\omega}(\widetilde{V}).
\tag{31}
\]
Note $\ell(\omega^*) = \ell(\omega)$ implies $(C_k M_k^{[R]}(\widetilde{V}; m))^T = -C_k M_k^{[R]}(\widetilde{V}; m)$ whenever $\widetilde{V}_{e^{-1}} = \widetilde{V}_e^T$. Choose the level-only base truncation range
\[
R_{0,k} := \max\Bigl\{4 L_k,\; \Bigl\lceil \frac{4}{\alpha_k}\log\frac{8 M_{D,k} + 1}{\gamma_k} \Bigr\rceil \Bigr\}
\quad\text{(or $R_{0,k} := \max\bigl\{4 L_k,\, \max_{\omega \in \Omega_k}\ell(\omega)\bigr\}$ when $\Omega_k$ has finite range, making $\Delta M_k^{> R_{0,k}} \equiv 0$)}.
\tag{32}
\]
On the complex tube (18), for every $R \ge R_{0,k}$ and $\omega$ with $\ell(\omega) > R$, $e^{\alpha_{1,k}\ell(\omega)} \|D_{k,\omega}(\widetilde{V})\| \le w_\omega e^{\frac{3}{4}\alpha_k \ell(\omega)} \le e^{-\frac{1}{4}\alpha_k R} w_\omega e^{\alpha_k \ell(\omega)}$, so
\[
\|\Delta M_k^{> R}(\widetilde{V})\|_{\mathrm{op},\alpha_{1,k}} \le M_{D,k}\,e^{-\frac{1}{4}\alpha_k R} \le \frac{\gamma_k}{8},
\qquad
\operatorname{Re} M_k^{[R]}(\widetilde{V}; m) \ge \frac{3\gamma_k}{8} I_{\mathcal{H}_k}.
\tag{33}
\]

**Proposition 3.1 (Symmetric-ellipsoid window resolvent approximation).** For each pair $(x, y) \in \Lambda_k \times \Lambda_k$ and window parameter $d \ge 0$, set $R(d) := R_{0,k} + 2 d$, let $\mathcal{U}_{x,y}(d) := \{z \in \Lambda_k : \operatorname{dist}_{1,\Lambda_k}(x,z) + \operatorname{dist}_{1,\Lambda_k}(z,y) \le d\}$, with fiber projection $\Pi_{\mathcal{U}_{x,y}(d)}$, and define
\[
S_k^{\mathrm{win}, d}(\widetilde{V}; m)(x,y) :=
\begin{cases}
\mathbf{1}_{\{x\}}\bigl(C_{\mathcal{U}_{x,y}(d)}\,\Pi_{\mathcal{U}_{x,y}(d)} M_k^{[R(d)]}(\widetilde{V}; m) \Pi_{\mathcal{U}_{x,y}(d)}\bigr)^{-1}\mathbf{1}_{\{y\}}, & \operatorname{dist}_{1,\Lambda_k}(x,y) \le d, \\
0, & \operatorname{dist}_{1,\Lambda_k}(x,y) > d.
\end{cases}
\tag{34}
\]
Then on the entire complex tube $\mathcal{T}_k(V_0; \varepsilon_k) \times \mathcal{D}_k(m_{0,k}; \delta_{m,k})$:
1. $S_k^{\mathrm{win}, d}(\widetilde{V}; m)$ is holomorphic, strictly local on links within $\ell^1$-distance $d + R(d)$ of $x$, satisfies exact skew-symmetry $(S_k^{\mathrm{win}, d}(\widetilde{V}; m))^T = -S_k^{\mathrm{win}, d}(\widetilde{V}; m)$ whenever $\widetilde{V}_{e^{-1}} = \widetilde{V}_e^T$, and equals $S_k(\widetilde{V}; m)$ identically once $d \ge 2\operatorname{diam}_{1,\Lambda_k}(\Lambda_k)$ and $R(d) \ge \sup_{\omega \in \Omega_k}\ell(\omega)$.
2. With $\tilde{\mu}_k := \frac{(3\gamma_k/4)\alpha_{1,k}}{(3\gamma_k/4) + 4 M_{\mathrm{off},k}} \ge \frac{3}{4}\mu_k$, every block $(x,y) \in \Lambda_k \times \Lambda_k$ obeys the volume-independent truncation bound
   \[
   \bigl\|S_k(\widetilde{V}; m)(x,y) - S_k^{\mathrm{win}, d}(\widetilde{V}; m)(x,y)\bigr\|
   \le \Bigl(\frac{7}{\gamma_k} + \frac{24 M_{\mathrm{off},k}}{\gamma_k^2}\Bigr)\,e^{-\tilde{\mu}_k d}.
   \tag{35}
   \]

*Proof.* Symmetry $\mathcal{U}_{x,y}(d) = \mathcal{U}_{y,x}(d)$ gives $(S_k^{\mathrm{win},d})^T = -S_k^{\mathrm{win},d}$. For $\operatorname{dist}_1(x,y) > d$, $S_k^{\mathrm{win},d}(x,y) = 0$ and Theorem 1(2) gives $\|S_k(x,y)\| \le \frac{4}{\gamma_k} e^{-\mu_k \operatorname{dist}_1(x,y)} \le \frac{4}{\gamma_k} e^{-\tilde{\mu}_k d}$. For $\operatorname{dist}_1(x,y) \le d$, write $\mathcal{U} := \mathcal{U}_{x,y}(d)$ and $F_{\mathcal{U}} := \Pi_{\mathcal{U}} M_k^{[R(d)]} \Pi_{\mathcal{U}}$. Compression preserves accretivity: $\operatorname{Re} F_{\mathcal{U}} = \Pi_{\mathcal{U}}(\operatorname{Re} M_k^{[R(d)]})\Pi_{\mathcal{U}} \ge \frac{3\gamma_k}{8} I_{\mathcal{H}(\mathcal{U})}$, so Theorem 1(2) with gap $\frac{3\gamma_k}{4}$ instead of $\gamma_k$ gives $\|W_{\tilde{\mu}_k, f} F_{\mathcal{U}}^{-1} W_{\tilde{\mu}_k, f}^{-1}\|_{\ell^2 \to \ell^2} \le \frac{16}{3\gamma_k} < \frac{6}{\gamma_k}$ for every $1$-Lipschitz $f$. Expanding $F_{\mathcal{U}}(\Pi_{\mathcal{U}} M_k^{-1} \mathbf{1}_{\{y\}}) = \mathbf{1}_{\{y\}} - \Pi_{\mathcal{U}}\Delta M_k^{> R(d)} M_k^{-1}\mathbf{1}_{\{y\}} - \Pi_{\mathcal{U}} M_k^{[R(d)]}(I - \Pi_{\mathcal{U}}) M_k^{-1}\mathbf{1}_{\{y\}}$ gives the exact resolvent error identity
\[
F_{\mathcal{U}}^{-1}(x,y) - M_k^{-1}(x,y)
= \mathbf{1}_{\{x\}} F_{\mathcal{U}}^{-1}\Pi_{\mathcal{U}} \Delta M_k^{> R(d)} M_k^{-1}\mathbf{1}_{\{y\}}
+ \mathbf{1}_{\{x\}} F_{\mathcal{U}}^{-1}\Pi_{\mathcal{U}} M_k^{[R(d)]}(I - \Pi_{\mathcal{U}}) M_k^{-1}\mathbf{1}_{\{y\}}.
\tag{36}
\]
With $(W_y\psi)(u) := e^{\tilde{\mu}_k \operatorname{dist}_1(u,y)}\psi(u)$, the first term on the right of (36) has norm at most $\frac{6}{\gamma_k} \|\Delta M_k^{> R(d)}\|_{\mathrm{op},\alpha_{1,k}} \frac{4}{\gamma_k} \le \frac{24}{\gamma_k^2} M_{D,k} e^{-\frac{1}{4}\alpha_k(R_{0,k} + 2d)} \le \frac{3}{\gamma_k} e^{-\frac{1}{2}\alpha_k d} \le \frac{3}{\gamma_k} e^{-\tilde{\mu}_k d}$ (using $\tilde{\mu}_k < \alpha_{1,k} \le \frac{\alpha_k}{2}$). For the second term of (36), set $(W_x\psi)(u) := e^{-\tilde{\mu}_k \operatorname{dist}_1(x,u)}\psi(u)$. Every pair $(w, z) \in \mathcal{U} \times \mathcal{U}^c$ has $w \ne z$ (so $m I$ vanishes on $\Pi_{\mathcal{U}}(\cdot)(I - \Pi_{\mathcal{U}})$) and $\operatorname{dist}_1(x,z) + \operatorname{dist}_1(z,y) > d$, whence $\operatorname{dist}_1(x,w) + \operatorname{dist}_1(z,y) \ge \operatorname{dist}_1(x,z) - \operatorname{dist}_1(w,z) + \operatorname{dist}_1(z,y) > d - \operatorname{dist}_1(w,z)$. Thus $\|W_x \Pi_{\mathcal{U}} M_k^{[R(d)]}(I - \Pi_{\mathcal{U}}) W_y^{-1}\|_{\ell^2 \to \ell^2} \le e^{-\tilde{\mu}_k d}\|M_k^{[R(d)]} - m I\|_{\mathrm{op},\alpha_{1,k}} \le M_{\mathrm{off},k} e^{-\tilde{\mu}_k d}$, bounding the second term of (36) by $\frac{24 M_{\mathrm{off},k}}{\gamma_k^2} e^{-\tilde{\mu}_k d}$. Adding $\frac{3}{\gamma_k} + \frac{24 M_{\mathrm{off},k}}{\gamma_k^2} < \frac{7}{\gamma_k} + \frac{24 M_{\mathrm{off},k}}{\gamma_k^2}$ and right-multiplying by $C_k^{-1}$ proves (35). $\square$

### 3.3 Theorem 2: Linear-cover polymer decomposition for $D'_{k+1}$, $Y_k$, and $F_k$

**Majorana domain restriction.** In Theorem 2 and the complete Majorana source identities used in Theorem 3, restrict the tube (16) to link assignments satisfying $\widetilde V_{e^{-1}}=\widetilde V_e^T$. Ordered complex Lie increments (14) stay on this complex-orthogonal locus. The generic invertible-matrix tube in (16) remains a valid domain for the accretive operator estimates of Theorem 1 and the window resolvent estimates, but skew-symmetrization cannot reproduce a non-skew inverse there. No physical field component is removed by this domain restriction.

While Proposition 3.1 bounds any single finite-window truncation, an infinite connected-cover polymer sum $\sum_\Gamma e^{\kappa \operatorname{cov}_B(X_\Gamma)} \|A_\Gamma\|$ requires $\operatorname{cov}_B(X_\Gamma)$ to grow **linearly** in word order rather than as $d^4$. We achieve this by combining grouped open box words for $(M_k^{[R_{0,k}]})^{-1}$ with the long-atom Neumann series in $\Delta M_k^{> R_{0,k}}$.

Set on the complex tube $\mathcal{T}_k(V_0; \varepsilon_k) \times \mathcal{D}_k(m_{0,k}; \delta_{m,k})$:
\[
M_{\mathrm{tot},k} := |m_{0,k}| + \delta_{m,k} + M_{\mathrm{off},k},
\qquad
\tau_k := \frac{3\gamma_k}{8 M_{\mathrm{tot},k}^2} > 0,
\qquad
T_k^{(0)}(\widetilde{V}; m) := I_{\mathcal{H}_k} - \tau_k M_k^{[R_{0,k}]}(\widetilde{V}; m).
\tag{37}
\]
By (33) ($\operatorname{Re} M_k^{[R_{0,k}]} \ge \frac{3\gamma_k}{8} I$) and $\|M_k^{[R_{0,k}]}\|_{\ell^2 \to \ell^2} \le M_{\mathrm{tot},k}$, for every $\psi \in \mathcal{H}_k$:
\[
\|T_k^{(0)}(\widetilde{V}; m)\psi\|_2^2
\le \Bigl(1 - 2\tau_k\frac{3\gamma_k}{8} + \tau_k^2 M_{\mathrm{tot},k}^2\Bigr)\|\psi\|_2^2
= \Bigl(1 - \frac{9\gamma_k^2}{64 M_{\mathrm{tot},k}^2}\Bigr)\|\psi\|_2^2
\quad\Longrightarrow\quad
\|T_k^{(0)}(\widetilde{V}; m)\|_{\ell^2 \to \ell^2} \le \rho_{0,k} := 1 - \frac{9\gamma_k^2}{128 M_{\mathrm{tot},k}^2} < 1,
\tag{38}
\]
so $(M_k^{[R_{0,k}]}(\widetilde{V}; m))^{-1} = \tau_k \sum_{r=0}^\infty T_k^{(0)}(\widetilde{V}; m)^r$. Meanwhile, (33) and $\|(M_k^{[R_{0,k}]})^{-1}\|_{\ell^2 \to \ell^2} \le \frac{8}{3\gamma_k}$ give $\|(M_k^{[R_{0,k}]})^{-1}\Delta M_k^{> R_{0,k}}\|_{\ell^2 \to \ell^2} \le \frac{8}{3\gamma_k}\cdot\frac{\gamma_k}{8} = \frac{1}{3} < 1$, yielding the exact norm-convergent Neumann series
\[
M_k(\widetilde{V}; m)^{-1}
= \bigl(M_k^{[R_{0,k}]}(\widetilde{V}; m)\bigr)^{-1}
\sum_{u=0}^{\infty} \Bigl(-\Delta M_k^{> R_{0,k}}(\widetilde{V})\,\bigl(M_k^{[R_{0,k}]}(\widetilde{V}; m)\bigr)^{-1}\Bigr)^u
\tag{39}
\]
(which reduces to the single $u = 0$ term whenever $D_k$ has finite range $\le R_{0,k}$).

Fix an effective grouping radius $B_{\mathrm{eff},k} \ge 4 R_{0,k}$ (either $B_{\mathrm{eff},k} = B_k$ for fine-scale covers on $\Lambda_k$, or $B_{\mathrm{eff},k} = L_k B_{k+1}$ for coarse-scale covers lifted from $\Lambda_{k+1}$). The grouping length below is not reset when one coordinate period is short. Set
\[
s_k := \Bigl\lfloor \frac{B_{\mathrm{eff},k}}{4 R_{0,k}} \Bigr\rfloor \ge 1,
\qquad
w_k := s_k R_{0,k} \le \frac{1}{4} B_{\mathrm{eff},k},
\qquad
d_{\mathrm{box},k} := 12\,(2 w_k)^4.
\tag{40}
\]
Partition each coordinate circle independently. If $N_{k,\nu}\le 2w_k$, use its whole circle as one interval. Otherwise use $\lceil N_{k,\nu}/(2w_k)\rceil$ intervals of the two adjacent integer lengths whose sum is $N_{k,\nu}$; these lengths lie in $[w_k,2w_k]$. Their 4D products form disjoint boxes $\mathrm{Box}_a \subset \Lambda_k$ ($a \in \mathcal{B}_k$) with center $o_a \in \mathrm{Box}_a$, fiber projection $P_a$ ($\operatorname{rank} P_a \le d_{\mathrm{box},k}$), and cell-completed $w_k$-collar
\[
Z_a := \bigcup\Bigl\{ \mathcal{C}_{L_k}(X) : \operatorname{sep}_{\Lambda_k}\bigl(\mathcal{C}_{L_k}(X),\, \mathrm{Box}_a\bigr) \le w_k \Bigr\}
\subseteq \mathrm{halo}_{B_{\mathrm{eff},k}}(o_a).
\tag{41}
\]
(Indeed, any $x \in Z_a$ lies in $\mathcal{C}_{L_k}(X)$ at $\operatorname{sep}$-distance $\le w_k$ from $\mathrm{Box}_a$, so $\operatorname{sep}_{\Lambda_k}(x, o_a) \le w_k + w_k + (L_k - 1) \le \frac{1}{2} B_{\mathrm{eff},k} + \frac{1}{4} R_{0,k} < B_{\mathrm{eff},k}$ since $R_{0,k} \ge 4 L_k$ and $B_{\mathrm{eff},k} \ge 4 R_{0,k}$.) Because $T_k^{(0)}$ has $\ell^1$-range $\le R_{0,k}$, for every $0 \le \ell \le s_k$, $P_a (T_k^{(0)})^\ell P_b$ reads only links inside $Z_a$ and is nonzero for **at most $3^4 = 81$ choices of $b \in \mathcal{B}_k$**. For each open word $(n, \ell, \boldsymbol{a})$ ($n \ge 0$, $0 \le \ell < s_k$, $\boldsymbol{a} = (a_0,\dots,a_{n+1}) \in \mathcal{B}_k^{n+2}$), define
\[
W_{n,\ell,\boldsymbol{a}}(\widetilde{V}; m) := \tau_k\, P_{a_0}\bigl(T_k^{(0)}\bigr)^\ell P_{a_1}\bigl(T_k^{(0)}\bigr)^{s_k} P_{a_2}\cdots \bigl(T_k^{(0)}\bigr)^{s_k} P_{a_{n+1}},
\tag{42}
\]
and for each composite polymer index $\Gamma = \bigl(u;\, (n_0,\ell_0,\boldsymbol{a}^{(0)}), \omega_1, (n_1,\ell_1,\boldsymbol{a}^{(1)}), \dots, \omega_u, (n_u,\ell_u,\boldsymbol{a}^{(u)})\bigr)$ ($u \ge 0$, $\ell(\omega_r) > R_{0,k}$ with $x_{\omega_r}^- \in \mathrm{Box}_{a_{n_{r-1}+1}^{(r-1)}}$ and $x_{\omega_r}^+ \in \mathrm{Box}_{a_0^{(r)}}$), define the **skew-symmetrized inverse polymer**
\[
\begin{aligned}
W_\Gamma(\widetilde{V}; m) &:= (-1)^u\, W_{n_0,\ell_0,\boldsymbol{a}^{(0)}}\, D_{k,\omega_1}\, W_{n_1,\ell_1,\boldsymbol{a}^{(1)}} \cdots D_{k,\omega_u}\, W_{n_u,\ell_u,\boldsymbol{a}^{(u)}}, \\
S_\Gamma(\widetilde{V}; m) &:= \frac{1}{2}\Bigl(W_\Gamma(\widetilde{V}; m) C_k^{-1} - \bigl(W_\Gamma(\widetilde{V}; m) C_k^{-1}\bigr)^T\Bigr),
\end{aligned}
\tag{43}
\]
with connected fine site/link support and coarse projected support
\[
X_\Gamma := \Bigl(\bigcup_{r=0}^{u} \bigcup_{i=0}^{n_r+1} Z_{a_i^{(r)}}\Bigr) \cup \Bigl(\bigcup_{r=1}^{u} V(E_{\omega_r})\Bigr) \subseteq \Lambda_k,
\qquad
X_\Gamma^{\mathrm{coarse}} := \pi_k(X_\Gamma) \subseteq \Lambda_{k+1}.
\tag{44}
\]
Partition the index set $\mathcal{I}_k$ of nonzero polymers $\Gamma$ into the **near** family $\mathcal{I}_k^{\mathrm{near}} := \{\Gamma : u = 0 \text{ and } n_0 = 0\}$ and the **far** family $\mathcal{I}_k^{\mathrm{far}} := \{\Gamma : u \ge 1 \text{ or } n_0 \ge 1\}$. Write $R_k(\widetilde{V}) := C_k Q_{L_k}(\widetilde{V})^T c_{L_k}(\widetilde{V})^{-1} = Q_{L_k}(\widetilde{V})^T c_{L_k}(\widetilde{V})^{-1} C_{k+1}$.

**Theorem 2 (Genuine connected link-support decompositions preserving contact terms and near/far split).** Under the hypotheses of Theorem 1, on the complex-orthogonal portion of $\mathcal{T}_k(V_0; \varepsilon_k) \times \mathcal{D}_k(m_{0,k}; \delta_{m,k})$ specified above:

1. **Exact skew-polymer resolution of $(C_k M_k)^{-1}$ and connected cover bounds.** Every $S_\Gamma(\widetilde{V}; m)$ is holomorphic on the common complex tube, cylindrical (`LocalOn` / `UsesFinal`) on the connected fine support $X_\Gamma$, with cell-complete endpoint collars, preserves all antiperiodic temporal seam signs, satisfies exact skew-symmetry $S_\Gamma(\widetilde{V}; m)^T = -S_\Gamma(\widetilde{V}; m)$ whenever $\widetilde{V}_{e^{-1}} = \widetilde{V}_e^T$, and obeys
   \[
   \bigl(C_k M_k(\widetilde{V}; m)\bigr)^{-1}
   = \sum_{\Gamma \in \mathcal{I}_k^{\mathrm{near}}} S_\Gamma(\widetilde{V}; m)
   + \sum_{\Gamma \in \mathcal{I}_k^{\mathrm{far}}} S_\Gamma(\widetilde{V}; m)
   =: S_k^{\mathrm{near}}(\widetilde{V}; m) + S_k^{\mathrm{far}}(\widetilde{V}; m),
   \tag{45}
   \]
   as the grouped resolvent identity specified in the proof. Under (51) it is also an absolutely and normally convergent sum of the individual supported polymers. The atom interiors in (44) need not be cell-complete; the endpoint collars are, which is exactly what multiplication by $R_k$ requires. With operator norm
   \[
   \|S_\Gamma(\widetilde{V}; m)\|_{\ell^2 \to \ell^2}
   \le \tau_k^{u+1}\,\rho_{0,k}^{\sum_{r=0}^u (n_r s_k + \ell_r)} \prod_{r=1}^{u} \bigl(w_{\omega_r} e^{\frac{1}{4}\alpha_k \ell(\omega_r)}\bigr)
   \tag{46}
   \]
   and connected-cover numbers
   \[
   \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)
   \le \sum_{r=0}^{u}(n_r + 2) + \sum_{r=1}^{u}\Bigl(\frac{2\ell(\omega_r)}{B_{\mathrm{eff},k}} + 1\Bigr),
   \qquad
   \operatorname{cov}_{B_{k+1}}^{\Lambda_{k+1}}\bigl(X_\Gamma^{\mathrm{coarse}}\bigr)
   \le \Lambda_{\mathrm{cov}}(L_k, B_{\mathrm{eff},k}, B_{k+1})\,\operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)
   \tag{47}
   \]
   (so for $B_{\mathrm{eff},k} = L_k B_{k+1}$, $\Lambda_{\mathrm{cov}}(L_k, L_k B_{k+1}, B_{k+1}) = 1$ identically, while fine $B_k$-covers obey $\operatorname{cov}_{B_k}^{\Lambda_k}(X_\Gamma) \le \bigl(2\lceil B_{\mathrm{eff},k}/(2 B_k)\rceil + 1\bigr)^4 \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)$).

2. **Exact connected decompositions and near/far splits of all three effective outputs.**
   - **Coarse Schur operator $D'_{k+1}$ (retaining the exact composed contact $c_{L_k}^{-1}$):**
     \[
     \begin{aligned}
     D'_{k+1}(\widetilde{V}; m)
     &= c_{L_k}(\widetilde{V})^{-1} - L_k^{-1} c_{L_k}(\widetilde{V})^{-1} Q_{L_k}(\widetilde{V}) M_k(\widetilde{V}; m)^{-1} Q_{L_k}(\widetilde{V})^T c_{L_k}(\widetilde{V})^{-1} \\
     &= \underbrace{c_{L_k}(\widetilde{V})^{-1}}_{D'_{k+1,\mathrm{contact}}(\widetilde{V})}
      + \underbrace{\sum_{\Gamma \in \mathcal{I}_k^{\mathrm{near}}} L_k^{-1} C_{k+1}^{-1} R_k(\widetilde{V})^T S_\Gamma(\widetilde{V}; m) R_k(\widetilde{V})}_{D'_{k+1,\mathrm{near}}(\widetilde{V}; m)}
      + \underbrace{\sum_{\Gamma \in \mathcal{I}_k^{\mathrm{far}}} L_k^{-1} C_{k+1}^{-1} R_k(\widetilde{V})^T S_\Gamma(\widetilde{V}; m) R_k(\widetilde{V})}_{D'_{k+1,\mathrm{far}}(\widetilde{V}; m)}.
     \end{aligned}
     \tag{48}
     \]
     Here $D'_{k+1,\mathrm{contact}}(\widetilde{V}) = c_{L_k}(\widetilde{V})^{-1}$ is site-diagonal on $\Lambda_{k+1}$, reads only fine links in $\mathcal{C}_{L_k}(X)$ ($\operatorname{cov}_{B_{k+1}}^{\Lambda_{k+1}}(\{X\}) = 1$), satisfies $2 I \le c_{L_k}(V_0)^{-1} \le 3 I$ (`c_{L_k}(\mathbf{1})^{-1} = \frac{2}{1 - L_k^{-1}} I`), and every individual piece $D'_\bullet \in \{D'_{k+1,\mathrm{contact}}, D'_{k+1,\Gamma}\}$ satisfies exact Majorana skew-symmetry $(C_{k+1} D'_\bullet)^T = -C_{k+1} D'_\bullet$ and cylindrical locality on $X_\Gamma$ (since $Z_a$ already contains every intersected cell $\mathcal{C}_{L_k}(X)$, multiplying by $R_k(\widetilde{V})$ adds **zero** extra fine or coarse link support!).
   - **Mixed source-leg transport kernel $Y_k$:**
     \[
     Y_k(\widetilde{V}; m)
     := \bigl(C_k M_k(\widetilde{V}; m)\bigr)^{-1}\bigl(C_k Q_{L_k}(\widetilde{V})^T c_{L_k}(\widetilde{V})^{-1}\bigr)
     = M_k(\widetilde{V}; m)^{-1} Q_{L_k}(\widetilde{V})^T c_{L_k}(\widetilde{V})^{-1}
     = \sum_{\Gamma \in \mathcal{I}_k^{\mathrm{near}}} S_\Gamma(\widetilde{V}; m) R_k(\widetilde{V})
     + \sum_{\Gamma \in \mathcal{I}_k^{\mathrm{far}}} S_\Gamma(\widetilde{V}; m) R_k(\widetilde{V}),
     \tag{49}
     \]
     where each term $Y_{k,\Gamma} := S_\Gamma R_k$ is cylindrical on the exact same connected support $X_\Gamma$ and satisfies $\|Y_{k,\Gamma}(\widetilde{V}; m)\|_{\ell^2 \to \ell^2} \le 12\,\|S_\Gamma(\widetilde{V}; m)\|_{\ell^2 \to \ell^2}$ on the complex tube (`\|Q_{L_k}^T c_{L_k}^{-1}\| \le 2 \cdot 6 = 12`).
   - **Undivided pure-fast source contact $F_k$:**
     \[
     F_k(\widetilde{V}; m; \eta)
     := \frac{1}{2}\,\eta^T \bigl(C_k M_k(\widetilde{V}; m)\bigr)^{-1} \eta
     = \sum_{\Gamma \in \mathcal{I}_k^{\mathrm{near}}} \frac{1}{2}\,\eta^T S_\Gamma(\widetilde{V}; m) \eta
     + \sum_{\Gamma \in \mathcal{I}_k^{\mathrm{far}}} \frac{1}{2}\,\eta^T S_\Gamma(\widetilde{V}; m) \eta,
     \tag{50}
     \]
     retaining every coincident and saturated odd Grassmann source monomial without dividing by $\operatorname{Pf}(C_k D_k(\widetilde{V}; m))$.

3. **Volume-independent far-polymer rooted sum.** For any cover exponent $\kappa > 0$ satisfying the explicit admission conditions
   \[
   a_{\mathrm{word},k}(\kappa) := 81\,e^\kappa\,\rho_{0,k}^{s_k} < 1,
   \qquad
   \frac{2\kappa}{B_{\mathrm{eff},k}} \le \frac{\alpha_k}{2},
   \qquad
   q_{\mathrm{bridge},k}(\kappa) := \begin{cases} 0,& \ell(\omega)\le R_{0,k}\text{ for every atom},\\ \dfrac{81\,(2 w_k)^4\,\tau_k M_{D,k}\,s_k\,e^{3\kappa - \frac{1}{4}\alpha_k R_{0,k}}}{1 - a_{\mathrm{word},k}(\kappa)},&\text{otherwise} \end{cases} < 1,
   \tag{51}
   \]
   the rooted near and far operator sums obey (uniformly in $|\Lambda_k|$):
   \[
   \begin{aligned}
   \sup_{a_* \in \mathcal{B}_k} \sum_{\substack{\Gamma \in \mathcal{I}_k^{\mathrm{near}} \\ a_* \in \{a_{\mathrm{left}}(\Gamma), a_{\mathrm{right}}(\Gamma)\}}} e^{\kappa \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)} \|S_\Gamma(\widetilde{V}; m)\|_{\ell^2 \to \ell^2}
   &\le 81\,\tau_k s_k\,e^{2\kappa}, \\
   \sup_{a_* \in \mathcal{B}_k} \sum_{\substack{\Gamma \in \mathcal{I}_k^{\mathrm{far}} \\ a_* \in \{a_{\mathrm{left}}(\Gamma), a_{\mathrm{right}}(\Gamma)\}}} e^{\kappa \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)} \|S_\Gamma(\widetilde{V}; m)\|_{\ell^2 \to \ell^2}
   &\le \frac{81\,\tau_k s_k\,e^{2\kappa}}{1 - a_{\mathrm{word},k}(\kappa)}
   \Bigl( a_{\mathrm{word},k}(\kappa) + \frac{q_{\mathrm{bridge},k}(\kappa)}{1 - q_{\mathrm{bridge},k}(\kappa)} \Bigr).
   \end{aligned}
   \tag{52}
   \]

*Proof.*
**(1)--(2)** Before the absolute-summability admission (51), use the following order of summation: sum the finitely many box labels at each fixed power, perform the power series within each inverse segment, and then sum the tail insertion order in (39). Each inverse segment and the outer resolvent series converge in operator norm by (38)--(39). An unordered absolutely convergent sum of individual box words is asserted only under (51); convergence of the unsplit operator series alone does not supply it. Substituting $\sum_{a \in \mathcal{B}_k} P_a = I_{\mathcal{H}_k}$ into $(M_k^{[R_{0,k}]})^{-1} = \tau_k \sum_{r=0}^\infty (T_k^{(0)})^r$ with $r = n s_k + \ell$ ($0 \le \ell < s_k$) gives $(M_k^{[R_{0,k}]})^{-1} = \sum_{n,\ell,\boldsymbol{a}} W_{n,\ell,\boldsymbol{a}}$; inserting this and $\Delta M_k^{> R_{0,k}} = \sum_{\ell(\omega) > R_{0,k}} D_{k,\omega}$ into (39), multiplying on the right by $C_k^{-1}$, and applying $A \mapsto \frac{1}{2}(A - A^T)$ (which fixes $S_k = (C_k M_k)^{-1}$ because $S_k^T = -S_k$) yields (45). Connectedness of $X_\Gamma$ and (47) follow from Lemma 3.1: adjacent boxes $a_i^{(r)}, a_{i+1}^{(r)}$ in a nonzero factor have $\operatorname{sep}_{\Lambda_k}(\mathrm{Box}_{a_i^{(r)}}, \mathrm{Box}_{a_{i+1}^{(r)}}) \le w_k$, so their $B_{\mathrm{eff},k}$-balls intersect, while at each bridge $x_{\omega_r}^- \in \mathrm{Box}_{a_{n_{r-1}+1}^{(r-1)}} \subseteq Z_{a_{n_{r-1}+1}^{(r-1)}}$ and $x_{\omega_r}^+ \in \mathrm{Box}_{a_0^{(r)}} \subseteq Z_{a_0^{(r)}}$ connect $V(E_{\omega_r})$ to both adjacent chains. For (48), $M_k^{-1} = S_k C_k$ and $R_k^T = (Q_{L_k}^T c_{L_k}^{-1} C_{k+1})^T = -C_{k+1} c_{L_k}^{-1} Q_{L_k}$ give
\[
-L_k^{-1} c_{L_k}^{-1} Q_{L_k} M_k^{-1} Q_{L_k}^T c_{L_k}^{-1}
= -L_k^{-1} C_{k+1}^{-1}\bigl(C_{k+1} c_{L_k}^{-1} Q_{L_k}\bigr) S_k \bigl(C_k Q_{L_k}^T c_{L_k}^{-1}\bigr)
= + L_k^{-1} C_{k+1}^{-1} R_k^T S_k R_k,
\]
and $\bigl(C_{k+1} \cdot L_k^{-1} C_{k+1}^{-1} R_k^T S_\Gamma R_k\bigr)^T = L_k^{-1}(R_k^T S_\Gamma^T R_k) = -L_k^{-1} R_k^T S_\Gamma R_k$. Because every $Z_a$ in (41) is already a union of complete $L_k$-cells $\mathcal{C}_{L_k}(X)$, multiplying $S_\Gamma$ on the right or left by $R_k$ (which acts blockwise inside $\mathcal{C}_{L_k}(X)$) introduces no link outside $X_\Gamma$.
**(3)** Fix $a_0^{(0)} = a_*$, and separately the right endpoint. If the two endpoint boxes differ, $W_\Gamma C_k^{-1}$ and its transpose occupy opposite off-diagonal blocks, so $\|S_\Gamma\|=\frac12\|W_\Gamma C_k^{-1}\|$. These factors pay the union of the two rooted orientations. If the endpoint boxes coincide, that polymer is counted only once in the union and $\|S_\Gamma\|\le\|W_\Gamma C_k^{-1}\|$ suffices. Thus the common one-orientation majorant below bounds the endpoint-union sum in (52), without an assumed cancellation of norms. A single open word segment $r$ has at most $81^{n_r + 1}$ continuations, $s_k$ residues $\ell_r \in \{0,\dots,s_k-1\}$, and cover factor $e^{\kappa(n_r+2)}$, summing over $n_r \ge 0$ to $\tau_k s_k \cdot 81 e^{2\kappa} \sum_{n_r \ge 0} (81 e^\kappa \rho_{0,k}^{s_k})^{n_r} = \frac{81 \tau_k s_k e^{2\kappa}}{1 - a_{\mathrm{word},k}(\kappa)}$. At each bridge from a fixed right-endpoint box $b$, there are $|\mathrm{Box}_b| \le (2 w_k)^4$ sites $x \in \mathrm{Box}_b$, and for each $x \in \mathrm{Box}_b$ (using $\frac{2\kappa}{B_{\mathrm{eff},k}} \le \frac{\alpha_k}{2}$ so $\frac{2\kappa}{B_{\mathrm{eff},k}} + \frac{1}{4}\alpha_k \le \frac{3}{4}\alpha_k$):
\[
\sum_{\omega : x_\omega^- = x,\, \ell(\omega) > R_{0,k}} e^{\kappa\bigl(\frac{2\ell(\omega)}{B_{\mathrm{eff},k}} + 1\bigr)} w_\omega e^{\frac{1}{4}\alpha_k \ell(\omega)}
\le e^\kappa \sum_{\omega : x_\omega^- = x,\, \ell(\omega) > R_{0,k}} w_\omega e^{\frac{3}{4}\alpha_k \ell(\omega)}
\le e^\kappa M_{D,k}\,e^{-\frac{1}{4}\alpha_k R_{0,k}}.
\tag{53}
\]
Note $q_{\mathrm{bridge},k}(\kappa) = 0$ identically whenever $D_k$ has finite range $\le R_{0,k}$, while for infinite-range tails choosing $R_{0,k} \ge \frac{4}{\alpha_k}\log\bigl(\frac{162(2 w_k)^4 \tau_k M_{D,k} s_k e^{3\kappa}}{1 - a_{\mathrm{word},k}(\kappa)} + 1\bigr)$ ensures $q_{\mathrm{bridge},k}(\kappa) \le \frac{1}{2} < 1$. Summing $\sum_{u=1}^\infty q_{\mathrm{bridge},k}(\kappa)^u = \frac{q_{\mathrm{bridge},k}(\kappa)}{1 - q_{\mathrm{bridge},k}(\kappa)}$ together with the $u = 0, n_0 \ge 1$ term yields (52). $\square$

---

## 4. Theorem 3: Origin-to-hit / anchor movement expenses and ordered Cauchy analytic jets

### 4.1 Explicit origin-to-hit and fine-to-coarse anchor movement inequalities

When differentiating a supported activity $A_{k,Y}(V)$ ($Y \subseteq \Lambda_k$ connected, anchor $o_Y \in Y$) with respect to ordered Lie increments centered at an external reference origin $x_0 \in \Lambda_k$ (or coarse origin $O_0 \in \Lambda_{k+1}$), or when converting origin-indexed sums (`EBound`) into hit-indexed sums (`Ac.Hit`), every shift of the reference point incurs an explicit movement expense.

**Lemma 4.1 (Origin-to-hit, anchor-to-edge, and fine-to-coarse movement inequalities).** Let $Y \subseteq \Lambda_k$ be nonempty with anchor $o_Y \in Y$, let $x_0 \in \Lambda_k$, let $O_0 \in \Lambda_{k+1}$, and let $\alpha > 0$, $q \ge 1$.
1. **Exponential origin-to-hit and origin-to-anchor movement:** For every $y \in Y$ (in particular for the starting site $e.1 \in Y$ of any link read by $Y$),
   \[
   \begin{aligned}
   e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x_0, Y)}
   &\le e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x_0, y)}
   \le e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x_0, Y)}\,e^{\alpha \operatorname{diam}_{1,\Lambda_k}(Y)}
   \le e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x_0, Y)}\,e^{4\alpha(2 B_k + 1)\operatorname{cov}_{B_k}^{\Lambda_k}(Y)}, \\
   e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x_0, y)}
   &\le e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x_0, o_Y)}\,e^{\alpha \operatorname{diam}_{1,\Lambda_k}(Y)}.
   \end{aligned}
   \tag{54}
   \]
2. **Polynomial October direction movement (`dirBound` shift $x_0 \to o_Y \to y$):** For every $y \in Y$,
   \[
   \begin{aligned}
   \bigl(1 + \operatorname{sep}_{\Lambda_k}(y, x_0)\bigr)^q
   &\le \bigl(1 + \operatorname{sep}_{\Lambda_k}(x_0, o_Y)\bigr)^q\,\bigl(1 + \operatorname{diam}_{\infty,\Lambda_k}(Y)\bigr)^q \\
   &\le \bigl(1 + \operatorname{sep}_{\Lambda_k}(x_0, o_Y)\bigr)^q\,(2 B_k + 1)^q\,\bigl(\operatorname{cov}_{B_k}^{\Lambda_k}(Y)\bigr)^q.
   \end{aligned}
   \tag{55}
   \]
3. **Fine-to-coarse anchor movement across block ratio $L_k$:** For every $x \in \mathcal{C}_{L_k}(X)$ ($X = \pi_k(x) \in \Lambda_{k+1}$),
   \[
   \begin{aligned}
   1 + \operatorname{sep}_{\Lambda_k}(x, L_k O_0)
   &\le L_k\,\bigl(1 + \operatorname{sep}_{\Lambda_{k+1}}(X, O_0)\bigr), \\
   e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x, L_k O_0)}
   &\le e^{2\alpha(L_k - 1)}\,e^{(\alpha L_k)\operatorname{dist}_{1,\Lambda_{k+1}}(X, O_0)}, \\
   e^{(\alpha L_k)\operatorname{dist}_{1,\Lambda_{k+1}}(X, O_0)}
   &\le e^{2\alpha(L_k - 1)}\,e^{\alpha \operatorname{dist}_{1,\Lambda_k}(x, L_k O_0)}.
   \end{aligned}
   \tag{56}
   \]
4. **Origin-sum (`EBound`) to hit-sum (`Ac.Hit`) reserve multiplier:** For any support reserve $\varepsilon' > 0$ and family $(Y_i, o_i, b_i)$ with $o_i \in Y_i$,
   \[
   \sup_{x_0 \in \Lambda_k} \sum_{i : x_0 \in Y_i} e^{\kappa \operatorname{cov}_{B_k}^{\Lambda_k}(Y_i)} b_i
   \le M_{\mathrm{hit}}(B_k, \varepsilon')\,\sup_{o \in \Lambda_k} \sum_{i : o_i = o} e^{(\kappa + \varepsilon') \operatorname{cov}_{B_k}^{\Lambda_k}(Y_i)} b_i,
   \tag{57}
   \]
   where $M_{\mathrm{hit}}(B_k, \varepsilon') := \sum_{d=0}^\infty (2d + 1)^4 e^{-\varepsilon'(d+1)/(2 B_k + 1)} = \frac{u(1 + 76 u + 230 u^2 + 76 u^3 + u^4)}{(1 - u)^5}$ with $u := e^{-\varepsilon'/(2 B_k + 1)} < 1$.

*Proof.*
**(1)** Pick $y_* \in Y$ realizing $\operatorname{dist}_{1,\Lambda_k}(x_0, Y) = \operatorname{dist}_{1,\Lambda_k}(x_0, y_*)$. By the triangle inequality, $\operatorname{dist}_1(x_0, y) \le \operatorname{dist}_1(x_0, y_*) + \operatorname{dist}_1(y_*, y) \le \operatorname{dist}_1(x_0, Y) + \operatorname{diam}_1(Y)$ and $\operatorname{dist}_1(x_0, y) \le \operatorname{dist}_1(x_0, o_Y) + \operatorname{diam}_1(Y)$; Lemma 3.1(2) bounds $\operatorname{diam}_1(Y)$.
**(2)** $1 + \operatorname{sep}(y, x_0) \le 1 + \operatorname{sep}(x_0, o_Y) + \operatorname{sep}(o_Y, y) \le (1 + \operatorname{sep}(x_0, o_Y))(1 + \operatorname{diam}_\infty(Y))$; raise to power $q$ and apply (29).
**(3)** Since $|x_\nu - L_k X_\nu| \le \frac{L_k - 1}{2}$ in every axis $\nu$, $1 + \operatorname{sep}_{\Lambda_k}(x, L_k O_0) \le 1 + L_k \operatorname{sep}_{\Lambda_{k+1}}(X, O_0) + \frac{L_k - 1}{2} = \frac{L_k + 1}{2} + L_k \operatorname{sep}_{\Lambda_{k+1}}(X, O_0) \le L_k(1 + \operatorname{sep}_{\Lambda_{k+1}}(X, O_0))$, while $|\operatorname{dist}_{1,\Lambda_k}(x, L_k O_0) - L_k \operatorname{dist}_{1,\Lambda_{k+1}}(X, O_0)| \le \sum_{\nu=0}^3 \frac{L_k - 1}{2} = 2(L_k - 1)$ gives both exponential bounds in (56).
**(4)** If $x_0 \in Y_i$ and $\operatorname{sep}_{\Lambda_k}(x_0, o_i) = d \ge 0$, then $d \le \operatorname{diam}_{\infty,\Lambda_k}(Y_i)$, so Lemma 3.1(2) gives $\operatorname{cov}_{B_k}^{\Lambda_k}(Y_i) \ge \frac{d + 1}{2 B_k + 1}$. At each $d \ge 0$ there are at most $(2d + 1)^4$ sites $o \in \Lambda_k$ with $\operatorname{sep}_{\Lambda_k}(x_0, o) = d$; summing $\sum_{d=0}^\infty (2d+1)^4 u^{d+1}$ via the Eulerian polynomial for $k^4$ gives $M_{\mathrm{hit}}(B_k, \varepsilon')$. $\square$

### 4.2 Ordered Cauchy analytic jet bounds in polynomial-direction and connected-cover norms

For any Banach-space-valued (or scalar Grassmann-coefficient) function $A_{k,Y}(V)$ holomorphic on $\mathcal{T}_k(V_0; \varepsilon_k)$ and cylindrical on $Y \subseteq \Lambda_k$, and any ordered list $l = [A_1, \dots, A_n]$ of $\mathfrak{su}(2)$ link directions ($n \ge 0$), recall the ordered left derivative (`YM/RG/Masks.lean:120-123`, `[OpenCov]` Eq. (2)):
\[
\bigl(\nabla^n_{[A_1,\dots,A_n]} A_{k,Y}\bigr)(V_0)
:= \frac{\partial^n}{\partial z_1 \cdots \partial z_n}\Big|_{z_1 = \cdots = z_n = 0}
A_{k,Y}\Bigl(\exp(z_n \operatorname{ad} A_n)\cdots \exp(z_1 \operatorname{ad} A_1)\,\widetilde{V}_0\Bigr).
\tag{58}
\]
In the inherited $\mathfrak{su}(2)$ color norm (`YM/Gauge/Colors.lean`), $\|\operatorname{ad} A_e\|_{\mathrm{op}} = 2\|A_e\|$. Set the cumulative Lie-increment tube radius
\[
s_{0,k} := \frac{\varepsilon_k}{2} \le \frac{1}{48(L_k - 1)} < \frac{1}{2}.
\tag{59}
\]
Before using a Cauchy polydisc, set every direction to zero outside the read links $E(Y)$. Cylindrical locality leaves every ordered derivative of $A_{k,Y}$ unchanged. For these restricted directions all links outside $E(Y)$ stay at their reference values. Whenever $\max_{e \in E(Y)} \sum_{i=1}^n |z_i| \|\operatorname{ad} A_{i,e}\|_{\mathrm{op}} \le s_{0,k}$, submultiplicativity of the operator norm gives $\|\widetilde{V}_e(\mathbf{z}) - \widetilde{V}_{0,e}\| \le e^{s_{0,k}} - 1 \le 2 s_{0,k} = \varepsilon_k$ (since $e^s - 1 \le \frac{s}{1-s} \le 2s$ for $0 \le s \le \frac{1}{2}$) and identically $\|\widetilde{V}_e(\mathbf{z})^{-1} - \widetilde{V}_{0,e}^{-1}\| \le \varepsilon_k$, so $\widetilde{V}(\mathbf{z}) \in \mathcal{T}_k(V_0; \varepsilon_k)$.

For each polymer $\Gamma \in \mathcal{I}_k$, combine all three outputs of Theorem 2 into the complete Grassmann source polymer (`[OpenCov]` Eq. (12), `[C01]` Eqs. (13), (26))
\[
\mathcal{E}_{k,\Gamma}(\widetilde{V}; m; \chi, \eta)
:= -\frac{1}{2 L_k}\,\chi^T R_k(\widetilde{V})^T S_\Gamma(\widetilde{V}; m) R_k(\widetilde{V})\chi
+ L_k^{-1/2}\,\eta^T S_\Gamma(\widetilde{V}; m) R_k(\widetilde{V})\chi
- \frac{1}{2}\,\eta^T S_\Gamma(\widetilde{V}; m)\eta,
\tag{60}
\]
which satisfies $\exp\bigl(-\frac{1}{2}\chi^T C_{k+1} D'_{k+1}\chi + L_k^{-1/2}\eta^T Y_k \chi - F_k\bigr) = \exp\bigl(-\frac{1}{2}\chi^T C_{k+1} c_{L_k}^{-1}\chi + \sum_{\Gamma \in \mathcal{I}_k} \mathcal{E}_{k,\Gamma}\bigr)$. At retained Grassmann weight $h_k > 0$ and external source weights $(\rho_a)$ ($\rho_{\max} := \sup_a \rho_a < \infty$), each $S_\Gamma$ acts between two endpoint boxes of fiber rank $\le d_{\mathrm{box},k} = 12(2 w_k)^4$, so on $\mathcal{T}_k(V_0; \varepsilon_k) \times \mathcal{D}_k(m_{0,k}; \delta_{m,k})$ (`\|Q_{L_k}(\widetilde{V})\| \le 2`, `\|c_{L_k}(\widetilde{V})^{-1}\| \le 6`):
\[
\bigl|\mathcal{E}_{k,\Gamma}(\widetilde{V}; m)\bigr|_{h_k, (\rho_a)}
\le d_{\mathrm{box},k}^2\, B_{\mathrm{src},k}(h_k, \rho_{\max})\,\|S_\Gamma(\widetilde{V}; m)\|_{\ell^2 \to \ell^2},
\qquad
B_{\mathrm{src},k}(h_k, \rho_{\max}) := \frac{72}{L_k} h_k^2 + \frac{12}{\sqrt{L_k}} h_k \rho_{\max} + \frac{1}{2}\rho_{\max}^2.
\tag{61}
\]

**Theorem 3 (Ordered Cauchy analytic jet bounds in polynomial-direction and connected-cover norms).** Let $(q_k, r_k, \kappa_k, B_k, t_k)$ be the October `BudgetPoint` parameters (`q_k \ge 2`, $r_k \ge 6$, $\kappa_k > 0$, $B_k \ge 1$, $0 < t_k \le 1$) and let $\rho_{\mathrm{jet}} > 0$ be any jet scaling weight.

1. **Single-support ordered Cauchy jet bound (with explicit origin-to-anchor movement).** Let $A_{k,Y}$ be any holomorphic operator or Grassmann-coefficient functional on $\mathcal{T}_k(V_0; \varepsilon_k)$ cylindrical on nonempty $Y \subseteq \Lambda_k$ with anchor $o_Y \in Y$ and tube supremum $M_Y := \sup_{\widetilde{V} \in \mathcal{T}_k(V_0; \varepsilon_k)} \|A_{k,Y}(\widetilde{V})\|$.
   - *(Uniformly bounded directions $\|A_i\|_\infty \le 1$, all orders $n \ge 0$):* For every $n \ge 0$ and $\rho_{\mathrm{jet}} > 0$,
     \[
     \frac{\rho_{\mathrm{jet}}^n}{n!}\,\sup_{\|A_1\|_\infty, \dots, \|A_n\|_\infty \le 1} \bigl\|\nabla^n_{[A_1,\dots,A_n]} A_{k,Y}(V_0)\bigr\|
     \le M_Y\,\frac{(2 n \rho_{\mathrm{jet}} / s_{0,k})^n}{n!}
     \le M_Y\,\Bigl(\frac{2 e \rho_{\mathrm{jet}}}{s_{0,k}}\Bigr)^n
     \tag{62}
     \]
     (with $0^0 := 1$ at $n = 0$), which sums over **all** $n \ge 0$ to at most $2 M_Y$ whenever $\rho_{\mathrm{jet}} \le \frac{s_{0,k}}{4 e}$.
   - *(October polynomial-growing directions `dirBound(x_0, A_i)`, $0 \le n \le r_k$):* For any reference origin $x_0 \in \Lambda_k$ and any ordered directions $A_1, \dots, A_n$ satisfying $\|A_{i,e}\| \le t_k(1 + \operatorname{sep}_{\Lambda_k}(e.1, x_0))^{q_k}$,
     \[
     \begin{aligned}
     \frac{\rho_{\mathrm{jet}}^n}{n!}\,\bigl\|\nabla^n_{[A_1,\dots,A_n]} A_{k,Y}(V_0)\bigr\|
     &\le M_Y\,\frac{(2 n \rho_{\mathrm{jet}} t_k / s_{0,k})^n}{n!}\,
     \bigl(1 + \operatorname{sep}_{\Lambda_k}(x_0, o_Y)\bigr)^{q_k n}\,
     \bigl(1 + \operatorname{diam}_{\infty,\Lambda_k}(Y)\bigr)^{q_k n} \\
     &\le M_Y\,\frac{(2 n \rho_{\mathrm{jet}} t_k / s_{0,k})^n}{n!}\,
     \bigl(1 + \operatorname{sep}_{\Lambda_k}(x_0, o_Y)\bigr)^{q_k n}\,
     (2 B_k + 1)^{q_k n}\,\bigl(\operatorname{cov}_{B_k}^{\Lambda_k}(Y)\bigr)^{q_k n}.
     \end{aligned}
     \tag{63}
     \]

2. **Connected-cover ordered jet bounds for the complete polymer families ($D'_{k+1}$, $Y_k$, $F_k$, and $\mathcal{E}_k$).** Fix $B_{\mathrm{eff},k} \ge 4 R_{0,k}$ and $\kappa_{\mathrm{out}} > 0$, let $\varepsilon_{\mathrm{cov}} > 0$ be a dedicated cover reserve for the polynomial direction growth, and assume (51) holds at $\kappa := \kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}}$. Define the order-$n$ jet multiplier
   \[
   \mathcal{J}_{k,n}(\rho_{\mathrm{jet}}, \varepsilon_{\mathrm{cov}})
   := \frac{(2 n \rho_{\mathrm{jet}} t_k / s_{0,k})^n}{n!}\,(2 B_{\mathrm{eff},k} + 1)^{q_k n}\,\frac{(q_k n)!}{\varepsilon_{\mathrm{cov}}^{q_k n}},
   \qquad
   \mathcal{J}_{k,\le r_k}(\rho_{\mathrm{jet}}, \varepsilon_{\mathrm{cov}})
   := \sum_{n=0}^{r_k} \mathcal{J}_{k,n}(\rho_{\mathrm{jet}}, \varepsilon_{\mathrm{cov}}).
   \tag{64}
   \]
   Then at each Polymer anchor $o_\Gamma := o_{a_0^{(0)}} \in X_\Gamma$ ($x_0 = o_\Gamma$), the complete ordered jet norm up to order $r_k$ of the near and far Grassmann source polymer families (60) satisfies, **with zero lattice-volume factor**:
   \[
   \boxed{
   \begin{aligned}
   \sup_{a_* \in \mathcal{B}_k} \sum_{\substack{\Gamma \in \mathcal{I}_k^{\mathrm{near}} \\ a_0^{(0)} = a_*}}
   e^{\kappa_{\mathrm{out}} \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)}
   \sum_{n=0}^{r_k} \frac{\rho_{\mathrm{jet}}^n}{n!}
   \sup_{\mathrm{dirBound}(o_\Gamma, A_i)}
   \bigl|\nabla^n_{[A_1,\dots,A_n]} \mathcal{E}_{k,\Gamma}(V_0; m)\bigr|_{h_k, (\rho_a)}
   &\le d_{\mathrm{box},k}^2\, B_{\mathrm{src},k}(h_k, \rho_{\max})\,
   \mathcal{J}_{k,\le r_k}(\rho_{\mathrm{jet}}, \varepsilon_{\mathrm{cov}})\,
   \bigl(81\,\tau_k s_k\,e^{2(\kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}})}\bigr), \\
   \sup_{a_* \in \mathcal{B}_k} \sum_{\substack{\Gamma \in \mathcal{I}_k^{\mathrm{far}} \\ a_0^{(0)} = a_*}}
   e^{\kappa_{\mathrm{out}} \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)}
   \sum_{n=0}^{r_k} \frac{\rho_{\mathrm{jet}}^n}{n!}
   \sup_{\mathrm{dirBound}(o_\Gamma, A_i)}
   \bigl|\nabla^n_{[A_1,\dots,A_n]} \mathcal{E}_{k,\Gamma}(V_0; m)\bigr|_{h_k, (\rho_a)}
   &\le d_{\mathrm{box},k}^2\, B_{\mathrm{src},k}(h_k, \rho_{\max})\,
   \mathcal{J}_{k,\le r_k}(\rho_{\mathrm{jet}}, \varepsilon_{\mathrm{cov}})\,
   \frac{81\,\tau_k s_k\,e^{2(\kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}})}}{1 - a_{\mathrm{word},k}(\kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}})} \\
   &\quad \times \Bigl(a_{\mathrm{word},k}(\kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}}) + \frac{q_{\mathrm{bridge},k}(\kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}})}{1 - q_{\mathrm{bridge},k}(\kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}})}\Bigr),
   \end{aligned}
   }
   \tag{65}
   \]
   and the exact same bounds (replacing $d_{\mathrm{box},k}^2 B_{\mathrm{src},k}$ by $144 L_k^{-1}$, $12$, and $1/2$ respectively) control the ordered operator jets of $D'_{k+1,\mathrm{near/far}}$, $Y_k^{\mathrm{near/far}}$, and the bilinear matrix jets of $F_k^{\mathrm{near/far}}$, while the contact jet $D'_{k+1,\mathrm{contact}}(V) = c_{L_k}(V)^{-1}$ on $\mathcal{C}_{L_k}(X)$ ($\operatorname{cov} = 1$, $\operatorname{diam}_\infty(\mathcal{C}_{L_k}(X)) = L_k - 1$) satisfies
   \[
   \sum_{n=0}^{r_k} \frac{\rho_{\mathrm{jet}}^n}{n!}
   \sup_{\mathrm{dirBound}(L_k X, A_i)}
   \bigl\|\nabla^n_{[A_1,\dots,A_n]} c_{L_k}(V_0; X)^{-1}\bigr\|
   \le 6 \sum_{n=0}^{r_k} \frac{\bigl(2 n \rho_{\mathrm{jet}} t_k L_k^{q_k} / s_{0,k}\bigr)^n}{n!}.
   \tag{66}
   \]

*Proof.*
**(1)** For $n = 0$ both (62) and (63) equal $\|A_{k,Y}(V_0)\| \le M_Y$. For $n \ge 1$, first restrict the directions to $E(Y)$ as explained after (59). Under `dirBound(x_0, A_i)` and Lemma 4.1(2), every link $e \in E(Y)$ satisfies $\|\operatorname{ad} A_{i,e}\|_{\mathrm{op}} = 2\|A_{i,e}\| \le 2 t_k(1 + \operatorname{sep}(x_0, o_Y))^{q_k}(1 + \operatorname{diam}_\infty(Y))^{q_k}$ (and $\le 2$ when $\|A_i\|_\infty \le 1$). Setting the Cauchy polydisc radii $r_i := \frac{s_{0,k}}{2 n t_k(1 + \operatorname{sep}(x_0, o_Y))^{q_k}(1 + \operatorname{diam}_\infty(Y))^{q_k}}$ ($i = 1,\dots,n$) gives $\sum_{i=1}^n |z_i| \|\operatorname{ad} A_{i,e}\|_{\mathrm{op}} \le s_{0,k}$ on $\{|z_i| \le r_i\}$, so $\widetilde{V}(\mathbf{z}) \in \mathcal{T}_k(V_0; \varepsilon_k)$. Cauchy's integral formula in the $n$ distinct complex variables $(z_1, \dots, z_n)$ gives
\[
\bigl\|\nabla^n_{[A_1,\dots,A_n]} A_{k,Y}(V_0)\bigr\|
= \Bigl\|\frac{1}{(2\pi\mathrm{i})^n}\oint_{|z_1|=r_1}\cdots\oint_{|z_n|=r_n}
\frac{A_{k,Y}(\widetilde{V}(\mathbf{z}))}{z_1^2 \cdots z_n^2}\,\mathrm{d}z_1\cdots\mathrm{d}z_n\Bigr\|
\le \frac{M_Y}{r_1 \cdots r_n}.
\tag{67}
\]
Multiplying by $\frac{\rho_{\mathrm{jet}}^n}{n!}$ and applying $n^n / n! \le e^n$ (from $e^n = \sum_{j \ge 0} n^j / j! \ge n^n / n!$) yields (62) and (63).
**(2)** The coarse operator factor in (65) is $L_k^{-1}\|R_k\|^2\le144L_k^{-1}$ because the available complex-tube bound is $\|R_k\|\le12$; the original factor $36L_k^{-1}$ was not derived from that bound. For the coordinate coefficient price (61), both endpoint boxes together contain at most $2d_{\mathrm{box},k}$ fast coordinates, and the intersected coarse cells contain at most that many retained coordinates. For each coefficient matrix, the entry sum is at most $(2d_{\mathrm{box},k})^{3/2}$ times its operator norm, by Cauchy--Schwarz and the Frobenius/operator norm bound. This is at most $d_{\mathrm{box},k}^2$ times that norm because $d_{\mathrm{box},k}\ge8$. Hence the three coefficients in (61) remain $72/L_k$, $12/\sqrt{L_k}$, and $1/2$, with every source leg retained. At $x_0 = o_\Gamma \in X_\Gamma$, $\operatorname{sep}(x_0, o_\Gamma) = 0$. Using $N^m \le \frac{m!}{\varepsilon_{\mathrm{cov}}^m} e^{\varepsilon_{\mathrm{cov}} N}$ for $N = \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)$ and $m = q_k n$ converts $(\operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma))^{q_k n} e^{\kappa_{\mathrm{out}} \operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)}$ into $\frac{(q_k n)!}{\varepsilon_{\mathrm{cov}}^{q_k n}} e^{(\kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}})\operatorname{cov}_{B_{\mathrm{eff},k}}^{\Lambda_k}(X_\Gamma)}$. Summing over $0 \le n \le r_k$ and applying (61) and Theorem 2(3) at $\kappa = \kappa_{\mathrm{out}} + \varepsilon_{\mathrm{cov}}$ proves (65) (where normal convergence of the holomorphic series on $\mathcal{T}_k(V_0; \varepsilon_k)$ justifies term-by-term differentiation). On $\mathcal{C}_{L_k}(X)$ centered at $L_k X$, $\operatorname{sep}_{\Lambda_k}(e.1, L_k X) \le \frac{L_k - 1}{2} \le L_k - 1 \implies 1 + \operatorname{sep}_{\Lambda_k}(e.1, L_k X) \le L_k$, and $\|c_{L_k}(\widetilde{V}; X)^{-1}\| \le 6$ gives (66). $\square$

---

## 5. Formal Lean 4.19.0 verification and exact zero-float negative controls

### 5.1 Kernel-checked theorems in `EffectiveInverseJets.lean`

`EffectiveInverseJets.lean` is a standalone, zero-`sorry`, zero-custom-axiom **Lean 4.19.0** module verified by `~/.elan/bin/lean -t 0 n1/research/cliff40_20261126/04/EffectiveInverseJets.lean`. Every public theorem is audited via `#print axioms` (using only Lean's standard kernel axioms `propext` and `Quot.sound`) and checks the core algebraic and quantitative steps of Theorems 1--3:

1. `combesThomas_conjugation_gap` & `combesThomas_rate_margin`: Accretive Combes-Thomas conjugation gap preservation ($\gamma - \delta_w \ge \gamma / 2$ and $\gamma_{\mathrm{tube}} - \delta_w \ge \gamma / 4$ when $\gamma_{\mathrm{tube}} \ge \gamma/2$ and $\delta_w \le \gamma/4$, plus exact rational identity $\frac{\mu}{\alpha_1 - \mu} M_{\mathrm{off}} = \frac{\gamma}{4}$ at $\mu = \frac{\gamma\alpha_1}{\gamma + 4 M_{\mathrm{off}}}$).
2. `complexTube_perturbation_margin`: Complex link/mass tube perturbation margin ($\gamma - \delta_V - \delta_m \ge \gamma / 2$ under $\delta_V \le \gamma / 4$ and $\delta_m \le \gamma / 4$).
3. `weightedRow_submultiplicative`, `matNeumann_telescope`, & `neumann_series_bound`: Weighted row-sum Banach submultiplicativity ($\sum_z w(x,z) |AB|_{xz} \le R_A R_B$ under triangle-inequality weight $w(x,z) \le w(x,y) w(y,z)$), exact matrix Neumann resolvent telescoping $(I - T)\sum_{r=0}^N T^r = I - T^{N+1}$, and geometric series bound $(1 - \rho)\sum_{r=0}^N \rho^r \le 1$ for $0 \le \rho < 1$.
4. `schur_skewCongruence_contact`, `nearFar_truncation_bound`, & `pureFast_contact_nonvanishing`: Exact finite-matrix skew-symmetry $(C_{k+1} D'_{k+1})^T = -(C_{k+1} D'_{k+1})$ of $C_{k+1} D'_{k+1} = K_{\mathrm{contact}} + R^T S R$ whenever $K_{\mathrm{contact}}^T = -K_{\mathrm{contact}}$ and $S^T = -S$, non-vanishing pure-fast contact witness, and near/far decomposition error bound.
5. `cover_and_anchor_movement_bounds`, `fineToCoarse_sep_bound`, & `cauchy_jet_factorial_bound`: Connected-cover diameter inequality $1 + \operatorname{diam} \le (2 B + 1) N_{\mathrm{cov}}$, polynomial origin-to-anchor shift, fine-to-coarse anchor separation bound $1 + \operatorname{sep}_{\mathrm{fine}} \le L(1 + \operatorname{sep}_{\mathrm{coarse}})$, and exact factorial domination $n^n \le 3^n n!$.

### 5.2 Exact zero-float verification and four negative controls (`verify_effective_inverse_jets.py`)

`verify_effective_inverse_jets.py` uses **only** `fractions.Fraction` and `int` (100% AST-verified zero-float standard-library Python) to check:

1. **Curved non-nearest-neighbor effective skew-Majorana operators ($D_k \ne D_W$):** Constructs explicit multi-site curved $\mathrm{SU}(2)$ adjoint link configurations (via exact rational Cayley transforms) with antiperiodic temporal seam signs on multiple lattice volumes AND includes both straight next-nearest ($\pm 2 e_\mu$) and composed-$L=3$-type third-order mixed-momentum ($\pm e_\mu \pm e_\nu$, symbol $2\mathrm{i} c_{\mathrm{mix}}\gamma_\mu \sin p_\mu (1 - \cos p_\nu)$) stencils alongside actual sequential $L=3$ Schur-blocked effective operators, verifying $K_k^T = -K_k$, $(C_k M_k)^T = -C_k M_k$, and $\operatorname{Re} M_k \ge \gamma_k I$.
2. **Volume-independent row and Gram bounds vs Theorem 1:** Computes exact rational matrix inverses $(C_k M_k)^{-1}$ across three increasing lattice volumes, confirming that both the weighted $\ell^1$-row norm and the weighted $\ell^2$/Gram column & Pfaffian norms remain uniformly bounded below Theorem 1's analytical level-only bounds.
3. **Exact telescopic / polymer reconstruction of $D'_{k+1}$, $Y_k$, and $F_k$:** Verifies exact 0-error rational matrix equality between the link-support polymer sum (retaining $c_{L_k}(V)^{-1}$) and the exact coarse Schur operator $D'_{k+1}$, mixed source leg $Y_k$, and pure-fast source contact $F_k$, plus monotone decay of the window truncation error (35).
4. **Exact rational polynomial Taylor jets up to order $n = 3$ vs Theorem 3:** Computes exact multivariate truncated-polynomial Taylor jets $\nabla^n_{[A_1,\dots,A_n]}$ for $n = 0, 1, 2, 3$ (cross-checked against exact rational finite differences / complex-step identities) on non-commuting $\mathfrak{su}(2)$ directions, verifying Theorem 3's polynomial-direction and connected-cover bounds.
5. **Four explicit negative controls (`NC1`--`NC4`):**
   - `NC1` *(Spectral norm / endpoint decay without Combes-Thomas tilt fails):* Exhibits exact rational gapped/orthogonal multi-site operators across growing volumes where spectral norm stays bounded while unweighted/exponentially-tilted row convolution without Combes-Thomas margin $\mu_k > \sigma$ grows strictly with volume and violates volume-uniformity.
   - `NC2` *(Omitting $c_{L_k}^{-1}$ or pure-fast contact $F_k$ breaks the exact blocked Berezin identity):* Evaluates the exact finite Grassmann Berezin integral with sources on a curved Majorana fixture and certifies nonzero discrepancy whenever either $c_{L_k}(V)^{-1}$ in $D'_{k+1}$ or $F_k = \frac{1}{2}\eta^T(C_k M_k)^{-1}\eta$ is omitted.
   - `NC3` *(Omitting origin-to-anchor movement factor underestimates off-site link derivatives):* Evaluates exact link derivatives $\nabla_A S_k$ on a non-nearest-neighbor atom under October `dirBound(x_0, A)` and certifies that omitting the movement factor $(1 + \operatorname{diam}_\infty)^q$ / $e^{\mu \operatorname{diam}_1}$ strictly underestimates the true off-site derivative norm.
   - `NC4` *(Falsely resetting $D_k$ to bare $D_W$ misses generated non-nearest-neighbor stencils):* Compares the actual $L=3$ Schur-blocked / mixed-momentum effective operator $D_k(V; m)$ and its inverse/Schur outputs against the bare Wilson reset $D_W(m_{\mathrm{eff}}; V)$, certifying nonzero discrepancy in next-nearest and diagonal blocks.

---

## 6. Explicit scope boundary and downstream handoff

This packet solves Task `cliff40-04` (Issue `#138`) at its preconditional effective-operator and gauge-jet scope. It **does not** prove and must **not** be cited as proving:

- Conditional compact gauge expectation or cumulant closure under $\nu_W(\mathrm{d}V)$ (`#141` / `#143` / `#144`),
- Rough-field / large-field warning and complement invoices along interpolation paths (`#142` / `cliff40-08`),
- Renormalized physical source-radius transport at critical negative bare mass or terminal signed Pfaffian nonvanishing (`#145` / `#152` / `C14` / `C18`),
- Complete next-input coupled step closure or backward critical Ward-mass shooting (`#146` / `#149` / `#150` / `C15` / `C16` / `B08`).

Official canonical route scores remain `25 / 26 / 40` (`score_change_requested = false`).

---

## 7. Pinned references

- **[Priority]** `85526eb1237315a51e674408f064023da3a32b7a:NOVEMBER-CONSTRUCTION-PRIORITY.md` (blob `2291965f892ce36cbf42b84f2bae7d3afae8bd76`).
- **[Catalog]** `b1ad828db63243a62941cc7416fe970710ffc654:n1/milestones/catalog.md` (`C15`, blob `d2a6927ba4f102cfe3b3c1ca5ecd786b27b08886`).
- **[ROUTE]** `cfdabc5d342474f46eaf425c24367afaa7c2d2e3:n1/research/october_recovery_20261125/ROUTE.md` (blob `afa5de471f474bf3beb66b2f3694ff5f44965bc6`).
- **[03_norms]** `85526eb1237315a51e674408f064023da3a32b7a:n1/research/october_recovery_20261125/03_norms_induction.md` (blob `416d2d81ea105d5c5f67bdc2ee2aeddf33bc1e35`).
- **[N15]** `17afe8b9a789252b287ff4faab11af546ad16052:n1/research/october_recovery_20261125/15_majorana_block.md` (blob `e1a695158d0d8dc34b9537e7fa439afc77c68f79`).
- **[W1]** `85526eb1237315a51e674408f064023da3a32b7a:n1/research/october_route_20261125/w1_body_soul/README.md` (blob `e8aff9d1c45e01d043204311b113a3693a4e0356`).
- **[W2]** `72cd7b4a952082f23555239bfa7ea9eef3b4bca4:n1/research/october_route_20261125/w2_fermion_block/README.md` (`85526eb1` blob `0bc0a81ab45038645f95770e81be53c757315991`) and `composition_and_normalization.md` (blob `4585f4e80ab336a51bb0b718da561bca852b6c7f`).
- **[OpenCov]** `a901387556ac578738baa8c5e0c5360bcc865656:n1/research/october_route_20261125/w5_soul_step/conditional_measure/operator/open_covariance_supplier.md` (blob `d22e3ef62262c49bdce75d7f5fe1a6a9ae8e43f7`).
- **[C01]** `85526eb1237315a51e674408f064023da3a32b7a:n1/research/cliff40_20261126/01/composed_kernel_and_gap.md` (blob `46b6cabb52ad06fee881aea3240013379db37a42`) and `01/calendar_admission.md` (blob `d25e95e0a2a92bc0f46ed44bc695d90dfffd57c2`).
- **[C03]** `85526eb1237315a51e674408f064023da3a32b7a:n1/research/cliff40_20261126/03/admitted_curved_history.md` (blob `75ed57ac564ec4296b8d05c090e3c1bb965c16db`).
- **[C05]** `85526eb1237315a51e674408f064023da3a32b7a:n1/research/cliff40_20261126/05/covariant_dirac_reference.md` (blob `c045b3de441d0ef35dae4a8c07339cdd7f517cb5`).
- **[NovAdj]** `85526eb1237315a51e674408f064023da3a32b7a:n1/research/november_majorana_transfer_20261201/README.md` (blob `abde3496f00b9d359d0ac8e335e355607fd3a47e`) and `adjoint_full_operator_audit.md` (blob `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8`).
- **[NovQCD]** `yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`: `proof/YM/AnalyticBridge/NONFLAT_COVARIANCE_LOCALITY/Inverse.lean:31-79` (blob `4966c51edae2b86838419dd77704c852b7f5bde0`), `proof/YM/Further/CURVED_GAUSSIAN_JETS/LocalJets.lean:25-130` (blob `71fc8f2f7d54f82c96211195a941c1b5235dc46b`), `proof/YM/Massive/Finite/Core.lean:28-97` (blob `5d7023d99f5dd9d7de4e99da376785561095154a`), `proof/YM/VStages/MeltQ.lean:98-140` (blob `6c0a109ab583d12ebe43eaa0d3970015e7fe7322`).
- **[NovChiral]** `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`: `GaugeFieldConstruction/BifoldPV.lean:77-118` (blob `4bab6115bdf272c0aa9f74f5a33a9a5cc4c54077`).
