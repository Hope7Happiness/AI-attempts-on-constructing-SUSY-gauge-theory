# Full `Sweep` group in the donor: uses, thermal-group replacement, local terms, all-axis antiperiodicity

Issue #305, route `adjoint_overlap`, C15 row "symmetry laws" (residual L6'). Human operator: Li Botao. Author: Claude subagent W18 (Anthropic); host re-check of §3.2 (2)–(3) (reflection lifts), §3.4 term counts, the donor seam (`YM/CF/Lattice/Frame.lean`:26–27, 37). Proposed for distinct non-Claude review; no gate claimed.

## 0. Notation

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, paths relative to `YM/CF/` unless full; `J/Smokestack` = `YM/SU5/FiniteGaugeData/Marked/Journey/Smokestack.lean`; `API` = `Vp929/Stage/API.lean`. Route (`n1/research/overlap_adjoint_20261205/`): [mc] `measure_and_chiral.md`, [sm] `spectral_mass.md`, [fa] `free_anchor.md`, [fh] `flat_holonomy.md`, [rn] `reflected_null_direction.md`, [e01] `e01_symmetry_audit.md`, [vo] `verify_overlap.py`, [cab] [centre_anchored_block.md](centre_anchored_block.md), [os] [one_step_identity.md](one_step_identity.md), [bm] [blocked_mass_law_and_index.md](blocked_mass_law_and_index.md), [rp] [donor_rp_mechanism.md](donor_rp_mechanism.md), [cf] [coupling_flow_and_extraction.md](coupling_flow_and_extraction.md), [c15] [c15_transfer_map.md](c15_transfer_map.md), [sd] [source_density_and_vacuum_bound.md](source_density_and_vacuum_bound.md), [au] `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md`.

\(\tau\in\mathrm{Axis}\): donor index of the route's temporal axis; \(\tau=3\) in [vo 36–48, 98] (`gamma[3]` \(=\gamma_4\)), [rp 53]; \(\tau=0\) in [cf 77–83], [sd 9]; every statement below holds for either value.
\(P_{\rm th}:=\{s:\mathrm{Signed}\mid s.\mathrm{perm}\,\tau=\tau\}\); \(|\mathrm{Signed}|=|B_4|=384\), \(|P_{\rm th}|=96\) (equal spatial periods, [e01 20]); \(H:=\{k:\mathrm{Sweep}\,n\mid k.s\in P_{\rm th}\}\), \(Q_{\rm th}\,k:=(k.s.\mathrm{perm}\,\tau=\tau)\).

## 1. Uses of `Sweep`

### 1.0 Requirement

`Spire/Pianos.lean`:9 `structure Sweep (N:Side) where` (s : Signed, b : Site N, charge : Bool; law 14–21). `Spire/Eager.lean`:39 `T(s:Finset Axis):Signed:=⟨Equiv.refl _,fun i=>decide (i∈s)⟩` (reflections); :20 `hP(i j:Axis)(h:i≠j): Z (X (Equiv.swap i j))`, lift :21 `x:=gammaOp i - gammaOp j; let y:= x*grading`; spin lift for every Signed (:15 `combo_one`). `Scree/Brief.lean`:62 `face (s:Sweep n):Q s→∀ U,JetS s.s s.charge (detX s.s) U→`; `Dark` face 73–75. `Ione/Cover.lean`:49 `abbrev Utrue : Sweep n→Prop:= fun _=>True`. `Vp929/Budget/Correction.lean`:38 `inc : IncX Utrue F.1 p h a`, :39 `dark : Dark Utrue F.2 p h a`. `Bloom/Apse.lean`:45 `buoy: IncX Ione.Utrue R.F R.p w₀ v`, :47 `nite:Dark Ione.Utrue …`.

### 1.1 Bookkeeping

(B1) Averaging: `Ione/Cover.lean`:42 `writ_E(R:RegBudget n):RegBudget n:= plight_C n • (∑ i:Sweep n,base_Q i R)`; `Ione/Mesh.lean`:58 `plight_C(n:Side):ℝ:=(Fintype.card (Sweep n):ℝ)⁻¹`; :55 `Sym_P(R:RegBudget n):Prop:=∀ s:Sweep n,base_Q s R=R`; `Cover.lean`:45 `spin_E`, :48 `sure_c`, :50 `(q:Sym_P F):IncX Utrue F P h a`, :66 `(v:Sym_P (numbD R))(t:0 ≤ h): IncX Utrue (writ_E R)` (quadratic part averaged; `numbD R` symmetric); `Ione/Jost.lean`:41 `Sym_a`, :42 `Sym_M`, :44 `writ_K(K:Cusp n):Cusp n:=plight_C n • (∑ s:Sweep n,force_V s K)`; `Ione/Lean.lean`:44 `ZealQ`, :45 `addT`. `Cover.lean`:79 `light_D`:
\[
\mathrm{exponentL}(\mathrm{writ\_E}\,R)(V)=|\mathrm{Sweep}|^{-1}\sum_i\mathrm{suit\_Y}(i)^{-1}\,\mathrm{exponentL}(R)(\mathrm{flashA}\,i\,V),
\]
\[
\mathrm{exponentL}(\mathrm{writ\_E}\,R)=\mathrm{exponentL}(R)\ \Leftarrow\ \mathrm{exponentL}(R)(\mathrm{flashA}\,i\,V)=\mathrm{suit\_Y}(i)\,\mathrm{exponentL}(R)(V)\ \ \forall i\ \text{averaged}.
\]
(B2) `.face` pass-through: `Beau/Chair.lean`:53, 58; `Bloom/Apse.lean`:57, 59, 64; `Hype/Quiet.lean`:64; `Py/Costs.lean`:54; `Sere/Pivot.lean`:94; `Song/Fifth.lean`:111; `Song/Shape.lean`:74, 78; `Vp929/Budget/Arith.lean`:40–42, 71; `Vp929/Contour/Halo.lean`:62, 75; `Vp929/Canon/Squires.lean`:39; `Vp929/Canon/Rime.lean`:68; `Vp929/Match/Pickup.lean`:94; `Vp929/Pre/Ambit.lean`:42; `Vp929/Pre/Azure.lean`:120; `Vp929/Pre/Inscribe.lean`:138, 166–168; `Vp929/Phase/Purse.lean`:90.
(B3) Hub sets: `Haro/Tacit.lean`:16 `liveB (S:Finset (Hub n)):Prop:=∀ g:Sweep n,S.image (moveHub g)=S`; `Scree/Brief.lean`:14 `OrbHub … univ.image fun a:Sweep n=>moveHub a v`.
(B4) Translations: `Taxi/Lilt.lean`:86 `shiver` (`dryT F (o+(assembly n).embed x) i j=dryT F o i j`), :93 `voteB`.

### 1.2 Substantive: marginal fermion normal form (one kinetic coefficient)

`IncX (fun _=>True)` → `Haro/Tacit.lean`:34 `Kred{h v:ℝ}(p:Scree.IncX (fun _=>True) F T h v): Cred F S` (via `Facet/Gust.lean`:53 `glacial`) → :19 `Cred … :=∀ k:Sweep n,∀ U,JetS k.s k.charge (detX k.s) U` → :22 `lemma jus : AxisB (StackL F S)` (seam phase :25 `Rush.fee (periods n Q.t-periods n (castX k).t)`) → `Haro/Lantern.lean`:14, :24 `issue_p (k: Monos F): AxisP (heroP F)`; `Tacit.lean`:36 `silver` → `Tap/Limas.lean`:10–13 `AxisP`, clause `rise` (:9 `AxSym … ∀ s:Signed,∀ b:Bool,∀ U:UNI SpinIdx,JetS s b (detX s) U`) → :59 `normalization`: `∀ i,zest j M W i=petal i ⊗ₖ zeus j M W`.
Inside: mass `potion j M W 0=0`: `Tap/Mantel.lean`:24 `first_n`, :28 `let s:=Signed.mirror i *Signed.mirror j` (double reflections). `Mantel.lean`:31 `color_r`: `∀ i, D i=petal i⊗ₖ spaX (D 0) 0`; hx :34 `let s:=Signed.mirror j * Signed.mirror k` \(\Rightarrow\mathrm{spaX}(D_i)_j=0\) (\(i\ne j\)); he :39 `let s:=Signed.mirror i * X (Equiv.swap i j)` \(\Rightarrow\mathrm{spaX}(D_i)_i=\mathrm{spaX}(D_j)_j\) (\(i\ne j\)); :44 `rw [he _ _ f]`. `Mind` (:45) uses :52 `let s:=Signed.mirror 0`, :57 `h 1 true V`. One marginal coefficient \(z=\texttt{zeus}=\mathrm{spaX}(\texttt{zest}\,0)\,0\) (`Limas.lean`:57).
Subtraction: `Tap/Breeze.lean`:8 `waveB (z:Op Slot): Pal:= (Aop-(1/2:ℂ) • 1)⊗ₖ z`; :22 `boot_wave (z:Op Slot)(i:Axis): HasDerivAt … (petal i⊗ₖ z) 0` (same \(z\) on every axis); `Haro/Weight.lean`:27 `let Z:=zeus j M W; NullW (potion j M (fun p=>W p-waveB Z))`; `Tap/Gamin.lean`:11 `plankP(N:Side)(Z:Op Slot):CrownX (N:=N):= headW N (Aop-(1/2:ℂ) • 1) Z` (site-diagonal); `Exa/Unload.lean`:18 `heroP (plankP N z) v= waveB z`; :31 `crownZ`: `NullW (potion j M (heroP (F-plankP N z)))`. Normal form: `Song/Jags.lean`:77 `mintv … :=Tap.NullW (Tap.potion k M (Haro.heroP (StackL E S0)))`; `Tap/Pallet.lean`:68–70 `NullW` (\(W_0=0\), derivative along every axis \(0\)). Counterterm: `Song/Agape.lean`:23 `ΘS(r:ℝ):= Moen.Space.rangeB SpaceM r`; :78 `treeK` with `(ℓ:∀ i:ΘS r, StackL (Q i) S= -(plankP n (riseV i)))`, Brouwer \(\Rightarrow z\in\Theta S\,r\); :65 `axeK (… uS:IncX (fun _=>True) S' p w h)(s:liveB S)`; `Jags.lean`:84 `keep_K{…}(s0:Haro.liveB S0)`; `Correction.lean`:42 `warp : Sour.BondL.mintv (treeΘ p L) j I.M F.1`. Test: `API`:46–48 `waveTest`: `projectorMind (Tap.spaX (…) 0)` (axis 0 only); `API`:49 `Canonical`.

### 1.3 Substantive: quadratic gauge normal form (one \(\beta\))

`Taxi/Rack.lean`:30 `Pant (F:RegBudget n): Prop:=∀ i:Sweep n, ∃ S: UNI SpinIdx,` → :43 `lemma era : βsP (realH T)` → `Taxi/Lilt.lean`:41 `βsP (F:RealP n) : Prop:=∀ (X0:Scree.Hub n)(s:Sweep n)` (`pin_M` :45, `quad_t` :54, charge = false) → :97 `payoutF F o a b= if a=b then lureC F else 0`: diagonal :99 `let vQ:Sweep n:=⟨s,0,false⟩`, :103 `obtain ⟨t,l,hb⟩:=extend_two a.val.1 a.val.2 a.property.ne` (a permutation carries `axes01` to plane \(a\)); off-diagonal :105 `he a b a b (Signed.mirror x)` (single reflections) → :96 `lureC (F: RealP n):ℝ:= payoutF F 0 Averaging.axes01 Averaging.axes01` → :112 `mergeT`, `Rack.lean`:73 `gloryT` (`=lureC (realH T) *((∑ x:PlaqAxes,`): isotropic Wilson quadratic form, one coefficient.
\(\beta\) shift: `Song/Fish.lean`:43 `local notation "u'"=> lureC (realH T')`, :45 `Ω … voids T'- ΘK T P R q u'`; `Beau/Merc.lean`:42, 44, 66 `let uΛ:=lureC (realH D')`; `Fish.lean`:59 `rise : ∃ (Δ:ℝ)(a:ℝ)(E:RegBudget n)` + `IncX Utrue E P v vE`, `Dark Utrue`, `mintv`; :70 `dark_F … (Qm:=Utrue)`; :77 `R.inChannels q P b0 V.1-R.inChannels q P (b0-uΛ) V.1`; `Scree/Locus.lean`:24 `beta:ℝ`, :35 `R.path.inChannels R.funds R.p R.beta V`; `Sere/Teen.lean`:83 `spark_B … with beta:=X.beta-Δ`; `Vp929/Canon/Knit.lean`:59 `shiftB … := - gaugeTest q F P / kineticC n R c`; `Taxi/Dig.lean`:61 `cash_b`, `Beau/Clin.lean`:53 `feel` (bound \(|\texttt{lureC}|\)). Ionic: `Beau/Clin.lean`:37 `(t:Pant T)`, :51 `rootB T j t v` → :45 `polo_B` → `Beau/Pour.lean`:33 `Ionic` → `Beau/Sign.lean`:36 `spark` (pot ∅ (U 1) = 0; Hessian along `IsAffineDirection` = 0). Test: `API`:41 `transverse` (link axis 1, profile \(\sin(qx_0)/q\): only \(F_{01}\ne0\)); `API`:43 `gaugeTest`; `API`:49 `Canonical`.

### 1.4 No `Sweep`

Forest average `Scree/Locus.lean`:64 `(Fintype.card (Forest (ratio G)):ℝ)⁻¹ • ∑ F:Fores…` (background `seine G F` depends on \(F\), [os 66]); localization kernel `Taxi/Lane.lean`:29 `Marca:=Signed×Finset Axis`, :38 `motto(o q:Site n):ℝ:= fs*∑ i:Marca,` (\(B_4\)-invariant by construction); `Taxi/Camp.lean`:66 `hotLow`, :73 `hotMax`; `API`:37 `matter : ∃ n : ℕ, Odd n ∧ q = n*(Real.pi / s.val)` (boundary condition).

### 1.5 Classification

| use | kind |
|---|---|
| B1–B4 | bookkeeping |
| 1.2 | substantive: isotropic marginal fermion term; unique normal form (`normalization`, `excise`, `mintv`); one counterterm \(z\) (`treeK`); one test axis |
| 1.3 | substantive: isotropic \(F^2\); one \(\beta\) (`betaK`, `lureC`); one \(\Delta\) (`PelZ.rise`, `spark_B`, `shiftB`); one test plane |
| 1.4 | none |

## 2. `Utrue` \(\mapsto Q_{\rm th}\)

### 2.1 Verbatim (\(\Sigma_{\rm Sweep}\mapsto\Sigma_H\), \(\forall s:\mathrm{Sweep}\mapsto\forall s\in H\), \(\forall s:\mathrm{Signed}\mapsto\forall s\in P_{\rm th}\))

V1: `Brief.lean`:60–62, 73–75; `Correction.lean`:37–42 with \(Q_{\rm th}\); `Apse.lean`:44–47. V2: `Cover.lean`:42–79, `Jost.lean`:41–44, `Lean.lean`:44–45 with \(\texttt{plight\_C}\mapsto|H|^{-1}\); \(H\) a subgroup (permutations fixing \(\tau\) closed under `Pianos.lean`:14–21); premise of `light_D` (\(H\)-covariance of \(\mathrm{den}'_j\)): [cab] Cor. 6. V3: `Tacit.lean`:16, 19, 22, 34, 36; `Lantern.lean`:14–24 (\(\mathrm{AxisB}_{\rm th}\Rightarrow\mathrm{AxisP}_{\rm th}\); flipL `Lantern.lean`:21 total inversion \(\in P_{\rm th}\)). V4: `first_n` (`Mantel.lean`:24, 28); hx (:32–37); `Mind` (:52, 57; \(0\mapsto\tau\) for the temporal coefficient). V5: `Limas.lean`:22 `Psy`; `Breeze.lean`:10 `symWave`, :22 `boot_wave`, :36 `wave_z`; `Pallet.lean`:68–71; definitions `Jags.lean`:77, `Sign.lean`:36, `Pour.lean`:33. V6: `Lilt.lean`:45, 54, 86, 93; `betaK` off-diagonal (:105); `Lane.lean`:29–38; `Locus.lean`:62–65; `Camp.lean`:66, 73.

### 2.2 Modification

M1. `color_r` (`Mantel.lean`:31): he (:39) only for \(\mathrm{swap}\,i\,j\in P_{\rm th}\) (\(i,j\ne\tau\)):
\[
D_i=\mathrm{petal}\,i\otimes z_{o(i)},\qquad z_s=\mathrm{spaX}(D_\sigma)\,\sigma\ (\sigma\ne\tau),\qquad z_t=\mathrm{spaX}(D_\tau)\,\tau .
\]
M2. `normalization` (`Limas.lean`:59): \(\forall i,\ \texttt{zest}_i=\mathrm{petal}\,i\otimes z_{o(i)}\); `zeus` (:57) \(\mapsto(z_t,z_s)\).
M3. `excise` (`Weight.lean`:27), linearity of potion and `Breeze.lean`:22:
\[
\partial_i\,\mathrm{potion}(W-\mathrm{waveB}\,z_s)|_0=\mathrm{petal}\,i\otimes(z_{o(i)}-z_s)=\delta_{i\tau}\,\mathrm{petal}\,\tau\otimes(z_t-z_s);
\]
NullW \(\iff z_t=z_s\). Needed: \(C_\tau(y)\) with \(\mathrm{potion}(C_\tau y)(0)=0\), \(\partial_i\mathrm{potion}(C_\tau y)|_0=\delta_{i\tau}\,\mathrm{petal}\,\tau\otimes y\), \(\mathrm{AxisP}_{\rm th}\). `plankP` site-diagonal \(\Rightarrow\mathrm{heroP}(\mathrm{plankP}\,z)=\mathrm{waveB}\,z\) constant in \(p\) (`Unload.lean`:18), \(\partial_i\) isotropic (`Breeze.lean`:22) \(\Rightarrow C_\tau\notin\mathrm{span}\,\mathrm{plankP}\). Construction of \(C_\tau\) in the GW `potion` framework open.
M4. `crownZ` (`Unload.lean`:31), `excels` (`Weight.lean`:34), `axeK` (`Agape.lean`:65), `treeK` (:78): \(z\in\Theta S\,r\mapsto(z_t,z_s)\in\Theta S\,r\times\Theta S\,r\); \(\ell\) gains a \(C_\tau\) component; Brouwer on the product ball.
M5. `zeus_cost` (`Breeze.lean`:39): per orbit.
M6. `waveTest` (`API`:46–48): an axis of the other orbit; `Canonical` (`API`:49): two wave conditions.
M7. `betaK` (`Lilt.lean`:97): diagonal step (:99, :103) only for \(s\in P_{\rm th}\):
\[
\mathrm{payoutF}\,F\,o\,a\,b=\delta_{ab}\,\mathrm{lureC}_{o(a)},\qquad o(a)=E\ (\tau\in a),\ M\ (\text{else});
\]
`lureC` (:96) on `axes01` \(=\mathrm{lureC}_E\) if \(\tau\in\{0,1\}\), else \(\mathrm{lureC}_M\); second constant on a plane of the other orbit.
M8. `mergeT` (`Lilt.lean`:112), `gloryT` (`Rack.lean`:73), `cash_b` (`Dig.lean`:61), `feel` (`Clin.lean`:53): two terms each.
M9. `Fish.lean`:43–45, 59, 77; `Merc.lean`:42–66; `Locus.lean`:24, 35; `Teen.lean`:83; `Knit.lean`:59: \(\beta\mapsto(\beta_E,\beta_M)\), \(\Delta\mapsto(\Delta_E,\Delta_M)\); `inChannels` anisotropic Wilson channel; `gaugeTest` (`API`:41, 43: \(F_{01}\) only) needs a second test plane.
M10. Seam phase `Tacit.lean`:25: donor seam in every axis (`Lattice/Frame.lean`:27 `seam … := if x i=cut i then -1 else 1`); route seam temporal only [au 80–87].
M11. `Frequency` (`API`:33–37) \(\mapsto(q_g,q_t,q_s)\) [cf 77–83].

### 2.3 Fail on the route density

F1. Every statement with `Utrue`, \(\forall s:\mathrm{Sweep}\) or \(\forall s:\mathrm{Signed}\) applied to \(\mathrm{den}'_j\): `IncX`/`Dark` (`Correction.lean`:38–39, `Fish.lean`:59, `Apse.lean`:45–47), `Pant`, `βsP`, `Sym_P`, `Sym_a`, `liveB`, `Cred`, `AxisB`, `AxSym`: a time–space transposition maps BC (A,P,P,P) to another BC [cab (L6')]; for \(L_\tau\ne L_\sigma\) not a lattice map ([cab] D3: \(L_{\rho(\mu)}=L_\mu\)); `Cover.lean`:79: averaging over Sweep changes the represented exponent.
F2. One-coefficient conclusions fail: `color_r`, `normalization`, `excise`, `crownZ`, `treeK`, `betaK`, `mergeT`, `gloryT`. \(P_{\rm th}\)-invariant, not \(B_4\)-invariant: \(\sum_\mu c_{o(\mu)}\lambda^TC\gamma_\mu\partial_\mu\lambda\) (\(c_t\ne c_s\)), \(\sum_P\beta_{o(P)}\mathrm{tr}F_P^2\) (\(\beta_E\ne\beta_M\)).

## 3. Local terms of dimension \(\le4\), \(P_{\rm th}\) vs \(B_4\)

### 3.1 Setting

\(C=\mathrm{spinJ}^{-1}\mathrm{chir}\) [vo 36–48]; \(G=P_{\rm th}\ltimes\) translations \(\times\) charge \(\times\) gauge, \(\mathbb Z_4\) under its condition ([cab]; [bm 46–67]); lifts: reflection \(r_a\): \(S_a=i\,\mathrm{chir}\,\gamma_a\); transposition \((a\,b)\): \(S_{ab}=i(\gamma_a-\gamma_b)\mathrm{chir}/\sqrt2\) ([cab] Cor. 6; [e01 20]).

### 3.2 Spin facts (numerical: `sym_count.py`, `sym_check2.py`, `sym_check3.py`)

(1) \(S_a^TCS_a=C\), \(S_{ab}^TCS_{ab}=C\). (2) \(S_a^{-1}=-i\gamma_a\mathrm{chir}\), \(S_a^{-1}\gamma_eS_a=\gamma_a\mathrm{chir}\gamma_e\mathrm{chir}\gamma_a=-\gamma_a\gamma_e\gamma_a=(-1)^{\delta_{ae}}\gamma_e\). (3) \(S_a^{-1}\Gamma_BS_a=(-1)^{[a\in B]}\Gamma_B\). (4) \(S_g^T(C\Gamma)S_g=CS_g^{-1}\Gamma S_g\). (5) \((C\Gamma_B)^T=+C\Gamma_B\) (\(|B|\in\{1,2\}\)), \(-C\Gamma_B\) (\(|B|\in\{0,3,4\}\)). (6) \([\mathrm{chir},J]=0\Rightarrow\mathrm{chir}\,C=C\,\mathrm{chir}\).

### 3.3 Grassmann constraints

\(\lambda^TM\lambda=-\lambda^TM^T\lambda\): only antisymmetric \(M\) without derivatives; \(\int\lambda^TM\partial\lambda=\int\lambda^TM^T\partial\lambda\): only symmetric \(M\) with one derivative (antisymmetric part a total derivative).

### 3.4 Term by term

dim 0: constant (1, 1). dim 2: \(\mathrm{tr}F_{\mu\nu}=0\) (su(2)). dim 3: \(\lambda^TC\Gamma_B\lambda\), \(|B|\in\{0,3,4\}\); \(r_a\)-invariance \(\forall a\Rightarrow B=\emptyset\): \(\lambda^TC\lambda\) (1, 1); \(\mathbb Z_4\) (\(\lambda\mapsto i\,\mathrm{chir}\,\lambda\)): \((i\,\mathrm{chir})^TC(i\,\mathrm{chir})=-\mathrm{chir}\,C\,\mathrm{chir}=-C\): odd; \(\nu\in4\mathbb Z\) on supp \(w\) \(\Rightarrow m_{\rm out}=Z_mm_{\rm in}\) [bm 46–67].
dim 4 gauge: \(\sum c_{\mu\nu\rho\sigma}\mathrm{tr}F_{\mu\nu}F_{\rho\sigma}\); \(r_a\): \(F_{\mu\nu}\mapsto(-1)^{[a\in\{\mu,\nu\}]}F_{\mu\nu}\) \(\Rightarrow\) every axis an even number of times \(\Rightarrow\{\rho,\sigma\}=\{\mu,\nu\}\): \(\sum_Pc_P\mathrm{tr}F_P^2\) (\(\varepsilon\)-term excluded); plane orbits: \(B_4\) 1; \(P_{\rm th}\) 2 / 4 / 6 (three / two equal / distinct spatial periods) (= [e01 57–61]); Reynolds rank \(B_4\) 1, \(P_{\rm th}\) 2. Equal spatial periods:
\[
\beta_E\sum_{a\ne\tau}\mathrm{tr}F_{a\tau}^2+\beta_M\sum_{a<b;\ a,b\ne\tau}\mathrm{tr}F_{ab}^2 .
\]
dim 4 fermion: \(\lambda^TC\Gamma_BD_\mu\lambda\), \(|B|\in\{1,2\}\); \(\Gamma=\gamma_\nu\): \((-1)^{[a=\nu]+[a=\mu]}=1\ \forall a\Rightarrow\nu=\mu\); \(\Gamma=\gamma_\nu\gamma_\rho\) (\(\nu\ne\rho\)): \((-1)^{[a\in\{\nu,\rho\}]+[a=\mu]}=1\ \forall a\) impossible; \(\sum_\mu c_\mu\lambda^TC\gamma_\mu D_\mu\lambda\), axis orbits \(B_4\) 1; \(P_{\rm th}\) 2 / 3 / 4; Reynolds rank \(B_4\) 1, \(P_{\rm th}\) 2; \(\mathbb Z_4\): \((i\,\mathrm{chir})^TC\gamma_\mu(i\,\mathrm{chir})=-C\,\mathrm{chir}\gamma_\mu\mathrm{chir}=C\gamma_\mu\): even.
dim \(\ge5\): \(\lambda^TC\sigma_{\mu\nu}F_{\mu\nu}\lambda\), \(\lambda^TCD^2\lambda\) (5), \((\lambda^TC\Gamma\lambda)^2\) (6). Charge: \(\bar U=\varepsilon U\varepsilon^{-1}\), \(\varepsilon=i\sigma_2\): constant gauge transformation, no constraint. Translations: constant coefficients.

### 3.5 Counts

| term | \(B_4\) | \(P_{\rm th}\) (3 eq / 2 eq / distinct) | \(\mathbb Z_4\) |
|---|---|---|---|
| 1 | 1 | 1 / 1 / 1 | + |
| \(\lambda^TC\lambda\) | 1 | 1 / 1 / 1 | − |
| \(\mathrm{tr}F_P^2\) | 1 | 2 / 4 / 6 | + |
| \(\lambda^TC\gamma_\mu D_\mu\lambda\) | 1 | 2 / 3 / 4 | + |

### 3.6 Running parameters

Donor (\(B_4\)): \((\Delta,z)\), \(z\in\mathrm{SpaceM}_{\rm route}=\mathbb R1_3\) ([c15] coupling row; [cf 68–75]); \(m\) fixed by \(\mathbb Z_4\). \(P_{\rm th}\), equal spatial periods: \((\Delta_E,\Delta_M,z_t,z_s)\), extra 2 (\(\beta_E/\beta_M\), \(c_t/c_s\)); \(\lambda\mapsto a\lambda\) multiplies every \(c_\mu\) by \(a^2\), does not absorb \(c_t/c_s\). Two equal: extra \((4-1)+(3-1)=5\); distinct: \((6-1)+(4-1)=8\).

### 3.7 Generation

[au 80–87]: seam = \(\mathbb Z_2\) connection, plaquette sign product 1 (flat), pure \(\mathbb Z_2\) gauge on supports not winding in time; anisotropy sources: winding supports, range tails \(256(511/512)^k\) [au 186–191], \(L_\tau\ne L_\sigma\). Magnitudes not computed.

## 4. Equal periods, antiperiodic in all four axes

### 4.1 Group

\(L_\mu=L\Rightarrow L_{\rho(\mu)}=L_\mu\ \forall R\in B_4\): \(\mathfrak A\supset B_4\ltimes\) translations (\(a\equiv\mathbb 1-R\mathbb 1\bmod3\)) ([cab] D3). Fermion sign
\[
\varsigma_g(x)=\prod_\mu(-1)^{\lfloor(Rx+a)_\mu/L\rfloor},\qquad 0\le x_\mu<L
\]
([cab] D3 per axis); \((Rx+a)_\mu=3Y_\mu+s_\mu\), \(s_\mu\in\{0,1,2\}\): \(\lfloor(3Y_\mu+s_\mu)/(3L^c)\rfloor=\lfloor Y_\mu/L^c\rfloor\Rightarrow\varsigma_g(x)=\hat\varsigma_{\hat g}(X)\) ([cab] Lemma 1 per axis). \(S_R\in\langle i\,\mathrm{chir}\,\gamma_\mu,\ i(\gamma_\mu-\gamma_\nu)\mathrm{chir}/\sqrt2\rangle\), \(S_R^TCS_R=C\) (§3.2) \(\Rightarrow M_g\in\mathfrak G_C\). [cab] Theorem 8 per axis: \(L\in3\mathbb Z\Rightarrow\) cells avoid every fine seam. [cab] Cor. 6, \(\forall g\in\mathfrak A\): \(\mathrm{den}'_j(\hat\sigma^{(j)}V)=\Gamma_j(M^{(j)})\,\mathrm{den}'_j(V)\), group \(B_4\ltimes\) translations \(\times\) charge (`Pianos.lean`:9–21): (L6') removed at the level of \(\mathrm{den}'_j\). Size: \(L\in2\cdot3^J\mathbb Z\); even \(L\): [mc 145] \(\mathrm{Pf}(C)=(-1)^{|\Lambda|}=1\), [mc 299–311] \(\sin p_\mu\ne0\) for \(p_\mu=(2n_\mu+1)\pi/L\); \(3^J\mid L\): Theorem 8 at each of \(J\) levels.
Donor match: `Lattice/Frame.lean`:27 seam in every axis, :15, :23 one `Side`; the `band` theorem literally [au 75–78]; temporal-only extension [au 80–87; mc 19] not needed. `Frequency`: `API`:37, odd \(qL/\pi\), all axes antiperiodic \(\Rightarrow\) one \(q\); `Canonical` (`API`:49), `betaK`, `normalization` verbatim.
Open: activity-class covariance [os 68]; Forest vs Sweep (`Locus.lean`:62–65; [os 66]); [cab] Theorem 2 with seams in all four axes not re-proved.

### 4.2 Route results and time-only antiperiodicity

| file:lines | content | all-axis APBC, even \(L\) |
|---|---|---|
| mc 19 | temporal-only seam extension [au 80–87] | not needed |
| mc 25–26 | time antiperiodic, space periodic | replaced |
| mc 83 | real seam signs | real; [au 130–131] covers both |
| mc 145 | \(\mathrm{Pf}(C)=(-1)^{|\Lambda|}=1\), even temporal extent | holds |
| mc 299–311 | \(p_j=2\pi n_j/N_j\), \(p_4=(2n_4+1)\pi/N_4\); uses \(\sin p_4\ne0\) | \(p_j\mapsto(2n_j+1)\pi/L\); \(\sin p_4\ne0\) unchanged |
| mc 541 | RP not proved | unchanged |
| sm 90–92, 108–112 | \(\mathrm{Pf}(CD_1)=1\), \(|\Lambda|\) even | BC-independent |
| fa 13–21 | \(p_j\) periodic, \(p_4\) antiperiodic | line 20 changes; not used in the bound |
| fa 91–94 | \(\mathrm{overlap}^\dagger\mathrm{overlap}\ge\sin^2p_4/4\cdot1_4\) | verbatim |
| fa 130–148 | sine product in \(p_4\) | verbatim |
| fh 17 | \(\mathrm{Pf}(C)=1\) | holds |
| fh 26–27 | \(2^4\) example, directions 1–3 periodic | BC-specific; recompute |
| rn 5, 50 | thermal \(6^4\), space periodic; spatial momentum \((\pi,0,0)\) | \((2n+1)\pi/6\not\ni\pi,0\): certificate does not transfer; negative reflected form open |
| rp 76; A2 (rp 101) | four-axis Cauchy–Schwarz/chessboard, `J/Smokestack`:28 `fund (a:Axis)(z:ℤ)(f:Mark (K.c m))`, :140 `(univ:Finset Axis).card=4` | donor frame; subject to per-axis B1–B6 |
| rp A2, route BC | spatial `fund` with periodic gluino | not supplied; "verbatim" covers the temporal axis only |
| rp B1 | \(\Theta\chi=C\gamma_0\chi(\theta x)\) | per-axis analogue needed |
| cf 52–66 | \(c_N\) "all antiperiodic" vs "route BC" | "all antiperiodic" column applies |
| cf 68–75 | \(\mathrm{SpaceM}_{\rm route}\) dim 1, one \(z\) | valid |
| cf 77–83 | no single \(q\); \((q_g,q_t,q_s)\) | single \(q\) |
| c15 coupling row | `Frequency.matter` does not transfer | transfers |
| sd 9, 76–79, 84–89, 98–107 | antiperiodic in \(x_0\) only; \(s=\sin(\pi/N_0)\); temporal twist | verbatim; spatial antiperiodicity unused |
| e01 20, 57–61 | \(P_{\rm th}\); orbits 6/4/2 | \(B_4\); one orbit |
| cab D3, Lemma 1, Cor. 6, (L6'), Thm 8 | temporal signs; \(P_{\rm th}\) covariance | per axis; \(B_4\); (L6') removed |

Open (§1–4): \(C_\tau\) in the GW `potion` framework (M3); two-parameter `treeK`; whether and how much anisotropy is generated (winding supports, range tails, \(L_\tau\ne L_\sigma\); locality fails where \(L^c_\tau=O(1)\)); activity-class covariance [os 68]; negative reflected form under all-axis APBC (rn); whether the route target needs a thermal geometry (`thermal_*` files not read); BC dependence of [bm] not audited; spatial `fund` with periodic gluino (a periodic Grassmann trace inserts \((-1)^F\)) not checked against the donor `Metered` construction; `twist (twoU U false)` acting as spin only on `Pal` (type-level form of F2) not verified; `Forest` definition not located; Brouwer on the product ball (`Moen.Space.bow`) not read; matching of `s`/`More s` (`API`:36–37) to \(L\) not checked.
