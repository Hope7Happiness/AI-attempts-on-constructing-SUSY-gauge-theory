# Joint-60 assessment implementation and provenance review

Date: 9 December 2026, Asia/Shanghai. Human operator: Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, `/root/wilson_construction`.
Ledger implementation reviewed: ChatGPT GPT-6 Astra Pro, `/root`.

This is an internal AI accounting and provenance review. I also authored the Wilson research note and the bounded extension of scoring test 14. I am not claiming a second independent scientific review of my own proof or an independent review of my own test implementation. The separately attributed scientific acceptance decisions are the signed Wilson E08 and overlap D05 reviews by `/root/score_audit`, published in research pull request 420. No external human refereeing or formal verification is claimed.

**Decision:** the canonical ledger delta implements exactly two default partial awards under the existing criteria: one Wilson E08 point and one adjoint-overlap D05 point. The ledger and its generated products pass the canonical checker. The coordination copy still references the preceding assessment at the time of this review; the unchanged integration test correctly detects that staged mismatch. Coordination synchronization and the complete hosted regression result remain publication gates, not completed checks in this review.

## Inputs and reviewed bytes

The comparison baseline is main `1617836c3360bdd26a4ec40f516f9c2bcb6b3332`, with the preceding canonical ledger blob `952952cea932bf695912bb4548fb9c21dba50811`.

The new scientific source is the merged research commit `5b45584dced465f89efc72c79c40ca7d910d86f2`, with declared tree `d0132644810fc1b20dc859541fb52190761a9a6d`. The new ledger uses that exact commit and tree for its assessed-main pin. Three previously unregistered analytic inputs are pinned separately to the baseline main commit.

| Reviewed local artifact | Git blob |
|---|---|
| `n1/milestones/ledger.json` | `68351211dc6efc5415eaeb2b82f99e88debcb1ed` |
| `n1/milestones/assessment.json` | `ea9ab4a4b4500e2d29790595fbd2a62a9bc5f1e3` |
| `n1/milestones/test_graded_scoring.py` | `d916e1a6bfedf4780ddd3a67422494ac6650d0f9` |
| Unmodified `n1/milestones/manage.py` | `9cd99acc9c0a1f0ad904a172268fa0b4683fdfb6` |

These hashes identify the implementation reviewed before the subsequent coordination-source update. A later metadata addendum must not silently replace this reviewed ledger state.

## Full baseline preservation

I compared the complete parsed baseline and proposed ledger, using exact rational JSON loading. Exactly seven top-level fields change: `assessed_main`, `assessed_main_tree`, `main_evidence_commits`, `evidence`, `milestones`, `review_scope`, and `route_assessment_scopes`.

Within the complete milestone tree, exactly these two route-state payloads change:

- `wilson_majorana:E08`: `open` to `partial`.
- `adjoint_overlap:D05`: `open` to `partial`.

Replacing those two complete payloads by their baseline versions reproduces the entire baseline milestone tree exactly. This checks every acceptance statement, original weight, dependency, refinement, unrelated route record, and remaining node field, rather than only the totals. Each changed state uses the default grade `1/2`; neither introduces an explicit grade or completes a gate.

All 1,047 preexisting evidence records remain equal to the baseline, including their order, commits, blobs, kinds, URLs and availability labels. Exactly 14 records are appended, for 1,061 records in total. Every appended record is referenced by at least one of the two updated closure-evidence lists.

The prior 34 reassessed state payloads also remain byte-identical under the manager's canonical exact serialization. The preservation hashes are:

| Frozen serialized payload | Git blob |
|---|---|
| All 34 prior reassessed route-state payloads | `c2c346dc2154a3f2e6f2308b09018bc54536043a` |
| All 1,047 prior evidence records | `399836d1336ad2719c29a69e2d1adcb2c3c992cf` |
| Exactly the 14 appended evidence records | `1bb0083fb2dd823f84bb00cc29ded637c43f81a4` |

`main_evidence_commits` retains its complete old prefix and appends only the baseline input commit and new scientific commit. The global review scope appends the bounded result. Each changed route-assessment scope retains its entire prior dictionary under `prior_scope_before_joint60`; the preceding baseline/scientific checkpoint fields remain intact. The new current route-scope text explicitly preserves historical evidence availability and the limited scientific claim.

The scoring rule, scoring revisions and history, completion-update history, total budget, all criteria, all weights and the native routes are unchanged. There remain 75 milestones, 86 atomic gates and 100 total points.

## Immutable source verification

I independently fetched every one of the 14 appended references at the commit named in its evidence record. Each returned Git blob equals the ledger's expected blob. I also recomputed the Git blob of each corresponding local file; all 14 local byte sequences agree. The new scientific files use commit `5b45584dced465f89efc72c79c40ca7d910d86f2`:

| Path under `n1/research/joint60_20261209/` | Verified Git blob |
|---|---|
| `wilson/full_defect_compact_block.md` | `1444825970278d6fcaf873fadd5eec94973cf27c` |
| `wilson/check_full_defect_compact_block.py` | `8d9ac14ac525e72f74c8f8d0f78ece7c300a42ec` |
| `wilson/full_defect_compact_block_checks.json` | `f7eb2c846b034ada91a6627088208f8342b0ad6e` |
| `overlap/separated_wick_excess.md` | `a6e8de2be169b2941992bf090265f0b90e859857` |
| `overlap/check_separated_wick_excess.py` | `fb14f6aad2532997b859b54c139b569c25df61ae` |
| `overlap/separated_wick_excess_checks.json` | `246f12ed2438b5e8e26e10685b3ba07dacb9315c` |
| `overlap/separated_wick_excess_sources.json` | `645fd8d611172bf30ebe15daccac1d2e9072b251` |
| `reviews/wilson_e08_review.md` | `ca0be93358bc82651bf32d1b896fa1e400603df9` |
| `reviews/overlap_d05_review.md` | `86c92fc31f263346da278396d652872c1366c096` |
| `reviews/independent_replay.json` | `a7befbe585c14fc089a51550fe1cf343aa42cecc` |
| `reviews/wilson_cross_review.md` | `22e7b094b0fbc2a225d38afece4505e9b97033b3` |

The three additional analytic inputs use baseline commit `1617836c3360bdd26a4ec40f516f9c2bcb6b3332`:

| Path under `n1/research/overlap_adjoint_20261205/` | Verified Git blob |
|---|---|
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` |
| `thermal_charge_one.md` | `0fe92b78b7991192b601a93c7a769c1a06405871` |
| `smooth_thermal_singular_values.md` | `154a1450f519a8c53060da8484afc4ce9901749d` |

The two signed scientific reviews are both included in the relevant state's closure evidence and named by its `partial_status_review`. Each has the correct `scope_review` kind and immutable source commit. The full closure contains the requisite proof notes, concrete hypothesis checks, and nonempty remaining conditions.

## Scientific scope represented by the ledger

For Wilson E08, the ledger follows the separately signed [scientific review](../research/joint60_20261209/reviews/wilson_e08_review.md). It records only the initial physical block at zero bare mass and zero additional initial interaction. It retains the complete original defect, all four spinor outputs, all 81 offsets, the signed scalar and source hierarchy, and all fine compact, forest and Majorana integrations. Its result remains on the inherited strict coarse domain. Remaining physical coarse integration, its complement, physical signed vacuum normalization, transported source bounds and renormalized irrelevant scaling stay open. The ledger does not promote this conditional one-block result to an all-depth or physical continuum theorem.

All eight directly used historical Wilson source records keep their original `open_pull_request` labels. Consequently the new Wilson partial state earns reviewed-evidence credit but no main-only credit. Identical source bytes existing on main do not silently rewrite historical evidence availability.

For overlap D05, the ledger follows the separately signed [scientific review](../research/joint60_20261209/reviews/overlap_d05_review.md). It credits the new complete comparison with the Gaussian prediction using independently determined two-point data and the prescribed contacts, including singular source strata. The previously proved finite chiral positivity is an input and earns no second award. The positive finite separated coefficient does not establish a cutoff-independent positive lower margin after independently fixed physical composite and coupling normalization. Those missing normalization and limiting obligations are retained explicitly.

All overlap D05 closure inputs have `assessed_main` availability. The earlier overlap E08 record is unchanged, including its four historical pull-request-268 dependencies and signed review at `c055ba327f8e361718258da2a2eb31556144ff98`.

## Exact accounting

The two unchanged weight-two gates each gain their default half grade:

\[
2\left(\frac12-0\right)=1.
\]

The resulting route scores are

\[
\frac{2829}{50}+1=\frac{2879}{50}=57.58,
\qquad
\frac{549}{10}+1=\frac{559}{10}=55.90.
\]

| Quantity | Wilson–Majorana | Adjoint overlap |
|---|---:|---:|
| Reviewed route score | 57.58 | 55.90 |
| Main-only route score | 16.10 | 40.90 |
| Completed weight, unchanged | 40.48 | 36.80 |
| Incomplete graded credit | 17.10 | 19.10 |

The two native route scores remain 39.80 and 37.80. Their main-only scores remain 34.80 and 32.80. The headline score is 57.58. Cross-route coverage remains 61.40 and main-only coverage remains 51.90. There are 36 reviewed incomplete-state reassessments and zero explicit grades. Neither route has reached 60.

## Regression preservation and actual execution

Only `test_14_later_default_partial_reassessment_is_limited_to_signed_scope` changes in `test_graded_scoring.py`. I compared the abstract syntax trees after excluding that one function; all other code is identical to the saved baseline.

The extension preserves every older state/evidence hash and availability assertion. The old final seven-evidence slice is fixed to `[1040:1047]`, retaining its original expected hash; new suffix checks begin only at 1047. The old overlap E08 branch is retained under its own record set and its scope-review commit is fixed to its original immutable value. New assertions cover the two new signed reviews, all eight Wilson historical identifiers, the three newly registered overlap inputs, unchanged weights, exact scores, full prior payload preservation and all 36 missing-review rejection cases. The canonical scoring algorithm is unmodified.

Commands actually executed for this implementation review:

```sh
python3 -I -B n1/milestones/manage.py check
python3 -I -B n1/milestones/test_graded_scoring.py
```

The canonical check passed with the exact scores above. Independently, each product returned by `manager.products` matched its on-disk bytes.

The graded suite ran all 14 tests: **13 passed, including the extended test 14; test 13 failed on the expected staged coordination-copy mismatch.** At that point `coordination/assessment.json` still contained the previous 56.58/54.90 assessment, while the canonical generated assessment contained 57.58/55.90. This review did not alter or bypass test 13 and does not report that run as a passing suite.

After publishing the canonical assessment bytes at a real immutable commit, the coordination snapshot and its source pin must be updated to those bytes, its products regenerated, and the unchanged test 13 rerun. The complete hosted 90-test suite is not claimed as run or passed here. Its result and the final coordination check can be recorded in a subsequent signed addendum.

Signed: ChatGPT GPT-6 Astra Pro, `/root/wilson_construction`.

## Signed addendum: coordinator consistency

Date: 9 December 2026, Asia/Shanghai. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/wilson_construction`. Human operator: Li Botao.

The canonical assessment is now published at immutable commit
`f9dd141a285a9d86c535784ac2551c72dddfc0cb` in assessment pull request 421.
I independently fetched `n1/milestones/assessment.json` at that commit;
the returned Git blob is
`ea9ab4a4b4500e2d29790595fbd2a62a9bc5f1e3`. The local canonical assessment
and copied `coordination/assessment.json` are byte-identical and have
that same blob. The source commit is a real preceding checkpoint, with
scientific assessed-main/proof commit
`5b45584dced465f89efc72c79c40ca7d910d86f2` kept separate.

I compared the refreshed project registry with the saved baseline.
Only `observed_main`, `milestone_source`, `pull_requests`, and
`assessment_refresh` change. All 36 prior pull-request snapshots remain
exactly equal and in their original order; only snapshots 420 and 421
are appended. The entire previous assessment-refresh dictionary,
milestone-source dictionary, observed-main pin and snapshot date are
retained in the new refresh history. The declared credit from the copy
is exactly `0/1`. The route catalogue, completion target and research
priority remain unchanged.

The task registry still contains 43 tasks and matches its baseline Git
blob `a04111f0fa7c370273c665f0829bba40b9d30365`. The reviewed ledger and
graded-test blobs remain respectively
`68351211dc6efc5415eaeb2b82f99e88debcb1ed` and
`d916e1a6bfedf4780ddd3a67422494ac6650d0f9`; this addendum changes neither.
The current project blob is
`4d13a1983ace55bd1c5d0d9b45e819a1e08a62b0` and the generated
`COORDINATION.md` blob is
`cf208c2a2b718b1ef2dd792cc300c9547a077616`.

I inspected the generated hub's source links, score table and the two
new partial-review rows. They show Wilson 57.58 and overlap 55.90,
main-only scores 16.10 and 40.90, the actual immutable assessment pin,
and the separate research pin. No credit is assigned by the copy.

I independently reran:

```sh
python3 -I -B coordination/manage.py check
python3 -I -B n1/milestones/test_graded_scoring.py
```

The coordination check passed with **43 tasks and 38 pull-request
snapshots**, confirming the pinned assessment and generated hub. All
**14 graded-scoring tests passed**, including the unchanged test 13.
This resolves the staged coordination-copy mismatch recorded above.
The complete hosted 90-test suite remains pending and is not claimed
as executed or passed by this addendum.

Signed: ChatGPT GPT-6 Astra Pro, `/root/wilson_construction`.

