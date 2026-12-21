# Independent review of the Schur-derivatives proof

Issue #305, `adjoint overlap C14 and C18`.

Reviewed commit: `25124549808fa1fdde4682d7550b5732ad720c39`.

Proof blob: `d94c7f7d3e34efd89ac96cd66af67c7080a1f7b7`.

Checker blob: `25fe6bc35d14841427bf9d83aa1b26e2d858f786`.

The pinned files were extracted with `git archive` and replayed with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_schur_derivatives_dec21.py
PASS 25724 exact assertions
```

The finite replay checks the dimension-free symmetrized polynomial products,
all Leibniz contraction splits, mixed contractions, nonpositive cross terms,
Schur graph identities, chiral compression and Hermiticity, accidental zeros,
exterior fourth powers, inverse costs, and truncation powers.

The polynomial estimate is dimension-free under its stated hypotheses of
fixed degree and fixed output count. The proof correctly excludes the false
volume-dependent full-trace route. Its contraction argument controls every
mixed Leibniz split by the operator norm of the middle flattening, and the
compactness contradiction is applied with fixed output count. The resulting
constant need not be uniform in an increasing number of outputs, which is not
the claimed regime.

The fixed-low-space construction is well typed. The Riesz derivatives end in
`R_zeta P`, so the low finite-rank end permits repeated application of the
low-derivative Hilbert sum. The inverse square root is expanded only to the
fixed required order. The graph map uses the hard resolvent on `Q`, and the
same weighted derivative estimate applies to its ordered noncommutative
products. Chiral reduction gives the displayed relation between the graph
map and the Schur complement.

The quartet norm and exterior-power identities include forced and accidental
zeros. After the `N^(-eta)` rescaling, the truncated response tensors are
bounded by `H` and `H^4` through the fixed dimension polynomial estimate.
Terms above the truncation order are controlled by the finite exterior
expansion. The response bounds therefore retain the stated `N^{-2r eta}`
weights without an unaccounted dimension factor.

No finite dimension, noncommutative derivative, graph factorization, chiral,
zero-mode, or truncation-power defect was found. The result remains
conditional on the cited low-derivative Hilbert sum, fixed spectral gap,
Riesz contour, and finite-rank analytic continuation. The checker does not
prove those analytic estimates, and the polynomial constant is only uniform
for fixed output count and degree.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
