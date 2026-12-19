# Independent internal review: Wilson plane phase/localization

Commit reviewed: `309db77ee23e81a04ba76c23833b9b3c7ccfe124`.

Reviewer: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
Date: 19 December 2026 UTC.

Reviewed `wilson_plane_phase_dec19.md`, its rectangle/plane-form inputs, and
the cited signed-cell, complementary-minor, restricted-sign, and transport
inputs.

Exact command:

`python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_phase_dec19.py`

Result: **37,771 exact assertions passed**.

## Technical assessment

The rank-exceptional phase strategy is internally coherent at the declared
scope. The reference filling changes only marked links, keeps unmarked cell
links fixed, and uses bounded cellwise nets. The three-segment skew path has
the correct rank-localized phase derivative; the identity

$$
\operatorname{Im}M^{-1}=-M^{-*}QM^{-1}
$$

justifies replacing a volume trace by the exceptional rank. The Chebyshev
dilation inverse has the correct odd polynomial and exponential remainder,
and the Taylor/series truncation costs are dominated by the stated
\(\ell^9/(\beta u)\) reserve. The signed Grassmann restoration correctly
uses finite exterior rank rather than an inverse at a kernel. The checker
covers Pfaffian signs, exact zeros, phase differentiation, inverse-series
bounds, gap arithmetic, rank clips, and composition counts.

The prior corrected plane-form gap argument is used consistently. The path
gap estimate is conditional on the (Q=0) form of plane equation (7), the
restricted-sign/index continuation, and the stated uniform analytic inputs.

## Limitations and scope

I found no specific algebraic counterexample in the two new proofs. The
reference-frame extension and gluing remain conditional on the stated fixed
smooth-cell construction; the checker does not prove its analytic extension
or the uniform large-deviation/transport suppliers. The absolute signed
bound still has the explicitly displayed volume-growing right side

$$
\exp\!\left(Ve^{-c\beta/\ell^6}\right),
$$

and therefore is not by itself a continuum normalization or source estimate.
No signed-measure positivity is inferred.

This packet is accepted as a conditional exceptional-rank phase/localization
lemma, with no claim that C14, C18, D01, E07, or B08 is completed.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
