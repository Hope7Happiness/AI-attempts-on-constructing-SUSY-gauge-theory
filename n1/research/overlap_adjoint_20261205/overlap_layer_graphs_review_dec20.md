# Independent technical review of the site-cut graph proof

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `1d400549e054873c8941e0c8965050e69e1638e2`
Proof blob: `942a7470069f209b10f99b02385d9fdc26471bb6`
Checker blob: `613890143b3c73067433e972bba85051de266c0d`
Date: 20 December 2026 UTC

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_graphs_dec20.py
```

Output:

```text
{'projection': 27, 'Schur': 81, 'oblique inverse': 81,
 'oblique projection': 81, 'self': 27, 'determinant power': 81,
 'chord': 81, 'singular B': 27, 'interior zero': 54,
 'log brackets': 7139}
PASS 7679
```

## Endpoint Schur signs

The proof uses

$$
H_{XY}-\mathrm{i}t
\longrightarrow
\begin{pmatrix}
b_X&B\\ B&-b_Y^\dagger
\end{pmatrix},
\qquad
b_X=K-\mathrm{i}t-L_X^\dagger(H_X-\mathrm{i}t)^{-1}L_X.
$$

The two endpoint pairs use upper spin at one fixed slice and lower spin at the other, then the opposite pair. Reflection by (\Gamma\gamma_4) negates the interior diagonal and both incident hops on the reflected side. This gives the same relative minus at both endpoints and hence the (-b_Y^\dagger) block. The checker independently constructs both endpoint blocks and verifies the Schur inverse for all tested noncommuting stencils.

The signs are therefore consistent with the original antiperiodic temporal spin and the stated seam placement. The finite test includes a singular boundary Laplacian and an interior-zero case; all inverses are taken at (t>0), so no inverse at (t=0) is silently used.

## Graphs and oblique inverse

For (B\ge0), including singular (B), the graph coordinate is

$$
x=B^{1/2}b_X^{-1}B^{1/2},
\qquad
W_X=\binom{1}{x}(1+x^\dagger x)^{-1/2}.
$$

The checker verifies (P_X=W_XW_X^\dagger) is an orthogonal projection. The boundary compression of the full resolvent yields

$$
O_{XY}=W_X( W_Y^\dagger W_X)^{-1}W_Y^\dagger,
$$

and verifies the equivalent block formula, the oblique idempotence, (P_XO_{XY}=O_{XY}=O_{XY}P_Y), and (O_{XX}=P_X). The asserted uniform inverse bound is conditional on the cited full Wilson gap; the finite checker confirms the algebra but not that infinite-volume bound.

## Determinant multiplicity and chord

Cancellation of the interior determinants and the self factors gives

$$
\frac{|\det(H_{XY}-\mathrm{i}t)|}
{\sqrt{|\det(H_{XX}-\mathrm{i}t)\det(H_{YY}-\mathrm{i}t)|}}
=|\det(W_Y^\dagger W_X)|.
$$

The checker verifies the squared determinant ratio, including the factor associated with the two complex spin partners. For equal endpoint histories the oblique map is the orthogonal projection and the ratio is one.

For equal finite rank projections,

$$
\|P_X-P_Y\|_{\mathrm{HS}}^2
=2\sum_s(1-s^2),
$$

where (s) are the singular values of (W_Y^\dagger W_X). The inverse bound gives (s\ge(1+6\sqrt2)^{-1}), and the elementary logarithmic bounds yield the two-sided comparison in the proof. The checker verifies the projection chord identity and the Riemann-sum brackets for the logarithm.

## Locality estimate

The proof gauges each history from both fixed slices, leaving endpoint frames unchanged. Temporal plaquette differences telescope along spatial links, and the doubled stencil difference at depth (l) is weighted by the resolvent decay from the corresponding fixed boundary. The resulting bound is

$$
d(X,Y)\le C\left[Ae^{-cN}+
\sum_j e^{-c\ell(j)}E_j\right].
$$

The locality step is analytically conditional on a uniform Combes--Thomas/resolvent decay estimate from the cited Wilson gap, the bounded local hopping norm, and the gauge-covariant telescoping estimate. It also requires the endpoint gauge transformations to preserve the original conditional measure and the seam spin sign. These assumptions are stated and are not established by the finite checker.

## Finding

`PASS 7679`. The endpoint Schur signs, both spin endpoint choices, singular-(B) treatment, interior-zero handling, oblique inverse, determinant multiplicity, projection chord, and logarithmic comparison are algebraically consistent. The locality conclusion is valid conditional on the cited Wilson gap, uniform resolvent decay, and gauge/seam covariance inputs. No concrete finite or sign defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
