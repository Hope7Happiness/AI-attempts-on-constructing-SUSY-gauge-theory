# Complete compact interaction input and the extraction boundary

24 November 2026. Human operator: **Li Botao**. AI author:
**ChatGPT, GPT-6 Astra Pro, hierarchical-source/extraction agent**.
Independent AI review, if obtained, is attributed separately.

- Parent task: `stage40-wilson`, [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27), read live before this work. The issue is open and assigned to `lbotao399-stack`; this packet makes no separate ownership claim.
- Unchanged milestone: **C13**, with the C12/C15 interfaces retained; Wilson–Majorana route, map **1.0.0**.
- Initial input checkout: `76cceaa005b497bf3355ed6ad472d33e68477444`.
- Input proof: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
- Input assessment: `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`.
- Output scope: `n1/research/stage40_followup_20261124/extraction/` only.
- Another active checkout, `/workspace/scratch/d7f854b8c02e/stage40-work`, was consulted read-only. Its `stage40_20261124/extraction/` already contains complete GOOD coefficient extraction and the actual forest symmetry obstruction; this packet does not duplicate or change those drafts.

## Unchanged acceptance

1. List the operators allowed by the actual finite-cutoff symmetries of the chosen route, with the extraction prescription fixed.
2. Bound the running coefficients of the relevant/marginal terms and the remaining interaction in the joint norm after gauge integration.
3. Control all generated higher fermion terms; the effective action cannot be replaced by its conditional mean Dirac operator.

## First missing estimate

The full compact backward gauge law is correlated. A bound on a density,
its individual coefficients, or simultaneous exceptional-link probabilities
does not give a rooted connected bound for its logarithm. The missing
estimate must control the complete connected gauge cumulants, with the same
scalar normalization and all retained and original source coefficients.

## Bounded deliverables

1. Specify a global compact coefficient algebra which contains every scalar,
   higher-fermion and source coefficient, with actual finite background
   supports and all forest orbit variables retained.
2. Apply the all-compact Wilson lifted inverse/support theorem to complete
   non-Gaussian fine-fermion integration in that algebra. Preserve the full
   positive fine Pfaffian, induced scalar logarithm and source contacts.
3. Give an explicit bound for the entire remaining compact integral, state
   its actual volume dependence, and prove the exact reference-change
   identity without assuming that a globally large scalar difference is
   a small interaction.
4. Isolate the connected gauge estimate not supplied by this operation,
   independently review the new compact atoms, and audit the new
   replica-swap covariance theorem with its additional local-oscillation
   hypotheses. An abstract compact-mixture example was considered but
   not developed because the actual extra hypotheses are the useful next
   proof target.

No score, milestone criterion, global proof file or Git state is changed by
this packet. A pre-gauge integration theorem is not full C13 acceptance.

## Published-input update and whole-integral advance

The earlier read-only Stage40 inputs are now published in PR 30 at
proof commit `b1ebb2fb92d7108ac4f4ffd577ae05acd4cd7e9a`. The parent
fast-forwarded this worktree to the associated local ledger commit
`65ff957a5f210abd2f77e40f06f99ac9e04ca266`; all follow-up files were
preserved. References now use those published inputs in this worktree.

The response-pair agent's exact one-copy bad-block measure supplies an
integrated coefficient norm, rather than a probability marginal alone.
The new [connected-logarithm theorem](one_copy_connected_logarithm.md)
groups those measures with complete weak Mayer factors and proves two
rooted-tree estimates. It controls the scalar and all retained/original
source degrees in one connected spatial norm at retained radius two.
The actual one-step parameter inequalities and an independent review
are separate inputs. The [bad-block review](one_copy_bad_block_independent_review.md)
records this agent's independent checks of the elementary measures.

The concrete theorem is uniform at each fixed real coarse background.
The full C13 norm also requires actual local coarse-background
dependence of every coefficient, including the bad-block measures'
dependence on the moving mean and whitening matrix. This is an explicit
remaining gate; uniform real-center bounds are not substituted for it.

The [original-variable coarse-response corollary](original_variable_coarse_response.md)
adds an explicit positive coarse Taylor radius through the exact
normalized-kernel ratio, with the hard integration domain frozen.
It proves the complete mixed response norm and preserves the same
intrinsic base-support boundary. The one-step parameter inequalities
are independently checked in
[one_copy_parameter_independent_review.md](one_copy_parameter_independent_review.md).
The separate compact agent reviews the all-order grouping and the
coarse-response scope; the root agent separately reviews the fine
Majorana and complete density/reference interfaces.

The final bounded extension has a separate
[rough-log and scale review](fixed_exponent_scale_independent_review.md).
It checks the complete commuting-mark norm and the exact eight-term
sum for the fixed-exponent rough contribution along the declared
inverse-coupling sequence. The compact agent separately reviews its
path/support and compensator inputs. The
[final score-scope audit](final_score_scope_review.md)
records this stronger partial result while retaining intrinsic
background support, actual operator normal form, and later-depth
input applicability as the unclosed C12/C13 obligations.

## Primary import

Salmhofer–Wieczerkowski, *Positivity and convergence in fermionic quantum
field theory*, [arXiv:math-ph/9909002](https://arxiv.org/pdf/math-ph/9909002),
Theorem 3 and sections 3.5–3.6, was opened and checked. Only its positive
tree interpolation identity is imported. Its scalar-free effective-action
seminorm is not relabeled a norm controlling vacuum terms; the full
Majorana coefficient and rooted scalar estimates are supplied by the
existing repository proofs and the explicit extension in this packet.
