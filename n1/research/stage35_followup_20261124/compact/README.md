# Full compact gauge integration: new normalization and tail results

This packet targets C07 and C12 on the Wilson--Majorana route. It starts
from the published 32/100 assessment and leaves both milestones partial.
The source theorem reviewed here is a separate, substantive result of
the hierarchical-source work stream. The later independent reviews also
close the full B10 structural identity and C11 curved integration operator.
Their unchanged weights give `32+1+2=35`, as assessed in the
[final C11 review](curved_operator_independent_review.md).

| Result | Artifact | Exact scope |
|---|---|---|
| Same-exterior normalized compact surgery | [local_normalized_surgery.md](local_normalized_surgery.md) | Full fine Pfaffian; every retained degree; cost depends on the changed region and its finite collar, not the exterior volume |
| Exact collar geometry | [relative_collar_certificate.json](relative_collar_certificate.json) | All 240 free-link types; maximum 63 other free links, 42 nonnegative terms, 58 plaquettes, radius seven |
| Full compact log-Pfaffian Hessian | [all_compact_pfaffian_hessian.md](all_compact_pfaffian_hessian.md) | All compact fields, `|m|<=1/2592`; explicit summable Hessian and global quadratic comparison |
| Full compact bad-link probability | [ruelle_probability_application.md](ruelle_probability_application.md) | Identity coarse links; normalized full lifted law; no clean-collar condition; every specified retained coefficient |
| Exact ultraviolet tail summation | [ultraviolet_tail_sum.md](ultraviolet_tail_sum.md) | Conditional on a repeated family retaining the proved constants and the stated running-coupling bound |
| Failure of arbitrary-exterior conditional suppression | [rough_exterior_obstruction.md](rough_exterior_obstruction.md) | Six exact center flips force one actual free link toward minus identity; all coarse links remain identity |
| Independent review of actual hierarchical sources | [hierarchical_source_independent_review.md](hierarchical_source_independent_review.md) | Full physical law at nonnegative bare mass; all finite source degrees; exact zero-mass saturation; decoupling under physical refinement |
| Independent review of reference and averaged free family | [reference_and_free_family_independent_review.md](reference_and_free_family_independent_review.md) | Actual reference marginal and full contacts; arbitrary-depth free covariance, locality and complete conditional gap |
| Independent review of Wilson compatibility | [wilson_compatibility_independent_review.md](wilson_compatibility_independent_review.md) | B10 structural identity with the same physical partition, every source coefficient, contacts, sectors and existing subtractions |
| Independent review of fixed-chart complete integration | [fixed_chart_operator_independent_review.md](fixed_chart_operator_independent_review.md) | Historical intermediate review: all-degree operator and primary-theorem domain pass on their stated class; those results alone left C11 partial |
| Intermediate remaining-gate and score audit | [remaining_gate_audit.md](remaining_gate_audit.md) | Records 32+1=33 before the intrinsic curved extension; the final two-point C11 review is separate |
| Exact staircase refinement | [staircase_reconstruction.md](staircase_reconstruction.md) | Every compact coarse field; all 81 paths, fine plaquettes, 244 relative links, seams and Haar normalization |
| Complete compact loop reference | [loop_reference_realization.md](loop_reference_realization.md) | Actual all-depth free Hessian, all winding paths, exact initial Wilson action, uniform rooted coefficient sums |
| Independent curved gauge Hessian review | [curved_gauge_hessian_independent_review.md](curved_gauge_hessian_independent_review.md) | Intrinsic small-curvature domain; complete conditional gap, normalization correction, inverse decay and force; stationary and connected-background interfaces remain separate |
| Independent connected inverse and Majorana coefficient review | [connected_inverse_gram_independent_review.md](connected_inverse_gram_independent_review.md) | Actual background-support inverse, absolute logarithm, full Pfaffian, positive square root and all-degree coefficient Gram bound |
| Independent product-integration review | [product_measure_cluster_independent_review.md](product_measure_cluster_independent_review.md) | Complete even coefficient algebra, scalar logarithm, exact Gaussian-ball normalization and joint nonroot forest Haar integration |
| Final curved C11 criterion review | [curved_operator_independent_review.md](curved_operator_independent_review.md) | All three frozen acceptance clauses pass; all-depth intrinsic curved input, actual nonlinear map, every source coefficient and determinant; C11 adds two points, giving 35 |

The full compact marginal estimate, with the independent
[Ruelle and normalization review](../sources/compact_scope_review.md), is

\[
 \mathbb P_{\rm lift}(|u_e|\ge r\text{ on }k\text{ specified links})
 \le B_R^k e^{-k r^2/(768\pi^2g^2)}.
\]

The constant `B_R` is finite and uniform in the volume and the stated
mass/coupling family; its existence comes from the cited marginal
theorem with all inputs checked. It is not presented as a numerically
optimized constant.

The estimate does not provide separation between two response pairs,
and the actual relative conditional density is still sensitive to its
rough exterior. A connected compact-complement expansion, exceptional
coarse backgrounds, and the repeated-action interface therefore remain
open. Those gaps cannot be replaced by the rooted count of bad events.

Finite verification commands:

```bash
python -I -B n1/research/stage35_followup_20261124/compact/verify_relative_collar.py
python -I -B n1/research/stage35_followup_20261124/compact/verify_rough_exterior.py
python -I -B n1/research/stage35_followup_20261124/compact/verify_staircase_reconstruction.py
```

The programs check the exact finite word/geometry and center-sign
identities they state. The analytic normalization and marginal
estimates are proved in the accompanying text.
