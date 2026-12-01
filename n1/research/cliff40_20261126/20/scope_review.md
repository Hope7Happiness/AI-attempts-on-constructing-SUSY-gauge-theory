# Independent Adversarial Scope & Mathematical Review: `cliff40-20` (`Issue #154`)

- **Packet**: `n1/research/cliff40_20261126/20/`
- **Branch**: `work/154-november-same-witness-closure`
- **Base Commit**: `2bc49aaff6fcbe8e9540c05a3938772989327073` (`origin/main`)
- **Author**: `Google Antigravity (Gemini)` (Human Operator: `Li Botao`)
- **Reviewer**: Separate read-only `research` subagent (`f2f29b54`)
- **Final Verdict**: **`ACCEPT`** (2-round adversarial review)

---

## 1. Round-1 Adversarial Review Findings (`REJECT` -> All 3 Resolved)

1. **`B1` (`verify_same_witness_closure.py` Directory Hygiene Check vs `scope_review.md`)**:
   - *Finding*: Suite 1 asserted `present_names == sorted(EXPECTED_PACKET_FILES)` with only the 5 author files, which would fail once `scope_review.md` was added.
   - *Resolution*: Added `OPTIONAL_REVIEW_FILES = ("scope_review.md",)`, enforcing all 5 required deliverables, blocking `.olean` / `.pyc` / stray files, enforcing 7-bit ASCII on `scope_review.md`, and validating any bracketed source tags in `scope_review.md` against `source_registry.json`.
2. **`B2` (Two-Channel Cross-Channel Soft-Mass Elimination in `SameWitnessClosureAudit.lean` Theorem 11)**:
   - *Finding*: `single_trajectory_ward_linear` formalized only one channel `(s1, b1, c1, tau1)`, whereas the prose and Table 5.2 described a two-channel cross-channel soft-mass theorem.
   - *Resolution*: Upgraded `single_trajectory_ward_linear` (`Theorem 11`) to take two channels `(s1, b1, c1, tau1)` and `(s2, b2, c2, tau2)` with `c1 != 0`, proving expectation linearity, both cleared-denominator SUSY Ward equations `Z * (s_i + A * tau_i + (mBare + muHat) * c_i) = 0`, and cross-channel soft-mass elimination `s1 + A * tau1 = 0 -> mBare + muHat = 0 /\ s2 + A * tau2 = 0` (`[propext, Quot.sound]`).
3. **`B3` & `S1` (Self-Contained `/tmp` Replay Command & Exact Theorem Count for `lean/PfaffianBlocking.lean`, Plus Companion PR Precision)**:
   - *Resolution*: Updated Table 5.1 (`same_witness_closure_and_gate_matrix.md`) to state `9 theorems (6 #print axioms-queried declarations)` and recorded the complete standalone 4-command `/tmp` `.olean` build chain (`WardPfaffianContact.olean` -> `PfaffianAlternation.olean` -> `PfaffianBlocking.lean` -> `rm -rf /tmp/lean_audit_154`), added the precision note on `cliff40-17` (`#151`), and replaced hardcoded local worktree paths with `REPO_ROOT="$(git rev-parse --show-toplevel)"`.

---

## 2. Round-2 Final Verification Summary (`ACCEPT`)

- **Lean 4.19.0 (`--trust=0`)**: `~/.elan/bin/lean -t 0 .../SameWitnessClosureAudit.lean` exits `0` across all `23` public theorems (`0` `sorry`, `0` warnings, `0` custom axioms).
- **Zero-Float Rational Verifier**: `cd /tmp && python3 -I -B .../verify_same_witness_closure.py --json` exits `0` (`704` exact assertions passed, `0` floats, 100% 7-bit ASCII across all files, `64/64` `source_registry.json` entries verified 1-to-1, `20`-node / `47`-edge `cliff40` DAG acyclicity verified).
- **Governance & Scope**: All `21` clauses of `B08, B09, C14--C18` (+ `B10` cross-check) remain honestly `OPEN` on `main` at `2bc49aaf`; `score_change_requested = false` (`25 / 26 / 40`); companion open PRs are quarantined as `open_pr_not_merged_premise`; zero `D/E/F` or continuum claims are made.
