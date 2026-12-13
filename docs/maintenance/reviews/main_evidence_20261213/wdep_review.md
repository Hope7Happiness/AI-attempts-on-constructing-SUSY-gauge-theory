# Independent provenance and replay review of the Wilson B08 evidence

[#15](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/15) · [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) · Wilson–Majorana · 12 December 2026, America/Los_Angeles

Human operator Li Botao. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`.

**Decision.** I accept the bounded preservation of 37 ledger files, 128 supporting files and the five finite replays below. **Zero new credit.** The lower sign in B08.3.3 remains open. This review addresses provenance, coverage and reproducibility of these five checks. It makes no new assessment of the mathematical results.

## Revisions and independent byte comparison

| Object | Git ID |
|---|---|
| Sole parent and input main | `f606c803ba774e185320e63950c5b250f40aff44` |
| [Reviewed candidate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5b203d77cd0dfcb62751f811da24b22282469cb5) | `5b203d77cd0dfcb62751f811da24b22282469cb5` |
| Candidate tree | `7a70aeb9eb596859cbe5d9aaf96b44a004daca39` |
| Untouched `n1/milestones/ledger.json` blob | `247ea74b8bf2b5a803ebe017fe132760790d4cd4` |
| Fetched [PR 166](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/166) witness | `2ba2f6970e4f4ab87f25911f5f1dcb94287b9151` |
| Fetched [PR 239](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/239) witness | `ec52621d5f3b68c565bc20562091d8332c18b6bb` |

I traversed Wilson B08 `closure_evidence` in the input ledger, resolving source IDs through `evidence` and selecting PRs 166 and 239. There are 62 references including parent summaries and 39 on leaves. The leaf counts in order B08.1, B08.2.1, B08.2.2.1, B08.2.2.2, B08.3.1, B08.3.2, B08.3.3, B08.3.4 and B08.3.6 are $2,3,4,6,4,3,1,8,8$. Two files are each cited twice at leaf level. The distinct total is 29 paths from PR 166 and 8 from PR 239. All 37 match the explicit ledger commit, original path and blob.

The complete raw tree diff contains only 165 new `100644` files under `n1/research/cliff40_20261126/15/`. There are 128 Markdown, 30 JSON and 7 Python files, 2,503,234 bytes and 119 distinct blobs. I checked each candidate file against the bytes at its original path in an immutable source commit, recomputed its Git blob ID, checked the corresponding fetched PR tree and verified commit ancestry. I parsed each JSON file and each Python syntax tree. The table assigns one verified witness per path. Repeated identical source copies can have more than one valid witness.

| PR | Source commit | Ledger paths | All witnessed paths |
|---|---|---:|---:|
| 166 | `b488e320a1a0b61d99ebbba9f1a5845a1796a245` | 2 | 2 |
| 166 | `f93e673a00254e362fda297b2ba8ff8b993837d1` | 3 | 10 |
| 166 | `5e00d7b396f2292603f10d290053175e56e2f2a2` | 4 | 17 |
| 166 | `adc1a824abc067c719c812d7ccc8070c79e58d0a` | 6 | 22 |
| 166 | `1f014a7797c1b7c8b9208652b4343c710bf8ae8f` | 5 | 13 |
| 166 | `33ccfa53546e17686c81176be135f445759b14af` | 1 | 1 |
| 166 | `7e9f165bab5eae628409d158ba6c9ec9f38cc2ce` | 8 | 81 |
| 239 | `9942eea8a4cdf52620a997b54ae41ccb4e47ddd1` | 8 | 19 |

For each added path in lexical order I concatenated its lowercase content SHA-256, two spaces, the repository-relative path and a line feed. The SHA-256 of those 165 lines is `10566342be1e1881b61689025aef489a99388e499a0761421c0b18d7434d1b5b`.

## Scientific inputs and scope

- The complete-current transport theorem retains its four linked proofs of the short-time bound, unpadded interpolation, local Haar transport and two-readout estimate. I checked the seven imported and four concurrent inputs of `b08_complete_current_20261128/normalization/source_registry.json` by byte count, SHA-256 and Git blob. The seven imports also match `a539cdbd386742764ec36ba1e963eb8bededdca7`. The energy packet's seven current and four readout records and the eight physical-conditioning input records match the preserved files. The two current proofs support the same historical B08.3.6 supplier once.
- The positive-endpoint acceptance receipt matches its four reviewed artifacts and its mathematical and scope reviews. Its five inherited scientific blobs are present. All four SHA-256 inputs of the standalone mass checker match, including its imported tilted-coercivity fixture. The numerator calibration and determinant anchor have both the copied inputs and their byte-identical original proof files.
- The shared `b08_bv_current_defect_20261201/construction_manifest.json` fixes $3\mid N$, $N\ge36$, $t=N/3$, $g_N^2=1/\log N$ and the original thermal family. The lower side is $-1/2592$. The upper search value is $1+2\cdot24^{12N^4}N^{192N^4}(416N)^{4N/3}$. Only the upper sign supplier B08.3.4 has the cited positive-endpoint acceptance. B08.3.3 remains partial in the ledger and its lower sign unproved. B08.3.5 retains the cap $[-1/2592,1/2592]$, the nonzero determinant condition and the scaled residual requirement. The manifest does not prove a mass in that cap. Wilson B08 remains open.

## Five replays from the candidate alone

I materialized only the 165 candidate blobs in a fresh temporary directory, then invoked each program with `python3 -I -B` using Python 3.13.2 and SymPy 1.14.0. Paths below are relative to `n1/research/cliff40_20261126/15/`. Each process returned zero, with empty standard error. The complete inventory and every file digest were unchanged after each run.

| Program and arguments | Observed result |
|---|---|
| `b08_bv_current_defect_20261201/mass/verify_explicit_positive_endpoint.py` | 2 primary groups. All 8,025 output bytes matched the receipt. |
| `b08_complete_current_energy_20261128/integrated/verify_complete_current_short_time_bound.py --check` | 5 groups, 389 assertions. Internal comparison with the saved JSON passed. |
| `b08_actual_tuning_20261128/tuning/verify_original_ward_common_zero_geometry.py --check` | 12 groups. Internal comparison passed and all 11,916 output bytes matched the certificate. |
| `b08_physical_conditioning_20261128/shape/verify_strict_physical_wronskian.py --check` | 19 groups. Internal comparison with the saved JSON passed. |
| `b08_numerator_conditioning/mass/verify_full_ward_numerator_calibration.py` | 36 checks. All 3,793 output bytes matched `verification.json`. |

The positive-endpoint receipt has SHA-256 `e85ef9c3408d1004110f17394c07bc1c2ccc294a19162481b2078ae1e7b76c00`. The short-time and Wronskian programs print summaries and compare decoded JSON internally. These finite calculations do not evaluate the interacting Haar integral, independently establish the analytic theorems or repeat the old packet-wide CI gate.

## Link and replay limits

I checked file targets of inline and reference-style relative Markdown links ending in `.md`, `.py` or `.json`, stripping anchors. In the 37 ledger files 34 occurrences resolve. The two exceptions are links from `b08_theta_interface_control/reviews/absolute_anchor_implementation_review.md` to [prepare_pending_refinement.py](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5e00d7b396f2292603f10d290053175e56e2f2a2/n1/research/cliff40_20261126/15/b08_theta_interface_control/scoring/prepare_pending_refinement.py) and [finalize_evidence.py](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5e00d7b396f2292603f10d290053175e56e2f2a2/n1/research/cliff40_20261126/15/b08_theta_interface_control/scoring/finalize_evidence.py). These superseded historical scoring utilities are omitted. I did not run them.

The supporting documents have 31 resolving occurrences and 123 unresolved occurrences across 30 copied files under `sources/` or `inputs/`. The 106 distinct missing targets were absent at the same relative locations in the source revisions. For example, the cached numerator proof in `tuning/sources/` still links to a nested `sources/` directory. Its original in `b08_numerator_conditioning/mass/` retains the intended local inputs. No copied text was rewritten and no artificial aliases were added. The archive therefore has incomplete link navigation. This survey does not validate external URLs, fragments or historical scratch paths.

The old full `verify_packet.py` gate requires a separate inventory, workflow and input roots. Other historical review programs mentioned in prose also lie outside the five replays. Historical scores in receipts are records of prior assessments. The candidate changes no milestone files, awards, acceptance criteria or route statuses.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI provenance and replay reviewer, under Li Botao. 12 December 2026.
