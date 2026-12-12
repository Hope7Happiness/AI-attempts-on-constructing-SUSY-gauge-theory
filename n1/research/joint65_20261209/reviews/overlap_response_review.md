# Independent review of the global overlap first-block response

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root/score_audit`, distinct from the proof author `/root/overlap_proof`.
Date: 9 December 2026, Asia/Shanghai.
Input main: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
Decision: accept the joint source bound, global weak Ward estimate and sharpened physical extraction inequality on their stated first-block domain. Award **zero additional milestone credit**.

## Reviewed bytes and independent replay

| Artifact | Git blob | SHA-256 |
|---|---|---|
| `overlap/global_lifted_ward_response.md` | `3220d74d034547590f3970164fdd290cc188f127` | `c155598caa909080127be04a52c41828ad120f62c0f12764dbc8df4ecb1f95fc` |
| `overlap/check_global_lifted_ward_response.py` | `1504a5ad323226f723737602a38923f9abf7724e` | `6a2ac2883cb4d6a2fd59a3ead02f71b6abbda418a9af9029a68d01d81c18d8dc` |
| `overlap/source_manifest.json` | `48ad8a2446f1da87f72285b6493375b45e6c3144` | `a8c7ee026720b79f69ad90c055e4ef9d32b060cee865c87c9c896b9cad0305cb` |

I independently ran, from the repository root,

```text
python3 -I -B n1/research/joint65_20261209/overlap/check_global_lifted_ward_response.py
```

The final command exited with status zero and reported **634 exact assertions**. These include eight immutable source blobs; the complete 48-fine-coordinate and 24-retained-coordinate fixtures; 512 selected even-coefficient identities; 32 direct bordered-Pfaffian comparisons; a saturated physical-zero fixture; both inverse real-part identities; six mixed-determinant expansions; two nonzero four-by-four mixed minors; and eight undivided weak-response sign controls.

During review I requested that the initial rank-at-most-two mixed fixture be replaced by a full-rank rational Cauchy rectangle. Otherwise its four-mixed-slot terms vanished and did not test the new extraction formula. The author made that correction and added the two explicit nonzero-minor checks before this final replay. The analytic proof was unchanged. The matrix fixtures test full spin and color algebra; they do not numerically evaluate an 81-site physical block or the original interacting gauge integral.

The manifest pins the following original input files, all under `n1/research/overlap_adjoint_20261205/`:

| Input | Git blob |
|---|---|
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `donor334-first-lift-review.md` | `d0bd21d8692ef4d1de681883eb755b874efed6f1` |
| `first_lift_local_action.md` | `df0b6e1aa5025dd0c342fb6d0e286055647459f2` |
| `complete_quantum_defect_local_expansion_dec09b.md` | `0e3f0a0128872d03f5139a7c52617dd503ae7d17` |
| `quantum_supplier_obstructions_dec09.md` | `9bfcf9d65077cd135665c92f28f0bc57f4f23918` |
| `conditional_valence_blocking.md` | `4c77bd214c9a6da11759c2fcd14e61f6b4356c71` |
| `ward20_current_and_defect.md` | `b329e53892664337843c780a5750c964309e57af` |

## Analytic findings

**Original first-block domain.** The fine extents are divisible by three; the retained spatial extents are at least two, and the retained temporal extent is even and at least two. The original antiperiodic seam, complete 81-site mean, precision-three normalized kernel and exact Haar fiber are retained. The full admitted fine-field support is integrated, and no additional coarse-field restriction is inserted. The matrix estimates hold on the inherited interval \(0\le m\le1\); the physical weak-response theorem uses the stated massless endpoint. There is no negative-mass or later-step theorem here.

**Imports and new content.** The coercivity \(1/156\), positive lifted Pfaffian, sharp retained Schur bound \(1/2\), and retained-only coefficient bound \((3/2)^j\) are already proved in the pinned first-lift review. They are correctly attributed. The new estimate extends their positive fiber mixture to arbitrary original fine-source rows and all retained/source contacts.

For the original \(G=L_m^{-1}\), both identities

\[
G^\dagger(\operatorname{Re}L_m)G
=G(\operatorname{Re}L_m)G^\dagger
=\operatorname{Re}G
\]

hold without a commutation assumption. Since \(\operatorname{Re}L_m\ge Q^\dagger Q\) and \(\|G\|\le156\), the two mixed maps have norm at most \(\sqrt{156}\). The complete positive-exponent source matrix therefore has block bounds \(3/2,\sqrt{468},156\), with the transpose and source ordering in equation (6). Both \(159\) minus and \(159\) plus the two-by-two real majorant are positive definite; their determinants are \(9/2\) and \(100179/2\). This proves the joint norm bound \(159\).

The Pfaffian row bound follows from orthonormal row factorization, Pfaffian congruence and the row Gram determinant inequality. It has no pairing factorial. This factorization proves an inequality for the complete polynomial; it changes neither the field algebra nor the integral. Positive lifted fiber averaging preserves the bound, while an empty weighted fiber contributes zero before any division. The full polynomial on fine physical null-Pfaffian strata is retained. The weighted exterior bounds follow by summing all elementary symmetric row products. Their total row weight must remain bounded to obtain a volume-independent numerical bound; assigning a fixed weight to every microscopic coordinate does not do this.

**Weak response.** The coarse derivative in equation (13) is the original right derivative and is paired with the original right velocity, including the three-link transport. Integration against a smooth scalar test changes the undivided negative coarse divergence to the positive derivative of that test. The fine source variation, the entire derivative of the averaging paths, the retained response and every current term remain. A retained Grassmann derivative extracts the coefficient with one extra retained label with its exact sign; no factorial arises.

The full fine collar density is smoothly extended by zero before Haar integration. Hence the weak identity is legitimate across the coarse support boundary and at empty fibers without dividing by a vanishing conditional density. It controls the coarse response against one actual coarse gauge derivative of the test. It does not control the pointwise logarithmic derivative, and cannot directly replace the different locality norm in the earlier strict-domain insertion theorem. The explicit finite-word sums, actual source-row derivative norms and response-index sums still carry the costs of the chosen sources.

**Physical extraction.** I checked the sharpening in equations (20)–(21) independently. If \(2l\) retained slots pair with \(2l\) fine-source slots, grouping all their cross pairings gives the determinant of that mixed submatrix, with no further \((2l)!\). The two unmixed Pfaffians and the mixed determinant have bounds

\[
(3/2)^{6V_c-l},\qquad
156^{r-l},\qquad
468^l\prod_{\text{mixed fine rows}}\|F_i\|.
\]

Since \(468/[(3/2)156]=2\), choosing the slots gives exactly

\[
(3/2)^{6V_c}156^r
\sum_{l=0}^{r}\binom{2r}{2l}\binom{12V_c}{2l}2^l
\prod_{i=1}^{2r}\|F_i\|.
\]

The zero convention for a binomial coefficient handles \(2l>12V_c\). Gauge-dependent row norms may be taken outside the complete Haar integral by their displayed suprema. Multiplication by the original kernel factor \(3^{-6V_c}\) leaves precisely the physical normalization cost

\[
\frac{2^{-6V_c}\displaystyle\int dU\,
\prod_pW_\beta(U_p)\operatorname{Pf}(C_f(D+Q^\dagger Q))}
{Z_{\beta,0}}.
\]

This improves the avoidable \(159^{6V_c}\) extraction cost, but the displayed ratio is not bounded uniformly here. The corresponding mass-one ratio equals one because the lifted Pfaffian gains exactly \(2^{6V_c}\). The unintegrated scalar alone instead differs from the physical mass-one partition by \((2/3)^{6V_c}\), so identifying that scalar with the physical vacuum would be incorrect. The final proof keeps both distinctions explicit.

## Unchanged acceptance clauses

The input catalog, Git blob `0bbdcf6a7fb75e497e60e1c6a4f8b2ddd5a3ead4`, makes all three affected overlap milestones partial. Each full-credit clause remains an independent requirement:

| Gate and clause | Assessment after this proof |
|---|---|
| C14.1: physical-resolution infrared/source integrability for the observables and blocking norm. | Complete source coefficients are bounded in lifted-scalar units, with exact physical conversion. The massless partition ratio, physical row dilations and required physical norm are uncontrolled. |
| C14.2: retain near-zero quartets and topological saturation using valid weighted coefficients or a low-moment criterion. | Saturation is retained and no raw physical inverse is used. This is structurally compatible with the clause; it does not by itself supply its physical integrability estimate. |
| C14.3: control the near-zero expectation ratio and separated profile factor, or prove a replacement normalization mechanism. | The new full-source route exposes one exact lifted-to-physical ratio. Its required cutoff-uniform bound is not proved, so the replacement mechanism is incomplete. |
| C15.1: combine small-field integration, its complement, massless sources and extraction for the same actual regulator. | The weak response covers every weighted coarse fiber. Its gauge norm is weaker than the existing connected/local norm, and its physical normalization remains separate. No single complete quantitative step follows yet. |
| C15.2: every output parameter and interaction meets next-step input hypotheses with explicit constants. | No generated-output, source-radius or later-step induction estimate is established. |
| C15.3: preserve declared source normalization, gauge covariance and axial/breaking law in that same step. | Exact source and Ward transport are preserved, as in the imported block. The physical quantitative step and its normalization have not been closed. |
| E08.1: complete quantum defect has a local expansion with uniform remainder on the actual fluctuating measure and actual channel basis. | There is a global weak bound, not a local expansion with the required physical remainder. The earlier strict-domain expansion and this weaker bound need an additional compatible estimate. |
| E08.2: relevant, marginal, equation and coincident-source terms use one common local coefficient choice. | All raw contacts remain, but no common physical renormalized coefficient construction is supplied. |
| E08.3: a direct nonperturbative proof may replace the expansion only if it yields the same local renormalized defect and remainder. | The direct weak estimate proves neither the physical local renormalized remainder nor its suppression. |

The original source factors \(a^{-7/2}/g\) for the current and \(a^{-9/2}/g\) for the defect are still explicit. There is no physical defect-vanishing theorem, critical-trajectory construction, all-depth source bound or current normalization theorem. The undivided Ward law is imported E06 evidence, not a second award. C14, C15 and E08 remain partial; E09, E11 and E16 remain open. No ledger, route score, grade or acceptance criterion should change on this packet.

Signed: **ChatGPT GPT-6 Astra Pro /root/score_audit**, independent analytic and exact-replay reviewer, 9 December 2026.
