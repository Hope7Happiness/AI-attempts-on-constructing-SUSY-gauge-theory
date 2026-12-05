# Donor single-step closure (C15 analogue) and its adjoint-overlap transfer map

Issue #305, route `adjoint_overlap`, gate C15. Human operator: Li Botao. Extraction: Claude subagent (Anthropic); host spot-check of `YM/CF/Operator/Series.lean:72-75`, `YM/CF/Operator/Gap.lean:198-200`, `YM/CF/Tulip/Cloud.lean:24-27`, `YM/CF/Vp929/Stage/API.lean:122-126` against the donor blobs. Source audit only; no gate is claimed.

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`. Tags: `[A]` `YM/CF/Vp929/Stage/API.lean`, `[I]` `…/Stage/Issue.lean`, `[Fa]` `…/Stage/Factory.lean`, `[Ma]` `…/Stage/Manufacture.lean`, `[Pl]` `…/Stage/Plant.lean`, `[In]` `…/Stage/Institute.lean`, `[Mt]` `…/Stage/Mantel.lean`, `[Bh]` `…/Stage/Branch.lean`, `[Sp]` `…/Stage/Spine.lean`, `[Re]` `…/Stage/Real.lean`, `[Th]` `…/Stage/Thatch.lean`, `[Lo]` `YM/CF/Scree/Locus.lean`, `[Br]` `YM/CF/Scree/Brief.lean`, `[Tu]` `YM/CF/Scree/Tune.lean`, `[Co]` `YM/CF/Vp929/Budget/Correction.lean`, `[Mk]` `YM/RG/Masks.lean`, `[Ac]` `YM/RG/Activities.lean`, `[Hi]` `YM/RG/History.lean`, `[Cr]` `YM/Shoot/Criteria.lean`, `[Rc]` `YM/Shoot/Reach.lean`, `[Gp]` `YM/CF/Operator/Gap.lean`, `[Se]` `YM/CF/Operator/Series.lean`, `[Ov]` `YM/CF/Lattice/Overlap.lean`, `[Cl]` `YM/CF/Tulip/Cloud.lean`, `[Me]` `YM/CF/Tulip/Metro.lean`, `[Vw]` `YM/CF/Tulip/View.lean`, `[Gd]` `YM/CF/Tulip/Guard.lean`, `[Pi]` `YM/CF/Pastry/Pie.lean`, `[Rp]` `YM/CF/Matter/Rep.lean`, `[Rf]` `YM/CF/Cubes/Refine.lean`, `[Bd]` `YM/CF/Paige/Bound.lean`, `[Pa]` `YM/CF/Vale/Palm.lean`, `[Pr]` `YM/SU5/FiniteGaugeData/LocalLimit/Transfer/Prices.lean`, `[Vo]` `YM/SU5/FiniteGaugeData/LocalLimit/Voyage.lean`.

## 1. The step theorem

\[
\texttt{assemble}\,[\mathrm{Ma}:63\text{–}75]\Rightarrow\exists S,\ \texttt{Ready}\,\delta\,C\,S
\xrightarrow{\texttt{Shop.worn}\,[\mathrm I:80\text{–}86]}\texttt{Certified}\,[\mathrm A:122\text{–}141]
\xrightarrow{\texttt{supply}\Lambda\,[\mathrm{Pl}:56\text{–}71]}\texttt{Service}\,[\mathrm A:145\text{–}151]
\xrightarrow{\texttt{appoint}\,[\mathrm{In}:51\text{–}57]}\texttt{Appointed}.
\]

Density (Fock-vector valued, \(\mathrm{Phys}\,n=\mathrm{Wave}(\mathrm{Single}\,n)\) [Lo:31,45]):

\[
\mathrm{den}_X(V)=e^{\,v-\sum\mathrm{inCh}_\beta(V)-\mathrm{pigment}_J(AV)}\;\mathrm{tank}(P_J(AV))\Big[e^{\sum_X\mathbf 1_{\rm ping}E_X(V)}\sum_{\text{disj. covers of flags}}\prod K_Y(V)\Big]\mathrm{relV}_J(AV)
\quad[\mathrm{Lo}:9\text{–}14,35\text{–}45],
\]

\(Z_X=\int\langle\mathrm{mateK},\mathrm{den}_X\rangle\,d\,\mathrm{city}\) [Lo:48–50]; step \((\mathcal SX')(V)=\int dW\,|\mathrm{Forest}|^{-1}\sum_FT.\mathrm{density}_{\beta'}(W,V)\,\mathrm{scaleZ}_Q\,\mathrm{fire}(\ldots)(\mathrm{cartsL}\,\mathrm{den}_{X'}(W))\) [Lo:61–65], \(Z_X=Z_{X'}\) [Tu:12,21].

Hypotheses with \(y=x+\mathrm{billX}\), \(\mathrm{billX}=\tfrac{11\,\mathrm{casimir}}{24\pi^2}\log L\), \(\mathrm{casimir}=2NC_A\) (corrected; [fine_block_gap_sharp.md](fine_block_gap_sharp.md) T3) [Pa:16], \(d(x)=g(x)\,\mathrm{temp}(x)\), \(\mathrm{temp}(x)=x^{-1/2}e^{(\log\log x)^2}\), \(\mathrm{radiusB}(x)=\lceil(\log x)^2\rceil\) [YM/Pressure/Seeds.lean:22,25]: `Location.Request` [A:91–106], `Capsule` [I:48–54] (eventually in \(x\) [I:60–63]), `Ready` [I:68–72].

Conclusion `Certified` [A:122–141]:

1. cost: \(0.53y\le\mathrm{Re}\,b\le1.75y\), \(|\mathrm{Im}\,b|\le3y(1+\log y)^{-30}\), input \(\mathrm{Charged}(3d(x))\Rightarrow\) output \(\mathrm{Charged}(d(x)/1000)\), \(|\Delta|\le\delta(x)\);
2. analytic in \(b\);
3. real: \(\mathrm{gaugeTest}_q=\mathrm{waveTest}_q=0\), \(\mathrm{den}_Z=\mathcal S(X)\) a.e., \(|\mathrm{Re\,off}-\mathrm{Re}\,v|\le C(x)|\Lambda_m|\);
4. stars: \(\|\Delta\mathrm{arr}\|\le d(x)(a+c)/4\), \(|\Delta\Delta|\le100\delta(a+c)\).

Closure: \(\hat x_i=x+i\,\mathrm{billX}\), \(\mathrm{Charged}(d(\hat x_{i+1})/1000)\Rightarrow\mathrm{Charged}(3d(\hat x_i))\) [Bh:78–81], \(\beta\in[\tfrac34,\tfrac32]\hat x_i\subset[0.53,1.75]\hat x_i\) [Sp:57–58], induction `costs` [Bh:85–91]. Pure-YM form: `Recipe.Issues.advances` [Cr:102–106].

## 2. Fermions in the step

Grassmann activities, not determinants: \(\mathrm{Cipher}=\mathrm{ribbon}(\mathrm{Single})\) [Br:17; Pi:11,20], weight \((1+\mathrm{endL})^2h^{|v|}\) [Br:27]; Berezin integral as a Fock matrix element through anticommuting \(\mathrm{drawT}_P(\pm,i)\) for a star projection \(P\) [Pi:21–31; Lo:44]; Pfaffian minors in Fock form [YM/CF/Fock/PfMinor.lean:30,52].

| property | donor statement | cite |
|---|---|---|
| gap | \(\|[T_\mu,T_\nu]\|\le e\Rightarrow H^2\ge1-30e\) | [Gp:198–200] |
| Safe | \(H^*=H,\ \|H\|\le16,\ H^2\ge\tfrac12\) | [Se:72–75] |
| admissibility | \(256e\le1/60\) on the refined lattice \(\Rightarrow\) Safe | [Cl:24–25] |
| complex slack | \(\exists r<1,e:\ \|\mathrm{slack}\,H(z)\|\le r\) on `Openc` | [Cl:26–27] |
| sign series | \(\mathrm{pol}=\tfrac A{16}\sum c_k(1-A^2/256)^k\), \(P=\tfrac12(1+\mathrm{pol})\) | [Se:18–26] |
| GW | \(\gamma_5D+D\gamma_5=2D\gamma_5D\); inverse-free \(DP_H=P^+P_H\) | [Ov:52–63] |
| chiral phase | relV, changeM, `Phase.orbit` | [Lo:29,41; YM/CF/Phase/Global.lean:91–95] |

Small/large field: flags [Mk:35–42], exact disjoint covers by forced activities \(K\) bounded by `Dark` [Br:69–75; Lo:14–15]; nothing discarded.

## 3. Representation-specific entries

SU(5) [Rp:18,35–39]; Slot \(=\mathrm{Fin}\,3\times(\Lambda^2F\oplus F)\) [Rp:19–24]; Guard in both representations [Rf:61–62]; \(H_W\) on the doubled lattice [Cl:20; Rf:13–23]; billX, billC [Pa:16–18]; \(g_{SU(5)}\) in dleaf; SpaceM/waveTest [A:39–48]; chiral phase objects; anomaly identity [YM/CF/Matter/Anomaly.lean:96–104].

SU(2) adjoint: \(b_0=\tfrac{11}3C_A-\tfrac23C_A=6\); screening/gauge ratio \(\tfrac{4/3}{22/3}=\tfrac2{11}\); \(\|1-\mathrm{Ad}\,U\|=g(\|1-U\|)\), \(g(a)=a\sqrt{4-a^2}<2a\), so at the route's cap \(\tfrac1{120}\): \(H^2\ge\tfrac12+\varepsilon_1\), \(\varepsilon_1=4.34\times10^{-6}\), a strict margin ([adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md), T1).

## 4. Transfer table

| component | donor | status | statement needed for `adjoint_overlap` |
|---|---|---|---|
| one-step interface | [A:122–151]; [I:80] | b | four clauses with the Majorana correlation and a mass coordinate; explicit \(R_0,\delta,C\) |
| closure | [Bh:78–91]; [Sp:57–58] | a | — |
| exact blocking identity | [Mt:86–87]; [Lo:61–76] | b, proved | [one_step_identity.md](one_step_identity.md) T1: \(\mathrm{den}_{j+1}=\mathsf S_j\mathrm{den}_j\) at every \(V\), all sources retained |
| partition preservation | [Tu:12–21] | a, proved | [one_step_identity.md](one_step_identity.md) T1(ii) |
| gauge blocking kernel | `YM/RG/Block.lean`:66–67 (`StepData.density`; Hark.lean is the fermion background) | b, proved | [one_step_identity.md](one_step_identity.md) T2: \(\kappa_j=\delta_{\Phi_j}\), covariance, centre, adjoint, inner charge conjugation |
| Wilson gap, sign series, GW | [Gp]; [Se]; [Ov] | a | — |
| admissibility ⇒ Safe, complex slack | [Cl:24–27]; [Rf:62] | b, proved | [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md): \(H^2\ge\tfrac12+\varepsilon_1\), \(\|H\|\le7\), \(r(\rho)<1\) for \(\rho<0.0089\); blocked `art_3`: [blocked_art_safe_certified.md](blocked_art_safe_certified.md) Safe for \(\max_P\|1-V_P\|\le1/327\) (fine \(1/2943\)), certified \(K_1\le81.1088\), \(\tfrac14M_2^2\le81.4684\), slack radius \(0.011\), locality \(\kappa\ge0.02\); all of Adm open (factor 24.5); exact fine-link involution \(\varepsilon'=\mathrm{chir}(4D'-1)\) on all of Adm (T6); centre-anchored block: [blocked_art_centre_block.md](blocked_art_centre_block.md), \(Q''_b(1)=Q_b(1)\) at every level and \(\mathrm{art}_b\) depends on the block only through \(Q_b(1)\), so the certified constants, Safe region, slack and locality hold unchanged; T6 with \(\mathrm{Re}(D+P'')\ge\tfrac1{116}\); \(Q''_b(x)\) holomorphic for \(\rho<0.1287\) |
| projector locality | [Me:10–20; Vw:27–28] | b, proved | [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) T3: \(\|P(y,y')\|\le e^{-d/1023}\) real, \(15e^{-d/8322}\) on \(N_{1/128}\) |
| blocked-level projector | [Gd:35–36; Me:21] | b, proved | [majorana_fock_and_projector.md](majorana_fock_and_projector.md) T2: \(CP^TC^{-1}=\mathrm{chir}\,P\,\mathrm{chir}\) (\(\tau(P)=P\)); the relation \(1-P\) is false here |
| Grassmann/Fock | [Pi:11–32; Lo:44]; Fock/PfMinor | b, proved | [majorana_fock_and_projector.md](majorana_fock_and_projector.md) T1: \(\int d\lambda\,P\,e^{\frac12\lambda^TCD_m\lambda}=\langle\Omega_{\rm top}|\hat P|\texttt{pairWave}(CD_m)\rangle\); Majorana draw with \(N=C\,\mathrm{chir}\) |
| activity norms, small/large field, thresholds | [Br]; [Mk]; [Seeds] | a | — |
| symmetry laws, gauge covariance | [Br:58–75; Co:41–42] | b, partly | [one_step_identity.md](one_step_identity.md) T3: gauge, real structure, \(\mathbb Z_2^4\) centre, translations proved; **point group fails for the uv20 block** (fixed transport tree), and it is **required**: `Utrue` = all sweeps [`YM/CF/Ione/Cover.lean`:49], `Sweep` = signed permutations × translations × charge [`YM/CF/Spire/Pianos.lean`:9–13; `Spire/Eager.lean`:39], donor forest average [Lo:62–64] (T3 (L6)); [centre_anchored_block.md](centre_anchored_block.md): centre-anchored block \((\Phi',\nu',Q'')\) (shortest-path average, polar normalization) exactly covariant under the cell-centred signed permutations, translations, charge, gauge and centre, with T1 and the uv20 nesting (shifted by \(a_j\)); density covariant under \(\mathcal P_{\rm th}\) (order 96); full \(B_4\) needs four antiperiodic axes with equal periods, as in the donor [`YM/CF/Lattice/Frame.lean`:26–27, 37]; C05/C06 for \(Q''\): [centre_block_c05_c06_transfer.md](centre_block_c05_c06_transfer.md), every step carries over (row weight \(\tfrac19\) replaced by the polar coisometry and one cell chain per site, (F4) used only for boundedness and continuity, supplied by \(A_X\ge\tfrac19\) at every level); fibres factor by lines, not cells; `blocked_art_safe*.md` and `majorana_fock_and_projector.md` T2.5 still use the literal uv20 \(Q_b\); [sweep_uses_and_thermal_group.md](sweep_uses_and_thermal_group.md): donor uses full `Sweep` substantively for one kinetic coefficient (`Tap/Mantel.lean`:31–44, `Tap/Limas.lean`:59) and one \(\beta\) (`Taxi/Lilt.lean`:96–112); with \(P_{\rm th}\) two extra running parameters (\(\beta_E/\beta_M\), \(c_t/c_s\)), temporal kinetic counterterm \(C_\tau\) not in span `plankP`; [anisotropic_overlap_thermal_counterterm.md](anisotropic_overlap_thermal_counterterm.md): anisotropic kernel \(D(\xi)\) (\(H_0(\xi)=H_0(1)+(\xi-1)\mathrm{inc}_\tau\)) keeps GW, real structure, \(\mathrm{Pf}(CD_m(\xi))>0\), \(\nu(\xi,U)=\nu(1,U)\), \(P_{\rm th}\) covariance; gap \(H(\xi)^2\ge0.3686\), \(\|H(\xi)\|\le7.1\) on Adm for \(|\xi-1|\le\tfrac1{20}\), locality and real analyticity in \(\xi\); free \(c_t/c_s=\xi\) exactly, anisotropic Wilson parameter does not tune it; no site-diagonal \(C_\tau\) for any spin structure (every \(C_\tau\) link dependent); `treeK` with \((z,y)\) (linear) or \((z,\xi)\) (nonlinear, \(\kappa=1\) at level 0); \(\beta_E\ne\beta_M\) keeps positivity, transfer matrix and integration by parts; open: generated-anisotropy bound (N3), \(b\)-holomorphy of \(\xi_*\) (N4); equal periods antiperiodic in all four axes removes (L6') and restores one `Frequency` \(q\), but changes `reflected_null_direction.md` and needs spatial `fund` (rp A2); activity-class form open |
| bare weight \(w=f*f\) | [A:162–163] | b, analysed | [gauge_weight_analyticity.md](gauge_weight_analyticity.md): \(w\) not analytic at \(1\), but the donor step needs only \(b\)-holomorphy; \(\log w=\log w(1)-\kappa(2-\mathrm{Tr}U)+R\), \(\kappa=1.18\times10^5\); (M1) done in [gauge_remainder_input_class.md](gauge_remainder_input_class.md): \(R\) is an order-6 regular activity (IncX, Ionic, mintv) for \(y\ge1.434\cdot10^{49}\), large fields as forced activities (Dark) for \(y\ge1.289\cdot10^8\); **necessary** \(B_{\rm ref}\ge6.21\cdot10^{42}\) for any scalar regular placement (order-4 jet \(72r''(0)t^4\le S_8\delta_y/e\)); top clip `direct = 1` required; no input class exists at the route coupling \(x_0\approx2.4\cdot10^5\) |
| coupling flow | [Pa:16–19; A:76,125] | b, derived | [coupling_flow_and_extraction.md](coupling_flow_and_extraction.md): \(\texttt{spiceM}=\sum T_d/12\pi^2\); SU(2) adj \(2/3\pi^2\) vs \(11/3\pi^2\), ratio \(2/11\), slopes \(22/3,4/3,6\); free-overlap vacuum polarization confirms; [coupling_flow_exact_sign.md](coupling_flow_exact_sign.md): exact-sign `pyrite`/`campU`/`frosted` at level 0 (zero field, route BC): \(|c_N-r\log N|\le51.198+0.83085E_1+4.47\cdot10^{-4}E_2+6.43\cdot10^{-3}E_2'\), \(E\)'s finite, sampled (59.19); donor `fuel j 1` is the exact free overlap; constant Cartan backgrounds included; open: certified \(E\)'s, \(\Phi^c=F\) symbolically, blocked levels (`Foot`, \(M>1\)), `full` |
| operator extraction | [A:43–49; Fa:112–113] | b, derived | same file T4: SpaceM \(=\mathbb R1_3\); mass coordinate protected by \(\mathbb Z_4\); `Frequency.matter` does not transfer (periodic gauge, antiperiodic fermion): replacement \((q_g,q_t,q_s)\) |
| mass / axial law | none | c, proved modulo index | [blocked_mass_law_and_index.md](blocked_mass_law_and_index.md): blocked GW with \(R'=1+s\) (physical \(R'=2\)); GW defect transported exactly, zero iff \(m=0\); U-independent \(\mathcal Z_\alpha\) with \(\mathcal Z_\alpha\rho^U_c=e^{i\alpha\nu(U)}\rho^U_c\); \(\nu\in4\mathbb Z\Rightarrow\mathrm{massTest}(m)=m\check Z(m)\) |
| Pfaffian sign / block factorization | replaces [Lo:29,41; Global:91–95; Bd:20–23] | c, proved | [pfaffian_block_factorization.md](pfaffian_block_factorization.md): \(\mathrm{Pf}(CD_m)=\mathrm{Pf}(CL)\mathrm{Pf}(C'D')\), all factors \(+1\) for \(m>0\); physical fine-block gap \(\mu_s\): [fine_block_gap.md](fine_block_gap.md), [fine_block_gap_sharp.md](fine_block_gap_sharp.md) (free \(\ge4/19\); small-field \(\eta_{\max}=4.8\times10^{-4}\)); first physical step on all of Adm: \(\ge\tfrac1{156}\) ([`overlap334-gap-review.md`](../overlap334-gap-review.md), Codex; distinct Claude review [distinct_review_first_step_gap.md](distinct_review_first_step_gap.md): pass with qualification); centre-anchored block: \(>\tfrac1{116}\), kernel margin \(>\tfrac14\) ([centre_anchored_block.md](centre_anchored_block.md) T7), which removes the \(B_{\rm ref}\gtrsim1.1\times10^{19}\) constraint at that step; coarse levels: [coarse_level_gap.md](coarse_level_gap.md): exact lift \(\mathrm{Re}\,D'_m\ge2D'^\dagger_mD'_m\), \(\inf c_2>0\iff\inf\mu_9>0\) on any \(\mathcal F\subset\mathrm{Adm}\), \(\ker(D'^\dagger D'+\Pi_1)=Q(\ker D\cap\ker Q_9)\); second step \(c_2\ge\tfrac1{1074}\) for \(\|1-U_p\|\le10^{-3}\); level \(j+1\): \(c_{j+1}\ge0.0019\) for \(\|1-U_p\|\le9^{-j}/200\); the fine-chain argument is void at the Adm cap (\(\tfrac{\lambda_9}2<B(e)\)); \(\inf_{\mathrm{Adm}}\mu_9>0\) open; numerical \(c_2\approx\tfrac1{31}\) at \(\eta=8.25\cdot10^{-3}\), \(9^4\) lattice. Six notes reviewed with corrections applied: [`donor334-four-reviews.md`](../donor334-four-reviews.md), [`donor334-fock-review.md`](../donor334-fock-review.md) |
| index mod 4 | none | c, reduced | same file T4: \(\nu\in4\mathbb Z\iff\mathrm{Pf}(C(D_W-1))>0\); \(\nu=0\) on the flat component; whole admitted set from A09 (`nonabelian_center_index.md`) modulo external E1 (arXiv:2612.01398) and E2 (LMP 116, 57) |
| sources | [Vo:148–154]; Transfer/Bridge.lean:144–153 | b, partly proved | [source_density_and_vacuum_bound.md](source_density_and_vacuum_bound.md): \(\|\mathrm{den}_0/Z_m\|\le e^{v|\Lambda|}\) for all \(m\in[0,1]\), \(v=w+3\log2\) (+ source price); \(\bar Z_0\ge e^{-w|\Lambda|}\), \(w\) uniform in \(L_i\), \(\approx\tfrac{147}{16}\log N_0\) (not \(N_0\)-uniform: flat \(V_\alpha\) with \(\mathrm{Pf}=0\)); open: donor `Tape.lower` at the coarsest level with one \(\tau\) (donor: coupling-disc holomorphy + uniform coarsest positivity \(p_0\) + a.e. coupling selection, `Fixed/Tower.lean`:81–98, `Analysis/Pivot.lean`:73–110), `Priced` at every level |
| offset, level costs, Lipschitz, shooting, uniform constants | [A:135–141]; [Pr:63–117]; [Re:39–40]; [Ma:82–92] | a | constants re-derived |
| initial representation | [A:156–163]; Retag/Arrival.lean:52 | b, proved at \(x\ge x_*\) | [gauge_remainder_input_class.md](gauge_remainder_input_class.md) T4 (RetagR): \(\mathrm{den}_{\rm route}(b)=\mathrm{denZ}_R(\texttt{construct}\ldots(T_Rb).1)\) on FleetS, Charged and HoloCorr on the aperture, \(x_*=\max\{1.434\cdot10^{49},x_D\}\) |
| lattice refinement | [Rf:13–77]; [Cl:20–25] | b, replaced | [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) T4: gauge and fermion lattice both \(\Lambda\), one link per hop; `absorb` (\(e\to256e\)), `Guard.children`, `Guard.descend` become identities; `Broad` replaced by T2(a) at the cap \(1/120\) |

Not decoded: definitions of `spiceM`, `Interest`, and the `Shop` fields `Cease`, `Mood`, `Coin`, `Technique`.
