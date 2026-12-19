# Review: `overlap_collar_closed_dec19.md`

Reviewed source at immutable commit
`45100f836e42e364882f2d64246222f9cc20b5ba` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_collar_closed_dec19.md`.
The note uses sheet source `03d3e9684cedbfe61f83be66fcc34a174a61ae71`
and input main `287c3079a6ded46bd4c71e432f8da23c6c810fdc`.

## Verdict

The critical-value proof is scope-limited and conditionally acceptable.
The quadratic shortening at the 377-step threshold, the stationary-word
reduction, the finite-cover uniformity, and the treatment of short-sheet
degeneracies are consistent under the SU(2) angular-cap constraints.

## Uniform quadratic gain

For `alpha=4 arcsin(1/480)`, sheet (3) gives
`376 alpha<pi<377 alpha`. Saturated runs admit first-order shortening
unless all steps form a continued great circle; the transverse sine
variation has negative second variation because

\[
\cos\alpha-\cos(\pi/377)<0.
\]

The local tangent extensions and compact finite covering convert this to
a uniform `c epsilon^2` gain for 377 steps while keeping endpoints fixed.
The argument also covers corners and slack runs, with no division by a
vanishing corner angle.

## Quadratic words and signs

For an ordered SU(2) word in variables appearing twice with signs, the
left-variation derivatives transport the same axis line between the two
occurrences. Fixed endpoint frame rotations reduce each variable to a
circle factor or a perpendicular `J` factor with `JXJ^{-1}=-X`.
The total number of `J` factors is even, so the product is
`±exp(X sum n_g t_g)`. Stationarity in each `t_g` forces either all
coefficients to vanish or the product to be central; this contradicts a
noncentral stationary value and proves `Q in {1,-1}`. Inversions and
nonorientable polygon identifications do not change the line-axis
argument.

For `m<=376`, a fully saturated no-corner chain has endpoint distance
`m alpha` strictly between zero and pi. The noncentral endpoint can be
varied through a nonpivot variable to shorten its distance at first
order; redistributing the shortened chain yields a linear margin gain.
The `m=1` case is covered directly by the endpoint variation. Compactness
over the finitely many incidence patterns supplies uniform constants.

The extension to larger families uses a connected 377-face tree and
varies only pivots whose incidence is confined to the selected family;
external-face costs are correctly retained in the gauge integral rather
than silently discarded.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
