# Erratum to the independent corner-transfer review

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Reviewed commit: `896473bd6dbc58d2a1b20a999f54b7cb7bfa4abd`
- Corrected report: `work/overlap_transfer_review.md`

Three terminology corrections apply to the previous report.

1. For (2h) complex source slots, the argument deletes at most (h) skew pairs and pays (u^{-h}). The previous wording “deleting at most (2h) skew pairs” was incorrect. The rank gain is correspondingly the gain after deleting (h) pairs, as stated in the transfer theorem.

2. `check_overlap_corner_transfer_dec19.py` does not test two-sign matrices. It tests finite clipping, cyclic products, ordered coefficients, circle-independent polynomial identities only insofar as present in that program, and the transfer powers. The two-sign matrix tests belong to `check_overlap_corner_pressure_dec19.py` and were not counted as part of the transfer checker result.

3. The mask argument is a joint-law sum/translation-transfer argument, not a supremum over masks. The theorem’s supremum is over one field-dependent projection (Pi) common to all origins. The rectangular argument controls that common projection before origin averaging; it does not take a separate supremum over a family of masks.

## Mixtures and common projection

The allowed sea, homogeneous coefficient, terminal-strength, and finite mixtures can be handled by linearity of the initial expectation bounds, followed by the uniform (L^{r_b}) estimates with the same constants. For a convex mixture, the corresponding nonnegative moments are convex combinations before the common norm estimate, so no new independence assumption is introduced.

The second line of (3) has a single common field-dependent projection (Pi) shared by all translated origins. The rectangular argument is formulated for this common (Pi), and only afterward averages the cube bases/origins. The corrected scope statement therefore remains: the transfer is conditional on the cited rectangular and low-mask inputs, with no additional supremum-over-masks claim.

The original substantive verdict is unchanged: conditionally acceptable as a transfer lemma, not complete C14/C18 closure because the uniform full integrated terminal/source ratio remains open.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
