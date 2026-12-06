# Exact one-step identity in donor form, gauge blocking kernel and symmetry laws

Issue #305, route `adjoint_overlap`, C15 transfer rows "exact blocking identity", "partition preservation", "gauge blocking kernel", "symmetry laws, gauge covariance". Human operator: Li Botao. Author: Claude subagent W10 (Anthropic). Proposed for distinct non-Claude review; no gate claimed. Correction to [c15_transfer_map.md](c15_transfer_map.md): the donor's probability kernel is `StepData.density` [`YM/RG/Block.lean`:66–67]; `YM/CF/Skye/Hark.lean`:34–36 builds the fermion-step background.

## 0. Setting

Route: [uv] `uv20_exact_blocking.md`, [nm] `uv20_joint_density_norm.md`, [mc] `measure_and_chiral.md` 25–29, 76–98, 136–145, 152–164, [mf] [majorana_fock_and_projector.md](majorana_fock_and_projector.md), [pb] [pfaffian_block_factorization.md](pfaffian_block_factorization.md), [ag] [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md). Credited: C05, C06, C10 (`review20_acceptance.md` 17, 257–330). Donor `OpenAI-chiral-20261115@986dd35e`: [Lo] `YM/CF/Scree/Locus.lean`, [Tu] `Scree/Tune.lean`, [Br] `Scree/Brief.lean`, [Mt] `YM/CF/Vp929/Stage/Mantel.lean`, [Rv] `YM/CF/Rue/River.lean`, [Co] `YM/CF/Vp929/Budget/Correction.lean`, [Hk] `YM/CF/Skye/Hark.lean`, [Kn] `Skye/Knit.lean`, [Zp] `Skye/Zap.lean`, [Cn] `Skye/Can.lean`, [Rf] `YM/CF/Cubes/Refine.lean`, [Bk] `YM/RG/Block.lean`, [Ps] `YM/RG/Push.lean`.

Levels \(\Lambda_j\) (periods \(3^{-j}L_\mu\)), \(I_j=\{1,\dots,12V_j\}\), \(\mathcal E=\Lambda(\eta)\) (sources), \(\mathcal G_j=\mathcal E\hat\otimes\Lambda(\lambda^{(j)})\); \(\iota_j(\eta_J\lambda_s)=\eta_J\otimes|s\rangle\), \(\hat\rho_j\), \(\Psi_A=\texttt{pairWave}\,A\).

(0.1) \(\int d\lambda^{(j)}=(1\otimes\langle\Omega^{(j)}_{\rm top}|)\iota_j\). (0.2) \(\Gamma(M)\Psi_A=\Psi_{M^{-T}AM^{-1}}\), \(\langle\Omega_{\rm top}|\Gamma(M)=(\det M)^{-1}\langle\Omega_{\rm top}|\). (0.3) \(\iota_{j+1}\int d\lambda=(1\otimes1\otimes\langle\Omega^{(j)}_{\rm top}|)\iota_{j+1,j}\), \(\texttt{cartsL}=1\otimes|\emptyset\rangle\otimes\cdot\).

## 1. T1. Exact one-step identity

Gauge step [uv 66–79]: \(\Phi_j(U)_{(X,\mu)}=U_{(3X,\mu)}U_{(3X+\hat\mu,\mu)}U_{(3X+2\hat\mu,\mu)}\); solved links \((3X+2\hat\mu,\mu)\); \(\Psi_V(u)\), \(\nu_V=(\Psi_V)_*du^f\) for every \(V\).

**Lemma G1.** \(\Theta(u,V)=\Psi_V(u)\) is a homeomorphism with \(\Theta_*(du^f\otimes dV)=dU\); \(\int dU\,F=\int dV\int\nu_V(dU)F\), \(\nu_V(\Phi_j^{-1}V)=1\), \(V\mapsto\int\nu_VF\) Borel (continuous for continuous \(F\)).

Fermion step [uv 33–45, 96–112]: \(K_j=3^{-6V_{j+1}}e^{\frac32(\chi-3^{-1/2}Q_j\lambda)^TC(\chi-3^{-1/2}Q_j\lambda)}\), \(\texttt{fire}_U=(1\otimes1\otimes\langle\Omega^{(j)}_{\rm top}|)\hat\rho_{j+1,j}(K_j(U))\,\texttt{cartsL}\), \(\texttt{scaleZ}=3^{-6V_{j+1}}\Gamma_{j+1}(3^{-1/2}1)\).

**Lemma F.** (F1) \(\texttt{fire}_U\iota_j(Y)=\iota_{j+1}(\int d\lambda\,K_jY)\); (F2) \((1\otimes\langle\Omega^{(j+1)}_{\rm top}|)\texttt{fire}_U=1\otimes\langle\Omega^{(j)}_{\rm top}|\) for every \(U\); (F3) \(\texttt{fire}_U=\texttt{scaleZ}\,\texttt{fire}^{(1)}_U\); (F4) \(\texttt{fire}_U=1_{\mathcal E}\otimes f_U\), entries polynomial in \(\mathrm{Ad}\,U_e\).

Step operator: \((\mathsf S_j\psi)(V)=\int\nu_V(dU)\,\texttt{fire}_U\psi(U)\); donor form \((\mathsf S_j\psi)(V)dV=\int dU\,\kappa_j(U,dV)\,\texttt{scaleZ}\,\texttt{fire}^{(1)}_U(\texttt{cartsL}\,\psi(U))\), \(\kappa_j=\delta_{\Phi_jU}\), \(\mathrm{card\,Forest}=1\) [Lo 62–65].

Densities: \(\mathrm{den}_0(U)=W(U)\hat\rho_0(O(U))(1\otimes\Psi_{CD_m(U)})\), \(O\) arbitrary bounded Borel source polynomial; \(\mathrm{den}_j=\iota_j\rho_j\) with \(\rho_{j+1}(V)=\int\nu_V\int d\lambda\,K_j\rho_j\) [uv 81–92, 128–136, 153]; \(Z_j=\int dU\,\langle\Omega^{(j)}_{\rm top}|\mathrm{den}_j\rangle\in\mathcal E\).

**Theorem T1.** For all \(j\ge0\):
(i) \(\mathrm{den}_{j+1}(V)=(\mathsf S_j\mathrm{den}_j)(V)\) for every \(V\);
(ii) \(Z_{j+1}=Z_j=Z_0=\int dU\,W\int d\lambda\,e^{\frac12\lambda^TCD_m\lambda}O\);
(iii) \(\mathrm{den}_j\) bounded Borel, continuous when \(O\) is;
(iv) \(\mathsf S_{j-1}\cdots\mathsf S_0=\mathsf S^{(3^j)}\) with nested fibers and kernel \(K_b\) [uv 163–209] (C06; explicit nesting proof);
(v) intermediate sources \(\mathrm{den}_{j+1}=\mathsf S_jR_j\mathrm{den}_j\) [uv 227–236];
(vi) Majorana-draw form \(\mathrm{den}^P_j=(1\otimes\mathcal U_{P_j})\mathrm{den}_j\) with \(\tau(P_j)=P_j\), \(N=C\,\mathrm{chir}\): `tank` ↔ \(\hat\rho_\theta\), `relV` ↔ \(\Psi^P_{CD_m}\), `mateK` ↔ \(\Omega^P_{\rm ref}\), offset ↔ \(W\);
(vii) \(j=0\), \(\det L_m\ne0\): \(\texttt{fire}_U\Psi_{CD_m}=3^{-6V_1}\mathrm{Pf}(CL_m)\Psi_{3CD'_m}\); \(\mathrm{den}_1\) is a \(\nu_V\)-mixture of pair states [uv 146–149].

| uv20 lines | becomes |
|---|---|
| 73–79 | G1 |
| 105–111 | (F2) |
| 128–136 | \(\rho_1=\iota_1^{-1}\mathsf S_0\mathrm{den}_0\) |
| 138–144 | T1(ii) |
| 146–149 | T1(vii) |
| 153–209 | T1(iv) |
| 211–243 | T1(v) |

Donor `RelayZ` [Lo 66–76]: `out` ↔ T1(i) at every \(V\); `fed`, `inZ` ↔ T1(iii); `wheel` ↔ (F3); `pays` ↔ G1; `eligible` not needed ((F2) holds for every \(U\)); `relay_v` [Tu 12–20] ↔ (F2); `balanceX` [Tu 21–31] ↔ T1(ii); `FleetS` [Rv 12–21] not used.

## 2. T2. Gauge blocking kernel

Donor: \(T.\mathrm{density}_\beta(W,V)=\sum_t\mathrm{likelihood}(W,t)\prod_b\mathrm{penaltyZ}_\beta^{-1}e^{-\beta\,\mathrm{penalty}\,\mathrm{price}(V_b\,\mathrm{prediction}(W,t)_b^{-1})}\) [Bk 17–67], `IsKernel` [Bk 153–200]; fermion background `seine`, `knit` [Hk 34–35; Kn 29–32], `cycleY` [Hk 36–43]; auxiliary `depot` [Zp 11–66].

Route: \(\kappa_j(U,dV)=\delta_{\Phi_jU}(dV)\): (D1) with one tag, trivial frames, \(L=3\), infinite penalty.

**Theorem T2.** (K1) probability kernel; `bound` false, replaced by G1. (K2) G1. (K3) gauge covariance \(\Phi_j(U^g)=\Phi_j(U)^{\hat g}\), \(\nu_{V^{\hat g}}=(\cdot^g)_*\nu_V\). (K4) centre: \(\Phi_j(zU)=(\Phi_*z)\Phi_j(U)\), \(\nu_{(\Phi_*z)V}=z_*\nu_V\); \(\Phi_*\) maps onto the closed level-\((j+1)\) cochains (\(H^1(T^4;\mathbb Z_2)=\mathbb Z_2^4\)). (K5) adjoint version through \(\mathrm{Ad}:SU(2)\to SO(3)\). (K6) charge conjugation is inner: \(\bar U=\varepsilon U\varepsilon^{-1}\), \(\varepsilon=i\sigma_2\); the donor's `polarT`, `twirl`, `knitC` are contained in (K3). (K7) smooth transcription \(\kappa^h_j\) of (D1) satisfies `IsKernel` but needs a \((U,V)\)-dependent background for \(Q\); C05/C06 are proved for \(\kappa_j\).

## 3. T3. Symmetry laws

\(\mathfrak G_C(j)=\{M:M^TCM=C\}\); \(\Gamma_j(M)\Psi_{CX}=\Psi_{CMXM^{-1}}\). **Lemma C.** If \(\Phi_j\sigma_j=\sigma_{j+1}\Phi_j\), \(\nu_{\sigma_{j+1}V}=(\sigma_j)_*\nu_V\) and \(Q_j(\sigma_jU)M_j=M_{j+1}Q_j(U)\), then \(\texttt{fire}_{\sigma_jU}\Gamma_j(M_j)=(\det M_j)^{-1}\Gamma_{j+1}(M_{j+1})\texttt{fire}_U\), and covariance of \(\psi\) passes to \(\mathsf S_j\psi\).

(L1) gauge: \(\mathrm{den}_j(U^g)=\Gamma_j(G_j(g))\mathrm{den}_j(U)\), \(Z_j\) gauge invariant (charge conjugation included).
(L2) real structure: \(\mathcal J_j=(\kappa_{\mathcal E}\otimes\Gamma_j(\mathrm{spinJ}))\circ\mathcal K_j\), \(\mathcal J\Psi_{CD_m}=\Psi_{CD_m}\), \(\mathcal J_{j+1}\mathsf S_j=\mathsf S_j\mathcal J_j\), \(Z_j[O^\sharp]=\kappa_{\mathcal E}Z_j[O]\).
(L3) centre: \(\mathrm{den}_j(zV)=\mathrm{den}_j(V)\) for every closed \(z\); the \(\mathbb Z_2^4\) centre symmetry is exact at every level.
(L4) coarse translations: \(\mathrm{den}_j(\tau V)=\Gamma_j(M_j)\mathrm{den}_j(V)\), signed shift absorbing the seam.
(L5) **point group fails for the uv20 block**: reflections do not map cells to cells; axis permutations fail at non-flat \(U\) because the transport tree is not permutation symmetric (check: discrepancy 0.60). The tree average \(\mathsf S^{\rm av}_j\) over the \(S_4\)-orbit restores permutation covariance and keeps T1(i)–(ii), but is not the credited block; reflections additionally need averaging over block offsets (donor frames, `Sweep`, forests). Open.

(L6) **The point group is required by the donor step** (host, donor source): `Charged` needs `IncX Utrue`, `Dark Utrue` [Co:37–42] with \(\texttt{Utrue}=\texttt{fun}\ \_\Rightarrow\texttt{True}\) [`YM/CF/Ione/Cover.lean`:49], so the `face` clauses [Br:62,75] hold for every \(s\in\texttt{Sweep}\,n=\texttt{Signed}\times\mathrm{Site}\,n\times\texttt{Bool}\) [`YM/CF/Spire/Pianos.lean`:9–21], \(\texttt{Signed}\ni\langle\pi,\epsilon\rangle\), \(\pi\in\mathrm{Perm}(\mathrm{Axis})\), \(\epsilon:\mathrm{Axis}\to\texttt{Bool}\) [`YM/CF/Spire/Eager.lean`:39] (hyperoctahedral group \(\times\) translations \(\times\) charge flag). The donor obtains it by \(\texttt{writ\_E}\,R=|\texttt{Sweep}|^{-1}\sum_{i}\texttt{base\_Q}\,i\,R\) [Cover:42], `spin_E`, `spin_m`, `cup_R` [Cover:45–68], and by the forest average in the step, \(\texttt{integrated}=|\texttt{Forest}|^{-1}\sum_F\texttt{carrier}\,F\) [Lo:62–64], whose fermion background `seine G F` depends on \(F\). Group averaging of activities represents \(\mathrm{den}_j\) only if \(\mathrm{den}_j\) is covariant; by (L5) the uv20 block gives a non-covariant \(\mathrm{den}_j\). Hence the C15 transfer needs a hyperoctahedrally covariant block (frame average with cell-centred reflections \(x\mapsto 3c+2-x\), which map cells to cells); open.

Activities: the donor laws are stated for polymer activities [Br 58–75; Co 40–42]; (L1)–(L4) are proved for \(\mathrm{den}_j\), \(f_U\), \(K_j\), \(Q_j\), \(\nu_V\); a covariant activity class is open (C11–C18 structure).

## 4. Transfer table

| donor (file:line) | route | status |
|---|---|---|
| `Phys`, `tank`, `relV`, `denZ` [Lo 31–45] | \(\mathrm{den}_0\), \(\mathrm{den}_j\), draw form | proved here; structured form for \(j\ge1\) open |
| `partitionZ` [Lo 47–50] | \(Z_j\) | proved here |
| `scaleZ`, `wheel` [Lo 51, 70] | (F3) | proved here |
| `carrier`, `stove` [Lo 62–65] | \(\mathsf S_j\) | proved here |
| `RelayZ.out`; `Launch.wear` [Lo 67; Mt 86–87] | T1(i) | proved here; Grassmann content C05 |
| `RelayZ.pays`; `IsKernel`; `push_integral` | (K1), G1 | G1 credited C05; \(\nu_V\) at every \(V\) proved here |
| `RelayZ.eligible`; `cycleY`; `smock` | none | unnecessary |
| `relay_v`, `balanceX` [Tu 12–31] | (F2), T1(ii) | credited C05; Fock form proved here |
| `StepData.density` [Bk 31–67] | \(\kappa_j=\delta_{\Phi_j}\); \(\kappa^h_j\) | proved here |
| `knitted`; `Guard.cov`; `polarT`, `twirl`, `knitC` | (K3), (K6) | proved here |
| `depot`, `tuft`, `threads`, `sepT` | none | unnecessary |
| `brand` | (fund, Ad), (K5) | proved here |
| — | (K4), (L3) centre | proved here |
| `PressB.gaugeV`, `ForceB.gaugeV`, `tradew` [Br 58, 70] | (L1) | proved for \(\mathrm{den}_j\); activity form open |
| `IncX.face`, `Dark.face` [Br 62, 75] | Lemma C; (L4); (L5) | translations proved; point group fails for uv20; open |
| real clause | (L2) | proved here |
| `Cost`, `Charged` [Co 37–42] | covariant activity class | open |
| — | T1(iv), T1(v) | credited C06; explicit nesting here |
| — | norms on \(\mathcal E\otimes\mathcal F_j\) | credited C10 |

## 5. Checks

`check_fock_step.py` (exact rational; 2 source, 4 coarse, 8 fine generators): \(\int d\chi\,K=1\); (F2) with sources; (0.3); Lemma C(a); spinJ intertwining; (vii); (F3); negative controls fail as expected. `check_fibers.py` (float64): (K3), (K4), nesting \(9\to3\to1\), \(\mathrm{Ad}\), \(\bar U=\varepsilon U\varepsilon^{-1}\), \(Q\) covariance and centre blindness to \(7\times10^{-16}\); axis swap with fixed tree 0.60, with swapped tree 0. Claude scratch, not committed. These finite checks do not replace the proofs.
