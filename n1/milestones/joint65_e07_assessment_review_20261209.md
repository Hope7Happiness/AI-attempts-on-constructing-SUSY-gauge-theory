# Independent implementation review: Wilson E07 default partial credit

Date: 2026-12-09. Reviewer: `/root/score_audit`, a separately attributed internal AI review agent. Implementer: `/root`. Scientific proof author: `/root/majorana_proof`.

## Decision and exact result

Accept this candidate for the single additional default partial award to Wilson–Majorana E07. The unchanged gate weight is 2 and the unchanged default partial grade is 1/2, so the addition is exactly `2*(1/2)=1`. No explicit grade, subdivision, acceptance change, completion claim, or additional route award is introduced.

| Quantity | Before | Reviewed candidate |
|---|---:|---:|
| Wilson–Majorana reviewed score | 2879/50 = 57.58 | 2929/50 = 58.58 |
| Adjoint overlap reviewed score | 559/10 = 55.90 | 559/10 = 55.90 |
| Wilson–Majorana main-only score | 161/10 = 16.10 | 171/10 = 17.10 |
| Adjoint overlap main-only score | 409/10 = 40.90 | 409/10 = 40.90 |
| Wilson completed-gate weight | 1012/25 = 40.48 | 1012/25 = 40.48 |
| Wilson graded incomplete credit | 171/10 = 17.10 | 181/10 = 18.10 |
| Overlap completed-gate weight | 184/5 = 36.80 | 184/5 = 36.80 |
| Overlap graded incomplete credit | 191/10 = 19.10 | 191/10 = 19.10 |
| Cross-route coverage | 307/5 = 61.40 | 307/5 = 61.40 |
| Main-only cross-route coverage | 519/10 = 51.90 | 519/10 = 51.90 |

The native-route scores and main-only scores remain 39.8, 37.8 and 34.8, 32.8. The inventory remains 75 milestones, 86 atomic gates and total weight 100. Explicit grades remain zero. Separately reviewed incomplete-state reassessments increase from 36 to 37. Evidence records increase from 1061 to 1068.

The remaining gaps to 65 are exactly `65-2929/50=321/50=6.42` and `65-559/10=91/10=9.10`. Neither route has reached the requested target.

## Reviewed immutable inputs and candidate bytes

The preceding canonical assessment is at commit `f9dd141a285a9d86c535784ac2551c72dddfc0cb`, with ledger blob `68351211dc6efc5415eaeb2b82f99e88debcb1ed` and assessment blob `ea9ab4a4b4500e2d29790595fbd2a62a9bc5f1e3`.

The scientific research is merged by pull request #422 at `39ea3ae2f3baa99b82b18808fae847912bd3f8f4`, tree `099ac3b3b4439a1433c2c770d4ed91c06c044fd0`. I independently read the merge commit and verified the parent chain

`39ea3ae2f3baa99b82b18808fae847912bd3f8f4` → `0ed24a39c89419ab3630f67022cb8890ee0f5489` → `b0ae436ae8e1ebddf9cf400416a08c6f0238de0e` → `60d01d709541d23bd791f2e1c1f8776b1f5ba5e6`.

Thus the six proof-packet pins at the original publication commit are actual ancestors of the assessed research merge. Concurrent pull request #423 is preserved as the other merge ancestry; it receives no new score in this candidate.

| Candidate file | Git blob reviewed |
|---|---|
| `n1/milestones/ledger.json` | `600a1b86251043259ba24277b6c1e5d7563aae7c` |
| `n1/milestones/assessment.json` | `5b7d53321170a755c6a45d0e4005b75e8c7e10d5` |
| `n1/milestones/test_graded_scoring.py` | `8cf9d8c208eecaee063758a4cd5a6fa49594e7a0` |
| `n1/milestones/manage.py` | `9cd99acc9c0a1f0ad904a172268fa0b4683fdfb6` |
| Root `README.md` | `6b1f6111805728a88f981da0000d876d10cf81cc` |

This review is scoped to these candidate bytes. It does not invent a future canonical assessment commit or approve a coordination copy that has not yet been refreshed.

## Preservation audit

I compared the complete candidate ledger with the saved immutable preceding ledger. Exactly the following top-level values change: `assessed_main`, `assessed_main_tree`, `main_evidence_commits`, `evidence`, `milestones`, `review_scope`, and `route_assessment_scopes`. There are no new top-level fields.

Within the complete milestone tree, the sole changed route payload is `E07.routes.wilson_majorana`. Restoring that one payload restores equality of the entire milestone tree with the baseline. This verifies preservation of every acceptance clause, weight, dependency, atomic subdivision, other route status and other route payload, rather than merely comparing totals.

Every previous evidence object, in order, remains identical. The old prefix has length 1061. All 36 previously reviewed incomplete-state payloads remain identical. Their canonical JSON Git blob is `5b7186ad86a262b678878c3119026c2fee0e2317`; the corresponding old evidence prefix blob is `8a9249d0f6235d1008f5ae59d1ab416cd0a5141d`. The previously appended joint60 evidence suffix, now explicitly indexed as records `[1047:1061]`, retains blob `1bb0083fb2dd823f84bb00cc29ded637c43f81a4`.

The scoring policy, scoring revision, scoring revision history and `assessment_updates` remain exactly unchanged. The previous main-evidence commit list is an unchanged prefix. The previous review-scope text is an unchanged prefix. The full previous Wilson route assessment scope is preserved under `prior_scope_before_joint65`; other route scopes are unchanged.

I also compared the syntax trees of the preceding and candidate graded-scoring test module. They are identical after removing `test_14_later_default_partial_reassessment_is_limited_to_signed_scope`. Tests 1–13 and all other module definitions remain unchanged. The test14 diff retains old signed reviews, old payload and evidence hashes, old overlap and Wilson E08 checks, and the rejection test for a missing signed review. It adds the E07 review, all 36-state and 1061-evidence preservation checks, nine closure references, current-input blob checks and the exact new score. The historical current record remains open-pull-request evidence, and Wilson E08 remains main-only uncredited.

## Exact evidence and main-only scope

The six new packet records use commit `60d01d709541d23bd791f2e1c1f8776b1f5ba5e6`, pull request #422 and availability `assessed_main`:

| Path under `n1/research/joint65_20261209/` | Kind | Blob |
|---|---|---|
| `wilson/equation_surplus_defect_dec09.md` | `proof_note` | `1562c0e1fdadac919f4fa5e91f5d79759179b694` |
| `wilson/check_equation_surplus_defect_dec09.py` | `finite_certificate` | `dccfb2bc6596e4bdb57fd501543dac5eeab2b485` |
| `wilson/equation_surplus_checks_dec09.json` | `finite_certificate` | `61e2e92b386b567c8c255dcb6b20d0f5d14527fa` |
| `wilson/equation_surplus_sources_dec09.json` | `finite_certificate` | `ef248ee0fa3302a046256374523f0093761b0319` |
| `reviews/wilson_equation_surplus_independent_review.md` | `scope_review` | `2f5bd372004a62bf60125d9d10dbe719f5fe3a6d` |
| `reviews/root_analytic_cross_review.md` | `scope_review` | `743590e7823bcbd5b9ce1d336e5facb56e3b9f0c` |

The seventh record is a fresh, scoped main-input audit of `n1/research/stage30_20261124/wilson/ward/current_and_ward.md` at actual input commit `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`, blob `05529a8a27a14f7d99d927dc5f1daac5a51e85f5`, kind `proof_note`, availability `assessed_main`, pull request null. I independently fetched all seven paths at the final research merge and verified exactly these seven blob values. The proof manifest also pins the actual three analytic inputs at ce301; those three original input blobs were independently verified during the scientific review.

The remaining two direct analytic inputs reuse existing assessed-main records without editing them:

- `0ae1ee7f77a6c5c5fa0fa2c26223755685f58e26:n1/research/november_majorana_transfer_20261201/wilson_equation_distributions_dec07.md`, blob `3e30c28545f76b2563ca8681e35fe39fafca7275`.
- `5b45584dced465f89efc72c79c40ca7d910d86f2:n1/research/joint60_20261209/wilson/full_defect_compact_block.md`, blob `1444825970278d6fcaf873fadd5eec94973cf27c`.

These blobs equal the proof's ce301 input blobs. All nine E07 closure references therefore have assessed-main provenance. The new E07 main-only increment is justified independently of the historical `8dacbdc8b7edef99362347318f66de3fa810fbcd` current-source record. That older record and its open-pull-request availability remain untouched. No general historical provenance reassessment is performed.

The new `partial_status_review` points to the separately attributed scientific scope review above, whose evidence kind is `scope_review`. There is no `grade` override. The established default partial rule applies.

## Scientific scope and retained open conditions

The scientific review accepts the complete original Wilson defect on the fixed equation-contact source family with equation surplus three. It retains all five linear terms, the full differentiated cubic, physical row powers, singular undivided continuation, collisions, growing support sums and gauge-dependent contact variations. The complete integrated bound has the explicit factor `g_N=1/sqrt(log(36*3^(2n)))` tending to zero on the stated nonnegative bare-mass sequence. Greater equation surplus gives exact zero. The existing current itself vanishes on this family.

The ledger preserves that restricted scope. Unrestricted ordinary-gluino and current sources, remaining fermion minors in the one-surplus sector, critical tuning, mixing, the full current hierarchy and nonzero separated current propagation remain open. The auxiliary complete cubic Gram and 784 exact checks earn no separate credit. No field-space restriction is used to replace the original measure.

The overlap logarithmic endpoint strengthens already-partial source control but does not close its normalization or full-source gate. The concurrent signed Wilson pressure result does not establish arbitrary-source absolute control at negative bare mass or close the remaining scalar normalization criterion. The equation-contact charge obstruction supplies no physical supercharge and earns no F01 award. No other route payload changes are justified by this packet.

I previously performed the distinct scientific E07 scope review and assisted with a concrete scoring-update recipe. The present review independently checks the implementer's resulting ledger and test changes. The auxiliary cubic Gram calculation received a separate root analytic review; the principal E07 bound does not depend on that auxiliary calculation. This attribution avoids presenting implementation advice or shared auxiliary work as an independent theorem proof.

## Executed validation and remaining publication step

I independently executed:

```text
python3 -I -B n1/milestones/manage.py check
python3 -I -B n1/milestones/test_graded_scoring.py GradedScoring.test_14_later_default_partial_reassessment_is_limited_to_signed_scope
```

Both completed successfully. The focused test reported one passing test. I independently regenerated all four products in memory with the unchanged manager and compared their complete text with `README.md`, `catalog.md`, `assessment.json` and `obstructions.md` under `n1/milestones`; all matched. The root README displays 58.58 and 55.90, the exact remaining gaps 6.42 and 9.10, unchanged completed weights 40.48 and 36.80, and expressly states that neither route has reached 65.

At this review stage the coordinator snapshot still names the previous canonical assessment. Final approval of its copy and provenance must use the actual published canonical commit and assessment bytes, preserve old snapshots and refresh history, and pass the unchanged coordination-copy test. This review makes no claim that the final coordination refresh or the full CI suite has already passed.

Signed: `/root/score_audit`, 2026-12-09. Accepted for the single default partial E07 implementation described above; final coordination publication remains a separate verifiable step.
