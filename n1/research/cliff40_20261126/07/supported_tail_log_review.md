# Independent analytic and source review of the supported tail logarithm

- Task: `cliff40-07`, Issue #141, interface to `cliff40-04` / Issue #138.
- Route: `wilson_majorana`.
- Human operator: Li Botao.
- Author: ChatGPT GPT-6 Astra Pro, agent `/root/rg_supplier`.
- Reviewer: ChatGPT GPT-6 Astra Pro, separate agent `/root/source_normalization`.
- Date: 2 December 2026.
- Verdict: **ACCEPT within the stated conditional, one-level supplier scope.**
- This is an internal AI review, not external human refereeing or formal
  verification. No milestone completion or score change is requested.

## 1. Reviewed inputs and immutable artifact identities

The repository input is `2bc49aaff6fcbe8e9540c05a3938772989327073`.
The two research inputs are PR #273 at
`3bb55e9d8bcac47b470df4d5cfb77947ad13a632` and PR #275 at
`e1e26e637a68967da5d358c9b44a571ab8e81c67`.

I read the connected-atom definition, complex tube, truncation, grouped
inverse words, support-cover bounds, and source/jet conventions in
`04/effective_inverse_locality_and_jets.md`. I compared the new proof with
the relevant finite-range assumptions and the changed algebra in
`regular_majorana_body_activities.md`. I read the new exact verifier and
reran it independently.

| Reviewed artifact | SHA-256 |
|---|---|
| `supported_tail_log.md` | `5aafbf34ae10c1a560b7400959db28444fb81f9fa16b37d4caf267cfcaa248a3` |
| `verify_supported_tail_log.py` | `4430a620bb2fde0b21417da082ebd87deb7d136ee67042cdf2e3462fc9f0d459` |
| `supported_tail_log_receipt.json` | `defd5da84686001fd38b29dbb55657ab2c14c1d49d77d55f3c22756360492e98` |
| `regular_majorana_body_activities.md` | `fa5c9decb54403d766c476cefc0f06df06dafd5697feca398ba8b92ffeb8e884` |

This acceptance covers the new supplement, its finite replay, and the three
specified algebra corrections. It is not a fresh certification of every
theorem in the pre-existing packet. The donor determinant-logarithm
mechanism is identified in the supplement; no upstream Lean declaration is
treated as a proved Majorana theorem by this review.

## 2. Mathematical findings

### Exact Majorana branch and actual complex domain

The operator-norm estimates give

\[
\left\|(M_k^{[R_{0,k}]})^{-1}\Delta M_k^{>R_{0,k}}\right\|
\le \frac{8}{3\gamma_k}\frac{\gamma_k}{8}=\frac13,
\qquad
\operatorname{Re}\left(M_k^{[R_{0,k}]}+t\Delta M_k^{>R_{0,k}}\right)
\ge\frac{\gamma_k}{4}I.
\]

On the complex-orthogonal ordered-Lie-increment domain, the paired cutoff
preserves the ordinary-transpose Majorana skew relation. Reverse links are
inverses and transposes there, not Hermitian adjoints. The larger
invertible-link tube alone would not justify this skew assertion; the
revised proof explicitly makes the required restriction.

For real links, real mass, and real interpolation parameter, the inherited
quaternionic reality and `det B_k=1` make the Pfaffian real. Its ratio to the
reference Pfaffian starts at one and cannot cross zero. The half-trace
logarithm therefore has the stated real branch; on the complex domain the
convergent series defines its analytic branch. This proves positivity of
the **ratio along this interpolation**. It does not prove positivity of an
arbitrary reference Pfaffian or a lower bound for the gauge-integrated
signed normalization.

### Closed words, read supports, and local summability

The determinant expansion uses unskew inverse words in their original
matrix order. It does not replace them by independently skew-symmetrized
factors inside a trace. Each support includes every short-word collar and
every long atom's complete read-edge vertex set. Endpoint decay alone
would not supply this property.

The revised partition treats every coordinate circle independently. Its
box rank is bounded by `12(2w_k)^4` even if one period is short and another
arbitrarily long. A range-`w_k` factor has at most `3^4=81` possible endpoint
boxes. The short-axis, single-global-box fallback in the source would not
have retained the asserted rank bound on anisotropic tori.

For fixed starting box, closing the final atom only restricts the sum. The
inverse-word price and the long-atom price multiply to the displayed
`q_bridge,k(kappa)`. Consequently the order-`u` trace sum is bounded by

\[
\frac{d_{\mathrm{box},k}}{2u}
q_{\mathrm{bridge},k}(\kappa)^u,
\qquad
\sum_{u\ge1}\frac{d_{\mathrm{box},k}}{2u}
q_{\mathrm{bridge},k}(\kappa)^u
=\frac{d_{\mathrm{box},k}}2
\log\frac1{1-q_{\mathrm{bridge},k}(\kappa)}.
\]

The factor `1/(2u)` accounts for the Majorana logarithm without a cyclic
quotient of the word labels. The common tube majorants give normal
convergence on every finite torus. Flat subtraction costs two and requires
the stated common price at both backgrounds. No global near-one estimate
for the extensive Pfaffian ratio is used.

The retained starting-box label is essential to the rooted estimate.
Equal-support grouping across different roots is permitted after paying
the hit estimate, not by moving all roots freely before it.

### Hit conversion and ordered derivatives

The hit conversion spends its own `epsilon'` reserve and the stated
`M_hit(B_eff,k,epsilon')` factor. Polynomial direction growth spends a
different `epsilon_cov` reserve. Cauchy directions are first restricted to
the coefficient's read links, leaving its derivative unchanged while
keeping the global perturbation in the common tube.

Cauchy's formula differentiates each of `n` distinct variables once. The
result has the factor `(2n t_k/s_0,k)^n`, without an extra derivative
factorial. The `rho_jet^n/n!` factor belongs only to the chosen weighted
norm. The revised text explicitly converts to the unweighted maximum used
in the finite-range note. Both reserves must occur in the argument of
`q_bridge,k`; neither can be used again for an additional decay claim.

### Complete source polynomial and interaction retention

The inverse resolvent correction and all three terms of equation (19) have
the original order and signs. In particular the named contact is
`F_k=eta^T S_k eta/2`, and the exponential contains `-F_k`. The unchanged
contact `c_L,k^(-1)`, the full block `Q_L,k`, and both occurrences of `R_k`
are retained.

After skew symmetrization there can be two endpoint boxes. The revised
coordinate argument explicitly handles them: both relevant coordinate
counts are at most `2 d_box,k`, and Cauchy--Schwarz followed by the
Frobenius/operator-norm bound gives

\[
(2d_{\mathrm{box},k})^{3/2}\le d_{\mathrm{box},k}^{2}
\quad\text{for }d_{\mathrm{box},k}\ge8.
\]

Together with `||R_k||<=12`, the three source coefficients are therefore
`72 h_k^2/L_k`, `12 h_k rho_max/sqrt(L_k)`, and `rho_max^2/2`, multiplied
by the stated common coordinate and inverse-word prices. Endpoint cells
are already contained in the collars, so these factors introduce no
unpriced read links.

Exponentiating the entire quadratic retains all its Grassmann source
degrees. In the original non-Gaussian interaction, Gaussian differential
evaluation of `exp(-W_k)` explicitly retains the **full** covariance and
the full conditional source shift. The supplement does not silently use
the truncated covariance in the cumulants and does not claim their
connected logarithm has been bounded.

## 3. Corrections and limits of the admission statement

The simultaneous choice `R_0,k=r`, `B_eff,k=4r^2`, `s_k=r`, `w_k=r^2`
is noncircular. The arithmetic

\[
81\cdot16\cdot\frac43=1728,
\qquad 4\cdot1728=6912
\]

and the positive eighteenth exponential term give the claimed sufficient
threshold for `q_bridge<=1/4`. This proves a nonempty one-level summability
regime. It does not verify a prescribed RG cover radius or the physical
`g_k^(11/5)` activity allowance.

The contraction coefficient correction, removal of the invalid
`g_k` intermediate bound, and distinction between the alternative monitor
and fixed logarithmic powers are mathematically warranted. They preserve
the existing physical coupling normalization.

The new text also correctly separates reference admission: paired skew
symmetry and atomwise quaternionic reality do not imply that an atom cutoff
preserves `Gamma_5`-Hermiticity or endpoint gauge covariance of the full
sum. Every such hypothesis required by the finite-range reference theorem
must still be checked. Termwise gauge invariance is conditional on actual
atomwise gauge covariance.

## 4. Independently executed finite verification

Command executed from the repository directory:

```sh
python3 -I -B n1/research/cliff40_20261126/07/verify_supported_tail_log.py --json
```

Result: exit code `0`, **4,257 exact rational assertions passed**. The
reported program hash agrees with the hash in Section 1 and the recorded
receipt. In particular, the replay checks:

- all `256` pure-fast source masks through formal order `10`, using
  `2,816` coefficient comparisons;
- all `256` exact pure-fast source coefficients;
- all `1,024` coefficients after the independent full-source pullback
  with eight fast and two retained source generators;
- all three exponent blocks, noncommuting inverse/logarithm identities,
  rational inverse remainder bounds, and the specified negative controls.

The full-source pullback uses the rational test ratio `L=9` and an
auxiliary matrix. It tests the algebraic identity and its signs, not the
physical block's numerical entries. The eight-dimensional fixture is not
a projection or replacement of the physical twelve-component fibers in
the analytic proof. No Lean build or formal proof of this new supplement
is claimed.

## 5. Acceptance boundary and next supplier

No unresolved defect remains in the bounded statement at the reviewed
hash. The result supplies a supported long-range determinant and complete
Gaussian source correction, conditional on the stated connected-atom and
regular-domain bounds. It does not supply the actual generated operator's
uniform atom budget, reference symmetry admission, signed normalized
gauge estimate, non-Gaussian cumulant budget, vacuum/curvature extraction,
rough-history restoration, common Ward mass, or all-depth closure.

The next calculation is to insert the actual same-level generated
operator and prescribed cover/source parameters into these prices, then
establish the required same-law conditional gauge estimate. C15/C17 and
the physical source/normalization gates remain open until their complete
acceptance conditions have independent evidence.
