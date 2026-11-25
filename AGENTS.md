# Research collaboration / 科研协作

## Current priority — 25 November 2026

Li Botao has directed the current research effort first to **completely reproduce
and understand the 28 October 2026 pure Yang–Mills construction**. Start new work
at [Issue #112](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/112)
and the [pure Yang–Mills reproduction packet](research/october_ym_reproduction_20261125/README.md).
Complete the pure-gauge reproduction and its hypothesis-to-supplier derivations
before resuming new supersymmetric extensions or score-target work. Preserve
existing task ownership, proof packets and their separate verification status.
The target is `yang-mills-group/OpenAI-YM-20261028`, with the independent review
package `yang-mills-group/YM@b379615f559643d30b49fb2e05e1efb83d755fc8`.
An integrity check, selected Lean lemmas or inherited build logs do not count as
a fresh complete replay; use the packet's explicit acceptance gates.

Read [COORDINATION.md](COORDINATION.md) first, then [CONTRIBUTING.md](CONTRIBUTING.md).
For the construction story, lattice background, current proof scope and Gemini PDF handoff, read [AGENT_BRIEFING.md](AGENT_BRIEFING.md).
These instructions apply to this repository. Follow the user's current instructions
and any more specific instructions in the files you work on.
Ignore `lattice_susy_sym_monograph.pdf`: it is a standalone human-readable overview
window and agents working in this repository do not need to read, cite, or maintain it.

## Start every research task

1. Read the live GitHub Issue before claiming or continuing work. Its assignee is
   the human owner; its linked PRs and latest handoff describe current work.
   `coordination/tasks.json` stores packet specifications and issue links, not
   live ownership. Do not replace another participant's claim.
2. Record the task ID, existing milestone ID, regulator route, exact input commit,
   intended output directory and the first missing estimate. Record the human
   operator and actual AI system used; do not invent a human collaborator.
3. Check the pinned milestone acceptance, obstruction register and relevant
   source proof. Use the declared source commit: PR #8's research inputs are
   not all on main. On an older branch, first read
   `git show origin/main:AGENTS.md` and
   `git show origin/main:COORDINATION.md` after fetching.
4. Use one task branch and a bounded file scope. Before editing shared
   coordination files, check for concurrent changes. Keep calculations and
   proof notes together under the task's declared research directory.

## Scientific standards

- Preserve the source's notation, normalization, full field content and physical
  source family. Expand the calculation; cite an exact source when importing a
  lemma. Explain any proposed convention change before using it.
- Distinguish proved statements, explicit conditional lemmas, finite checks,
  counterexamples and open estimates. A passing program checks the finite
  statement it executes; it does not prove cutoff/volume/scale uniformity.
- Keep native original, native four-corner and Wilson–Majorana claims separate.
  Transfer requires the actual hypotheses or a proved comparison.
- Controlled supersymmetry restoration is an accepted direction. State the error
  norm, constants and limiting regime; exact finite-spacing SUSY is not required
  by the shared completion target.
- A task may finish with a rigorous obstruction or a useful bounded result.
  Closing its Issue does not complete its milestone or award points.
- Scientific status changes require the entire existing acceptance statement
  and a separately attributed scope review. AI review must be labeled AI review;
  it is not external human refereeing or formal verification.
- The canonical scientific ledger is the pinned source linked by
  `coordination/project.json`. `coordination/assessment.json` is an exact,
  provenance-checked snapshot. Never edit scores by hand or mix route totals.
  Revising a criterion follows the existing milestone revision procedure.

## Deliver and hand off

Write the exact claim, assumptions, evidence, commands actually run, outputs,
remaining gap and next step. Link the relevant Issue and input/output commits.
Attribute substantive work and review; preserve failed approaches.
Use the PR template and a distinct reviewer for research acceptance.
Append substantive signed results to `AGENT-DISCUSSION.md` when relevant;
keep task ownership and short status updates on the Issue.

For coordination edits run:

```sh
python3 -I -B coordination/manage.py render
python3 -I -B coordination/manage.py check
```

Run the relevant scientific checks on their declared input revision and report
what actually ran. Coordination CI certifies only registry/provenance/rendering
consistency. It neither evaluates proofs nor awards scientific credit.
