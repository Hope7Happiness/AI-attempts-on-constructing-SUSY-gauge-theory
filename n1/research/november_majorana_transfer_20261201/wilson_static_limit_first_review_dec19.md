# Independent internal review: static norm-ratio limit

Reviewer: OpenAI Codex GPT-5.6 Luna (independent internal technical/scope review)

Reviewed pin `ea013600ea8470136ec00fae8ee799ab60e94ce2` on
`work/270-static-occupations`, against `f3dafa893edb35a5bd9081bb523b291e188d4c04`.
Reviewed `wilson_static_threshold_dec19.md`,
`wilson_static_spectrum_dec19.md`, and `wilson_static_limit_dec19.md`.
No files other than this report were changed.

## Verdict

The claimed uniform limit is not established. The first decisive gap is in
`wilson_static_limit_dec19.md`, §1, in the lower bound used for the detached
spatial problem.

After restricting internal labels to `l_e <= A_0 beta`, the proof says that
restricting internal links to a fixed neighborhood of the identity costs a
factor `c_{L_0}^{-1}` independent of `beta`, because the “replacement space”
has bounded harmonic degrees. This is false as stated: the boundary links in
that same restricted problem still have labels up to `A_0 beta`, and the
direct sum over their representation labels has dimension and degree growing
with `beta`. For SU(2), even on one link, the least eigenvalue of Haar norm
restricted to functions of degree at most `L` on a fixed proper open
neighborhood tends to zero as `L -> infinity` (normalized characters or
polynomial concentration give such test functions). Thus finite-dimensional
positive-definiteness only gives a constant depending on `L ~ beta`, not a
uniform `c_{L_0}`. The resulting estimate for `log(tau_0/tau_R)` can acquire an
uncontrolled beta-dependent term, so (1) in that section and the spatial
fluctuation bound (1) do not follow.

This is not repaired by saying that the new intra-tile labels are bounded:
the old boundary assignments and their exterior coupling are part of the
quadratic form on which the neighborhood restriction is applied. A uniform
lower-bound argument would need an explicit degree-uniform local Haar
estimate or a different positive comparison.

## Additional analytic reservations

The spectrum proof also treats several nontrivial limit passages as claims:
the common subsequence of `h`-dependent word spaces, strong convergence of
the common-kernel projection, density of two-mark words after conjugation,
and the identity `r[V(A)] = [W(A(p-b))]` after division by `sqrt(h)`. The
mixed-moment citation gives fixed-order bounds, but the required uniform
control of all commutator remainders and of the changing spectral cut is not
proved in these notes. These would remain obligations even if the spatial
box estimate were repaired.

The dot/cross and singular-value argument is therefore only conditional on
those missing uniform estimates. Finite-label or finite-matrix checks would
not validate the claimed beta-uniform Haar restriction or the subsequent
infinite-volume limit.

## Scope

The earlier one-step comparison remains compatible with the weaker bound
`C beta^(1/M)`. The new assertion
`log(tau_{S+x}/tau_S) -> 0` uniformly for arbitrary spectators of bounded
per-site spin, and its operator-norm consequence, should be marked open
until the beta-uniform spatial lower bound and the rescaled-word convergence
are supplied.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer, 19 December 2026 UTC.
