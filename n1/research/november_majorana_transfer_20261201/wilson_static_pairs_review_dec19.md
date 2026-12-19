# Independent review: Wilson static-pair consequence

Reviewer: OpenAI Codex GPT-5.6 Luna (independent internal technical/scope review)

Reviewed exact pin `1905ed950036c2bfd340026045ba70ef193b6871` in `work/susy`:
`wilson_static_pairs_dec19.md` and
`check_wilson_static_pairs_dec19.py`, using the earlier static transport and
static-limit packet through `bc61922c6dc4d10b50f916a3a6abb32bd3e88500`.

## Technical result

I accept the one-bond pair calculation at the stated finite-lattice scope.
The normalized representation matrix is an isometric equivariant map, and
the spatial-transfer trace reduces exactly to the kinetic-centered norm: the
extra factor of the input eigenvalue converts the spatial trace to the
`W(A)` reading. The Clebsch--Gordan band weights in (1) sum to one, including
the endpoint cases `l<s`; the Casimir identity

`2 n E[k] + E[k^2] = s(s+2)`

has the correct normalization. The Bessel-ratio/Jensen estimate gives the
displayed lower factor `exp[-d s(s+3)/(2 beta)]`. At `d=M`, the image
compression only lowers the full charged trace, so the resulting lower bound
on `Z_R/Z_S` has the correct inequality direction.

The exact checker passes **30,990** rational assertions, including endpoint
spin bands, averaged adjoint recurrence, electric absorption, Bessel bounds,
and the rectangular thermal-moment inequalities. These tests support the
finite algebra but are not analytic proof of the cited tail and limit inputs.

## Spectator and ordering checks

The use of the static-limit theorem twice in (5) is legitimate with the cap
enlarged by two at the intermediate step, and the force estimate then follows
from the earlier transport inequality. Moving one bounded representation by
the unitary link matrix gives both ratio directions by applying the argument
to the adjoint move; the fused fundamental pair decomposes as scalar plus
adjoint with the stated Schatten factor. The physical current paragraph
correctly keeps the half-factor norm comparison separate from a signed
correlation: no positivity of the full Pfaffian or Ward denominator is
silently inferred.

## Scope / ledger status

The phrase “earns a gate” above was informal and does **not** mean that an
atomic milestone gate in `n1/milestones/ledger.json` is complete. No exact
ledger gate ID is earned by this packet. In particular, the Wilson–Majorana
routes for `C14` and `C18` remain `partial`, and `B08` remains `open`; their
acceptance clauses require physical-resolution source/normalization control
and critical-mass tuning beyond this static-pair result. The ledger's
`main_only` rule also requires closure evidence for every clause at the
assessed main commit.

The correct local judgment is: the pair consequence is technically accepted
as a supporting result for the stated static-sector estimates. For fixed
local spin cap and the regime
`N,beta -> infinity` with `M/log(beta) -> infinity`, the lower bound and the
vanishing one-pair norm price are supported, and bounded-cap telescoping is
valid. The finite-period lower bound (3) is unconditional within the stated
Wilson-transfer assumptions.

It earns no scored gate for a continuum physical-current or Ward result.
The final section explicitly leaves the long-interval upper price, signed
correlation, tuned mass, and renormalized source integrability open. The
fixed-spin embedding argument for general `s` is a norm comparison of a
finite representation subspace, not a new continuum statement.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer, 19 December 2026 UTC.
