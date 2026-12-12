# Independent audit of PR 281 and its bounded integration correction

Reviewer: OpenAI GPT-6 Astra Pro agent `/root/review_rotation`.
Date: 12 December 2026, Asia/Shanghai.
Repository: `lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`.
Original PR: `281`, head `2bc57b5463c73de062896a27f60ef98e4bfe50db`.
Original author attribution, Lean statements, source manifest, Python checker and historical review are preserved.

## Decision and independence boundary

The original packet is **not accepted as a physical same-witness closure theorem**. Its formal closure predicate contains descriptor equality, graph ranking and status labels, not the physical supplier predicates. The corrected main note and README are acceptable for integration as a finite descriptor/provenance audit, subject to the integrating reviewer's acceptance of their exact frozen diff. They prove no new physical gate and request no score change.

I independently reviewed the original claims and pinned sources, identified the mathematical and scope defects below, and prepared the two corrected documents. Consequently I do not count this receipt as an independent second review of my own correction text. The parent agent `/root` separately reviewed the central correction diff, including the Ward hypotheses, depth/side distinction, Berezin direction, trace/log distinction and seam argument. The final four limited clarifications were sent back for its exact-hash acceptance: the donor positivity hypotheses, absence of a physical SUSY-variation derivation from quantum numbers, historical status-model wording, and the flat-holonomy denominator limitation. No remote mutation or merge was performed by this reviewer.

## Frozen files and exact changes

Corrected directory: `review_rotation/pr281_corrected/n1/research/cliff40_20261126/20/`.

| File | SHA256 | Treatment |
|---|---|---|
| `same_witness_closure_and_gate_matrix.md` | `0e852326c95fc048e71e5c1790592ddb5be076bafdbb2f27026ac6d6b5a301dc` | Corrected scope and mathematical interpretations |
| `README.md` | `23f07bfc210ef63d552f866e6d3c295555f31a4eac43b568684c54430d4f844b` | Corrected summary and verification status |
| `SameWitnessClosureAudit.lean` | `d4a26134add3a43d15022c1c615a2868c3937b93226b19ca6f0b7e464776d892` | Byte-identical to original head |
| `verify_same_witness_closure.py` | `23ebb9d418af707ad94e1d32f7a0ed22735f3db4b6706dd79c7bc222d38defa5` | Byte-identical to original head |
| `source_registry.json` | `5b60f921f315fe6f6304390af980504d47a700957337fb7f456dc0a3277f3e5e` | Byte-identical historical registry |
| `scope_review.md` | `2d9c9bfbfdf5e02141d467bb7cbd538459cca8675336cfb95f65ddd1c3a5c8bf` | Byte-identical historical review; superseding correction explicit |

The exact diff is `review_rotation/pr281_corrections.diff`, SHA256 `d055eb21adfc96cfc1bd73a057966251a0566b5fee1e9efb30e927fdbf562f32`.
The two-file correction manifest is `review_rotation/pr281_corrections_manifest.json`, SHA256 `89f4d2667327dd5d915f01feb2c4516d024a6394c5aabcba6bf3ff3a008a7ad1`.
The reproducible preparation script is `review_rotation/prepare_pr281_corrections.py`.

## Accepted mathematical scope and corrected defects

1. **Descriptor consistency is the formal result.** `SameWitnessClosure` requires a topological ranking, compatible `WitnessSpec` records, equality of node and gate descriptors, and every supplied status to equal `mergedMainClosed`. There is no measure, operator, Ward-root equation, physical source bound or accumulated remainder in that definition. Theorem 21 extracts record consistency and graph acyclicity. Theorem 22 rejects the incompatible enumeration label that it is given. Theorem 23 compares declared Boolean evidence flags. None authenticates a live repository, executes a compiler, or proves a physical supplier. A rational negative-mass descriptor is not an interacting critical trajectory.

2. **The Ward implication needs its full hypotheses.** With the packet's notation, the two assumed bare identities and defect splits give

   `s_i + A tau_i + (mu_N + muHat_N)c_i = 0`, for `i = 1,2`.

   Only after imposing `c_1 != 0` and `s_1 + A tau_1 = 0` does it follow that `mu_N + muHat_N = 0`, and hence `s_2 + A tau_2 = 0`. Those are the actual hypotheses and two-channel scope of `single_trajectory_ward_linear`. A third channel needs its own identity with the same coefficients. The physical calibration and nonzero readout are not proved by this algebra. The updated note also distinguishes operator parity/dimension comparisons from the complete physical SUSY variation with its coupling and contact terms.

3. **Depth is not lattice side.** The descriptor uses refinement depth `N`, terminal side `R_m`, and fine side `n_{N,m} = R_m 3^N`. Therefore `log(n_{N,m}/R_m) = N log 3`. A formula whose source uses a logarithm of the fine side cannot substitute `log N` for that expression. The exact coefficient ratios remain `s_SYM/s_G = 9/11` and `s_2,SYM/s_SYM^2 = 1/3`; the actual running remainder and matching remain requirements.

4. **The physical-scale interpretation was unsupported.** The declaration named `four_log_n_schedule_collapses_physical_scale` proves a rational descriptor mismatch and an integer sign. Its statement contains no physical scale or limiting trajectory. The correction removes conclusions about physical-scale collapse, continuum triviality and a numerical critical-mass cutoff derived solely from a perturbative leading coefficient. Identification of the prescribed branch with the actual Ward root remains unresolved. Likewise a decaying partition lower bound does not prove that the partition tends to zero; for a varying mass the decay of the displayed lower bound itself requires a rate. For example, with `|m| = 1/V^2`, Bernoulli's inequality gives `(1 - 1/V^2)^(6V) >= 1 - 6/V`, so that factor tends to one.

5. **Full seam transport survives even blocking.** The integer identity `(-1)^(2^s) = 1` does not imply a change from antiperiodic to periodic torus spin structure. For an ordered partition of the fine temporal circle into blocks, the product of the coarse block seam products equals the product of every original fine seam sign, namely `-1`. This holds for even as well as odd block sizes. The ratio-three calendar can be retained for its actual centered-block construction without the false spin-structure inference. The historical Lean integer statement is preserved.

6. **The centered calculation is a trace, not a logarithm.** The pinned centered-obstruction source proves

   `Tr[Q_out^T Q_out - Q_in^T Q_in] = 2176 t^2 / [243(1+t^2)^2]`.

   It does not identify that expression with a difference of `Tr log M`. The source's subsequent nonzero Pfaffian-polynomial coefficient rules out invariance on an open mass interval; it does not rule out equality at every prescribed individual tuned mass. The corrected main note observes both limits.

7. **Bare composition does not prove the generated induction.** The pinned composed-kernel bound gives `Re L_op >= m + 1/[4j L^4(L-1)]`. Thus `|m| <= 1/[8j L^4(L-1)]` is a sufficient bare composed-block margin. This is not an exact direct-block gap formula and is not a uniform theorem for every next interacting operator. Sequential ratio-three polynomial composition retains all fields and source terms, but the next-step locality, coherent coarse data, complete support, source and gap premises must still be supplied. The corrected text preserves the unresolved `04/`, `07/` and `19/` supplier assumptions.

8. **The Berezin direction is explicit.** For the original `12V` generators and `lambda = sqrt(2 kappa) chi`, the measure transforms as `dchi = (2 kappa)^(6V) dlambda`. Hence `Z_hopping = (2 kappa)^(6V) Z_canonical` with the declared action conversion. The finite Grassmann algebra has dimension `2^(12V)` over its gauge/commuting-source coefficient algebra; this does not make the full coefficient algebra finite-dimensional. No source, contact, color or spinor term is discarded.

9. **Reflection positivity remains conditional on the physical hypotheses.** The graded donor pair estimate assumes the full metered, support, reflection and parity-dependent positivity conditions and retains signed denominator prices. Identifying that donor hierarchy with the one-Majorana physical hierarchy is a separate requirement. The coincident-contact integer implication `0 <= g_pos < c_contact => g_pos - c_contact < 0` is correct under its hypotheses and is not a universal physical sign theorem. A trivial-background antiperiodic gap alone also supplies no all-gauge denominator bound; allowed flat holonomies must be retained.

The dated correction explicitly supersedes stronger interpretations in the original PR description, historical review and preserved comments. The original status labels and score values are frozen historical model data. In particular the model's `mergedMainBoundedConditional` label for node 20 is not evidence that PR 281 had merged at its base.

## Verification performed and its precise limit

All six original packet files were fetched at the exact PR head and compared with the local copies by Git blob hash. All 64 registry inputs were fetched through GitHub at their exact repository, commit and path. Their Git blob hash, SHA256 digest and byte count independently match the registry: 47 historical-main inputs, 11 pinned upstream inputs, and six historical open-PR premises; 3,038,366 bytes total. No source was silently substituted with current main. The input cache is `review_rotation/pr281_source_cache/`.

The authored full command requires Git objects unavailable in this environment. I did **not** create a simulated checkout, emulate Git subprocess success, claim that the authored Git-source function passed, or claim a fresh Lean compilation. Instead the independent harness verifies the exact API bytes and builds an explicit filesystem fixture containing the two verified historical task/catalog files needed by the non-Git audits.

Portable invocation from the repository root (replace the source-cache path with the location of the pinned files):

```bash
python3 -I -B docs/maintenance/reviews/check_pr281_review_20261212.py \
  --packet n1/research/cliff40_20261126/20 \
  --source-cache /path/to/64-pinned-source-files \
  --output docs/maintenance/reviews/pr281_api_review_receipt_20261212.json
```

Each input cache filename is its exact registry ID followed by `.txt`; obtain the bytes from the repository, commit and path recorded in `source_registry.json`. The cache is an explicit input and is not duplicated in the published packet. `--fixture-root` optionally selects a retained fixture directory; when omitted, a fresh temporary directory is removed after the run. `--output` selects the receipt path and otherwise defaults to `pr281_api_review_receipt_20261212.json` in the current directory. The portable harness was rerun successfully from `/tmp` with the default temporary fixture, then copied to an unrelated `docs/maintenance/reviews/` location and rerun with a relative packet path, explicit fixture directory and nested output path. Both executions produced identical receipt contents, and all six frozen packet hashes remained unchanged.

The six unchanged authored audit functions perform 433 assertions: ASCII/AST 14; dependency graph and task data 103; calendar and finite subcontrols 203; witness/catalog comparisons 63; declaration alignment five; original negative controls 45. These are finite controls, not analytic closure proofs.

The independent phase performs 280 assertions: 192 exact source size/blob/SHA checks; seven registry-shape checks; three citation-set checks; five explicit Ward counterexample checks; 37 full-seam-holonomy checks including even blocks; four varying-mass controls; 32 depth/side checks. The Ward counterexamples show separately that the bare identity without calibration, and calibration without a nonzero readout, fail to imply zero mass. The seam checks multiply every fine sign over a complete temporal circle and do not replace the actual cocycle by per-hop parity.

Harness SHA256: `0f65640a2391c466e5e20956f035dd69d5e9c472bec4eb9cb0e9bb84618ce912`.
API/check receipt: `review_rotation/pr281_api_review_receipt_20261212.json`, SHA256 `f49bd021068f294ed29677c28723421514ae4875bbb2c8bf5cfb2b1f0a7b3203`.
The receipt records every exact source pin, all six corrected-packet hashes and the explicit false values for fresh Lean, authored full CLI, and authored Git-source-function execution.

## Canonical-credit dependency check

I inspected `n1/milestones/ledger.json` at main `c8b20ade0087bc3dee538e635c40548a6f503185`, Git blob `fd0c8040deacdd6d2a3aec4ee09ef941919d9c8e`. A recursive search of every ledger field finds no occurrence of the PR 281 path, closure module/note names, rejected physical-scale declaration name, `cliff40_20261126/17/`, `cliff40_20261126/19/`, or the centered-obstruction, composed-gap, graded-pair and original Majorana-block filenames examined here.

The Wilson C05/C06/C10 complete credits use separately reviewed exact blocking and joint-norm proofs. C16 partial credit explicitly excludes a common physical volume inverse and arbitrary ultraviolet induction; C17 partial credit excludes the full local interacting effective density and critical calibration; C18 partial credit excludes moving-trajectory normalization, negative critical-mass calibration and the full ordinary/current source family. Wilson B08 remains open. The comparison also recorded the corresponding overlap sources and statuses for ten potentially relevant milestone rows.

Thus no accepted canonical conclusion was found to depend on the rejected interpretations identified in this review. No downgrade is requested on this evidence. This is a dependency check of the identified defects, not a fresh proof audit of every credited theorem, and it must not be presented as an unconditional validation of the entire score ledger. No score may be inferred from these test counts, descriptor labels, later merges or conditional supplier names.

Dependency receipt: `review_rotation/pr281_canonical_dependency_check_20261212.json`, SHA256 `78ad162050467655bc41970a72ae4c27478c6cc895eac4f2964f7abd97216db1`.

Signed electronically by `/root/review_rotation`, with the correction-authorship and verification limits stated above.
