# Final independent proof-scope and accounting review

**24 November 2026. Reviewer: the gauge/fine-operator research agent.**

**Decision:** the reviewed new proof packets support the proposed
research-evidence scores **native original 24, native four-corner 26,
and Wilson–Majorana 30**, under the unchanged map version 1.0.0.
The coherent headline is their maximum, **30/100**. It is not their
sum or the union of results from different regulators.

This file is the proof-scope decision to be pinned by the proof commit.
**Comparison with the subsequently updated machine ledger is pending
at the time of this review.** The baseline arithmetic and proposed
same-route dependency closure have been checked; the future ledger's
contents and generated totals have not yet been checked. The completed
machine comparison must be recorded separately in
`n1/milestones/scope_audit.md` after that ledger update exists.

## 1. Fixed baseline and exact arithmetic already checked

The baseline used for this review is local commit
`68717fa9894e251a1a54a05420e1c99e1ee53187`, specifically its
`n1/milestones/ledger.json`. I read that JSON directly from the Git
object, counted all **75** milestones, and summed their weights to
**100**. Its three route totals are 24, 25 and 15 respectively.

The proposed additions are:

| Route | Baseline | Newly complete fixed milestones | Added weight | Proposed total |
|---|---:|---|---:|---:|
| Native original | 24 | None | 0 | 24 |
| Native four-corner | 25 | C09 | 1 | 26 |
| Wilson–Majorana | 15 | A08, A09, C01, C02, C03, C04, C05, C06, C08, C09, C10, E01, E02, E04, E06 | 15 | 30 |

Every listed new gate has weight one in the baseline. The additions
therefore give exactly

\[
25+1=26,
\qquad
15+2+4+2+1+1+1+4=30.
\]

The category sums obtained from the baseline weights and precisely
those proposed status changes are:

| Category | Available | Native original | Native four-corner | Wilson–Majorana |
|---|---:|---:|---:|---:|
| A: finite definition | 10 | 10 | 10 | 10 |
| B: physical source interface | 10 | 1 | 1 | 7 |
| C: ultraviolet construction | 25 | 8 | 9 | 9 |
| D: interacting continuum theory | 20 | 0 | 0 | 0 |
| E: currents and contacts | 20 | 5 | 6 | 4 |
| F: charges, algebra and vacuum | 15 | 0 | 0 | 0 |
| **Total** | **100** | **24** | **26** | **30** |

These are fixed weights of completed proof obligations. They do not
measure a probability of ultimate success, elapsed work, or a known
fraction of the full continuum proof. All D and F gates remain open.
The E points displayed here are preparatory exact statements; they
do not establish a renormalized conserved supercurrent.

## 2. Same-route dependencies already checked

I formed each proposed complete set by adding only the listed IDs
to that route's baseline complete set, then checked every dependency
of every complete milestone against the same set. No dependency is
missing. For the newly completed Wilson gates the checked lists are:

| Gate | Required fixed dependencies |
|---|---|
| A08 | A02, A06 |
| A09 | A03, A04 |
| C01 | A05 |
| C02 | C01 |
| C03 | C01, C02, A05 |
| C04 | C03, A04 |
| C05 | A04, A06, C01 |
| C06 | C05, A09 |
| C08 | A04, A07, C01 |
| C09 | A05, C05 |
| C10 | C04, C05 |
| E01 | A01, A09 |
| E02 | A04, A07 |
| E04 | E02, A04, A08 |
| E06 | E02, E04, A04 |

The new native four-corner C09 likewise has both A05 and C05
complete on that route. No native theorem is used to fill a Wilson
dependency, and no Wilson positivity theorem fills a native gate.

## 3. One compatible Wilson model

The common prescription is
[`wilson/scope_and_packets.md`](wilson/scope_and_packets.md):
all compact fundamental SU(2) links with probability Haar measure,
the ordinary Wilson plaquette action, one complete adjoint Majorana
field with Wilson parameter one, and

\[
|m|\le1/2592,
\qquad \kappa=\frac1{2(m+4)}\in(0,1/6).
\]

The common boxes have three equal spatial periods, periodic spatial
fermions, periodic gauge links, and antiperiodic temporal fermions.
Blocking periods are divisible by three. Temporal gauge holonomies
remain integrated, so the physical normalization is the ordinary
thermal trace. The old fixed-spacing zero-temperature and spatial
limit statements retain their original order of limits; none is
silently interchanged with mass removal or spacing convergence.

The hopping-field rescaling and its partition factor occur throughout:

\[
\lambda=\sqrt{2\kappa}\,\chi_{\mathrm{hopping}},
\qquad
Z_{\mathrm{hopping}}=(2\kappa)^{6V}Z_{D_W}.
\]

Every original hopping source has the inverse square-root factor.
The actual block uses all 81 spinors per cell, coefficient \(1/9\),
mean \(Q\lambda/\sqrt3\), and precision \(3C\). Its canonical
and oriented coarse measures agree exactly through

\[
\frac{d\chi}{\operatorname{Pf}(3C)}
=3^{-6V_c}d_C\chi.
\]

The auxiliary restrictions used in individual conclusions are
compatible subcases of that model, and have not been confused:

- A09 defines arbitrary closed external center backgrounds before
  normalization. Positive physical normalization is used only in the
  trivial external background.
- C01–C04 use the entire compact real gauge domain and one common
  complex chart. Their only inverse is the gapped fine operator.
- C08 compares masses at each fixed cutoff on
  \(\beta_N=4\log N/K\). Its source-independent auxiliary mass
  sequence is not an interacting critical-mass theorem.
- C09 gives the local one-loop coefficient on the massless
  perturbative branch, with its explicit physical infrared
  prescription. It does not assert that coefficient uniformly for a
  fixed nonzero dimensionless bare mass sent to infinite physical mass.
- E01 uses the actual 96-element thermal coordinate group, not
  time-space exchange symmetry. E06 keeps all four spinor-parameter
  components with their thermal continuation and explicit seam term.

No physical mode, source coefficient, kernel saturation, or induced
Grassmann degree is removed. A positive fine Pfaffian is not taken
as positivity of a physical background Pfaffian.

## 4. Reviewed evidence and distinct mathematical claims

| New Wilson gates | Reviewed evidence and separate scope review | Distinct conclusion credited |
|---|---|---|
| A08, C05, C06, C10 | `wilson/haar_identity.md`, `wilson/exact_blocking.md`, `wilson/joint_density_norm.md`; review `infrared/wilson_block_norm_independent_review.md` | Full-density Haar differentiation; actual normalized joint block; exact repeated composition and axial transport; independently defined complete density norm |
| A09, C08 | `wilson/axial_mass/`; review `wilson/fine/axial_mass_independent_review.md` | Exact center/axial laws with Wilson breaking; normalized all-source temporary-mass endpoint |
| C01–C04 | `wilson/fine/`; reviews `wilson/fine_independent_review.md` and `wilson/fine/perturbative_independent_review.md` | All-field fine gap; exponential locality and trace ideals; full all-order local determinant; complete sources on the same domain |
| C09 | `wilson/ward/compact_one_loop.md`; review `wilson/one_loop_independent_review.md` | Complete one-loop coefficient and bridge to the actual compact fiber, with finite matching constants retained |
| E01, E02, E04, E06 | `wilson/ward/`; review `wilson/fine/ward_independent_review.md` | Actual-symmetry channel list; current divergence with force and defect; differentiated full minors; one complete regulated finite-source Ward functional |

The fine gap and locality are separate fixed gates, as are a complete
fine Gaussian source theorem and equality after the remaining gauge
fiber integration. Exact repeated composition does not imply a
uniform interacting induction. The complete norm keeps its extensive
input bound, and its local small-activity conclusion has explicit
hypotheses. Actual critical input has not been shown to satisfy those
hypotheses. Thus C10 does not covertly claim C11 or C12.

The first four determinant vertices now appear explicitly in
equations (14a)–(14b), including both nonlinear averages. The source
norm distinguishes its real inverse bound from the doubled common
complex-chart bound. These explicitness corrections are part of the
reviewed packet.

The final E04 addition is an actual full Wilson example, not only a
generic skew-matrix example. At identity links and positive mass in
the common interval, fixed off-color rows give

\[
P_2(1)=0,
\qquad XP_2(1)=\frac{i}{2}\,\mathcal W_0\ne0,
\]

where \(\mathcal W_0\) is the complete thermal Wilson Pfaffian
product. I checked the physical inverse differentiation at this
nonsingular base point, the pinned spin entry, the adjoint color sign,
and the full product multiplicity. The global derivative formula
still uses only minors and the gapped fine inverse. This example
does not contradict the separate bare-zero result: there, kernel
fields are full four-spinor parallel color sections, and the first
link derivative of a two-source coefficient vanishes on kernel
strata. Both statements remain explicit.

For C09, the accepted coefficient is six. The finite first-step
matching includes the difference of regulator-dependent finite
constants. The fixed-volume compact saddle expansion is the required
bridge to the actual integral; it is not being assigned the stronger
uniform remainder or many-scale conclusions of later gates.

## 5. Native accounting and unscored advances

The separate review
[`infrared/compact_one_loop_independent_review.md`](infrared/compact_one_loop_independent_review.md)
accepts C09 only on the native four-corner route. The original
based-plaquette route has additional marginal tensor questions and
receives no point from that proof.

The new native full-fiber Poincaré inequality, simultaneous bad-link
tail, restricted spatial covariance and critical Gaussian extraction
are genuine proved advances within their displayed hypotheses.
They do not supply the complete full-fiber connected source norm or
the uniform complement estimate. The thin-edge covariance obstruction
also remains relevant to any proposed repeated reference family.
Accordingly none of these partial results adds a fractional score.

The two upstream scope reviews in `infrared/` retain the original
native low-energy question. The latest local charge and neutral-packet
calculation concerns raw curvature and a specified packet set, not
the full physically normalized source hierarchy. Its probability is
only a lower bound for the unrestricted paired-mode event. C14,
D01, D05, E07 and B08 remain open. No upstream native result is
transferred to Wilson merely to reach the proposed total.

## 6. Publication and pending machine comparison

This decision uses reviewed research evidence, including the already
pinned open transfer/source contributions. It does not state that
all supporting proofs are merged into main. The main-only total must
be computed separately from actual evidence locations.

The following checks have been completed here:

1. Exact baseline count, total weight, route totals and category sums.
2. Exact proposed additions and their fixed baseline weights.
3. Every proposed complete milestone's same-route dependencies.
4. Common parameter, boundary, normalization and source conventions.
5. Separate independent acceptance reviews and the exclusions above.
6. Final actual-Wilson E04 example and its distinction from bare-zero
   physical kernel strata.

The following checks are **pending the root's ledger update**:

1. Equality to the baseline of all milestone IDs, titles, acceptance
   statements, weights, dependencies and category assignments.
2. Equality of all category definitions, route definitions and per-item
   route keys; no new route or revised obligation may be hidden in a
   status update.
3. Exact agreement of the changed complete sets with the additions
   listed in Section 1, with no extra completion or removal.
4. Pinned closure evidence, generated route/category totals, the
   separately reported main-only total and validator success.

That later comparison will use the same baseline commit and will be
recorded in `n1/milestones/scope_audit.md`, without rewriting this
proof-commit decision to imply that an unavailable ledger was already
checked. No external human refereeing or formal analytic proof
verification is claimed.
