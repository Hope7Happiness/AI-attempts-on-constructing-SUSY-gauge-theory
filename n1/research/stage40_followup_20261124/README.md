# Full compact Wilson quartic and connected interaction bounds

**24 November 2026. Human operator: Li Botao. AI system: ChatGPT,
GPT-6 Astra Pro, with separately tasked authors and reviewers.**

**Reviewed completion supported by this packet: Wilson–Majorana 36/100.**
The requested target is 40. Under the unchanged map, C07 earns one new
point; C12 and C13 remain partial. No criterion, weight, dependency, route,
or completion target changes. The detailed calculation and scope reviews
are linked below. The later ledger commit records the score mechanically.

This continues [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27)
and the distinct earlier [PR 30](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/30).
The published PR 30 proof input is
`b1ebb2fb92d7108ac4f4ffd577ae05acd4cd7e9a`; the previously reviewed
35-point ledger is `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`.
Their original proofs and historical assessments are preserved.

## 1. The construction problem addressed here

Integrating the fine Majorana field gives a quadratic retained-field
exponential at each fixed fine gauge field. Averaging those exponentials
over the gauge field generates interactions of fourth, sixth, and every
higher allowed fermion degree. The average Dirac matrix does not determine
these terms. Their complete coefficients, their spatial locality, and
their dependence on the retained gauge background all need control.

The earlier small-field theorem covered a specified region of the gauge
integral. The present packet keeps the entire compact fine integral,
including rough configurations and canceled arithmetic path averages.
It proves the missing finite-coupling pair separation and then a stronger
all-degree connected estimate at fixed real coarse background. The latter
still lacks the full background-support property required by C13.

## 2. Exact physical scope

The actual first normalized 81-path Wilson block is used throughout:

- all 244 nonforest links and all 80 independent nonroot forest Haar
  variables per side-three cell;
- the complete adjoint Majorana spinor and every original source/contact;
- the full fine Pfaffian, exact gauge-kernel denominators and scalar factors;
- the signed bare-mass interval `|m| <= 1/2592`;
- compatible finite periodic geometries with the original fermion temporal
  sign, arbitrary coarse holonomies and the stated small coarse curvature.

Every parameter rectangle is independent of volume. None asserts an
interacting critical mass trajectory. The positive lifted law before
retained Majorana integration is distinguished from the later physical
law with its additional retained Pfaffian.

## 3. The newly completed quartic milestone

The [complete quartic theorem](quartic/complete_compact_quartic.md) derives
the full fourth density coefficient, factors the complete averaged quadratic
Gaussian exactly, and retains every higher degree. Its connected quartic
contains all three response-pair covariances, with their full spin, color,
and position kernels.

In the theorem's explicitly defined rooted norm,

\[
\|\mathcal V_4\|_{\nu,\mathrm{root}}
 \le 48 C_0 S_\gamma^5 g^2.
\]

The coefficient 48 is `3*4^2`: three pairings and two complete link-anchor
sums. The theorem also bounds the complete marked fourth coefficient,
including local orbit-source contacts that need not vanish with the
coupling. Its constants, response derivatives and all five spatial
convolutions are displayed in the proof.

Inputs are the [exact two-copy exchange lemma](quartic/replica_swap_percolation.md),
its [actual finite-range change of variables](quartic/finite_range_whitening_and_actual_law.md),
and the complete curved compact bounds below. The
[independent C07 review](extraction/complete_quartic_independent_review.md)
checks all three unchanged acceptance clauses and the distinction between
the full density coefficient and the generated local vertex.

## 4. Curved compact stability and local normalization

The [curved relative stability theorem](integration/curved_relative_stability.md)
centers the actual scalar energy including the fine Pfaffian. On the whole
principal compact domain it proves

\[
\frac{\sum_e|u_e-v_e|^2}{30672\pi^2}
 \le \mathcal H(u)-\mathcal H(v)
 \le\left(\frac{217}{18}+\frac1{30672\pi^2}\right)
                        \sum_e|u_e-v_e|^2.
\]

The [curved marginal theorem](integration/curved_compact_marginals.md)
then gives simultaneous exponential moments and source-weighted tails
without an exterior-volume factor. Its extension to inhomogeneous
parameters and its finite-torus terminal case are written explicitly.
The finite Ruelle constant is an existence constant for specified common
data, not a numerically evaluated coupling threshold.

The [independently weakened family](compact/deletion_stable_family_and_local_ratios.md)
adds a separate curved integrated partition comparison. Its auxiliary
wall vanishes on the actual compact domain. All permitted interaction
deletions and quadratic replacements retain a common lower bound, and
deleting all cross-region interactions gives the exact factorization
`Z_0 = Z_D Z_(D complement)` with a ratio cost depending only on `|D|`.
This is an integrated comparison, not a conditional supremum at a fixed
rough exterior.

Reviews: [relative stability](integration/curved_relative_independent_review.md),
[marginals](integration/curved_compact_marginals_independent_review.md),
and [interpolation/ratios](integration/deletion_family_independent_review.md).

## 5. Complete compact fermion atoms and interacting inputs

The [global inverse and logarithm theorem](compact/global_compact_inverse_logarithm.md)
constructs actual finite-support atoms for the full stabilized inverse
and fine-Pfaffian logarithm, uniformly over compact centers. It controls
the sum of compact suprema of the atoms. A pointwise inverse bound alone
would not give this statement.

The [source and surgery theorem](compact/global_compact_sources_and_surgery.md)
retains the complete canonical source polynomial and every forest orbit
variable. The [non-Gaussian fine integration theorem](extraction/global_compact_interaction_algebra.md)
adds a nonempty ball of complete interactions with arbitrary fermion
degree. It has a full coefficient-Gram and connected-tree estimate;
its scalar coefficient is included.

The [whole-density comparison](extraction/full_compact_density_and_reference_change.md)
records its extensive norm honestly and preserves the exact compensating
interaction for a change of reference. It does not infer concentration
merely by choosing a positive reference.

Reviews: [compact atoms](extraction/compact_atom_independent_review.md) and
[complete fermion interface](integration/compact_interaction_independent_review.md).

## 6. The new all-degree compact integration theorem

The [one-copy bad-block construction](quartic/one_copy_bad_block_bound.md)
keeps every short interaction and every hard constraint touching a rough
cell inside that cell's complete collar. A zero-extension comparison with
the actual full energy bounds its integrated weight. The cost is paid by
the collar size; all exterior variables remain in the exact factorization.
Every long Pfaffian atom is first subtracted at the same center, preventing
an exterior scalar constant from entering the estimate.

The [parameter selection](quartic/one_copy_parameter_selection.md) fixes
the polynomial degree, entire-cell radius, positive support exponent,
coupling interval, original-source radii and complete interaction ball
in a noncircular order. At retained radius exactly two, it proves

\[
\text{complete rough-block norm}\le b/8,\qquad
\text{complete weak-factor norm}\le b/8.
\]

The [connected logarithm theorem](extraction/one_copy_connected_logarithm.md)
groups those exact objects into a hard-core polymer sum. Two explicit tree
estimates then give

\[
\sup_x\sum_{P\ni x}e^{b|P|}
 \sum_{I,\alpha}|[(\log\Xi)_P]_{I,\alpha}|\,
              2^{|I|}\prod_l\rho_l^{\alpha_l}\le b/4.
\]

The notation and canonical coefficient convention are defined in that
proof. The sum retains every fermion degree and every original mark;
the supports connect all their endpoints. This is a proved fixed-real-
coarse-background result, stronger than separate bounds for finitely many
cumulants. It is not inferred from the two-copy covariance theorem.

The [coarse-response corollary](extraction/original_variable_coarse_response.md)
adds every mixed coarse Taylor coefficient by an exact insertion in the
original kernel numerator. Its coarse radius is explicit, strictly positive
and volume-independent. All integration coordinates and hard indicators
remain fixed during this expansion. Its bound is `3b/8` in the full marked
coefficient norm; the intrinsic base-field support issue remains separate.

Reviews: [elementary blocks](compact/one_copy_bad_block_independent_review.md),
[actual parameters](extraction/one_copy_parameter_independent_review.md),
[all-order grouping](compact/one_copy_logarithm_independent_review.md),
and [coarse responses and their scope](compact/coarse_response_scope_review.md).

### Fixed spatial exponent and a summable rough contribution

The [fixed-exponent composition](quartic/fixed_exponent_compact_composition.md)
keeps one positive spatial exponent when the finite whitening degree varies.
The [rough-scale theorem](quartic/fixed_exponent_rough_scale_bound.md)
then chooses the degree, long-atom cutoff and entire-cell radius explicitly.
At retained radius two and fixed positive original-source radii it proves

\[
\|\log\Xi-\log\Xi_{\mathrm{GOOD}}\|_{b,\mathrm{root};2,r_\eta}
\le 2\exp\!\left[-\frac{g^{-1/4}}{3926016\pi^2}\right].
\]

Every compact hard zero and every source coefficient is retained in the
exact compensated reference. The complete commuting-tag coefficient norm
isolates all logarithm terms containing a rough block, without a loss from
a Cauchy-disc estimate. The theorem gives the explicit eight-term finite
upper bound for its sum along the declared sequence `g_j^(-2) = G+j`.
This is a comparison of independently admissible first-block inputs.
It does not identify that sequence with an interacting renormalization
trajectory. The good-remainder bound along it is `(G+j)^(-5/16)` and is
not summable.

Separate AI reviews check [actual supports, compensators and parameters](compact/fixed_exponent_rough_scale_independent_review.md)
and [the complete marked logarithm and exact sum](extraction/fixed_exponent_scale_independent_review.md).

## 7. Score and exact remaining obligations

| Milestone | Weight | This packet | Credit |
|---|---:|---|---:|
| C07 | 1 | Full compact quartic locality; unchanged acceptance reviewed | 1 |
| C12 | 2 | Complete mixed blocks and a fixed-exponent summable rough comparison; intrinsic coarse-background joint support and later-input application remain open | 0 |
| C13 | 2 | Complete connected source logarithm and coarse responses; intrinsic background support and the actual operator normal form remain open | 0 |

\[
35+1+0+0=36,\qquad 40-36=4.
\]

The next missing object is a genuinely local coarse-background-dependent
representation of the rough-block measures and their connected activities.
The present stationary field and whitening matrix can depend on distant
coarse links. A numerical bound uniform over backgrounds does not give
finite background support. A local Taylor-response insertion at a fixed
background is useful but does not remove this dependence from its
zero-mark coefficients.

The complete gauge-covariant operator normal form must also be established
for the actual retained density. The existing conservative 68-tensor span
and exact forest-change insertion preserve all channels; they do not justify
an ordinary six-channel reduction for that asymmetric blocking map.

For C12 the summable comparison must hold in that same joint norm for
the relevant later-depth admissible reference and interacting-input
family. This does not require completing the entire C15 critical
trajectory first. For C13 the actual finite-cutoff retained operator
extraction and complete remainder estimate are required. The first bare
Wilson all-compact gap alone supplies neither application. These are the
remaining reasons that C12 and C13 receive no new points.

No continuum hierarchy, interacting critical trajectory, renormalized
supercurrent limit or supercharge algebra is completed here. The score
weights proof obligations and is not a percentage of elapsed work or a
probability that the construction will succeed.

## 8. Verification and attribution

The imported noncommuting filling certificate was replayed unchanged;
[its provenance](integration/input_provenance.json) preserves its original
author and hashes. It checks its finite word identities and multiplicities,
not the analytic uniformity statements. Proof reviews are separately
attributed AI reviews. They are not external human refereeing or machine
verification. The [verification manifest](verification_manifest.json) and later ledger integrity record
identify the commands, immutable proof pin and unchanged score-map fields.
