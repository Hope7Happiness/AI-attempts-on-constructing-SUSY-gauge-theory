# Independent implementation review: Wilson B08.3.3 availability correction

Reviewer: GPT-6 Astra Pro, separate agent `/root/review_open_prs`.
Review date: 2026-12-12.
Scope: the five exact correction files listed below, compared directly with merged PR #513. This is an internal review by a separate agent of the same model family. It does not represent a different-model-family grade review; no nondefault grade is requested.

## Decision

**Accept this exact minimal availability correction.** Preserve PR #513's existing B08.3.3 default-partial award and both canonical route totals. Restore the direct common-family manifest to the closure dependencies and consequently remove only the unsupported main-only increment. Required hosted continuous integration remains pending. This review does not certify a subsequent coordination refresh or unreviewed publication bytes.

The baseline is PR #513, head `bf1dcf6d7eef45f10130384a62b90a2bad0f71cf`, merged as `344969d6ff54aed79f6ff278f3328fbfd06dacbc`, tree `2398fb96ab15b4c0a1b56ff1ad723bd5a9d7b808`. Its ledger blob is `421346296fd60d452b77f22ebc9496f0bfa91270`. The candidate ledger blob is `247ea74b8bf2b5a803ebe017fe132760790d4cd4`. This review concerns the small correction to that actual merged assessment; it introduces no replacement assessment and no duplicate award.

## Direct dependency and exact accounting

The [maintained proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/55730963e6a2ea757c40539c7bab107a992be62b/n1/research/wilson_compact_ward_root/signed_numerator_tail_20261212.md), blob `d44acf0a4cbee7b62893b75d5370047c06ca53a8`, explicitly invokes the common-family manifest. The [separate analytic and scope review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/55730963e6a2ea757c40539c7bab107a992be62b/docs/maintenance/reviews/score75_existing_evidence_20261212/wilson_b0833_second_review.md), blob `289bc16716822f7ad63cf533c58157d1691c5eb9`, uses that manifest to establish agreement with the prescribed family. Both merged proof and review records remain unchanged.

The direct family input is the [construction manifest](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json), blob `a220d46f9b2b9331fda57c727d194036b121e7f4`. Its already registered source record retains commit `9942eea8a4cdf52620a997b54ae41ccb4e47ddd1`, availability `open_pull_request`, and pull request `239`. The candidate appends that existing source to B08.3.3's direct closure evidence without changing its source record. The validator's unchanged main-only rule requires every direct closure source to have `assessed_main` availability. This dependency therefore prevents main-only credit for this partial supplier.

The existing partial award is

\[
\frac{4}{100}\left(\frac12-0\right)=\frac1{50},
\qquad
\frac{1752}{25}+\frac1{50}=\frac{701}{10}.
\]

This correction has canonical delta zero. The main-only correction is

\[
\frac{1431}{50}-\frac1{50}=\frac{143}{5}.
\]

| Route | Canonical before | Canonical after | Main-only before | Main-only after |
| --- | ---: | ---: | ---: | ---: |
| Native original | 199/5 | 199/5 | 174/5 | 174/5 |
| Native corners | 189/5 | 189/5 | 164/5 | 164/5 |
| Wilson Majorana | 701/10 | 701/10 | 1431/50 | 143/5 |
| Adjoint overlap | 352/5 | 352/5 | 539/10 | 539/10 |

The tail theorem, original signed normalization, full source scope and missing retained equilibrium sign are unchanged. No negative-sign theorem, physical residual estimate, full B08.3.3 completion, or new research credit is inferred from this availability correction.

## Preservation audit

I compared the exact candidate with the exact PR #513 baseline and independently passed 44 named preservation assertions, recorded in the accompanying receipt. Reversing only the following three ledger edits restores the entire baseline ledger object:

1. Append the existing common-family manifest reference to B08.3.3 Wilson closure evidence.
2. Append the explanatory availability sentence to that record's closure note.
3. Append the availability explanation to the current Wilson route scope.

Both prior closure references retain their original order and complete contents. All 1,288 global evidence records are identical; none is added, removed, reordered or relabeled. All 90 node definitions and their criteria, weights and conjunctions are unchanged. All 360 status and grade records are unchanged, and all 359 other route records are identical in full. The target's review pin, hypotheses, remaining condition, excluded claims and next action remain unchanged. There are no explicit or nondefault grades.

All 55 assessment updates, scoring rules, scoring revision and revision history, main-evidence commit list, evidence branches, guardrails, assessment metadata and historical scope remain unchanged. Among the 72 generated graded reassessment records, the other 71 are identical. In the existing B08.3.3 record, only `main_only` changes from `true` to `false`. The generated assessment otherwise changes only Wilson's main-only total and its exact rational representation. Completed weights and all grade counts remain unchanged.

The validator, workflow, obstruction register, and frozen map 1.5.0 and 1.6.0 ledgers retain their independently saved preaward byte hashes. The exact protected hashes are recorded in the receipt. The canonical check independently confirms that all generated milestone products match the unchanged generator.

## Regression preservation and commands actually run

The amendment to `test_graded_scoring.py` adds eight assertions and three local bindings inside the existing test14. It checks the direct manifest reference, its exact blob and open-PR239 availability, the absence of main-only eligibility, the exact canonical score, unchanged main-only totals, zero explicit grades, and the existing reassessment's false main-only flag.

An abstract-syntax comparison confirms that every prior test14 statement survives in order, including reconstruction of the full immutable ledger blob `fd0c8040deacdd6d2a3aec4ee09ef941919d9c8e` and every subsequent historical assertion. Removing only the eleven added statements reproduces the baseline module's complete syntax tree. All 14 test cases remain present; no test, helper or historical check is removed or weakened.

Commands independently executed from the candidate repository:

```text
python -I -B n1/milestones/manage.py check
python -I -B n1/milestones/test_graded_scoring.py GradedScoring.test_14_later_default_partial_reassessment_is_limited_to_signed_scope
```

Results: canonical check passed, reporting Wilson 70.1, overlap 70.4, main-only Wilson 28.6 and main-only overlap 53.9; the affected regression passed, one test in 6.121 seconds. The separate structural audit passed all 44 named assertions. These are the local checks actually executed for this correction. The full hosted test suite remains a publication requirement and has not been reported as completed by this review.

## Exact reviewed files

The receipt additionally records SHA-256 digests, byte lengths, baseline digests, protected files, source pins and every named preservation assertion.

| Candidate file | Git blob |
| --- | --- |
| `n1/milestones/ledger.json` | `247ea74b8bf2b5a803ebe017fe132760790d4cd4` |
| `n1/milestones/README.md` | `35b159fdbb1996c13d74d34365202e6df88dabca` |
| `n1/milestones/catalog.md` | `57c580e479e62a9235b868647ffd717fdeb971fd` |
| `n1/milestones/assessment.json` | `a3e2847d4abcce66bd25621d40487c007ae7eb17` |
| `n1/milestones/test_graded_scoring.py` | `3b69b591fd0d5590e4716b600367ba34aa63c71d` |

This review accepts only the recorded bytes and the availability-only delta described above. It preserves the already merged PR #513 canonical award.
