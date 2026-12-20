# Independent technical review of overlap sewing frames

Issue #305. Reviewed commit
`373da665ff7c46ce6a72dddd2b494f8e03be1458` in
`overlap_adjoint_20261205` under the hypotheses of
`a3cee61544f702b9dea73aaba31f8ab2b84550cf`.
The proof author is OpenAI Codex GPT-6 /root under Li Botao.
The independent reviewer is /root/luna_verification, originally assigned
GPT-5.6-Luna inside Codex.

## Finite verification

The pinned checker was rerun directly and returned

```text
PASS 488
```

It tests the rectangular resolvent identity, both resolvent powers at every
position, the filter combination, copy-count independence, direct-sum norms,
translated color paths, finite Fourier inversion, Parseval, chord lower
bounds, inverse-power arithmetic, and shell costs.

## Copy counts and resolvent positions

The two maps in the first section have the correct direct-sum structure. The
row norm includes all copy columns while the repeated free operator has the
one-copy operator norm. Orthogonal copy summands therefore do not create an
uncontrolled multiplicity. The checker varies the number of copies and
confirms both the row bound and the direct-sum norm.

The rectangular resolvent identity is ordered correctly as

$$
(b-z)^{-1}f-f(b_f-z)^{-1}
=-(b-z)^{-1}(bf-fb_f)(b_f-z)^{-1}.
$$

The expansion for powers $j=1,2$ places every residual between the left and
right resolvents with $j_1+j_2=j+1$. The coefficients at the two poles
$z=\pm i\tau$ give exactly the displayed $f_\tau$. The finite checker tests
both signs and both powers.

The estimates

$$
\|\mathcal T^\dagger R_z^j\|+\|R_z^j\mathcal T\|
\le C\tau^{1/2-j},
\qquad
\|R_{z,\mathrm f}^j\mathcal T_{\mathrm f}\|_{\mathrm{HS}}^2
\le C A\tau^{-2(j-1)}
$$

have consistent powers for $j=1,2$. The first two endpoint differences cost
$C A u_0^2\tau^{1-2j}$ and each residual insertion costs the same quantity.

## Momentum derivative and distinct translated paths

The free Wilson symbol has a uniformly bounded momentum derivative. The
resolvent identity and the end-row integral give a derivative of the free
kernel bounded by $C g^{-3/2}$, with

$$
g=\tau+|p|+1/d.
$$

The normalized grid sum of $g^{-3}$ is logarithmic, so the weighted spatial
kernel estimate with $|z|_1^2$ follows from the forward-difference Parseval
identity. The centered-coordinate inequality used for the grid multiplier is
valid through the periodic midpoint.

For two unrelated color resolutions, a shortest translated coordinate path
gives the row-product difference as the sum of bond errors and the telescoped
link difference. Squaring and summing all translates gives the stated
$C L |z|_1^2 A u_0^2$ bound. This does not identify the two copy spaces and
uses distinct translated paths correctly.

## Measurability and disposition

The test is measurable. At fixed cutoff the row constraint is a compact finite
dimensional row manifold, the Wilson expressions are continuous, and the
infimum can equivalently be taken over a countable dense subset. The weighted
minimum and the separate rank and trace costs are therefore measurable tests.

One hypothesis must remain explicit when this note is used independently. The
free momentum estimate uses $d\le N$ and the inherited regime
$\beta/\log N$ in a fixed compact positive interval. The frame note refers to
the reflected-bands note where this regime is stated, but does not repeat it.
Without that inherited restriction, the assertion that the zero spatial mode
cost $d^2$ is bounded by $C N^2$ is not justified.

The remaining analytic estimates are conditional on the cited reflected-band
depth bound, free anchor, and momentum-trace contour lemma. The finite checker
does not prove their uniform constants. Subject to those cited inputs and the
inherited $d\le N$ regime, the copy accounting, resolvent powers and ordering,
momentum derivative estimate, translated path comparison, and measurability
argument are consistent.

Signed by independent Codex reviewer /root/luna_verification, originally
assigned GPT-5.6-Luna inside Codex.
Proof author separately identified as OpenAI Codex GPT-6 /root under Li Botao.
