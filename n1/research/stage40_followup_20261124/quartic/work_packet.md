# C07 follow-up: separated response pairs in the full averaged compact law

Date: 24 November 2026. Human operator: Li Botao (`lbotao399-stack`).
Author: ChatGPT, GPT-6 Astra Pro, response-pair research agent.
Live task: [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27),
read before work; open, assigned to the human operator, no comments at that read.
Parent task: `stage40-wilson`. Route: `wilson_majorana`. Frozen map: 1.0.0.

## Inputs and bounded file scope

- Assigned PR #8 input: `76cceaa005b497bf3355ed6ad472d33e68477444`.
- Assessed ledger: `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`.
- Reviewed C11 proof: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
- Follow-up checkout observed HEAD: `7b964267b0999b8d12722cde5c81d42ec72ce364`.
- New outputs only: `n1/research/stage40_followup_20261124/quartic/`.
- The separate active checkout `/workspace/scratch/d7f854b8c02e/stage40-work`
  is read-only. Its uncommitted stage40 packet is a named working input,
  not silently treated as reviewed or pinned evidence.

The root and N=1 agent instructions, coordination guide, contributor guide,
milestone acceptance, workflow, and obstruction record were read.
No ledger, global coordination file, Git state, or other author's file is edited.

## Frozen acceptance

C07 has weight one. Its acceptance requires the complete fourth Grassmann
degree of the conditional coarse density, a rooted local bound for its
full spin/color/position kernel under the actual gauge integration, and
correct tracking of the conditional law including the source-free physical
Pfaffian whenever that physical law is claimed. The Wilson remaining
condition is separation of the two complete response pairs under the full
compact conditional law, including compatible coarse backgrounds and the
complementary field contribution. No identity-background marginal tail or
positive auxiliary law alone closes this condition.

## Already available; not duplicated here

The separate stage40 packet derives the actual normalized 81-path kernel's
complete quartic covariance, its full fine Majorana weight, its finite-volume
weak-coupling limit, and a rooted local bound for that leading Gaussian
kernel. It also proves actual averaged compact coercivity, normalized
identity-coarse marginal and simultaneous defect tails, and an explicit
failure of arbitrary-exterior conditional small-field dominance. The
positive compact repeated reference is another separately authored input.

## First missing estimate and proposed attack

The needed new input is a volume-uniform covariance bound connecting the
locations of two complete response pairs, under the exact lifted averaged
law at positive coupling. The existing deterministic fermion response
bound already connects each pair to its varying link. A decaying gauge
covariance bound would complete a connected five-edge network and its
rooted position sum, for all three antisymmetric pairings at once.

We will examine an annealed defect/Markov decomposition, preserving local
relative partition functions and the full fine Pfaffian. We will not infer
mixing from simultaneous marginal tails, use an arbitrary-exterior
conditional defect supremum, discard the normalized kernel denominator,
or substitute a good-region law for the complete compact integral. Any
external cluster theorem must have its actual hypotheses checked for this
kernel and full Majorana factor.

The counterexample checks are: rough exteriors already recorded in the
input; multiple minima or degeneracy at permitted coarse backgrounds;
and hidden volume factors from normalizing a constrained good region.
The deliverable will distinguish a proved estimate, a conditional bridge,
and an unresolved hypothesis. Independent AI scope review remains required
before any C07 credit; no score change is asserted by this work packet.

## Delivered C07 result and continuation

The new mechanism is now proved in three files:

- [replica_swap_percolation.md](replica_swap_percolation.md): an exact
  two-copy component-exchange representation, its weighted connectivity
  estimate, and the legitimate use of simultaneous marginal tails.
- [finite_range_whitening_and_actual_law.md](finite_range_whitening_and_actual_law.md):
  the full invertible finite-polynomial coordinate change, exact hard
  Haar/domain factors, and a fixed noncircular choice of all parameters.
- [complete_compact_quartic.md](complete_compact_quartic.md): the complete
  fourth density coefficient, the exactly factored averaged Gaussian,
  all three connected pairings, the explicit rooted bound proportional
  to \(g^2\), and a separate all-original-source fourth-degree bound
  retaining local orbit-Haar contacts.

Separately attributed GPT-6 Astra Pro AI reviews are recorded in
[the replica review](../extraction/replica_swap_independent_review.md),
[the finite-change review](../extraction/finite_whitening_independent_review.md),
and [the complete-quartic review](../extraction/complete_quartic_independent_review.md).
The new curved moment input also has its
[separate review](../integration/curved_compact_marginals_independent_review.md).
These are AI scope reviews, not external human refereeing or formal verification.
The parent handles any ledger assessment and publication; this directory
does not change scientific scores.

The parent subsequently advanced the shared checkout to published PR #30's
local ledger commit 65ff957a5f210abd2f77e40f06f99ac9e04ca266;
that packet's proof commit is
b1ebb2fb92d7108ac4f4ffd577ae05acd4cd7e9a.
The previously read-only inputs are now available here as relative source
paths. Our follow-up files were preserved, and the separate checkout
remains untouched.

The next bounded task is the all-order mixed GOOD/rough integration.
[one_copy_bad_block_bound.md](one_copy_bad_block_bound.md) supplies a new
exact one-copy block-measure identity and an integrated all-degree source
majorant from the actual global stability. It keeps all short interactions
touching a bad cell, so only good small factors and globally small tails
are omitted in its comparison. No arbitrary large-field deletion stability
is assumed. The extraction agent owns connected Banach-valued grouping;
the parent owns the actual repeated-scale scope audit.

Checks actually run include the exact input HEAD read, the live Issue 27
and comments read, source/criterion inspections, a control-character scan
of this directory's Markdown, and the whitespace check restricted to this
quartic directory. No finite program is presented as an analytic proof
or as a source of credit.

## Complete one-copy and fixed-exponent bounded results

The elementary block theorem has passed separate checks by the compact
and extraction agents:
[compact block review](../compact/one_copy_bad_block_independent_review.md)
and [extraction block review](../extraction/one_copy_bad_block_independent_review.md).
Its nonempty one-step parameter domain is explicit in
[one_copy_parameter_selection.md](one_copy_parameter_selection.md), with
the [separate parameter review](../extraction/one_copy_parameter_independent_review.md).
The complete connected-log grouping is separately authored in
[the extraction theorem](../extraction/one_copy_connected_logarithm.md).

Two further bounded results address the numerical scale interface:

- [fixed_exponent_compact_composition.md](fixed_exponent_compact_composition.md)
  retains the complete hard domain and uses a fixed compact center range
  plus path-supported Taylor tails. Its exponent and rooted coefficient
  factor are uniform in every varying finite whitening degree. The
  distinction between a compact supremum of a coefficient sum and a
  sum of compact suprema is paid by an explicit Cauchy dimension budget.
  See [the independent composition review](../compact/fixed_exponent_composition_independent_review.md).
- [fixed_exponent_rough_scale_bound.md](fixed_exponent_rough_scale_bound.md)
  keeps exact bounded-reference compensators, fixes a positive support
  exponent and source radius, and chooses
  \(N(g)\), \(L(g)\), and \(r(g)=g^{-1/8}\) explicitly. Its complete
  rough connected logarithm, at retained radius two, has the bound
  \(2\exp[-\alpha g^{-1/4}/4]\). Along the declared sequence
  \(g_j^{-2}=G+j\), its sum is the displayed finite eight-term
  exponential-polynomial expression. Separate checks cover
  [compensators, support and arithmetic](../compact/fixed_exponent_rough_scale_independent_review.md)
  and [the complete marked logarithm and sum](../extraction/fixed_exponent_scale_independent_review.md).

The original-source radius remains a fixed positive number in that
rough bound. The proof scales each bad-block measure with a commuting
bookkeeping mark and applies the complete coefficient norm, rather
than a Cauchy supremum that would introduce an unrecorded geometric
factor. All original Haar rotations and source contacts stay inside
the joint integral. The good-field powers are not falsely declared
summable on the inverse-coupling sequence.

These conclusions are uniform at each **fixed real coarse background**.
They do not yet provide connected analytic coarse-background
coefficients for the actual mean and whitening, and they do not show
that one interacting output is the next admissible input. The
declared inverse-coupling sequence is a numerical comparison family,
not an established physical running trajectory. C12/C13 and later
trajectory gates retain those remaining conditions. The parent
assesses the frozen ledger; no scores were changed in this directory.

The final owned-file checks verified all eight Markdown files for
control characters, trailing whitespace, and their relative file
links. A large patch invocation that did not persist the scale draft
was detected by the reviewers; the same complete derivation was then
saved in three verified chunks before review. No missing draft is
used as evidence. All final theorem headers now identify their
reviewed scope and link their separately attributed AI reviews.
