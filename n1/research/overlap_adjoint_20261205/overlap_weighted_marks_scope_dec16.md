# Issue #305 adjoint-overlap weighted-marks scope review

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint-overlap route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 `/root/scope`. Review date: 16 December 2026.

## Verdict

Accepted conditionally at the stated finite-cutoff, weighted-mark, positive-measure, and gauge-tube scopes. The eleven proof/checker pairs establish exact weighted-minor algebra, high-mark cutoff comparisons, conditional smooth-band and pressure estimates, and tube-restricted position/density statements. They do not close C14, C18, D01, D02, or E11.

The unrestricted interacting gauge ensemble still lacks the required uniform low-mark/source bounds, positive quartet control, normalized physical source hierarchy, and common continuum limits. The holonomy-tube results are separate: they control the declared tube and explicitly leave its complement open. No tube estimate is promoted to an unrestricted gauge-integrated theorem.

No grade, score, milestone, or ledger change is proposed. No checkout edit or publication was made.

## Immutable revision pins

| Object | Pin |
|---|---|
| Repository / branch | `AI-attempts-on-constructing-SUSY-gauge-theory` / `work/305-overlap-weighted-marks` |
| Reviewed head | `c883f21314f3a956e4eda0f0d36e41689e0f8cf3` |
| Reviewed head tree | `c60862ce4ac1e3b6a00725467ecd37b498036684` |
| Reviewed parent | `ec60e23751276a4344bb03ab59cb9acff65373d9` |
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` |
| Input-main tree | `5acee41465353654930f6aa594147471e5031390` |
| Diff | 11 proof manuscripts and 11 checkers added |

`git diff --check 9cb19ba623008afe624e87358c7712ce1859dd82 c883f21314f3a956e4eda0f0d36e41689e0f8cf3` produced no output. No checkout file was modified by this review.

## Proof and checker pins

The first hash on each side is the Git blob SHA-1; the second is the raw-file SHA-256. All paths are relative to the repository.

| Proof manuscript | Git blob SHA-1 | SHA-256 | Checker | Git blob SHA-1 | SHA-256 |
|---|---|---|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_chord_differences_dec16.md` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` | `n1/research/overlap_adjoint_20261205/check_overlap_chord_differences_dec16.py` | `1a7ebd2e09ce1635f513bd97c4afdeb378d22af3` | `30a2720f45c1007bff3329c8ee2755a47813e8897b54644e27c8ede625f92a1c` |
| `n1/research/overlap_adjoint_20261205/overlap_coherent_cutoff_dec16.md` | `6d42ff1c6b0883290b70f063d06636fe1b93b6f5` | `48b216eca71be63f8339c89666f576ac1eb77d66abb5e177e800df633c007874` | `n1/research/overlap_adjoint_20261205/check_overlap_coherent_cutoff_dec16.py` | `a796ea02794750b9f168e88672c54ff1124dba67` | `26a88d5f07f91a5861cb095ec14a28d0e49f6a35b805c187957dfd4543d6e7cb` |
| `n1/research/overlap_adjoint_20261205/overlap_pressure_cutoff_dec16.md` | `36768c25567bd081b70b0bec219e4f4cfb756f1a` | `7534b57e9889101dd0df9a3a6e18c457723439d2d540bf15655e293517b027a5` | `n1/research/overlap_adjoint_20261205/check_overlap_pressure_cutoff_dec16.py` | `03d0491d6c106bea131bbd0c4198875084ff7702` | `e4f23d4949763933438e3d8507b7663e58eb594a6b445ac41fe345569e85c65b` |
| `n1/research/overlap_adjoint_20261205/overlap_screened_pair_dec16.md` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` | `n1/research/overlap_adjoint_20261205/check_overlap_screened_pair_dec16.py` | `4b74282f692f6ed49cf226245720b5986a736e48` | `376df4a10645e152cdbb8726cfccdd6ccae0d1b42c4578036c559038099f9fd0` |
| `n1/research/overlap_adjoint_20261205/overlap_smooth_bands_dec16.md` | `20b7ed7acf19129e967b35f7363a7f9819d4df56` | `69f3808048c39bd8324465b902cc5a7cc0b8a0d664d7c0fcf6997921c50853dd` | `n1/research/overlap_adjoint_20261205/check_overlap_smooth_bands_dec16.py` | `bcda4653a3ea2d39864199f0c92046af0cd336da` | `c6593b3ca7ff455f3deddd8a0bcd27579139488827cbd9b5729b5cfe2e596902` |
| `n1/research/overlap_adjoint_20261205/overlap_soft_minors_dec16.md` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` | `n1/research/overlap_adjoint_20261205/check_overlap_soft_minors_dec16.py` | `ad2e466fe7a6cf0631e367a44dc00c2b6e533dd4` | `ba38d7efad89bfbfa6152ff73ec6398f60a60d9632b3a3b8f4a4742d2e88cf1a` |
| `n1/research/overlap_adjoint_20261205/overlap_tube_density_dec16.md` | `d317fe25f9957b84a500582bb0051184c49ceb69` | `f962ac4981f80a227bf7c47b9a5fd4377654f15b445f04b06a300a263432ab68` | `n1/research/overlap_adjoint_20261205/check_overlap_tube_density_dec16.py` | `1ee1850a9c483c514bc240005f84c170af316219` | `9799c07956d889fcf4bd13b29223511badbcd155d69dd47e9cbc19800f9d6006` |
| `n1/research/overlap_adjoint_20261205/overlap_tube_marks_dec16.md` | `f0f9c9e48a9099aee83dfe73be4a3d8619059643` | `e69bf45bc87f548aaa4421e8f7f83630ebc359ae4e8ea14a15bfa85b62cdb51a` | `n1/research/overlap_adjoint_20261205/check_overlap_tube_marks_dec16.py` | `49ee78a810c503e4967e7b3e0afcc69dd2cd2534` | `bf470a4e7e276d8c8423e256878e49db060918c813484267cf16803d2ae981a4` |
| `n1/research/overlap_adjoint_20261205/overlap_tube_positions_dec16.md` | `a8f74e55a535320f451027a31822b9b42fe18e2f` | `861521555e097ec7af4b62a4264f9efa278eb0e4936f290a65cde8d9daac4008` | `n1/research/overlap_adjoint_20261205/check_overlap_tube_positions_dec16.py` | `8462ad5bbc866b9b98fdd7ddb7dc9072faaabba6` | `0f607388e12127c516cf9aca16395080aa75d078539546a4c06759fbb0f960cc` |
| `n1/research/overlap_adjoint_20261205/overlap_weighted_marks_dec16.md` | `987b5b12a2dbaf658d1f35061965bf92008011e0` | `fef70030166dfb07c4d487b2679c1166eb1145fddba0d25f5d7552bfe9a22900` | `n1/research/overlap_adjoint_20261205/check_overlap_weighted_marks_dec16.py` | `bddc1ac777f18200195cdcae08fd5fe5bfd09eb4` | `f90c603641be9c5e6f32c8d0ff7e82ddc6e66a1d608f6d8defb2187de45e4d53` |
| `n1/research/overlap_adjoint_20261205/overlap_weighted_tail_dec16.md` | `8e318cdd64ab406c5373b8433e192205900c0f6f` | `febbcc899a3146a38057d80f57657b72d7d4cf44ea7e934c1993ad21736dbaa8` | `n1/research/overlap_adjoint_20261205/check_overlap_weighted_tail_dec16.py` | `5947951c9546d1ce50da9d2f9553b2789df3903b` | `4a3dd549863b7b8bc5cf343cff65f33f83d8a33ed3ccb9a30388e6af47f74816` |

## Checker replay

Each submitted checker was run directly with `python3 -I -B` from the reviewed head.

| Checker | Exact checks |
|---|---:|
| chord differences | 19,985 |
| coherent cutoff | 16,827 |
| pressure cutoff | 11,646 |
| screened pair | 61,456 |
| smooth bands | 10,352 |
| soft minors | 9,541 |
| tube density | 3,728 |
| tube marks | 1,932 |
| tube positions | 2,484 |
| weighted marks | 14,398 |
| weighted tail | 22,848 |
| **Total** | **175,197** |

All eleven replays passed.

## Exact finite and conditional content

1. `overlap_soft_minors_dec16.md` retains all chiral kernel lines and proves the weighted mixed-minor expansion with arbitrary zero spaces. It keeps coincident distinct lines, exact matching factorials, and does not divide by a fixed-field vacuum. The resulting estimate is finite-cutoff algebra and a fixed-resolution sufficient condition; it does not prove uniform interacting mark moments.

2. `overlap_weighted_marks_dec16.md` bounds the complete weighted terminal hierarchy by tree moments, including the top density and all ordered terminal words at fixed resolution. The bound is conditional on the tree moments. It does not prove that the required moments, small positive quartets, or zero-sector gauge weight are uniformly controlled in the unrestricted interacting sequence.

3. `overlap_weighted_tail_dec16.md` compares marked coefficients with and without an upper spectral cutoff, retaining low unmarked factors and zero marks. Its boundedness equivalence is for the weighted-position test through a prescribed degree. It does not bound the remaining coherent low readings or construct the interacting massless source limit.

4. `overlap_chord_differences_dec16.md` gives an exact mesh-weight criterion for the two-label weighted mass with the neutral inverse included. The invertible-vacuum expression and the separate kernel contribution are both retained. A bounded moment hypothesis is still an input, not a consequence of the finite identity.

5. `overlap_screened_pair_dec16.md` bounds the weighted mixed pair by a high spectral cutoff, commutator differences, and a positive-mark expectation. It explicitly leaves the positive mark estimate on the interacting measure to be supplied.

6. `overlap_smooth_bands_dec16.md` supplies spatial smooth-band deletion and logarithmic inverse weights. The remaining low insertion bounds in the interacting measure remain open. `overlap_coherent_cutoff_dec16.md` gives a bounded comparison between the cutoff and full inverse readings when the low moments are bounded; it claims no converse from terminal-word boundedness and no estimate of the remaining coherent low readings.

7. `overlap_pressure_cutoff_dec16.md` supplies a simultaneous vacuum-unit event and explicit cutoff choices. Its comparison includes forced zero marks and the original full kernel, but neither estimate bounds the remaining low readings.

8. `overlap_tube_marks_dec16.md` controls all weighted mass coefficients in the declared noncommuting holonomy tube, including resonant fields and true kernel saturation. The tube complement in the original ensemble remains open.

9. `overlap_tube_positions_dec16.md` proves convergence of centered fine position readings after the tube integral under its marked-ball and outer-tube hypotheses. It explicitly gives no estimate on unrestricted complementary gauge fields.

10. `overlap_tube_density_dec16.md` constructs the limiting **free** centered position density and its weighted step-density convergence. It explicitly does not prove convergence on the full gauge integral or an interacting continuum hierarchy.

## Unrestricted ensemble versus gauge tube

| Domain | What is established | Boundary |
|---|---|---|
| Unrestricted original gauge ensemble | Exact weighted minors, finite cutoff comparisons, conditional high-mark/pressure estimates, and criteria reducing terminal control to weighted moments | Uniform low-mark moments, positive quartet/zero-sector weights, full source normalization, and interacting continuum convergence remain unproved |
| Holonomy tube | Radial determinant comparison, all marked coefficients, centered position comparison, and free density convergence inside the declared marked ball | The gauge-tube complement is uncontrolled; tube bounds cannot be integrated into a full interacting theorem without a complement estimate |

## Full-criterion scope

| Criterion | Accepted contribution of this branch | Remaining obstruction |
|---|---|---|
| C14 | Weighted mixed-minor algebra, high-mark tail/cutoff comparisons, and tube-restricted fixed-resolution source bounds | Physical-resolution infrared/source integrability under the full gauge law, including low marks, small positive quartets, zero sectors, and a valid normalized source mechanism |
| C18 | Conditional vacuum-unit pressure/cutoff comparisons and tube-restricted normalized coefficient bounds | Vacuum extraction, common-history normalization, and uniform physical source ratios through the actual induction |
| D01 | Conditional weighted pair criteria and free/tube position-density convergence | Full interacting two-point cutoff convergence after the gauge integral, including the low-energy contribution and nonzero physical normalization |
| D02 | Finite weighted higher-source criteria and fixed-degree cutoff comparisons | Uniform higher-source test-space bounds, tightness, coincident extensions, and convergence in the required interacting limits |
| E11 | Finite chiral weighted algebra and free/tube restricted separated-position controls | Full separated continuum supersymmetry Ward identities for arbitrary physical insertions and both chiralities |

The baseline criterion source is `n1/research/overlap_adjoint_20261205/overlap_baseline_review.md`, Git blob `c5f665f32e4f47686fbbd2cf44f560d81ef6f66a`, SHA-256 `dc6233203856cfe503b42908388eecbdfd0516e72a7f1182b53c65271ffa213e`. Its unchanged records are historical baseline labels: C14 partial, C18 partial, D01 open, D02 open, and E11 open. The canonical `n1/milestones/ledger.json` at input main instead records all five current `adjoint_overlap` grades as partial: C14, C18, D01, D02, and E11. The present branch supplies conditional refinements only; no criterion closure follows.

## Xu comparison

The pinned primary source is `SYM_mass_gap.tex`, Git hash-object `2a30f8dea1140a81376cf0c5eaae7e7b7c48499a`, SHA-256 `0755fd7d4cfc07484c29821b153694d159a92097907ee6274a5e2828dc1f21bc`.

Xu lines 64–73 state the mass-gap argument under a continuum theory, specified local operator identities and short-distance bounds, and say that construction of the theory is a companion problem. Lines 86–108 and 259–285 use separated chiral factorization, pure-vacuum clustering and vacuum-sector assumptions.

Xu lines 162–173 and 716–741 explicitly take the continuum theory and the vacuum representation as given; the construction must first take a fixed-volume continuum limit, select an infinite-volume vacuum, tune the adjoint Majorana mass and establish the local identities in the same continuum theory. Lines 359–368 and 872–874 require the excited-state local relation

$$
\Phi_0-\xi\mathbf 1=qY .
$$

The weighted-mark and gauge-tube estimates supply neither the continuum construction nor this local operator identity. Xu is therefore a conditional implication downstream of continuum/vacuum/operator hypotheses, not evidence that the unrestricted overlap sequence satisfies those hypotheses.

## Final scope statement

The branch is a valid finite and conditional weighted-mark supplier. It sharpens cutoff and tube-restricted control but does not close C14, C18, D01, D02, or E11. The unrestricted low-mark/source problem, full gauge complement, physical normalization, interacting continuum limits, vacuum factorization and Xu’s local operator implication remain open.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao.
