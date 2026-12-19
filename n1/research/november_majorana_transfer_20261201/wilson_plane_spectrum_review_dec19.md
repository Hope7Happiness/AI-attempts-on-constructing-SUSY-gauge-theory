# Independent internal review: Wilson plane spectrum

Commit reviewed: `45f66eebc5391be10a30c957e5d6c859a8c476e9`.

Reviewer: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
Date: 19 December 2026 UTC.

Reviewed `wilson_plane_spectrum_dec19.md`, the rectangle/plane-form and
phase inputs, and both the Wilson and overlap operator-domain assumptions.

Exact command:

`python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_spectrum_dec19.py`

Result: **35,622 exact assertions passed**.

## Technical assessment

The random-offset dyadic construction has the correct coupling: the unequal
final-scale mass is (O(r^{-1})), first meetings at dyadic scale (d') have
probability (O(d'^{-1})), and the no-meeting remainder is charged using the
full paths. The rectangle costs are applied before squaring in the site norm,
which gives the stated (b_1,b_2) estimates. The color-trace estimate uses
independent left/right paths and the orthogonal identity with the correct
sign.

The projected shell bounds, low-spectrum rank split, floor handling, and
opposite-mass path are internally consistent. The mass derivatives of the
thermal log determinant have the stated half-trace normalization. The lower
comparison uses the passing-cell signed seminorm and retains the exceptional
cells in the original denominator. The positive overlap-law transfer is
correctly kept as an extensive count bound rather than promoted to a bounded
terminal estimate.

The checker covers offset coupling, ordered-run exchanges, first meetings,
backtracking, noncommutation, shell sums, projection/rank arithmetic,
inverse/floor estimates, mass signs, chirality and determinant derivatives.
It does not independently prove the inherited rectangle tails, transport
intertwining, pressure estimates, or restricted-sign theorem.

## Scope and remaining limitations

I found no specific sign, transfer-order, or finite algebra error. Acceptance
is conditional on the cited analytic inputs under both original laws. The
result still supplies only spectral/transport bounds: the low-count estimate
and the overlap-law failure estimate remain extensive, and no bounded
physical terminal count, collision variance, continuum normalization, or
critical source estimate follows.

Accordingly this packet does not complete C14 or C18 and does not close the
Wilson or overlap B08 obligations. Its conclusions are valid only at the
explicit auxiliary spectral scope stated in the note.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
