# Independent review of the low-overlap derivative proof

Issue #305, `adjoint overlap C14 and C18`.

Reviewed commit: `be922047015c9b7e7fec8e3e7df603d1331f013a`.

Proof blob: `498006c1ff0019da0e27ed3b60eee92b1848cbd5`.

Checker blob: `d788e79038105b2681e28826b2509a2ece928965`.

The pinned files were extracted with `git archive` and replayed with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_low_derivatives_dec21.py
PASS 11587 exact assertions
```

The finite replay checks noncommuting rotation order, Haar and weighted
divergence, the round Yano identity, cutoff terms, transposed inverse weights,
ordered-list contractions, divergence exponents, square-root recurrence,
truncation powers, outer iteration cost, and the one-resolvent denominator.

The dimension factors are consistent. The low rank is fixed, derivative lists
are ordered, and equality of links in different derivative groups does not
create an extra permutation factor. One weighted inverse factor absorbs the
`N^2 ||R B_e||^2` cost, while the remaining link sums use exponential
separation and the summable `sum_e B_e^2` bound. The Riesz trace is kept
finite-rank by cycling a low resolvent factor, avoiding a volume-sized full
trace.

The noncommutative derivative order is preserved throughout. Raw rotations
are applied in the displayed ordered product, repeated axes are retained, and
the adjoint estimate follows from real derivatives and Hermiticity. The
Riesz contour remains on a fixed separating circle. Newton identities convert
the first fixed power sums into `B_0` without introducing a dimension factor.

The preliminary polynomial bound uses finite contour derivatives, iterated
forward differences, polynomial lower margins, and finitely many Haar
translations. The hard measure and gauge density changes are controlled on
the relaxed window. The weighted Bochner/Yano estimate has the correct
`d_i/d_j` and reciprocal weights, and the auxiliary margin cutoffs can be
removed by the stated super-polynomial convolution decay.

The cutoff differentiation is valid on `H>=N^(-A-1)`. The list estimate and
`K eta>A+2` control derivatives beyond the truncation order. The shrinking
iteration uses `I_r <= C sqrt(I_(r-1) B)`, and the exponent contraction over
`ceil(log N)` nested enlargements removes the preliminary polynomial cost.

No finite dimension, ordering, contour, Yano, cutoff, or shrinking-step
defect was found. The result remains conditional on the cited site estimate,
rotation bounds, cluster-tree spectral cutoff, hard-density regularity,
finite-rank Riesz continuation, and dominated-convergence removal of margin
cutoffs. It is explicitly a hard-measure estimate on a separated spectral
window and does not bound the Fisher information of the complete terminal-top
distribution.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
