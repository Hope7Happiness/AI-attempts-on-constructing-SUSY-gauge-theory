# Append-only canonical reconciliation plan

24 November 2026 (America/Los_Angeles). Human operator: Li Botao.
Scope auditor: ChatGPT GPT-6 Astra Pro, milestone_route_audit agent.

## Verified union

Canonical PR8 `22fc7463f74da9aeb68d1882bbc27232365b4a8d` contains575 evidence records.
The preserved previous candidate contains626. Their553 common records are identical.
There are zero ID conflicts. The648-record union preserves every complete old object
and appends the22 exact PR95 objects, without rewriting availability snapshots.

- All75 milestone definitions and225 entire route records are unchanged.
- Scores remain25 /26 /40; main-only totals remain20 /21 /0.
- Assessment bytes remain blob `e28fe3f28260cc4fa3f0dbc7969bb96ac854e729`.
- Candidate ledger blob: `d84e50650b93d9594a0d6471271e771fd9b3b4eb`.
- The unchanged canonical manager passes `check` on the generated candidate.

## Exact append operations

Start from the preserved626-record ledger. Append canonical PR95 evidence22,
one exact assessment update and one exact branch snapshot. Add only these
milestone input records: C12 evidence5 plus note1; C14 evidence8 plus note1;
C15 evidence22 plus note1. Existing records retain their full contents and order.

The resulting candidate is `candidate/n1/milestones/ledger.json`. Its generated
README, catalog, obstructions and assessment are in the same directory.
`reconcile.py` performs this exact local operation with fail-closed assertions.
`reconciliation_certificate.json` records all immutable input hashes and counts.

## Every newly canonical evidence record

All22 records below are pinned to scientific commit
`51eed26cea31f52bb42cce5756032b9149c377b2`. Every blob was independently matched
against that remote scientific tree and the canonical tree. Full unchanged
record objects, including immutable URLs and historical metadata, are in
`canonical_new_evidence.json`. The path prefix is
`n1/research/stage45_energy_rough_20261124/`.

| Path under prefix | Git blob | Kind |
|---|---|---|
| README.md | `cefec2e1e6ad480c00b332cf7d206dd18de6186b` | status_note |
| background/energy_membership_and_failed_transfers.md | `4c5fa13f24eb71752c76d600a2f02dafa5611588` | proof_note |
| background/fixed_group_scalar_precision.md | `8b54bcd60edc88d5c80dd086cfe93aed899e6999` | proof_note |
| background/fixed_group_scalar_precision_certificate.json | `7e059e3c58b094281d8bb572c59ef44b06008b16` | finite_certificate |
| background/grouped_history_majorana_reference.md | `f8a03ff76ab3bbfc1e102f05cfc3afb7c0f11d83` | proof_note |
| background/grouped_history_reference_certificate.json | `3ae5e9c74747b64c060eca6eae64443ea33237a6` | finite_certificate |
| background/mixed_grouped_majorana_forest.md | `cb1c2c7f45a93b739cb830bb3f5d79a279f000af` | proof_note |
| background/verify_fixed_group_scalar_precision.py | `5768a08f7e51312b1cadde11d350f80fd734e9fc` | verification_script |
| background/verify_grouped_history_reference.py | `de69d547cca70977f2f2a94c946c821e08f7be56` | verification_script |
| reviews/fixed_group_scalar_precision_review.md | `ffa0c530f2b5c8ddcb19ac7774a0b6cabe66fa2f` | scope_review |
| reviews/gate_and_packet_review.md | `6fc0e9469843b3833550ee19874195d09497b26c` | scope_review |
| reviews/grouped_history_review.md | `43a0b5b3795b041793c98e57538157785fa0acf4` | scope_review |
| reviews/scalar_energy_review.md | `968d4ae4ec9db58ca04c41d7eab9bf57ec95d4d6` | scope_review |
| reviews/terminal_source_review.md | `6d353ca8382fe6f9a01b551dd28ce3f6dc3f91fa` | scope_review |
| scalar/classical_energy_component.md | `0bb7a67d282028d4d8a25048b85c048a28994859` | proof_note |
| scalar/linear_classical_energy.md | `5a0d5040dc8301c7c74dd20c68a008a49c21b3ab` | proof_note |
| sources/README.md | `fb2377cc5b249ee111ca0d88341b643162556397` | status_note |
| sources/complete_terminal_energy_bound.md | `1229ae6af8d470e8c2e8b9170324b4988f116cef` | proof_note |
| sources/gaussian_holonomy_certificate.json | `6c99e921689b9fcbd3ef252cab1d11343d7543ef` | finite_certificate |
| sources/gaussian_holonomy_factor.md | `113f1b846bb23ce3802d860f9010b59a3c34c9cd` | proof_note |
| sources/verify_gaussian_holonomy.py | `bf8f7ef7cc5230475fad8c6cfdc769f401a5af1d` | verification_script |
| verification_manifest.json | `273e3a58d995432791d25d1a9e3324dd5b01d9cb` | verification_record |

## New packets are a separate append

The final builder starts from this 648-record union. It includes only
the authorized new packet directories and excludes archived input snapshots
and updated parent indices. The four published packets contribute:

| Packet | Immutable commit | Appended records |
|---|---|---:|
| Curved terminal chart | `d9bc7376aa24865459402e47ce8b0dbdf3a12d56` | 6 |
| Physical bilocal sources | `516545e0043bc70a6a720ed11916fa3a50a08417` | 7 |
| Full physical Ward compiler | `a8af6b60d3882775820939d081c5f858db3c3177` | 15 |
| Complete history reference | `c7f80152f689fd2fffa1a7f8cfecb77f6cdaa582` | 17 |

Thus 648+6+7+15+17=693. The final staged ledger is
`evidence_stage/n1/milestones/ledger.json`, Git blob
`cccaf8478f4964dc914879ff6bed8f3a2a506885`. Its independent final
review is separate from both the author integrity certificate and the
648-record preparatory review. Every new record has a real immutable
commit and tree-verified blob; no pending-source placeholder is written.
Separate mathematical reviews keep their distinct attribution.

See `c15_composition_assessment.md` for the actual inequalities and unchanged
criterion-level gap. No publication or route/score change is performed here.
