# C13: complete coefficient extraction and the actual forest symmetry

Date: 24 November 2026. Human operator: **Li Botao**. Research assistance:
**GPT-6 Astra Pro, extraction agent**. This is an AI-authored research packet;
its independent acceptance review is a separate deliverable.

- Parent task: `stage40-wilson`,
  [Issue #27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).
- Existing milestone: **C13**, Wilson–Majorana route, unchanged map 1.0.0.
- Input assessment: `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`.
- Input proof: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
- Primary output scope: `n1/research/stage40_20261124/extraction/`.
- Additional parent-authorized review scope: the separate independent
  review and full324-edge verification artifacts in the companion
  `quartic/` directory. That review does not alter the quartic proof.
- Scientific score claim: **none**. A partial milestone earns zero points.

## Unchanged acceptance

1. List the operators allowed by the actual finite-cutoff symmetries of the
   chosen route, with the extraction prescription fixed.
2. Bound the running coefficients of the relevant/marginal terms and the
   remaining interaction in the joint norm after gauge integration.
3. Control all generated higher fermion terms; the effective action cannot
   be replaced by its conditional mean Dirac operator.

## First missing estimate

The current C11 theorem bounds the complete GOOD contribution after all its
Gaussian-ball and forest-Haar integrations. It does not bound the connected
logarithm of the complete compact output. Its omitted compact contribution
must be organized with the same scalar normalization and physical sources
before its coefficient estimates can be called full-law running bounds.

A second interface needs an explicit audit: the microscopic thermal Wilson
action has a 96-element coordinate group, while its increasing-coordinate
forest is not covariant under an ordinary spatial coordinate permutation.
The microscopic six-channel action list therefore cannot silently replace
the complete blocked interaction. The full source dictionary supplies an
exact transformation law, with additional terms retained.

## Bounded deliverables

- Derive all-degree and all-source coefficient estimates from the complete
  C11 output norm, with every radius loss and the exact remaining scope.
- Fix a complete conservative local tensor family and prove why the usual
  microscopic six-dimensional family is a further symmetry statement.
- Calculate an exact non-Abelian forest counterexample on all 81 sites and
  all twelve Majorana coordinates per site; derive the exact identity between
  the two normalized kernels. No physical variable is removed.
- State the missing compact connected estimate required to apply these same
  coefficient bounds to the full output. Do not assume it into existence.
- Derive the exact connected background-support representation of the
  complete Majorana boundary logarithm for arbitrary whole-cell cuts,
  including its full scalar Pfaffian and every original source term.
- Write the full compact connected coefficient at every fermion degree as
  the complete pairing/cumulant sum and bound each coefficient uniformly
  on the common positive and negative mass interval. Distinguish these
  individual bounds from the missing rooted spatial sum.

## Completed results and their precise limits

`forest_symmetry_and_channels.md` and `verify_forest_channels.py` establish
the complete conservative 68-tensor family and the exact full-81-site
forest covariance obstruction. The squared full-matrix difference is
`429056/114075`; all twelve coordinates per site are retained.
`complete_coefficient_extraction.md` gives complete coefficient estimates
from the actual GOOD norm, with exact scalar terms, all higher degrees,
the path-family prescription and temporal seam signs retained.

`connected_boundary_insertion.md` proves deterministic locality of the
complete cut-relative Majorana logarithm at explicit positive complex
radii. Its rooted bound counts all five product-root placements. It does
not bound the exponential of that logarithm in a polymer norm or its
normalized remaining gauge integral.

`full_compact_cumulants.md` gives every degree-`2n` coefficient of the
actual compact interaction as the full pairing/cumulant sum. Its bound on
normalized complete retained rows is `(2n)! 6^n / 2` on
`|m|<=1/2592`, improving to `(2n)! 3^n / 2` for nonnegative mass.
Every mixed original source coefficient is covered by the stated complete
pair-matrix bounds. These are individual multilinear coefficient bounds;
their sum over insertion positions is not controlled by this estimate.

The companion compact lane now supplies a nonlinear scalar mixed-region
partition comparison relative to the actual GOOD partition. Its missing
connected differences and complete marked counterparts remain essential.
All extraction results have separately attributed AI review in
`independent_review.md`. **C13 remains partial.**

## Relevant pinned inputs

- `stage35_followup_20261124/gauge/curved_operator_extension.md`, sections
  1, 4–6: complete marked coefficient norm and actual GOOD output.
- `stage35_followup_20261124/gauge/non_gaussian_majorana_interface.md`,
  sections 2–4: canonical coefficients, connected supports, all degrees.
- `stage35_followup_20261124/gauge/averaged_compact_block.md`, sections
  1–2: actual 81-path gauge kernel and unchanged full Majorana kernel.
- `stage30_20261124/wilson/exact_blocking.md`, sections 1–3: increasing
  forest, normalized Majorana kernel, full original sources.
- `stage30_20261124/wilson/ward/thermal_channels.md`, section 1:
  microscopic coordinate group and charge-conjugation convention.

No milestone criterion or score is modified by this task. The only
cross-lane writes are the separately attributed review and verification
artifacts authorized by the parent.
