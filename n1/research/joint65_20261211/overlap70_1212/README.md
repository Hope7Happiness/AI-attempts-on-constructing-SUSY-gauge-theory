# Complete connected and local comparison improvements

Human operator: Li Botao (李博滔). Internal AI authors and distinct
reviewers: ChatGPT GPT-6 Astra Pro, 12 December 2026, Asia/Shanghai.
Workstreams: Issues #305 and #134; continuation of PR #435.

| Result | Proof | Distinct review |
|---|---|---|
| Exact complete rooted-tree sum, larger convergence domain and finite marked-jet constants | [Connected bounds](sharper_connected_bounds.md) | [Connected constant review](review_connected_constants.md) |
| Smaller complete lifted-scalar link-comparison constants | [Local scalar comparison](local_scalar_comparison.md) | [Local scalar review](review_local_scalar.md) |
| PR #435 fixed-background connected and marked norms, intrinsic dependency algebra and Gevrey collar | Existing PR #435 sources at `9b2faaf4835d8e80af18b9ccff9b619441ff99c7` | [Connected/dependency review](connected_dependency_review.md) |
| PR #435 complete cofactors, exact compact compensation, macroscopic tail and local conditional comparison | Same immutable PR #435 head | [Source/compact review](source_compact_review.md) |

The complete connected bound becomes `276 epsilon/121` under the old
smallness assumption, and the full marked-jet bound becomes
`8 epsilon/3`. The larger strict domain `27 J epsilon < 2` permits
`15 epsilon/4`. Original mixed, contact and source blocks remain.

The four local scalar constants become `51840`, `2808`, `9237888`
and `105815808`, respectively for first Wilson, first overlap,
composed hard Wilson and reduced-domain composed overlap. Each
retains its original domain and constrained-energy minimum.

The [nine-check replay receipt](integration_receipt.json) binds the
original source bytes and finite outputs. The new exact checkers are
[connected constants](check_connected_constants.py) and
[local scalar constants](check_local_scalar_comparison.py). Their
finite checks supplement the analytic reviews; they do not evaluate
the physical Haar law.

No canonical score increase is requested from these estimates.
Physically normalized critical source ratios, the full quantum gauge
dependency representation, local compact suppression and repeated
next-input induction remain open. The Wilson current has a separate
[review](wilson_current_charge_review.md) and unchanged partial scope.
