# Independent technical review of the main-only score update

Human operator Li Botao. Distinct internal AI implementation reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026, America/Los_Angeles.

**Decision.** I accept the exact score calculation and preservation of the existing scientific assessment at [the reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a27d59e129ade989a510a1cdc81da44b5cf7fc2b). **Zero new mathematical credit.** Two limits on interpreting the catalog and standalone validation appear below.

## Immutable input and output

| Revision | Commit | Tree |
|---|---|---|
| Main after PR 542, sole parent | `4eef54d95c2534afee3efbff966a9bdc761a4da1` | `817ab933fac776821d7f65e815fa65b7a9cfe828` |
| Reviewed | `a27d59e129ade989a510a1cdc81da44b5cf7fc2b` | `c7325f60def402ac4a301ed7e1943bba5fdea496` |

All seven differences are modifications of regular `100644` files. The last six paths are relative to `n1/milestones/`.

| File | Parent blob | Reviewed blob |
|---|---|---|
| `coordination/manage.py` | `7d225a6ef7f98cc0af72296bbf0bdb3064f4621d` | `4f59f2cb75d25bd35b98b81b720dd29258f713e8` |
| `README.md` | `35b159fdbb1996c13d74d34365202e6df88dabca` | `ce2f5c180213a5a978a6461fbb4e51e0a70abcfb` |
| `assessment.json` | `a3e2847d4abcce66bd25621d40487c007ae7eb17` | `a06c2be09df004f1d1d0dbab72773c59c39ba393` |
| `catalog.md` | `57c580e479e62a9235b868647ffd717fdeb971fd` | `d8e10cf1b442eee5293e93f24d61ee58b935d173` |
| `ledger.json` | `247ea74b8bf2b5a803ebe017fe132760790d4cd4` | `f0cdf8ab520c34c9612c20eecc07db6262ac2d47` |
| `manage.py` | `6a712c7f9fff93ef92ff57ec758faed7e97716ec` | `b3d6b4fdeb8fc5cfa2e854c88f97c7fb4b124b95` |
| `test_graded_scoring.py` | `3b69b591fd0d5590e4716b600367ba34aa63c71d` | `b9f362f90873d976bf762d28d2c3dc51e0364448` |

## Evidence and approvals

I read the two trees directly and resolved all 1,482 evidence IDs at their recorded paths across 101 commits. All 62 declared main revisions belong to the parent history. The original 1,288 evidence objects remain in order. The 194 additions are 191 direct main references and three signed provenance reviews.

| Report in `docs/maintenance/reviews/main_evidence_20261213/` | Verified Git blob | Internal reviewer |
|---|---|---|
| `wdep_review.md` | `4d93641a192af3e1d5aa3d53feb4c290d56dee18` | `/root/overlap_review` |
| `ovdep_review.md` | `c69561770da0832c4bdb8acb1bc146d04603caf8` | `/root/scope` |
| `bytes_review.md` | `1a4f3a8d63bec7fa0d27e9da11efb418664ce690` | `/root/overlap_review` |

I authored the first and third earlier reports. The three review pins carry no additional score.

Each changed reference preserves position, sections, scope and original ID in `previous_source`. Wilson contributes 231 leaf occurrences and 23 retained parent occurrences in B08.2 and B08.2.2. Adjoint overlap contributes 40 leaf occurrences. Thus $231+23+40=294$. The 1,454 active leaf occurrences previously addressed 609 IDs. Of these, 416 remain historical main pins. For the other 193 I compared old and new raw bytes, Git blobs and evidence kinds directly. The three stage-25 relocations and original B08 copy preserve their bytes. Equal copies of `all_slab_majorana_transfer.md` and `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md` account for the two duplicate pairs. This leaves $193-2=191$ distinct direct references, 133 existing paths and 58 from PR 542. The new union is $416+191=607$ IDs.

Independently of either manager I reversed only the publication metadata, added records, availability references, two route scopes and three text changes in Wilson B08.3.3 and both E08 records. Serialization reproduced all 3,160,476 parent ledger bytes, SHA-256 `b7080be49d92ac57e4dc6b635e40771390a0d62955a06ef73897b277237b371b`. Weights, acceptance, dependencies, statuses, grades, prior review pins and all 55 historical updates are preserved. Owner-directive acceptance and the historical `distinct_code_review` value `pending` remain intact. Wilson B08.3.3 still lacks the lower sign.

## Independent exact calculation

I verified all child budgets and summed 86 leaf weights to 100 across 75 milestones. Each route earns the leaf weight times its grade. The default grades are 1 for complete, 1/2 for partial and 0 for open or blocked. There are no explicit grades. Main-only includes the contribution when every closure ID is assessed on main. The headline maximizes route totals. Coverage sums the largest eligible contribution at each leaf.

| Route | Complete | Incomplete credit | Reviewed total before and after | Prior main-only | New main-only |
|---|---:|---:|---:|---:|---:|
| Native original | 25 | 14.8 | 39.8 | 34.8 | 34.8 |
| Native four-corner | 26 | 11.8 | 37.8 | 32.8 | 32.8 |
| Wilson–Majorana | 40.48 | 29.62 | 70.1 | 28.6 | 70.1 |
| Adjoint overlap | 40.8 | 29.6 | 70.4 | 53.9 | 70.4 |

The milestone manager restores earlier closure evidence for 44 Wilson and 11 overlap completions. The coordination manager independently derives those sets and weights from frozen map 1.6.0, blob `218e7780453dd525c106a1fb6db2398674290517`. I obtained the same ordered sets. They are disjoint from all 72 graded status reassessments. Only five reassessment rows change their current main-only flags, with every review ID preserved.

- Wilson B08.3.3 and E08 give $28.6+40.48+(0.04+2)/2=70.1$.
- Adjoint C16, E08 and E16 give $53.9+14+(2+2+1)/2=70.4$.
- From the graded migration baseline the same totals are $6.6+23.02+40.48=70.1$ and $24.8+31.6+14=70.4$.
- Main-only headline rises from 53.9 to 70.4. Main-only coverage rises from 62.9 to 70.4. Both unrestricted measures stay at 70.4.

## Tests and limits

I ran tests 01–12 and 14–16 against immutable Git contents in memory. All 15 passed, including generated-product comparison. I separately checked all 360 catalog score rows, 294 updated links, the README totals and 25 historical PR pins. Test 13 needs the subsequent coordination copy. This commit still contains the parent assessment in `coordination/assessment.json`. Later project and coordination files are outside this review.

Nine partial Wilson leaves already earned 6.6 under the empty closure-list rule. They are B08.5, C14, D01, D02, D06, D07, D10, E10 and E12. The eight unrefined rows display “Assessed main” despite empty closure lists. That label reports eligibility only. Separate supporting references need their own verification.

In memory, standalone milestone validation accepted edited partial and parent scopes. The byte reconstruction test rejected both. Changing the new `wdep_review.md` record’s blob to forty zeroes passed both checks because reconstruction removes the new records. I verified the actual three hashes against the immutable main tree independently. This review covers the pinned inputs and arithmetic. It confers no scientific approval on later edits.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI implementation reviewer under Li Botao, 12 December 2026.
