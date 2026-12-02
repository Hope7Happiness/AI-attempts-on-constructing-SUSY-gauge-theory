# Workstream 5 (`Issue #16`) Packet: Supercurrent Coincident Contacts, Hypercubic `(2,0)` Branching, and Semi-Chiral Composite Ward Algebra

- **Packet directory:** `n1/research/november_semichiral_supercurrent_contacts_20261201/`
- **Workstream:** Row 5 of `NOVEMBER-CONSTRUCTION-PRIORITY.md` (`E01`--`E16`, [Issue #16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16))
- **Route:** `wilson_majorana` (`SU(2)` Wilson plaquette gauge field + one adjoint Wilson-Majorana gluino on `Lambda_N = (Z / N Z)^4`, `3 | N`, antiperiodic in time, periodic in space)
- **Branch:** `work/16-november-supercurrent-semichiral-contacts`
- **Base commit SHA (`main`):** `2bc49aaff6fcbe8e9540c05a3938772989327073`
- **Score change requested:** `false` (repository scores remain `25 / 26 / 40`)

---

## 1. Executive Summary and Conditional Scope Boundary

This packet constructs the finite-lattice and continuum-interface supercurrent contact, channel-alignment, and semi-chiral composite Ward algebra for four-dimensional `N = 1` `SU(2)` Wilson-Majorana lattice gauge theory:

1. **Spinor-Scalar Grading Discipline and Curci-Veneziano Mixing Plane (`Section 1`, `Lemma 1.1`):**
   Separates the Grassmann-even dimension-`3` scalar gluino mass density `M_N(x) = (1/2) sum_a lambda_x^{a T} C lambda_x^a` from the Grassmann-odd dimension-`7/2` curvature-gluino 4-spinor `chi_N(x) = sum_a gamma(F_x^a) lambda_x^a = chi^E_N(x) + chi^B_N(x)`, promotes the temporal mixing operator `T_0` of `B08` to the `O(4, Z)`-covariant spin-`3/2` current `T^mu_N(x) = sum_{nu, a} gamma_nu F^a_{mu nu}(x) lambda_x^a`, and proves the exact Clifford identity `gamma^mu chi_N(x) - S^mu_N(x) = 2 T^mu_N(x)` spanning the `(S^mu, gamma^mu chi)` renormalization plane `S^mu_{ren,N} = Z_{S,N}(S^mu_N + A_N T^mu_N)`.
2. **Undivided Composite Insertion Ward Identity, Cube Surface-Flux Lift, and `T1s` Alignment (`Section 2`, `Theorem 1A`, `Corollary 1A.1`, `Proposition 1B`):**
   Establishes the boundary-free undivided Berezin + Haar composite Ward identity across all real `m_N` (including singular Dirac strata `det D_W = 0`), proves the discrete 4D hypercube `Omega_r(x_0)` Gauss surface-flux decomposition isolating coincident SUSY contacts `delta_{x, x_0} C_{loc}(x_0)` from separated current fluxes across `d Omega_r(x_0)`, proves exact 4-coset `O(4, Z) / G_96` cancellation `Pi_{O(4)}(chi^E - chi^B) = 0`, and derives the conditional mesoscopic scaling window `t_N = floor(N^theta)` (`1/2 < theta < 1`, e.g. `theta = 3/4`) for `T1s` (`N |hat_mu_{E,N} - hat_mu_{B,N}| -> 0`).
3. **Orthogonal Transfer-to-Chiral Dictionary and Four-Supercharge Action on `O_{++++} = Tr_2(f_{++} f_{++})` (`Section 3`, `Theorem 2`):**
   Exhibits the real symmetric involutive Hadamard intertwiner `O_ch` (`det O_ch = +1`) mapping the repository's pinned transfer basis (`all_slab_majorana_transfer.md` Eq. (2)) to the Euclidean Weyl-Majorana basis `(gamma^ch_mu, C^ch, Gamma_chi)` without complex phases, derives the master 48-entry chiral supercharge identity `Q_delta f_{alpha beta}`, proves `Q_+ O_{++++} = 0` identically off-shell (`Q_+^2 = 0` on `(A_mu, bar_lambda^{dot_alpha}, lambda_-, f_{++})`), proves `Q_- O_{++++} = -4 g Tr_2(f_{++} (not D lambda)_-)` (vanishing classically on-shell, composite Dirac EOM operator off-shell), proves `Qbar_{dot+-} S_ch = 0` vs non-EOM `Qbar_{dot+} f_{++} = 2 g (i D_1 - D_2) lambda_-` and `Qbar_{dot-} f_{++} = -2 g (D_0 + i D_3) lambda_-`, and proves full four-supercharge anticommutator closure `{Q_I, Q_J} = 2 (C^ch gamma^ch_nu)_{IJ} D_nu` modulo gauge transformations and `not D lambda`.
4. **Hypercubic `H_4^+ / W(B_4)` Short-Distance Renormalization vs `G_96` Thermal Mixing, Collared Lattice Ward Identity, and `Q_+`-Cohomology Anomaly Invariance (`Section 4`, `Proposition 4.1A`, `Lemma 4.1`, `Theorem 3`):**
   Proves by exact rational character projection over `W(B_4)` (order `384`), `H_4^+` (order `192`), `G_96` (order `96`), and `G_48^+` (order `48`) that `5_{(2,0)}|_{H_4^+} = 2_{E^+} (+) 3_{T_2^+}` with `O_{++++} = -E_1^+ - 2 i T_{12}^+`, zero singlet (`A_1^+-`) overlap and zero lower-dimension (`d < 4`) power-divergent counterterms even on `G_96`, while in a short-distance `H_4^+ / W(B_4)`-covariant UV scheme (`T -> infinity` or `O(4, Z)/G_96` 4-coset-averaged) `<chi_{(2,0)}, chi_{(1,1)}>_{H_4^+} = 0` and `<chi_{T_2^+}, chi_{(0,2)}>_{H_4^+} = 0` exclude stress-tensor and `T_2^-` UV counterterm mixing (leaving the `G_48^+` overlaps `<chi_{(2,0)}, chi_{(1,1)}>_{G_48^+} = 2` and `<chi_{T_2^+}, chi_{(0,2)}>_{G_48^+} = 1` purely as UV-finite `O((a_N / beta_{th})^4)` thermal state effects); proves that the separated Berezin EOM core `Tr_2(f^{lat}_{++} (D_W lambda)_-) O_{spec}(z)` (`z != y`) vanishes identically on the finite lattice so 100% of any separated `Q_-` anomaly arises from `(W lambda + m_N lambda)_-` and collared supercurrent collisions; and proves that `[Q_-(O_{ren})] in H^*(Q_+)` is strictly invariant under all `Q_+`-exact local UV counterterm redefinitions `O_{ren} -> O_{ren} + Q_+ Lambda_{loc}`.

### Conditional Scope Boundary

All finite-lattice Ward identities, spinor/Lie/Grassmann algebraic identities, hypercubic group character projections, discrete Gauss surface-flux identities, and cohomological invariance theorems in this packet are **unconditional**. Every statement involving the continuum limit (`N -> infinity`), critical mass tuning (`B08`), transported source bounds (`C14`/`C18`), or continuum correlation convergence (`D01`--`D12`) is **explicitly conditional** on `H-B08`, `H-C18`, `H-OPE-T`, and `D01`--`D12` as stated in Section 1.3 of `supercurrent_semichiral_composite_ward.md`. No open gate on `main` is claimed closed unconditionally, and `score_change_requested = false`.

---

## 2. Deliverable Inventory

| File | Description |
|---|---|
| `supercurrent_semichiral_composite_ward.md` | Complete mathematical derivation of `Lemma 1.1`, `Theorem 1A`, `Corollary 1A.1`, `Proposition 1B`, `Theorem 2`, `Proposition 4.1A`, `Lemma 4.1`, `Theorem 3`, Negative Controls `NC1`--`NC4`, and November source cross-walk. |
| `SupercurrentSemiChiralContacts.lean` | Standalone `Lean 4.19.0` (`import Std`, `--trust=0`, `0` `sorry`, `0` custom axioms) formalization proving 23 public theorems audited with `#print axioms`. |
| `verify_supercurrent_semichiral_contacts.py` | Zero-float (`int` / `fractions.Fraction` only) independent verification suite with built-in AST zero-float and packet-wide 7-bit ASCII self-audit, 12-mode Grassmann derivation engine, 384-element `W(B_4)` / 192-element `H_4^+` character table, and 256-site (`4^4`) exact rational `SU(2)` lattice checks. |
| `source_registry.json` | Machine-verified provenance registry (`git_blob` + `sha256`) pinned strictly to `HEAD = 2bc49aaff6fcbe8e9540c05a3938772989327073` and immutable November upstream commits (`OpenAI-QCD-20261104@53f81ca`, `QCD@9b29718`, `OpenAI-chiral-20261115@986dd35`, `OpenAI-YM-20261104@c1bb5a5`). |
| `scope_review.md` | 3-round independent adversarial mathematical, Lean, provenance, and scope review (`ACCEPT`). |
| `README.md` | Packet overview, conditional scope boundary, theorem index, and reproducible verification commands. |

---

## 3. Public Lean 4 Theorem Index (`SupercurrentSemiChiralContacts.lean`)

1. `chiral_clifford_anticommutator` -- `{gamma^ch_mu, gamma^ch_nu} = 2 delta_{mu,nu} I_4` (`Mat4` over `CInt`).
2. `chiral_charge_conjugation_identities` -- `(C^ch)^T = -C^ch`, `(C^ch)^2 = -I_4`, `C^ch gamma^ch_mu = -(gamma^ch_mu)^T C^ch`, and `gamma^ch_0 gamma^ch_1 gamma^ch_2 gamma^ch_3 = -Gamma_chi`.
3. `transfer_to_chiral_intertwiner` -- Real symmetric Hadamard intertwiner `O_ch` (`det oTildeCh = 4`, `det O_ch = +1`) from the pinned transfer basis (`all_slab_majorana_transfer.md` Eq. (2)) to `(gamma^ch_mu, C^ch, Gamma_chi)`.
4. `majorana_bilinear_antisymmetry_classification` -- 10 symmetric Majorana bilinears (`C gamma_mu`, `C gamma_{mu nu}`) vs 6 antisymmetric bilinears (`C`, `C Gamma_chi`, `C gamma_mu Gamma_chi`).
5. `lemma_1_1_supercurrent_improvement_identity` -- `gamma^mu chi - S^mu = 2 T^mu` for arbitrary curvature `F` and 4-spinor `lam`.
6. `self_dual_two_form_projectors` -- 6x6 self-dual / anti-self-dual projector algebra, Weyl curvature block `diag(-eps f, -eps fbar)`, and `f_{++} f_{--} - f_{+-}^2 = sum_i (F^+_i)^2`.
7. `su2_killing_trace_and_gauge_invariance` -- `su(2)` Killing trace, infinitesimal adjoint gauge invariance of `O_{++++}`, and explicit real `su(2)` curvature witnesses separating `O_{++++}` from `(Tr F^2, Tr F Ftilde)`.
8. `prop_1B_hypercubic_coset_eb_cancellation` -- Exact 4-coset `O(4, Z) / G_96` electric-magnetic cancellation `Pi_{O(4)}(chi^E - chi^B) = 0`.
9. `thm_2_chiral_variations_of_self_dual_curvature` -- Master chiral supercharge variations `Q_+-` on `(f_{++}, f_{+-}, f_{--})` (Eq. (27)).
10. `thm_2_semichiral_composite_qplus_closed_and_qminus_eom` -- `Q_+ O_{++++} = 0`, full graded Leibniz `g Q_+ Tr_2(lambda_- f_{++}) = -O_{++++}` for arbitrary `lamMinus`, and `Q_- O_{++++} = -4 g Tr_2(f_{++} (not D lambda)_-)`.
11. `thm_2_antichiral_gluinoball_and_fpp_formulas` -- `Qbar_{dot+-} S_ch = 0`, `Q_+ S_ch`, and `Qbar_{dot+-} f_{++}` formulas (Eqs. (29)--(30)).
12. `thm_2_four_supercharge_anticommutator_closure` -- `{Q_I, Q_J} A_mu = 2 sum_nu (C^ch gamma^ch_nu)_{IJ} F_{nu mu}` and `Q_+^2 lambda_- = 0` vs `Q_+^2 lambda_+ = (not D lambda)_-`.
13. `prop_4_1A_hypercubic_branching_and_invertible_mixing` -- `O_{++++} = -E_1^+ - 2 i T_{12}^+`, invariance of `A_1^+`, `E^+`, and `T_2^+` under all three `SO(3, Z) ~= S_4` generators, and block-diagonal `(E^+, E^-, T_2^+)` adjugate inverse.
14. `cor_1A_1_discrete_cube_surface_flux_ward` -- 4D hypercube `Omega_r(x_0)` discrete Gauss surface-flux Ward identity evaluating `Phi^{surf}_{d Omega_r(x_0)}(J) = cLoc + sum_{x in Omega_r(x_0)} B_{int}(x)` for arbitrary radius `r : Nat`.
15. `thm_1A_ward_eb_channel_decomposition` -- Symmetric mass vs `E - B` anisotropy channel decomposition (Eq. (14)).
16. `lemma_4_1_lattice_dw_split_and_separated_eom_vanishing` -- Exact split `K lambda = D_W(m) lambda - W lambda - m lambda` and separated Berezin EOM vanishing.
17. `thm_3_qplus_cohomology_anomaly_invariance` -- `Q_+`-cohomological invariance `[Q_-(O + Q_+ Lambda)] = [Q_- O]` in `H^*(Q_+)`.
18. `nc1_weak_t1w_diverges_in_physical_units` -- Negative Control `NC1a`: `|Delta mu_EB| -> 0` with `N |Delta mu_EB| -> infinity`.
19. `nc1_macroscopic_slice_thermal_residual` -- Negative Control `NC1b`: macroscopic `t_N = N/3` leaves `(t_N / N_t)^3 = 1/27`, whereas mesoscopic `theta = 3/4` vanishes.
20. `nc2_antichiral_fpp_not_dirac_eom` -- Negative Control `NC2`: lossless Dirac solution (`not D lambda = 0`) with `Qbar_{dot+-} f_{++} != 0`.
21. `nc3_omitted_contact_and_improvement_obstructions` -- Negative Control `NC3a`: non-zero error from omitting `A_N T^mu_N`, coincident Berezin contact, or separated Wilson defect.
22. `nc3_confusing_e_plus_and_t2_plus_breaks_spin_2_0` -- Negative Control `NC3b`: unsplit scalar renormalization (`zE != zT`) injects spurious `O_{----} = Tr_2(f_{--}^2)`.
23. `nc4_cohomological_anomaly_irremovable` -- Negative Control `NC4`: non-zero `Q_+`-cocycle anomaly pairing cannot be removed by any `Q_+`-exact counterterm.

---

## 4. Reproducible Verification Commands

```bash
# 1. Kernel-check Lean 4.19.0 formalization at trust level 0 (0 sorry, 0 custom axioms):
~/.elan/bin/lean -t 0 n1/research/november_semichiral_supercurrent_contacts_20261201/SupercurrentSemiChiralContacts.lean

# 2. Run zero-float exact rational verification & 7-bit ASCII / AST self-audit from /tmp:
REPO_ROOT="$(git rev-parse --show-toplevel)"
(cd /tmp && python3 -I -B "${REPO_ROOT}/n1/research/november_semichiral_supercurrent_contacts_20261201/verify_supercurrent_semichiral_contacts.py" --json)
```
