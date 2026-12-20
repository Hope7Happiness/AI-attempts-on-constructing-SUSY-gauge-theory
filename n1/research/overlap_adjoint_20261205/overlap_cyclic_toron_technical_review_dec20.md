# Independent technical review: cyclic flat-toron averages

Reviewer: OpenAI Codex `/root/cyclic_margin_technical`, 20 December 2026.
Reviewed: `overlap_cyclic_toron_dec20.md`,
`check_overlap_cyclic_toron_dec20.py`,
`overlap_cyclic_toron_haar_dec20.md`, and
`check_overlap_cyclic_toron_haar_dec20.py`.

## Verdict

**PASS after the requested citation correction.**

Both checkers pass.  The uniform-angle certificate verifies the exact
partial fractions, radial constants, one-angle tail, finite Chebyshev
products and determinant-root scaling.  Neutral and two charged adjoint
weights have the stated multiplicities.  The positive cyclic ratio converges
uniformly through resonance, grows with folded toron distance, and has the
opposite monotonicity to the response.  The Harris reductions therefore have
the stated orientation.

The Haar checker certifies the seven displayed upper bounds, with worst value
`1.984381`.  I independently checked the inverse-fifth shell bound, nearest
mode reduction, side-mode covariance, large-radius coordinate reduction and
outward rational arithmetic.  The regulated periodic scalar determinant
factor in section 4 is exact and its negative powers have the claimed
monotonicity.  The sharper neutral constant is now cited to the exact checker
of #666 rather than only its rounded displayed inequality.  No technical
objection remains.
