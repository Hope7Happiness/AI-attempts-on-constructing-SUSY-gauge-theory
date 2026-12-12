# Separate analytic and scope review of the bounded R177 intake

Review author: ChatGPT GPT-6 Astra Pro, separate agent `/root/review_open_prs`.
Date: 2026-12-12, America/Los_Angeles.
Original human operator: Renko6626. The exact R177 notes and their review identify the mathematics as native ChatGPT Astra and the separate reviewers as Astra. Their exact model version is not stated. This review preserves those attributions. It is another internal GPT-family review, not a different-model-family grade review.

## Decision and exact scope

**Accept the two maintained R177 notes and their two exact Python checkers as a bounded research intake.** The first note controls normalized positive sharp Wilson conditionals and their cutoff-averaged first insertions. The second gives literal midpoint parity and plane-force identities for the original Wilson displacement. Their restrictions are substantive: neither supplies the physical signed rotational estimate, the covariance of retained collar means, the marked thermal transfer, or the common continuum hierarchy. No status, grade, score, criterion, source availability, or obstruction register change is requested.

The immutable upstream is PR #303 head `8031da81c4bf9947468958d08c22df756acc2e78`, tree `03409217876ff0fbf85f6d049d82f827ae764fd4`, parent `66962ae526c6059d2af33d6ffc52535c3e95da7e`. The compared main is `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`, tree `afe3484413fb444324904d47e39e66c7d7be03e1`. All four core paths are absent from that main tree. The existing D06 packet has 31 files, of which 24 match the upstream head and seven differ. This intake replaces none of them and does not import the upstream README or its generated index.

The two maintained notes differ from their exact upstream bytes only in three antecedent hyperlinks: R171, R176 sharp clipping, and R176 literal clover are pinned to immutable GitHub files at the upstream head. Reversing those substitutions restores each original blob exactly. Both checkers are byte-identical to the upstream. The accompanying manifest records every before/after Git blob, SHA-256 digest, byte count, and literal substitution.

## 1. Positive sharp conditional locality

I independently read the complete R177 note, R171's paired-count proof and the R176 sharp definition. The following are the actual reasons the result avoids a volume factor.

A changed fundamental SU(2) adjoint link gives a rank-at-most-two color difference. Each of the two directed original Wilson hopping blocks has rank at most four, so the full Hermitian change has rank at most eight per edited link. On a block of b links, the Hermitian eigenvalue count changes by at most 8b. Applying finite-dimensional min-max and integrating the count against the derivative of the scalar error gives exactly

\[
\frac12\left|\operatorname{Tr}e(H')-\operatorname{Tr}e(H)\right|
\le 4b\int_{-L}^{L}|e'(x)|\,dx.
\]

The constant part cancels because the matrix dimensions agree. The proof bounds the difference of two logarithmic increments; it does not charge a sup-norm trace error over the entire lattice volume.

For the clipped logarithm, the derivative has total variation at most 4/u on the real spectral interval and at most 8/u after the cosine pullback to the circle. The probability-normalized squared Fejer kernel has finite first angular moment bounded by a constant divided by its degree parameter. Its zero Fourier coefficient is exactly `(2*m**3+m)/3`. Convolution preserves the cosine and odd-mode symmetries, so integrating the resulting odd polynomial gives the even polynomial of degree at most `2*m-2` stated in the note. The derivative error in the integral norm, combined with the rank bound, gives the claimed local-increment error.

Each noncanceling closed walk touches an edited link and reads only the stated collar. All remote links may change simultaneously without increasing b. Exact normalization then turns a bound on the oscillation of the log error into a conditional density-ratio bound. It also yields the stated centered connected-covariance comparison. No bound on an unconditioned exterior marginal has been introduced.

For different spin seams at the same exterior, closed walks shorter than the minimum period have zero winding and the seam factors cancel. The claimed comparison therefore concerns the same positive sharp conditional with the same bosonic action. It does not compare signed Pfaffian conditionals or physical seam-dependent marginals.

The cutoff variation uses R171's singular-value argument, separately from the Hermitian interval count. Rank eight changes an ordinary singular count by at most eight, and the exact skew pairing divides this by two. Thus the paired cutoff count changes by at most four per edited link. Integrating its oscillation gives the stated normalized cutoff ratio with exponent `4*b*abs(log(u/u0))`. No extra factor is lost by confusing this with an interval count of signed Hermitian eigenvalues.

For the averaged first insertion, the Hermitian variation and nonnegative source weight are independent of the cutoff radius. The actual moving conditional is bounded by its base conditional only through the displayed cutoff-density ratio. Each fixed spectral value lies in a shell for a radius interval of length at most twice the shell width. This justifies the source-weighted shell integration and the balancing of the two displayed errors. The result is an averaged statement with the explicit cutoff multiplier and trace-norm source cost. It gives neither a selected-radius derivative nor an oriented signed-source estimate.

Finally, after holding only the collar, every inner conditional and its actual marginal are controlled by the same local reference. Their quotient gives the stated joint-to-product-of-actual-marginals density bound, the centered covariance bound and the relative-entropy bound. Unconditioning still leaves the covariance of the two collar-dependent conditional means. A decay bound for that term has not been proved. The inverse-distance conditional estimate alone is also not summable over four-dimensional shells.

## 2. Original E14 endpoint and plane-force calculation

I read the main E14 note, `n1/research/overlap_adjoint_20261205/covariant_translation_stress_dec09.md`, at main `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`, verified blob `c0622959cf28b586e86b71bf18abdea4ca146998`, and compared its equation (4) with R176's literal clover input and the complete R177 note. E14 itself explicitly includes a separate original Wilson–Majorana statement. This use imports the gauge displacement and its two endpoint factors; it imports no overlap spectral or positivity result into Wilson.

The endpoint average and original curvature normalization are retained. The partial Wilson force has factor 1/8 because, in the original fundamental trace convention, differentiating one plaquette deficit gives `-Tr(XQ)/2 = <X,Q-Q^{-1}>/8`. The four loop-rebasing identities then give both displayed transported two-leaf identities exactly. The second difference is obtained by applying the forward difference to the first identity, with no smooth-field expansion.

The full four-axis inversion preserves the physical spin seam after the stated determinant-one changes of trivialization. The scalar two-slot emitter changes sign and exchanges the slots, giving the exact midpoint pairing on the torus. Reciprocal-lattice phases make the formula well defined for any integer lift, including odd separations. There is no relabeling by a noninteger half-site. The derivative contact has the same parity. Its support estimate retains half the source separation in addition to the read radius. The bulk orientation factor is not local, so parity alone is not a bound on the required emission moment.

Only the sum of the three plane forces is the full link force. Its common coefficient admits the positive `1/beta` Haar-divergence identity after all differentiated Pfaffian, soft-weight, adjugate and source factors are retained. The direction-dependent force/coefficient contrast remains in the displayed formula. The actual weak Abelian fixture makes the total target-link force zero while keeping two opposite plane forces nonzero; it diagnoses the invalid replacement of every plane force by the total. It is not an annealed lower bound or a counterexample to the desired physical estimate.

## 3. Exact reproduction and its boundary

The following unmodified upstream checkers were independently run with Python 3.12.16 and SymPy 1.14.0:

```text
python -I -B verify_sharp_locality177.py
python -I -B check_midpoint_forces177.py
```

Both exited zero. The first printed 72 Jackson mass/degree checks, 2,556 symmetry checks, 468 squared-kernel checks, 540 trace-Abel checks, 120 normalized-covariance checks, 3,320 held-collar product-ratio checks, 96 squared-density checks, 96 cutoff-shell checks and 24 original four-dimensional Wilson local trace-shift checks: 7,292 named checks in total. The second printed 1,152 noncommuting force/transport fixtures, 100 midpoint sine fixtures and one actual force-contrast fixture: 1,253 fixtures. These counts describe the checkers' named checks and fixtures, not a count of every internal assertion statement.

The force fixtures use three directions and embed directly in the four-dimensional pointwise identities. The odd-period closed-walk fixtures are algebraic geometry checks and do not enlarge the domain of any physical thermal or tuned-family theorem. The checks validate finite algebra and representative operator walks. The analytic Jackson, spectral min-max, Haar and measure-disintegration arguments require the mathematical reasoning above; they are not machine-proved by those fixtures.

The upstream receipt reports a Lean 4.36 compilation of eight finite algebra declarations. Neither Lean nor Lake is available in this review environment. I read that file but did not independently compile it. It is excluded from this six-file intake, and no independent formal verification is claimed.

## 4. Unchanged acceptance and review attribution

The main ledger is blob `247ea74b8bf2b5a803ebe017fe132760790d4cd4`. Wilson D06 already has default partial grade 1/2 on weight one. Its acceptance is unchanged from the frozen map 1.5.0 ledger: continuous translations and full Spin(4) covariance on the D10 four-space hierarchy, the proper spinor law, and anisotropy/source mixing in the actual normalized measure. R177 supplies no completion of these clauses. The live PR body retains old `0/1` wording; it is not the canonical current score and is not imported here.

The newest R175, R176 and R177 review files all explicitly identify internal native Astra reviewers. R176 and R177 explicitly disclaim a different-model-family scoring review. There were no review submissions or inline comments on PR #303 in the fetched endpoints, and no PR303 or Issue300 comments returned for updates since 2026-12-10. No new different-family grade approval was found. A difference between GPT model version labels would not by itself establish different model families.

This intake adds zero canonical points. Wilson stays 701/10 and overlap stays 352/5. The next physical work is to control the retained collar means or the actual cofactor-weighted plane-force contrast with the genuine source contacts and signed normalization. The research results themselves do not pay either missing estimate.

## Maintained core bytes

| File | Upstream Git blob | Maintained Git blob |
| --- | --- | --- |
| `actual_sharp_locality177.md` | `a7333f13a6b9bad5c94638d9477ecc24b3f02bdc` | `59a7d5653d08735c1621451a864994aa42557934` |
| `midpoint_and_plane_force177.md` | `19c36d3d9bc5cb81a9aa614a6fafbc61b17da825` | `a38d92a0cae79daecb562b2c2f40d9d858ee5e5c` |
| `verify_sharp_locality177.py` | `c2c91bde65f2b977ae52df6dd50f012281384abf` | `c2c91bde65f2b977ae52df6dd50f012281384abf` |
| `check_midpoint_forces177.py` | `08f382d98d80118828301465d9f89881da802838` | `08f382d98d80118828301465d9f89881da802838` |

This review binds these four maintained core files. Root review, research-index maintenance and hosted validation of the eventual publication commit remain separate steps.
