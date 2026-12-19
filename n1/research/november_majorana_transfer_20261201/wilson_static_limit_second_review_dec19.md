# Second independent review: corrected static norm-ratio limit

Reviewer: OpenAI Codex GPT-5.6 Luna (independent internal technical/scope review)

Reviewed pin `34ce7f7b14f57885cdf07878a86e8f01b8518cd5` against
`ea013600ea8470136ec00fae8ee799ab60e94ce2`, including the revised
`wilson_static_limit_dec19.md` and `wilson_static_spectrum_dec19.md`.
The earlier report was left unchanged. No other repository files were changed.

## Correction checked

The previous objection about the Haar neighborhood has been substantially
addressed: the proof now isolates `I_in`, keeps all shell and exterior
harmonics in a separate tensor factor, and applies the Gram lower bound only
to the fixed-degree interior replacement factor. The old high labels are then
handled in a separate detached-trace estimate. This removes the specific
degree-growth objection in the first report.

## Remaining unsupported operation

The decisive inequality

`P_* T_R P_* >= c_{L_0} exp(-C|I|-C beta L_0^2-beta) P_* T_0 P_*`

is still asserted rather than derived at the operator-form level. The Gram
estimate controls the restriction of `G_0 P_*` to the `I_in` neighborhood,
but the notes do not show that the physical Gauss projection, the shell
face multipliers, and the deleted-fermion comparison can all be composed in
that order without producing cross terms outside `Ran(G_0P_*)`. In particular,
the pointwise shell lower bound is a multiplication bound before the square
roots and physical restriction; an inequality for the compressed positive
forms requires an explicit factorization (or a stated min--max lemma) showing
that the same `P_*` compression is preserved through both square roots and
through the Gauss projector. The sentence “combining ... gives” is not such
a factorization. This is the first unsupported step on which the spatial
box estimate depends.

## Spectrum-limit qualification

The added projection formula correctly explains strong convergence of
`exp(-t L_I)` for a fixed finite `I`, but it does not by itself justify the
later interchange of the limits `n -> infinity`, polynomial degree, and
the number of bonds exhausted. The rescaled conjugation estimate is stated
for each fixed approximant, with constants `C_{A,m}` and a tail cutoff chosen
after `m`; the subsequent density and `r`-invariance argument needs a
uniform approximation on the whole closed two-mark space. The displayed
tail estimate proves a fixed-`m` order of limits, not the claimed uniform
density unless the required diagonal choice is written explicitly.

## Verdict and scope

The prior Haar objection is repaired, but the strong limit remains
conditional. The proof should not be marked accepted until the compressed
form inequality above and the uniform/diagonal order of the rescaled-word
limit are supplied. Finite exact tests would not establish either analytic
operation. The earlier one-step `C beta^(1/M)` comparison remains supported;
the new uniform `log(tau_{S+x}/tau_S) -> 0` conclusion remains open.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer, 19 December 2026 UTC.
