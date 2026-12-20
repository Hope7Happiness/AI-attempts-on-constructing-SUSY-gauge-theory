# Independent technical review of simultaneous layer tails

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `455554f365dd248d4be2595a8bb98c1e0f7bc1d5`
Proof blob: `c2bdef7722d4e562fb427f3273056f5c9db094dd`
Checker blob: `597e2189504dcb55ed489c01f4498070c5e1503b`
Date: 20 December 2026 UTC

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_tails_dec20.py
```

Output:

```text
{'orthogonal frame': 28, 'correction rank': 28,
 'deleted determinant': 28, 'cycle': 28, 'border rank': 28,
 'saturation': 14, 'admitted lengths': 9918,
 'internal faces': 9918, 'distinct': 9918, 'both ends': 57,
 'Haar exponent': 57, 'trim both partitions': 24969,
 'canceled deletion': 24969, 'tail absorption': 14268,
 'extension': 12, 'zero support': 12}
PASS 94252
```

## Deleted-density lower bound

The proof uses the original thermal law, one adjoint Majorana factor, periodic space, antiperiodic time, and

$$
p_m=|\det D_m|^{1/2},
\qquad
p_m^{[r]}=\text{the density with the first (r) complex singular slots deleted}.
$$

Replacing the (r) smallest singular values of the doubled matrix by (2) gives a rank-(r), norm-(2) correction. The checker verifies

$$
|\det(M+E)|=2^{12V}(p_m^{[r]})^2,
$$

the determinant cycle, and the border rank at most (2r). Thus the logarithmic partition comparison includes both rank costs and remains valid when (p_m=0<p_m^{[r]}). On (p_m^{[r]}=0), the proof defines the weighted integrand to be zero, so no inverse of a vacuum-null stratum is taken.

The exponential Haar estimate is applied to (p_m^{[r]}) in (Z_m) units. This is legitimate because the deleted density is gauge invariant and bounded by one under the stated contraction convention. The resulting exceptional estimate for the full positive weight is conditional on the cited frequency-pressure and shifted-vacuum bounds.

## Simultaneous cuts and arbitrary lengths

For each two-to-four interval partition, the proof first obtains an upper integral bound for

$$
R_r(\mathcal P)-\eta\sum_{I\in\mathcal P}(h_{I,m}+a_I).
$$

The deleted density cancels before any division, and the Majorana law is not replaced by independent interval laws. The checker verifies the crossing powers and the exponent count (3kA-2N^2) for the auxiliary short interval.

The two endpoint searches are sufficient: among the (K) times before and after a maximizing interval, one time has energy at most (B_K/K). Leaving the next time internal makes every counted face internal to the chosen short interval. For (K+1\le|Y|\le3K-1), the resulting partition is admitted once (N>3K+3). Choosing (K>8\eta) gives

$$
B+R\le C(A+z+H).
$$

The checker tests distinct cyclic endpoints, admitted lengths, internal-face containment, and both-end energy selection. The passage from these finite tests to all fields is analytic and uses the stated Markov/union bound and pressure comparison.

For an arbitrary interval (Y) of length (2\le|Y|\le N-2), the proof either cuts both ends at depth (d) or leaves (Y) intact. It keeps the complement as one piece. The trim identity cancels the same deleted density in the before/after ratios, and the cited trim/interval estimates apply at every allowed length.

## Dyadic tail and exceptional last term

The pointwise projection estimate is

$$
\|(1-P_{\lceil C_1d^4\rceil})W_{Y,m}\|_1
\\le Ce^{-cd}(A+H)+\\frac{CL(Y,d)}d+\\frac{CA}d
+CAN\mathbf 1_{\{d>N,\ S_{\rm full}>d^4\}}.
$$

The proof sums dyadic depths after a fixed (D_*). The last exceptional contribution is bounded by

$$
CAN S_{\rm full}^{1/8}\mathbf 1_{\{S_{\rm full}>N^4\}}\le Cz,
$$

using the prior (S_{\rm full}) tail bound, (AS_{\rm full}\le Cz) on that event, and (N\le S_{\rm full}^{1/4}). The remaining dyadic series is finite because

$$
\sum_{d\ge D_*\atop d\ \mathrm{dyadic}}d^{-1/2}
=\frac{D_*^{-1/2}}{1-2^{-1/2}}.
$$

Choosing (D_*) after (K) makes the coefficient of (H) less than (1/2), closing the simultaneous bound.

## Terminal top and noise factor

For fixed terminal rank (r), the ordered source estimate supplies the factor (2^r p_0^{[r]}), while the full top integral is bounded below by (2^{-r/2}Z_0). Hence the same tail estimate transfers to the top density, with a fixed constant change, but it does not establish an unscaled full-top ratio.

The terminal noise total requested for comparison is exactly

$$
\left(\frac{1+1/b}{2}\right)^{r/2}
\left(1+\frac{2}{b+1}\right)^{r/2}
=\left(\frac{1+3/b}{2}\right)^{r/2}\le1.
$$

The earlier layer-spectrum report had the equivalent upper bound through

$$
\frac{b-1}{2b}\left(1+\frac{2}{b+1}\right)
=\frac{(b-1)(b+3)}{2b(b+1)}
\le\frac{1+3/b}{2}.
$$

## Finding

`PASS 94252`. The checker passes. The deleted-density simultaneous tail argument correctly handles both rank costs, arbitrary admissible interval lengths, complement pieces, the two endpoint searches, dyadic summation, and vacuum-null strata through zero extension. No concrete algebraic defect was found. The analytic conclusion remains conditional on the cited frequency-pressure, gauge, offsets, surface-trace, interval-observation, and trim estimates, including their uniformity in mass, length, and the supremum over cuts. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
