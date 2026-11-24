# Independent AI review of the replica and actual whitening interface

**24 November 2026. Reviewer: GPT-6 Astra Pro, compact agent
`/root/stage35_compact_covariance`, operated by Li Botao.**

Reviewed proofs by the response-pair agent:

- [`replica_swap_percolation.md`](../quartic/replica_swap_percolation.md).
- [`finite_range_whitening_and_actual_law.md`](../quartic/finite_range_whitening_and_actual_law.md).

This is a separately attributed AI review. It does not constitute human
refereeing, formal verification, or a decision to update the ledger.

## Verdict and scope

**Pass for the abstract replica inequality and its displayed first-block
scalar-law implementation.** The construction retains the complete compact
domain, the fine Pfaffian and exact normalized averaging kernel. Its final
coupling interval is positive and independent of volume. Together with the
reviewed curved moments, it gives the stated smooth-observable covariance
estimate under the actual positive lifted law.

To use it for C07 one must still supply the complete four-gluino coefficient,
its response derivative kernels, and the resulting rooted convolution over
every spin/color/position label. These two files alone are not an all-degree
connected logarithm theorem or a scale iteration. No C12/C13 closure is
inferred here.

## Replica identity and connectivity

The minimum over all site swaps is a nonnegative, individually swap-invariant
factor. Its complement has exactly the full-support exchange invariance
needed for an open hyperedge. The conditional open probabilities are
therefore exact; a forbidden hybrid of a hard compact factor opens that
support with probability one. The product reference is essential and is
present in the actual application.

Given unordered pairs and open components, each component exchange is a
fair independent sign. Walsh expansion retains exactly the odd subsets
under simultaneous reversal. Parseval and the component oscillation bound
give the factor `1/2` in the covariance inequality, including complex
bilinear covariance. The proposed oscillations dominate changes on every
hybrid, so they depend only on the unordered pair data required in this
conditional argument.

The labels can be realized with uniforms independent of both fields. A
short support is then covered either by a ball rooted at a bad site or
by its uniform small-bond label. Joint bad-site tails for the two replicas
cost `(2p)^k`; they are not treated as conditional probabilities. Joint
occurrence of distinct bad centers and distinct uniform labels has the
product upper bound used in the path count. A simple hyperedge path uses
each label once. Extending its numerical sum to repeated labels only adds
positive terms and does not require a false probability product for such
repetitions.

The weighted connectivity series consequently has ratio `S_kappa`. The
fourth-moment use in the smooth-observable corollary is also correct:
the bound `32B/t²` for a replica difference gives `sqrt(32B)/t` after
Cauchy–Schwarz and the additional square root of the connection
probability.

## Complete linear change and actual-law checks

The nested-subset Hölder argument transfers simultaneous exponential
moments through an arbitrary full matrix with bounded absolute block row
and column sums. The inverse whitening need not have finite range. This
avoids falsely factorizing the transformed hard compact domain.

The action used for whitening is the actual gauge Hessian at the complete
lifted stationary mean. The relative stability theorem and
`g² A_2<=c` imply its eigenvalue interval `[c,2C+c]`, which lies in
`[c,32]`. The finite polynomial in `1-H/32` is positive and has least
eigenvalue at least `1/sqrt(32)`. It is therefore an exact invertible
change at every finite volume.

The fourth-power endpoint count controls the individual matrix-block
suprema. The displayed binomial-series tail and row bounds imply

\[
 \|T_N^{-1}\|_\eta\le2B_R,
 \qquad\|T_NHT_N-1\|_\eta\le2B_HB_T\epsilon_N.
\]

Both norms retain their entire matrices. The exact residual quadratic
is still an interaction; the polynomial is not substituted for the
physical covariance.

The choices of `L_N,D_N,r_N` grow at most linearly in `N` apart from
logarithms. The residual tail decreases exponentially. Thus the fixed
integer selection has no coupling/volume circularity. For that chosen
integer, the bad-ball contribution is at most `1/16` exactly as in
equation (13).

The transformed density includes the actual Haar factor, its hard
principal-ball boundary, the determinant of the full linear change,
all kernel normalizers, all extracted scalar values, the exact linear
term and every remaining Pfaffian atom. The hard factors are local
because the forward polynomial has finite range. The Gaussian product
is a reference measure, not a claim that the transformed compact
domain factorizes.

## Support and oscillation accounting

The long-Pfaffian support enlargement has at most `4 b_N |Y|` link
sites, at most `b_N` original roots for a new root, and diameter at
most `|Y|+2(R_N+2)`. Combining the factor four for an open bond with
these counts yields the displayed `64/a` bound. The chosen logarithmic
cutoff makes it at most `1/16`.

On short good supports, the underlying additive link increment is at
most `gB_T r`. The complete gauge Taylor remainder, Haar logarithm,
and nonconstant Pfaffian coefficient bounds are valid on the stated
common chart. The constants 1728, 24 plaquette incidences, and eight
kernel cell supports give a bound below the displayed `C_G`. The
coefficient norm of an atom after subtracting its mean value loses
the factor `t/s` as claimed. All source-independent constants remain
in the exact normalization.

Root enlargement, support size and diameter give the factor
`16 b_N² L_N^short exp(kappa D_N)` for these short terms. The residual
quadratic contributes at most its weighted row norm times `4r²`.
Singleton linear terms create no connections. Therefore the four
contributions are each at most `1/16`, giving `S_kappa<=1/4`.

## Remaining distinctions

The scalar law is positive and includes the full **fine** Pfaffian.
The retained coarse Pfaffian is not part of that positive law and must
be included when claiming a physical source-free gauge marginal.
Original-source orbit factors must remain in their independent Haar
integration; the coarse retained response is orbit invariant in the
fixed root frame, whereas an arbitrary marked fine-source response
need not be.

Pair covariance is a substantive new output. It does not itself prove
an analytic norm for all higher connected cumulants, normalized compact
defect activities, or their accumulation on a critical mass trajectory.
Those distinctions remain binding when scoring any downstream milestone.

## Evidence inspected

Both complete proofs, the curved relative stability and marginal moment
inputs, and the compact atom/source bounds were read. The review checks
the algebra, finite support geometry, exact probability representation,
and order of uniform constant choices. No finite test was used as a
substitute for those arguments.
