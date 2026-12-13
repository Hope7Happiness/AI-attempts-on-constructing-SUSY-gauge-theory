# Independent implementation review of the main evidence verifier

Human operator Li Botao. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026, America/Los_Angeles.

**Decision.** I accept the byte preservation and historical coverage checks at the reviewed commit. **Zero new mathematical credit.** The criteria, grades, statuses, scoring code, ledger and assessment are unchanged. The lower sign of B08.3.3 remains open.

## Reviewed objects

| Object | Git ID |
|---|---|
| Input main | `f606c803ba774e185320e63950c5b250f40aff44` |
| Parent before the verifier | `b7d65aa0f14f9bbc14835913c64f216a01a81188` |
| Initial verifier | `2a38c8d1321571a29f85c7d7b6bbaa6cd53c0556` |
| Historical link correction | `4356316701e6052201c429c1997a154fe16578ae` |
| [Reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/c417ed9e6c87f1154aff4aa23ccdc8bdf249cc56) | `c417ed9e6c87f1154aff4aa23ccdc8bdf249cc56` |
| Reviewed tree | `24c8878dac1a4a84ac530e7fffbd068549dad109` |
| `ledger.json` | `247ea74b8bf2b5a803ebe017fe132760790d4cd4` |
| `verify_inputs.py` | `46bd1bbe184a315f0f8b5ba7fc915aa8d79a4444` |
| `sources.json` | `322a685bb915ebce431171e2602d4a54ce40dc04` |
| `original_links.md` | `dc8778b3e1842d714616925a4f71edcf38d4b741` |
| `c07_sources.md` | `b89d5a90f84788d01ca5e3f85ae13ac55d4d1e0d` |

## Independent inventory

I compared Git trees directly. The only change to an existing path is `n1/research/INDEX.md`. The 206 additions are the four maintenance files above and these 202 imports.

| PR | Locally pinned head | Closure files | Support |
|---|---|---:|---:|
| 166 | `2ba2f6970e4f4ab87f25911f5f1dcb94287b9151` | 29 | 117 |
| 239 | `ec52621d5f3b68c565bc20562091d8332c18b6bb` | 8 | 11 |
| 268 | `257969de6f6c691dbe721b14bd6e66e50d3bd2d5` | 21 | 16 |

All 202 paths match their source revisions and PR heads, including mode `100644`. I checked ancestry, recomputed Git blob IDs and SHA-256 values, and compared checked-out bytes. The imports span 19 revisions, 156 blobs and 2,777,366 bytes. For paths in lexical order I concatenated each lowercase content SHA-256, two spaces, repository path and line feed. The aggregate SHA-256 is `84e6856eb4f6f0e7470263f0440cb2e769666abd97dcc1a361986e1188f36f9e`.

I resolved all 1,288 ledger records across 100 commits and checked ancestry of all 61 declared main revisions. Traversing only terminal parts of the 75 milestones gave 86 leaves.

| Route | References | Distinct IDs | Assessed | PR already in main history | Unmerged |
|---|---:|---:|---:|---:|---:|
| Wilson–Majorana | 666 | 375 | 204 | 134 | 37 |
| Adjoint overlap | 788 | 254 | 232 | 0 | 22 |
| Union | 1,454 | 609 | 416 | 134 | 59 |

The routes share 20 assessed IDs. All 416 retain exact historical pins across 39 revisions, including five whose same-path bytes have since changed. All 193 PR records match 191 direct paths, 133 already present and 58 imported. Thus 609 source IDs resolve to 607 distinct commit/path pairs.

- From `n1/research/stage25_20261124/`, `source_transfer_theorem.md`, `verify_source_signs.py` and `wilson_source_locality.md` survive unchanged under `archive/dormant_routes/native_25_26/stage25_20261124/`.
- Relative to `n1/research/team_20261124/`, the old `b08/README.md` survives as `c14/canonical_source_metric_20261125/continuation/refining_original_ward/inputs/original_b08.md`, blob `9212e1c3d7c4a84b014ac84a0318f58ddcfa21ba`.
- PRs 6 and 7 share `all_slab_majorana_transfer.md`, blob `e43f6139774cd87ca54f764fa8f9705667c8726c`. Two PR 268 revisions share `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md`, blob `8497573c13a93bec3cfa5aca769949ec03b0c01f`. Both pairs preserve every citation.

## Historical links and regression tests

I independently matched 125 unresolved relative file references in 31 Wilson documents to all 50 distinct referring-blob/path rows. Every row has identical referring bytes and an existing relative target at the indicated revision. The correction changes precisely 13 rows. Four use accepted map 1.2.0 at `7b23fc1aa85a43824f7657e387c07c9944356122`. Nine use the determinant proof’s own directory at `5e00d7b396f2292603f10d290053175e56e2f2a2`. Each preferred referring blob occurs once in its selected tree. All nine registry entries match their original sources by byte count, Git blob and SHA-256. This checks file destinations only. Local inherited links remain unresolved.

I confirmed the four adjoint C07 closure files and the two historical Peierls replay names sharing blob `df3ffdf9cf59abeb4f694df1283820fdabc6a551`. The unavailable session manuscript cannot be compared.

The initial verifier accepted an in-memory manifest omitting `check_overlap_c07_hard_fiber_quartic.cjs`. The final verifier pins the reserialized manifest and checks all 202 Git objects with `--coverage`. It passed at the reviewed commit and rejected that omission, a simulated missing support object, altered SHA-256, blob, mode or commit, an incorrect relocation and the original main tree. It reads the original ledger. Future ledger edits require separate review.

## Conditional main-only arithmetic

I used exact fractions independently of the scoring program. Each eligible leaf contributes its weight times its existing grade when every closure ID qualifies. The headline takes the largest route total. Coverage sums the largest eligible contribution per leaf.

| Main-only measure | Input | If the 193 IDs are repinned | Difference |
|---|---:|---:|---:|
| Wilson–Majorana | 28.6 | 70.1 | +41.5 |
| Adjoint overlap | 53.9 | 70.4 | +16.5 |
| Headline | 53.9 | 70.4 | +16.5 |
| Cross-route coverage | 62.9 | 70.4 | +7.5 |

Wilson gains $10+8.5+16+7=41.5$ across 46 positive leaves. Adjoint overlap gains $13+3.5=16.5$ across 14. Repinning only the 134 already in main history yields Wilson 69.6 and overlap 53.9. The native routes stay at 34.8 and 32.8. Full Wilson and overlap scores remain 70.1 and 70.4. No repinning or scientific reassessment was performed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI implementation reviewer under Li Botao, 12 December 2026.
