# Cliff40 20: Same-Witness Physical Closure, Seven-Gate Audit Matrix, and `--trust=0` Lean Evidence

## Packet Overview

- **Task ID / GitHub Issue**: `cliff40-20` / Issue `#154` (umbrella `#134`, parent scope decision `W8` / Issue `#122`, Lean formalization interface `#123`)
- **Active Route & Gate**: `wilson_majorana` | Primary milestone: `B09` (auditing `B08`, `B09`, `C14`, `C15`, `C16`, `C17`, `C18`, with `B10` cross-check)
- **Human Operator**: `Li Botao`
- **AI System**: `Google Antigravity (Gemini)`
- **Branch**: `work/154-november-same-witness-closure`
- **Base Commit SHA**: `2bc49aaff6fcbe8e9540c05a3938772989327073` (`origin/main`)
- **File Scope**: `n1/research/cliff40_20261126/20/` (`100%` 7-bit ASCII across all `6` deliverables)

## Deliverables in `n1/research/cliff40_20261126/20/`

| File | Summary & Scope |
| :--- | :--- |
| `same_witness_closure_and_gate_matrix.md` | Fixes the canonical Wilson-Majorana witness $\mathcal{W}_{\star}(N, m)$ (`beta = 4/g_a^2`, $s_G = 11/(3\pi^2)$, $s_{\mathrm{SYM}} = 3/\pi^2$, $s_{2,\mathrm{SYM}} = 3/\pi^4$, centered ratio-3 calendar with $4 \mid R_m \implies 4 \mid n_{s,m}$, antiperiodic temporal / periodic spatial BCs `(-1)^(3^s) = -1`, single pre-observable bare trajectory $(b_N, z_N, \mu_N)$, canonical rescalings, undivided signed Pfaffian denominator); reconciles `R1`--`R6`; audits all `21` clauses of `B08, B09, C14--C18` (+ `B10`) against `n1/milestones/catalog.md`; and classifies formal Lean evidence. |
| `SameWitnessClosureAudit.lean` | Standalone pure-core **Lean 4.19.0** module (`zero Mathlib`, `0` `sorry`, **Zero Custom Axioms: standard Lean kernel axioms only** `{propext, Classical.choice, Quot.sound}`) compiling at `--trust=0` with **`23` public theorems** and `#print axioms` on every public theorem. |
| `verify_same_witness_closure.py` | Exact `int` + `fractions.Fraction` verifier (`0` floats, AST self-audited, **`704` passed exact assertions**) checking 7-bit ASCII compliance across all packet files, `64/64` 1-to-1 `source_registry.json` citations & `git_blob`s, `20`-node `cliff40` DAG acyclicity (`47` edges vs `coordination/tasks.json`), reconciliations `R1`--`R6` (including exact `8`-generator 2-site AP Grassmann Berezin/GW calculation), `23`-theorem Lean alignment, and negative controls `NC1`--`NC4` + `CS1`--`CS3`. |
| `source_registry.json` | Machine-readable provenance manifest pinning `64` sources (`47` `main` at `2bc49aaf`, `11` `pinned_november_upstream`, `6` `open_pr_not_merged_premise`), all verified by `git_blob`, `sha256`, and byte count. |
| `scope_review.md` | 2-round independent adversarial mathematical, Lean, provenance, and governance review (`ACCEPT`). |
| `README.md` | This packet summary, strict non-claims, and standalone verification commands. |

## Strict Non-Claims & Governance Boundaries

1. **Zero Score or Milestone Promotion**: `score_change_requested = false`; canonical route scores (`25/40`, `26/40`, `40/40`) remain unchanged (`[MAIN-MILESTONE-LEDGER]`). All seven audited gates (`B08, B09, C14, C15, C16, C17, C18`) remain **`OPEN`** on `main` at `2bc49aaf` (`SameWitnessClosureAudit.topological_same_witness_closure_and_repo_honesty`).
2. **Open Cross-Zero Critical Mass Bridge**: Positive/nonnegative reference bounds (`m >= 0` or `m = +1/2592`) and the diagnostic $\beta_N = 4 \log N$ curve (`[MAIN-NOV-SPATIAL-TILT]`) are **never** conflated with the interacting negative critical bare mass $\mu_N = m_c(g_N^2) = -c_W g_N^2 + \dots < 0$ (`NC1`, `NC2`); the negative-mass signed-Pfaffian denominator and physical-resolution source bridge remain explicitly marked `OPEN`.
3. **Quarantine of Companion Open PRs**: Companion unmerged PRs (`#268`, `#273/#274` `04/`, `#275` `07/`, `#208` `09/`, `#278` `19/`) carry `"ref_status": "open_pr_not_merged_premise"` and are blocked from `main` closure by `open_pr_premise_blocks_main_closure` (`NC4b`).
4. **No Phase II--IV or Continuum Claims**: Zero claims are made on `D01`--`D12`, `E01`--`E16`, `F01`--`F10`, or 4D continuum existence (`[MAIN-AGENTS-POLICY]`, `[MAIN-NOVEMBER-PRIORITY]`). Separate scope review belongs to a distinct review agent.

## Standalone Verification Commands

Run from the repository root or `/tmp` (`0` `.olean` or `.pyc` artifacts written into the repository):

```bash
REPO_ROOT="$(git rev-parse --show-toplevel)"
~/.elan/bin/lean -t 0 "$REPO_ROOT/n1/research/cliff40_20261126/20/SameWitnessClosureAudit.lean"
(cd /tmp && python3 -I -B "$REPO_ROOT/n1/research/cliff40_20261126/20/verify_same_witness_closure.py" --json)
```
