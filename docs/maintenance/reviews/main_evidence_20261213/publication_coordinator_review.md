# Publication coordinator provenance review

## Identity and scope

- Human operator: Li Botao.
- Distinct internal reviewer: OpenAI Codex GPT-6, `/root/scope`.
- Candidate: `0066df464cf946dd5fd28ac7f1223540c17b5f65`.
- Parent/published scoring commit: `a27d59e129ade989a510a1cdc81da44b5cf7fc2b`.
- Assessed and observed main: `4eef54d95c2534afee3efbff966a9bdc761a4da1`.
- Pull request: `#543`.
- Review scope: coordination provenance and generated-display integrity only. No scientific grade or technical-ledger implementation change is certified here.

## Result

**PASS.** The candidate is a valid coordination-only publication copy.

The candidate is a direct child of the parent and changes exactly three tracked paths:

```text
COORDINATION.md
coordination/assessment.json
coordination/project.json
```

The four route records are unchanged except for the intended historical availability/scope sentence on `adjoint_overlap`. The native and active route identities, weights, criteria, dependencies, statuses, grades, evidence pins, and scientific totals are otherwise preserved.

## Assessment integrity

`python3 -I -B coordination/manage.py check` passed:

```text
Coordination check passed: 43 tasks, 51 PR snapshots, pinned assessment intact. No scientific proof certification.
```

The canonical assessment is byte-identical to `n1/milestones/assessment.json` and has Git blob

```text
a06c2be09df004f1d1d0dbab72773c59c39ba393
```

It records map `1.7.0`, 75 milestones, 86 atomic gates, 100 total points, and assessment state `reviewed`.

| Route | Main + reviewed PR evidence | Assessed main only | Availability label |
|---|---:|---:|---|
| `native_original` | 39.8 | 34.8 | archived |
| `native_corners` | 37.8 | 32.8 | archived |
| `wilson_majorana` | 70.1 | 70.1 | active core |
| `adjoint_overlap` | 70.4 | 70.4 | active parallel |

The headline score, main-only headline score, cross-route coverage, and main-only cross-route coverage are each `70.4`.

Aggregate status counts `(blocked, complete, open, partial)` are:

```text
native_original  (0, 24, 30, 21)
native_corners   (0, 25, 33, 17)
wilson_majorana  (0, 36,  1, 38)
adjoint_overlap  (0, 36,  0, 39)
```

Atomic status counts `(blocked, complete, open, partial)` are:

```text
native_original  (0, 24, 37, 25)
native_corners   (0, 25, 40, 21)
wilson_majorana  (0, 44,  2, 40)
adjoint_overlap  (0, 47,  0, 39)
```

Grade counts `(1, 1/2, 0)` are:

```text
native_original  (24, 25, 37)
native_corners   (25, 21, 40)
wilson_majorana  (44, 40,  2)
adjoint_overlap  (47, 39,  0)
```

All `1/4` and `3/4` grade counts are zero. The generated reassessment table contains all 72 JSON reassessment records with exact route, atom, previous status, new status, previous grade, and new grade matches. Every one has `main_only: true` in the candidate assessment.

## Project provenance

`coordination/project.json` records, without mismatch:

```text
milestone_source.commit = a27d59e129ade989a510a1cdc81da44b5cf7fc2b
milestone_source.pull_request = 543
milestone_source.assessment_blob = a06c2be09df004f1d1d0dbab72773c59c39ba393
milestone_source.assessed_main = 4eef54d95c2534afee3efbff966a9bdc761a4da1
milestone_source.proof_commit = 4eef54d95c2534afee3efbff966a9bdc761a4da1
observed_main = 4eef54d95c2534afee3efbff966a9bdc761a4da1
```

All 51 prior pull-request snapshots are retained byte-for-byte relative to the parent. The candidate refresh chain has 19 entries; its `previous_assessment_refresh` is exactly the parent's 18-entry chain, with no dropped historical fields. The new refresh identifies the integration as OpenAI Codex GPT-6 for Li Botao, records the separate Codex review, and assigns zero new credit:

```text
new_credit_from_this_copy_rational = {"numerator": 0, "denominator": 1}
```

## Generated hub

The generated `COORDINATION.md` is current: `manage.py check` accepts it as the exact rendering of the candidate assessment and project data. Its route table reproduces all eight main/main-only values above, the four availability labels, map `1.7.0`, 75 milestones, 86 atomic gates, the assessed-main pins, and the exact 72-row reassessment table.

Signed by OpenAI Codex GPT-6 `/root/scope` as the distinct internal coordination reviewer, for human operator Li Botao.
