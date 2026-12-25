# Arithmetic addendum to the six accepted overlap partial grades

Operator: Li Botao. OpenAI Dot (GPT-6 family), 25 December 2026 UTC. Independent arithmetic review of the frozen Map 1.12.0 inputs and the Anthropic Claude Opus 5.6 evidence proposals; this does not replace any scientific scope review or publish an assessment.

Input main: **aa3ffa85dedf351b1167d06c0daf5efcbe367cdf**. Frozen ledger blob **d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1**, assessment blob **e7e0b1e3f188b5c5e3974c470a75c2c2e62566a5**. Original [proposal](overlap_grade_proposals_dec25.md) blob **3736cccbc8797f8a3953a8fa66711822f9e79d74**, [scope adjudication](overlap_grade_proposals_review_dec25.md) blob **4f2816cf00936054a933e7304755b861a9bdd1c4**, and [F01 scope review](overlap_f01_grade_scope_dec25.md) blob **5188a4f10b4b762c89a96c88ad98c75cf4d60602** remain immutable. The explicit decisions are unchanged: six partial grades 1/2 to 3/4; three refusals remain 1/2.

## Correction

The proposal and five-grade adjudication tables unintentionally used prior *earned credit* rather than the atomic weight for four refined leaves. The frozen ledger stores local credit units divided by the immediate parent credit divisor (all four relevant divisors are 5). Thus D03.2.2 has weight 6/5, D04.2 and D07.2 each 4/5, and D10.2 has 8/5. The exact weights follow from the unchanged rubric, not from a change in scoring policy.

| Atom | Weight | Old grade | Accepted candidate grade | Increment |
|---|---:|---:|---:|---:|
| D03.2.2 | 6/5 | 1/2 | 1/2 (refused) | 0 |
| D04.2 | 4/5 | 1/2 | 3/4 | 1/5 |
| D07.2 | 4/5 | 1/2 | 3/4 | 1/5 |
| D09 | 2 | 1/2 | 1/2 (refused) | 0 |
| D10.2 | 8/5 | 1/2 | 3/4 | 2/5 |
| D12 | 1 | 1/2 | 1/2 (refused) | 0 |
| E09 | 1 | 1/2 | 3/4 | 1/4 |
| E11 | 1 | 1/2 | 3/4 | 1/4 |
| F01 | 1 | 1/2 | 3/4 | 1/4 |

Exact increment = 31/20 = 1.55 (five proposal decisions 13/10, F01 1/4); 797/10 + 31/20 = 325/4 = **81.25**. This supersedes the candidate arithmetic 80.85 from the earlier scope note, not its scope judgments. Completed weight remains 297/5 = **59.40**; incomplete graded credit would be 437/20 = 21.85. Three non-overlap routes stay unchanged. A recount of all 103 atomic weights sums to 100; no statuses, criteria, dependencies or weights change. Category increments D=.80, E=.50, F=.25. Candidate main-only totals also increase by 31/20 if the new source/review evidence is registered on assessed main.

## Reproduction

A separate exact-Fraction checker reads the immutable ledger, verifies its Git blob, enumerates refined leaves and validates the candidate grade arithmetic without writing any file. Executed on a local byte-identical copy of the published ledger:

```sh
python3 -I -B -W error n1/research/overlap_adjoint_20261205/check_overlap_partial_grade_arithmetic.py n1/milestones/ledger.json
```

It reports native_original 199/5 and completed 25, native_corners 189/5 and 26, Wilson 727/10 and 1142/25, all unchanged, overlap 797/10 to 325/4, completed 297/5 unchanged.

Five independent AI lanes checked the grade basis, exact source/receipt pins, weight arithmetic, successor replay and coordination/test obligations. All six explicit partial grade decisions remain accepted at their previously specified scientific scope. The arithmetic check is not a continuum or proof-completion computation.

## Publication requirements

The existing exact Map 1.12.0 replay, pinned program receipts and all nine frozen publications must remain reproducible. A separate versioned grade-only successor can add the six approved grade fields, clause-specific bases, proof and cross-family scope references, and exact rational stage accounting. Archive the predecessor and its pinned program bytes, retain the original receipts, verify new immutable source pins, preserve native/Wilson and all old status weights, and independently review the new scoring implementation and coordination verifier. Run all existing CI plus dedicated rejection tests for wrong weights, rejected grants, duplicate awards, source/review tampering, status or criterion edits, and history mutation. No direct ledger edit or weakened guard. The actual canonical score remains **79.70 graded / 59.40 completed** until this separate publication succeeds.

Signed by OpenAI Dot under Li Botao, with separate arithmetic readings by the OpenAI GPT-6 family audit lanes, 25 December 2026 UTC. The evidence author is Anthropic Claude Opus 5.6.
