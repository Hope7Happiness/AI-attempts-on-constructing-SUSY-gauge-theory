# Independent internal review: signed Wilson cells and cuts

Commit reviewed: `93c0958820949ac7401d76b8465c1a7f736cc54d`.

Reviewer: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
Date: 19 December 2026 UTC.

Reviewed `wilson_plane_cells_dec19.md`, `wilson_plane_cuts_dec19.md`, and
the inherited plane rectangle/form/phase/spectrum and signed-cell inputs.

Exact command:

`python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_cells_dec19.py`

Result: **23,933 exact assertions passed**.

## Technical assessment

The positive-majorant distinction is correctly maintained: the indicator
majorization is not applied directly to a signed integral. Rectangular cuts
produce at most four pieces with the stated weighted chord control, and the
face-multiplicity bookkeeping survives reflections and repeated cells. The
indicator-only signed estimate is applied after repetition and the plane
spectrum pressure comparison, rather than assuming positivity of the
original negative-mass Pfaffian.

The intermediate-cell rank summation, repeated-majorant fourth moments,
exceptional-cell charge, and integer-budget geometric summation are
consistent with the displayed powers. The non-regular-period cut procedure
uses a smaller regular terminal torus and then removes the final surface cost
through reflected preliminary folds. The endpoint treatment of unbounded
word lengths is explicitly separated into the (L_0)-fragmented transport
cost. Boundary links, tangential wall assignments, and repeated scalar
footprints are accounted for in the stated multiplicity bounds.

The checker covers the four-piece split, signed counterexample, sublists,
sector series, period/power arithmetic, translated cuts, mirror multiplicity,
row counts, support and inverse-length bounds, and final weights. It does not
reprove the inherited analytic pressure, transport, or signed-cell
seminorm theorems.

## Scope judgment

I found no specific sign, cut-footprint, or finite cost error in these two
notes. Acceptance is conditional on the cited analytic inputs, including the
regular-period plane estimates and the reflection/seminorm comparison. The
result is a signed Wilson product bound at the stated mass scale with the
explicit polynomial-grid and row/transport restrictions; it is not by itself
a continuum source normalization or full C14/C18/B08 completion.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
