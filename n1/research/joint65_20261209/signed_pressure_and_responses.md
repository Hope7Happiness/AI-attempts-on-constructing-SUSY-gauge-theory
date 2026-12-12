# Signed Wilson pressure and complete overlap source responses

Human operator: Li Botao. Date: 9 December 2026, Asia/Shanghai.
Research input: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
Input Git tree: `29268b3a95a1b8de6f4e2430ae278e1ed1650144`.
Existing tasks: [E07-wilson, Issue 16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
[November source/pressure, Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
and [adjoint overlap, Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Their live ownership records were read; Li Botao remains the human operator.
This is a bounded companion in the directory named above; it changes no task ownership.

The requested goal is **65 on each active route**. The unchanged canonical
assessment is Wilson–Majorana **57.58** and adjoint overlap **55.90**.
This packet supplies new mathematical estimates, but does not satisfy a new
whole acceptance gate or justify changing its existing default partial grade.
The remaining score deficits are exactly **7.42** and **9.10**.
No criterion, weight, status, grade, ledger, or assessment file is changed.

## 1. Original signed Wilson pressure, including negative bare mass

The [negative-mass pressure theorem](wilson/negative_mass_pressure.md)
proves, in the original normalization and spatially periodic spin prescription,

\[
\left|p_{N_t,L}(\beta,m)-p_{N_t}(\beta,m)\right|
\le \frac{144/(m+1)+36\beta}{L},
\qquad
m>-1,\quad \beta\ge0,
\]

for even temporal period at least two and every integer spatial side at least three.
Its constant is uniform in the temporal period. At fixed bare parameters,
the joint infinite-spatial-volume and zero-temperature pressure exists.

The proof keeps the signed fine Pfaffian. Spatial spin-seam changes cost only
a quantified boundary term. In the auxiliary all-antiperiodic spin structure,
each affected plaquette can be represented as a spatial insertion in an uncut
perpendicular positive-transfer direction. Cutting and then reclosing each
slab periodically allows this argument to be repeated in every spatial direction.
The final bound returns to the original spatially periodic theory.

Throughout the original mass window and running coupling,

\[
|m_N|\le\frac1{2592},\qquad \beta_N=4\log N,
\]

the same statement gives

\[
\left|p_{N_t,N}(4\log N,m_N)-p_{N_t}(4\log N,m_N)\right|
\le \frac{373248/2591+144\log N}{N}.
\]

This estimates the boundary error on every such mass family; it neither
selects the critical mass nor proves convergence of the varying bulk density.

The precursor [exact source-metric improvement](wilson/spatial_pressure_constant.md)
bounds a complete spatial hopping insertion by \(12/(m+1)\), in place of
the previous \(192(m+7)\). At zero bare mass the fermionic constant improves
from 1344 to 12, by the exact factor 112. That same complete source bound
pays every spin-seam deformation in the new signed-pressure theorem.

## 2. Full Wilson defect: strong-norm obstruction and exact weak cancellation

The [complete defect calculation](wilson/low_energy_full_defect.md)
uses the actual \(g_N^2=1/\log N\) and every period divisible by twelve,
at least thirty-six. Its fundamental plaquettes approach the identity
and its original neutral thermal Wilson singular energy tends to zero,
while the canonically normalized complete breaking has squared norm
tending to \(9/8\). Its squared ratio to the complete current norm tends
to \(9/4\). Small plaquettes and a low Dirac singular value therefore
cannot alone supply the proposed gauge-uniform current-relative estimate.

The same note calculates four exact cyclic primitives. In the original
physical dilation, the full deterministic smooth-test pairing is bounded by

\[
\frac{\ell^4 a}{8}\|\partial_1^4\xi\|_\infty.
\]

Thus the same family has a vanishing physical-test pairing. The norm
obstruction does not disprove a distributional Ward limit. The note also
retains the complete force/cubic Haar cancellation and every differentiated
spectator. The original physical source-weighted signed estimate is still open.

## 3. All-fiber overlap source bounds and the global coarse Ward response

The [overlap proof](overlap/global_lifted_ward_response.md) bounds the full
first-block Gaussian matrix, including every retained coordinate and every
original fine-source slot, by **159**. The bound is uniform on the complete
admitted domain, including physical zero modes and coarse support boundaries.
Every source degree and all mixed contacts are retained.

The exact undivided Ward identity is then bounded against smooth coarse-link
tests. Coarse gauge derivatives act on those tests. This gives a global weak
response estimate without assuming a bounded logarithmic force at a vanishing
coarse density.

After the complete retained Berezin integral, the sharper source estimate is
equation (21) of that proof. For fixed original source degree, its combinatorial
cost is an explicit polynomial in the retained coordinate count. The remaining
extensive factor is precisely

\[
\frac{
2^{-6V_c}\displaystyle\int dU\,
\prod_pW_\beta(U_p)\,
\operatorname{Pf}\!\left(C_f(D+Q^\dagger Q)\right)}
{Z_{\beta,0}}.
\]

This is an actual original-normalized inequality, including saturated physical
zero sectors. The displayed ratio has not been bounded uniformly in physical
cutoff units. Its mass-one counterpart is exactly one; that identity is not
substituted for the massless target.

## Reproduction and separate review

Run from the repository root:

```sh
python3 -I -B n1/research/joint65_20261209/wilson/check_spatial_pressure_constant.py
python3 -I -B n1/research/joint65_20261209/wilson/check_low_energy_full_defect.py
python3 -I -B n1/research/joint65_20261209/wilson/check_negative_mass_pressure.py
python3 -I -B n1/research/joint65_20261209/overlap/check_global_lifted_ward_response.py
```

The adjacent receipts and [integration record](integration_receipt.json)
state the commands actually run, exact assertion counts and immutable source
hashes. Finite checks verify their specified algebra, complete matrix fixtures,
orientations and boundary counts. The volume-uniform statements are written
analytic proofs evaluated by separately tasked internal AI reviewers.

- [Complete source-metric pressure review](reviews/pressure_review.md).
- [Full Wilson defect review](reviews/wilson_defect_review.md).
- [Negative-mass pressure review](reviews/negative_pressure_review.md).
- [Negative-mass cross-review](reviews/negative_pressure_cross_review.md).
- [Overlap source and Ward-response review](reviews/overlap_response_review.md).

The current QCD donor pressure declaration was also read at
[53f81cafe, Pressure/Runs.lean](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean),
Git blob b12a6b350499b95c4c2f7d7b79d8650ce16da347. Its actual analytic upper,
nonvanishing scalar and common lower-budget hypotheses remain distinct from
the real-pressure estimate proved here. No new donor formal build is claimed.

## Attribution and next estimate

Wilson signed-pressure construction: ChatGPT GPT-6 Astra Pro /root and
/root/wilson_proof. Canonical pressure constant: /root.
Complete Wilson defect: /root/wilson_proof.
Overlap source and weak Ward response: /root/overlap_proof.
Separate scope and analytic reviews: /root/score_audit, with an additional
negative-pressure review by /root/overlap_proof.
Root independently inspected the calculations and replayed the final programs.
These are internal AI reviews, not external human refereeing or formal verification.

C18 still needs the prescribed accumulated scalar cancellation and complete
normalized source estimates through the actual scale induction. E07 still
needs the entire physically normalized signed Ward residual on the same tuned
family. The overlap weak response must be connected to the physical source norm,
its displayed partition ratio and the local renormalized defect estimates.
Those missing estimates continue to block the requested two scores of 65.
