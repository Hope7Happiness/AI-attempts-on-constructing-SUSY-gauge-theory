# Separate review: the complete Wilson Ward complement in original current units

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/review_open_prs`.
Date: 2026-12-12, America/Los_Angeles.
Author of the composition: GPT-6 Astra Pro, `/root/wilson_mass_response`, under human operator Li Botao.

## Decision and review boundary

**Accepted at the exact finite-regulator and eventual-cutoff scope of the final manuscript.** Its two complete Ward complements are bounded in the square of the actual normalized full-current coefficient. The entire original mass cap is covered. The proof retains both independent integration histories and the complete original signed normalization. It supplies no retained numerator sign, nonzero Ward determinant, admissible mass, or physical zero-mass residual. No new score or grade is justified or requested by this composition alone.

This is a separate internal GPT-family analytic and source-scope review. It is not a different-model-family grade review or an external human referee report. The author proposed the composition and wrote the manuscript and checker. During review I supplied an alternative exponent comparison and checked the elementary one-link Haar lower calculation; I then read the final manuscript and replayed the final checker independently. The present review imports the previously accepted normalization and tail theorems under their pinned scope and reviews; it does not claim to have newly proved all their antecedents.

The final manuscript is blob `cd4a28c268556d22e5960c87575541139b518eab`. The input main is `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`, with ledger blob `247ea74b8bf2b5a803ebe017fe132760790d4cd4`. All four candidate files and their full digests are bound below and in the accompanying review receipt.

## 1. Original source and common-domain check

I read the original Ward condition, sections 1–3, and the complete current-normalization theorem and its distinct review. The Ward coefficient `c_2` is the original `C gamma_0` contraction of the complete `chi` source. The accepted current theorem identifies it with

\[
N^3 Z_N c_2(t)
=\sum_a\left\|T^{(t-2)/2}T_{\chi_a}T^{(N-t-2)/2}\right\|_2^2.
\]

This is the original potential-centered transfer and complete two-step marked current, with all four spinor rows, both electric and magnetic terms, all original clover leaves, occupations, spatial sites and thermal contributions. The factor `N^3` and the unpadded total propagation exponent `N-4` are unchanged. The source-frame correction and its original adjoint are part of the imported accepted normalization theorem and its review. No additional factor of the coupling is inserted into the current coefficient.

The normalization theorem's explicit domain is every integer `3|N`, `N>=36`, `t=N/3`, `beta>=4`, and the full `|m|<=1/2592` interval. The maintained tail theorem uses the same source convention, mass interval and clock, with the prescribed `beta=4 log N` family. On that family, `N>=36` implies `beta>=4`. The composition therefore uses the actual intersection of the two proved domains, without a positive-mass restriction, a fixed-cutoff substitute, or an extension of PR #516's separate temporal-moment family.

The raw Ward numerator and determinant keep their literal two-product definitions. Each product remains a product of two independently integrated amplitudes. The multiplier is inserted into each original history separately, and both original complement decompositions are displayed. The partition in every denominator remains the original `Z_N`; it is not a retained-region partition. The denominator `c_2(t)^2` is the square of the actual equilibrium coefficient, not a one-background product or an assumed reference amplitude.

## 2. Complete-current lower estimate

Equations (11), (15) and (17) of the pinned normalization theorem give the manuscript's equation (8) directly. Squaring its original norm anchor gives the coefficient `2^31`; the negative-moment propagation gives

\[
2048\,2^{32}=2^{43}.
\]

Both facts concern the entire physical marked current. The transfer scale contains the original unnormalized convolution eigenvalue and the complete density factor. Since `m+7>1` throughout the full cap, dropping the latter positive lower factors is valid when obtaining a lower bound.

I independently checked the one-link Haar estimate. On `0<=y<=1/beta`, the original SU(2) integral has `sqrt(y(2-y))>=sqrt(y)` and `exp(-beta*y)>=exp(-1)`. Thus

\[
\lambda_0(\beta)
\ge\frac{4}{3\pi e}\beta^{-3/2}
>\frac1{9\beta^{3/2}}
\ge\frac1{9\beta^2}
\quad(\beta\ge4).
\]

This restriction is only an estimate of the unchanged scalar integral. It does not alter any gauge integration domain.

The original positive-mass singular-value comparison gives the pointwise upper bound on the absolute negative-mass Pfaffian used in equation (10). The full determinant arithmetic-geometric-mean bound has exponent `3V` on `[(4+a)^2+4]`, with `a=1/2592`; it is not an exponent obtained from a selected mode sector. Normalized product Haar and the original nonnegative gauge action imply

\[
0<Z_N<21^{3V}<e^{18V}.
\]

The strict last comparison follows from `e^6>1+6+18=25>21`. Positivity of the integrated `Z_N` is supplied by the original thermal transfer theorem; no pointwise sign assertion is made for the negative-mass Pfaffian.

Combining these estimates gives the final conservative lower bound

\[
c_2(t)\ge N^{-3}
\exp\!\left[-2^{44}N^4\{1+\log(1+\beta)\}\right]>0.
\]

The displayed coarsening is safe because

\[
2^{43}+2^{31}+33
=8{,}798{,}240{,}505{,}889
<17{,}592{,}186{,}044{,}416=2^{44}.
\]

The constants before coarsening in the imported normalization theorem are stronger than required. Using them is unnecessary for correctness of this stated explicit bound. This lower bound is extremely small and gives no nonzero continuum current limit or physical mass tuning.

## 3. Strong tail and exact comparison

I checked the maintained tail theorem's full equation (17), its rational certificate (18), and its prefactor estimate (19). Its N-independent bracket factor is strictly below `36^2 * 2^(-8/5)`, hence below `2^11`. Retaining this factor rather than discarding the N dependence gives, for each of the two complete raw complements,

\[
\frac{\text{absolute complement}}{Z_N^2}
<2^{48}N^6\left(\frac{2^{11}}{N^2}\right)^{N^4}.
\]

The proof uses the already validated full-row cofactor bounds and their original two-history telescoping. It does not omit any current term or assume a retained sign.

Dividing by the square of the actual current lower bound gives exactly the manuscript's prefactor `N^12`, its coefficient `2^45`, and its exponential in equation (6). These are necessary normalization factors: the squared current reciprocal contributes an additional `N^6` and doubles the exponent coefficient.

For the claimed sufficient threshold, I checked the monotonicity argument in equations (16)–(18). At `log N=2^52`, the lower margin is

\[
2^{52}-56\,2^{45}-11
=2{,}533{,}274{,}790{,}395{,}893>0.
\]

The derivative of that margin with respect to `N` is strictly greater than `127/(128N)` throughout the specified range. The exponential is consequently smaller than `N^{-N^4}`. Since `N>=36>16` and `N^4>=48`,

\[
2^{48}N^{12}N^{-N^4}
<N^{24-N^4}
\le N^{-N^4/2}.
\]

This proves the stated strict bound for both tails, uniformly in the full original mass cap. The comparison remains valid for arbitrary mass sequences staying in that cap. The smaller finite cutoffs are covered by the general explicit bound (6), not by an unproved retained-sign statement.

## 4. Remaining physical and evidence boundaries

A positive `c_2` does not imply a nonzero two-readout Ward determinant. The result therefore does not establish a relative error measured against the actual determinant, a sign of the retained complete numerator, an admissible critical root, or the required `N P/hat delta` limit. Equation (19) is correctly labeled as an additional hypothetical retained-sign estimate. Its conclusion follows from the strict complement bound, but its hypothesis is not proved here.

The current-normalization theorem and its distinct review remain direct open-PR #166 evidence. The common-family manifest remains direct open-PR #239 evidence. The source manifest preserves those labels and exact pins. Publication of this composition does not relabel its inherited inputs as merged. The manuscript uses the maintained PR #512 tail at a main commit and preserves that theorem's original normalization and scope.

The original Ward-condition source has its own recorded authorship; that earlier source author is not a reviewer of this new composition. The imported current review and the present author/reviewer are explicitly internal AI contributions. No differing model-version label, source authorship, or inheritance is used as a substitute for a required different-model-family grade review.

Wilson B08.3.3 remains default partial. B08.3.5, B08.4 and the physical trajectory and full source obligations remain as recorded in the unchanged ledger. This composition gives no duplicate B08.3.6 award. Canonical Wilson remains `701/10` and adjoint overlap remains `352/5`.

## 5. Independent replay and exact bytes

I read the final checker before execution and ran

```text
python -I -B check_wilson_current_relative_tail_20261212.py --input-root inputs
```

It exited zero. Standard output was byte-identical to the frozen author checks JSON. The 28 checks are 22 finite rational arithmetic checks and six immutable-source identity checks: five sharp-tail constant checks, eight vacuum/current-floor checks, three normalization-power checks, six threshold checks and six input checks. The six input Git blobs, SHA-256 digests and byte lengths all match the source manifest. The analytic domain and all-cutoff implications are justified by the proof, not by this finite arithmetic replay. No interacting Haar integral, retained sign or root was computed.

| File | Reviewed Git blob |
| --- | --- |
| `wilson_current_relative_tail_20261212.md` | `cd4a28c268556d22e5960c87575541139b518eab` |
| `check_wilson_current_relative_tail_20261212.py` | `86405a647a9ed1381a04bd45d0834e55dbe68e14` |
| `wilson_current_relative_tail_20261212_sources.json` | `79ab1430fc0e64eaa2aaf5098006361325a88956` |
| `wilson_current_relative_tail_20261212_checks.json` | `d4e353c123564da7c6bc9765c94e97343a154fbe` |

The accompanying review receipt also records full digests and input provenance. This acceptance binds the displayed bytes. Hosted validation and exact publication-byte verification remain subsequent integration steps.
