# October pure Yang–Mills: reproduction and understanding first

**Current objective:** completely reproduce and understand the 28 October 2026
pure Yang–Mills construction before starting new supersymmetric extensions or
score-target work. This is Li Botao's direction of 25 November 2026.

Task: [#112, `october-pure-reproduction`][task]. Branch:
`work/october-pure-reproduction-20261125`. Project input:
`682f6360f0271a86f725d44f710d76970e974520` on `main`.
Human operator: Li Botao. AI system: ChatGPT, GPT-6 Astra Pro, with separately
attributed source, mathematical-reading, replay and review roles.

## Reproduction status

**Complete independent reproduction has not yet been established.**
The official source-integrity stage has passed on a separate local copy.
The pinned Lean 4.32.0 toolchain and dependencies have been installed, the
dependency cache has completed, and the official full source build has begun.
Live and final compiler evidence is retained under [replay/](replay/).
The official runner's `result.json` is authoritative for its own run;
`running`, `failed`, and interrupted runs are not successful verification.

| Acceptance gate | This run's status at the initial checkpoint |
|---|---|
| Original submitted bytes | Passed: 9,508 files |
| Review source and OS correspondence | Passed: 43 review files; four exact correspondence declarations |
| Pinned toolchain and dependency installation | Lean 4.32.0 and nine dependency revisions checked |
| Complete original submission build | Started; not yet passed |
| Fresh 43-module review and 13 required axiom reports | Pending the original build |
| Pinned Comparator/exporter and all four controls | Pending |
| Original, combined-acceptance and OPE Comparator endpoints | Pending |
| Closing integrity check and official `all` success | Pending |

Historical source receipts and PR #53/#111's bounded checks are useful inputs.
They are not added to this run's completed-gate count. The original 17-headline
audits and seven explanatory examples also have separate status from the
current official `all` runner; see the [acceptance audit](source_identity_and_acceptance.md).

## What has been reconstructed mathematically

1. [Finite law, coupling conventions and the exact limiting statement](foundational_derivations.md):
   the compact Wilson integral and its denominator; all factors in the action;
   the actual uniform running statement; renormalized local insertions;
   full ultraviolet convergence followed by infrared subsequence extraction;
   the selected centered stress-trace coefficient.
2. [Exact blocking derivation](exact_blocking_derivation.md): all site and bond
   tag sums, Haar-noise normalization, the complete positive kernel, the
   justified interchange of integrals and preservation of the original
   vacuum denominator at every depth.
3. [Actual pure-gauge supplier chain](understanding/pure_supplier_chain.md):
   the full activity class; `Intake` and `Stamp`; actual physical `Income`
   and `Remainder`; same-history shooting; the Cauchy argument; the mixed
   hierarchy, phase construction and reconstruction. The outstanding deep
   proof-reading obligations are listed explicitly.
4. [Source identity, public meaning and acceptance gates](source_identity_and_acceptance.md):
   exact revisions, the same-witness requirements, scalar OS scope, separate
   OPE witness, all official pass conditions and historical evidence.

The source-level point recovered beyond the prior conditional-reset audit is
`VerifiedReset.Use.Machine.packet`: it supplies both `Income` and `Remainder`
from the same actual output construction. `Return.physical_shape` supplies
the full evaluator identity, and `Return.remainders` retains its recipe
witness. `Factor.worksNow`, the exact moves, and history selection then
retain these properties. This is a traced proof interface; the deep analytic
providers still require their detailed reading and the recorded full replay.

## Exact source pins

| Material | Revision |
|---|---|
| Review package | `yang-mills-group/YM@b379615f559643d30b49fb2e05e1efb83d755fc8` |
| Original October source | `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464` |
| Existing broad reproduction, PR #53 | `0cc8a040cff477151e94472f83aa8835f324fcc0` |
| Existing Claude recovery, Issue #85 | `20c520299e98e1c669942e54bbc4b8cd8f663b15` |
| Existing independent inheritance audit, PR #111 | `0d6283ea26755b4393ee75194c68b03fc33a6427` |

The target is OpenAI's **28 October** submission. Craig's chiral-fermion
measure paper and the earlier Alpöge–Sussman–Claude draft are different
sources. The original source is preserved unmodified in the review package.

## How to replay the official construction

From `submissions/openai-20261028/` of the pinned committee repository:

```sh
python3 scripts/verify.py integrity
python3 scripts/verify.py all
```

Use the pinned Lean, Mathlib, Comparator and exporter versions. Do not upgrade
dependencies. The full run must pass its own build, fresh review, axiom audit,
control, endpoint and closing-integrity requirements. The source's documented
development Comparator launcher does not provide Linux/Landrun isolation.
Our replay record lists local setup, resource adjustments and actual failures.

## Completion and next work

The first prerequisite is the **complete unchanged-source replay**, including
all three substantive Comparator endpoints. In parallel, continue from the
reading frontier in the supplier note: stationary/fluctuation estimates,
complete local activity construction and large-field sums, resource-order
assembly, renormalized-source comparison and Cauchy estimates, infrared
compactness and phase/reconstruction internals. Each completed reading unit
must give its exact hypotheses, formula, estimate, supplier and source.

Source pointers and successful compiler checks do not by themselves constitute
an independent human-readable derivation of every analytic estimate. These
two parts of the task have separate acceptance records. Existing supersymmetric
milestones and scores are unchanged. No new mass-gap or uniqueness claim is made.

## Attribution and review

| Contribution | Author/executor | Separate internal AI review |
|---|---|---|
| Source and acceptance audit | `identify_october_source` | Root source/integration review |
| Pure supplier chain and source registry | `ym_proof_understanding` | `identify_october_source` |
| Foundational and exact-blocking derivations | Root | `identify_october_source` |
| Actual compiler replay and receipts | `pure_ym_replay` | Root receipt/source audit |
| Current priority and repository integration | Root | Separate packet review |

Review files are in [review/](review/). These are distinct internal AI reviews,
not external human refereeing. Only the specifically recorded compiler
executions are formal checks. All earlier work retains its authorship and
task ownership.

[task]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/112
