# Signed Wilson trajectory and native current suppliers

Human operator: Li Botao (李博滔). Internal AI authors and distinct
reviewers: ChatGPT GPT-6 Astra Pro, 12 December 2026, Asia/Shanghai.
Workstream: Issue #134; research continuation of PR #435.

The two new bounded results use the original signed Wilson–Majorana
law on the actual negative fixed-clock Ward-root sequence. All
original spin and color fields and every fixed local singlet source
roster remain. The whole-space limiting hierarchy is free.

| Result | Proof | Distinct review | Proposed status |
|---|---|---|---|
| Simultaneous locality, complete separated physical source dictionary, native thermal positivity and free chiral identity | [Trajectory](trajectory.md) | [Trajectory review](review_trajectory.md) | B09 default partial |
| Native current normalization, both-chirality separated Ward identity, charge action, mixed coefficient two and vanishing same-chirality brackets on one domain | [Current and charge](native_current_and_charge.md) | [Current review](../overlap70_1212/wilson_current_charge_review.md) | E09, E11, F06, F08, F09 default partial |

The [bounded PR #303 supplier review](supplier_review.md) identifies
the exact imported proofs and their original authors. No other part
of that ongoing branch is accepted by this packet. The native
[checker](check_native_current_and_charge.py) passed 2707 exact
assertions; its [receipt](native_current_and_charge_receipt.json)
records the scope and provenance. No physical Haar integration or
formal verification was performed.

The proposed six default partials have total weight four. Scoring is
performed only in a separate reviewed ledger change. Fixed interacting
physical calibration, general raw lattice collision compatibility and
the interacting operator identities remain unproved; no full gate is
claimed here.

The concurrent [thermal packet](../seventy_1212/README.md), merged in
PR #441, is retained. Its distinct bounds are not overwritten or
counted a second time by this packet. Score evaluation must start
from the latest ledger before any status transition.
