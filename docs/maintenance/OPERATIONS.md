# Maintenance operation log / 仓库维护操作日志

Append a timestamped entry for each actual operation; proposals and completed actions are distinct. Use UTC; include parent SHA, scope, result, validation, unresolved authorization and operator. Do not record credentials or local secrets.

## 2026-11-27 — initial independent audit and publication

- Observed at 2026-11-27T14:09:26+00:00; parent main 4bb0851fdd0866460526fb331f37e0a4838b4e5d.
- Human operator: guoshaoyang-pku; actual AI: ChatGPT, independent Chat. User authorized direct-main maintenance documentation. No scientific PR merge, branch deletion, score modification, task reassignment or agent dispatch is authorized by this entry.
- Actual reads: authenticated GitHub API repo/tree/branch inventory, all returned PRs and open issues (limits not hit), #125, main assessment/registry, and fixed consumer contribution files. Downloaded parent tarball to a temporary audit directory and checked five original file Git blob hashes against the pinned main tree.
- Actual results: 86 branches; 58 open PRs; 35 merged, 1 closed-unmerged; 41 open PRs against main; 21 initial cleanup candidates. Scanned main text and open PR/issue bodies for candidate names; this is not a full dependency scan. No destructive approval found in #125. Candidate restore SHAs and scan results are in the [snapshot](snapshots/2026-11-27.json).
- Special preservation: #162 5/5 changed files match current main blobs; #172 9/9 match. Both branches remain HOLD; pinned dependencies and approvals still required.
- Existing task registry: 19 parsed tasks; 1 references not found in the returned open issue set for recognized integer issue fields. This is a diagnostic, not task closure or removal.
- Scientific assessment remains main 1.0.0 Wilson 40. Branch PR166 1.3.0 snapshot 40.32 is separate; no new research credit is awarded by this document.
- Actual validations on the pinned parent (metadata/replay validator tests only, not new mathematical proof):
- python3 -I -B coordination/manage.py check: exit 0; Coordination check passed: 19 tasks, 21 PR snapshots, pinned assessment intact. No scientific proof certification.
- python3 -I -B n1/milestones/manage.py check: exit 0; {"valid": true, "milestones": 75, "total_points": 100, "route_scores": {"native_original": 25, "native_corners": 26, "wilson_majorana": 40}, "main_only_route_scores": {"native_original": 20, "native_corners": 21, "wilson_majorana": 0}, "headline": 40, "cross_route_coverage": 40}
- python3 -I -B -m unittest discover -s coordination -p test_manage.py: exit 0; OK
- python3 -I -B -m unittest discover -s n1/milestones/exploration_rubric -p test_check_receipt.py: exit 0; OK
- Publication scope of this commit: add README.md, OPERATIONS.md and snapshots/2026-11-27.json under docs/maintenance only. No other path is intended to change. Ref update must be non-force from the exact audited parent. The Git commit and the remote main readback constitute the publication receipt; an aborted push must not be reported as published. Existing research/coordination/scoring files are not edited.

### Pending decisions (not executed)

| Action | Required approval or evidence |
|---|---|
| Unify #166/#175 scoring overlay | LBT and independent score review, fixed weight conservation, distinguish accounting changes and new proofs |
| Integrate #160/#163 suppliers | Per-claim independent scope decisions; no wholesale merge based on file/commit count |
| Clean up initial candidate refs | Full dependency and preservation audit and explicit approval for each ref |
| Link maintenance entry from top-level README | Coordinate with active #166 root README edits to avoid concurrent conflict |
| Fix recursive map history growth | Scoring owner approval and evidence-preserving migration |

For reference: #125 remains CLOSED at 2026-11-26T16:13:46Z; no new cleanup authorization observed. Do not infer deletion permission from this log.
