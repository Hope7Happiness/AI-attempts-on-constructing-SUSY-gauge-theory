# Second independent review: Wilson plane rectangles/form

Commit reviewed: `3a9af9c77aad70190a51ab5da91f1cff98aa0f4f`.

Reviewer: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
Date: 19 December 2026 UTC.

Reviewed the corrected `wilson_plane_form_dec19.md`,
`wilson_plane_rectangles_dec19.md`, and the inherited line-sign, transport,
wide-rectangle, cell, and index inputs.

Exact command:

`python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_form_dec19.py`

Result: **11,034 exact assertions passed**.

## Gap/sign correction

The prior objection is repaired. The new argument does not assert the
impossible norm chain. For a unit column it sets

$$
t=\|H_{-b}z\|,\qquad \langle K\rangle\le b+t,
$$

uses the (Q=0) form of (7) and

$$
H_{-1}=H_{-b}-(1-b)\operatorname{chir},
$$

to obtain

$$
0\le\|H_{-1}z\|^2-1+\tfrac1{10}(b+t+u)
 \le (1-b+t)^2-1+\tfrac1{10}(b+t+u).
$$

For (u\le b\le1), the right-hand side is increasing in (t), and at
 (t=b/2) it is at most

$$
-b+b^2/4+b/4\le-b/2<0.
$$

Hence (t>b/2), giving the asserted singular-value gap, provided (7), the
(Q=0) reduction, and the inherited index/sign continuation hold.

## Technical/scope judgment

The simultaneous variable-rectangle estimate, ordered covariant tree merge,
scalar high-face allocation, real projection/rank construction, and bounded
cell overlap are internally consistent at their declared pure and positive
Wilson probabilities. The checker covers finite cut identities,
seam/orientation algebra, stopping assignment, trace inequality, and endpoint
power arithmetic; it does not independently prove the inherited analytic
large-deviation, transport, or index inputs.

I found no remaining specific algebraic error in these two lemmas. Acceptance
is conditional on the cited inherited inputs and on the future reference
construction not being silently needed for the present statements. The notes
still do not establish a signed-measure result, continuum source estimate,
or complete C14/C18/B08 conclusion.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
