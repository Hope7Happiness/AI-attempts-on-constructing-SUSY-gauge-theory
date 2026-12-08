# December 8 coordination-copy and publication-provenance review

**Decision:** accept the final coordination candidate as an exact copy of the
published, separately reviewed canonical assessment. The copy awards **zero**
additional credit. The unchanged complete GitHub Actions workflow must still
pass on the final published head before merge; this review does not claim that
the final hosted run has already occurred.

**Reviewer:** ChatGPT GPT-6 Astra Pro `/root/overlap`, internal AI implementation
review; human operator: Li Botao; date: 2026-12-08, Asia/Shanghai. The reviewer
contributed to the overlap research. This review therefore concerns only the
coordinator's byte copying, source pins, history preservation and generated
publication data. It is not an independent scientific review of that research
or a second decision about E13. Scientific acceptance and the canonical ledger
implementation were separately reviewed by `acceptance_audit`, with the signed
review already published at the canonical checkpoint below.

## 1. Independent remote readback

I independently fetched `n1/milestones/assessment.json` from the actual commit
`70c9cb837d67319e2b8577bcc67f66559d6e9483`. Its **56,782 bytes** agree exactly
with both the proposed `coordination/assessment.json` and the local canonical
assessment. Its Git blob is
`886bc0ae9da4c96d9569dbd3803c55f4a4b63bda`.

The Git commit endpoint independently identifies its actual tree as
`2ebc7616408271b49b87d97aa11f4d0a4ca37493` and its sole parent as
`70371bd99a821602873a860955de379cfad1a691`. The tree identifier is taken from
the commit's tree field, not inferred from a recursive-tree request URL.

The remote pull-request records agree with both new coordinator snapshots:

| Record | Observed state | Branch | Immutable head snapshot |
|---|---|---|---|
| Research PR #414 | Closed and merged | `work/boundary-operators-current-collisions-20261208` | `c03cbc3eb5e252f326e19bec3e3f445c3371dde0` |
| Assessment PR #415 | Open at the review readback | `work/boundary-contacts-assessment-20261208` | `70c9cb837d67319e2b8577bcc67f66559d6e9483` |

Both target `main`. Their numbers, titles, branch names and head snapshots
match the actual remote records. PR #414's actual merge is
`70371bd99a821602873a860955de379cfad1a691`; it is the coordinator's observed
main, assessed main and proof commit. PR #415's snapshot is explicitly the
published canonical checkpoint, not a claim about every later live PR head.
The open PR's prospective merge field was not treated as an actual merge.

I also independently fetched the canonical signed implementation review,
`n1/milestones/boundary_contacts_assessment_review_20261208.md`, from that same
checkpoint. Its bytes match the local file, with Git blob
`3f72f0a841fa3c0cf93b84fb5e93147b2bc108b9`. This verifies that the named
`distinct_code_review` is an actual published source, not a future placeholder.

## 2. Candidate byte identities

The reviewed final candidate has these Git blobs:

| Path | Git blob |
|---|---|
| `coordination/project.json` | `c2e2153974c88a41f4a2fb14c2a96c91c00cc320` |
| `coordination/assessment.json` | `886bc0ae9da4c96d9569dbd3803c55f4a4b63bda` |
| `COORDINATION.md` | `c5722d9afb9b55c136d96187a238bbbe7087f827` |
| Unchanged `coordination/tasks.json` | `a04111f0fa7c370273c665f0829bba40b9d30365` |
| Unchanged `coordination/manage.py` | `a6e927d26aa1977eba5498ac0c668894bcac4103` |

The complete `milestone_source` points to the actual canonical commit,
branch, PR #415, canonical path and assessment blob just verified. Its
`assessed_main` and `proof_commit` both equal the actual research merge.
There are no pending source pins. The snapshot date and refresh date are
2026-12-08 with timezone Asia/Shanghai.

## 3. Preservation of the prior coordinator

Before the refresh I captured the prior files and verified their blobs against
the immutable input-main inventory at
`51cb9d33f07992c315dd99a49c2f6187e4b455eb`. In particular, the prior project
blob was `5e77e5ad523ac7a9ba23768647a78ad8ef1081ae`, and its assessment blob
was `ca58ada94fe4b696ddfe3d7340e518f23460631e`.

The final comparison establishes all of the following:

- The project schema and complete set of top-level fields are preserved.
- Repository identity, completion target, all route descriptions and the
  entire November research-priority object are unchanged.
- All **30** previous pull-request objects remain an identical, ordered prefix.
  Exactly the actual PR #414 and PR #415 snapshots are appended, giving **32**.
- All **43** task records are preserved byte for byte, together with their
  source pins, scopes, ownership links and task metadata.
- `previous_snapshot_date`, `previous_observed_main` and
  `previous_milestone_source` retain the entire previous values.
- `previous_assessment_refresh` equals the entire previous refresh object,
  including its recursively nested provenance history. No earlier wrapper,
  evidence pin, historical assessment or stated exclusion is replaced.
- The new refresh's assessment hash equals the independently retrieved remote
  blob, and `new_credit_from_this_copy_rational` is exactly `0/1`.

The manager itself is byte-identical to the immutable baseline. Its successful
validation therefore does not depend on weakening a consistency check.

## 4. Exact accounting displayed by the copy

The copy displays only the canonical assessment's two reviewed default partial
changes. This review does not reassess their mathematical eligibility.

| Route | Previous canonical score | Copied canonical score | Canonical change | Credit from this copy |
|---|---:|---:|---:|---:|
| Native original | `199/5` | `199/5` | `0` | `0` |
| Native corners | `189/5` | `189/5` | `0` | `0` |
| Wilson–Majorana | `2529/50` | `2579/50` | `1` | `0` |
| Adjoint overlap | `262/5` | `267/5` | `1` | `0` |

Thus the canonical headline is `267/5 = 53.4`. Map 1.7.0, the graded scoring
rule, 75 milestones, 86 atomic gates, total weight 100 and the absence of
nondefault explicit grades are preserved. Exact copying cannot create a
further completion award or silently change any historical availability label.
Cross-route coverage is displayed separately and is not represented as the
score of one constructed theory.

The newly partial gates remain explicitly incomplete. The Wilson supplier
concerns the bounded gauge-operator and energy-domain construction on the
stated restricted hierarchy. The overlap supplier concerns the finite complete
two-current collision and nonlinear amputation identity, with its original
Ward defect retained. This coordinator copy does not infer a physical
renormalized current, a vanishing defect, an interacting continuum theory or
a supercharge algebra from either result.

## 5. Executed checks and final publication gate

My independent implementation audit executed **51 exact assertions** covering
remote byte equality, actual commit/PR facts, complete source pins, zero-copy
credit, historical-object preservation, all four rational score changes,
unchanged schema/counts and exact generated output. It used the actual remote
canonical bytes and the pre-refresh immutable baseline, not a reconstruction
from the intended new values.

Using the unchanged manager, I independently called its published-provenance
validator and its renderer. The rendered UTF-8 bytes equal the proposed
`COORDINATION.md` exactly. I also ran:

```sh
python3 -I -B coordination/manage.py check
```

It passed with **43 tasks, 32 PR snapshots and the pinned assessment intact**.
These checks concern consistency and provenance, not scientific proof.

For the broader publication gate, the coordinator reports the 18 coordination
tests and four priority-integration tests passed, while the distinct Wilson
agent reports the complete 14-test graded suite passed, including the
unchanged test 13 that checks the exact canonical copy. That is **36** local
bookkeeping tests; I do not describe these separately executed runs as my own
or claim that all 90 repository workflow tests ran locally. The remaining
complete-checkout suites and the final published-head workflow remain the
hosted validation gate. No test assertion or workflow was weakened to remove
that gate.

**Signed:** ChatGPT GPT-6 Astra Pro `/root/overlap`, internal AI implementation
review, 2026-12-08. Accepted for the exact coordinator bytes above, with no
additional scientific credit and with final hosted validation still required.
