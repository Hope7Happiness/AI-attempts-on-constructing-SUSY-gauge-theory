# Locality continuation: proof, ledger, and publication review

**Human operator:** Li Botao. **AI system:** ChatGPT, GPT-6 Astra Pro.
**Task:** Issue #27, `stage40-wilson-locality`, Wilson–Majorana C07/C12/C13.
**Research contribution:** PR #45, stacked on canonical research PR #8.
The mathematical authors and reviewers are separately identified in the
proof packet. The final ledger review was performed by the scope-review
agent, separately from the coordinating agent that edited the ledger.
These are internal AI reviews.

## Immutable provenance

| Role | Commit or blob |
|---|---|
| Initial complete compact proof snapshot | `87d00813a98f6242ccf32d16198f39d3de8b7e2f` |
| PR #36 integration into the canonical research branch | `3d30246247ba571249b5b2658554305c4ca2a701` |
| Initial 17-file locality proof publication | `4afe352b91ec4deee2944fc347680fc0d9c4bc6d` |
| Corrected immutable locality proof packet | `de7fb31bd0afb530be87b4a69d68fddb6c8c5e53` |
| Reviewed 36-point ledger | `2cbfa2bbdecaea01ef5da55f34714aba60b4cd3c` |
| Assessment Git blob | `4b152bc757850f092f13196486dca8694815b25d` |
| Observed main, not scientifically reassessed here | `2d026065bad040465292e57d33985476b66bc264` |

The corrected proof tree is `8068fc9f43603e69ea9cee0d304b5c0cdb36f62f`.
The ledger tree is `244ac06f4c6a7e467e3fc524fb83af9195ec1cb0`.
The assessed-main pin remains
`a3eea9cfaed4185718b40d410fa59f5ce72e2090`. Current native research is not
silently reassessed or assigned cross-route credit.

The independent audit found four literal carriage-return bytes inside
selected-label TeX in the weighted product note. Initial text publication
normalized those bytes to linefeeds, so its blob differed from the local
manifest. The corrected proof uses explicit mathrm tokens and regenerated
hashes. No mathematical statement or coefficient changed. All 16 manifest
file records and all 62 newly registered evidence entries were then checked
against their local bytes and immutable remote tree entries.

## Scientific score and retained limitations

The only completion transition is Wilson C07 from partial to complete,
using the previous complete compact quartic proof and its separate
acceptance review. The locality continuation adds zero completion points:

- Native original: 24/100, unchanged.
- Native four-corner: 26/100, unchanged.
- Wilson–Majorana: 35 + 1 + 0 = 36/100.
- C12 and C13: partial, two unearned points each.

All 75 milestones, acceptance clauses, weights, dependencies, routes, and
the 100-point target are unchanged. The explicitly serialized frozen core
has the same before/after SHA256:
`f90c428abc09ec553de7397c2d3ae7b00f2608e03ba13b11acea1ec74f853df6`.
The serialization and field lists are recorded in the integrity certificate.

The new packet supplies all-compact repeated-reference control, exact full
strong-source compensation, actual real local background support, analytic
soft-weight tails, a weighted product-reference theorem, and conditional
68-channel covariant extraction. The actual correlated compact connected
joining and its analytic support, complete scalar compensation, and
later-depth input-family bounds remain open. The requested 40 is not claimed.

## Verification

Both exact finite programs passed and were independently replayed:
12,288 complete source-subset comparisons and 171 ordered curvature
monomials. They certify their executed algebra; the written analytic proofs
and separately attributed reviews carry the stated uniformity claims.

The ledger and coordination render/check commands pass. The coordination
assessment is a byte-for-byte copy of the immutable assessment blob above;
updating this snapshot awards no points. The proof, ledger, and coordination
are published in separate commits to avoid a self-referential evidence pin.

See the [independent ledger review](../../n1/milestones/stage40_locality_ledger_review.md),
[proof packet](../../n1/research/stage40_locality_20261124/README.md), and
[integrity certificate](../../n1/milestones/stage40_locality_integrity_certificate.json).
Issue #27 remains open. Existing ownership is preserved.
