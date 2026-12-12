# Independent Wilson static-transport scope and scientific grade review

Human operator: Li Botao.
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer. This is not external human approval and not approval from a different model family.
Date: 12 December 2026.
Issue: #270, Wilson–Majorana static transport and current sheets.
Audited packet: `f05edd12652ce05f09b14cd6e60ed7b399e4714e` through `814d639f6b88088108fb2c51d4a6d837fa7dad24`.

The packet changes exactly 14 files in `n1/research/joint65_20261211`: seven proofs and seven checkers, with 2,956 inserted lines. The actual ledger at the audited tip is `n1/milestones/ledger.json`, Git blob `247ea74b8bf2b5a803ebe017fe132760790d4cd4`, with `assessed_main` `55730963e6a2ea757c40539c7bab107a992be62b`. No repository, ledger, posting, or external state was changed by this review. The scientific disposition is to accept the finite checker replays and each proof at its stated scope, with no grade or ledger-status change.

## Immutable artifact ledger

All listed artifact blobs are the exact bytes at the audited tip.

| Proof | Proof blob | Checker | Checker blob | Verified proof commit |
|---|---|---|---|---|
| `wilson_casimir_interpolation_dec12.md` | `aaf1fc5d886d43630c7ebf7727ea3ea12b1a8f03` | `check_wilson_casimir_interpolation_dec12.py` | `2853ad1c78db3b843847ff5a47ad3eff949531f9` | `ec93e181de11ab354b4a03ef786b7d8817e5c375` |
| `wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` | `check_wilson_sheet_contacts_dec12.py` | `1a14afdb8e9fa123a0fcd21ffc9002ddf4dc2aa5` | `5ec54f28f853fb993318368092c85a306177ab19` |
| `wilson_sheet_derivatives_dec12.md` | `571fd6af9db001545c2d8da494238f3e82836e0f` | `check_wilson_sheet_derivatives_dec12.py` | `a71c2ebecb61a9e264027fab68058b317e9ec8ee` | `814d639f6b88088108fb2c51d4a6d837fa7dad24` |
| `wilson_sheet_mass_disk_dec12.md` | `57ac94649b166c73ce2be4c51da5bffcf5a27361` | `check_wilson_sheet_mass_disk_dec12.py` | `47b97b43420576a4b4f5b2b01ba8144005707379` | `a46a7b483c31400c0ec1bf78fa1d860ad42baa18` |
| `wilson_sheet_pair_dec12.md` | `6a195ee55020dc33c5fabce790c204b240dff301` | `check_wilson_sheet_pair_dec12.py` | `719a063ba4db5e7475ad4c1dfedafff52d85ffb7` | `a7da9e8990881faf99d4100a041da7cc3f6e57a2` |
| `wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `check_wilson_sheet_rosters_dec12.py` | `1407033673e5a7d50054a32c88b2593b7888f91d` | `6e3952499c9c7de555dab31db2e1e9c9b807f720` |
| `wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `check_wilson_static_iteration_dec12.py` | `392d5c6e512d960fc72fd27c38867745a914383d` | `8195a4f55ea6d3fab9a95a95048a2cb3b71e135d` |

All seven proof commits are ancestors of the audited tip. The static-iteration proof commit `8195a4f...` is the one-line proof amendment after the checker/proof introduction commit `f80aeab38007856a3391e3f4ce45edfd7405c9ec`; the checker was replayed from the final tip bytes.

## Pinned direct inputs

The proofs all declare input main `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. The directly cited same-directory research inputs resolve at the audited tip as follows:

| Input | Git blob |
|---|---|
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `wilson_centered_mass_disk_20261212.md` | `4b4053f32db8fa50b692eb76d80e076ee1838327` |
| `wilson_current_mass_response_dec12_second.md` | `62244694b968ba6fd783fa2e51c09168cf619a18` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `wilson_two_sided_time_dec12_second.md` | `1eb269bd52c98777aa073a07a9537a12ea0fdc54` |
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |

The source proofs also cite the original Wilson current, canonical-source, and thermal-transfer files outside this packet; those references are retained as cited inputs and are not treated as new results of this packet.

## Portable checker replay

Run from the repository root using only immutable tip bytes:

```sh
for f in \
  check_wilson_casimir_interpolation_dec12.py \
  check_wilson_sheet_contacts_dec12.py \
  check_wilson_sheet_derivatives_dec12.py \
  check_wilson_sheet_mass_disk_dec12.py \
  check_wilson_sheet_pair_dec12.py \
  check_wilson_sheet_rosters_dec12.py \
  check_wilson_static_iteration_dec12.py
do
  python3 -I -B - < <(git show 814d639f6b88088108fb2c51d4a6d837fa7dad24:n1/research/joint65_20261211/$f)
done
```

All seven commands exited with status zero. Final assertion totals were:

| Checker | Total |
|---|---:|
| `check_wilson_casimir_interpolation_dec12.py` | 22,706 |
| `check_wilson_sheet_contacts_dec12.py` | 43,545 |
| `check_wilson_sheet_derivatives_dec12.py` | 4,327 |
| `check_wilson_sheet_mass_disk_dec12.py` | 5,735 |
| `check_wilson_sheet_pair_dec12.py` | 27,620 |
| `check_wilson_sheet_rosters_dec12.py` | 34,740 |
| `check_wilson_static_iteration_dec12.py` | 14,838 |

## Proof-by-proof scientific scope

### Exact kinetic transport

The Casimir interpolation proof gives an exact output-side polynomial transport identity for every electric spin band, including charged sectors and colliding nodes. It supplies coefficient, word-length, and band-width bounds for finite static words. It does not estimate the full Wilson partition ratio, a complete physical source norm, a tuned mass, or a Ward determinant.

### Static-sector iteration

The static proof bounds

$$
\left|\log\frac{\|T_{S\otimes R}\|_M}{\|T_S\|_M}\right|
\le \frac{2s\log\beta+C^{k+1}}{2k+1}.
$$

and derives a subpower bound for fixed static clusters and bounded additional spectators, including both signs of mass. The estimate is a log ratio per time step. The proof explicitly does not bound the full large-period partition ratio by a constant, prove the uniform upper bound needed for a complete normalization argument, or resolve the physical Ward mass. It does not assume spacetime Pfaffian cancellation.

### Coincident current sheets

The contact proof bounds every fixed ordered current product with spatial profiles of squared norm at most one, all temporal coincidences, shared temporal leaves, and the full joint coherent contraction. Its bound is in lattice current units:

$$
\left|\langle O_1(t_1,f_1)\cdots O_k(t_k,f_k)\rangle_m\right|
\le C_{J,k,\epsilon}\,\beta^\epsilon
\left(\sqrt\beta+\frac{\log N}{\sqrt\beta}\right)^k.
$$

The proof retains the actual contact algebra and static-sector factors. It explicitly states that the cost may grow, that the result suffices for time sets of relative size $O(N^{-\delta})$ at fixed moments, and that it does not permit arbitrary physical inverse-spacing factors.

### Complete time rosters

The roster proof establishes vanishing time moments of complete current sheets, with the supremum over spatial profiles inside the time sum, no removed time tuples, and the antiperiodic seam retained. It also covers the normalized counting pairing against arbitrary product profiles in the stated lattice units. The final scope statement explicitly does not pay the physical inverse-spacing factors of a dimension-$7/2$ insertion, identify contact subtractions, or infer a relative Ward ratio.

### Uniform two-sheet comparison

The pair proof compares the original two-current coefficient with the free thermal Wilson coefficient uniformly in mass, time, spatial profiles, and contact, with absolute error tending to zero. It retains the joint clover leaves, order, and antiperiodic continuation. It explicitly does not divide by a vanishing comparison quantity, control the relative error of a vanishing long-time coefficient, or bound the inverse of the Ward mixing matrix.

### Complex mass sheets

The mass-disk proof gives a volume-uniform analytic bound for complete ordered current coefficients on admitted complex mass disks, including unbounded angular placements and all contact configurations. Its real-partition lower bound controls the scalar denominator used in the proof but gives no nonzero lower bound for the physical Ward mixing determinant. The exceptional set in the alternative radius construction need not avoid a critical mass.

### Mass derivatives and physical time differences

The derivative proof controls all fixed mass-derivative orders and centered time differences in the stated normalized sheet units, including the two normalized Ward determinants with their complete denominator derivatives. The weighted quantities tend to zero on the declared disks. The proof explicitly supplies no sign of the determinant numerator, no relative accuracy for the cancellation, and no lower bound on the second Ward determinant.

## Actual B08 descendant comparison

The current ledger's Wilson statuses are retained exactly:

| Gate | Ledger status | Effect of this packet |
|---|---|---|
| B08.1 | Complete | No change. The packet does not replace the already accepted physical prescription and finite response. |
| B08.2 | Complete | No change. The packet supplies no new determinant-conditioning gate closure. |
| B08.2.1 | Complete | No change. |
| B08.2.2 | Complete | No change. |
| B08.2.2.1 | Complete | No change. |
| B08.2.2.2 | Complete | No change. |
| B08.3 | Partial | No change. |
| B08.3.1 | Complete | No change. The packet does not replace the accepted bundled local-ideal classification. |
| B08.3.2 | Complete | No change. The packet does not replace the accepted electric/magnetic strictness result. |
| B08.3.3 | Partial | Unchanged. Static norms and current sheets do not prove a strictly negative complete signed Ward numerator at the lower endpoint, nor the separate same-family nonzero denominator. |
| B08.3.4 | Complete | Unchanged. The packet supplies no new positive-side award. |
| B08.3.5 | Open | Unchanged. No actual same-family critical masses or sufficiently small residuals with $N$ times the original Ward mass tending to zero are constructed. |
| B08.3.6 | Complete | Unchanged. The packet's bounded lattice-unit current estimates do not supersede the existing complete-current supplier or expand its scope. |
| B08.4 | Open | Unchanged. No compatible interacting critical bare trajectory with additive tuning is constructed. |
| B08.5 | Partial | Unchanged. No critical-trajectory locality/source-domain theorem or identification with the complete renormalized soft-mass coefficient is supplied. |

Thus the parent B08 remains open on the Wilson route. In particular, a per-time-step static log-ratio estimate, an absolute two-sheet comparison, or a complex mass disk cannot be promoted to actual tuning, a compatible trajectory, or critical source identification.

## Pertinent C, D, and E clauses

| Gate | Existing ledger status | Scope comparison |
|---|---|---|
| C14 | Partial | The packet improves bounded lattice-unit current sheets, contacts, time moments, and fixed-degree mass derivatives. It does not provide the physical-resolution source integrability on the actual critical trajectory, the required absolute-to-signed normalization comparison, or the near-zero/composite source ratio. |
| C18 | Partial | Static-sector pressure costs and joint current bounds are supporting estimates. They do not extract the prescribed accumulated vacuum contribution on a moving physical trajectory, control normalized retained sources after all integrations, or remove exponential volume loss for the complete physical source family. |
| D01 | Partial | The two-sheet comparison is an absolute finite-lattice-to-free statement under its stated Wilson family. It does not prove convergence of the specified renormalized two-point family along the actual common tuned mass/coupling trajectory with the required physical low-energy limit. |
| D02 | Partial | The packet controls fixed sheet degree, fixed mass-derivative order, and fixed time-difference order. It does not establish all higher physical source coefficients with uniform physical-spacing convergence. |
| D03 | Partial | The time-roster and contact estimates support selected bounded lattice-unit distributions. They do not furnish the unrestricted generating hierarchy, a common physical contact-subtraction scheme, or the full renormalized coincident extension. |
| D04 | Partial | No actual Ward-critical Wilson trajectory or common unrestricted physical source hierarchy is constructed. |
| D05 | Partial | The pair result approaches the free comparison and therefore supplies no nonzero separated interacting continuum witness. |
| E07 | Partial | The packet retains complete current/contact algebra on fixed bounded words, but does not control the physically normalized unrestricted defect, ordinary-source surplus sectors, operator mixing, or current/contact normalization on the critical trajectory. |
| E08 | Partial | The sheet estimates do not perform the missing physical coarse-field and complementary-domain integration, all-depth local renormalization, irrelevant scaling, or one common physical current/contact normalization. |

The F gates are unaffected: no global charge-domain, adjoint, invariant-domain, physical supersymmetry-action, momentum-normalized anticommutator, same-chirality algebra, or vacuum theorem is supplied.

No nondefault grade is assigned. No score, ledger criterion, or acceptance condition changes.

Signed scope review: **OpenAI GPT-5.6 Luna**, distinct internal GPT reviewer. This attribution is neither external human approval nor approval from a different model family.
