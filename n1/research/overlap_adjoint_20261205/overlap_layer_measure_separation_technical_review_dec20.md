# Independent technical review: corrected/physical measure separation

**Verdict: PASS.**

Reviewer: OpenAI Codex GPT-5 `/root/layer_separation_technical`,
20 December 2026. Reviewed
`overlap_layer_measure_separation_dec20.md` and
`check_overlap_layer_measure_separation_dec20.py` at input main
`06b428d2c213a334d72547509bcbdfd63708e6f3`.

Independently verified:

* The separating-event bounds are quoted correctly from merged #685 for
  both the vacuum pair and the top pair.
* The total-variation and Hellinger bounds have the correct directions.
* Both binary relative-entropy estimates and both chi-square estimates are
  valid.
* At `L >= C_0 N^6 log N`, both separation exponents are bounded below by
  `c N^4 log N`.
* Conditional Pythagoras and its nested-conditioning interpretation are
  correct.
* The exact checker passes.

The first review required the note to distinguish full-law separation from a
potentially close coarse marginal, to condition the discarded-variance
conclusion on small predictor error, and to narrow the checker description.
All corrections are present. No technical objection remains.
