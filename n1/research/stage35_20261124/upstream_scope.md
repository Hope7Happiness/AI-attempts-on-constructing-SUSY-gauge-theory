# Scope of the concurrent native updates

**Assessment pin:** `56d3c3d41039713b0c9928c83086028f0065b81b`.
**Previous main pin:** `5323d8e3349d61993fe19d54e489b2c99a237d4f`.

The nine intervening commits change fourteen files. Their contents have
been incorporated into this contribution, preserving the construction
roadmap in the two readmes. The assessment is of the pinned revision;
later main commits are not silently included in this score.

These results concern the original native regulator and its own
Majorana measure. They are not Wilson estimates. In particular a
native Ginsparg--Wilson identity does not hold for the Wilson operator
used in the new current and source packets.

## 1. Physical-ball trial spinors and mass insertions

[`local_gluino_mass_response.md`](../../local_gluino_mass_response.md)
constructs physical-ball trial spinors by the stated index comparison,
transfers their spectral weight to the original site operator, and
obtains a nonzero lower bound for a particular complete eight-gluino
expectation. It keeps the prescribed source contact and discusses the
balanced kernel strata. Its two separated insertions and two integrated
insertions must not be confused with a theorem for every independently
specified source.

The same note studies the conditional response to a positive physical
measurement mass, a comparison of dynamical mass endpoints, and a
vacuum subtraction on bounded reconstructed connections. Its text
explicitly distinguishes a conditional second derivative from the
second derivative of the full gauge-integrated logarithm: the latter
also contains a gauge covariance. A bound on one conditional term
does not remove that covariance. Its affinity comparison also retains
a partition ratio that has not been bounded in the direction needed
for the proposed conclusion.

The strengthened spatial index calculations in
[`position_space_index.md`](../../position_space_index.md) are useful
infrared input. They do not provide cutoff-uniform upper bounds for
the complete normalized source hierarchy, its convergence, or an
extremal physical vacuum.

## 2. Positive source determinants

[`gluino_source_determinant.md`](../../gluino_source_determinant.md)
compares two separated positive chiral source profiles while retaining
the exact remaining low-energy determinant and the gapped factor.
It treats overlapping profiles separately: their local quartic mass
term cannot be omitted. The later coefficient comparison retains all
neutral degrees and balanced saturation sectors, with its error
normalized by the positive sourced polynomial at the stated radius.

That normalization is a meaningful source comparison. It is not an
upper bound on the ratio of that positive sourced polynomial to the
massless physical partition. The missing ratio is precisely part of
the retained-source obligation. Likewise, the finite-energy weight
and its nonzero lower bound do not establish convergence of the
remaining determinant after refinement.

## 3. Consequences for the unchanged milestone map

| Obligation | Contribution at this pin | Still needed for completion |
|---|---|---|
| Native C14 | Physical-ball spectral weight, positive probe identities, and separated coefficient comparisons | The complete physically normalized infrared upper bound under this route's own gauge law |
| Native D01--D04 | Additional exact identities and lower/comparison estimates | One common convergent normalized distributional hierarchy |
| Native D05 | A nonzero eight-gluino observable | A proved interacting continuum witness in that hierarchy; a nonzero even composite alone can also occur in a Gaussian theory |
| Native E05 and related local subtractions | Further source-dependent high-energy comparisons | These do not supply an additional point for an already complete subtraction obligation |
| Wilson milestones | No automatic transfer | A separate Wilson proof or an established source-complete equivalence of regulators |

No native status or point is changed on the strength of these
fourteen files. Their hypotheses remain attached to the individual
arguments. The new Wilson E03 and E05 assessments use the independent
proofs in `currents/`, not these native comparisons.

## 4. What was checked here

This is a scope assessment and synchronization of the exact upstream
files. It is not a rederivation of every index, heat-kernel, or
reconstruction theorem invoked upstream. The new finite verification
programs in this stage check their own specified algebraic identities;
they do not certify the upstream analytic constructions.
