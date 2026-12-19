# Review: `overlap_cut_average_dec19.md`

Reviewed source at full commit pin
`38e720e02f6993c4cb499f5c23cc7b9daa000bc6`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_average_dec19.md`.
The note uses graph source `9419f540eaf71021c0d101e2707a65c05f25d8d4`
and input main `859831affc8a35d4a4a461713a7fb379eba04ca4`.

## Verdict

The paired determinant estimate and the entropy-weighted finite-graph
count are algebraically consistent, conditional on the preceding mixed
and graph estimates. The original gauge-integral sewing in §3 keeps the
input fields untruncated and uses a positive lower bound on the crossing
weight. No contraction/purity or Haar-factorization error was found.
The conclusion remains conditional on the imported Wilson/locality
hypotheses and does not by itself close the physical-source milestone.

## Checks

For independent rank-one graph projections,

\[
\mathbb E|\det(G_A^\dagger G_B)|^2=\operatorname{Tr}\rho^2.
\]

On the excluded event, one singular value below `N^{-10}` gives

\[
|\det O|^2\le N^{-20}\|\bigwedge^{D_*-1}O\|_{\mathrm{HS}}^2.
\]

The contraction expansion has at most `(2D_*)^2` ambient basis pairs,
and Hilbert--Schmidt Cauchy--Schwarz bounds each expected term by
`Tr rho^2`. With `D_*<=C N^4 log N`, the relative discarded factor is
`C N^{-12}(log N)^2`, which is below `1/2` for large `N`; the use of
`Tr rho^2` is therefore genuinely relative, not an absolute estimate.

The cost argument counts both negative occupation and positive vacancy.
For a graph column, each equals one quarter of the squared defect
`||(1-V_A^dagger)v||^2`. The level weights `i/j_0` give the stated
`C N^3 j_0` entropy term, and Markov plus the finite wedge count yields

\[
\operatorname{Tr}\rho^2\ge
\frac14\exp[-2L_*-C N^3j_0].
\]

In §3 the same-bin restriction is a lower bound for the positive vacuum
integral, not a replacement of the reflected field law. Chord agreement
in the boundary layers makes the crossing plaquettes near identity, so
the crossing weight has a positive lower bound; the Wilson factor causes
no adverse lower bound because the chosen near-identity collar is fixed
and `beta>=0`. The two independent internal integrations produce the
square of the half mass, and the graph lower bound supplies the required
relative determinant factor.

The pair is admitted through the mixed collar estimate, and that
estimate is valid only under the exact mixed Schur/locality hypotheses
already recorded in `cut_mixed_review.md`. The note does not claim a
mixed-field mass gap or physical-source closure.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
