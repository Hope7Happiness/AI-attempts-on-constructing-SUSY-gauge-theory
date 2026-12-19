# Independent internal review: Wilson plane rectangles/form

Commit reviewed: `68e0ef1142be9a7d2cc11161516ff265ee9e44e4`.

Reviewer: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
Date: 19 December 2026 UTC.

Reviewed `wilson_plane_rectangles_dec19.md`, `wilson_plane_form_dec19.md`,
and the inherited line-sign, iterated-transport, wide-rectangle, cell and
strip inputs.

Exact command:

`python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_form_dec19.py`

Result: **11,034 exact assertions passed**. The checker covers ordered-cut
identities, orientation/seam algebra, rectangle geometry, stopping coverage,
inverse-diagonal finite inequalities and exponent arithmetic. It does not
test the analytic transfer estimates or the final gap/sign argument.

## Major blocking error

Equation (10) of `wilson_plane_form_dec19.md` contains an impossible norm
inequality. It states, for (0<b\le1),

$$
1-b/4\le \|H_{-1}z\|^2\le(1-b/2)^2\le1-3b/4.
$$

The first and second terms are ordered oppositely: for every (0<b<1),

$$
(1-b/2)^2=1-b+b^2/4 < 1-b/4.
$$

Moreover, the stated preceding hypothesis (H_{-1}^2\ge1+\mathcal K)
would give a lower bound at least (1) on a unit vector, not (1-b/4),
while the displayed upper bound is below (1). Thus the claimed gap/sign
derivation in (10) cannot be valid as written. Since (10) is used to fix the
Pfaffian sign for every real seam, this is a material error, not a cosmetic
scope limitation. The sign/gap lemma needs a corrected operator and mass
calculation before downstream use.

## Other scope

The simultaneous rectangle estimate is internally coherent at its declared
pure and positive Wilson probabilities: face-disjoint lists, ordered tree
merging, scalar high-face allocation and bounded-overlap coloring are stated
with the required restrictions. The real-projection/rank argument in (7)--(9)
is a plausible conditional form estimate, but its analytic constants remain
inherited rather than independently reproved here. Overlapping cells are
handled only through the stated multiplicity/colouring bound. The future
reference construction is not used to upgrade these lemmas.

No signed-measure conclusion or continuum source result follows. Because of
the explicit contradiction in (10), I do not accept the pair as a complete
technical lemma packet until the gap/sign step is repaired. The checker’s
11,034 finite assertions do not address this contradiction.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
