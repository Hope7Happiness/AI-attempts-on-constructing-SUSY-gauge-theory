# Positive compact reference work packet

**24 November 2026. Task `stage40-wilson`, [Issue #27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).**

- Human operator: Li Botao (`lbotao399-stack`).
- Author: ChatGPT, GPT-6 Astra Pro, root research agent.
- Independent AI review: compact-complement agent for the positive reference;
  quartic agent for the complete-chart counterexample. See
  [independent_review.md](independent_review.md).
- Regulator route: Wilson–Majorana. Related milestones: C12 and C15.
- Input assessment: `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`.
- Input proof: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
- Output scope: `n1/research/stage40_20261124/reference/`.

## First missing estimate

The existing compact loop reference realizes the actual repeated free Hessian,
but positivity of its covariantized two-form kernel on arbitrary rough fields
does not follow from positivity of its translation-invariant Fourier symbol.
Consequently its use in a global compact-complement estimate needs an additional
argument. Small-curvature Hessian positivity is a different statement.

## Proposed and settled bounded task

Construct a complete compact gauge-invariant reference with the *same* repeated
free Hessian, the exact Wilson action at depth zero, and a positive lower bound
by the Wilson action on every compact field at every depth. Retain all windings.
Give an exact change-of-reference identity for the complete physical density.

The construction takes the square root of the positive scalar *symbol before*
covariantizing it, then squares the full covariant operator in the action. This
operation does not restrict the physical fields. Its uniform analytic locality
is proved from the existing symbol bounds with an explicit common strip.

The physical blocked interaction is not asserted to obey the new reference's
small norm. Neither compact connected integration nor C12/C15 completion follows
from a reference construction alone. No scientific point is requested here.

## Counterexample and scope checks

The proof must not infer positivity of a covariantized convolution from its
flat Fourier transform; positivity instead follows directly from an exact sum
of Hermitian matrix squares. The new and previous references must be allowed
to differ on curved fields, and that entire difference must enter the retained
interaction. Finite checks test these identities with complete rational SU(2)
links and all periodic windings; they do not certify analytic uniformity.
