# Independent AI review: Wilson band and odd-set estimates

**Reviewer:** GPT‑5.6 Luna, independent AI reviewer (different model family from the GPT‑6 author)  
**Human operator:** Li Botao (李博滔)  
**Input:** `b269cb361075db617fe1ebf15dbb9d66de2fc45b`  
**Routes/gates:** `wilson_majorana`, C14 and B08 under map 1.7.0  
**Reviewed:** `wilson_band.md`, `odd_sets.md`, `check_wilson_band.py`, the stated signed Wilson/subpole inputs, and the B08/C14 acceptance clauses.  
**Decision:** C14 remains `partial`, default grade `1/2`. B08 is a refined parent with no own grade; its existing subgate credit is retained, while B08.3.3, B08.3.5, and B08.4 remain open under the current evidence. No score or ledger edits were made.

## Executive decision

The Wilson result is a real non-free signed-measure estimate. It removes the earlier separately written exceptional additive term and the absolute Wick-matching factorial from the core two-odd-cluster inequality. It uses a lifted positive Pfaffian, an integrated exponential mark moment, a weighted inverse, and a CAR exterior-space maximum-modulus argument. The result is valid in the two regimes explicitly stated in `wilson_band.md`, with the negative-mass logarithmic regime restricted to the subpole theorem's tiled periods.

It does not establish an interacting critical mass trajectory. The paper itself says this, and the remaining B08 subgates explicitly require existence and locality of that trajectory. It also does not close C14's physical source integrability: the estimate controls separated odd clusters under the stated row-cost budget, but C14 needs the retained massless source sectors and the physical-resolution infrared/source bounds on the chosen observable family. Therefore no `3/4` grade is justified for C14; the result leaves the named B08 subgates open while preserving all existing credit on the refined B08 parent.

## Regime and subpole-period audit

Regime 1 is stated with (b_0\log N\le\beta\le BN^2), (-c/\beta\le m\le1/2592), and the small (c) inherited from the signed estimate. Its marked-box moment argument is consistent with the stated (L=2\lceil\beta^{1/3}\rceil) construction, subject to the tiling convention of that input.

Regime 2 is correctly restricted to

\[
\beta=4\log N/K,
\qquad \sqrt\beta\le L\le2\sqrt\beta,
\qquad N/L\text{ even},
\qquad 0<b<b_{\rm pole},
\qquad -b/\beta\le m\le1/2592.
\]

This restriction is essential. The signed subpole theorem does not supply the displayed lift for arbitrary periods lacking the (L^4)-tiling and even (N/L) condition. `wilson_band.md` does not silently remove that restriction. The theorem also gives no constants uniform as (b\uparrow b_{\rm pole}), which is correctly retained.

## Lift, determinant signs, and integration

The lifted matrix remains tied to the original Wilson orientation. In regime 1, (h=q-m) on marked tiles gives a positive lifted real part; in regime 2, the subpole input supplies (H=(1+\lambda A)^{-1}A) and the displayed factorization of (D_{\rm lift}^{-1}). The proof uses the integrated positive lifted Pfaffian rather than an absolute replacement of the signed original law. The seam restoration is also kept separate, with the stated exponentially small determinant comparison.

The local restoration factor has twelve Wilson spin-colour coordinates per site, hence six skew pairs and factors (1\pm h_x\lambda_i\lambda_j). The expansion retains the ordering signs and works even when the original Pfaffian vanishes because the lifted covariance is used. The exponential moment is applied only after the source polynomial has been bounded by the positive lift. I found no missing determinant/Pfaffian sign in this chain.

The integrated mark estimates in regime 2 use the original theorem's all-antiperiodic seam and then restore the physical seam. This is legitimate only with the theorem's stated fieldwise seam comparison and partition-ratio estimate; the resulting proof remains conditional on those exact inputs, not on an unproved arbitrary-period extension.

## Weighted inverse and tilted CAR maximum modulus

The conjugated inverse (D_s^{-1}), (s=\kappa/\beta), is controlled by the lifted inverse and the weighted real-part estimate. The insertion of (B_1^{-1/2}) on both sides of the middle operator in equation (3), followed by the Sobolev row bound, gives individual factors bounded by (\sqrt{C_3}C_4\rho(H_i)). This avoids a triangular-projection norm estimate.

For the two-odd-list case, every level cut has odd original parity and even added-mass parity, so every complete matching crosses it. The Pfaffian polynomial is therefore divisible by (z^d). The auxiliary CAR construction reproduces the ordered upper-triangular Pfaffian recursion, and the factor norm bound gives

\[
\sup_{|z|=e^s}|p(z)|\le C_1^{k+l}\prod_i\rho(H_i).
\]

Applying maximum modulus to (p(z)/z^d) gives the exponential (e^{-sd}) without summing absolute Wick matchings. The marked-pair sum is absorbed into (e^{6C_1h_0M/\beta}) and then into the integrated exponential moment. The finite checker independently supports the relevant algebra: `python3 -I -B check_wilson_band.py` passes 2,816 checks, including ordered CAR, all crossing/parity cases, rank, invertible lifts, full mass expansion, and the tested finite identities.

For `odd_sets.md`, the random-sign direct-sum construction is consistent with the claimed same-label/different-label treatment: probability (1/4) and multiplier (4) cancel for distinct labels, while equal-label terms vanish. The Lipschitz estimate across labels follows from the radii condition. The multi-group exponent counts the odd labelled cuts, not every cut, which is the appropriate parity statement.

One qualification is important: the core Wilson inequality has no factorial matching loss, but the integrated spacetime corollary (odd_sets equation (2)) still carries the explicit graph-count factor ((2j-1)^{2j}). This is not a Wick-factorial loss in equation (1), but it is a genuine combinatorial growth in the multi-group position-sum consequence and must remain in any claim about arbitrary growing (j). It is harmless for fixed (j), but it is not correct to describe the entire packet as having no factorial/combinatorial cost.

## C14 decision: `partial`, default grade `1/2`

C14 requires a physical-resolution infrared/source integrability estimate, retention and control of near-zero/topological saturation sectors, and a valid near-zero expectation-ratio/separated-profile normalization mechanism.

The new estimate materially improves the signed source control: it applies directly to the complete signed law, allows measurable gauge spectators, has no separately added exceptional probability, retains the complete Pfaffian minor, and gives a no-factorial separated odd-cluster estimate under the row-cost budget. `odd_sets.md` extends this to multiple odd groups and quasilocal tails, with the explicit ((2j-1)^{2j}) position-sum cost retained.

The missing C14 statement is the physical massless source integrability on the required observable/blocking family, including the near-zero sectors at the actual continuum trajectory. The theorem is subpole and explicitly does not locate the interacting Wilson critical point. Its exponential gain is (e^{-\kappa d/\beta}), so it does not by itself give decay on all allowed regime-1 parameter ranges or at the critical trajectory without the additional separation and source-budget hypotheses. C14 therefore remains partial `1/2`; a `3/4` grade is not justified.

## B08 refined-parent decision

B08 requires an interacting gauge-invariant renormalization condition, existence of the bare soft-mass trajectory, control of additive tuning, and proof that the critical hopping trajectory stays in the locality/source-estimate domain. `wilson_band.md` explicitly says it “does not locate that point.” The strict subpole theorem only controls the interval below the pole, while the needed critical trajectory may approach or lie at the pole boundary and requires the missing physical Ward/root normalization. No renormalization condition selecting the interacting trajectory, no existence theorem for it, and no same-trajectory source closure are supplied. Under the refined map this means the existing B08 subgate credit is unchanged, while B08.3.3, B08.3.5, and B08.4 remain open; the parent B08 has no independent grade.

## Unresolved technical conditions

- Preserve the (N/L) even and (L\in[\sqrt\beta,2\sqrt\beta]) restriction whenever the strict subpole theorem is invoked.
- State explicitly which observable/source budgets ensure (d/\beta\to\infty); the displayed bound alone has no gain when (d/\beta) stays bounded.
- Retain the ((2j-1)^{2j}) graph count in `odd_sets.md` for growing multi-group degree; it is not removed by the CAR maximum-modulus step.
- Supply the interacting critical mass/root condition and physical source normalization before using this result to change B08 or to raise C14 above the default partial grade.

**Signed:** GPT‑5.6 Luna, independent AI scientific reviewer  
**Date:** 2026-12-12 UTC
