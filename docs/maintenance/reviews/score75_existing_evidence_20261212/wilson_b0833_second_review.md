# Second scope review: original signed Wilson numerator tail for B08.3.3

12 December 2026, Asia/Shanghai. Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, agent /root/overlap_joint_covariance. This is a distinct internal AI analytic and acceptance review, not external human refereeing. I did not author the candidate proof and did not modify its bytes. The candidate identifies its author as OpenAI Codex; the exact model is not stated.

## Verdict

**Accept the stated absolute numerator error as useful unconditional progress on Wilson B08.3.3. The unchanged graded workflow supports `open → partial` at its default grade 1/2, subject to immutable publication and the ordinary research/scoring separation. It does not support `complete` or any nondefault grade.**

The atomic weight is 4/100 = 1/25. The eligible increment is

\[
\frac1{25}\left(\frac12-0\right)=\frac1{50},
\qquad
\frac{1752}{25}+\frac1{50}=\frac{701}{10}=70.10.
\]

This review does not itself update the ledger. At the inspected main input, Wilson remains 70.08. Main-only credit requires the accepted proof/review evidence in the assessed main; an unmerged source must remain labeled as such until integration.

## Frozen evidence and normalization

The candidate is [the signed thermal floor and full numerator tail](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/ward_center_thermal_floor.md) at original PR #298 head `5b280a7522d09b9f39f7d65ea749d594f52a1c53`, blob `27e3cebade3350c1ed2adcc3332fa256d20f313c`.

The original condition is [the Wilson B08 Ward condition](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/437bce05fdfb2d49052d14d78b1ffa0555028145/n1/research/team_20261124/b08/README.md), blob `9212e1c3d7c4a84b014ac84a0318f58ddcfa21ba`, section 3, equation (3.2). The later [positive-endpoint theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md), blob `0178745115361ae7ba320b086b4eeb1d8d71af35`, states the same relation in equation (2):

\[
P_N=\widehat s_2\widehat\tau_1-\widehat s_1\widehat\tau_2,
\qquad
\frac{P_N}{Z_N^2}=s_2\tau_1-s_1\tau_2.
\]

The candidate's \(P\) is the latter quantity, in the **original signed thermal units**. The cutoff numerator \(P_\Phi\) uses the same \(Z_N^2\), with the same function \(0\le\Phi\le1\) inserted independently into each row integral. No restricted partition divides it. Consequently the accepted bound is the absolute error of the raw numerator divided by the original \(Z_N^2\); it is not a raw-polynomial error bound.

The original physical mass remains \(P_N/\widehat\delta_N\), and its continuum residual remains \(N|P_N/\widehat\delta_N|\). Neither is bounded by the accepted statement without the missing retained-current and denominator information. No extra factor of \(N\) or \(g\) has been absorbed into the numerator.

The [common construction manifest](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json), blob `a220d46f9b2b9331fda57c727d194036b121e7f4`, fixes both sign children to

\[
3\mid N,\quad N\ge36,\quad t=N/3,\quad
g_N^2=\frac1{\log N},\quad\beta=4\log N,\quad
m_N^-=-\frac1{2592}.
\]

It preserves periodic gauge/spatial spin conditions, the temporal antiperiodic spin seam, zero theta, the unfluxed original law, and the existing larger auxiliary upper endpoint. It explicitly prescribes no separate physical output coupling. The candidate covers every one of these cutoffs and the entire original cap \(|m|\le a=1/2592\), including the declared lower endpoint. It makes no change to the auxiliary upper side or to the eventual critical/residual cap.

## Independent analytic check of the accepted result

Here \(V=N^4\), \(a=1/2592\), \(b=4-a\), \(E\) is the full Wilson plaquette deficit, and \(Z_{\rm g}\) is the pure-gauge partition at the identical coupling, boundary conditions and Haar normalization. These are the candidate's symbols and conventions.

### 1. The signed normalization floor

The diagonal factor of the original full thermal Fock density is
\[
\det B_m\,\Gamma(B_m^{-1}),\qquad B_m=(4+m)I-H.
\]
It is surrounded by the same mass-independent pairing factors at both comparison masses.

For \(M>m>-1\), the ratio on each occupation state is the product of \((b_i+m)/(b_i+M)\) over its unoccupied spatial modes. The smallest product uses all \(6N^3\) modes. The common positive transfer congruence preserves the scalar comparison. Eigenvalue min–max followed by the thermal trace gives the \(N\)-fold scalar bound without invoking an invalid operator-order rule for noncommuting powers. Taking \(M\to+\infty\), with the original monic oriented Pfaffian coefficient retained, gives
\[
Z_m\ge
\left[\inf_U\det B_m(U)\right]^N Z_{\rm g}.
\]

For \(m>-1\), the logarithm series about \((4+m)I\) converges because \(\|H\|\le3<4+m\). Every closed spatial walk has positive scalar hopping weight, and its unitary transport has real trace at most the flat value. The negative coefficients of the log series therefore imply
\[
\det B_m(U)\ge\det B_m(I).
\]
The finite spatial periods exceed four. The normalized flat traces of \(H,H^2,H^3,H^4\) are \(0,3/2,0,45/8\). For all later terms,
\[
|\operatorname{tr}H^j|
\le3^{j-4}\operatorname{tr}H^4,\qquad j\ge4.
\]
Using \(1/j\le1/4\) in that tail proves exactly
\[
\frac{\log\det B_m(I)}{6N^3}
\ge
\log b-\frac3{4b^2}
-\frac{45}{32b^4(1-3/b)}.
\]

This is a lower bound for the original signed partition. It does not assume pointwise positivity of the negative-mass Pfaffian or omit any Fock state.

### 2. Positive-mass comparison and the full tail

At \(+a\), the positive Pfaffian \(p_a\) satisfies
\[
p_a(U)\le[(4+a)^2+4]^{3V}.
\]
Indeed the diagonal and eight directed Wilson hopping blocks occupy disjoint site entries. Their squared singular-value average is exactly \((4+a)^2+4\); arithmetic–geometric mean gives the displayed power.

Together with the normalization floor this yields
\[
\frac{p_a(U)Z_{\rm g}}{Z_m}
<
\exp\!\left(\frac{109}{100}V\right).
\]
I checked the numerical constant by rational inequalities. In particular,
\[
\frac{(4+a)^2+4}{b^2}
<
\sum_{j=0}^{3}\frac{(9/40)^j}{j!},
\]
and
\[
3\frac9{40}
+6\left[\frac3{4b^2}
+\frac{45}{32b^4(1-3/b)}\right]
<\frac{109}{100}.
\]

For each axis, let \(E_i\) denote the three plaquette orientations meeting that axis, as in the proof. Every plaquette is counted twice, so \(2E=\sum_iE_i\). Hölder with four equal exponents, followed by the original temporal-convolution estimate **in the pure gauge theory**, gives
\[
\mathbb E_{\rm g}e^{\beta E/3}
\le\prod_i\left(\mathbb E_{\rm g}e^{2\beta E_i/3}\right)^{1/4}
\le3^{9V/2}.
\]
Only the pure gauge law is rotated; the physical Majorana seam is not rotated. Thus
\[
\Pr_{\rm g}(E\ge3V/2)\le3^{9V/2}N^{-2V}.
\]

The full Wilson singular-value comparison is
\[
D_a^\dagger D_a-D_m^\dagger D_m
=(a-m)(2W+a+m)\ge0,\qquad |m|\le a,
\]
with the original nonnegative Wilson Laplacian \(W\). The smallest singular value at \(+a\) is at least \(a\). Therefore every complete two-row cofactor on unit rows has absolute value at most \(p_a/a\), including singular strata of \(D_m\). This is an absolute majorant; the original signed measure is still the law being estimated.

The unrestricted original row is priced with the full Fock ratio
\[
\frac{Z_a}{Z_m}
\le
\left(\frac{1+a}{1-a}\right)^{6V}
=\left(\frac{2593}{2591}\right)^{6V}.
\]

### 3. Complete current rows and the two independent histories

The original clover has operator norm at most one and color-coordinate norm at most two in the fixed \(-i\sigma_a/2\) convention. Each source/sink spin row contains at most six curvature planes with unitary Clifford factors, so its norm is at most twelve. Each of the two original spin traces has sixteen unit-bounded matrix coefficients, the centered difference has absolute weights summing to one, and the spatial sum contains \(N^3\) terms. A common coefficient bound for the full original readings is therefore exactly
\[
16\cdot12\cdot12\cdot N^3=2304N^3.
\]
This includes all clover leaves with their original weights. The mixing current uses only a subset of these six planes and obeys the same upper bound. This is the row calculation in [the original full-row estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/negative_mass_bulk.md), consistent with the [original current convention](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/stage30_20261124/wilson/ward/current_and_ward.md).

Write \(L=2304N^3\), as in the existing review. Each removed row is bounded by
\[
\frac{L}{a}
\exp\!\left[
\left(\frac{109}{100}+\frac92\log3-2\log N\right)V
\right],
\]
and each unrestricted or retained row by
\[
\frac{L}{a}\left(\frac{2593}{2591}\right)^{6V}.
\]
The determinant has two independently integrated products. Expanding each product difference gives two terms, hence exactly four tail-times-unrestricted terms. All original histories are retained in this accounting.

The following strict constants suffice:
\[
\log3<\frac{11}{10},\qquad
\log36>\frac{179}{50},\qquad
6\log(2593/2591)<\frac1{200},
\]
\[
\log[4(L/a)^2]<\frac{V}{100},\qquad N\ge36.
\]
For the last inequality, \(4(2304\cdot2592)^2<2^{48}\) and \(48+6N<N^4/100\). The latter holds at \(36\), and its forward integer increment is positive for every \(N\ge36\). The logarithm bounds were independently checked by rational finite sums for the inverse hyperbolic tangent series with a geometric remainder.

The total exponent is strictly smaller than
\[
\left(
\frac{109}{100}
+\frac92\frac{11}{10}
-2\frac{179}{50}
+\frac1{200}
+\frac1{100}
\right)V
=-\frac{221}{200}V
<-\frac32V\log2.
\]
Consequently,
\[
|P-P_\Phi|<2^{-3N^4/2},
\qquad
|P-P_\Phi|_{N=36}<2^{-2519424}.
\]
The proof is uniform on the whole original mass cap and all required cutoffs. The finite mask checks are not used to substitute for this analytic all-cutoff estimate.

## Comparison with every unchanged acceptance clause

Current acceptance is pinned in [the current ledger](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09/n1/milestones/ledger.json), blob `fd0c8040deacdd6d2a3aec4ee09ef941919d9c8e`.

| B08.3.3 clause | Accepted progress | Still required |
|---|---|---|
| Strictly negative complete original numerator at the lower side, at every required cutoff, with usable margins | An unconditional, explicitly signed-vacuum-normalized absolute complement error on every required cutoff and the exact lower mass | The retained full numerator's strictly negative mean and sufficient margin. Neither the estimate nor sampled signs establishes it. |
| One common nonempty mass interval and one fixed coupling family for both sides | Exact agreement with the existing manifest: fixed \(K_0=1\), every \(3\mid N\ge36\), \(t=N/3\), lower \(-1/2592\), original seam and signed normalization | No new endpoint sign, critical point or small-cap residual follows merely from matching the family. |
| Complete signed gauge/Majorana law, all current terms, all independent integrations | Fulfilled for this error theorem: all spin/color positions, clover terms, kernel strata and both independent row histories are retained | The full law's negative retained mean remains unpaid. No relative-current hypothesis is assumed or declared proved. |
| The same prescribed physical output-coupling constraint, if one is imposed | The actual manifest explicitly imposes no separate output-coupling constraint; the candidate does not introduce another bare-coupling family | No fixed-output-coupling theorem is added. |
| Equivalent full original B08.3 construction may discharge the child | No such alternative construction is claimed | Complete controlled residuals, original regularity and the full physical tuning condition remain open. |

The Wilson route-specific source and boundary clauses are respected for the accepted error. The next unresolved statement is still a signed equilibrium integral on the retained region. Equal-action configurations with opposite local current signs and archived numerical readings cannot replace it.

## Why the default partial status is justified

The [unchanged workflow](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09/n1/milestones/workflow.md) defines partial as useful results with a named missing hypothesis, uniformity, source sector or limit. Here an actual component of the required negative-side proof is paid: the discarded-energy contribution to the complete original numerator is explicitly controlled in the original signed normalization, uniformly on the exact construction family. The remaining mean and margin are named and not assumed. This is materially stronger than an ordered reference sign, a fixed-cutoff weak-coupling neighborhood or a conditional relative-error lemma.

The proof therefore supports default partial progress. It supplies no full completion, no 3/4 grade, no completion of the parent B08.3, no repeated positive-endpoint award, and no additional C14 or source-domain grade. A different-family review requirement applies to a nondefault grade; this proposal uses the status default and still has this distinct scope review.

## Commands actually run and verification boundary

- Checked all six supplied input files by the Git blob formula; every byte hash matched the frozen source pin.
- Ran `python3 -I -B verify_ward_center_clocks.py` against the exact original checker. It passed the strict signed tail-factor comparison and all nine periods \(36,39,42,45,48,51,54,57,60\).
- Independently ran exact Fraction arithmetic for the determinant-price constant \(109/100\), the logarithm bounds with rigorous tails, the all-\(N\) prefactor, and the final \(221/200>(3/2)\log2\) margin.
- Read the original Ward condition and the shared positive-endpoint construction manifest. Their normalization and family agree exactly with the accepted tail theorem.

The original [separate mathematical review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/ward_sampling_moment_review.md) independently records the same signed absolute-error proof in its final section. The source checker is [the frozen exact checker](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/verify_ward_center_clocks.py). Its finite geometry tests and the printed numerical fields do not establish an interacting sign. This second review accepts only the absolute-tail theorem needed for the stated default partial change. No physical field, acceptance text, source normalization, ledger record or remote state was changed.


## Final-byte addendum: maintained tail-only intake

I subsequently read the entire maintained exposition, checked its unchanged original-law claim, inspected the focused checker, and independently replayed it without modifying any of the three frozen files. The intake is confined to the absolute numerator/denominator tail; it does not import the broader mask geometry, sampling claims or empirical records.

| File under n1/research/wilson_compact_ward_root/ | Accepted Git blob |
|---|---|
| signed_numerator_tail_20261212.md | d44acf0a4cbee7b62893b75d5370047c06ca53a8 |
| check_signed_numerator_tail_20261212.py | 524e89d4bf917d97555f7fc04f874dc4066dcf84 |
| signed_numerator_tail_20261212_checks.json | 330ef98d624836f655cfb3be50723de5b7a87fe3 |

The maintained note uses the original raw numerator convention throughout, so its exact equation (3) is \(|P-P_\Phi|/Z_m^2<2^{-3N^4/2}\). It preserves original author attribution and separately names the GPT-6 exposition/replay contribution. Its temporal-convolution argument and complete-row calculation are included explicitly. The relative full-Fock normalization input is present on the inspected main with exact blob 4ee9b8002ebc3b729d54cf3f2a25879079a0f901.

The actual independent command was:

~~~sh
python3 -I -B n1/research/wilson_compact_ward_root/check_signed_numerator_tail_20261212.py
~~~

The command ran with stdout captured. The stdout matched the frozen receipt byte for byte. Exactly 2,415 assertions passed: 2 rational-margin checks, 4 all-cutoff prefactor checks, 1 first-cutoff check, 1 complete-row constant check, 6 spatial-moment checks and 2,401 determinant telescoping checks. The polynomial-coefficient check proves the stated prefactor implication for all real \(N\ge36\); the finite identity fixtures do not determine an interacting Haar integral or its sign.

**Final scientific/scope sign-off:** accept these exact maintained bytes as the research evidence for the default B08.3.3 partial proposal and the increment \(1/50\) only. The negative retained numerator, regular mass quotient, physical \(N\)-scaled residual and every other atomic status remain unproved by this packet. The assessment must pin the actual published research commit and retain the main-only availability rule. Any change to the three accepted blobs requires a new byte check before reusing this sign-off.


