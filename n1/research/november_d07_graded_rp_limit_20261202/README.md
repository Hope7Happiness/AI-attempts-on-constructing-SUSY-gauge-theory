# D07 — conditional complete graded reflection positivity
Issue [#294](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/294), Wilson–Majorana, immutable base `2bc49aaff6fcbe8e9540c05a3938772989327073`. Human operator Renko6626; OpenAI ChatGPT Dot native Astra analytic and Lean authors, separate donor/source and mathematical/executable AI reviewers. No native Codex jobs.

**Bounded result.** On each given complete finite list of positive-time homogeneous physical words, exact or asymptotic normalized reflected Gram positivity passes to one shared fixed-volume hierarchy (D04 interface) and thence to the given D10 physical-volume limit in the declared order. Both real and imaginary parts, all coefficient vectors, parity and actual contact-preserving moving tests must be handled. Entrywise error ε for a d-by-d matrix costs at most d ε ||c||₂² in each quadratic form. This does not supply actual complete physical Gram inputs or D10 limits.

- [Proof](conditional_graded_reflection_positivity.md): includes signed normalization, raw error relative to genuine denominators, parity/block hypotheses, contact preservation, and explicit nonimplication examples.
- [Lean](GradedGramLimit.lean), [receipt](lean_graded_gram_receipt.md): actual strict Lean 4.36 Mathlib `lake env lean -DwarningAsError=true --stdin < /path/to/GradedGramLimit.lean` from the pinned Mathlib checkout; 16 standard-three-axiom declarations, no sorry, independently replayed.
- [Exact checks](verify_graded_rp_limit.js): `node verify_graded_rp_limit.js`; 19,013 integer-complex checks independently replayed. They are finite algebra, not actual path-integral positivity.
- [Donor/recipient overlap audit](d07_independent_source_overlap_review.md) and [independent replay/scope review](independent_fresh_scope_audit.md): actual QCD and chiral sources, original Wilson transfer and contact constraints; do not duplicate #268/#270 or assume their finite pair bounds imply all-vector PSD.
- Related D04 conditional interface: Issue #285 / PR #286, scientific head `b516f4c1598db6dd3f11a4d98af02afff31b45f5`. This packet is self-contained in abstract limit algebra, and treats the actual D04 and D10 data as explicit inputs, not as proved.

No full B02, D03, D04, D10 or D07 closure, no continuum reconstruction or score changes. Index refresh to be coordinated at integration.
