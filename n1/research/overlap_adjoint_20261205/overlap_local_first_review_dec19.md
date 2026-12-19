# Independent technical and scope audit: weighted local Hessian

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #305, `overlap-adjoint-20261205`
- Reviewed commit: `b782036711adb081d546b9f3fd8f451c55b8512c`
- Declared prior input: `fcf3f2d092f3446d3b4547941baa4109aa82f4bf`
- Reviewed paths:
  - `n1/research/overlap_adjoint_20261205/overlap_local_quadratic_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_local_quadratic_dec19.py`

## Command and result

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_local_quadratic_dec19.py
```

Result: `2710 exact assertions passed`.

The checker validates finite curl/Laplacian projection identities, gauge-gradient annihilation, inversion and first-moment fixtures, discrete Taylor differences, and scale inequalities. It does not certify the overlap Riesz estimates, the volume-uniform Hessian bounds, or the analytic tails.

## Audit of (1)--(2): local reading and Taylor remainder

The scaling is consistent: (H\simeq\beta^{1/4}\ell^{-10}), (t=\ell^2/H), (q=\ell^4/\sqrt\beta), so (q/t\to0), (tH=\ell^2), and (H^4q^3=o(1)) at the stated precision. The reflection/locality argument gives the asserted form of (1) conditional on the cited reflected-pressure indicator estimate.

For (2), the repeated-field device removes boundary links and makes the local third derivative a finite-volume trace. Ordered resolvent differentiation has (k+1) resolvents and (k) derivatives of (A), with derivative orders summing to three. Schatten Hölder at exponents (k+1), together with the stated (G_s) Schatten bounds, gives an integrable (q^3\int_0^1(1+|\log s|)ds) contribution and (s^{-2}) tail above one. I found no missing (t^{-3}) factor in that calculation. The linear term vanishes by global color conjugation, provided the diagonal trace and the repeated field retain the stated gauge covariance.

The unproved part is the cited uniform contour/thermal-count estimate used to obtain the three Schatten bounds and the complex locality comparison. The checker cannot test this analytic input.

## Audit of (3): distant derivative columns

The target (R^{-6+j}(1+tR)^{-k}) is dimensionally compatible with three free resolvent kernels in four dimensions, two link insertions, one (s)-integration, and the final (y)-sum. The convolution estimate

\[
\sum_y r_e^{-3}r_f^{-3+j}\le C R^{-2+j}
\]

then gives the stated power after the explicit (R^{-3}) insertion factor and the additional integrated (R^{-1}). Same-link second derivatives fit the two-resolvent term.

However, the decisive sentence that the (s)-integration retains *any prescribed* ((1+tR)^{-k}) decay is only sketched: it requires an explicit uniform Riesz/contour derivative bound, including the finite torus low-momentum region and the second-derivative insertion. This is the first material unaudited estimate. No finite contradiction was found.

## Audit of (4): inverse curl and site moments

Gauge covariance correctly gives (T^\phi d=0) and (d^*T^\phi=0), and the checker confirms the corresponding finite identities. The periodic inverse curl is also algebraically correct: with (B^*B=\Delta-dd^*),

\[
B^*B\Delta^{-1}T^\phi=T^\phi
\]

up to the constant projection, which is controlled by the zero-moment estimate.

The zeroth moment is a standard sawtooth argument: a constant link field is a gradient away from a distant seam, and the (t\ge N^{-1/2}) decay suppresses the seam. The inversion pairing for the unit weight gives the half-step first moment, while the smooth bump changes the column by (O(H^{-1}R^{-5})), producing (O(\ell/H)). These statements are consistent with the checker’s inversion/first-moment fixtures.

The remaining gap is that the thermal seam displacement, tie-rule wrap terms, and the (O(H^{-1}R^{-5})) bump comparison are asserted from (3), not explicitly summed on the finite periodic torus. They are plausible conditional consequences of (3), but not independently proved by the checker.

## Audit of (5)--(6): cutoff, Hessian pairing, and trace normalization

The scalar identity (B^*B=\Delta-dd^*), together with the two moment bounds, gives the inverse-curl recovery. The support of (1-\chi) is a distance (cH) from the support of \(\phi); exponential locality at (tH=\ell^2) makes the omitted rows (O(\beta^{-L})). The commutator terms have the expected scales (H^{-2}\|L^\phi X\|_\infty) and (H^{-1}\|\nabla L^\phi X\|_infty), yielding the stated (H^4q^2\ell^2/H^2) error after summation.

The trace identity is normalized consistently: (\operatorname{Tr}L^\phi) is the Gaussian covariance trace of the quadratic Hessian, and translation of the diagonal single-site reading gives (a_N(m,t)\sum_y\phi(y)). The zero-mode deletion must be the same in both factors; the note states this. The final (H^4\beta^{-L}) error again depends on the unproved exponential distant-column estimate from (3), and the assertion that no (N^4) factor appears relies on summing an explicit local exponential tail rather than a volume supremum.

## Verdict and scope

**Conditionally acceptable as a weighted-Hessian/local inverse-curl lemma; no concrete algebraic contradiction found.** The exact checker passes, and (1)--(6) have consistent powers, inverse-curl structure, moment cancellation, Taylor remainder, and trace normalization. The principal unaudited input is the uniform Riesz/contour derivative estimate behind (3), including low-momentum finite-volume control and the arbitrary (tR)-decay claim; the seam/tie and bump moment sums then depend on it. The result does not independently establish unrestricted massless source normalization, induced interactions, continuum/volume reconstruction, supersymmetry restoration, or the full supersymmetric vacuum milestone. No score change follows from this commit.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
