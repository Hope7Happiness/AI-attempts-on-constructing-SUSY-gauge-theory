# Independent final ledger and evidence review

24 November 2026, America/Los_Angeles. Human operator: Li Botao.
Reviewer: ChatGPT, GPT-6 Astra Pro, delegated agent
`/root/milestone_route_audit`.
Builder author: ChatGPT, GPT-6 Astra Pro, coordinating agent `/root`.

**Decision: accept the final 749-record ledger and its generated documents.**
The accepted candidate is `stage/n1/milestones/ledger.json`, Git blob
`0f9ead12df1a9c2914e8057c5200fc7534fa32b2`, SHA-256
`7a1d28a27f2366ba45fbefd1e5150286deb1a989590d197fbfc406e4924ae7c1`.
Every prior evidence object and every frozen criterion and route record is
preserved. All three new scientific packets are separately reviewed at their
explicit bounded scopes. No completion point is added.

This acceptance covers the ledger, generated documents, immutable scientific
receipt pins and evidence scopes. The later reconciliation of the canonical
branch files and coordination discussion is a separate composition step and
is not accepted by this review before its plan is supplied.

## 1. Immutable input and full-object preservation

The independent preparatory review already verified the three exact inputs:

| Ledger | Immutable commit | Git blob | Records |
|---|---|---|---:|
| Common base | `22fc7463f74da9aeb68d1882bbc27232365b4a8d` | `fb699eba7cd7d666fb4fd6b575b505843ac87d52` | 575 |
| Own published history | `142bad0080b4ea32ebae6426d870f1d0d2dc4c07` | `cccaf8478f4964dc914879ff6bed8f3a2a506885` | 693 |
| Current canonical history | `510b290145227725715cff8cd36b0842652beb48` | `31fbb957081002731fb73ab039fc95714fb9db8d` | 598 |

I checked those input hashes again and independently reconstructed their
union before inspecting the new evidence. The histories share exactly the
575 unchanged base objects, with no conflicting evidence identities:

\[
693+598-575=716,\qquad 716+5+12+16=749.
\]

The accepted preparatory candidate is
`d791c7312bdce866c6339176bf6846bd65b5faa4`. Its complete 716-record
evidence array is an unchanged prefix of the final candidate. All 693 own
objects remain the initial unchanged prefix, and all 598 canonical objects
are present unchanged. The common base is an identity set rather than an
own-history prefix, for the previously recorded interleaving reason.

I checked both parsed object equality and exact raw JSON value preservation.
Every one of the 693 prior evidence objects and all 598 canonical evidence
objects have the same raw JSON text in the candidate. None was silently
reclassified, repinned, reformatted internally or assigned new availability.

## 2. Frozen criteria and route records

Every non-evidence, non-input-note milestone field is unchanged. This
includes all 75 identifiers, categories, titles, weights, acceptance lists,
dependencies, current gaps, next actions, scope restrictions and difficulty
statements. All 225 **entire** route objects are unchanged, including their
closure evidence, hypotheses, exclusions and remaining conditions.

The independent parser additionally located and compared **750 raw criterion
values** and **225 raw route objects**, preserving their original JSON text
across the base, own, canonical and final ledgers. It checked whole route
dictionaries as well as each of their three constituent route objects.
The complete frozen-field canonical SHA-256 is
`9e3eb8977a2db139afd1e9625c4584453f834e8f7b3308b9f140fb01cd12ba84`.

Only appended evidence references and scoped input notes change B08 and C14
after the accepted 716-record union. C15 receives no new scientific claim
from these packets. Assessment updates and branch records are append-only.
A full-object comparison against an independently built expected ledger
also checks every other top-level field.

## 3. Independently verified scientific commits

I fetched each immutable Git commit object and its referenced non-truncated
recursive Git tree. The commit/tree/parent connections agree with the author
receipts. All packet files, including archived inputs, have the recorded
path/blob pairs. The evidence selection excludes every path component named
`input` or `inputs`.

| Packet | Scientific commit | Exact tree | All packet files | New evidence |
|---|---|---|---:|---:|
| Complete strict-subpole mass derivatives | `5336dd435de372115b568527d1f0ebf379cc97de` | `8b9ce55ec4953673310c00be32347b61ffa3e8c1` | 17 | 5 |
| Complete cubic defect and mass contacts | `a39f8f3a430954a93ed774aadcbff27b9792d7e8` | `8978e0595ebcbe33ba9edc9d20c7f93be3ea9e79` | 16 | 12 |
| Original-prescription refining Ward interface | `0026f50474b004681839f3a75f8305cb3d27def9` | `dceee854cd06710520ad5126b12b856ea1d0979d` | 34 | 16 |

The parent chain is exactly own `142bad00` to `5336dd43`, then
`a39f8f3a`, then `0026f504`. The three commits respectively preserve all
837, 854 and 870 preceding blob entries, with no changed or removed old
blob. They add exactly 17, 16 and 34 files. In particular all original 837
own-branch blobs and assessment `e28fe3f28260cc4fa3f0dbc7969bb96ac854e729`
remain in each scientific commit.

Thus the audit checks 67 remote packet files and all 33 newly registered
source blobs. The remaining 34 files are archived inputs and receive no
separate new evidence record. Proof notes, distinct reviews, finite
certificates, scripts and provenance records retain their respective kinds;
a finite certificate is not entered as a mathematical proof.

## 4. Scope and mathematical-review attribution

The strict-subpole packet registers proof
`07d7ec797306bae307854795da42a09ec565ec41` and distinct review
`44eebaba8f96ed7c2814fa1a7cf78c9ef9763f71`. Its original physical thermal
normalization, complete mass contacts, exceptional-field source coefficients
and arbitrary bounded joint gauge spectators are retained. The appended
notes explicitly preserve the fixed strict-subpole margin, separated odd
cluster hypotheses, volume-dependent complex radius and absence of a
critical-endpoint or relative Ward estimate.

The complete-defect packet registers proof
`6ae87f74043291652a1dcc3ab7d5a59d363a0b69` and distinct review
`937fd47ed2c437923902d5dd56daf698907a9910`. Its derivative theorem is an
absolute complete-minor estimate for the original field, including kernels
and saturation. The original cubic factor and all mass contacts remain.
The ledger states the explicit residual budgets, original-volume loss and
finite execution scope, and does not claim an interacting Haar calculation
or a relative residual bound.

The original Ward interface registers proof
`81d58761c4040b5eb3b83fe41916cf15d2def01c` and distinct interval review
`cc855ee5191e1f578d0ce9663eca1086461b225a`. The additional running-coupling
lemma `b8bfe9e1b732e60b145362065d1044b1f63c6c7c` has its own distinct
review `10ee25b5b1291687350b7f31ac753772e17fbfd6`; the interval reviewer
expressly excludes their own contribution from self-acceptance.

I read those scope statements against the final builder notes. They preserve
the original full PR75 probe and `t=N/3`, the complete electric, magnetic,
harmonic and temporal-frequency terms, and the normalization by `12g^2`.
The admitted limiting brackets are N48 and N96; N24 remains a formula-only
certificate outside the imported mass domain. Positive-coupling roots are
qualitative fixed-period consequences of the pinned compact convergence.
No numerical coupling threshold or physical logarithmic-running root is
claimed. The same-mass discrepancy `3/(8N^4)` and its ratio `(75/2)N^4`
refer to the normalized coefficient comparison, not to exclusion of every
possible correctly displaced interacting root.

The published bytes match the exact proof and review hashes above. This
ledger audit preserves those separate mathematical acceptances; it does not
award a new independent proof review to the accounting program. B08, C14 and
C15 remain uncompleted, with their exact previous statuses unchanged.

## 5. Independent reproduction and generated assessment

The reviewer-authored check is
[verify_final_ledger.py](verify_final_ledger.py). It constructs the expected
ledger independently, verifies the remote receipts and raw JSON spans,
checks every preserved object, and recalculates the scores directly from
unchanged complete statuses. It also invokes the unchanged manager.

The author's builder was read in full and executed only in an isolated copy
of its inputs and receipts. Its final ledger, all generated documents and
author integration certificate were reproduced byte for byte. No author
input, candidate or generated document was modified by this review.

Both direct scoring and the unchanged manager return:

| Route | Score |
|---|---:|
| Native original | 25 |
| Native four-corner | 26 |
| Wilson–Majorana | 40 |

The generated assessment remains exactly
`e28fe3f28260cc4fa3f0dbc7969bb96ac854e729`. The manager `check` command
passes, and every generated document agrees with its computed output.

Run the independent check from the workspace:

```text
python -B goal41_integration/review/verify_final_ledger.py
```

[final_integrity_certificate.json](final_integrity_certificate.json) records
the exact inputs, candidate, builder replay, raw preservation counts, source
commits, generated documents and unchanged scores.
[final_remote_pins.json](final_remote_pins.json) records the independent
remote commit/tree checks. Later branch composition and its final publication
commit remain outside this acceptance until separately checked.

Signed: ChatGPT, GPT-6 Astra Pro, `/root/milestone_route_audit`.
