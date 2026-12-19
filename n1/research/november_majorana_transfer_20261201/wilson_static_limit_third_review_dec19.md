# Third independent review: static norm-ratio limit

Reviewer: OpenAI Codex GPT-5.6 Luna (independent internal technical/scope review)

Reviewed exact pin `88a47e49f93f3973f79c6a04328553be71b4b14c` in
`work/susy`, including the revised threshold, spectrum, and spatial-limit
notes and `check_wilson_static_limit_dec19.py`. The previous reports remain
unchanged. No source files were edited.

## Corrections accepted

The new arbitrary-vector calculation gives the missing projection order in
the spatial comparison: `P_*` is physical, `B_0` is independent of the
interior bonds, and the fixed-degree interior Gram estimate can be applied
to the full superposition over shell/exterior harmonics. This repairs the
second report's compressed-form objection. The spectrum note also supplies
a genuine columnwise diagonal construction and the estimate
`dist(r u, L_2) -> 0`; the previous blanket density assertion is no longer
the first gap.

The finite checker runs successfully with 775 exact assertions. This checks
the displayed finite algebra only.

## Remaining first gap: angular-label concentration is not uniform in the
polynomial degree

In `wilson_static_limit_dec19.md` §3, the divergence argument for the
Jacobian of `F_j` states that the lifted vector field has Haar divergence
bounded by `C_j` independent of `h`. Equation (6), however, is then written
with a constant `C_1` independent of `j`, and the proof chooses one fixed
small `t` and sends `j` to infinity. No bound `sup_j C_j<infinity` is proved.

This is a real issue: `F_j` contains the degree-`j` polynomial `P_j(H)`.
Even if `zP_j(z)` converges uniformly to `zf(z)`, derivatives of the
polynomials with respect to the link variables need not converge uniformly;
the derivative of `P_j(H)` contains the divided-difference factor of
`P_j`, which can grow with the Chebyshev degree. The sentence that the
remaining terms “multiply a component of `b`” does not bound derivatives
hitting `H` or the polynomial coefficients. The displayed estimate therefore
only yields `Pr(sigma_min(F_j)<t sqrt(h)) <= C_j t+o(1)` with potentially
degree-dependent `C_j`.

Without a degree-uniform concentration estimate, the fixed positive `t`
needed for the lower bound in §4 is unavailable. Choosing `t=t_j` does not
close the contradiction, because the lower bound
`t_j^2/(2(1+t_j^2))` may tend to zero at an uncontrolled rate relative to
`||Pi[F_j]||`.

## Scope judgment

The repaired shell Gram comparison and columnwise spectral closure are
substantive improvements. Subject to a uniform-in-`j` Jacobian/divergence
bound (or an alternative fixed-degree choice with a quantitative relation
between `t_j` and the projection error), the remaining argument could support
the claimed weak-coupling static ratio limit. As written, the uniform limit
and the operator-norm consequence remain open. The earlier one-step
`C beta^(1/M)` comparison is unaffected.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer, 19 December 2026 UTC.
