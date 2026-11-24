# C12: full compact control for the actual averaged gauge kernel

**24 November 2026. Operator: Li Botao (`lbotao399-stack`). Research assistance:
GPT-6 Astra Pro, compact-complement agent. Internal AI review is separate.**

- Parent task: [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).
- Related existing task: [C12, Issue 13](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/13), read by the coordinating agent; this packet does not replace its ownership record.
- Route: Wilson gauge action with one full adjoint Wilson Majorana field.
- Input proof: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
- Input assessment: `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`, map 1.0.0, Wilson 35/100.
- Output scope: `n1/research/stage40_20261124/compact/`.

## Frozen acceptance

C12 requires a quantitative estimate for the complement of the good-field
region, weighted by every needed fermionic source coefficient, with spatial
combinatorics and scale accumulation compatible with the joint norm. Rough
and topological configurations remain present. Its weight is two points.
No acceptance statement or score is changed in this packet.

## First missing estimate

The earlier complete compact tail estimate fixes the four thin coarse links
per cell and integrates 240 free links. The new C11 block instead inserts the
normalized average of all 81 coarse paths and integrates **244** nonforest
links per cell. Its exact denominator is field dependent. A tail estimate
for the former conditional measure is not an estimate for the latter.

The first deliverable is an all-compact coercivity proof for the actual
averaged kernel, with its full denominator. The next is a normalized marginal
bound, retaining the complete fine Pfaffian and all retained Majorana degrees.
The necessary counterexample checks are cancellation of the arithmetic path
matrix, rough exterior conditionals, curved coarse fields, and false transfer
from marginal tails to connected correlations.

## Completed bounded results

1. [Actual averaged compact coercivity](averaged_compact_coercivity.md).
   The full normalized averaged-kernel energy obeys the global lower bound
   with denominator 1704 on all 244 relative links, at every coarse field,
   including a vanishing arithmetic path matrix. The exact noncommuting
   [word verifier](verify_averaged_compact_fillings.py) and its
   [certificate](averaged_compact_fillings_certificate.json) check the
   complete 244 residual rows, 324 averaged paths, and weighted incidences
   192 and 1134 before analytic estimates are made.

2. [Actual full-Pfaffian marginal tail](averaged_full_pfaffian_tail.md).
   At identity coarse links the actual normalized averaged law has
   volume-independent tails with exponent
   \(-kr^2/(13632\pi^2g^2)\), every fine Majorana mode, retained/source
   coefficient envelopes, rooted bad-cell counting, and an explicit
   conditional scale sum. Its source reference stays inside the exterior
   integral on which it depends.

3. [Actual averaged rough-exterior obstruction](averaged_rough_exterior_obstruction.md).
   The old obstruction is transferred to the new normalized kernel by an
   independent complete [path/sign check](verify_averaged_rough_exterior.py)
   and [certificate](averaged_rough_exterior_certificate.json).
   A fixed rough exterior makes the central good-link probability tend
   to zero. Thus an arbitrary-exterior conditional smallness assumption
   cannot replace the annealed relative argument.

4. [Exact positive cut decomposition](positive_cut_decomposition.md).
   The actual first action is a sum of on-site confinement and individually
   nonnegative finite-range terms. Arbitrary complete-cell cuts preserve
   the compact confinement and the vacuum gap \(1/3408\). Exact Gaussian
   determinants, the complete fine Pfaffian, retained Majorana polynomial,
   and original source contacts have explicit collar costs, with no
   exterior-volume determinant loss. The quartic agent independently
   audited all support geometry and the signed-mass/source constants.

5. [Nonlinear cut normalization](nonlinear_cut_partition.md).
   Uniform convexity of the actual good scalar measure, exact global-color
   zero mean, and a convex-domain Brascamp–Lieb inequality give
   \(Z_0/Z_1\le e^{62366400|J|}\). The exact Haar and fine-Pfaffian factors
   remain in that comparison. A subsequent compact integration gives an
   explicit mixed-region bound relative to the same nonlinear good
   partition, with exponent
   \(-|D|g^{-1/4}/(3408\pi^2)+\text{explicit constant}\,|D|\).
   All powers \(g^{732|D|}\) cancel. This is stronger than marginal tails
   or a Gaussian-only normalization estimate.

The [independent reviews](independent_review.md) attribute proof and review
work separately. The finite programs certify path identities, signs,
incidences and support counts; they do not certify the analytic theorems.

## Exact remaining gate

The first nonlinear scalar normalization loss is now resolved at the bare
identity-coarse step. The missing quantity is the separation-decaying
connected difference for unions of bad components, starting with equation
(22) of the nonlinear cut theorem, and its full higher-order retained/source
coefficient versions in the declared common support norm. Deterministic
connected boundary insertions from the extraction packet do not yet bound
their normalized gauge expectations.

General curved relative normalization, actual repeated interacting output
bounds, and physical coarse-Pfaffian normalization also remain distinct
obligations. The positive all-depth gauge reference supplies unshifted
compact gauge coercivity; it does not supply those missing fermionic or
physical-output bounds. No frozen criterion is weakened. **C12 remains
partial; new completion credit: 0.**
