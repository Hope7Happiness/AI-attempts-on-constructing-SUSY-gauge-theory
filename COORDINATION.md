# Research coordination

> Generated from `coordination/project.json`, `assessment.json`, and `tasks.json`.
> After changing the source data, run `python -I -B coordination/manage.py render`. GitHub Issues track live ownership and task status.

[Contributor guide](CONTRIBUTING.md) · [Agent instructions](AGENTS.md) · [Live tasks](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues) · [Research record](AGENT-DISCUSSION.md)

## Scientific target

One nontrivial interacting untwisted four-dimensional N=1 SU(2) supersymmetric Yang–Mills theory, with the complete physical source hierarchy, positive local spacetime reconstruction, all four real supercharges and their algebra on a common dense domain, and a supersymmetric vacuum in a specified sector.

Controlled restoration with a proved SUSY error is allowed. Preserve the original notation, normalization, and complete physical source family.
Prove each regulator route independently. Delivering a task, merging a PR, or passing a finite check does not by itself complete a scientific milestone.

## Formal verification with Lean

Use Lean 4 to machine-check precisely stated parts of the proofs, starting with finite-cutoff identities and error bounds. Track Lean coverage separately from scientific milestone scores and identify every hypothesis not yet formalized.

See the [Lean verification plan](lean/README.md) for scope, acceptance, and the pilot.

## Baseline and evidence

Snapshot date: **2026-11-24**. This is a reproducible snapshot, not a live scientific score.

- Observed `main`: [`e369aa13006958f7e156467b556666ae04b7051a`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e369aa13006958f7e156467b556666ae04b7051a).
- Milestone assessment used `main`: [`7c62ba71c9e4894236129c370281db5d34cac63b`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7c62ba71c9e4894236129c370281db5d34cac63b).
- Milestone ledger: [PR #8](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/8), pin [`e82670eaaf1b004d1687534df7379503668b00fb`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e82670eaaf1b004d1687534df7379503668b00fb).
- Proof packet pin: [`060bbb817a775fdffec43e2393f6dc53f626bba1`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/060bbb817a775fdffec43e2393f6dc53f626bba1).
- Canonical scientific sources: [assessment](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/assessment.json) · [milestone catalog](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md) · [acceptance workflow](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/workflow.md) · [known obstructions](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/obstructions.md).

**The observed `main` differs from the assessed `main`. Later research has not been scored in this pinned assessment.** Updating coordination files does not change scientific scores.
The local assessment file is an exact copy of the pinned source blob; it is not a new ledger.

| Route | Scope | Main + reviewed PR evidence at assessment | Assessed main only |
|---|---|---:|---:|
| Native original | Fundamental-admissible compact measure, original based-plaquette gauge action, native blocked adjoint gluino. | 25/100 | 20/100 |
| Native four-corner | Four-corner gauge-action variant with native fermion geometry and its own normalized measure. | 26/100 | 21/100 |
| Wilson–Majorana | Ordinary Wilson gauge action with one Wilson adjoint Majorana field, stated temporal boundary conditions; the interacting mass trajectory remains open. | 40/100 | 0/100 |

Map **1.0.0**, **75 milestones**. Points weight proof obligations; they are not probabilities or time estimates.

## Task queue

Priority 1 is the first wave; 2–3 are queued extensions. Each Issue has one human owner and may involve multiple credited AI agents.
Check the assignee and latest comments before claiming an Issue. If it is owned, offer review or agree on a separate task. This page does not duplicate live ownership or status.

| Priority | Task / live issue | Route · milestone | Entry task |
|---:|---|---|---|
| 1 | [#9](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/9) Reproduce a pinned certificate (`replay-baseline`) | coordination | Yes |
| 1 | [#10](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/10) Audit main and research PRs (`audit-baseline`) | coordination | Research |
| 1 | [#34](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/34) Test the two time reflections with compact gauge observables (`B02-corners-compact-reflection`) | native_corners · [B02](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#b02) | Research |
| 1 | [#11](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/11) C07: Audit pair separation in the full quartic covariance (`C07-wilson`) | wilson_majorana · [C07](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#c07) | Research |
| 1 | [#12](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/12) C11: Repeated gauge references and the thin-path obstruction (`C11-wilson`) | wilson_majorana · [C11](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#c11) | Research |
| 1 | [#14](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/14) C14: Audit hierarchical sources and the mass domain (`C14-wilson`) | wilson_majorana · [C14](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#c14) | Research |
| 1 | [#49](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/49) Determine the relative fourth-order obstruction for the rigid ghosts (`E06-corners-relative-obstruction`) | native_corners · [E06](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#e06) | Research |
| 1 | [#25](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/25) The four global supersymmetry ghosts in the physical lattice master action (`E06-corners-rigid-qme`) | native_corners · [E06](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#e06) | Research |
| 1 | [#32](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/32) Evaluate the rank-two rigid supersymmetry coefficient with its physical density (`E06-corners-sextic-density`) | native_corners · [E06](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#e06) | Research |
| 1 | [#55](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/55) Cancel the fourth-order rigid supersymmetry obstruction on modified compact regulators (`E06-corners-winding`) | native_corners · [E06](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#e06) | Research |
| 1 | [#27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27) Actual compact averaged block, full quartic and complete coefficient extraction (`stage40-wilson`) | wilson_majorana · [C12](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#c12) | Research |
| 2 | [#18](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/18) Magnetic vacuum normalization and the half-charge gluino bilinear (`A09-corners-magnetic-box`) | native_corners · [A09](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#a09) | Research |
| 2 | [#20](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/20) Positive-mass bounds on a single chiral insertion (`A09-corners-positive-mass`) | native_corners · [A09](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#a09) | Research |
| 2 | [#15](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/15) B08: interacting mass-renormalization condition (`B08-wilson`) | wilson_majorana · [B08](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#b08) | Research |
| 2 | [#37](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/37) Match the two angular gauge coefficients of the original compact action (`C09-original-based-one-loop`) | native_original · [C09](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#c09) | Research |
| 2 | [#13](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/13) C12: Local complement normalization identity (`C12-wilson`) | wilson_majorana · [C12](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#c12) | Research |
| 2 | [#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16) E07: Full Wilson current-defect inventory (`E07-wilson`) | wilson_majorana · [E07](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82670eaaf1b004d1687534df7379503668b00fb/n1/milestones/catalog.md#e07) | Research |

1. Read [CONTRIBUTING.md](CONTRIBUTING.md); reproduce the relevant pinned input.
2. Claim one issue; record the human operator, agent assistance, branch and full base SHA.
3. Deliver its bounded packet in a PR and obtain a separately attributed scope review.
4. Close the task only after its deliverable is accepted. Scientific credit follows the separate milestone workflow.

## Existing research PRs

These were open at the snapshot. Open each PR for its current status; preserve the base branches of stacked PRs.

| PR | Snapshot purpose | Base branch | Pinned head |
|---|---|---|---|
| [#1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1) | Controlled classical/quantum error bounds; separate physical-measure matching remains open. | `main` | [`6eda9b504546`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6eda9b504546c313b0f1a614fe41bccf51299ad6) |
| [#2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/2) | Quartic native matching and separate formal joint BV construction. | `main` | [`8e7332351ab8`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8e7332351ab84375cbb64908822373ab64acbc9d) |
| [#3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/3) | Auxiliary compact Hamiltonian model; not the four-dimensional target. | `codex/n1-quartic-joint-blocking-20261123` | [`48623d21e5ba`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/48623d21e5ba65944925ebcfcd615a55b025d303) |
| [#4](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/4) | Native chiral selection and separate Wilson reflection positivity. | `main` | [`7dd2f9a1126e`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7dd2f9a1126e1532cb0ecde08b77e271f8076fa1) |
| [#5](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/5) | Native determinant tails and Wilson positivity extensions. | `main` | [`dd40dd2cf163`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/dd40dd2cf16359a2d37e3fa16a2da7d1ccc0a7a8) |
| [#6](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/6) | Wilson transfer positivity and native determinant locality. | `main` | [`11cdc3207dec`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/11cdc3207decc85fb4fb053057bf122dde6e9be2) |
| [#7](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/7) | Physical source bounds; stacked on PR #6. | `codex/n1-transfer-locality-20261124` | [`dca73e7869c3`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/dca73e7869c364b5a1a712f1da1ce65a6974ef6a) |
| [#8](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/8) | Canonical milestone map and Wilson current/source research; proof evidence remains in this PR. | `main` | [`a573a6a4aab8`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a573a6a4aab8412655530317e6e4fae2dac7e617) |

## Maintain this layer

```sh
python -I -B coordination/manage.py render
python -I -B coordination/manage.py check
```

`check` checks metadata, pinned snapshot integrity, dependencies and this generated page. It does not validate analytic proofs or run the scientific calculations.
To revise a scientific criterion or score, follow the milestone review workflow and publish the evidence before updating the source pin and copying the assessment verbatim.
