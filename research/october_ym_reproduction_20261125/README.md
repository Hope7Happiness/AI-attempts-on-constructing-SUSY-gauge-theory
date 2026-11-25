# October pure Yang–Mills: reproduction and understanding first

**Current objective:** completely reproduce and understand the 28 October 2026
pure Yang–Mills construction before starting new supersymmetric extensions or
score-target work. This is Li Botao's direction of 25 November 2026.

Task: [#112, `october-pure-reproduction`][task]. Branch:
`work/october-pure-reproduction-20261125`. Project input:
`682f6360f0271a86f725d44f710d76970e974520` on `main`.
The accumulating implementation and review are in [PR #113][pr].
Human operator: Li Botao. AI system: ChatGPT, GPT-6 Astra Pro, with separately
attributed source, mathematical-reading, replay and review roles.

## Reproduction status

**Complete independent reproduction has not yet been established.**
The official source-integrity stage has passed on a separate local copy.
The pinned Lean 4.32.0 toolchain and dependencies have been installed, the
dependency cache has completed, and the official full source build is running.
At 12:09:45 UTC on 25 November, 1,388 project modules had compiled freshly,
including 1,382 `YM` modules, without a source-build error. The expected
reference-challenge `sorry` warning and two original linter warnings are
recorded. This is progress evidence, not successful completion of the build.
Live and final compiler evidence is retained under [replay/](replay/).
The official runner's `result.json` is authoritative for its own run;
`running`, `failed`, and interrupted runs are not successful verification.

| Acceptance gate | This run's status at the second mathematical checkpoint |
|---|---|
| Original submitted bytes | Passed: 9,508 files |
| Review source and OS correspondence | Passed: 43 review files; four exact correspondence declarations |
| Pinned toolchain and dependency installation | Lean 4.32.0 and nine dependency revisions checked |
| Complete original submission build | Running; not yet passed |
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
5. [Stationary quadratic energy](understanding/stationary_energy_derivation.md):
   the complete color-valued field, rooted correction and penalty term give
   exactly the coarse quadratic action. The linear response is identified
   by all three inner-product identities, including its norm, without
   discarding field directions.
6. [Physical coupling reset](understanding/coupling_reset_derivation.md):
   the regular and forced activities enter the same residual. The paid
   estimates give the strict lower slope, a unique interval root and its
   continuity. The output retains the same full density and recipe.
7. [Calibrated history and uniform running](understanding/history_selection_and_running.md):
   the exact lower and upper crossing margins are `-1/8` and `1/4` of the
   leading block logarithm. Nested intervals preserve all previous step
   certificates. The accumulated error divided by logarithmic scale
   vanishes uniformly in the cutoff and physical period.
8. [Connected-source propagation](understanding/connected_source_propagation_derivation.md):
   the finite nonrepeating rooted-family recursion gives `exp(γ)-1` from
   the actual weighted activity budget. The source prefactor and both
   halves of the cover-exponent reserve are retained. The repeating
   Mayer-log series has a different proof obligation.
9. [Full ultraviolet Cauchy argument](understanding/uv_cauchy_derivation.md):
   fix the physical data and coarse level before choosing the intermediate
   level and then the ultraviolet cutoff. The complete source tail,
   vacuum normalization, complex derivative estimates and quotient
   comparison give the Cauchy bound; extension from ancestral points is
   a subsequent step on the same full ultraviolet sequence.
10. [Scalar Osterwalder–Schrader derivation](understanding/scalar_os_derivation.md):
    the actual diagonal-flat test domain, all-arity factorial bound,
    reflection-positive finite sums, compact-cutoff estimate and
    cluster domination are derived with their complete hypotheses.
    The four-dimensional center-weight integral is exactly `16`.

The source-level point recovered beyond the prior conditional-reset audit is
`VerifiedReset.Use.Machine.packet`: it supplies both `Income` and `Remainder`
from the same actual output construction. `Return.physical_shape` supplies
the full evaluator identity, and `Return.remainders` retains its recipe
witness. `Factor.worksNow`, the exact moves, and history selection then
retain these properties. This is a traced proof interface; the deep analytic
providers have separately recorded detailed readings below; the remaining
frontier and complete replay still have to be closed.

The six source registries under [understanding/](understanding/) record exact
file hashes and declaration tokens, distinguish definitions from proof-body
readings, and identify imported estimates. Their checker authenticates local
file identity and token locations only. It does not prove a supplier edge,
run Lean, or certify the mathematical reading. Registries overlap and their
counts must not be added as if they were disjoint.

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
reading frontier recorded separately in each derivation: the actual
one-loop coefficient and its pre-block constants, nonlinear fluctuation
estimates, the joint large-field probability and activity bounds supplied
by `Target.issue`, repeating Mayer-log summation, resource-order assembly,
and infrared compactness and phase/reconstruction internals. The stationary
quadratic identities, physical root selection, calibrated history, source
forest bound, ultraviolet Cauchy argument and scalar OS bridge now have
their own derivations and scope reviews. Each completed reading unit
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
| Stationary quadratic energy | `identify_october_source` | `ym_proof_understanding` |
| Coupling reset, calibrated history and scalar OS bridge | Root | `identify_october_source` |
| Ultraviolet Cauchy and connected-source propagation | `ym_proof_understanding` | `identify_october_source` |
| Actual compiler replay and receipts | `pure_ym_replay` | Root receipt/source audit |
| Current priority and repository integration | Root | Separate packet review |

Review files are in [review/](review/). These are distinct internal AI reviews,
not external human refereeing. Only the specifically recorded compiler
executions are formal checks. All earlier work retains its authorship and
task ownership.
The stationary review is [stored beside its derivation](understanding/stationary_energy_source_review.md).

[task]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/112
[pr]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/113

## Focused continuation: quantitative renormalization group closure

The [closure packet](rg_closure/README.md) reconstructs the complete repeated-address logarithm and forced-multiplicity estimate, together with the joint Gaussian bound for overlapping large-field warnings. It retains the exact source constants, both support-exponent reserves, the actual physical supplier conditions and the prescribed next-scale family. Its independent integer/rational replay checks 33,024 logarithmic coefficients, 126,126 parent maps, and the warning-witness counts, with separate AI reviews and complete finite tables.

The packet also records fresh before/after official source-integrity checks and a dated inspection of the existing full compiler run. The full official replay remains a separate unfinished gate. This continuation adds no supersymmetric theorem or score change and preserves the original source and prior reproduction work.
