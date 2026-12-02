# Handoff: the supported long-range Majorana logarithm

Task `cliff40-07`, Issue #141, existing PR #275 and branch
`work/141-november-regular-majorana-log`; Wilson--Majorana route, C15 supplier.
Human operator: Li Botao. Integration and finite checker: ChatGPT GPT-6 Astra
Pro `/root`. Derivation: separately tasked `/root/rg_supplier`. Independent
AI analytic/source review: `/root/source_normalization`; independent
admission and score-scope review: `/root/score_gate_audit`. These are internal
AI reviews, not external refereeing or formal verification. Original Gemini
authorship and its earlier review are preserved.

## Result and exact inputs

Main input is `2bc49aaff6fcbe8e9540c05a3938772989327073`. The previous research
head is `e1e26e637a68967da5d358c9b44a571ab8e81c67`. The effective-operator
supplier is PR #273 at `3bb55e9d8bcac47b470df4d5cfb77947ad13a632`. November
QCD's `YM.QCD.Cost.logdet` is read at immutable source
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`; the Majorana factor and branch
are proved separately. Exact source paths and Git blobs are in
[`supported_tail_log_sources.json`](supported_tail_log_sources.json).

The original regular-body argument assumes finite propagation. An iterated
Schur complement has long-range terms. The supplement retains every removed
atom as an exact logarithm and covariance correction. Its closed words read
the union of the entire gauge-link supports. At each root box the absolute
price is bounded by

\[
\frac{d_{\mathrm{box},k}}2
\sum_{u=1}^{\infty}\frac{q_{\mathrm{bridge},k}(\kappa)^u}{u}
=\frac{d_{\mathrm{box},k}}2
 \log\frac1{1-q_{\mathrm{bridge},k}(\kappa)}.
\]

The factor two for flat subtraction, root-to-hit expense, polynomial jet
expense, and full coarse/mixed/pure-fast source correction are explicit.
The Pfaffian identities use the complex-orthogonal ordered Lie tube; reality
also requires real mass and links. An independent partition along each
coordinate repairs the small-axis fallback for anisotropic tori. An explicit
simultaneous choice of cutoff and grouping gives a nonempty one-level regime
with both word and bridge ratios at most `1/4`.

The existing finite-range proof also corrects its contraction-square
arithmetic, invalid intermediate weak-coupling inequality, and incorrect
fixed-polylogarithm claim for the alternative monitor. Its weaker valid
contraction constant and original physical normalization are retained.

## Validation actually run

```sh
python3 -I -B n1/research/cliff40_20261126/07/verify_supported_tail_log.py --json
python3 -I -B n1/research/cliff40_20261126/07/verify_regular_majorana_body_activities.py --output /workspace/scratch/9d62ff50d036/baseline_regular_log_replay.json
python3 -I -B docs/maintenance/research_index.py
python3 -I -B docs/maintenance/research_index.py --check
```

- The new checker passes **4,257 exact assertions**: all 256 fast-source masks
  through formal order 10, all 1,024 fast/retained-source masks of a mixed
  Gaussian fixture, direct complementary Pfaffian minors, covariance remainders,
  and explicit negative controls. Its receipt binds the exact program SHA256.
- The unchanged earlier checker passes **3,801 assertions** in this replay.
- The index generator is run on a separate metadata mirror of the immutable
  Git tree, with pinned title excerpts and the exact research-scope projection
  of the archive. Before adding these files its output is byte-identical to
  the input index, Git blob `5d3d9f8e651a8ec296d2fdca9af52bf4e291fb5b`.
  This checks index metadata; missing scientific file bodies are not replaced
  by evidence. No whole-repository scientific replay or new Lean build is
  claimed.

The finite fixtures do not evaluate the interacting Wilson gauge measure.
The analytic proof, its hypotheses, and both independent reviews provide
the statement's scope.

## Remaining gate and next action

On the actual generated operator and prescribed RG cover, verify the
supported atom budget, gap/tube and required symmetry admission. Then pay
the complete bound of Sections 3--5 inside the allocated physical
`g_k^(11/5)` activity and source allowance, or prove the specified local
vacuum/curvature subtraction with all extracted coefficients retained.
The original interaction `exp(-W_k)` continues to use the full covariance
and source shift. Its connected cumulant bounds and the conditional gauge
integration remain separate, unresolved suppliers.

This result does not close Issue #141 or C15. No score, weight, criterion,
or ledger is edited. Main's historical score is 40 on map 1.0.0. The separate
reviewed scoring contribution PR #262 records `1012/25 = 40.48` on map 1.5.0;
this continuation adds **zero** to that score. The physical negative Ward
face, admissible critical/residual mass, common interacting trajectory,
and its critical source domain remain open.
