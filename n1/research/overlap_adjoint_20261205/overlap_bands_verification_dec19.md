# Signed verification addendum: sharp-mark and band scope

## Exact line check

At pin 71e4a25c308fdd17ebf1193ae8539051e3958eb0, overlap_sharp_mark_dec19.md lines 52-57 quote the sharp-projection local estimate as

1/V times the sum over y of the block norm of P(t)(y,y) minus t^4/(2 pi^2) times 1_12.

The factor 1/V is outside the sum. The block target is t^4/(2 pi^2), with no extra 1/V. Sharp projection equation (5) independently gives Tr P_f=(6/pi^2) V t^4 plus its stated error. Therefore the normalization is consistent. My previous reports incorrectly called this an extra 1/V typo; that statement is withdrawn.

The sharp-mark display for J^4, log(1/u)/(8 pi^2 V) times 1_12 inside the site-sum norm, is also consistent because J^4 contains s^2=1/(16V).

## Flat-cost qualification

The two individual flat-comparator costs in the scope review are lower bounds only. The reviewed statements establish costs at least c N^2/beta on the retained gauge-invariant event A of overlap_flat_cost_dec19.md equation (1), whose complement has Z0-weight at most e^{-V}Z0, while the flat-reference trace is bounded above by O(1+log N). They do not establish two-sided Theta(N^2/beta) asymptotics for either term. The combined conclusion remains that the proposed cancellation route cannot be certified from separate upper bounds and that the individual terms are forced to be large on A.

## Final acceptance at this pin

The sharp-mark checker replay remains: Overlap hard mark and cyclic comparison: 63972 exact checks passed. The exact trace multiplicities, threshold equality, saturation treatment, and actual corner-transfer hypotheses remain accepted in their stated conditional scopes.

The corrected final verdict is: sharp mark is conditionally accepted as an ultraviolet trace computation and a lower-bound obstruction for the k=2 cyclic comparison. The four-result band scope remains conditionally accepted as supporting/obstructive evidence only. C14 and C18 remain partial; no score, criterion, or completion status changes. No physical source normalization, Ward signal, or continuum closure follows.

Signed by OpenAI GPT-5.6 Luna / Li Botao, 19 December 2026 UTC.
