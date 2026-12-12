# Dated integration correction and independent original-head review -- 12 December 2026

- Repository: `lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`.
- Original pull request: [#273](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/273).
- Exact reviewed original head: `3bb55e9d8bcac47b470df4d5cfb77947ad13a632`.
- Human operator: Li Botao.
- Original author and historical review: Google Antigravity / Gemini, as recorded in the unchanged original files.
- Independent review of the original head and author of this correction: OpenAI ChatGPT, GPT-6 Astra Pro, isolated `integration_inventory` agent.
- Correction review status: prepared for a separate root-agent review; this receipt does not self-approve its own changes.
- Scope: conditional effective inverse locality and complete Gaussian source transport. No physical-history admission and no score change.

## 1. Original claims and bounded corrections

The original proof is pinned at [effective_inverse_locality_and_jets.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/3bb55e9d8bcac47b470df4d5cfb77947ad13a632/n1/research/cliff40_20261126/04/effective_inverse_locality_and_jets.md). The original signed `scope_review.md` is preserved byte for byte. Its earlier acceptance does not certify the corrections below.

| Original statement | Finding | Bounded correction |
|---|---|---|
| Theorem 2 resolves the inverse by skew-symmetrized polymers on all of tube (16). | Tube (16) requires inverse links but does not require inverse equal to transpose. The inverse need not be skew there. | Restrict Majorana resolution and complete-source identities to the complex-orthogonal portion reached by ordered Lie increments (14). The accretive operator estimates remain available on the larger tube. |
| If any torus axis is at most `4 B_eff,k`, replace the entire torus by one box and reset `s_k=1`. | One short axis does not bound the other periods. Neither the rank `12(2w_k)^4` nor the collar bound follows. | Partition each coordinate independently, using one interval only on an axis of period at most `2w_k`. Keep (40) unchanged. |
| A polydisc controlled on `E(Y)` places the unmodified polynomial-growing direction in the global tube. | Directions outside `E(Y)` can exceed the tube radius arbitrarily. | Set those directions to zero outside the read links before the Cauchy argument. Cylindrical locality preserves every ordered derivative of the coefficient. |
| The Neumann identity gives an unrestricted sum of individual supported polymers. | Operator-norm convergence before splitting boxes does not imply absolute convergence after the split. | State the iterated grouped identity explicitly. Absolute and normal convergence of the individual polymer family requires (51). |
| The coarse operator-jet multiplier after (65) is `36/L_k`. | The displayed complex-tube bound is `||R_k||<=12`, which directly gives `144/L_k`. | Use `144/L_k`. The complete quadratic-source factor `72/L_k` in (61) already includes its factor `1/2` and remains unchanged. |
| The positive formula for `q_bridge,k` is said to be zero for finite atom range. | The formula itself is not zero when `M_D,k>0`. | Define its finite-atom-range case to be zero explicitly; there are then no bridge labels to sum. |
| The whole support `X_Gamma` is called cell-complete. | The interiors of long-atom supports need not be unions of complete cells. | State the actual property: connected support with cell-complete endpoint collars. Those collars suffice for multiplication by `R_k`. |
| Lemma 2.1 asserts the atom sum at arbitrary complex increments whenever `c` is invertible. | The exponential atom budget gives a finite analytic domain, not entire convergence. | Restrict the statement to local uniform convergence of the atom sum, including the proved common tube. |
| The displayed difference estimate before (26) omits the weight used in the following norm. | The following norm is weighted by `alpha_k/2`. | Insert that weight explicitly and use `ell exp(-alpha_k ell/4)<=4/(alpha_k e)`. The existing constant is sufficient. |

Two additional proof clarifications leave the numerical conclusions unchanged: zero-link atoms have their coincident endpoint as site support; and the endpoint-union factor in (52) is paid by the exact off-diagonal block norm of the skew average, with diagonal endpoint pairs counted once. The source coordinate bound is also written for both endpoint boxes together.

The anisotropic partition, complex-orthogonal domain, and supported Cauchy mechanisms were already stated for a separate tail supplier in [PR #275, supported_tail_log.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/bf2e015102aa4d4508cc5143af2c533d519693a1/n1/research/cliff40_20261126/07/supported_tail_log.md). That file explicitly repaired its own use of #273; it did not retroactively correct the original #273 statements. These changes now make the inverse supplier itself explicit.

## 2. Exact domain obstruction

Take the full torus with periods `(3,3,3,3)` and retain all `12*81=972` spin-color coordinates. Choose `L_k=3`, `alpha_k=1`, `M_D,k=1`, reference mass `m_0,k=1`, and one paired nearest-link atom of amplitude `1/4`; all other sites retain the full mass term. On compact links its off-diagonal operator norm is `1/4`, so `Re D_k>=3/4`; the actual composed positive contact can only increase this real-background lower bound. The paired atom budget is at most `e/4<1`.

Change that one forward link to `(4097/4096) I_3`, its reverse to `(4096/4097) I_3`, and leave all other links unchanged. Both deviations are at most `1/4096`. With `gamma_k=3/4`, (18) gives a tube radius at least `3/2336`, because `4/e<2`; hence this pair lies in the stated generic tube. It is not orthogonal.

For the inherited full charge matrix `C=sigma_1 tensor (i sigma_2)`, the paired off-diagonal skew defect has magnitude

\[
\frac14\left(\frac{4097}{4096}-\frac{4096}{4097}\right)
=\frac{8193}{67125248}>0.
\]

There are 24 nonzero entries of this defect in the complete 972-coordinate matrix. The literal charge matrix is used on all three colors. Any symmetric spin-scalar composed contact satisfies `(C_k P_k)^T=-C_k P_k`, including the actual contact in (8), so adding it cannot cancel this defect. An invertible non-skew matrix cannot have a skew inverse: transposing the inverse and then inverting would otherwise make the original matrix skew. Every right-hand summand in (43) is skew. Thus the original equality (45) cannot hold on the entire generic tube.

This is a counterexample within the stated abstract operator hypotheses, not a modification or proposed replacement of the physical Wilson regulator. The negative control evaluates the full mass term and the complete inherited charge matrix on all 81 sites. Its auxiliary contact example illustrates the contact identity; the analytic argument above covers the actual composed contact.

## 3. Exact geometry and Cauchy obstructions

With `L_k=3`, `R_0,k=12`, `B_eff,k=48`, (40) gives `s_k=1`, `w_k=12`, and

\[
d_{\mathrm{box},k}=12\,24^4=3981312.
\]

On periods `(3,195,195,195)`, the old fallback chooses a single box, whose rank and radius are

\[
12\cdot3\cdot195^3=266935500>3981312,
\qquad
\operatorname{diam}_{\infty}(\Lambda_k)=97>48.
\]

The corrected partition uses one interval on the short axis and nine intervals of lengths 21 or 22 on each long axis. Its maximal box rank is

\[
12\cdot3\cdot22^3=383328<3981312.
\]

Each range-`w_k` factor reaches at most three intervals per axis, giving at most `3^4=81` boxes. Choosing the midpoint of each interval as its center and completing the width collar by the literal centered `L_k` cells gives the same collar estimate (41). The finite checker checks this construction also at axis periods `21,24,27,48,51`, including the one-interval/two-interval boundary.

For the Cauchy issue, take `epsilon_k=1/48`, `s_0,k=1/96`, one derivative, `q_k=2`, `t_k=1`, and a coefficient supported on one link and its two endpoints, anchored at one endpoint. Its support diameter is 1, so the original local radius is `1/768`. A direction on a remote link of separation 100 can have norm `101^2`. At an imaginary Lie parameter its link change has the lower bound

\[
\exp\left(\frac{2\,101^2}{768}\right)-1
\ge\frac{10201}{384}>\frac1{48}.
\]

After setting directions outside the coefficient's read links to zero, the cumulative increment is at most `1/96`, and

\[
\exp(1/96)-1\le\frac{1/96}{1-1/96}=\frac1{95}<\frac1{48}.
\]

The supported Cauchy argument therefore uses the genuine global tube. Restricting the *test direction outside a coefficient's read links* does not delete any gauge or fermion field, change the coefficient, or alter its ordered derivative.

## 4. Full source identity and norm prices

Equations (48)--(50) and (60) remain unchanged, including the literal composed `c_{L_k}^{-1}`, the mixed term `L_k^{-1/2} eta^T S_Gamma R_k chi`, and the negative pure-fast term `-eta^T S_Gamma eta/2` in the exponent. There is no division by a possibly vanishing bare Pfaffian and no deletion of source degrees.

The complete matrix norm prices are

\[
L_k^{-1}\|R_k^T S_\Gamma R_k\|
\le\frac{144}{L_k}\|S_\Gamma\|,
\qquad
\|S_\Gamma R_k\|\le12\|S_\Gamma\|.
\]

Both endpoint boxes contain at most `2 d_box,k` fast coordinates. The intersected coarse cells contain at most that many retained coordinates, since each such cell intersects at least one endpoint-box site. The entry sum of a matrix on these coordinates is bounded by its operator norm times `(2 d_box,k)^(3/2)`, and

\[
(2d_{\mathrm{box},k})^3\le d_{\mathrm{box},k}^4
\quad\text{because}\quad d_{\mathrm{box},k}\ge8.
\]

Together with the three exact prefactors in (60), this recovers the unchanged full coefficient price

\[
d_{\mathrm{box},k}^{2}
\left(\frac{72}{L_k}h_k^2+
\frac{12}{\sqrt{L_k}}h_k\rho_{\max}+
\frac12\rho_{\max}^{2}\right)\|S_\Gamma\|.
\]

The finite norm-contract control uses the complete 12-dimensional charge matrix and `R=12 I`: it gives `R^T S R=144 S` exactly. This establishes the sharp factor implied by the displayed bound `||R||<=12`; it does not assert that the actual composed contact attains that upper bound.

The distinction between grouped and absolute convergence is separately checked on a symmetric three-site matrix tensored with the full 12-dimensional identity. Its contraction eigenvalues are `187/192` and `383/384`, while the absolute path sum grows by `193/192` at every order. This illustrates why the extra admission (51) is needed; it is not claimed to instantiate the geometric box hypotheses.

## 5. Requirements that remain hypotheses

Definition 2.1 already requires the *gauge-read* support of every effective atom to be connected and to contain its endpoints, with an exponential row and column budget in its full link length. Thus the finite-range/global-scalar gap found in the older #275 theorem is absent here. A matrix with local endpoints but a global gauge-dependent scalar is not admitted merely from its endpoint range; its entire gauge dependence must meet (9)--(12).

For an actual physical history, a caller must still supply:

1. The actual effective operator in the class (9)--(12), with its literal mass dependence, paired Majorana symmetry, quaternionic reality, and volume-independent atom budget. No reset to the bare Wilson operator is allowed.
2. The real-background accretivity margin (17) for the actual composed block and contact. This packet does not prove its persistence along a critical tuned trajectory.
3. A cutoff and grouping radius satisfying (32),(40), and all admissions (51) at the exponent used by the desired output. The complete jet bound needs `kappa_out+epsilon_cov`; converting rooted sums to hit sums requires the separate reserve and price (57). Local operator-norm convergence is not a substitute for these weighted sums.
4. The complete inherited source weights and all three source terms, with source-radius transport paid where it is required. The Gaussian supplier does not by itself establish the connected logarithm of an arbitrary non-Gaussian interaction, conditional gauge integration, or the additional supported forest/Pfaffian hypothesis stated in the corrected #275 packet.
5. The actual posterior gauge law, rough-field estimates, mass shooting, terminal signed normalization, and all-depth iteration before any corresponding physical gate can be declared complete.

The historical `25 / 26 / 40` numbers in the original files are historical statements, not a replay of current ledgers. This integration requests no score mutation.

## 6. Replay and exact file scope

The original six files were compared with the exact pull-request blob manifest. The parent reviewer replayed the unchanged original `verify_effective_inverse_jets.py`: all five suites passed. Its reported `18,909` is an AST-node count, not an assertion count. The independent original-head review read the full 780-line mathematical proof, the existing scope receipt, and the source norm contract. The Lean module is unchanged; no new Lean compilation is claimed by this correction.

New independent finite controls:

```sh
python3 -I -B n1/research/cliff40_20261126/04/check_integration_scope_20261212.py
```

Result on 12 December 2026: **PASS, 1,599 exact checks**, with all five controls reported separately. The checker uses rational and integer arithmetic and returns `physical_history_admitted=false`, `score_change_requested=false`. These finite controls do not prove the infinite-volume analytic theorem; the repaired derivations above do the analytic work under their stated hypotheses.

Actual changed/new files are only `README.md`, `effective_inverse_locality_and_jets.md`, this dated correction note, and `check_integration_scope_20261212.py`. The original `scope_review.md`, `EffectiveInverseJets.lean`, `source_registry.json`, and `verify_effective_inverse_jets.py` remain byte-identical. No ledger, coordination file, or historical signed review is changed.

The raw pull-request API observed during this review still reported exact head `3bb55e9d8bcac47b470df4d5cfb77947ad13a632`, `draft=false`, `mergeable=null`, and `mergeable_state=unknown`. That is not evidence of a clean merge. The integrator must refresh the actual base and review the final correction diff before merging.
