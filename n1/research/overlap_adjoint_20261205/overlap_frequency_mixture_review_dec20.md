# Independent technical review of the mass-mixture comparison

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `0d2c5b89adaf78a1555d00d82bd4487c86ea3dd4`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_mixture_dec20.md`: `9c4dfc1ba6b42d11ebd8d5366fe515c6ab540f6c`
- `check_overlap_frequency_mixture_dec20.py`: `bd5de549c398b29fe71b86657bde9e3b1b40dd50`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_mixture_dec20.py
```

Output:

```text
{'convolution': 64, 'face deficit': 64, 'Gaussian split': 576,
 'shared coordinate': 576, 'normalization': 1, 'four coordinates': 1,
 'upper law': 4, 'doubled change': 4, 'zero retention': 4,
 'two half powers': 89, 'short-end length': 1936,
 'face-charge fraction': 1936}
PASS 5255
```

## Audit

The checker verifies quaternion multiplication, inversion, Haar convolution order, and

$$
\|U-y\|^2+\|V-y\|^2
=2\left\|y-\frac{U+V}{2}\right\|^2+\frac12\|U-V\|^2.
$$

The Gaussian normalization and four-coordinate variance are exact:

$$
(2\beta/\pi)^2\left(\frac{\Gamma(1/2)}{(2\beta)^{1/2}}\right)^4=1,
\qquad
4\frac{\Gamma(3/2)/(2\beta)^{3/2}}{\Gamma(1/2)/(2\beta)^{1/2}}=\frac1\beta.
$$

Hence

$$
\beta\mathbb E\|U-y\|^2=1+\frac\beta4\|U-V\|^2.
$$

The finite group is an algebraic surrogate; it does not prove the continuous (SU(2)) Haar identity. That step requires the cited centrality and inversion invariance of the original bump, together with nonnegativity, continuity, and nonempty positive neighborhoods. Under those hypotheses every crossing pair is admitted and the gauge normalization is unchanged.

The two internal half integrations remain independent before insertion of the fermion weight. The auxiliary variables are shared, so (3) does not replace the fermion determinant by a product on doubled fields. Tonelli applies to the original nonnegative integrals under the stated positive single-Majorana and shifted-gauge assumptions.

For fixed auxiliary ξ, (4) is measurable. The last Gaussian condition has the stated expectation

$$
\beta\mathbb E\sum_e\|U_e-y_e\|^2
=6A+\frac\beta4\mathbb E\sum_e\|U_e-V_e\|^2.
$$

Two halves satisfying it obey

$$
\sum_e\|U_e-V_e\|^2\le
2\sum_e\|U_e-y_e\|^2+2\sum_e\|V_e-y_e\|^2
\le\frac{4LA}{\beta}.
$$

Thus the crossing hypothesis of the relative-determinant estimate follows, conditional on the cited pressure and offset bounds. Markov and the union bound retain the claimed positive mass only under those uniform expectation estimates.

The checker verifies the upper-law identity, doubled-density change, zero retention, and exact two-half normalization. The mass relation uses the cited ordered formula

$$
b_{X,m}=(1-m)b_{X,0}+2m\Gamma,
$$

and therefore gives nonnegative diagonal mass change and the displayed weighted-response bound, provided the cited zero-mass inverse and Hilbert--Schmidt estimates are uniform on the positive support. For (m=e^{-t}), (t\ge C_1n(1+\log N)), the exponential factor is absorbed by choosing (C_1) after (L), including the polynomial factors in (A,k).

The same half set can be used at zero mass because the response and determinant changes are bounded. The factor from the two diagonal square roots is

$$
\prod_{\text{two legs}}\sqrt{\frac{p_{XX,0}}{p_{XX,m}}}\ge e^{-1}.
$$

This requires the cited nonzero diagonal zero-mass determinants. Mixed off-diagonal zeros remain allowed because no inverse of (p_{XY,0}) is used and the relative determinant is retained as a nonnegative absolute half-power.

With

$$
d\nu_\xi(X)=\mathbf1_{\{(4)\}}F_\xi(X)\widehat w_X
\sqrt{p_{XX,m}}\,dX,
$$

the same conditional measure appears in both mass integrals. The pointwise upper bound at (m), the integrated lower bound at zero, and Tonelli then permit cancellation; empty ξ-fibers are skipped.

## Finding

`PASS 5255`. No concrete defect was found in the gauge-convolution order, Gaussian normalization, support-distance inequality, positivity bookkeeping, crossing restriction, mass-change sign, or common-measure cancellation. The conclusion remains conditional on the continuous Haar identity, strict positive bump support, gauge-invariant measure reductions, uniform pressure/offset/relative-determinant estimates, zero-mass diagonal invertibility, measurability, and Tonelli hypotheses. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
