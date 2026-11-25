# From the 25-point assessment to a coherent 30-point route

**24 November 2026. Milestone map 1.0.0: 75 milestones, 100 points.**

This research packet supplies fifteen new closing proofs on the existing
Wilson--Majorana route, and one on the native four-corner route. The
unchanged map therefore supports the following assessment, subject to
the publication's pinned ledger and final accounting validation:

| Route | Previous score | Newly closed weight | Result |
|---|---:|---:|---:|
| Native original | 24 | 0 | **24/100** |
| Native four-corner | 25 | 1 | **26/100** |
| Wilson--Majorana | 15 | 15 | **30/100** |

The headline is the maximum of coherent route scores. No native point
is included in the Wilson total. The map's weights, milestone titles,
acceptance statements, dependencies and route definitions are unchanged.
These are proof-obligation scores, not percentages of a known proof's
length, probabilities of success, or estimates of elapsed work.

## What the thirty points establish

A lattice first replaces spacetime by a finite collection of sites and
links. The gauge integral is over compact SU(2) matrices on all links;
the Majorana integral is a finite Grassmann integral. Keeping sources
means keeping every coefficient that represents an insertion of the
original fields. A vanishing source-free Pfaffian does not make all
those coefficients vanish: insertions can saturate its kernel.

The Wilson route already had a positive transfer construction and a
physical source interface. This packet supplies exact gauge and axial
identities, an all-configuration fine-fermion gap, the complete fine
determinant and source estimates, an exactly normalized physical block,
its repeated source contacts, a temporary-mass comparison, one-loop
matching, a complete density norm, and the actual regulated current
and source identities. All use the common model in
[scope_and_packets.md](wilson/scope_and_packets.md).

Exact blocking integrates fine variables while retaining coarse fields
and every original source coefficient. Gauge integration generates
four-fermion and higher terms, so the retained action cannot be replaced
by a quadratic mean. The proved fine gap belongs to the operator in
this exact conditional integration. Its compensating coarse variables
remain present; it is not a mass gap for the physical gluino.

The next construction must control the interacting output through an
unbounded number of scales on a properly tuned mass/coupling trajectory.
The present density norm has explicit extensive losses, and the
compact-fiber saddle expansion has fixed-volume remainder constants.
Neither supplies that induction. The continuum limit and supercharge
algebra still have zero completion points.

## Exact new Wilson credit

Every entry below is one point per listed identifier. The independent
reviews and full claims, including their exclusions, accompany the proofs.

| Milestones | Points | Closing proof and separate review |
|---|---:|---|
| A08 | 1 | [Full Haar identity](wilson/haar_identity.md); [block/norm review](infrared/wilson_block_norm_independent_review.md) |
| A09 | 1 | [Center and explicit axial breaking](wilson/axial_mass/center_axial_law.md); [independent review](wilson/fine/axial_mass_independent_review.md) |
| C01, C02 | 2 | [Actual fine gap, locality and trace ideals](wilson/fine/gap_and_locality.md); [coordinating review](wilson/fine_independent_review.md), [separate review](wilson/fine/perturbative_independent_review.md) |
| C03 | 1 | [Complete determinant vertices and remainder](wilson/fine/determinant_local_norm.md); same two fine-packet reviews |
| C04 | 1 | [All fine source degrees on the common domain](wilson/fine/source_module.md); same two fine-packet reviews |
| C05, C06 | 2 | [Normalized physical blocking and composition](wilson/exact_blocking.md); [independent review](infrared/wilson_block_norm_independent_review.md) |
| C08 | 1 | [Thermal normalization and temporary-mass endpoint](wilson/axial_mass/thermal_mass_endpoint.md); [independent review](wilson/fine/axial_mass_independent_review.md) |
| C09 | 1 | [Actual compact one-loop matching](wilson/ward/compact_one_loop.md); [independent review](wilson/one_loop_independent_review.md) |
| C10 | 1 | [Complete interaction/source norm](wilson/joint_density_norm.md); [independent review](infrared/wilson_block_norm_independent_review.md) |
| E01 | 1 | [Actual thermal operator channels](wilson/ward/thermal_channels.md); [independent review](wilson/fine/ward_independent_review.md) |
| E02, E06 | 2 | [Bare current and full finite-source Ward identity](wilson/ward/current_and_ward.md); same independent Ward review |
| E04 | 1 | [Every link derivative and zero-, two-, four-position minor](wilson/ward/source_link_derivative.md); same independent Ward review |
| **Total new Wilson credit** | **15** | **Existing 15 plus new 15 equals 30** |

## Quantitative anchors

On every compact gauge configuration and for bare mass
`|m| <= 1/2592`, the covariant average over all 81 sites of a
three-to-one cell obeys

\[
 \|\lambda\|^2\le
 648\sum_\mu\|(T_\mu-1)\lambda\|^2+\|Q\lambda\|^2.
\]

Here `T_mu` is the original covariant shift, and `Q` is the
coisometric forest average with coefficient `1/9`. The actual
fine operator is the Wilson matrix plus `Q^dagger Q`, so

\[
 \operatorname{Re}(D_W+Q^\dagger Q)\ge\frac1{2592},
 \qquad\|(D_W+Q^\dagger Q)^{-1}\|\le2592.
\]

The same bound holds for the adjoint inverse. The complete physical
kernel has mean `Q lambda/sqrt(3)` and precision `3C`, where `C`
is the fixed Majorana charge matrix. Its oriented Berezin prefactor
is `3^(-6 Vc)`, with `Vc` the number of coarse sites. At scale
`b=3^j`, its accumulated contact covariance coefficient is exactly
`(1-b^(-1))/2`. These constants are verified by the full source
composition, including coefficients with zero scalar part.

For `V` fine sites and Wilson gauge parameter `beta`, the ordinary
antiperiodic thermal partition satisfies

\[
 Z_m\ge e^{-12\beta V}(m+1)^{6V}
      \ge e^{-12\beta V}(1-1/2592)^{6V}>0.
\]

Individual physical Pfaffians need not be positive. This integrated
bound, complete Pfaffian-minor estimates and the single auxiliary
trajectory `m_N=N^(-N^5)` give the fixed-source mass comparison error
at most `N^(-N^5/2)` beyond the stated family-dependent threshold.
This compares masses at the same cutoff; it does not tune the
interacting renormalized gluino mass.

The gauge-plus-ghost and adjoint Majorana logarithmic contributions
are respectively `-22/3` and `+4/3`, hence `-6`. The finite
scale-three matching also includes the difference of the actual
regulator matching constants. That difference is retained. The
coefficient six belongs to the massless perturbative branch, not
to a continuum limit with fixed nonzero dimensionless mass.

The thermal coordinate group has `3! * 2^3 * 2 = 96` elements.
Its current-breaking basis has two dimension-seven-halves
operators, twelve derivative operators of dimension nine halves,
one cubic-gluino operator of dimension nine halves, and two mass
descendants at nonzero mass. Electric and magnetic channels remain
distinct. The exact current identity retains the Wilson term,
product and Bianchi defects, all source contacts and the thermal
seam. No conserved continuum current is asserted.

## Native progress and the reason its score stops at twenty-six

[Compact one-loop matching](perturbative/compact_one_loop.md), with
[its independent review](infrared/compact_one_loop_independent_review.md),
closes native four-corner C09. Its original-action counterpart still
needs its own anisotropic matching analysis.

The other native results are retained as partial progress:

* [Actual admissible-fiber geometry](admissible_fiber_geometry.md):
  the log-coordinate domain is nonconvex at arbitrarily small
  thresholds. A bulk Hessian bound alone is insufficient.
* [Full-fiber Poincare estimate](gauge/actual_fiber_poincare.md) and
  [simultaneous bad-link tails](gauge/joint_bad_link_tail.md): genuine
  volume-uniform bounds for the stated lifted law. They leave the
  connected physical source norm and general coarse complement open.
* [Product-ball covariance](gauge/product_ball_covariance.md) and
  [critical Gaussian extraction](gauge/critical_gaussian_extraction.md):
  useful restricted or preliminary integration statements, with the
  missing whole-fiber interaction bound explicitly identified.
* [Thin-edge covariance](perturbative/thin_edge_covariance.md): the
  actual repeated edge-product observable has growing free transverse
  covariance and cannot be identified with a stationary cell average.
* [Complete source mass envelope](infrared/full_source_mass_envelope.md):
  the full exterior source norm equals a positive finite-rank-mass
  weight. A cutoff-uniform bound on its integrated partition ratio
  remains unproved; the reduction earns no C14 completion credit.

The new main results through
`58662c2ce8138f5fac997b37a116c6de782aa406` are incorporated and
assessed in [the first upstream review](infrared/upstream_scope.md)
and [the second upstream review](infrared/upstream_second_scope.md).
The constructed neutral paired-mode event has a calculated
probability; the total probability of unrestricted paired modes
remains undetermined. Local raw charge/energy control does not
replace the complete normalized physical source bound.

## The seventy remaining points on the thirty-point route

| Category | Earned | Remaining | Essential unresolved conclusion |
|---|---:|---:|---|
| A: finite definition | 10/10 | 0 | Closed within the recorded finite regulator scope |
| B: physical source interface | 7/10 | 3 | Interacting zero-mass trajectory and common limiting prescription |
| C: ultraviolet construction | 9/25 | 16 | Actual gauge integration, all generated interactions, physical source control and uniform induction |
| D: interacting continuum theory | 0/20 | 20 | Convergent full source hierarchy, interaction witness and spacetime reconstruction |
| E: renormalized currents | 4/20 | 16 | Removal of the complete defect, renormalized insertions, collisions and stress tensor |
| F: supercharges and vacuum | 0/15 | 15 | Operators on a common domain, all anticommutators and the vacuum statement |
| **Total** | **30/100** | **70** | |

The concrete next targets are B08, the C07/C11/C12 gauge-integration
chain, C14, and E07/E08. Completing a finite Ward identity does not
pay for its limiting defect estimate. Completing a local norm does
not pay for the interacting induction.

## Verification and review

The exact certificates in this directory cover only their executed
finite identities: group and Clifford algebra, full exterior source
coefficients, Pfaffian derivatives, normalized blocking, and the
explicit boundary constants. They do not certify analytic estimates
by numerical sampling. The mathematical scope is recorded in the
separate reviews and [final accounting review](final_accounting_review.md).
The canonical current scores and immutable proof pins are in
[the milestone ledger](../../milestones/ledger.json), with its
[generated assessment](../../milestones/assessment.json).
