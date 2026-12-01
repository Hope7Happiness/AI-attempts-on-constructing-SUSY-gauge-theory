# All-depth calendar induction, physical-unit summability, and calendar-slope compatibility

Task `cliff40-17`, [Issue #151](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/151), parent [#120](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/120), umbrella [#134](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/134).
Route: `wilson_majorana`. Frozen gate: `C17` (interfacing with `C14`, `C15`, `C16`, `C18`, `B08`).
Human operator: Li Botao (`lbotao399-stack`).
AI system: Google Antigravity (`Gemini`, Blitz Pod A-1 constructive supplier builder).
Branch: `work/151-november-all-depth-calendar`.
Base commit on `main`: `2bc49aaff6fcbe8e9540c05a3938772989327073` (incorporating declared task baseline `8a3955f7e378c1e7779e4e9123f4a83a8ce63e84` and the 1 December 2026 November construction priority directive).
Date: 1 December 2026.

---

## 1. Physical calendar, pinned November interface, and conditional scope boundary

### 1.1 Matched physical calendar and dual UV/IR scale indexing

We fix one physical renormalization calendar on the untwisted four-dimensional $\mathrm{SU}(2)$ Wilson-Majorana route, matching the ratio-$3$ odd-block architecture of `[ROUTE]`, `[05_running]`, `[PhysBlock]` Section 5, `[C01]`, `[C03]`, `[C05]`, `[C18]`, and November `Target/Tower.lean:75-86`:

1. **Constant odd stride $L_s \equiv 3$, physical reference spacing $a_{\mathrm{phys}}$, and parity preservation.** Fix a physical reference lattice spacing $a_{\mathrm{phys}} > 0$ (`a_0 = 1` in reference-scale units, `Scheme.spacing_zero` in `Target/Tower.lean:81`) and constant odd block factor $L_s := 3$ at every step. (Section 2.4 also records the verbatim generalization to any nondecreasing delayed odd schedule $L_s = 3^{j_s} \ge 3$ from `[C01]` Section 4.) For any ultraviolet cutoff depth $N_{\mathrm{RG}} \in \mathbb{N}$ ($N_{\mathrm{RG}} \ge 1$), we relate the **IR-referenced height index** $s \in \{0, 1, \dots, N_{\mathrm{RG}}\}$ (used in `Target/Tower.lean`, `MirrorW.lean`, and `[05_running]`) and the **UV-step-count index** $k := N_{\mathrm{RG}} - s \in \{0, 1, \dots, N_{\mathrm{RG}}\}$ ($k = 0$ at the bare UV lattice, $k = N_{\mathrm{RG}}$ at the physical reference scale):
   \[
   a_s := 3^{-s}\,a_{\mathrm{phys}}
   \quad\Longleftrightarrow\quad
   \tilde{a}_{k, N_{\mathrm{RG}}} := a_{N_{\mathrm{RG}} - k} = 3^{-(N_{\mathrm{RG}} - k)}\,a_{\mathrm{phys}},
   \qquad
   t_s := \log\frac{a_{\mathrm{phys}}}{a_s} = s\log 3.
   \tag{1}
   \]
   Crucially, at fixed physical height $s \ge 0$, the lattice spacing $a_s = 3^{-s} a_{\mathrm{phys}}$ and logarithmic scale $t_s = s\log 3$ are **completely independent of the UV depth $N_{\mathrm{RG}} \ge s$**. Downward RG blocking steps run $s + 1 \to s$ for $s = N_{\mathrm{RG}} - 1, N_{\mathrm{RG}} - 2, \dots, 0$ (equivalently $k \to k + 1$ for $k = 0, \dots, N_{\mathrm{RG}} - 1$), while backward parameter shooting integrates $s = 0 \to 1 \to \dots \to N_{\mathrm{RG}}$.

2. **Physical torus periods and thermal/spatial boundary conditions.** Fix a strictly increasing sequence of terminal reference box sides $R_m \in 4\mathbb{N}_{>0}$ ($R_m \ge 4$, $4 \mid R_m$, e.g. $R_m = 4 \cdot 3^m$ or $R_m = 48 \cdot 3^m$ compatible with `[C14]`/`[C18]`), defining physical periods
   \[
   p_m := R_m\,a_{\mathrm{phys}},
   \qquad
   n_{s, m} := 3^s R_m,
   \qquad
   n_{s, m}\,a_s = R_m\,a_{\mathrm{phys}} = p_m
   \qquad (0 \le s \le N_{\mathrm{RG}}).
   \tag{2}
   \]
   Because $4 \mid R_m$ and $3^s$ is odd, every scale $s \in \{0, \dots, N_{\mathrm{RG}}\}$ satisfies $4 \mid n_{s, m}$ (`Even (C.R i).val` and `4 <= (C.R i).val` in `Target/Tower.lean:198-199`, `4 | L_p` in `[C18]`), and blocking by odd ratio $3$ preserves the exact antiperiodic-temporal / periodic-spatial spin structure (`(-1)^3 = -1`, `[C01]` Section 4.3) without ever mixing AP and P grids.

3. **Asymptotic one- and two-loop $\mathrm{SU}(2)$ $\mathcal{N}=1$ SYM running constants.** In our standard $\mathrm{SU}(2)$ Wilson plaquette normalization $S_{\mathrm{gauge}}(U) = b \sum_{\square}(1 - \frac{1}{2}\operatorname{Re}\operatorname{tr} U_\square)$ with $b = \beta = \frac{4}{g^2}$ (`[05_running]` Section 1, `[Joint1L]` Section 4, `[C15_SUSY]` Section 1), $C_A = 2$ and a single untwisted adjoint Majorana gluino yield the exact one- and two-loop coefficients (`[Joint1L]` Eqs. (128)--(148), `[C06]` line 41):
   \[
   s_{\mathrm{SYM}} := \frac{3 C_A}{2\pi^2}\Big|_{C_A = 2} = \frac{3}{\pi^2},
   \qquad
   s_{2,\mathrm{SYM}} := \frac{3 C_A^2}{4\pi^4}\Big|_{C_A = 2} = \frac{3}{\pi^4} = \frac{s_{\mathrm{SYM}}}{\pi^2}.
   \tag{3}
   \]
   For any reference inverse coupling $\beta_{\mathrm{ref}} > 0$ at $s = 0$, define the **one-loop linear guide** $\hat{b}_s$ and the **two-loop deterministic center** $\bar{b}_s$ by
   \[
   \hat{b}_s := \beta_{\mathrm{ref}} + s_{\mathrm{SYM}}\,s\log 3,
   \qquad
   \bar{b}_0 := \beta_{\mathrm{ref}},
   \qquad
   \bar{b}_{s+1} := \bar{b}_s + s_{\mathrm{SYM}}\log 3 + \frac{s_{2,\mathrm{SYM}}\log 3}{\hat{b}_s},
   \tag{4}
   \]
    together with the normalized dimensionless scale index
   \[
   B_0(\beta_{\mathrm{ref}}) := \frac{\beta_{\mathrm{ref}}}{s_{\mathrm{SYM}}\log 3} > 0
   \quad\Longrightarrow\quad
   \hat{b}_s = \bigl(s_{\mathrm{SYM}}\log 3\bigr)\,\bigl(B_0(\beta_{\mathrm{ref}}) + s\bigr).
   \tag{5}
   \]
   Note that $0 \le \bar{b}_s - \hat{b}_s = \frac{1}{\pi^2}\sum_{j=0}^{s-1}\frac{s_{\mathrm{SYM}}\log 3}{\hat{b}_j} = \frac{1}{\pi^2}\sum_{j=0}^{s-1}\frac{1}{B_0 + j} \le \frac{1}{\pi^2}\bigl(\frac{1}{B_0} + \log(1 + s/B_0)\bigr) = o(s\log 3)$; for $\beta_{\mathrm{ref}} \ge 8$, $\bar{b}_s \in [\hat{b}_s,\, \frac{9}{8}\hat{b}_s]$ for all $s \ge 0$.

### 1.2 Upstream November donor architecture and honest conditional boundary

Per `NOVEMBER-CONSTRUCTION-PRIORITY.md` Steps 2--5, this packet ports the all-depth multiscale induction, backward shooting, and pre-period quantifier architecture from the pinned November and October formal developments:

- **Massive QCD (`yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`):**
  - `proof/YM/Massive/Target/Tower.lean:75-208` (blob `f1e695d38a781a62e206cf3c7a955e8f3c406832`: `Scheme.spacing`, `Run`, `Run.Carried`, `Run.Actual`, `Sequence`, `Stiffness.Window`, `Sequence.Slope`, `Sequence.Path`): fixes coarsest spacing `1`, exact density transfer `f m = A.block m (f (m+1))` with unnormalized Haar-Berezin densities, `A.beta 0 = betaRef`, spinor rescaling `|A.w m - 1| <= eps`, levelwise upper bounds `Sequence.Path.size`, and asymptotic slope `betaSlope`.
  - `proof/YM/VStages/MirrorW.lean:55-88` (blob `1070b2a64061e184027470c0b9921c79dcc28c9d`: `Tavern`, `Affair.mirror`, `SummitBox`, `Affair.box`): backward induction (`Nat.decreasingInduction`) from `n` down to `0` combined with topological/contractive fiber shooting (`Massive.Shooting.fiber`) producing one simultaneous trajectory `(V, U, W, F)` of coupling, mass, spinor wave weight, and blocked density with `V 0 = x` and `U 0 = MassBox * kappa`.
  - `proof/YM/VStages/Settlement.lean:15-110` (blob `91f5f989583f99f6f18f91e4eed6d81f371c703f`: `Earlier`, `Track.Staked`, `Track.lane`, `Track.Hub`, `Track.ArcTime`, `Track.checks`, `Track.perimeter`, `Track.slope_all`) and `proof/YM/VStages/FullRun.lean:96-168` (blob `e55614d764a9fa648e11ca1ae53c5f487d9b19f1`: `SeriesR`, `Ship`, `Melt.chamber`): proves all-depth coupling band containment `ArcTime` (`scale/2 <= p <= 2*scale`), uniform asymptotic slope `slope_all`, and compactness subsequence extraction across shrinking tolerances.
  - `proof/YM/Plata/Massive.lean:29-45` (blob `ca38a89f1d03b49f4d1f2cefb40433d8c511921d`: `YM.Massive.interacting_six`): single-run assembly before volume/Wightman extraction.
- **Chiral SU(5) (`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`):**
  - `GaugeFieldConstruction/SeasonReport.lean:119-161` (blob `68d8080181b339c37a8bd94d018509c0b6701e83`: `SeasonFindingsSt`, `common_witness_season_st`) and `SU5ExactJointSolution.lean:15-34` (blob `b1a7bae07d5f612cca46fe5131db59f47d495900`: `exists_interacting_three_generation_theory_with_exact_running`): chooses the common calibration witness once above threshold `b` before volume screens so that all correlation, Ward, and running clauses hold on one shared history.
- **November pure-YM matching (`yang-mills-group/OpenAI-YM-20261104@c1bb5a5566b2bad9d593980d470439f815895317`):**
  - `lean/YangMills/Existence.lean:1-49` (blob `021fb2cd40c8f045fd6eff053f0f7b3a738e22ba`: `YangMills.Wilson.ContinuumLimit`, `YangMills.Wilson.Construction.Realizes`): selects `(lattice : WilsonData B run.family)` and `(values : PeriodPointTable run.family)` prior to every strictly increasing volume refinement request `p`.

**Explicit conditional boundary (open upstream tasks encapsulated in `Hypothesis H_step`).** Per Issue `#151`, `cliff40-17` depends on `cliff40-15` (`C15`, `#149`, complete one-step gauge-Majorana output-to-next-input closure -- which itself consumes open upstream tasks `cliff40-04` / `#138`, `cliff40-07` / `#141`, and `cliff40-09` / `#143` alongside `#142`, `#144`, `#146`) and `cliff40-16` (`C16`/`B08`, `#150`, one-step gauge/wave/Ward-mass recursion remainders and physical Ward critical-mass identification). Those upstream tasks are **not** unconditionally closed on `main`. Accordingly:
- **Theorem 1** states the exact quantitative **One-Step Coupled Supplier Contract** (`Hypothesis H_step`, Definition 2.1) encapsulating the open upstream outputs of `#138`, `#141`, `#143`, `cliff40-15` (`#149`), and `cliff40-16` (`#150`) with level-only constants, and proves unconditionally from `Hypothesis H_step` + the bare UV witness (`cliff40-01`/`03`/`05`) that the three-knob backward shooting map is a strict contraction ($Q \le \frac{1}{4}$), the entire 9-component state box is invariant for **arbitrarily large UV depth $N_{\mathrm{RG}}$**, and every remainder channel sums convergently in fixed physical units with explicit $N_{\mathrm{RG}}$-independent majorants.
- **Theorem 2** proves the exact pre-period / cutoff-first / period-second quantifier theorem conditional on `Hypothesis H_step` and terminal signed partition nonvanishing (`cliff40-18` Hypothesis `H_term`).
- **Theorem 3** is an **unconditional** mathematical audit and scoped obstruction proving that an unshifted bare prescription $\beta_N = 4\log N$ at fixed physical box size $R = N a_N$ overshoots the $\mathrm{SU}(2)$ $\mathcal{N}=1$ SYM one-loop slope $\frac{3}{\pi^2}$ by $\bigl(4 - \frac{3}{\pi^2}\bigr)\log N > \frac{369}{100}\log N \to +\infty$.
- Canonical route scores remain **`25 / 26 / 40`** (`score_change_requested = false`).

---

## 2. Theorem 1: Nine-component all-depth calendar induction and physical-unit summability

### 2.1 The nine-component state vector and conditional one-step supplier contract

At each scale $s \in \{0, 1, \dots, N_{\mathrm{RG}}\}$ on the physical calendar (1)--(2), track the **nine-component RG state**
\[
\mathcal{S}_s := \bigl(b_s,\; z_s,\; \mu_s,\; \gamma_s,\; \varepsilon_s,\; h_s,\; r_s,\; \widehat{r}_{\mathrm{src}, s},\; \mathcal{R}_{\mathrm{phys}, s}\bigr),
\tag{6}
\]
where:
1. $b_s > 0$ is the Wilson inverse gauge coupling ($\beta = 4/g^2$ normalization);
2. $z_s \in \mathbb{R}$ is the cumulative post-push log Majorana wavefunction coordinate (where each step $s+1 \to s$ applies the post-push spinor rescaling $\chi_s = e^{-\delta z_s / 2}\chi_s^{\mathrm{raw}}$ with $\delta z_s := z_{s+1} - z_s = \omega_s + \Xi_s$, absorbing the exact Berezinian $e^{6 |\Lambda_s| \delta z_s}$ into the scalar body factor and pulling back external odd sources from $\chi_{N_{\mathrm{RG}}} = e^{z_{N_{\mathrm{RG}}}/2}\psi_{\mathrm{bare}}$ down to $z_0 = \bar{z}_0 + e_z$), keeping the zero-momentum reference kinetic parameter inside $|\zeta_s - 1| \le 2^{-17}$ (hence $\zeta_s \in [\frac{3}{4}, \frac{5}{4}] \subset [\frac{1}{2}, 2]$, `[C05]` Section 2 & Proposition 4.1);
3. $\mu_s \in \mathbb{R}$ is the wave-normalized subtracted dimensionless relevant gluino mass coordinate around the scale-$s$ additive Wilson mass counterterm center (with $m_{N_{\mathrm{RG}}} = \mu_{N_{\mathrm{RG}}}$ at the bare UV scale $s = N_{\mathrm{RG}}$, where all shell counterterms $c_j$ accumulate along backward shooting);
4. $\gamma_s > 0$ is the curved fluctuation operator real-part accretive gap $\operatorname{Re} M_s(V; \mu_s) \ge \gamma_s I$ (`[C03]` Eq. (20), `[C05]` Theorem 5.1(2) Eq. (36)), tracked via the **unweighted $\ell^2$ operator-norm** reference deviation
   \[
   \delta^{\mathrm{op}}_s := \bigl\|D_s(V) - D^{(0)}_{N_{\mathrm{RG}} - s;\,\mu_s, \zeta_s}(V)\bigr\|_{\mathrm{op}}
   \qquad (j := N_{\mathrm{RG}} - s \in \{0, \dots, N_{\mathrm{RG}}\}),
   \]
   centered around the mass/wave-adjusted $j$-step reference operator $D^{(0)}_{j;\,\mu_s, \zeta_s}(V)$:
   - at $j = N_{\mathrm{RG}} - s = 0$ ($s = N_{\mathrm{RG}}$, zero completed RG steps), $D^{(0)}_{0;\,\mu_{N_{\mathrm{RG}}}, \zeta_{N_{\mathrm{RG}}}}(V) := D_W(0; V)$, which has `[C03]` Eq. (16) bare flat fluctuation gap $\gamma_0 = \frac{4}{3^3(3^2 - 1)} = \frac{1}{54} > \gamma_{\mathrm{ref}} := \frac{1}{2916}$ (`[C03]` Eq. (15)) and satisfies the exact UV identity $\|D_W(m_{N_{\mathrm{RG}}}; V) - D_W(0; V)\|_{\mathrm{op}} = |m_{N_{\mathrm{RG}}}| = |\mu_{N_{\mathrm{RG}}}| \le r_\mu \le \delta^{\mathrm{op}}_*$ (avoiding the doubler-corner norm $\|D_W(m_{N_{\mathrm{RG}}}; p) - D_{\mu, \zeta}(p)\| > 4.99$ at $p = (\pi, \pi, \pi, \pi)$);
   - for $j = N_{\mathrm{RG}} - s \ge 1$ ($0 \le s < N_{\mathrm{RG}}$), $D^{(0)}_{j;\,\mu_s, \zeta_s}(V) := \mathcal{L}_V\bigl(K_{\mathcal{K}_{\zeta_s}(\mathcal{S}_3^{\circ j}(D_W(0);\,\mathbf{1}))}\bigr) + \bigl(D_{\mu_s, \zeta_s}(V) - D_{0, \zeta_s}(V)\bigr)$ with $\mathcal{K}_\zeta(A) := \zeta A[I_4 + \frac{\zeta - 1}{2}A]^{-1}$ (`[C05]` Eqs. (5), (13)). For every $j \ge 1$, $A := \mathcal{S}_3^{\circ j}(D_W(0);\,\mathbf{1})(p)$ is normal with eigenvalues $\lambda = (\alpha + \mathrm{i}\tau)^{-1}$ satisfying $\alpha \ge \frac{1}{3}$ (`[C03]` Eq. (7)), so $|\alpha - \frac{1}{2} + \mathrm{i}\tau|^2 = |\alpha + \mathrm{i}\tau|^2 + \frac{1}{4} - \alpha < |\alpha + \mathrm{i}\tau|^2$ gives $\|\mathcal{K}_{\zeta_s}(A) - A\|_{\mathrm{op}} \le |\zeta_s - 1|\,(\frac{1}{3} - 2^{-18})^{-1} < 4|\zeta_s - 1|$ across $|\zeta_s - 1| \le 2^{-17}$, while `[C05]` Section 5 line 391 (`[W4]` Eq. (21)) gives $\|D_{\mu_s, \zeta_s} - D_{0, \zeta_s}\|_{\mathrm{op}} \le 512|\mu_s|$; hence across $|\zeta_s - 1| \le 2^{-17}$ and $|\mu_s| \le 2^{-22}$ (covering both $\mathcal{B}_s$ and $\mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$), $4|\zeta_s - 1| + 512|\mu_s| \le 2^{-15} + 2^{-13} = \frac{5}{32768}$ and $\pi < \frac{22}{7}$ retain `[C03]` Eq. (14)'s flat fluctuation gap $\ge \frac{4}{729\pi^2} - 4|\zeta_s - 1| - 512|\mu_s| > \frac{1}{1801} - \frac{5}{32768} = \frac{23763}{59015168} > \frac{1}{2916} = \gamma_{\mathrm{ref}}$, while $D^{(0)}_{j;\,\mu_s, \zeta_s}(V)$ converges to `[C05]`'s continuum-blocked covariant reference $D_{\mu_s, \zeta_s}(V)$ at rate $O(3^{-j/2})$ in `[C05]`'s strip/exponential spatial norm $\|\cdot\|_{\mathrm{op}, 2^{-26}}$ (`[C05]` Section 4 Theorem 4.1(2)--(3) Eqs. (24)--(25) at $m_0 = 0$; recall Schur's test $\|\cdot\|_{\mathrm{op}} \le \|\cdot\|_{\mathrm{op}, 0} \le \|\cdot\|_{\mathrm{op}, \alpha}$ in `[C05]` Section 1 Eq. (2) bridges the exponential spatial norm of `[C05]` Theorem 5.1 directly to the unweighted $\ell^2$ norm $\delta^{\mathrm{op}}_s$);
5. $\varepsilon_s \ge 0$ is the October `Rep` / `EBound` connected polymer activity norm of the non-principal interacting gauge-Majorana remainder $K_s$ (`[03_norms]`, open upstream tasks `cliff40-07` / `#141` and `cliff40-09` / `#143`);
6. $h_s > 0$ is the cumulative Lie-jet analyticity reserve for transported external/spectator gauge derivatives (paired with the regenerated local fluctuation Cauchy tube $s_{0,s} \ge s_{0,*} > 0$ encapsulated conditionally in `Hypothesis H_step` for open upstream task `cliff40-04` / `#138`);
7. $r_s := c_{\mathrm{sf}}\,\hat{b}_s^{-1/2}\,(\log \hat{b}_s)^2 > 0$ is the small-field fluctuation collar radius (paired with fixed intrinsic small-plaquette threshold $\theta_{\mathrm{plaq}} \in (0, \frac{1}{8}]$);
8. $\widehat{r}_{\mathrm{src}, s} := \min_{\alpha \in \mathcal{L}_{\mathrm{phys}}} a_s^{-(4 - \Delta_\alpha)} Z_{\alpha, s}^{-1}\,r_{\mathrm{src,lat}, s}(\alpha) > 0$ is the **physically rescaled** source-radius margin across the complete physical insertion family $\mathcal{L}_{\mathrm{phys}}$ (`\lambda` with $\Delta_\lambda = \frac{3}{2}$; bilinears $\bar{\lambda}\Gamma\lambda$ with $\Delta_{\mathrm{bil}} = 3$; supercurrent $S_\mu$ with $\Delta_S = \frac{7}{2}$; stress/clover $T_{\mu\nu}$ with $\Delta_T = 4$), where lattice source amplitudes scale canonically as $J_{\alpha,\mathrm{lat},s}(x) = a_s^{4 - \Delta_\alpha} Z_{\alpha,s} f_{\mathrm{phys}}(a_s x)$;
9. $\mathcal{R}_{\mathrm{phys}, s} = \bigl(\mathcal{R}^{\mathrm{force}}_s,\, \mathcal{R}^{\mathrm{irr}}_s,\, \mathcal{R}^{\mathrm{CT}}_s,\, \mathcal{R}^{\mathrm{lf}}_s\bigr) \in \mathbb{R}_{\ge 0}^4$ is the vector of accumulated physical-unit remainders from UV scale $N_{\mathrm{RG}}$ down to scale $s$: conditional cumulant forcing, irrelevant bilinear/quartic contractions, near/far Combes-Thomas truncation losses, and large-field complement errors.

**Definition 2.1 (Level-only one-step coupled supplier contract `Hypothesis H_step` encapsulating `#138`, `#141`, `#143`, `cliff40-15`, and `cliff40-16`).** Fix an exponent $p_* = 1 + \eta_* > 1$ -- concretely $\eta_* := \frac{77}{250}$ so $p_* = \frac{327}{250} = 1.308 > 1$ matching the post-two-loop fractional remainder exponent (or $p_* = 2$, $\eta_* = 1$ when full two-loop lattice matching is subtracted; the sub-leading `cliff40-01` Eq. (11) Combes-Thomas exponent $p_{\mathrm{CT}} := \frac{11}{10} = 1 + \frac{1}{10}$ is tracked explicitly alongside $p_*$) -- together with level-only constants (independent of $N_{\mathrm{RG}}$, $s$, and torus side $n_{s,m} \ge 4$):
- Contraction and expansion factors:
  \[
  a_* := \frac{12}{5} > 1 \quad\Bigl(\text{so } a_*^{-1} = \frac{5}{12} < \frac{1}{2}\Bigr),
  \qquad
  \theta_{\mathrm{op}} := \frac{3}{5} \in \bigl(3^{-1/2}, 1\bigr),
  \qquad
  \theta_{\mathrm{act}} := \frac{1}{3} \in (0, 1).
  \tag{7}
  \]
- Fixed deterministic level-only real reference coefficients $(\omega_s, a_s, c_s)_{s \ge 0}$ **independent of the trial trajectory $(b, z, \mu)$ and of $N_{\mathrm{RG}}$**, satisfying $a_s \ge a_* = \frac{12}{5}$ and $|c_s| \le C_c\,\hat{b}_{s+1}^{-1}$, which define the deterministic wave and mass centers:
  \[
  \bar{z}_0 := 0,
  \qquad
  \bar{z}_{s+1} := \bar{z}_s + \omega_s,
  \qquad
  \bar{\mu}_0 := 0,
  \qquad
  \bar{\mu}_s := -\sum_{j=0}^{s-1} A_{j:s}^{-1}\,c_j
  \quad \Bigl(A_{j:s}^{-1} := \prod_{u=j}^{s-1} a_u^{-1} \le \bigl(\tfrac{5}{12}\bigr)^{s-j}\Bigr),
  \]
  solving $\bar{\mu}_s = a_s\,\bar{\mu}_{s+1} + c_s$ identically for all $s \ge 0$.
- Reference gap and reserve floors: $\gamma_{\mathrm{ref}} := \gamma_{\mathrm{free}}(3, 3) = \frac{1}{2916} > 0$ (`[C03]` Section 3 Eq. (15), with $\gamma_0 = \frac{1}{54} > \gamma_{\mathrm{ref}}$ at $j = 0$ from `[C03]` Eq. (16)), $\delta^{\mathrm{op}}_* := \frac{1}{4}\gamma_{\mathrm{ref}}$, $\gamma_* := \frac{1}{2}\gamma_{\mathrm{ref}} > 0$, $h_{\mathrm{UV}} := 2 h_* > 0$, $\widehat{r}_{\mathrm{src}, \mathrm{UV}} := 2 \widehat{r}_{\mathrm{src}, *} > 0$, mass box radius $r_\mu \in \bigl(0,\, \min\{2^{-24},\, \frac{\gamma_{\mathrm{ref}}}{14},\, \frac{(1 - \theta_{\mathrm{op}})\delta^{\mathrm{op}}_*}{2 C_{\mathrm{op},\mu}}\}\bigr]$ (e.g. $r_\mu = 2^{-24}$ for $C_{\mathrm{op},\mu} = 2$, ensuring $\frac{7}{4} r_\mu \le \min\{2^{-22},\, \frac{\gamma_{\mathrm{ref}}}{8},\, \delta^{\mathrm{op}}_*\}$), coupling/wave box radii $r_b := \frac{1}{2}$, $r_z := \frac{1}{4}$, and positive level-only constants $C_b, C_z, C_c, C_\mu, C_{\mathrm{op}}, C_{\mathrm{op},\mu}, C_{\mathrm{link}}, C_{\mathrm{act}}, C_{\mathrm{jet}}, C_{\mathrm{src}}, C_{\mathrm{irr}}, C_{\mathrm{CT}}, C_{\mathrm{lf}}, c_{\mathrm{lf}} > 0$.

Define the **Admitted State Box $\mathcal{B}_s(\beta_{\mathrm{ref}})$** at scale $s \in \{0, \dots, N_{\mathrm{RG}}\}$ by the simultaneous conditions:
\[
\begin{aligned}
\text{(B1)}&\quad |b_s - \bar{b}_s| \le r_b \quad\text{and}\quad \frac{3}{4}\hat{b}_s \le b_s \le \frac{5}{4}\hat{b}_s, \\
\text{(B2)}&\quad |z_s - \bar{z}_s| \le r_z \quad\text{and}\quad |\zeta_s - 1| \le 2^{-17}\;\Bigl(\text{so }\zeta_s \in \Bigl[\frac{3}{4},\, \frac{5}{4}\Bigr] \subset \Bigl[\frac{1}{2},\, 2\Bigr]\Bigr), \\
\text{(B3)}&\quad |\mu_s| \le r_\mu \le \min\Bigl\{2^{-24},\, \frac{\gamma_{\mathrm{ref}}}{14},\, \frac{(1 - \theta_{\mathrm{op}})\delta^{\mathrm{op}}_*}{2 C_{\mathrm{op},\mu}}\Bigr\}, \\
\text{(B4)}&\quad \delta^{\mathrm{op}}_s \le \delta^{\mathrm{op}}_* \quad\text{and}\quad \gamma_s \ge \gamma_* = \frac{1}{2}\gamma_{\mathrm{ref}} > 0, \\
\text{(B5)}&\quad 0 \le \varepsilon_s \le \varepsilon_*(\beta_{\mathrm{ref}}) := \frac{C_{\mathrm{act}}}{1 - \theta_{\mathrm{act}}}\,\beta_{\mathrm{ref}}^{-p_*}, \\
\text{(B6)}&\quad h_* \le h_s \le h_{\mathrm{UV}}, \\
\text{(B7)}&\quad r_s = c_{\mathrm{sf}}\,\hat{b}_s^{-1/2}\,(\log \hat{b}_s)^2 \le \min\bigl\{\varepsilon_{\mathrm{tube},*},\, \frac{\gamma_{\mathrm{ref}}}{8 C_{\mathrm{link}}}\bigr\}, \\
\text{(B8)}&\quad \widehat{r}_{\mathrm{src}, *} \le \widehat{r}_{\mathrm{src}, s} \le \widehat{r}_{\mathrm{src}, \mathrm{UV}}.
\end{aligned}
\tag{8}
\]
For three-knob trajectory shooting across $0 \le t \le N_{\mathrm{RG}}$ centered at $\bar{p} := (\bar{b}_t, \bar{z}_t, \bar{\mu}_t)_{0 \le t \le N_{\mathrm{RG}}}$ under the weighted $\ell^\infty$ norm $\|p\|_{\mathcal{U}} := \max_{0 \le t \le N_{\mathrm{RG}}} \max\{|b_t|/r_b,\, |z_t|/r_z,\, |\mu_t|/(r_\mu/2)\}$, define the real unit shooting box and its outer $3\times$ complex polydisc:
\[
\begin{aligned}
\mathcal{U}_{N_{\mathrm{RG}}} &:= \bigl\{p \in \mathbb{R}^{3(N_{\mathrm{RG}}+1)} : \|p - \bar{p}\|_{\mathcal{U}} \le 1\bigr\}
= \Bigl\{|b_t - \bar{b}_t| \le r_b,\; |z_t - \bar{z}_t| \le r_z,\; |\mu_t - \bar{\mu}_t| \le \frac{r_\mu}{2}\Bigr\}, \\
\mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}} &:= \bigl\{p \in \mathbb{C}^{3(N_{\mathrm{RG}}+1)} : \|p - \bar{p}\|_{\mathcal{U}} \le 3\bigr\}
= \Bigl\{|b_t - \bar{b}_t| \le 3 r_b,\; |z_t - \bar{z}_t| \le 3 r_z,\; |\mu_t - \bar{\mu}_t| \le \frac{3}{2} r_\mu\Bigr\}.
\end{aligned}
\]

We say the coupled RG family satisfies **`Hypothesis H_step`** if:
1. **Bare UV initialization ($s = N_{\mathrm{RG}}$):** For any bare parameters $(b_{N_{\mathrm{RG}}}, z_{N_{\mathrm{RG}}}, \mu_{N_{\mathrm{RG}}})$ satisfying (B1)--(B3) at $s = N_{\mathrm{RG}}$, the microscopic Wilson-Majorana law in the normalized $\chi_{N_{\mathrm{RG}}}$ chart has $D_{N_{\mathrm{RG}}}(V) = D_W(\mu_{N_{\mathrm{RG}}}; V)$, $\zeta_{N_{\mathrm{RG}}} = 1$, $\varepsilon_{N_{\mathrm{RG}}} = 0$, $h_{N_{\mathrm{RG}}} = h_{\mathrm{UV}} = 2 h_*$, $\widehat{r}_{\mathrm{src}, N_{\mathrm{RG}}} = \widehat{r}_{\mathrm{src}, \mathrm{UV}} = 2 \widehat{r}_{\mathrm{src}, *}$, $\mathcal{R}_{\mathrm{phys}, N_{\mathrm{RG}}} = (0, 0, 0, 0)$, and initial $0$-step reference deviation $\delta^{\mathrm{op}}_{N_{\mathrm{RG}}} = \|D_W(\mu_{N_{\mathrm{RG}}}; V) - D_W(0; V)\|_{\mathrm{op}} = |\mu_{N_{\mathrm{RG}}}| \le r_\mu \le \delta^{\mathrm{op}}_*$ with $\gamma_{N_{\mathrm{RG}}} \ge \gamma_{\mathrm{ref}} - \delta^{\mathrm{op}}_{N_{\mathrm{RG}}} - C_{\mathrm{link}} r_{N_{\mathrm{RG}}} - |\mu_{N_{\mathrm{RG}}}|$ (`[C01]`, `[C03]` Eqs. (16) & (20), `[C05]` Section 3).
2. **One-step downward RG transition ($s + 1 \to s$, $0 \le s < N_{\mathrm{RG}}$) and outer $3\times$ polydisc holomorphy:** Whenever a real finer state $\mathcal{S}_{s+1}$ lies in $\mathcal{B}_{s+1}(\beta_{\mathrm{ref}})$, the blocked coarse density at scale $s$ is well-defined (`Run.Carried.eqn` in `Target/Tower.lean:114`), maintains $|\zeta_s - 1| \le 2^{-17}$, and obeys:
   \[
   \begin{aligned}
   b_s &= b_{s+1} - \Bigl(s_{\mathrm{SYM}}\log 3 + \frac{s_{2,\mathrm{SYM}}\log 3}{\hat{b}_s}\Bigr) - \Delta_s,
   &\qquad |\Delta_s| &\le C_b\,\hat{b}_{s+1}^{-p_*}, \\
   z_s &= z_{s+1} - \omega_s - \Xi_s,
   &\qquad |\Xi_s| &\le C_z\,\hat{b}_{s+1}^{-p_*}, \\
   \mu_s &= a_s\,\mu_{s+1} + c_s + \Gamma_s,
   &\qquad a_s &\ge a_* = \frac{12}{5},\quad |c_s| \le C_c\,\hat{b}_{s+1}^{-1},\quad |\Gamma_s| \le C_\mu\,\hat{b}_{s+1}^{-1}, \\
   \delta^{\mathrm{op}}_s &\le \theta_{\mathrm{op}}\,\delta^{\mathrm{op}}_{s+1} + C_{\mathrm{op}}\,\hat{b}_{s+1}^{-1/2} + C_{\mathrm{op},\mu}\,|\mu_{s+1}|,
   &\qquad \gamma_s &\ge \gamma_{\mathrm{ref}} - \delta^{\mathrm{op}}_s - C_{\mathrm{link}}\,r_s - |\mu_s|, \\
   \varepsilon_s &\le \theta_{\mathrm{act}}\,\varepsilon_{s+1} + F^{\mathrm{act}}_{s+1},
   &\qquad 0 \le F^{\mathrm{act}}_{s+1} &\le C_{\mathrm{act}}\,\hat{b}_{s+1}^{-p_*}, \\
   h_s &\ge h_{s+1} - \ell^{\mathrm{jet}}_{s+1},
   &\qquad 0 \le \ell^{\mathrm{jet}}_{s+1} &\le C_{\mathrm{jet}}\,\hat{b}_{s+1}^{-p_*}, \\
   \widehat{r}_{\mathrm{src}, s} &\ge \frac{\widehat{r}_{\mathrm{src}, s+1}}{1 + \delta^{\mathrm{src}}_{s+1}},
   &\qquad 0 \le \delta^{\mathrm{src}}_{s+1} &\le C_{\mathrm{src}}\,\hat{b}_{s+1}^{-p_*};
   \end{aligned}
   \tag{9}
   \]
   (where $+C_{\mathrm{op},\mu}|\mu_{s+1}|$ in (9) absorbs both the first-step $j = 0 \to 1$ free massive Wilson shift relative to $D^{(0)}_0 = D_W(0; V)$ and all $j \ge 1$ nonlinear Schur cross-terms $O(3^{-j}|\mu_{s+1}|)$ of the additive reference $D^{(0)}_{j;\,\mu, \zeta}$); moreover, for $\beta_{\mathrm{ref}} \ge 64$ and $|\bar{\mu}_t| \le \frac{1}{4} r_\mu$, the step remainders $(\Delta_s, \Xi_s, \Gamma_s)$ extend to **real-on-real holomorphic functions** of the complex finer tail $(b_t, z_t, \mu_t)_{s+1 \le t \le N_{\mathrm{RG}}}$ across the entire outer $3\times$ complex polydisc $\mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$ (on which $\frac{3}{4}\hat{b}_t \le \operatorname{Re} b_t \le |b_t| \le \frac{5}{4}\hat{b}_t$ and $|\mu_t| \le |\bar{\mu}_t| + \frac{3}{2} r_\mu \le \frac{7}{4} r_\mu \le \min\{2^{-22}, \frac{\gamma_{\mathrm{ref}}}{8}, \delta^{\mathrm{op}}_*\}$), satisfying $|\Delta_s(p)| \le C_b\,\hat{b}_{s+1}^{-p_*}$, $|\Xi_s(p)| \le C_z\,\hat{b}_{s+1}^{-p_*}$, and $|\Gamma_s(p)| \le C_\mu\,\hat{b}_{s+1}^{-1}$ for all $p \in \mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$.
   The step-wise physical-unit remainder increments satisfy
   \[
   \begin{aligned}
   \Delta \mathcal{R}^{\mathrm{force}}_{s+1} &\le F^{\mathrm{act}}_{s+1} \le C_{\mathrm{act}}\,\hat{b}_{s+1}^{-p_*},
   &\qquad
   \Delta \mathcal{R}^{\mathrm{irr}}_{s+1} &\le C_{\mathrm{irr}}\,3^{-s/2}\,\hat{b}_{s+1}^{-1}, \\
   \Delta \mathcal{R}^{\mathrm{CT}}_{s+1} &\le C_{\mathrm{CT}}\,\hat{b}_{s+1}^{-11/10},
   &\qquad
   \Delta \mathcal{R}^{\mathrm{lf}}_{s+1} &\le C_{\mathrm{lf}}\,e^{-c_{\mathrm{lf}} b_{s+1}}.
   \end{aligned}
   \tag{10}
   \]
   Here the factor $3^{-s/2}$ (with IR height $s$) in $\Delta \mathcal{R}^{\mathrm{irr}}_{s+1}$ arises because an irrelevant dimension-$\ge 5$ bilinear or quartic remainder generated during the single transition $s + 1 \to s$ at amplitude $O(\hat{b}_{s+1}^{-1})$ in scale-$s$ lattice units subsequently undergoes $s$ remaining ratio-$3$ downward RG contractions from height $s$ down to the physical reference scale $s = 0$, acquiring the spatial contraction factor $O(3^{-s/2})$ in fixed physical units by `[C05]` Theorem 4.1(2) Eq. (24).
   Finally, for any physical gluino test source $f_{\mathrm{phys}} \in \mathcal{H}_0$, `[PhysBlock]` Section 5 (`Y(3^{-(s+1)/2}(Q_{s+1}\cdots Q_1)^{\mathsf T}\eta_0)` with coisometries $Q_u Q_u^{\mathsf T} = I$) fixes the pulled-back scale-$(s+1)$ source norm $\|\eta_{s+1}\|_2^2 = 3^{-(s+1)}\|f_{\mathrm{phys}}\|_{\mathcal{H}_0}^2$; since $\operatorname{Re} M_{s+1} \ge \gamma_{s+1} I$ implies $\|M_{s+1}^{-1}\|_{\mathrm{op}} \le \gamma_{s+1}^{-1}$ (with $\|C^{-1}\|_{\mathrm{op}} = 1$ and fast-fluctuation source shift $\|\tilde{\eta}_{s+1}\|_2 \le 2\|\eta_{s+1}\|_2$), Cauchy-Schwarz on the pure-fast Gaussian completion $\frac{1}{2}\tilde{\eta}_{s+1}^{\mathsf T}(C M_{s+1})^{-1}\tilde{\eta}_{s+1}$ proves unconditionally that the single-step pure-fast contact increment in fixed physical units obeys
   \[
   \Delta \mathcal{F}^{\mathrm{contact}}_{s+1}(f_{\mathrm{phys}})
   \le \frac{1}{2}\,\|M_{s+1}^{-1}\|_{\mathrm{op}}\,\|\tilde{\eta}_{s+1}\|_2^2
   \le \frac{2}{\gamma_{s+1}}\,3^{-(s+1)}\,\|f_{\mathrm{phys}}\|_{\mathcal{H}_0}^2.
   \]

### 2.2 Elementary telescoping majorant lemma

**Lemma 2.1 (Closed-form convergent majorants independent of UV depth $N_{\mathrm{RG}}$).** Let $s_1 := s_{\mathrm{SYM}}\log 3 = \frac{3\log 3}{\pi^2} > 0$, $\beta_{\mathrm{ref}} > 0$, and $B_0 := \beta_{\mathrm{ref}} / s_1 > 0$, so $\hat{b}_s = s_1(B_0 + s)$.
1. *(Fractional and integer inverse-power sums):* For every real exponent $p = 1 + \eta > 1$ ($\eta > 0$) and every $N_{\mathrm{RG}} \ge 1$,
   \[
   \sum_{s=1}^{N_{\mathrm{RG}}} \hat{b}_s^{-(1+\eta)}
   = s_1^{-(1+\eta)} \sum_{s=1}^{N_{\mathrm{RG}}} (B_0 + s)^{-(1+\eta)}
   \le \frac{s_1^{-(1+\eta)}}{\eta\,B_0^\eta}
   = \frac{1}{\eta\,s_1\,\beta_{\mathrm{ref}}^\eta}
   =: \mathcal{M}_{\mathrm{pow}}(\eta; \beta_{\mathrm{ref}}).
   \tag{11}
   \]
   In particular, for $p = 2$ ($\eta = 1$), $(B_0 + s)^{-2} \le \frac{1}{(B_0 + s - 1)(B_0 + s)} = \frac{1}{B_0 + s - 1} - \frac{1}{B_0 + s}$ telescopes algebraically to $\sum_{s=1}^{N_{\mathrm{RG}}} \hat{b}_s^{-2} \le \frac{1}{s_1^2}\bigl(\frac{1}{B_0} - \frac{1}{B_0 + N_{\mathrm{RG}}}\bigr) < \frac{1}{s_1 \beta_{\mathrm{ref}}}$; for $p_* = \frac{327}{250}$ ($\eta_* = \frac{77}{250}$), $\sum_{s=1}^{N_{\mathrm{RG}}} \hat{b}_s^{-327/250} \le \frac{250}{77 s_1}\,\beta_{\mathrm{ref}}^{-77/250}$; and for $p_{\mathrm{CT}} = \frac{11}{10}$ ($\eta = \frac{1}{10}$), $\sum_{s=1}^{N_{\mathrm{RG}}} \hat{b}_s^{-11/10} \le \frac{10}{s_1}\,\beta_{\mathrm{ref}}^{-1/10}$.
2. *(Contracting linear recurrence sum):* If $0 \le \theta < 1$, $x_{N_{\mathrm{RG}}} \ge 0$, and $0 \le x_s \le \theta x_{s+1} + f_{s+1}$ for all $0 \le s < N_{\mathrm{RG}}$ with $f_{s+1} \ge 0$, then
   \[
   \sum_{s=0}^{N_{\mathrm{RG}}} x_s
   \le \frac{x_{N_{\mathrm{RG}}} + \sum_{s=1}^{N_{\mathrm{RG}}} f_s}{1 - \theta},
   \qquad
   \max_{0 \le s \le N_{\mathrm{RG}}} x_s
   \le \max\Bigl\{x_{N_{\mathrm{RG}}},\; \frac{\max_{1 \le s \le N_{\mathrm{RG}}} f_s}{1 - \theta}\Bigr\}.
   \tag{12}
   \]
3. *(Irrelevant geometric series and pure-fast source contact sum):* Since $3 > \frac{25}{9}$, $3^{-1/2} < \frac{3}{5}$, so for all $N_{\mathrm{RG}} \ge 0$,
   \[
   \sum_{s=0}^{N_{\mathrm{RG}}} 3^{-s/2}
   < \sum_{s=0}^{N_{\mathrm{RG}}} \Bigl(\frac{3}{5}\Bigr)^s
   = \frac{5}{2}\Bigl(1 - \bigl(\tfrac{3}{5}\bigr)^{N_{\mathrm{RG}}+1}\Bigr)
   < \frac{5}{2},
   \qquad
   \sum_{s=0}^{N_{\mathrm{RG}}-1} 3^{-(s+1)}
   = \frac{1 - 3^{-N_{\mathrm{RG}}}}{2}
   < \frac{1}{2}.
   \tag{13}
   \]

*Proof.*
**(1)** For $x > 0$ and $\eta > 0$, convexity of $t \mapsto t^{-(1+\eta)}$ on $[B_0 + s - 1, B_0 + s]$ gives $(B_0 + s)^{-(1+\eta)} \le \int_{B_0 + s - 1}^{B_0 + s} t^{-(1+\eta)}\,\mathrm{d}t = \frac{1}{\eta}\bigl((B_0 + s - 1)^{-\eta} - (B_0 + s)^{-\eta}\bigr)$. Summing $s = 1, \dots, N_{\mathrm{RG}}$ telescopes to $\frac{1}{\eta}(B_0^{-\eta} - (B_0 + N_{\mathrm{RG}})^{-\eta}) \le \frac{1}{\eta} B_0^{-\eta}$, and multiplying by $s_1^{-(1+\eta)}$ with $s_1^\eta B_0^\eta = \beta_{\mathrm{ref}}^\eta$ gives (11).
**(2)** Summing $x_s \le \theta x_{s+1} + f_{s+1}$ over $0 \le s \le N_{\mathrm{RG}} - 1$ and adding $x_{N_{\mathrm{RG}}}$ yields $\sum_{s=0}^{N_{\mathrm{RG}}} x_s \le x_{N_{\mathrm{RG}}} + \theta \sum_{s=1}^{N_{\mathrm{RG}}} x_s + \sum_{s=1}^{N_{\mathrm{RG}}} f_s \le x_{N_{\mathrm{RG}}} + \theta \sum_{s=0}^{N_{\mathrm{RG}}} x_s + \sum_{s=1}^{N_{\mathrm{RG}}} f_s$; rearranging $(1 - \theta)\sum_{s=0}^{N_{\mathrm{RG}}} x_s$ gives the sum bound, and downward induction from $s = N_{\mathrm{RG}}$ gives the maximum bound.
**(3)** Squaring $(5/3)^2 = 25/9 < 3$ gives $3^{-1/2} < 3/5$, and standard finite geometric summation gives both identities in (13). $\square$

### 2.3 Statement and proof of Theorem 1

**Theorem 1 (All-depth calendar induction, three-knob backward shooting, and physical-unit summability).** Assume `Hypothesis H_step` (Definition 2.1), and define $\beta_{\mathrm{ent}} \ge 64$ explicitly as the maximum of:
\[
\begin{aligned}
&64,\quad
\Bigl(\frac{4 C_b}{\eta_* s_1 r_b}\Bigr)^{1/\eta_*},\quad
\Bigl(\frac{4 C_z}{\eta_* s_1 r_z}\Bigr)^{1/\eta_*},\quad
\frac{96\bigl(C_c + C_\mu\bigr)}{7 r_\mu},\quad
\Bigl(\frac{2 C_{\mathrm{op}}}{(1 - \theta_{\mathrm{op}})\delta^{\mathrm{op}}_*}\Bigr)^2,\quad
\Bigl(\frac{2 C_{\mathrm{jet}}}{\eta_* s_1 h_*}\Bigr)^{1/\eta_*}, \\
&\Bigl(\frac{C_{\mathrm{src}}}{\eta_* s_1 \log 2}\Bigr)^{1/\eta_*},\quad
\text{and}\quad
\beta_{\mathrm{collar}} \ge 64 \text{ such that } c_{\mathrm{sf}}\beta_{\mathrm{collar}}^{-1/2}(\log \beta_{\mathrm{collar}})^2 \le \min\Bigl\{\varepsilon_{\mathrm{tube},*},\, \frac{\gamma_{\mathrm{ref}}}{8 C_{\mathrm{link}}},\, \frac{\gamma_{\mathrm{ref}}}{8}\Bigr\}\text{ (with } r_\mu \le \min\Bigl\{2^{-24},\, \frac{\gamma_{\mathrm{ref}}}{14},\, \frac{(1 - \theta_{\mathrm{op}})\delta^{\mathrm{op}}_*}{2 C_{\mathrm{op},\mu}}\Bigr\}\text{)}.
\end{aligned}
\tag{14}
\]
Then for **every** $\beta_{\mathrm{ref}} \ge \beta_{\mathrm{ent}}$, for **every** physical period $p_m = R_m a_{\mathrm{phys}}$, **every** UV cutoff depth $N_{\mathrm{RG}} \ge 1$, and **every** IR reference displacement $(e_b, e_z, e_\mu)$ satisfying
\[
|e_b| \le \frac{r_b}{8},
\qquad
|e_z| \le \frac{r_z}{8},
\qquad
|e_\mu| \le \frac{r_\mu}{8}:
\tag{15}
\]

1. **Unique all-depth three-knob fixed point on one history (`C16` / `MirrorW`):** Recall $\bar{z}_0 = 0$, $\bar{z}_{s+1} = \bar{z}_s + \omega_s$, and $\bar{\mu}_0 = 0$, $\bar{\mu}_s = -\sum_{j=0}^{s-1} A_{j:s}^{-1} c_j$ ($A_{j:s}^{-1} = \prod_{u=j}^{s-1} a_u^{-1} \le (\frac{5}{12})^{s-j}$, solving $\bar{\mu}_s = a_s \bar{\mu}_{s+1} + c_s$ identically for all $0 \le s < N_{\mathrm{RG}}$), which satisfies $|\bar{\mu}_s| \le \frac{5 C_c}{7 \beta_{\mathrm{ref}}} \le \frac{5}{96} r_\mu < \frac{r_\mu}{4}$. Then the coupled shooting operator $\mathcal{T}_{N_{\mathrm{RG}}}$ defined for $p = (b_t, z_t, \mu_t)_{0 \le t \le N_{\mathrm{RG}}}$ by
   \[
   b_s^{\mathrm{out}}(p) = \bar{b}_s + e_b + \sum_{j=0}^{s-1} \Delta_j(p),
   \qquad
   z_s^{\mathrm{out}}(p) = \bar{z}_s + e_z + \sum_{j=0}^{s-1} \Xi_j(p),
   \qquad
   \mu_s^{\mathrm{out}}(p) = \bar{\mu}_s + A_{0:s}^{-1} e_\mu - \sum_{j=0}^{s-1} A_{j:s}^{-1} \Gamma_j(p)
   \tag{16}
   \]
   maps the real unit scaled box $\mathcal{U}_{N_{\mathrm{RG}}} = \{\|p - \bar{p}\|_{\mathcal{U}} \le 1\}$ into its $\frac{1}{2}$-interior as a strict contraction with **depth-independent Lipschitz constant $Q \le \frac{1}{4}$**, admitting a unique real fixed point $(b^*_s, z^*_s, \mu^*_s)_{0 \le s \le N_{\mathrm{RG}}}$ solving (9) with exact IR terminal values $(b^*_0, z^*_0, \mu^*_0 - \bar{\mu}_0) = (\beta_{\mathrm{ref}} + e_b,\, \bar{z}_0 + e_z,\, e_\mu)$.

2. **All-depth invariance of all nine state components (`C17` Clauses 1--2):** Along the downward RG run $s = N_{\mathrm{RG}} \to N_{\mathrm{RG}} - 1 \to \dots \to 0$ seeded at $(b^*_{N_{\mathrm{RG}}}, z^*_{N_{\mathrm{RG}}}, \mu^*_{N_{\mathrm{RG}}})$, **every** intermediate state $\mathcal{S}_s$ ($0 \le s \le N_{\mathrm{RG}}$) belongs to the admitted state box $\mathcal{B}_s(\beta_{\mathrm{ref}})$ (8) with constants completely independent of $N_{\mathrm{RG}}$. Moreover, the coupling sequence satisfies both uniform two-loop-centered boundedness $|b^*_s - \bar{b}_s| \le \frac{3}{8} r_b = \frac{3}{16}$ and November's asymptotic slope law (`Sequence.Slope` in `Target/Tower.lean:188`):
   \[
   \lim_{s \to \infty}\; \sup_{N_{\mathrm{RG}} \ge s,\; m \ge 0}
   \Bigl|\frac{b^*_s}{s\log 3} - \frac{3}{\pi^2}\Bigr| = 0.
   \tag{17}
   \]

3. **Explicit convergent majorants in fixed physical units (`C17` Clause 3):** At the physical reference scale $s = 0$ (spacing $a_0 = a_{\mathrm{phys}}$), the accumulated polymer activity sum and all four physical-unit remainder channels satisfy the explicit $N_{\mathrm{RG}}$-independent upper bounds:
   \[
   \boxed{
   \begin{aligned}
   \sum_{s=0}^{N_{\mathrm{RG}}} \varepsilon_s
   &\le \frac{C_{\mathrm{act}}}{(1 - \theta_{\mathrm{act}})\,\eta_* s_1}\,\beta_{\mathrm{ref}}^{-\eta_*}
   = \frac{375\,C_{\mathrm{act}}}{77\,s_1}\,\beta_{\mathrm{ref}}^{-77/250}, \\
   \mathcal{R}^{\mathrm{force}}_0(N_{\mathrm{RG}})
   &= \sum_{s=1}^{N_{\mathrm{RG}}} \Delta \mathcal{R}^{\mathrm{force}}_s
   \le \frac{250\,C_{\mathrm{act}}}{77\,s_1}\,\beta_{\mathrm{ref}}^{-77/250}, \\
   \mathcal{R}^{\mathrm{irr}}_0(N_{\mathrm{RG}})
   &= \sum_{s=1}^{N_{\mathrm{RG}}} \Delta \mathcal{R}^{\mathrm{irr}}_s
   \le \frac{5\,C_{\mathrm{irr}}}{2\,\beta_{\mathrm{ref}}}, \\
   \mathcal{R}^{\mathrm{CT}}_0(N_{\mathrm{RG}})
   &= \sum_{s=1}^{N_{\mathrm{RG}}} \Delta \mathcal{R}^{\mathrm{CT}}_s
   \le \frac{10\,C_{\mathrm{CT}}}{s_1}\,\beta_{\mathrm{ref}}^{-1/10}, \\
   \mathcal{R}^{\mathrm{lf}}_0(N_{\mathrm{RG}})
   &= \sum_{s=1}^{N_{\mathrm{RG}}} \Delta \mathcal{R}^{\mathrm{lf}}_s
   \le \frac{C_{\mathrm{lf}}\,e^{-\frac{3}{4} c_{\mathrm{lf}} \beta_{\mathrm{ref}}}}{1 - e^{-\frac{3}{4} c_{\mathrm{lf}} s_1}}, \\
   \mathcal{F}^{\mathrm{contact}}_0(N_{\mathrm{RG}}; f_{\mathrm{phys}})
   &= \sum_{s=0}^{N_{\mathrm{RG}}-1} \Delta \mathcal{F}^{\mathrm{contact}}_{s+1}(f_{\mathrm{phys}})
   \le \frac{1}{\gamma_*}\,\|f_{\mathrm{phys}}\|_{\mathcal{H}_0}^2.
   \end{aligned}
   }
   \tag{18}
   \]

*Proof.*
**(1) & (2) Simultaneous shooting contraction and downward box invariance.** Fix $\beta_{\mathrm{ref}} \ge \beta_{\mathrm{ent}} \ge 64$. First verify the domain enclosures on both $\mathcal{U}_{N_{\mathrm{RG}}}$ and the outer $3\times$ complex polydisc $\mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$. Since $\beta_{\mathrm{ref}} \ge \frac{96(C_c + C_\mu)}{7 r_\mu}$, the deterministic mass center obeys $|\bar{\mu}_t| \le \sum_{j=0}^{t-1} (\frac{5}{12})^{t-j} C_c \beta_{\mathrm{ref}}^{-1} < \frac{5 C_c}{7 \beta_{\mathrm{ref}}} \le \frac{5}{96} r_\mu < \frac{r_\mu}{4}$. Hence on $\mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$ (`|b_t - \bar{b}_t| \le 3 r_b = \frac{3}{2}`, $|\mu_t - \bar{\mu}_t| \le \frac{3}{2} r_\mu$), every $0 \le t \le N_{\mathrm{RG}}$ satisfies
\[
\operatorname{Re} b_t \ge \bar{b}_t - \frac{3}{2} \ge \hat{b}_t - \frac{3}{2} \ge \frac{3}{4}\hat{b}_t,
\qquad
|b_t| \le \bar{b}_t + \frac{3}{2} \le \hat{b}_t + \frac{1}{\pi^2}\Bigl(\frac{1}{B_0} + \log\Bigl(1 + \frac{t}{B_0}\Bigr)\Bigr) + \frac{3}{2} \le \frac{5}{4}\hat{b}_t,
\tag{19}
\]
since $\frac{s_1}{64\pi^2} + \frac{3}{2} < 1.51 < 16 = \frac{64}{4}$ and $\frac{\mathrm{d}}{\mathrm{d}t}\bigl[\frac{1}{\pi^2}\log(1 + t/B_0)\bigr] = \frac{s_1}{\pi^2(\beta_{\mathrm{ref}} + s_1 t)} < \frac{s_1}{4}$; meanwhile $|\mu_t| \le |\bar{\mu}_t| + \frac{3}{2} r_\mu \le \frac{7}{4} r_\mu \le \min\{2^{-22},\, \frac{\gamma_{\mathrm{ref}}}{8},\, \delta^{\mathrm{op}}_*\}$. Restricting to any real trajectory $p = (b_s, z_s, \mu_s)_{0 \le s \le N_{\mathrm{RG}}} \in \mathcal{U}_{N_{\mathrm{RG}}}$ (`|b_s - \bar{b}_s| \le r_b`, $|z_s - \bar{z}_s| \le r_z$, $|\mu_s - \bar{\mu}_s| \le \frac{r_\mu}{2}$) gives $\frac{3}{4}\hat{b}_s \le b_s \le \frac{5}{4}\hat{b}_s$ and $|\mu_s| \le \frac{r_\mu}{4} + \frac{r_\mu}{2} = \frac{3}{4} r_\mu \le r_\mu < \frac{\gamma_{\mathrm{ref}}}{8}$.

Next, prove the self-contained Banach contraction of $\mathcal{T}_{N_{\mathrm{RG}}}$ on $(\mathcal{U}_{N_{\mathrm{RG}}}, \|\cdot\|_{\mathcal{U}})$. Decompose $\mathcal{T}_{N_{\mathrm{RG}}}(p) = \bar{p} + \mathcal{E}_{\mathrm{IR}}(e) + \mathcal{N}_{N_{\mathrm{RG}}}(p)$, where $\mathcal{E}_{\mathrm{IR}}(e)_s := (e_b,\, e_z,\, A_{0:s}^{-1} e_\mu)$ is independent of $p$ with $\|\mathcal{E}_{\mathrm{IR}}(e)\|_{\mathcal{U}} \le \max\{\frac{|e_b|}{r_b}, \frac{|e_z|}{r_z}, \frac{|e_\mu|}{r_\mu/2}\} \le \frac{1}{4}$ by (15), and $\mathcal{N}_{N_{\mathrm{RG}}}(p)_s := \bigl(\sum_{j=0}^{s-1}\Delta_j(p),\, \sum_{j=0}^{s-1}\Xi_j(p),\, -\sum_{j=0}^{s-1} A_{j:s}^{-1}\Gamma_j(p)\bigr)$ is real-on-real holomorphic on $\mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$ by `Hypothesis H_step`(2). For **every** $p \in \mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$, Lemma 2.1(1) ($\sum_{j=0}^{s-1}\hat{b}_{j+1}^{-p_*} \le \frac{1}{\eta_* s_1}\beta_{\mathrm{ref}}^{-\eta_*}$), the geometric bound $\sum_{j=0}^{s-1} A_{j:s}^{-1}\hat{b}_{j+1}^{-1} \le \beta_{\mathrm{ref}}^{-1}\sum_{m=0}^{s-1}(\frac{5}{12})^m < \frac{12}{7\beta_{\mathrm{ref}}}$, and the entrance thresholds (14) give
\[
M_{\mathcal{N}} := \sup_{p \in \mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}} \bigl\|\mathcal{N}_{N_{\mathrm{RG}}}(p)\bigr\|_{\mathcal{U}}
\le \max\Bigl\{\frac{C_b}{\eta_* s_1 r_b}\beta_{\mathrm{ref}}^{-\eta_*},\; \frac{C_z}{\eta_* s_1 r_z}\beta_{\mathrm{ref}}^{-\eta_*},\; \frac{24 C_\mu}{7 r_\mu \beta_{\mathrm{ref}}}\Bigr\}
\le \frac{1}{4}.
\tag{20}
\]
On $\mathcal{U}_{N_{\mathrm{RG}}}$, real-on-real holomorphy ensures $\mathcal{T}_{N_{\mathrm{RG}}}(p) \in \mathbb{R}^{3(N_{\mathrm{RG}}+1)}$ with $\|\mathcal{T}_{N_{\mathrm{RG}}}(p) - \bar{p}\|_{\mathcal{U}} \le \frac{1}{4} + \frac{1}{4} = \frac{1}{2} \le 1$ (and $|b_s^{\mathrm{out}}(p) - \bar{b}_s| \le \frac{1}{8} r_b + \frac{1}{4} r_b = \frac{3}{8} r_b$). To bound the Lipschitz constant on $\mathcal{U}_{N_{\mathrm{RG}}}$ without external lemmas, take any two distinct points $p^{(0)}, p^{(1)} \in \mathcal{U}_{N_{\mathrm{RG}}}$, set $v := (p^{(1)} - p^{(0)}) / \|p^{(1)} - p^{(0)}\|_{\mathcal{U}}$ (`\|v\|_{\mathcal{U}} = 1`), and for any $t \in [0, 1]$ set $p(t) := (1 - t)p^{(0)} + t p^{(1)} \in \mathcal{U}_{N_{\mathrm{RG}}}$ (at $t = 0$, $\zeta \mapsto p^{(0)} + \zeta(p^{(1)} - p^{(0)})/\|p^{(1)} - p^{(0)}\|_{\mathcal{U}}$). For every $\zeta \in \mathbb{C}$ with $|\zeta| \le 2$, triangle inequality gives $\|(p(t) + \zeta v) - \bar{p}\|_{\mathcal{U}} \le \|p(t) - \bar{p}\|_{\mathcal{U}} + |\zeta|\|v\|_{\mathcal{U}} \le 1 + 2 = 3$, so the closed complex disc $|\zeta| \le 2$ lies inside $\mathcal{U}^{(3)}_{N_{\mathrm{RG}}, \mathbb{C}}$ where $\|\mathcal{N}_{N_{\mathrm{RG}}}(p(t) + \zeta v)\|_{\mathcal{U}} \le M_{\mathcal{N}} \le \frac{1}{4}$. Applying the one-variable Cauchy derivative estimate at $\zeta = 0$ on the circle $|\zeta| = 2$ to each scalar component of $\zeta \mapsto \mathcal{N}_{N_{\mathrm{RG}}}(p(t) + \zeta v)$ gives $\|D\mathcal{N}_{N_{\mathrm{RG}}}(p(t))[v]\|_{\mathcal{U}} \le \frac{1}{2} M_{\mathcal{N}} \le \frac{1}{8} < \frac{1}{4}$. Integrating along $t \in [0, 1]$ yields $\|\mathcal{T}_{N_{\mathrm{RG}}}(p^{(1)}) - \mathcal{T}_{N_{\mathrm{RG}}}(p^{(0)})\|_{\mathcal{U}} \le \|p^{(1)} - p^{(0)}\|_{\mathcal{U}} \int_0^1 \|D\mathcal{N}_{N_{\mathrm{RG}}}(p(t))[v]\|_{\mathcal{U}}\,\mathrm{d}t \le \frac{1}{4}\|p^{(1)} - p^{(0)}\|_{\mathcal{U}}$, i.e., $Q \le \frac{1}{4}$. Banach's contraction mapping theorem on $(\mathcal{U}_{N_{\mathrm{RG}}}, \|\cdot\|_{\mathcal{U}})$ therefore yields a unique real fixed point $p^* = (b^*_s, z^*_s, \mu^*_s)_{0 \le s \le N_{\mathrm{RG}}} \in \mathcal{U}_{N_{\mathrm{RG}}}$; substituting $\bar{b}_{s+1} - \bar{b}_s = s_1 + s_{2,\mathrm{SYM}}\log 3 / \hat{b}_s$, $\bar{z}_{s+1} - \bar{z}_s = \omega_s$, and $\bar{\mu}_s = a_s \bar{\mu}_{s+1} + c_s$ into (16) shows that $p^*$ solves the downward recursions in (9) identically with terminal IR values $(b^*_0, z^*_0, \mu^*_0 - \bar{\mu}_0) = (\beta_{\mathrm{ref}} + e_b, \bar{z}_0 + e_z, e_\mu)$.

Now run downward induction $s = N_{\mathrm{RG}}, N_{\mathrm{RG}} - 1, \dots, 0$ on Components (4)--(8) along the fixed-point trajectory $p^* \in \mathcal{U}_{N_{\mathrm{RG}}}$:
- **Base case $s = N_{\mathrm{RG}}$ ($j = 0$):** By `Hypothesis H_step`(1), $\zeta_{N_{\mathrm{RG}}} = 1$, $\varepsilon_{N_{\mathrm{RG}}} = 0 \le \varepsilon_*(\beta_{\mathrm{ref}})$, $h_{N_{\mathrm{RG}}} = 2 h_* \in [h_*, h_{\mathrm{UV}}]$, $\widehat{r}_{\mathrm{src}, N_{\mathrm{RG}}} = 2\widehat{r}_{\mathrm{src}, *} \in [\widehat{r}_{\mathrm{src}, *}, \widehat{r}_{\mathrm{src}, \mathrm{UV}}]$, and around $D^{(0)}_{0;\,\mu_{N_{\mathrm{RG}}}, 1}(V) = D_W(0; V)$ we have $\delta^{\mathrm{op}}_{N_{\mathrm{RG}}} = \|D_W(\mu^*_{N_{\mathrm{RG}}}; V) - D_W(0; V)\|_{\mathrm{op}} = |\mu^*_{N_{\mathrm{RG}}}| \le r_\mu \le \delta^{\mathrm{op}}_* = \frac{1}{4}\gamma_{\mathrm{ref}}$. Since $\frac{\mathrm{d}}{\mathrm{d}b}\bigl(b^{-1/2}(\log b)^2\bigr) = b^{-3/2}(\log b)\bigl(2 - \frac{1}{2}\log b\bigr) < 0$ for all $b \ge 64 > e^4$, $\hat{b}_s \ge \beta_{\mathrm{ref}} \ge 64$ implies $r_{s+1} \le r_s \le r_0 \le \min\{\varepsilon_{\mathrm{tube},*}, \frac{\gamma_{\mathrm{ref}}}{8 C_{\mathrm{link}}}\}$ for every $s \ge 0$; with $|\mu^*_{N_{\mathrm{RG}}}| \le r_\mu \le \frac{\gamma_{\mathrm{ref}}}{14} < \frac{\gamma_{\mathrm{ref}}}{8}$,
  \[
  \gamma_{N_{\mathrm{RG}}} \ge \gamma_{\mathrm{ref}} - \delta^{\mathrm{op}}_{N_{\mathrm{RG}}} - C_{\mathrm{link}} r_{N_{\mathrm{RG}}} - |\mu^*_{N_{\mathrm{RG}}}|
  \ge \gamma_{\mathrm{ref}} - \frac{1}{4}\gamma_{\mathrm{ref}} - \frac{1}{8}\gamma_{\mathrm{ref}} - \frac{1}{8}\gamma_{\mathrm{ref}}
  = \frac{1}{2}\gamma_{\mathrm{ref}} = \gamma_*.
  \]
- **Inductive step $s + 1 \to s$ ($0 \le s < N_{\mathrm{RG}}$):** Assuming $\mathcal{S}_{s+1} \in \mathcal{B}_{s+1}(\beta_{\mathrm{ref}})$, (9) and (14) give:
  - *Operator deviation & gap (B4):* Since $\hat{b}_{s+1} > \beta_{\mathrm{ref}} \ge \bigl(\frac{2 C_{\mathrm{op}}}{(1 - \theta_{\mathrm{op}})\delta^{\mathrm{op}}_*}\bigr)^2$ and $|\mu^*_{s+1}| \le r_\mu \le \frac{(1 - \theta_{\mathrm{op}})\delta^{\mathrm{op}}_*}{2 C_{\mathrm{op},\mu}}$,
    \[
    \delta^{\mathrm{op}}_s \le \theta_{\mathrm{op}}\delta^{\mathrm{op}}_* + C_{\mathrm{op}} \beta_{\mathrm{ref}}^{-1/2} + C_{\mathrm{op},\mu} r_\mu
    \le \theta_{\mathrm{op}}\delta^{\mathrm{op}}_* + \frac{1 - \theta_{\mathrm{op}}}{2}\delta^{\mathrm{op}}_* + \frac{1 - \theta_{\mathrm{op}}}{2}\delta^{\mathrm{op}}_* = \delta^{\mathrm{op}}_*,
    \qquad
    \gamma_s \ge \gamma_{\mathrm{ref}} - \delta^{\mathrm{op}}_s - C_{\mathrm{link}} r_s - |\mu^*_s| \ge \frac{1}{2}\gamma_{\mathrm{ref}} = \gamma_*.
    \]
  - *Polymer activity norm (B5):* Since $\hat{b}_{s+1}^{-p_*} < \beta_{\mathrm{ref}}^{-p_*}$,
    \[
    \varepsilon_s \le \theta_{\mathrm{act}} \varepsilon_*(\beta_{\mathrm{ref}}) + C_{\mathrm{act}} \beta_{\mathrm{ref}}^{-p_*}
    = \varepsilon_*(\beta_{\mathrm{ref}}).
    \]
  - *Lie-jet derivative reserve (B6):* Telescoping $h_s \ge h_{s+1} - \ell^{\mathrm{jet}}_{s+1}$ from $N_{\mathrm{RG}}$ down to $s$ and applying Lemma 2.1(1) with (14) gives
    \[
    h_s \ge h_{\mathrm{UV}} - \sum_{j=s+1}^{N_{\mathrm{RG}}} C_{\mathrm{jet}} \hat{b}_j^{-p_*}
    \ge 2 h_* - \frac{C_{\mathrm{jet}}}{\eta_* s_1}\,\beta_{\mathrm{ref}}^{-\eta_*}
    \ge 2 h_* - \frac{1}{2} h_* = \frac{3}{2} h_* > h_*.
    \]
  - *Physical source radius (B8):* Using $1 + x \le e^x$ for $x = \delta^{\mathrm{src}}_{j} \ge 0$ (or algebraically $(1 + \delta^{\mathrm{src}}_j)\widehat{r}_{\mathrm{src}, j-1} \ge \widehat{r}_{\mathrm{src}, j} \implies \widehat{r}_{\mathrm{src}, j-1} \ge \widehat{r}_{\mathrm{src}, j} - \widehat{r}_{\mathrm{src}, \mathrm{UV}}\delta^{\mathrm{src}}_j$), telescoping from $N_{\mathrm{RG}}$ down to $s$ and applying Lemma 2.1(1) with (14) gives
    \[
    \widehat{r}_{\mathrm{src}, s}
    \ge \widehat{r}_{\mathrm{src}, \mathrm{UV}} \prod_{j=s+1}^{N_{\mathrm{RG}}} (1 + \delta^{\mathrm{src}}_j)^{-1}
    \ge 2\widehat{r}_{\mathrm{src}, *}\,\exp\Bigl(-\sum_{j=1}^{N_{\mathrm{RG}}} C_{\mathrm{src}} \hat{b}_j^{-p_*}\Bigr)
    \ge 2\widehat{r}_{\mathrm{src}, *}\,\exp(-\log 2)
    = \widehat{r}_{\mathrm{src}, *}.
    \]

Dividing $b^*_s = \hat{b}_s + (\bar{b}_s - \hat{b}_s) + e_b + \sum_{j=0}^{s-1} \Delta_j(p^*)$ by $s\log 3$ and using $|\bar{b}_s - \hat{b}_s| = O(\log(1+s))$ and $|e_b| + \sum_{j=0}^{s-1}|\Delta_j(p^*)| \le \frac{3}{8} r_b = \frac{3}{16}$ yields (17).

**(3) Convergent physical-unit majorants.** Applying Lemma 2.1(1)--(3) directly to (9) and (10) (with $\varepsilon_{N_{\mathrm{RG}}} = 0$, $1 - \theta_{\mathrm{act}} = \frac{2}{3} \implies \frac{250/77}{2/3} = \frac{375}{77}$, $\hat{b}_s^{-1} < \beta_{\mathrm{ref}}^{-1}$, $b_s \ge \frac{3}{4}\hat{b}_s = \frac{3}{4}(\beta_{\mathrm{ref}} + s_1 s)$, and $\gamma_{s+1} \ge \gamma_* \implies \sum_{s=0}^{N_{\mathrm{RG}}-1} \frac{2}{\gamma_*} 3^{-(s+1)} < \frac{2}{\gamma_*}\cdot \frac{1}{2} = \frac{1}{\gamma_*}$) yields all six bounds in (18). $\square$

### 2.4 Remark on general changing odd calendars $L_s = 3^{j_s}$ (`cliff40-01`)

If the constant-stride ratio $L_s \equiv 3$ is replaced by the delayed changing odd calendar $L_s = 3^{j_s}$ of `[C01]` Section 4 (`\log L_{J(s+1)} \ge J(s+1)^2 \delta_{J(s+1)}`), every step of Theorem 1 carries over with $t_s = \sum_{u=0}^{s-1} \log L_u$: the stage entrance thresholds $T_n$ of `[C01]` Eq. (10) are chosen *after* $L_n$ so that at every step in stage $n$ the post-ratio coupling $\hat{b}_s \ge T_n$ already pays all $L_n$-dependent prefactors (`\gamma(L_n)^{-2}`, $d_{B,n}^2$), giving per-step remainder $\le \delta_n \hat{b}_s^{-11/10}$ and cumulative stage error $\sum_s \frac{\log L_s}{J(s+1)^2} = o(t_s)$ (`[05_running]` Section 6). Constant stride $L_s \equiv 3$ has the decisive advantage that $L_s, \gamma_{\mathrm{ref}}, a_*$ are uniform constants across all stages without growing ratio penalties.

---

## 3. Theorem 2: Exact quantifier order across UV cutoffs $N_{\mathrm{RG}}$ and physical periods $p_m$

To connect Theorem 1 to continuum correlation reconstruction (`D01`--`D12`), one must forbid two subtle quantifier reversals:
- **(F1) Tuning parameters per observable:** choosing a different bare mass $m_{N_{\mathrm{RG}}, \mathcal{O}}$ for each test observable $\mathcal{O}$ destroys linearity, Ward identities, and reflection-positivity Gram matrices (`NC4` below).
- **(F2) Taking infinite volume before UV cutoff without uniform volume control on signed denominators:** in a signed Majorana theory (`[C18]`), the terminal signed partition ratio $Z_{N_{\mathrm{RG}}, p_m} / Z_{\mathrm{gauge}, p_m}$ is bounded below at each fixed physical period $p_m$ (`(2591/2592)^{6 R_m^4} / 2` in `[C18]`), so the **fixed-period UV limit $N_{\mathrm{RG}} \to \infty$ must precede the infinite-volume limit $p_m \to \infty$**, using a single calibration schedule chosen *before* both limits (`lean/YangMills/Existence.lean:1-49`, `Target/Tower.lean`, `SeasonReport.lean`).

Let $\mathcal{W}_{\mathrm{loc}}$ be a countable dense $\mathbb{Q}(\mathrm{i})$-graded algebra of smooth physical source test words (generated by smeared insertions of $\lambda, \bar{\lambda}\Gamma\lambda, S_\mu, T_{\mu\nu}$ on compact spacetime supports, periodized onto $\mathbb{T}^4_{p_m}$ once $p_m$ exceeds twice the support diameter). Write **`Hypothesis H_term`** for the `[C18]` / `#152` + `#145` terminal readout hypothesis at scale $s = 0$: for each fixed physical period $p_m = R_m a_{\mathrm{phys}}$, on the admitted terminal state $\mathcal{S}_0 \in \mathcal{B}_0(\beta_{\mathrm{ref}})$, the signed partition function satisfies $|Z_{N_{\mathrm{RG}}, p_m}| \ge c_{\mathrm{term}}(p_m)\,Z_{\mathrm{gauge}, p_m} > 0$ with $c_{\mathrm{term}}(p_m) > 0$ independent of $N_{\mathrm{RG}}$, and every periodized word $W \in \mathcal{W}_{\mathrm{loc}}$ satisfies $|\mathcal{E}_{N_{\mathrm{RG}}, p_m}(W)| \le M_{\mathrm{per}}(p_m, W)$ uniformly in $N_{\mathrm{RG}} \ge 1$ (and $\sup_{m : p_m > 2\operatorname{diam}(\operatorname{supp} W)} |\mathcal{E}^{\mathrm{cont}}_{p_m}(W)| \le M_{\mathrm{sep}}(W)$ on separated/clustered words).

**Theorem 2 (Pre-period calibration and two-stage diagonal continuum/volume extraction).** Assume `Hypothesis H_step` and `Hypothesis H_term`. Fix any calibration tolerance $\varepsilon_{\mathrm{cal}} > 0$ and fix $\beta_{\mathrm{ref}} \ge \beta_{\mathrm{ent}}$ **before** choosing any physical period sequence $(p_m)_{m \ge 0}$ or UV cutoff depth $N_{\mathrm{RG}}$. For each $m \ge 0$ and $N_{\mathrm{RG}} \ge 1$, let $(b^*_{N_{\mathrm{RG}}, m, s}, z^*_{N_{\mathrm{RG}}, m, s}, \mu^*_{N_{\mathrm{RG}}, m, s})_{0 \le s \le N_{\mathrm{RG}}}$ be the **single** Theorem 1 fixed-point history at $(e_b, e_z, e_\mu) = (0, 0, 0)$ (or at the unique Ward root $e_\mu = e^*_{\mu, N_{\mathrm{RG}}, m} \in [-r_\mu/8, r_\mu/8]$ of the single scalar period-$p_m$ Ward condition $\mathfrak{m}_{N_{\mathrm{RG}}, p_m} = 0$ when supplied by `cliff40-16`), and evaluate **every** $W \in \mathcal{W}_{\mathrm{loc}}$ on that same history. Then:

1. **Simultaneous fixed-period UV limit along one cutoff subsequence (`\exists (N_k) \forall m \forall W`):** There exists a **single** strictly increasing UV depth subsequence $N_1 < N_2 < N_3 < \cdots$ such that:
   - for every scale $s \ge 0$ and every period index $m \ge 0$, $B_{m}(s) := \lim_{k \to \infty} b^*_{N_k, m, s}$ exists in $[\frac{3}{4}\hat{b}_s, \frac{5}{4}\hat{b}_s]$ with $B_m(0) = \beta_{\mathrm{ref}}$ and $\lim_{s \to \infty} B_m(s)/(s\log 3) = \frac{3}{\pi^2}$; and
   - for **every** $m \ge 0$ and **every** $W \in \mathcal{W}_{\mathrm{loc}}$ simultaneously, the fixed-period continuum correlation
     \[
     \mathcal{E}^{\mathrm{cont}}_{p_m}(W) := \lim_{k \to \infty} \mathcal{E}_{N_k, p_m}(W)
     \tag{21}
     \]
     exists, extends by linearity to the full $\mathbb{C}$-span of $\mathcal{W}_{\mathrm{loc}}$, preserves all finite-cutoff linear Ward combinations $\mathcal{E}_{N_k, p_m}(\mathcal{L}_{\mathrm{Ward}} W) = \delta_{\mathrm{UV}}(N_k, p_m, W) \to 0$, and preserves positive-semidefiniteness of every finite reflection-positivity Gram matrix $\bigl[\mathcal{E}^{\mathrm{cont}}_{p_m}(\Theta(W_i)\,W_j)\bigr]_{1 \le i, j \le d} \succeq 0$ for positive-time slab words $W_1, \dots, W_d$.

2. **Simultaneous infinite-volume limit along one period subsequence (`\exists (m_r) \forall W`):** On the subalgebra $\mathcal{W}_{\mathrm{sep}} \subseteq \mathcal{W}_{\mathrm{loc}}$ of words obeying the uniform-in-period bound $\sup_{m : p_m > 2\operatorname{diam}(\operatorname{supp} W)} |\mathcal{E}^{\mathrm{cont}}_{p_m}(W)| \le M_{\mathrm{sep}}(W) < \infty$, there exists a **single** strictly increasing period subsequence $m_1 < m_2 < m_3 < \cdots$ ($p_{m_r} \to \infty$) such that
   \[
   \mathcal{E}_\infty(W) := \lim_{r \to \infty} \mathcal{E}^{\mathrm{cont}}_{p_{m_r}}(W)
   = \lim_{r \to \infty}\;\lim_{k \to \infty} \mathcal{E}_{N_k, p_{m_r}}(W),
   \qquad
   B_\infty(s) := \lim_{r \to \infty} B_{m_r}(s) \in \Bigl[\frac{3}{4}\hat{b}_s,\, \frac{5}{4}\hat{b}_s\Bigr],
   \tag{22}
   \]
   exist simultaneously for **every** $W \in \mathcal{W}_{\mathrm{sep}}$ and **every** $s \ge 0$, preserving $\mathbb{C}$-linearity, exact Ward linear combinations, reflection-positivity Gram PSD matrices, and $\lim_{s \to \infty} B_\infty(s)/(s\log 3) = \frac{3}{\pi^2}$.

*Proof.*
**(1)** Index the countable set $\mathcal{I}_1 := (\mathbb{N} \times \mathbb{N}) \sqcup (\mathbb{N} \times \mathcal{W}_{\mathrm{loc}})$ as $\{\iota_1, \iota_2, \dots\}$. For each $N \ge 1$, map $N$ to the point $x^{(N)} \in \prod_{j=1}^\infty K_j$, where $K_j = [\frac{3}{4}\hat{b}_s, \frac{5}{4}\hat{b}_s]$ for $\iota_j = (m, s)$ (extending $b^*_{N, m, s} := \hat{b}_s$ for $N < s$) and $K_j = \{z \in \mathbb{C} : |z| \le M_{\mathrm{per}}(p_m, W)\}$ for $\iota_j = (m, W)$ (by Theorem 1 and `Hypothesis H_term`). Since each $K_j$ is compact metrizable, $\prod_{j=1}^\infty K_j$ is sequentially compact (`isCompact_univ_pi` as in `FullRun.lean:148` and `Orders.compact_diag` in `[05_running]` Section 6), yielding a strictly increasing sequence $(N_k)_{k \ge 1}$ along which every coordinate converges. Because every $W \in \mathcal{W}_{\mathrm{loc}}$ is evaluated at the **same** parameter triple $(b^*_{N_k, m}, z^*_{N_k, m}, \mu^*_{N_k, m})$ for each $(k, m)$, finite-cutoff $\mathbb{Q}(\mathrm{i})$-linearity $\mathcal{E}_{N_k, p_m}(c_1 W_1 + c_2 W_2) = c_1 \mathcal{E}_{N_k, p_m}(W_1) + c_2 \mathcal{E}_{N_k, p_m}(W_2)$ and reflection-positivity Gram inequalities $\sum_{i,j=1}^d \overline{\alpha_i}\alpha_j \mathcal{E}_{N_k, p_m}(\Theta(W_i) W_j) \ge 0$ (`\alpha_i \in \mathbb{Q}(\mathrm{i})`, then $\mathbb{C}$ by continuity) pass directly to $\mathcal{E}^{\mathrm{cont}}_{p_m}$. Since $|B_m(s) - \bar{b}_s| \le \frac{3}{16}$ for all $s \ge 0$ (passing Theorem 1's uniform bound to the $k \to \infty$ limit), $\lim_{s \to \infty} B_m(s)/(s\log 3) = \frac{3}{\pi^2}$.
**(2)** Apply sequential compactness of $\prod_{s \ge 0} [\frac{3}{4}\hat{b}_s, \frac{5}{4}\hat{b}_s] \times \prod_{W \in \mathcal{W}_{\mathrm{sep}}} \{z \in \mathbb{C} : |z| \le M_{\mathrm{sep}}(W)\}$ to the sequence $m \mapsto \bigl((B_m(s))_{s \ge 0},\, (\mathcal{E}^{\mathrm{cont}}_{p_m}(W))_{W \in \mathcal{W}_{\mathrm{sep}}}\bigr)$ (setting entries with $p_m \le 2\operatorname{diam}(\operatorname{supp} W)$ to $0$), extracting a single strictly increasing sequence $(m_r)_{r \ge 1}$. Uniform bound $|B_{m_r}(s) - \bar{b}_s| \le \frac{3}{16}$ passes to $B_\infty(s)$, preserving $B_\infty(0) = \beta_{\mathrm{ref}}$ and $\lim_{s \to \infty} B_\infty(s)/(s\log 3) = \frac{3}{\pi^2}$. $\square$

---

## 4. Theorem 3: Calendar-slope compatibility audit and scoped obstruction for unshifted $\beta_N = 4\log N$

Issue `#151` mandates: *"Report any calendar incompatibility as an obstruction."* Several auxiliary finite-cutoff collar and local-rate discussions (cf. the general logarithmic coupling-band analysis in `[Joint1L]` Section 4) inspect the concrete bare coupling sequence $\beta_N = 4\log N$ on an $N^4$ lattice. We prove rigorously that prescribing **unshifted literal $\beta_N = 4\log N$ at fixed physical box size $R = N a_N$** is **incompatible** with a finite-reference interacting continuum limit for four-dimensional $\mathrm{SU}(2)$ $\mathcal{N}=1$ SYM.

### 4.1 Certified rational bounds on $\pi^2$ and the $\mathrm{SU}(2)$ $\mathcal{N}=1$ SYM one-loop slope

**Lemma 4.1 (Elementary rational enclosure of $s_{\mathrm{SYM}} = 3 / \pi^2$).** Using the classical Archimedes lower bound $\pi > \frac{223}{71}$ and upper bound $\pi < \frac{22}{7}$:
\[
\frac{49729}{5041} < \pi^2 < \frac{484}{49}
\quad\Longrightarrow\quad
\frac{147}{484} < s_{\mathrm{SYM}} = \frac{3}{\pi^2} < \frac{15123}{49729} < \frac{305}{1000} < \frac{31}{100}.
\tag{23}
\]
Consequently, the slope excess of the coefficient $4$ over $s_{\mathrm{SYM}} = \frac{3}{\pi^2}$ (and of $4$ over the unit-plaquette coefficient $s_{\mathrm{SYM}}^{\mathrm{unit}} := \frac{s_{\mathrm{SYM}}}{4} = \frac{3}{4\pi^2}$ in $t = \frac{1}{g^2} = \frac{\beta}{4}$) satisfies:
\[
4 - s_{\mathrm{SYM}} > 4 - \frac{305}{1000} = \frac{3695}{1000} = \frac{739}{200} > \frac{369}{100},
\qquad
4 - s_{\mathrm{SYM}}^{\mathrm{unit}} > 4 - \frac{305}{4000} = \frac{15695}{4000} > \frac{392}{100}.
\tag{24}
\]

*Proof.* Recall the elementary integral identity on $[0, 1]$ (`\int_0^1 \frac{x^4(1-x)^4}{1 + x^2}\,\mathrm{d}x = \frac{22}{7} - \pi > 0`), while $\int_0^1 \frac{x^4(1-x)^4}{1+x^2}\,\mathrm{d}x < \frac{1}{1}\int_0^1 x^4(1-x)^4\,\mathrm{d}x = \frac{1}{630}$ gives $\pi > \frac{22}{7} - \frac{1}{630} = \frac{1979}{630} > \frac{223}{71}$ (since $1979 \times 71 = 140509 > 140490 = 223 \times 630$)! Squaring $\frac{223}{71} < \pi < \frac{22}{7}$ gives $\frac{49729}{5041} < \pi^2 < \frac{484}{49}$. Cross-multiplying $15123 \times 1000 = 15123000 < 15167345 = 305 \times 49729$ proves $\frac{3}{\pi^2} < \frac{15123}{49729} < \frac{305}{1000} < \frac{31}{100}$, yielding (24). $\square$

### 4.2 Statement and proof of the calendar-slope obstruction

**Theorem 3 (Scoped calendar-slope obstruction for unshifted bare $\beta_N = 4\log N$ at fixed physical period).** Consider a family of $N_k^4$ lattices with $N_k = R_0 \cdot 3^{k}$ ($R_0 \in 4\mathbb{N}_{>0}$ fixed, UV depth $k \to \infty$) at **fixed physical torus period** $p = R_0 a_{\mathrm{phys}} > 0$ (`a_k = 3^{-k} a_{\mathrm{phys}} = p / N_k`), and suppose an RG trajectory $(b_{k, s})_{0 \le s \le k}$ satisfies the $\mathrm{SU}(2)$ $\mathcal{N}=1$ SYM step inequality
\[
\bigl|b_{k, s+1} - b_{k, s} - s_{\mathrm{SYM}}\log 3\bigr| \le \delta_s
\qquad (0 \le s < k)
\tag{25}
\]
with sub-leading cumulative drift $\sum_{s=0}^{k-1} \delta_s \le \eta\,k\log 3 + C_{\mathrm{rem}}$ for some $0 \le \eta \le \frac{1}{2}$ and $C_{\mathrm{rem}} \ge 0$ (which holds with $\eta = 0$ on every asymptotically free $\mathrm{SU}(2)$ $\mathcal{N}=1$ SYM trajectory by `Sequence.Slope` / Theorem 1, including two-loop $\log k$ drift since $\log k = o(k\log 3)$).

1. **IR coupling divergence under literal $\beta_{N_k} = 4\log N_k$ (`\beta = 4/g^2` convention):** If the UV bare coupling is prescribed as $b_{k, k} = 4\log N_k = 4\log R_0 + 4 k\log 3$, then the renormalized inverse coupling $b_{k, 0}$ at the physical reference scale $a_0 = a_{\mathrm{phys}}$ obeys for all $k \ge 1$:
   \[
   b_{k, 0}
   \ge \Bigl(4 - \frac{3}{\pi^2} - \eta\Bigr)\,k\log 3 + 4\log R_0 - C_{\mathrm{rem}}
   > \frac{319}{100}\,k\log 3 + 4\log R_0 - C_{\mathrm{rem}}
   \xrightarrow[k \to \infty]{} +\infty
   \tag{26}
   \]
   (and for $\eta = 0$, $b_{k, 0} > \frac{369}{100}\,k\log 3 + 4\log R_0 - C_{\mathrm{rem}} \to +\infty$). Thus **no** finite reference coupling $\beta_{\mathrm{ref}} \in (0, \infty)$ can be reached at fixed physical period $p$: the renormalized physical gauge coupling $g_{\mathrm{R}}^2(a_{\mathrm{phys}}) = 4 / b_{k, 0} \to 0$ collapses to the trivial free limit, and under two-loop perturbative matching (`[Joint1L]` Eq. (162) with $K = 1$), the dynamically generated scale $\Lambda_{N_k}$ collapses in physical box units as
   \[
   p\,\Lambda_{N_k} \asymp N_k^{1 - \frac{4\pi^2}{3}}\,(\log N_k)^{1/3}
   < N_k^{-12}\,(\log N_k)^{1/3}
   \xrightarrow[k \to \infty]{} 0
   \qquad
   \Bigl(\text{since } \frac{4\pi^2}{3} - 1 > \frac{4 \cdot 49729}{3 \cdot 5041} - 1 = \frac{183793}{15123} > 12\Bigr).
   \tag{27}
   \]
   (In unit-plaquette normalization $t_{N_k} = \frac{1}{g_0^2} = 4\log N_k \iff \beta_{N_k} = 16\log N_k$, the divergence is even stronger: $b_{k, 0} > \frac{1519}{100}\,k\log 3 - C_{\mathrm{rem}} \to +\infty$ and $p\Lambda_{N_k} < N_k^{-51}(\log N_k)^{1/3} \to 0$.)

2. **Exact geometric obstruction and matched backward-shooting resolution:** Conversely, a bare sequence with $b_{\mathrm{UV}}(N_k) = 4\log N_k$ can match a fixed finite reference coupling $b_{k, 0} = \beta_{\mathrm{ref}}$ at scale $a_{\mathrm{phys}}$ **if and only if** the number of RG steps $s(k)$ from $a_{\mathrm{UV}}$ to $a_{\mathrm{phys}}$ satisfies $s(k)\log 3 = \frac{4\pi^2}{3}\log N_k\,(1 + o(1))$, so $a_{\mathrm{UV}} = 3^{-s(k)} a_{\mathrm{phys}} \asymp a_{\mathrm{phys}} N_k^{-4\pi^2/3}$. Multiplying by $N_k$ forces the physical torus period $p_k = N_k a_{\mathrm{UV}}$ to collapse super-polynomially to zero:
   \[
   \frac{p_k}{a_{\mathrm{phys}}}
   = \frac{N_k\,a_{\mathrm{UV}}}{a_{\mathrm{phys}}}
   = N_k \cdot 3^{-s(k)}
   \asymp N_k^{1 - \frac{4\pi^2}{3}}
   < N_k^{-12}
   \xrightarrow[k \to \infty]{} 0
   \tag{28}
   \]
   (equivalently, keeping $p_k \ge R_0 a_{\mathrm{phys}}$ non-shrinking at bare coupling $4\log M_k$ requires $N_k = p_k / a_{\mathrm{UV}} \gtrsim R_0 M_k^{4\pi^2/3} \gg M_k^{13}$, i.e., $R_k = p_k / a_{\mathrm{phys}}$ would have to grow as $N_k^{4\pi^2/3 - 1}$ if $M_k$ were replaced by $N_k / R_k$, rather than $b_{\mathrm{UV}} = 4\log N_k$ in the actual side $N_k$). Hence, on an $N_k^4$ lattice of fixed or non-shrinking physical period $p_m = N_k a_{\mathrm{UV}} = R_m a_{\mathrm{phys}}$, **the UV bare coupling MUST follow the matched backward-shot asymptotic law**
   \[
   b^*_{N_k} = \frac{3}{\pi^2}\log\frac{a_{\mathrm{phys}}}{a_{\mathrm{UV}}} + \frac{1}{\pi^2}\log\log\frac{a_{\mathrm{phys}}}{a_{\mathrm{UV}}} + O(1)
   = \frac{3}{\pi^2}\log\Bigl(\frac{N_k}{R_m}\Bigr) + \frac{1}{\pi^2}\log\log\Bigl(\frac{N_k}{R_m}\Bigr) + O(1)
   \tag{29}
   \]
   constructed in Theorem 1 (matching `MirrorW` / `FullRun` / `[Joint1L]` Eq. (138)), while any local collar or action-band lemma used along the trajectory must cover the band $b \in [\frac{1}{4}\log N_k,\, \frac{1}{2}\log N_k]$ containing $\frac{3}{\pi^2}\log N_k \approx 0.3040\log N_k$ rather than holding only at $\beta_N = 4\log N_k$.

*Proof.*
**(1)** Summing $b_{k, s} \ge b_{k, s+1} - s_{\mathrm{SYM}}\log 3 - \delta_s$ over $0 \le s < k$ gives
\[
b_{k, 0} \ge b_{k, k} - s_{\mathrm{SYM}}\,k\log 3 - \sum_{s=0}^{k-1} \delta_s
\ge \bigl(4\log R_0 + 4 k\log 3\bigr) - s_{\mathrm{SYM}}\,k\log 3 - \eta\,k\log 3 - C_{\mathrm{rem}}
= \Bigl(4 - \frac{3}{\pi^2} - \eta\Bigr) k\log 3 + 4\log R_0 - C_{\mathrm{rem}}.
\]
By Lemma 4.1, $4 - \frac{3}{\pi^2} > \frac{3695}{1000}$, so for $\eta \le \frac{1}{2} = \frac{500}{1000}$, $4 - \frac{3}{\pi^2} - \eta > \frac{3195}{1000} > \frac{319}{100} > 0$, proving (26); (27) follows from `[Joint1L]` Eq. (162) with $K = 1$ and $\pi^2 > \frac{49729}{5041}$.
**(2)** Setting $b_{k, 0} = \beta_{\mathrm{ref}}$ in $|b_{k, s(k)} - \beta_{\mathrm{ref}} - s_{\mathrm{SYM}} s(k)\log 3| \le o(s(k)\log 3)$ with $b_{k, s(k)} = 4\log N_k$ gives $s(k)\log 3 = \frac{4}{s_{\mathrm{SYM}}}\log N_k (1 + o(1)) = \frac{4\pi^2}{3}\log N_k (1 + o(1))$. Since $a_{\mathrm{UV}} = 3^{-s(k)} a_{\mathrm{phys}} = e^{-s(k)\log 3} a_{\mathrm{phys}}$, $p_k / a_{\mathrm{phys}} = N_k e^{-s(k)\log 3} = N_k^{1 - \frac{4\pi^2}{3} + o(1)} \to 0$ because $\frac{4\pi^2}{3} - 1 > 12 > 0$. Conversely, when $p_m = R_m a_{\mathrm{phys}}$ is fixed ($N_k = R_m 3^k$, $s(k) = k$), Theorem 1(1)--(2) gives $b^*_{N_k} = \bar{b}_k + O(1) = \beta_{\mathrm{ref}} + \frac{3}{\pi^2} k\log 3 + \frac{1}{\pi^2}\log(1 + k/B_0) + O(1)$, which is (29). $\square$

---

## 5. Formal Lean 4.19.0 kernel verification and zero-float negative controls

### 5.1 Standalone Lean 4.19.0 verification (`AllDepthCalendarInduction.lean`)

`AllDepthCalendarInduction.lean` compiles cleanly under `~/.elan/bin/lean -t 0 n1/research/cliff40_20261126/17/AllDepthCalendarInduction.lean` with **zero `sorry`**, **zero custom axioms**, and `#print axioms` reporting only Lean's standard kernel axioms (`propext`, `Classical.choice`, `Quot.sound`) on all **12 public theorems**:

1. `multiplicative_sourceRadius_step_loss`: Proves the multiplicative-to-additive source-radius inequality (`(den + num) * rSrc_s >= den * rSrc_{s+1}` with `rSrc_s <= rSrc_{s+1} <= rSrcUV` implies `den * rSrc_s >= den * rSrc_{s+1} - rSrcUV * num` and `rSrc_{s+1} - lossSrc <= rSrc_s`), bridging Eq. (9)'s multiplicative law $\widehat{r}_{\mathrm{src}, s} \ge \widehat{r}_{\mathrm{src}, s+1} / (1 + \delta^{\mathrm{src}}_{s+1})$ directly to additive telescoping.
2. `allDepth_stateBox_invariance`: Proves all-depth downward inductive invariance (`\forall s <= N_RG, AdmittedState B s (traj s)`) of the 9-component state box from `StepContract`, deriving `b_band` (`\frac{3}{4}\hat{b}_s \le b_s \le \frac{5}{4}\hat{b}_s`) from `|b_s - \bar{b}_s| \le r_b`, propagating `opDev <= opMax` under the coupled relevant-mass forcing step `5 * opDev_s <= 3 * opDev_{s+1} + opCouplingBudget + 5 * cOpMu * muAbs_{s+1}` via `opCouplingBudget + 5 * cOpMu * rMu <= 2 * opMax`, propagating `rCollar <= rCollarCap` inductively across scales from the IR entrance bound `(traj 0).rCollar <= rCollarCap` and monotonicity `(traj (s+1)).rCollar <= (traj s).rCollar`, and propagating `rSrc` via `multiplicative_sourceRadius_step_loss`.
3. `inverseSquare_telescope_bound`: Kernel-checks the integer-exponent ($p_* = 2$, $\eta_* = 1$) case of Lemma 2.1(1) in exact `QPos` arithmetic: $\sum_{s=1}^{N_{\mathrm{RG}}} \frac{1}{(B_0 + s)^2} \le \sum_{s=0}^{N_{\mathrm{RG}}-1} \frac{1}{(B_0 + s)(B_0 + s + 1)} = \frac{N_{\mathrm{RG}}}{B_0(B_0 + N_{\mathrm{RG}})} < \frac{1}{B_0}$ (whereas Lemma 2.1(1) in Section 2.2 proves the general real exponent $p_* = 1 + \eta_* > 1$ analytically via convexity).
4. `uniform_allDepth_qPos_summability`: Composes `inverseSquare_telescope_bound` directly with exact rational `QPos` multiplicative source-radius (`(1 + deltaSrc_k) * rSrc_s >= rSrc_{s+1}`), additive Lie-jet reserve, and forcing recurrences, proving `N_RG`-uniform bounds (`hStar <= hRes s <= 2 * hStar`, `rSrcStar <= rSrc s <= 2 * rSrcStar`, `qSum dForce N_RG <= cAct / B0`) for **all** `N_RG : Nat` and `s <= N_RG` from level-only thresholds `2 * cJet <= B0` and `2 * cSrc <= B0`.
5. `contractingRecurrence_sum_and_max`: Proves Lemma 2.1(2) that $(1 - \theta)\sum_{s=0}^{N_{\mathrm{RG}}} \varepsilon_s \le \varepsilon_{N_{\mathrm{RG}}} + \sum_{s=1}^{N_{\mathrm{RG}}} F_s$ and uniform maximum preservation for all $N_{\mathrm{RG}}$.
6. `irrelevant_and_sourceContact_majorants`: Proves exact rational geometric majorants $3 > (5/3)^2$ (`9 * 3 > 25`), $2 \sum_{s=0}^{N_{\mathrm{RG}}} (3/5)^s < 5$, and $2 \sum_{s=0}^{N_{\mathrm{RG}}-1} 3^{-(s+1)} = 1 - 3^{-N_{\mathrm{RG}}} < 1$ for physical-unit irrelevant contractions and pure-fast source contacts.
7. `backwardMass_contraction_bound`: Proves `7 * geomCrossSum 5 12 s < 12^s` AND uses that exact `12/7` geometric-sum bound directly on `12^s * |muDiff| <= 5^s * |eMu| + 12 * geomCrossSum 5 12 s * dMu` under `96 * dMu <= 7 * rMu` to prove `4 * |muDiff| <= rMu`, `2 * |barMu + muDiff| <= rMu`, and `2 * (7 * |barMu| + 7 * |eMu| + 12 * dMu) <= 7 * rMu` for every `s`.
8. `threeKnob_contraction_fixedPoint_margin`: Proves **non-tautologically** across all `0 <= s <= N_RG` both `3/8`-interior box self-mapping (`< 1/2` of box) and strict three-knob contraction `Q <= 1/4` (`4 * natRangeSum dbDiff s <= rB * distIn`, `4 * natRangeSum dzDiff s <= rZ * distIn`, `4 * dmuOut s <= rMuHalf * distIn`) by summing per-step differences via `inverseSquare_telescope_bound` and `geomCrossSum 5 12 s` under level-only thresholds `4 * cB <= B0 * rB`, `4 * cZ <= B0 * rZ`, `48 * cMu <= 7 * B0 * rMuHalf`.
9. `quantifierOrder_wardLinearity_preserved` & `swappedQuantifier_breaks_wardLinearity`: Proves algebraically that a single parameter choice per $(N_{\mathrm{RG}}, p)$ preserves all Ward linear combinations across observables, whereas observable-dependent tuning (`NC4`) violates Ward linearity on explicit rational witnesses.
10. `archimedes_sym_slope_enclosure` & `calendar_slope_4logN_obstruction`: Proves $\left(\frac{223}{71}\right)^2 = \frac{49729}{5041} \implies \frac{3}{(223/71)^2} = \frac{15123}{49729} < \frac{305}{1000}$, $4 - \frac{305}{1000} = \frac{3695}{1000} > \frac{369}{100}$, $\frac{4 \cdot 49729}{3 \cdot 5041} - 1 > 12$, and unconditional divergence $b_0(N_k) \ge \frac{369}{100} L_k - C_{\mathrm{rem}} \to +\infty$ under $b_{\mathrm{UV}} = 4 L_k$ at fixed physical period.

### 5.2 Exact zero-float Python verification (`verify_all_depth_calendar_induction.py`)

`verify_all_depth_calendar_induction.py` uses **only** `fractions.Fraction` and `int` (AST-verified zero-float standard-library Python, runnable from any working directory) to verify:

1. **All-depth 9-component coupled recurrence & 3-knob shooting across $N_{\mathrm{RG}} \in \{5, 10, 25, 50, 100\}$ for BOTH $p_* = 2$ and fractional $p_* = \frac{327}{250}$:** Runs exact rational Banach fixed-point shooting + downward RG iteration (with `[C03]`'s exact $\gamma_{\mathrm{ref}} = \frac{1}{2916}$, UV initialization $\delta^{\mathrm{op}}_{N_{\mathrm{RG}}} = |\mu_{N_{\mathrm{RG}}}|$, relevant-mass forcing $C_{\mathrm{op},\mu} = 2$, and $r_\mu = 2^{-24}$) across a $20\times$ span of UV depths both at $\beta_{\mathrm{ref}} = 64$ ($p_* = 2$) and at entrance threshold $\beta_{\mathrm{ref}} = 2^{18} = 262144$ matching Eq. (14) for fractional $p_* = \frac{327}{250}$ (using certified integer $250$-th root step bounds on $\hat{b}_{s+1}^{-327/250}$), certifying that all 9 components stay strictly inside $\mathcal{B}_s(\beta_{\mathrm{ref}})$ and all physical-unit remainder channels + pure-fast source contact stay strictly below Theorem 1's $N_{\mathrm{RG}}$-independent majorants (18).
2. **Quantifier-order table invariance across physical periods $R_m \in \{4, 12, 36\}$ ($p_m \in \{1, 3, 9\} \cdot 4 a_{\mathrm{phys}}$) and cutoff depths:** Verifies exact preservation of linearity, Ward linear combinations, and positive-semidefinite reflection Gram determinants when one $(b^*, z^*, \mu^*)$ is chosen per $(N_{\mathrm{RG}}, p_m)$ before observable evaluation.
3. **Exact rational verification of Theorem 3 (`4 log N` vs `(3/pi^2) log N`):** Certifies the exact integral identity $\int_0^1 \frac{x^4(1-x)^4}{1+x^2}\,\mathrm{d}x = \frac{22}{7} - \pi$ bounds over $\mathbb{Q}$, $\frac{147}{484} < s_{\mathrm{SYM}} < \frac{15123}{49729} < \frac{305}{1000}$, slope overshoot $> \frac{369}{100}$, and physical box collapse exponent $> 12$.
4. **Four explicit negative controls (`NC1`--`NC4`):**
   - `NC1` *(Fixed-depth-only linear drift blows up at large $N_{\mathrm{RG}}$):* Replacing summable $\hat{b}_s^{-p_*}$ error by a small fixed per-step drift $\delta = \frac{1}{20}$ passes a shallow $N_{\mathrm{RG}} = 5$ check (`5/20 = 1/4 <= 1/2`) but violates the coupling/reserve box at $N_{\mathrm{RG}} \in \{25, 50, 100\}$.
   - `NC2` *(Unrescaled lattice-unit source norm fails physical-unit summability):* Omitting the canonical $3^{-(4 - \Delta_\lambda)s}$ / $3^{-s/2}$ physical-unit source scaling makes the accumulated pure-fast contact grow linearly as $\asymp N_{\mathrm{RG}}$ instead of converging to $< \frac{1}{\gamma_*}$.
   - `NC3` *(Unshifted $\beta_N = 4\log N$ at fixed physical period drives $b_0(N) \to +\infty$):* Simulating downward RG from $b_{\mathrm{UV}} = 4 k \log 3$ at fixed $R_0 = 4$ drives $b_0(N_k)$ monotonically past every finite reference window (`> 369/100 * k * log 3`), violating $b_0 = \beta_{\mathrm{ref}}$.
   - `NC4` *(Swapping quantifier order by tuning $\mu$ separately per observable breaks Ward linear combinations and reflection positivity):* Tuning $\mu$ separately for individual channels violates $\mathcal{E}(W_1 + W_2) - \mathcal{E}(W_1) - \mathcal{E}(W_2) = 0$ and breaks Ward residual cancellation and $2\times 2$ Gram PSD on explicit rational witnesses.

---

## 6. Explicit scope boundary and remaining upstream/downstream obligations

This packet establishes the conditional all-depth calendar induction, physical-unit remainder majorants, pre-period quantifier theorem, and `4 log N` calendar-slope obstruction for `cliff40-17` (Issue `#151`). It **does not** unconditionally close `C15`, `C16`, `C17`, `C18`, or `B08`, and official scores remain `25 / 26 / 40`:

- **Upstream inputs assumed conditionally in `Hypothesis H_step` & `Hypothesis H_term`:**
  - `cliff40-04` / `07` / `08` / `09` / `10` / `12` / `15` (`#138`, `#141`--`#144`, `#146`, `#149`): unconditional proof of curved fluctuation Cauchy tube regeneration (`cliff40-04` / `#138`), connected `Rep` activity bounds (`cliff40-07` / `#141`, `cliff40-09` / `#143`), one-step conditional gauge-Majorana expectation, rough-field path/complement invoices, and complete next-input `Rep` closure (`cliff40-15` / `#149`) supplying $F^{\mathrm{act}}_{s+1}, \ell^{\mathrm{jet}}_{s+1}, \delta^{\mathrm{src}}_{s+1}$.
  - `cliff40-06` / `13` / `14` / `16` (`#140`, `#147`, `#148`, `#150`): unconditional proof of the one-step gauge/wave/mass remainders $\Delta_s, \Xi_s, \Gamma_s$ (including outer $3\times$ polydisc holomorphy) and identification of the $\mu_0$ IR tuning condition with the physical signed SUSY Ward soft-mass root $N \mathfrak{m}_N \to 0$.
  - `cliff40-11` / `18` (`#145`, `#152`): unconditional admission of the tuned terminal state $\mathcal{S}_0$ into the `[C18]` signed partition lower-bound class.
- **Downstream tasks consuming Theorems 1--3:** continuum correlation equicontinuity, GNS/OS reconstruction across all grades (`D01`--`D12`), renormalized supercurrent Ward restoration (`E01`--`E16`), and dense-domain supercharge algebra (`F01`--`F10`).

---

## 7. Pinned references

- **[Priority]** `2bc49aaff6fcbe8e9540c05a3938772989327073:NOVEMBER-CONSTRUCTION-PRIORITY.md` (blob `2291965f892ce36cbf42b84f2bae7d3afae8bd76`).
- **[Catalog]** `b1ad828db63243a62941cc7416fe970710ffc654:n1/milestones/catalog.md` (`C16`--`C18`, blob `d2a6927ba4f102cfe3b3c1ca5ecd786b27b08886`).
- **[ROUTE]** `cfdabc5d342474f46eaf425c24367afaa7c2d2e3:n1/research/october_recovery_20261125/ROUTE.md` (blob `afa5de471f474bf3beb66b2f3694ff5f44965bc6`).
- **[03_norms]** `cfdabc5d342474f46eaf425c24367afaa7c2d2e3:n1/research/october_recovery_20261125/03_norms_induction.md` (blob `416d2d81ea105d5c5f67bdc2ee2aeddf33bc1e35`).
- **[05_running]** `cfdabc5d342474f46eaf425c24367afaa7c2d2e3:n1/research/october_recovery_20261125/05_running_coupling.md` (blob `a536bc9a9fbcfa2b250d2bb9d2f2d927d42d6840`).
- **[W5Cont]** `a901387556ac578738baa8c5e0c5360bcc865656:n1/research/october_route_20261125/w5_soul_step/conditional_measure/CONTINUE.md` (`2bc49aaf` blob `5996aef6f8db5d3dee90c6dba05634ec252060b6`).
- **[Joint1L]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/joint_one_loop.md` (blob `76caa4168c231c2e5cb621ed4755a1bce1f64db3`).
- **[PhysBlock]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/physical_gluino_block.md` (blob `ac383f9eb543604a720af3d26d9771002d42f04f`).
- **[C01]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/01/calendar_admission.md` (blob `d25e95e0a2a92bc0f46ed44bc695d90dfffd57c2`).
- **[C03]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/03/admitted_curved_history.md` (blob `75ed57ac564ec4296b8d05c090e3c1bb965c16db`).
- **[C05]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/05/covariant_dirac_reference.md` (blob `c045b3de441d0ef35dae4a8c07339cdd7f517cb5`).
- **[C06]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/06/README.md` (blob `5261fbc85ad8c0d9f62c7ad2de745c6e90ac28fa`).
- **[C12]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/12/ward_coercivity/README.md` (blob `dddc8d40f51409be90ac7cd44e2e259cd72ead21`).
- **[C14]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/14/ward_period/README.md` (blob `93f423c7c5e16ee3e0af95ddef716c47c433f6ec`).
- **[C15_SUSY]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/15/supersymmetry/README.md` (blob `a1fdd9e2715a4c919c7de8fface2e06f9e4294df`).
- **[C16_B08]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/16/README.md` (blob `f4d8b561307bafe62367464e6242cee98fd8f63d`).
- **[C18]** `2bc49aaff6fcbe8e9540c05a3938772989327073:n1/research/cliff40_20261126/18/README.md` (blob `d82c95058f652d7a61364b7c9a313c3184f31e38`).
- **[NovQCD]** `yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`: `proof/YM/Massive/Target/Tower.lean:75-208` (blob `f1e695d38a781a62e206cf3c7a955e8f3c406832`), `proof/YM/VStages/MirrorW.lean:55-88` (blob `1070b2a64061e184027470c0b9921c79dcc28c9d`), `proof/YM/VStages/Settlement.lean:15-110` (blob `91f5f989583f99f6f18f91e4eed6d81f371c703f`), `proof/YM/VStages/FullRun.lean:96-168` (blob `e55614d764a9fa648e11ca1ae53c5f487d9b19f1`), `proof/YM/Plata/Massive.lean:29-45` (blob `ca38a89f1d03b49f4d1f2cefb40433d8c511921d`).
- **[NovChiral]** `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`: `GaugeFieldConstruction/SeasonReport.lean:119-161` (blob `68d8080181b339c37a8bd94d018509c0b6701e83`), `SU5ExactJointSolution.lean:15-34` (blob `b1a7bae07d5f612cca46fe5131db59f47d495900`).
- **[NovYM]** `yang-mills-group/OpenAI-YM-20261104@c1bb5a5566b2bad9d593980d470439f815895317`: `lean/YangMills/Existence.lean:1-49` (blob `021fb2cd40c8f045fd6eff053f0f7b3a738e22ba`).
