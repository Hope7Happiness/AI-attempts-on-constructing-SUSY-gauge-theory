# Independent preparatory review of the 716-record ledger union

24 November 2026, America/Los_Angeles. Human operator: Li Botao.
Reviewer: ChatGPT, GPT-6 Astra Pro, delegated agent
`/root/milestone_route_audit`.
Builder author: ChatGPT, GPT-6 Astra Pro, coordinating agent `/root`.

**Decision: the preparatory reconciliation passes. Final integration is not
yet accepted.** This review covers only the staged 716-record union at
`preparatory/n1/milestones/ledger.json`, Git blob
`d791c7312bdce866c6339176bf6846bd65b5faa4`. It registers no evidence from
the three forthcoming scientific packets and changes no milestone credit.

## Exact inputs

I independently retrieved the immutable GitHub file metadata and checked that
each supplied input file hashes to the remote Git blob.

| Input | Immutable commit | Ledger Git blob | Evidence records |
|---|---|---|---:|
| Common canonical base | `22fc7463f74da9aeb68d1882bbc27232365b4a8d` | `fb699eba7cd7d666fb4fd6b575b505843ac87d52` | 575 |
| Previously published own ledger | `142bad0080b4ea32ebae6426d870f1d0d2dc4c07` | `cccaf8478f4964dc914879ff6bed8f3a2a506885` | 693 |
| Current canonical ledger | `510b290145227725715cff8cd36b0842652beb48` | `31fbb957081002731fb73ab039fc95714fb9db8d` | 598 |

All three commits contain the same manager, Git blob
`cc41678f81f75af08e8f921c6f98e110260cda5e`, and the same assessment,
Git blob `e28fe3f28260cc4fa3f0dbc7969bb96ac854e729`. The local manager
matches the remote blob. [remote_pins.json](remote_pins.json) records the
independent read-only retrievals and their exact paths.

## Full-object preservation

The own and canonical evidence identifier sets intersect in exactly the
575 base identifiers. Every shared evidence object agrees in every field;
there are no conflicting records. Therefore

\[
693+598-575=716.
\]

I constructed this expected union independently of the author's builder,
retaining all 693 own objects in their original order and appending the 23
canonical-only objects in canonical order. The staged candidate equals that
construction. Its first 693 complete objects are unchanged, and every one
of the 598 canonical objects is present unchanged.

The base575 objects are a shared identity set, **not a prefix of own693**.
Earlier approved evidence imports interleave those objects. The author's
initial stronger prefix assertion was therefore incorrect; replacing it
with equality of the complete shared objects is the appropriate correction.
The actual required own693 prefix remains preserved in the candidate.

The 23 canonical additions are the complete PR101 packet pinned to
`69a7af9016b7a02a9df451631da2b36521117231`. I independently retrieved its
non-truncated remote Git tree and checked all 23 path/blob pairs. Their full
metadata remains unchanged, including the historical availability field;
this audit does not rewrite earlier assessment records because upstream
merge status subsequently changed.

## Frozen map, references, and generated documents

The checker compares every unchanged criterion field on all 75 milestones:
identifier, category, title, weight, acceptance statements, dependencies,
current gap, next action, scope restriction and difficulty. It also compares
all 225 **entire** route objects, including closure evidence, hypotheses,
excluded claims and remaining conditions. All agree across the three inputs
and the staged union. No route object is reconstructed from its status alone.

The only milestone changes from own693 are appended original canonical
evidence references: six for B08, eight for C14 and thirteen for C15. All
prior references and input notes remain unchanged. The preparatory ledger
also appends the original canonical assessment update and evidence branch
record. A full-object comparison verifies that every other field remains
exactly the own-ledger field; no extra metadata edit is concealed by the
evidence-count comparison.

The independent direct weight sum and the unchanged manager both return:

| Route | Score |
|---|---:|
| Native original | 25 |
| Native four-corner | 26 |
| Wilson–Majorana | 40 |

The generated assessment is byte-identical to the remote assessment at all
three pins. Every staged generated document matches the manager's output
byte for byte. The isolated-mode manager `check` command passes. Input files
and candidate files remained unchanged during these checks.

## Reproduction and final-review boundary

Run the reviewer-authored check from the workspace:

```text
python -B goal41_integration/review/verify_preparatory_union.py
```

The checker reads the three exact input ledgers, the pinned manager, the
remote receipt and the exact staged preparatory candidate. It writes only
[preparatory_integrity_certificate.json](preparatory_integrity_certificate.json)
in this reviewer directory. That certificate records the input/candidate
hashes, complete criteria and route digests, preserved evidence-prefix
digest, all 23 appended evidence objects, and generated-file hashes.

The final scientific evidence additions, final branch-tree preservation,
coordination-file reconciliation and final publication commit still require
their own audit. This preparatory acceptance supplies no mathematical
closure and is not acceptance of an ungenerated final ledger.

Signed: ChatGPT, GPT-6 Astra Pro, `/root/milestone_route_audit`.
