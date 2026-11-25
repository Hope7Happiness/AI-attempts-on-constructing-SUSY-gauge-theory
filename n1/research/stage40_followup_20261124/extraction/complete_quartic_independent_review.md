# Independent AI review of the complete compact quartic bound

**24 November 2026. Human operator: Li Botao. Reviewer: ChatGPT,
GPT-6 Astra Pro, hierarchical-source/extraction agent.**
The response-pair agent authored the proof. This is a separately tasked
AI review, not external human refereeing or formal verification.

Reviewed file:
[`complete_compact_quartic.md`](../quartic/complete_compact_quartic.md),
together with the actual-law and replica constructions reviewed in
[`finite_whitening_independent_review.md`](finite_whitening_independent_review.md)
and [`replica_swap_independent_review.md`](replica_swap_independent_review.md).

## Verdict and unchanged C07 scope

The complete fourth-density identity, all three connected pairings,
uniform full-compact response-pair separation, and the explicit rooted
quartic bounds pass this independent mathematical review. The proof
uses the actual lifted conditional law required to generate the coarse
Grassmann density. Its scalar body contains the complete fine Pfaffian,
and its dependence on the actual normalized 81-path kernel is exact.

The un-factored fourth density coefficient also contains the disconnected
product of two quadratic coefficients. The proof derives that complete
coefficient, then factors the complete averaged quadratic Gaussian
**as an exact identity**, retaining the residual exponential of all
higher degrees. The local-vertex bound concerns the resulting connected
quartic. This is the generated four-gluino interaction in the unchanged
C07 title and criterion; it is not a false connected bound for a
disconnected product, nor a replacement of the density by its mean
Dirac matrix.

The physical scalar gauge functional after retained integration has its
additional complete retained Pfaffian and its own normalization. These
are explicitly present in equations (16)–(17). The covariance theorem
is not transferred to that distinct functional without a comparison.

The actual curved simultaneous-moment input is separately proved and
reviewed in the integration packet; this review does not relabel it
as a consequence of a GOOD-region estimate.

## Complete tensor calculation

The Grassmann logarithm of the normalized density has constant
coefficient zero and exists algebraically. Its fourth coefficient is
the full alternating sum of the three covariances. Subtracting that
logarithm to define the interaction gives exactly the signs in (6).
Every covariance is bilinear, so no Hermitian or positive scalar
contraction has been substituted for a complex tensor component.

The derivative estimate uses the full block identity
`partial_e D_out=3QG(partial_e D_W)GQ^dagger` in the actual forest
coordinates. The earlier midpoint response estimate is valid for any
nonforest link; moving to initial vertices costs the extra exponential
already present in `A_D`. Duhamel differentiation after the full
linear change remains bounded for arbitrary real hybrids because the
resulting group exponentials are still compact. The two endpoint
distances are paid by `2 beta<=eta` in the complete weighted column
sum of `T_N`.

The replica bound at `S_kappa<=1/4` gives
`sqrt(32B)/(t sqrt(3))` before the squared response constants. This
agrees with the displayed `C_0`; the factor comes from
`2 sqrt(1-1/4)=sqrt(3)`.

For the rooted convolution, the five distances form a connected
network containing all four external roots. Spending the tree weight
leaves exponent at least `gamma` on each of those edges. The three
external coarse sums are bounded by `S_gamma^3`; the two complete
link-anchor sums are bounded by `(4S_gamma)^2`. The three alternating
pairings therefore give exactly

\[
 3\cdot 4^2 S_\gamma^5 C_0 g^2
       =48C_0S_\gamma^5g^2.
\]

Minimum-distance periodic sums are bounded by the corresponding cover
sums, and the internal norm is the full four-linear spinor/color norm.
The additional `12^4` converts it to the sum of every tensor entry;
it is not a selected tensor channel.

## Original sources and the second rooted bound

The canonical marked coefficient norm in this calculation is distinct
from the preceding full four-linear tensor norm. It sums absolute
quartic monomial coefficients at their positive generator radii, with
an actual marked endpoint anchored at the chosen root and the tree
weight on all four marked endpoints. The author file now explicitly
defines this convention before (15), resolving the requested clarification
and preventing the two norms from being mixed.

The covariance oscillation estimate applies separately to every
coefficient and can then be summed absolutely. Each transformed atom
has combined gauge/orbit support size at most `5b_N|Y|`; at any fixed
expanded root there are at most `b_N` possible original fine roots.
Orbit variables have independent singleton components in the scalar
law and are still included in the coefficient covariance. They may
produce a local contribution of order one, so the source theorem
correctly does not claim that this contribution has a factor `g^2`.

The factor calculation in (15) is:

- assigning the anchored mark to either input atom cancels the
  coefficient `1/2` in the fourth logarithm;
- the oscillation covariance and the connection bound give `8/3`;
- summing the second atom through its expanded root costs `b_N J_2`;
- summing the first atom's possible connection sites costs
  `5b_N|Y|`, and `|Y|e^(nu|Y|)<=e^(a|Y|)/(a-nu)`;
- the combined site sum is `T_(kappa-nu)` and the two finite
  connectors cost `exp[2nu(R_N+2)]`.

Thus the coefficient is exactly `(8/3)*5=40/3`. No second factor
`|Z|` is needed: its expanded-root sum is already bounded through
the rooted input norm. Both source cross terms and coincident source
contacts remain in the same actual Haar expectation.

## Excluded conclusions

This establishes the one-step compact quartic locality statement at
the stated positive coupling/curvature rectangle and signed bare-mass
interval. It does not establish all higher connected gauge cumulants,
the complete C13 extraction, an interacting next-step input theorem,
scale accumulation, critical mass tuning or a physically normalized
continuum source hierarchy. Those exclusions are necessary and are
retained by the proof.

No additional numerical check was needed for these analytic identities
and estimates; none is claimed by this review.
