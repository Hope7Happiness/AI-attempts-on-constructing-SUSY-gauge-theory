# Body `Rep` Regular Activities from the Full Wilson-Majorana Fermionic Logarithm

- **Task / Issue**: `cliff40-07` / GitHub Issue `#141` (`C15` constructive supplier, `wilson_majorana` route)
- **Human Operator**: `Li Botao`
- **AI System**: `Google Antigravity (Gemini)`
- **Branch / Base SHA**: `work/141-november-regular-majorana-log` branched from `2bc49aaff6fcbe8e9540c05a3938772989327073`
- **Scope Boundary**: Conditional small-field healthy/regular `Rep` polymer activities $A_{k,X}^{\mathrm{reg}}(U;\eta)$ under the explicit level-$k$ hypotheses `H-02`, `H-04`, `H-06` stated in Section 1.1. Large-field / forced moving-Gaussian invoices belong exclusively to `cliff40-08` (`n1/research/cliff40_20261126/08/`). The pinned main scores (native original `25/100`, native four-corner `26/100`, Wilson--Majorana `40/100`) are unchanged by this packet.

**Integration correction, 12 December 2026.** The historical `H-04` endpoint-propagation and per-vertex estimates were insufficient to justify the gauge-read locality and complete cumulant sums asserted below. The corrected `H-04` explicitly requires full gauge-read supports, the complete summed interaction norm, and the supported residual-Pfaffian/forest supplier. The Gaussian determinant result is conditional on the operator support hypotheses; the interacting cumulant result remains a conditional interface whose full supported supplier is not proved here. The flat-subtracted far trace also costs twice the corresponding unsubtracted bound. See `integration_scope_correction_20261212.md` and its exact negative control. No physical regulator, source, criterion, or score is changed.

---

## 1. Setup, Explicit Conditional Hypotheses, and Consumer Contract

At RG block step $k \ge 0$ on a finite periodic coarse torus $\Lambda_k$ of coarse cell volume $V_c = |\Lambda_k|$ equipped with periodic ($\sigma = +1$) or antiperiodic ($\sigma = -1$) fermion boundary conditions across a fixed temporal seam, the blocked single-flavor adjoint $SU(2)$ Wilson-Majorana Grassmann integral takes the form

$$Z_{k,\mathrm{ferm}}(U;\eta) = \int \mathcal{D}\psi_k\, \exp\!\left(-\frac{1}{2}\psi_k^{\mathsf{T}} C_k M_k(U)\psi_k - W_k(U,\psi_k;\eta)\right),$$

where:
- $U = \{U_e \in SU(2)\}$ is the gauge link configuration entering through its real orthogonal adjoint representation $\mathrm{Ad}(U_e) \in SO(3)$ (`dim su(2) = 3`);
- $\psi_k$ denotes the fluctuation Majorana Grassmann modes at scale $k$, and $\eta$ denotes the retained physical Grassmann sources carried on the body sector (`W1` = `n1/research/october_route_20261125/w1_body_soul/README.md`, `W2` = `n1/research/october_route_20261125/w2_fermion_block/body_soul/reality_and_complete_sources.md`);
- $A_k(U) := C_k M_k(U)$ is the skew-symmetric Majorana quadratic operator ($A_k(U)^{\mathsf{T}} = -A_k(U)$), normalized against the flat reference configuration $U = \mathbf{1}$ (any field-independent blocking normalization such as $\mathrm{Pf}(3 C_{k-1})^{-1}$ cancels identically in $Z_{k,\mathrm{ferm}}(U;\eta)/Z_{k,\mathrm{ferm}}(\mathbf{1};0)$; see `n1/research/cliff40_20261126/06/determinant_curvature_comparison.md` eq. (2)).

Throughout this packet we follow October's exact $SU(2)$ and ordered left-derivative conventions (`n1/research/october_recovery_20261125/16_determinant_in_rep.md` Sections 0.3--0.4, `06/determinant_curvature_comparison.md` Section 1):
- **Color & Wilson Action Normalization**: $-\mathrm{Re}\,\mathrm{tr}_{\mathbf{2}}(X Y) = 2\langle X, Y\rangle$ ($D = 2$, $C_G = 8$, pure-gauge one-loop slope $s_G = \frac{11 C_G}{24\pi^2} = \frac{11}{3\pi^2}$); plaquette price $\mathrm{price}(U_p) = 1 - \frac{1}{2}\mathrm{Re}\,\mathrm{tr}_{\mathbf{2}}(U_p)$, Lie curvature $\mathcal{F}_p(U) = \Pi_{\mathfrak{su}(2)}\frac{1}{2}(U_p - U_p^{-1})$, canonical Wilson action $S_W(U) = 4\sum_p \mathrm{price}(U_p)$ with Boltzmann weight $e^{-S_W(U)/g_a^2} = e^{-\beta \sum_p \mathrm{price}(U_p)}$ ($\beta = 4/g_a^2$), and curvature-square functional
  $$S_{\mathrm{curv}}(U) := \sum_p |\mathcal{F}_p(U)|^2 = \sum_p |(\mathrm{curl}\,A)_p|^2 + O(|A|^3) \quad (U = e^A,\ A \to 0).$$
- **Ordered Left Derivatives (`Masks.lean:120-123`)**: For link increments $A_1,\dots,A_n$,
  $$\mathrm{leftDerivs}_n F[A_1,\dots,A_n](U) := \left.\partial_{z_1}\cdots\partial_{z_n}\right|_{z=0} F\bigl(e^{z_n A_n}\cdots e^{z_1 A_1} U\bigr), \qquad (e^{A} U)_e := e^{A_e} U_e,$$
  with adjoint link multiplier $W_e(z) := e^{z_n \mathrm{ad} A_{n,e}} \cdots e^{z_1 \mathrm{ad} A_{1,e}}$ (**never** assuming $[A_l, A_{l'}] = 0$).

### 1.1 Explicit Conditional Upstream Hypotheses (`H-02`, `H-04`, `H-06`)

Because upstream supplier tasks `#136` (`cliff40-02`), `#138` (`cliff40-04`), and `#140` (`cliff40-06`) are not closed theorems on `main` for an arbitrary interacting RG level $k$, Theorems 1 and 2 below are proved **conditionally** on the following three explicit level-$k$ hypotheses (whose bare ratio-3 counterparts are proved in `W1`, `W2`, `15_majorana_block.md`, and `16_determinant_in_rep.md`):

1. **Hypothesis `H-02` (Reality, Pfaffian Branch, and Centered Thermal Symmetry; cf. `W1`, `W2`, `15_majorana_block.md`, `02/README.md`)**:
   - Real skew-symmetric charge-conjugation matrix $C_k^{\mathsf{T}} = -C_k$, $C_k^2 = -I$, commuting with coarse cell/box projections $P_x$ ($x \in \Lambda_k$) and acting trivially on adjoint color indices (`15_majorana_block.md`, `W2`).
   - $\Gamma_5$-Hermiticity on real $SU(2)$ link fields: with unitary involution $\Gamma_5 = \Gamma_5^* = \Gamma_5^{-1}$ commuting with $P_x$,
     $$M_k(U)^* = \Gamma_5 M_k(U) \Gamma_5 \quad \text{for all real } U \in SU(2)^{\mathcal{E}_k}.$$
   - Exact $SU(2)$ gauge covariance $M_k(U^g) = \mathcal{G}(g) M_k(U) \mathcal{G}(g)^{-1}$ with orthogonal $\mathcal{G}(g) \in SO(\mathcal{H}_k)$ commuting with $C_k$ and $\Gamma_5$.
   - **Centered-Block Symmetry Scope (`02/README.md`, `16_determinant_in_rep.md` R1(d1))**: As proved in `n1/research/cliff40_20261126/02/README.md`, a fixed-origin centered block breaks unit fine-lattice shifts by $\frac{2176 t^2}{243(1+t^2)^2} \neq 0$, so literal fine-site October `Moves` is **not** assumed. Instead, `H-02` assumes covariance under **coarse-cell translations** ($\Lambda_k$-shifts) and the **96-element thermal hypercubic group** ($B_3 \times \mathbb{Z}_2$ spatial signed permutations times time reflection preserving the thermal axis), together with AP/P temporal seam covariance (`02/thermal_winding_bound.md`).
   - Positive real Pfaffian branch $f_k(U) := \mathrm{Pf}(C_k M_k(U)) / \mathrm{Pf}(C_k M_k(\mathbf{1})) > 0$ on the small-field domain (`W1`, `W2`, `16_determinant_in_rep.md` (N2)), satisfying $f_k(U)^2 = \det(M_k(U) M_k(\mathbf{1})^{-1})$.

2. **Hypothesis `H-04` (Level-Only Contraction Margin, Complex Link Tube, and Physical $O(g_k^2)$ Interaction Vertices; cf. `#138`)**:
   - Finite coarse-cell step propagation range $R_{\mathrm{cell},k} \ge 1$ depending only on $L_k$ (at the bare ratio-3 step, $R_{\mathrm{cell},0} = 1$; `connected_far_determinant.md` Section 2), **together with complete gauge-read locality**. Every matrix entry must be a holomorphic function of links in the declared bounded collar of its visited cells, with that collar included in $R_{\mathrm{cell},k}$ and in the supports below. In particular, the short powers and closed traces must read only the complete $Z_a$ and $\Omega_m(o)$ used in Step 2. Finite matrix propagation alone does not imply this hypothesis. It holds for the literal bare operator cited in `connected_far_determinant.md`; for a generated operator it must be verified or supplied by an exact connected-atom representation with every atom retained, as in `supported_tail_log.md`.
   - Uniform lower accretivity margin and upper operator bound on the ordered complex link tube $\mathcal{T}_k(s_{0,k})$: for ordered complex increments $U_e(z) = e^{z_n A_{n,e}}\cdots e^{z_1 A_{1,e}} U_e$ (with holomorphic inverse continuation $W_e(z)^{-1}$ as in `16_determinant_in_rep.md` Lemma A and `connected_far_determinant.md` Section 1) satisfying $\sup_e \sum_{l=1}^n |z_l|\,\|\mathrm{ad}\,A_{l,e}\| \le s_{0,k} \le 1$ around any $t_k$-healthy real configuration $U \in \Omega_{\mathrm{reg},k}(t_k)$,
     $$\inf_{\|v\|=1} \mathrm{Re}\langle v, M_k(U(z)) v\rangle \ge \gamma_k > 0, \qquad \|M_k(U(z))\|_{\mathrm{op}} \le M_{\max,k} < \infty,$$
     and the skew-Majorana propagator $S_k(U(z)) := (C_k M_k(U(z)))^{-1} = -S_k(U(z))^{\mathsf{T}}$ decomposes into coarse-distance shells $S_k(U(z)) = \sum_{d \ge 0} S_k^{(d)}(U(z))$ (`supp(S^{(d)})` within coarse $\ell^\infty$-distance $\le (d+1) R_{\mathrm{cell},k}$) satisfying
     $$\|S_k^{(d)}(U(z))\|_{\mathrm{cell},\mathrm{op}} \le C_{\mathrm{jet}}(L_k,\gamma_k)\, e^{-\mu_k d}, \qquad \mu_k > 0,$$
     where $(\gamma_k, \mu_k, s_{0,k}, M_{\max,k}, C_{\mathrm{jet}})$ depend **only** on $(L_k, m_k)$ and **never** on the torus volume $V_c$.
   - **Physical $O(g_k^2)$ Interaction Scaling (`16_determinant_in_rep.md:259` `C07`, `connected_majorana_log.md` Section 1)**: Local interaction $W_k(U,\psi;\eta) = \sum_{v \in \mathcal{V}_k} W_{k,v}(U,\psi;\eta)$ consists of gauge-invariant, real-on-real-fields, local-on-box-$Y_v$ ($\mathrm{diam}(Y_v) \le R_{W,k}$), **jointly even** Grassmann polynomials (`deg_\psi + deg_\eta \in 2\mathbb{Z}_{\ge 1}`) analytic on $\mathcal{T}_k(s_{0,k})$, such that:
     - pure-$\psi$ generated vertices ($\deg_\eta = 0$, $\deg_\psi \ge 4$, such as the generated four-gluino term of `C07`) have holomorphic vertex norm bounded by **$\varepsilon_{W,k}^{(0)} \le C_{W,0}(L_k,\gamma_k)\, g_k^2$** (we do **not** assume $\varepsilon_{W,k}^{(0)} = O(g_k^3)$);
     - body-retained interaction vertices with external source legs (after separating the bilinear coarse kernel of `16_determinant_in_rep.md` R4.1) carry coupling bounded by $\varepsilon_{W,k}^{(\mathrm{src})} \le C_{W,0}(L_k,\gamma_k)\, g_k^2$ before the declared source-radius weights. This includes odd external degree paired with odd internal degree; only the final fully contracted external coefficient is forced to have even degree.
     - These coupling bounds must hold for the **complete rooted coefficient sums**, with all vertex labels, internal degrees, source degrees and original source supports included, in the precise norm of `connected_majorana_log.md` equations (4)--(5). They are not merely bounds on each separately named vertex. The gauge supremum must have the placement required by the present `Rep` norm, uniformly on the same complex tube. The associated covariance row sum and Gram reserve in that source's equations (3), (7), and (19) must also be paid. No multiplicity bound is inferred from the number assigned to one vertex.
   - **Additional conditional input for the interacting cumulant conclusion.** Every forest term in Step 3, including all remaining interpolated Pfaffian contractions, must have an absolutely normally convergent expansion with its complete gauge-read support and all source coefficients. Those supports, common complex-tube majorants, rooted sums, cover weights, ordered jets and residual contractions must satisfy the quoted tree and source bounds of Theorem 2, Step 4, with volume-independent constants. Endpoint shell support and the pointwise Gram estimate alone do not supply this gauge-dependent expansion. The imported `connected_majorana_log.md` explicitly leaves gauge locality and regularity unproved; it supplies the pointwise field/source algebra only. This extra supported forest supplier is not established in this packet. Without it, the interacting assertions of Theorems 1--2 remain unproved; only the conditional Gaussian determinant part is available. The original interaction, complete covariance, all residual contractions and all source degrees remain in the exact functional.

3. **Hypothesis `H-06` (Stationary Vacuum & Marginal Curvature Routing in October Wilson Normalization; cf. `16_determinant_in_rep.md` R3.4, `06/determinant_curvature_comparison.md` eqs. (23)--(26))**:
   - At $\eta = 0$, collecting the flat value and the extracted local quadratic curvature pieces from the near/far Gaussian determinant and the $n = 1$ single-vertex expectation $-\langle W_{k,v}(U,\psi;0)\rangle_{M_k(U)}$ yields the volume-proportionate vacuum scalar $E_{0,k} V_c$, zero first derivative at $U = \mathbf{1}$, and the quadratic functional
     $$Q_k^{\mathrm{ferm}}(U) = -\Delta\beta_{\mathrm{ferm},k}\,\frac{1}{2} S_{\mathrm{curv}}(U) + \Delta\mathrm{loop}_k(U),$$
     where in October's $\beta = 4/g_a^2$ Wilson normalization (`16_determinant_in_rep.md:223-226`, `06/determinant_curvature_comparison.md:30-34, 320-326`), the single-flavor adjoint $SU(2)$ Majorana step shift is
     $$\Delta\beta_{\mathrm{ferm},k} = +\frac{2 C_G}{24\pi^2}\log L_k + \delta\beta_{\mathrm{rem},k} = +\frac{2}{3\pi^2}\log L_k + \delta\beta_{\mathrm{rem},k} = +\frac{2}{11} s_G \log L_k + \delta\beta_{\mathrm{rem},k}$$
     (combining with $\Delta\beta_{\mathrm{gauge},k} = -\frac{11}{3\pi^2}\log L_k$ into the $\mathcal{N}=1$ $SU(2)$ SYM one-loop running $-\frac{3}{\pi^2}\log L_k = -\frac{9}{11} s_G \log L_k$; equivalently, in continuum normalization $\frac{1}{4 g^2}\int F^2$ where $g^{-2} = \beta/4$, $\Delta(g^{-2})_{\mathrm{Majorana}} = +\frac{1}{6\pi^2}\log L_k = +\frac{4/3}{(4\pi)^2}\log L_k^2$, with single-vertex interaction contribution $|\delta\beta_{W,k}| \le \eta_{W,k} = O(g_k^2)$), and $\Delta\mathrm{loop}_k(U)$ is the higher-plaquette dispersion routed to `Intake.lean: loopBill` / `PathData.loop`.

### 1.2 Downstream Consumer Contract (`Rep/Intake`)

In the October/November connected-activity jet algebra (`03_norms_induction.md`, `16_determinant_in_rep.md` Section 0.3, and `OpenAI-QCD-20261104/proof/YM/AnalyticNext/CONNECTED_ACTIVITY_JETS_E6/Intake.lean`), at weak coupling $g_k = \hat{\beta}_k^{-1/2} \ll 1$:
- **Small-field link threshold**: $t_k = g_k M_k \le 1$, with polylogarithmic monitor $M_k \le (1 + |\log g_k|)^{q_0}$. The alternative monitor $M_k = e^{(\log\log\hat{\beta}_k)^2}$ is not bounded by any fixed power of $|\log g_k|$; for that branch retain $M_k^3$ explicitly and require $C_{\mathrm{body}} g_k^{4/5} M_k^3 \le 1/4$. This condition holds at sufficiently weak coupling, as shown with an explicit threshold in `supported_tail_log.md` Section 8; it must not be replaced by the fixed-polylogarithm bound.
- **Coarse-ball cover scale**: $B_k = \lceil (\log \hat{\beta}_k)^2 \rceil = \lceil 4 (\log g_k)^2 \rceil$, satisfying $B_k \ge 4 R_{\mathrm{cell},k}$ in the weak-coupling regime and torus size `Fits.sizeT`: $100(B_k + 1) \le n_{\mathrm{torus}}$;
- **Jet derivative order & growth parameters**: $0 \le n \le N_{\mathrm{jet}} := r_j$ ($r_j \ge 6$), polynomial link-separation weight $w_{o_X}(e) := (1 + \mathrm{sep}(e, o_X))^{q_j}$ ($q_j \ge 2$), and connected `B_k`-ball cover penalty $\kappa_j > 0$;
- **Regular `EBound` allowance (`Intake.lean: incomingE`)**:
  $$\varepsilon_{\mathrm{allow},k} := g_k^{11/5}.$$

For a rooted polymer family $A_k^{\mathrm{reg}} = \{A_{k,X}^{\mathrm{reg}}(U;\eta)\}_{X \in \mathcal{P}_k}$ with root map $X \mapsto o_X$ and even Grassmann source expansion $A_{k,X}^{\mathrm{reg}}(U;\eta) = \sum_{m \ge 0} \sum_{|K|=2m} A_{k,X,K}^{\mathrm{reg}}(U)\,\eta^K$, its source-weighted `Rep` jet norm is

$$\|A_k^{\mathrm{reg}}\|_{\mathrm{Rep},h_k,r_{\mathrm{src},k}} := \sup_{o} \sum_{X:\, o_X = o} e^{\kappa_j\,\mathrm{coverNumber}(B_k,X)} \|A_{k,X}^{\mathrm{reg}}\|_{\mathrm{jet},o_X,r_{\mathrm{src},k}},$$

where

$$\|A_{k,X}^{\mathrm{reg}}\|_{\mathrm{jet},o_X,r_{\mathrm{src},k}} := \sum_{m \ge 0} r_{\mathrm{src},k}^{2m} \sup_{U \in \Omega_{\mathrm{reg},k}(X,t_k)} \max_{0 \le n \le N_{\mathrm{jet}}} \sup_{\|A_{l,e}\| \le t_k w_{o_X}(e)} \sum_{|K|=2m} \bigl|\mathrm{leftDerivs}_n\, A_{k,X,K}^{\mathrm{reg}}[A_1,\dots,A_n](U)\bigr|.$$

---

## 2. Theorem 1: Volume-Free Local Rooted Decomposition of $\log f_k$ and $L_{k,\mathrm{cum}}^{\mathrm{body}}$

### Why Volume-Global $\log(1 + (f_k - 1))$ Fails (`NC1`)

Even when every coarse cell $x \in \Lambda_k$ carries a tiny local excitation $e_{\mathrm{loc}} \neq 0$ ($|e_{\mathrm{loc}}| \ll 1$), the global Pfaffian ratio $f_k(U) \approx \exp(V_c e_{\mathrm{loc}})$ deviates from $1$ by $f_k(U) - 1 \approx \exp(V_c e_{\mathrm{loc}}) - 1$. As soon as $V_c |e_{\mathrm{loc}}| > \log 2$ (for instance, $(17/16)^{17} - 1 > 1$ at $V_c = 17$, kernel-checked in `RegularMajoranaLogRep.lean: nc1_volume_global_near_one_fails_at_vol17`), $|f_k(U) - 1| > 1$ and the volume-global Taylor series $\sum_{r \ge 1} \frac{(-1)^{r-1}}{r}(f_k(U) - 1)^r$ diverges everywhere as $V_c \to \infty$.

### Theorem 1 (Volume-Free Local Rooted Polymer Decomposition)

*Assume the conditional level-$k$ hypotheses `H-02`, `H-04`, `H-06` of Section 1.1 and $B_k \ge 4 R_{\mathrm{cell},k}$ with torus side $n_{\mathrm{torus}} \ge 100(B_k + 1)$. Set the contraction scale*

$$c_k := \frac{2 M_{\max,k}^2}{\gamma_k} > 0, \qquad T_k(U) := I - \frac{1}{c_k} M_k(U).$$

*Then for every finite torus $\Lambda_k$ (with constants independent of $V_c$), every real small-field configuration $U \in \Omega_{\mathrm{reg},k}(t_k)$, and every temporal spin structure $\sigma \in \{+1, -1\}$, there exists an explicitly constructed family of rooted polymer activities $A_{k,X}^{\mathrm{reg}}(U;\eta)$ ($X \in \mathcal{P}_k$, $o_X \in X$) such that:*

1. **(Exact Telescoping Identity Without Global Near-One Hypothesis)**:
   $$\log\frac{Z_{k,\mathrm{ferm}}(U;\eta)}{Z_{k,\mathrm{ferm}}(\mathbf{1};0)} = E_{0,k} V_c - \Delta\beta_{\mathrm{ferm},k}\,\frac{1}{2} S_{\mathrm{curv}}(U) + \Delta\mathrm{loop}_k(U) + \sum_{X \in \mathcal{P}_k} A_{k,X}^{\mathrm{reg}}(U;\eta),$$
   *with absolute convergence of the right-hand sum on $\mathcal{T}_k(s_{0,k})$ uniformly in $V_c$.*
2. **(Strict Link-Support Locality & Holomorphic Germ)**: *Each $A_{k,X}^{\mathrm{reg}}(U;\eta)$ is `LocalOn` $X$ (depending **only** on fine/coarse links with both endpoints inside $X$, including the full hop/block collars, and external sources inside $X$) and extends holomorphically to the ordered complex link polydisc $\mathcal{T}_k(X, s_{0,k})$.*
3. **(Exact Reality on Real Gauge Fields)**: *For real $U \in SU(2)^{\mathcal{E}_k}$ and real source basis coefficients, every coefficient $A_{k,X,K}^{\mathrm{reg}}(U) \in \mathbb{R}$ satisfies $\overline{A_{k,X,K}^{\mathrm{reg}}(U)} = A_{k,X,K}^{\mathrm{reg}}(U)$.*
4. **(Gauge, Coarse-Cell, Centered Thermal, and AP/P Seam Symmetry)**: *Each $A_{k,X}^{\mathrm{reg}}$ is separately invariant under local $SU(2)$ gauge transformations $(U,\eta) \mapsto (U^g, \eta^g)$, covariant under coarse-cell translations ($\Lambda_k$) and the 96-element thermal hypercubic group of `H-02`, and independent of $\sigma \in \{+1,-1\}$ whenever $X$ does not wind around the temporal torus cycle (while temporally winding polymers carry the exact seam factor).*
5. **(Strict Body Source Evenness & October `vanish` Jet Clauses)**: *Every odd-degree source coefficient vanishes identically ($A_{k,X,K}^{\mathrm{reg}} \equiv 0$ whenever $|K|$ is odd). At $\eta = 0$, for every polymer $X$,*
   $$A_{k,X}^{\mathrm{reg}}(\mathbf{1};0) = 0, \qquad D A_{k,X}^{\mathrm{reg}}(\mathbf{1};0) = 0;$$
   *moreover, on every near box polymer $X = \Omega_m(o)$ ($1 \le m \le k_1$) and $n = 1$ vertex box $Y_v$, the full flat Hessian $D^2[A \mapsto A_{k,X}^{\mathrm{reg}}(e^A;0)](0)$ vanishes on **all** link directions, while on every nonwrapping far/cumulant polymer ($\mathrm{Nonwrapping}(X, o_X)$, i.e. $10\,\mathrm{sep}(x, o_X) < n_{\mathrm{torus}}$ on $X$), the flat Hessian vanishes on **every pair of affine directions** (`16_determinant_in_rep.md` R1(c2); on wrapping polymers no quadratic subtraction is performed).*

### Proof of Theorem 1

By Gaussian-cumulant factorization around the $U$-dependent Berezin Gaussian functional $\langle \cdot \rangle_{M_k(U)}$ of covariance $S_k(U) = (C_k M_k(U))^{-1}$,

$$Z_{k,\mathrm{ferm}}(U;\eta) = \mathrm{Pf}(C_k M_k(U)) \cdot \langle e^{-W_k(U,\psi_k;\eta)} \rangle_{M_k(U)},$$

so the full logarithm splits into the **Gaussian Pfaffian logarithm** and the **connected Majorana interaction cumulant logarithm**:

$$\log\frac{Z_{k,\mathrm{ferm}}(U;\eta)}{Z_{k,\mathrm{ferm}}(\mathbf{1};0)} = F_{k,\mathrm{det}}(U) + \bigl(L_{k,\mathrm{cum}}^{\mathrm{body}}(U;\eta) - L_{k,\mathrm{cum}}^{\mathrm{body}}(\mathbf{1};0)\bigr),$$

where $F_{k,\mathrm{det}}(U) := \log\frac{\mathrm{Pf}(C_k M_k(U))}{\mathrm{Pf}(C_k M_k(\mathbf{1}))}$ and $L_{k,\mathrm{cum}}^{\mathrm{body}}(U;\eta) := \log \langle e^{-W_k(U,\psi_k;\eta)} \rangle_{M_k(U)}$.

#### Step 1: Contraction Margin and ODE Determinant Logarithm (`DetLog.lean`)

For any $U(z) \in \mathcal{T}_k(s_{0,k})$ and unit vector $v$, expanding $\|(I - c_k^{-1} M_k) v\|^2 = 1 - \frac{2}{c_k}\mathrm{Re}\langle v, M_k v\rangle + \frac{1}{c_k^2}\|M_k v\|^2$ with $c_k = 2 M_{\max,k}^2 / \gamma_k$ gives

$$\|T_k(U(z))\|_{\mathrm{op}}^2 \le 1 - \frac{2\gamma_k}{c_k} + \frac{M_{\max,k}^2}{c_k^2} = 1 - \frac{3\gamma_k^2}{4 M_{\max,k}^2} \le 1 - \frac{\gamma_k^2}{4 M_{\max,k}^2}, \qquad \|T_k(U(z))\|_{\mathrm{op}} \le \rho_k := 1 - \frac{\gamma_k^2}{8 M_{\max,k}^2} < 1$$

uniformly in $V_c$. Integrating $\frac{d}{ds}\log\det(I - s T_k(U)) = -\sum_{m=1}^{\infty} s^{m-1}\mathrm{Tr}(T_k(U)^m)$ over $s \in [0,1]$ (`OpenAI-QCD-20261104/proof/YM/QCD/Estimate/DetLog.lean: plank, planked, logdet`) and subtracting $U = \mathbf{1}$ gives

$$\log\det\bigl(M_k(U) M_k(\mathbf{1})^{-1}\bigr) = -\sum_{m=1}^{\infty} \frac{1}{m}\Bigl(\mathrm{Tr}\,T_k(U)^m - \mathrm{Tr}\,T_k(\mathbf{1})^m\Bigr).$$

On real $U \in \Omega_{\mathrm{reg},k}(t_k)$, `H-02` gives $f_k(U) > 0$ and $f_k(U)^2 = \det(M_k(U) M_k(\mathbf{1})^{-1})$ (consistent with $\Gamma_5$-Hermiticity $T_k(U)^* = \Gamma_5 T_k(U)\Gamma_5$, under which non-real eigenvalues pair as $(1-\lambda)(1-\bar{\lambda}) > 0$, `RegularMajoranaLogRep.lean: CInt.paired_one_sub_re_pos`, while real eigenvalues satisfy $1 - \lambda \ge 1 - \rho_k > 0$). Taking $\frac{1}{2}\log$ on the connected small-field domain containing $U = \mathbf{1}$ yields

$$F_{k,\mathrm{det}}(U) = -\frac{1}{2}\sum_{m=1}^{\infty} \frac{1}{m}\Bigl(\mathrm{Tr}\,T_k(U)^m - \mathrm{Tr}\,T_k(\mathbf{1})^m\Bigr),$$

extending holomorphically to $\mathcal{T}_k(s_{0,k})$.

#### Step 2: Two-Regime Near-Box (`16_determinant_in_rep.md` R2.2--R2.7) + Far-Collar (`connected_far_determinant.md` Sections 2--4) Decomposition

Set the near/far word-length cutoff

$$k_1 := \Bigl\lfloor \frac{B_k}{R_{\mathrm{cell},k}} \Bigr\rfloor \ge 4, \qquad s_B := \Bigl\lfloor \frac{B_k}{4 R_{\mathrm{cell},k}} \Bigr\rfloor \ge 1$$

(using $B_k \ge 4 R_{\mathrm{cell},k}$, so $k_1 \ge 4 s_B > s_B$). We split the sum over $m \ge 1$ at $k_1$:

1. **Near Regime ($1 \le m \le k_1$, Single Filled Rooted Box per $(o,m)$ --- Zero Walk-Subdivision Blowup)**:
   Following `16_determinant_in_rep.md` R2.2--R2.5, we do **not** expand $T_k(U)^m$ into intermediate step-by-step cell tuples (which would both incur an exponential $81^{m-1}$ multiplicity and fail to enclose plaquette flux on hollow loops). Instead, using only the orthogonal cell projections $\{P_o\}_{o \in \Lambda_k}$ ($\sum_{o \in \Lambda_k} P_o = I$, $\mathrm{rank}(P_o) = d_{\mathrm{cell}} = 12 L_k^4$ or coarse spin-color rank), define for each $(o, m)$ ($o \in \Lambda_k$, $1 \le m \le k_1$) **one** root-diagonal activity
   $$\tau_{o,m}(U) := -\frac{1}{2m}\,\mathrm{Tr}\bigl(P_o T_k(U)^m P_o\bigr) + \frac{1}{2m}\,\mathrm{Tr}\bigl(P_o T_k(\mathbf{1})^m P_o\bigr).$$
   - **Reality & Gauge Invariance**: Since $[P_o, \Gamma_5] = 0$ and $T_k(U)^* = \Gamma_5 T_k(U)\Gamma_5$ on real $U$, $\overline{\mathrm{Tr}(P_o T_k(U)^m P_o)} = \mathrm{Tr}(\Gamma_5 P_o T_k(U)^m P_o \Gamma_5) = \mathrm{Tr}(P_o T_k(U)^m P_o) \in \mathbb{R}$, and sitewise gauge transformations cancel inside the cyclic trace at $P_o$.
   - **Filled Simply Connected Box Support & `coverNumber = 1`**: A closed $m$-step operator chain from $o$ visits only cells within $\ell^\infty$-distance $\le \lfloor m R_{\mathrm{cell},k}/2\rfloor \le \lfloor B_k/2\rfloor$ of $o$, using only interior/cell-collar links inside the **filled cube** $\Omega_m(o)$ of side $w_m \le 2\lfloor m R_{\mathrm{cell},k}/2\rfloor + 2 R_{\mathrm{cell},k} \le B_k + 2 R_{\mathrm{cell},k}$. In particular, $\Omega_m(o)$ is simply connected, nonwrapping ($10\,\mathrm{diam}(\Omega_m(o)) < n_{\mathrm{torus}}$), and covered by a single `B_k`-ball ($\mathrm{coverNumber}(B_k, \Omega_m(o)) = 1$).
   - **Full Box Hessian Subtraction (`16_determinant_in_rep.md` R2.4--R2.5)**: Let $\mathcal{F}_p^U := \mathrm{Ad}(\mathrm{hol}_U(\gamma_{x_p}))\,\mathcal{F}(U_p)$ be the parallel-transported plaquette curvature anchored at the minimal corner of $\Omega_m(o)$ along the axial path $\gamma_{x_p}$, and $\mathcal{K}$ the linear axial-gauge homotopy operator on the filled box $\Omega_m(o)$ satisfying $(C - d\omega_C) = \mathcal{K}(dC)$ (`16_determinant_in_rep.md` R2.4). Define
     $$\mathcal{Q}_{\tau_{o,m}}(U) := \frac{1}{2} H_{\tau_{o,m}}\bigl[\mathcal{K}\mathcal{F}^U,\, \mathcal{K}\mathcal{F}^U\bigr], \qquad A_{k,\Omega_m(o)}^{\mathrm{det,near}}(U) := \rho_{\tau_{o,m}}(U) := \tau_{o,m}(U) - \mathcal{Q}_{\tau_{o,m}}(U).$$
     By `16_determinant_in_rep.md` R2.5, $\mathcal{Q}_{\tau_{o,m}}$ is gauge invariant, real, and `LocalOn` $\Omega_m(o)$, and $A_{k,\Omega_m(o)}^{\mathrm{det,near}}$ satisfies $A(\mathbf{1}) = 0$, $DA(\mathbf{1}) = 0$, and $D^2[A' \mapsto A(e^{A'})](0) = 0$ identically on **all** link directions!

2. **Far Regime ($m > k_1$, Coarse-Box Words with Full Link Collars $Z_a$ and Affine Root-Plaquette Subtraction)**:
   Following `connected_far_determinant.md` Sections 2--4 verbatim, partition $\Lambda_k$ into disjoint coarse boxes $\{Q_a\}$ of side between $s_B$ and $2 s_B$ cells ($\mathrm{rank}(P_a) \le d_B := d_{\mathrm{cell}} (2 s_B)^4$). Let $Z_a$ be the **full collar** of fine/coarse sites and links within $s_B R_{\mathrm{cell},k} \le B_k/4$ of $Q_a$, with center $o_a \in Q_a$; then $Z_a$ lies inside the native `B_k`-ball around $o_a$, every matrix element of $P_a T_k(U)^\ell P_b$ ($1 \le \ell \le s_B$) is `LocalOn` $Z_a$, and for fixed $a$ at most $3^4 = 81$ boxes $b$ have $P_a T_k(U)^\ell P_b \neq 0$.
   Writing each $m > k_1 > s_B$ uniquely as $m = n s_B + \ell$ ($n \ge 3$, $1 \le \ell \le s_B$), define for each closed box word $\mathbf{a} = (a_0, a_1, \dots, a_n)$:
   $$Z_{n,\ell,\mathbf{a}}(U) := \mathrm{Tr}\bigl(P_{a_0} T_k(U)^\ell P_{a_1} T_k(U)^{s_B} P_{a_2} \cdots P_{a_n} T_k(U)^{s_B} P_{a_0}\bigr) - (U \mapsto \mathbf{1}),$$
   $$Z_{n,\ell,\mathbf{a}}^{\leftarrow}(U) := \mathrm{Tr}\bigl(P_{a_0} T_k(U)^{s_B} P_{a_n} \cdots P_{a_2} T_k(U)^{s_B} P_{a_1} T_k(U)^\ell P_{a_0}\bigr) - (U \mapsto \mathbf{1}),$$
   $$\Psi_{n,\ell,\mathbf{a}}(U) := -\frac{Z_{n,\ell,\mathbf{a}}(U) + Z_{n,\ell,\mathbf{a}}^{\leftarrow}(U)}{4(n s_B + \ell)}.$$
   - **Holomorphic Germ, Reality & Collar Locality (`connected_far_determinant.md` eqs. (10)--(12))**: On real $U$, $\overline{Z_{n,\ell,\mathbf{a}}(U)} = Z_{n,\ell,\mathbf{a}}^{\leftarrow}(U)$ by $\Gamma_5$-Hermiticity, so $\Psi_{n,\ell,\mathbf{a}}(U) \in \mathbb{R}$ (`RegularMajoranaLogRep.lean: CInt.symWordPair_im_zero`), while the algebraic sum $(Z + Z^{\leftarrow})$ extends holomorphically to $\mathcal{T}_k(s_{0,k})$ without taking an antiholomorphic real part. Moreover, $\Psi_{n,\ell,\mathbf{a}}$ is `LocalOn` the **collar union**
     $$X_{n,\ell,\mathbf{a}} := \bigcup_{r=0}^{n} Z_{a_r}, \qquad o_{n,\ell,\mathbf{a}} := o_{a_0}, \qquad \mathrm{coverNumber}(B_k, X_{n,\ell,\mathbf{a}}) \le n + 1.$$
   - **Nonwrapping Affine Root-Plaquette Subtraction (`connected_far_determinant.md` eqs. (17)--(19))**: If $\mathrm{Nonwrapping}(X_{n,\ell,\mathbf{a}}, o_{a_0})$ holds, let $\mathcal{F}_\pi(U, o_{a_0})$ be the six oriented plaquette curvatures based at $o_{a_0}$ (all lying inside $Z_{a_0} \subset X_{n,\ell,\mathbf{a}}$) and set
     $$\mathcal{Q}_{\Psi_{n,\ell,\mathbf{a}}}(U) := \frac{1}{2}\sum_{\pi,\pi'} h_{\Psi;\pi,\pi'}\,\langle \mathcal{F}_\pi(U, o_{a_0}),\, \mathcal{F}_{\pi'}(U, o_{a_0})\rangle, \qquad A_{k,X_{n,\ell,\mathbf{a}}}^{\mathrm{det,far}}(U) := \Psi_{n,\ell,\mathbf{a}}(U) - \mathcal{Q}_{\Psi_{n,\ell,\mathbf{a}}}(U).$$
     By `connected_far_determinant.md` eq. (19), $A_{k,X_{n,\ell,\mathbf{a}}}^{\mathrm{det,far}}$ has zero flat Hessian on **every pair of affine directions**! If $X_{n,\ell,\mathbf{a}}$ wraps around a torus cycle, set $\mathcal{Q}_{\Psi_{n,\ell,\mathbf{a}}} := 0$ and $A_{k,X_{n,\ell,\mathbf{a}}}^{\mathrm{det,far}} := \Psi_{n,\ell,\mathbf{a}}$ (October imposes no affine-Hessian condition on wrapping polymers).

#### Step 3: Forest Interpolation of the Connected Majorana Cumulant $L_{k,\mathrm{cum}}^{\mathrm{body}}(U;\eta)$

Write $W_k(U,\psi;\eta) = \sum_{v \in \mathcal{V}_k} W_{k,v}(U,\psi;\eta)$ and expand $S_k(U) = \sum_{d \ge 0} S_k^{(d)}(U)$ via `H-04`. Applying the Battle-Brydges-Federbush / Brydges-Kennedy forest interpolation formula (`connected_majorana_log.md` Section 2; `OpenAI-QCD-20261104/proof/YM/Massive/Lime/Leaves.lean: trees, mayer, expand`):

$$L_{k,\mathrm{cum}}^{\mathrm{body}}(U;\eta) = \sum_{n=1}^{\infty} \frac{(-1)^n}{n!} \sum_{(v_1,\dots,v_n) \in \mathcal{V}_k^n} \sum_{T \in \mathcal{T}_n} \sum_{(d_e)_{e \in E(T)} \ge 0} \int_{[0,1]^{n-1}} d\mathbf{u}\, \varpi_T(\mathbf{u})\, \mathcal{W}_{T,\mathbf{d}}(U,\eta;\mathbf{u}),$$

where each tree edge $e = \{i,j\} \in E(T)$ applies the shell Wick operator $\Delta_{i,j}^{(d_e)}$ across shell distance $d_e \ge 0$. The pointwise field/source identity is supplied by `connected_majorana_log.md`. Gauge locality of the resulting coefficient uses the additional supported forest input in the corrected `H-04`: $X(T,\mathbf{d})$ must include every vertex read, edge read and residual Pfaffian read. It cannot consist only of the tree's endpoint corridors. The forest interpolation matrix is positive semidefinite, and the remaining Pfaffian has the Gram bound $\Gamma_k^{2r}$ of that source's equation (7); the Pfaffian functional itself is not a positive gauge probability law. These facts alone do not prove the supported forest input.
1. **Strict Source Evenness (`NC4`)**: Since each $W_{k,v}$ has even joint degree $2 m_v = p_v + q_v$ and internal Wick contractions pair $\psi$-legs in twos ($2 e_{\mathrm{int}} = \sum_{i=1}^n p_{v_i}$), every surviving external source monomial has even degree $|K| = 2\sum m_{v_i} - 2 e_{\mathrm{int}} \in 2\mathbb{Z}_{\ge 0}$ (`RegularMajoranaLogRep.lean: nc4_wick_evenness_forbids_odd_sources`).
2. **Vacuum & Quadratic Subtraction at $\eta = 0$**:
   - At tree order $n = 1$ and $\eta = 0$, the local functional $\Phi_{v}^{(1)}(U) := -\langle W_{k,v}(U,\psi;0)\rangle_{M_k(U)} + \langle W_{k,v}(\mathbf{1},\psi;0)\rangle_{M_k(\mathbf{1})}$ is supported on the single-vertex filled box $\widetilde{Y}_v$ (enclosing $Y_v$ and local contraction collar; for exponentially decaying contractions, expanded in shells $r \ge 0$ with $r \le k_1$ on filled boxes $\Omega_r(v)$ using full axial-gauge box subtraction $\mathcal{Q}_{\Phi_{v,r}}$ as in Step 2.1, and $r > k_1$ in the super-polynomial tail). Subtracting $\mathcal{Q}_{\Phi_v}(U)$ leaves a cubic remainder $O(\varepsilon_{W,k}^{(0)} t_k^3) = O(g_k^5 M_k^3)$!
   - At tree orders $n \ge 2$ and $\eta = 0$, subtracting the flat value at $U = \mathbf{1}$ and the nonwrapping root-plaquette affine Hessian $\mathcal{Q}_{\mathcal{A}_{T,\mathbf{d}}}(U)$ (as in Step 2.2) enforces October's `vanish` clause while already having total amplitude $O((\varepsilon_{W,k}^{(0)})^n) = O(g_k^{2n}) \le O(g_k^4)$.
   Collecting all flat constants into $E_{0,k} V_c$ and all subtracted quadratic pieces into $Q_k^{\mathrm{ferm}}(U)$ via `H-06` completes Theorem 1. $\blacksquare$

---

## 3. Theorem 2: Explicit Ordered-Jet, Cover, Factorial & Coupled Source-Radius Producer Bound

### Theorem 2 (`Rep/Intake` Producer Inequality with Physical $O(g_k^2)$ Vertices)

*Assume the hypotheses of Theorem 1 (`H-02`, `H-04`, `H-06`, $B_k \ge 4 R_{\mathrm{cell},k}$, $n_{\mathrm{torus}} \ge 100(B_k + 1)$), and assume the physical Grassmann source radius $r_{\mathrm{src},k} > 0$ satisfies the coupled subcritical scaling*

$$\bigl(C_{\mathrm{src}}(L_k,\gamma_k)\, r_{\mathrm{src},k}\bigr)^2 \le \frac{1}{2}\, g_k,$$

*where $C_{\mathrm{src}}(L_k,\gamma_k) := 4\, d_{\mathrm{cell}}\, C_{\mathrm{jet}}(L_k,\gamma_k) (1 - e^{-\mu_k/2})^{-1}$. Then there exist explicit volume-independent constants $C_{\mathrm{body}}(L_k,\gamma_k) > 0$ and $q = 3 q_0 \ge 0$ (depending only on $L_k, \gamma_k, \mu_k, s_{0,k}, M_{\max,k}, N_{\mathrm{jet}}, \kappa_j, q_j$) such that for all $g_k \in (0, g_{\star}(L_k,\gamma_k)]:$*

$$\|A_k^{\mathrm{reg}}\|_{\mathrm{Rep},h_k,r_{\mathrm{src},k}} \le C_{\mathrm{body}}(L_k,\gamma_k)\, g_k^3 \bigl(1 + |\log g_k|\bigr)^q \le \frac{1}{4}\varepsilon_{\mathrm{allow},k},$$

*where $\varepsilon_{\mathrm{allow},k} = g_k^{11/5}$.*

### Proof of Theorem 2

Split $A_k^{\mathrm{reg}} = A_k^{\mathrm{det,near}} + A_k^{\mathrm{det,far}} + A_k^{\mathrm{cum}}$ and bound each sector inside $\frac{1}{12}\varepsilon_{\mathrm{allow},k}$; by `RegularMajoranaLogRep.lean: three_sector_quarter_allowance_closure`, their sum is $\le \frac{1}{4}\varepsilon_{\mathrm{allow},k}$.

#### Step 1: Ordered Cauchy-Polydisc Inequalities (`16_determinant_in_rep.md` Proposition R2.6)

For any holomorphic functional $\Phi_Y$ on a support $Y$ rooted at $o$ (`d := max_{x in Y} sep(x,o)`) bounded by $|\Phi_Y| \le b$ on the ordered complex polydisc $\sup_{e \subset Y} \sum_{l=1}^n |z_l|\,\|\mathrm{ad}\,A_{l,e}\| \le s_{0,k}$, write $\alpha_l := \sup_{e \subset Y} |A_{l,e}| \le t_k (1 + d)^{q_j}$ (so $\|\mathrm{ad}\,A_{l,e}\| \le 2\alpha_l$). Applying Cauchy's multi-variable integral formula to

$$g(z_1,\dots,z_n) := \Phi_Y\bigl(e^{z_n A_n} \cdots e^{z_1 A_1} U\bigr)$$

on the polydisc $|z_l| \le \varrho_l := \frac{s_{0,k}}{2 n \alpha_l}$ ($1 \le l \le n$) differentiates **once** in each $z_l$, giving (`16_determinant_in_rep.md:149`)

$$\bigl|\mathrm{leftDerivs}_n \Phi_Y[A_1,\dots,A_n](U)\bigr| \le b \left(\frac{2 n}{s_{0,k}}\right)^n \prod_{l=1}^n \alpha_l \le b \left(\frac{2 N_{\mathrm{jet}}}{s_{0,k}}\right)^n t_k^n (1 + d)^{n q_j}.$$

#### Step 2: Near-Determinant Cubic Bound Without Walk Multiplicity (`16_determinant_in_rep.md` R2.6--R2.7)

For each near root-diagonal label $(o, m)$ ($1 \le m \le k_1$), $\Phi_Y = \tau_{o,m}$ has modulus bound $b_m := \frac{d_{\mathrm{cell}}}{m} \rho_k^m$ on $\mathcal{T}_k(s_{0,k})$, box side $w_m \le 2 m R_{\mathrm{cell},k} + 2 R_{\mathrm{cell},k}$, $d \le w_m$, $|\Omega_m(o)|_1 \le 4 w_m$, and **exact multiplicity $1$ per $(o,m)$** with $\mathrm{coverNumber}(B_k, \Omega_m(o)) = 1$. Applying Proposition R2.6 (`16_determinant_in_rep.md:146-153`) to $\rho_{\tau_{o,m}} = \tau_{o,m} - \mathcal{Q}_{\tau_{o,m}}$:
- **Jet orders $3 \le n \le N_{\mathrm{jet}}$**: Step 1 plus Leibniz differentiation of $\mathcal{Q}_{\tau_{o,m}}$ directly supplies $\prod_{l=1}^n \alpha_l \le t_k^n (1+d)^{n q_j} \le t_k^3 (1+d)^{N_{\mathrm{jet}} q_j}$ (since $t_k \le 1$ and $n \ge 3$).
- **Jet orders $0 \le n \le 2$**: Gauge invariance of $\rho_{\tau_{o,m}}$ and axial-gauge Lemma G (`16_determinant_in_rep.md` R2.4) on the simply connected filled box $\Omega_m(o)$ set $U|_{\Omega_m(o)}^g = e^B$ with $|B|_\infty \le \frac{\pi}{2}|\Omega_m(o)|_1 t_k$. The single-variable real-analytic function
  $$\psi(u) := \left.\partial_{z_1}\cdots\partial_{z_n}\right|_{z=0} \rho_{\tau_{o,m}}\bigl(e^{z_n A_n^g}\cdots e^{z_1 A_1^g} e^{u B}\bigr)$$
  vanishes to order $3 - n$ at $u = 0$ by R2.5 and Baker-Campbell-Hausdorff (**no commuting-exponential assumption is used**). By Lagrange's Taylor remainder (`16_determinant_in_rep.md:152`), $|\psi(1)| \le \frac{1}{(3-n)!}\sup_{u \in [0,1]}|\psi^{(3-n)}(u)|$, where $\psi^{(3-n)}(u)$ is a 3rd-order ordered left derivative of $\rho_{\tau_{o,m}}$ at the real configuration $e^{u B}$ in the directions $(B,\dots,B, A_1^g,\dots,A_n^g)$! This yields $\le b_m \Gamma(\Omega_m(o)) t_k^3$ with $\Gamma(\Omega_m(o)) \le C_{\Gamma}(L_k, s_{0,k}, N_{\mathrm{jet}}, q_j)\, m^p$ ($p := (q_j + 1) N_{\mathrm{jet}} + 2$).

Summing over $1 \le m \le k_1$ with $\sum_{m=1}^{\infty} m^{p-1} \rho_k^m \le \frac{2 (p-1)!}{(1 - \rho_k)^p} < \infty$ gives

$$B_{\mathrm{near},k} := \sup_o \sum_{m=1}^{k_1} e^{\kappa_j \cdot 1}\,\|\rho_{\tau_{o,m}}\|_{\mathrm{jet},o} \le C_{\mathrm{near}}(L_k,\gamma_k)\, t_k^3 \le C_{\mathrm{near}}(L_k,\gamma_k)\, g_k^3 \bigl(1 + |\log g_k|\bigr)^{3 q_0}.$$

#### Step 3: Far-Determinant Super-Polynomial Collar Decay ($m > k_1$, `connected_far_determinant.md` Sections 3 & 5)

For $m = n s_B + \ell > k_1 \ge 4 s_B$ ($n \ge 3$, $1 \le \ell \le s_B$), each flat-subtracted paired word $\Psi_{n,\ell,\mathbf{a}}$ satisfies $|\Psi_{n,\ell,\mathbf{a}}| \le \frac{d_B}{n s_B + \ell} \rho_k^{n s_B + \ell}$ on $\mathcal{T}_k(s_{0,k})$ and has at most $81^n$ words rooted at $a_0$, $\mathrm{coverNumber}(B_k, X_{n,\ell,\mathbf{a}}) \le n + 1$, and $\max_{x \in X_{n,\ell,\mathbf{a}}} \mathrm{sep}(x, o_{a_0}) \le C_{\mathrm{sep}} B_k (n + 1)$. The factor is twice the unsubtracted bound in `connected_far_determinant.md`: both word orientations here contain the difference between $U$ and $\mathbf{1}$. Accordingly the imported far jet and activity constants below must be multiplied by two before choosing $g_\star$.
By Step 1 (and differentiating the six root plaquettes in $\mathcal{Q}_{\Psi_{n,\ell,\mathbf{a}}}$ when nonwrapping, `connected_far_determinant.md` Section 5), for **every** jet order $0 \le n_{\mathrm{jet}} \le N_{\mathrm{jet}}$ (including $n_{\mathrm{jet}} = 0,1,2$ directly without needing axial-gauge cubic extraction!),

$$\|A_{k,X_{n,\ell,\mathbf{a}}}^{\mathrm{det,far}}\|_{\mathrm{jet},o_{a_0}} \le C_{\mathrm{jet,far}}(L_k, s_{0,k}, N_{\mathrm{jet}}, q_j)\, B_k^{4 + N_{\mathrm{jet}} q_j} (n + 1)^{N_{\mathrm{jet}} q_j} \rho_k^{n s_B + \ell}.$$

Because $B_k = \lceil 4(\log g_k)^2\rceil$ and $s_B = \lfloor B_k / (4 R_{\mathrm{cell},k})\rfloor \asymp (\log g_k)^2$, at weak coupling $g_k \le g_\star$ we have both

$$81\, e^{\kappa_j}\, (n+1)^{\text{const}/n}\, \rho_k^{s_B / 2} \le \frac{1}{2} \quad \text{and} \quad B_k^{5 + N_{\mathrm{jet}} q_j} \rho_k^{3 s_B / 2} = e^{-c (\log g_k)^2 + O(\log|\log g_k|)} \le g_k^4!$$

Summing the geometric series (`RegularMajoranaLogRep.lean: geomHomSum_le_two_pow`) gives $B_{\mathrm{far},k} \le C_{\mathrm{far}}(L_k,\gamma_k)\, g_k^4 \le C_{\mathrm{far}}(L_k,\gamma_k)\, g_k^3$.

#### Step 4: Connected Cumulant Factorials, Physical $O(g_k^2)$ Vertices & Coupled Source Summation

In the forest expansion of $L_{k,\mathrm{cum}}^{\mathrm{body}}(U;\eta)$:
- **Tree & Factorial Counting (`NC3`)**: By Cayley's theorem, labelled trees on $\{1,\dots,n\}$ with degrees $(d_1,\dots,d_n)$ number $\frac{(n-2)!}{\prod (d_i - 1)!}$; choosing $d_i$ legs out of $p_i$ internal legs pays $\le 2^{p_i} d_i!$, canceling $\frac{1}{n!}$ and $(d_i - 1)!$ up to the Catalan tree factor $4^{n-1}$ (`connected_majorana_log.md` Section 3).
- **Shell & Cover Summation**: For $B_k$ satisfying $\kappa_j R_{\mathrm{cell},k} / B_k \le \mu_k / 4$, the connected cover penalty $e^{\kappa_j\,\mathrm{coverNumber}(B_k, X(T,\mathbf{d}))}$ and polynomial jet diameter weights $(1 + \mathrm{diam}(X))^{N_{\mathrm{jet}} q_j}$ are absorbed by $e^{-\frac{1}{2}\mu_k d_e}$ on every tree edge!
- **Zero-Source Sector ($\eta = 0$, `RegularMajoranaLogRep.lean: interaction_g2_zero_source_beats_twelfth_allowance`)**:
  - For $n = 1$, $\Phi_v^{(1)}(U) = -\langle W_{k,v}(U,\psi;0)\rangle_{M_k(U)} - (U \mapsto \mathbf{1})$ has flat value $0$ and full box Hessian $\mathcal{Q}_{\Phi_v}$ routed to $Q_k^{\mathrm{ferm}}(U)$ (`H-06`). By Proposition R2.6 (exactly as in Step 2), its cubic Taylor remainder satisfies $\|\rho_{\Phi_v}\|_{\mathrm{jet},o_v} \le C_{W,1}(L_k,\gamma_k)\, \varepsilon_{W,k}^{(0)} t_k^3 \le C'_{W,1} g_k^2 (g_k^3 M_k^3) = C'_{W,1} g_k^5 M_k^3 \ll g_k^3 M_k^3$!
  - For $n \ge 2$, each tree carries $(\varepsilon_{W,k}^{(0)})^n \le (C_{W,0} g_k^2)^n$, so for $C_{\mathrm{tree}} C_{W,0} g_k^2 \le \frac{1}{2}$ the sum over $n \ge 2$ is bounded by $2 (C_{\mathrm{tree}} C_{W,0})^2 g_k^4 \le C_{\mathrm{tree},2} g_k^4 \ll g_k^3$!
- **Non-Zero Even External Sources ($|K| = 2m \ge 2$, `RegularMajoranaLogRep.lean: interaction_g2_coupled_source_beats_twelfth_allowance`)**:
  Under the coupled source-radius bound $(C_{\mathrm{src}} r_{\mathrm{src},k})^2 \le \frac{1}{2} g_k \le \frac{1}{2}$, summing over all non-zero even external source degrees $2m \ge 2$ ($m \ge 1$) at any interaction order $n \ge 1$ (where vertex coupling is $\le C_{W,0} g_k^2$) gives
  $$\sum_{n=1}^{\infty} (C_{\mathrm{tree}} C_{W,0} g_k^2)^n \sum_{m=1}^{\infty} \bigl(C_{\mathrm{src}} r_{\mathrm{src},k}\bigr)^{2m} \le 2 C_{\mathrm{tree}} C_{W,0} g_k^2 \cdot \frac{\frac{1}{2} g_k}{1 - \frac{1}{2} g_k} \le 2 C_{\mathrm{tree}} C_{W,0}\, g_k^3!$$
  Combining $\eta = 0$ ($O(g_k^5 M_k^3) + O(g_k^4)$) and $2m \ge 2$ ($O(g_k^3)$) yields $B_{\mathrm{cum},k} \le C_{\mathrm{cum}}(L_k,\gamma_k)\, g_k^3 (1 + |\log g_k|)^{3 q_0}$.

#### Step 5: Closing the `2 < 11/5 < 3` Exponent Sandwich into $\frac{1}{4}\varepsilon_{\mathrm{allow},k}$

Summing the three sectors yields $\|A_k^{\mathrm{reg}}\|_{\mathrm{Rep},h_k,r_{\mathrm{src},k}} \le C_{\mathrm{body}}(L_k,\gamma_k)\, g_k^3 (1 + |\log g_k|)^q$ with $q = 3 q_0$. Against $\varepsilon_{\mathrm{allow},k} = g_k^{11/5}$, the spare exponent $3 - \frac{11}{5} = \frac{4}{5} > 0$ gives

$$\frac{\|A_k^{\mathrm{reg}}\|_{\mathrm{Rep},h_k,r_{\mathrm{src},k}}}{\varepsilon_{\mathrm{allow},k}} \le C_{\mathrm{body}}(L_k,\gamma_k)\, g_k^{4/5} \bigl(1 + |\log g_k|\bigr)^q \le \frac{1}{4} \qquad \forall\, g_k \in (0, g_\star(L_k,\gamma_k)]$$

(`RegularMajoranaLogRep.lean: cubic_beats_quarter_eleven_fifths, master_body_rep_producer_closure`). $\blacksquare$

---

## 4. Formal Lean 4 Kernel Audit & Zero-Float Rational Verifier Cross-Reference

| Mathematical Pillar / Negative Control | Lean 4.19.0 (`RegularMajoranaLogRep.lean`, `30` theorems, `--trust=0`) | Exact Rational Verifier (`verify_regular_majorana_body_activities.py`) |
| :--- | :--- | :--- |
| Quadratic subtraction -> cubic $O(t^3)$ remainder & vanishing $\le 2$ jets | `JetWithCubicRem.quadSubtracted_eq_cubic_rem`, `Poly4.subQuad_vanishing_jets` | `regular_activity_cubic_remainder` in `Q[t]/(t^6)` |
| Even parity $f(-t) = f(t)$ kills odd jets -> pure quartic $O(t^4)$ | `Poly4.even_kills_odd_jets`, `even_quad_subtracted_is_quartic`, `symAvg_even` | `rooted_vacuum_and_linear_zero` across $V_c \in \{3,4\}$, $\sigma = \pm 1$ |
| Reality from $\Gamma_5$-Hermiticity & paired spectrum $(1 \pm z)(1 \pm \bar{z}) > 0$ | `CInt.paired_one_add_re_pos`, `paired_one_sub_re_pos`, `Gamma5Herm2.shifted_det_pos_paired`, `symWordPair_im_zero` | `paired_polymer_activity_strictly_real` on non-normal `QComplex` blocks |
| Physical $O(g_k^2)$ 4-gluino interaction ($n=1$ $O(g^5 M^3)$, $n\ge 2$ $O(g^4)$, $m\ge 1$ coupled source $O(g^3)$) | `interaction_g2_zero_source_beats_twelfth_allowance`, `interaction_g2_coupled_source_beats_twelfth_allowance` | `verify_rep_producer_inequality_and_nc2_nc3` (`b_cum_n1_rem`, `b_cum_n2`, `b_cum_src`) |
| Three-sector $\frac{1}{4}\varepsilon_{\mathrm{allow}}$ closure | `geomHomSum_telescope`, `geomHomSum_le_two_pow`, `three_sector_quarter_allowance_closure`, `master_body_rep_producer_closure` | `quarter_allowance_closure` at $g_k = s^{-5}$ ($s \in \{2000,3000,4000\}$) |
| **NC1**: Volume-global $|f_k - 1| < 1$ fails at large $V_c$ ($V_c |e_{\mathrm{loc}}| > 1$) | `nc1_volume_global_near_one_fails_at_vol17` | `NC1` on $V_c = 12$ coupled ring ($12 |e_{\mathrm{cell}}| > 1$, $|f_k - 1| > 2$) |
| **NC2**: Unsubtracted $F^2$ quadratic curvature violates $g_k^{11/5}$ | `nc2_unsubtracted_quadratic_exceeds_allowance` | `NC2` showing $C_{\mathrm{quad}} g_k^2 / g_k^{11/5} = C_{\mathrm{quad}} s \gg 1/4$ |
| **NC3**: Omitting cover or factorial multiplier undercounts `Rep` jet norm | `nc3_omitting_cover_or_factorial_undercounts` | `NC3` on explicit 6th jet derivative of 4-cell polymer |
| **NC4**: Odd-degree source leakage violates body source evenness | `nc4_wick_evenness_forbids_odd_sources` | `NC4` via 14-generator Grassmann Berezin integral (`64` external masks) |
