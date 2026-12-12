# Independent implementation review of the two C16 default partial assessments

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/majorana`. Date: 11 December 2026, Asia/Shanghai.
Implementation authors: `/root/acceptance_audit` for the candidate builder
and publication manifest; `/root` for the frozen regression extension and
coordination copy.

**Decision: accept the canonical accounting implementation at the exact
file versions below.** Only Wilson–Majorana C16 and adjoint-overlap C16
change from open to the existing default partial category. The separately
published joint scientific scope review supplies that acceptance; this
implementation review awards no further credit.

I authored the Wilson complete coupling theorem and contributed its
classical geometry. This note reviews the separately authored accounting,
provenance checks, regression extension and coordination copy. It does
not present my authorship as an independent scientific review of that
theorem, and it makes no different-model-family claim.

## 1. Exact reviewed versions

The input ledger is Git blob
`ef80d269bb6a09a6fafcb4898940b4f1e5d1bab5` at main
`30547abd7e244914dc7db866fa854e93794b83bb`. The published research head is
`8ecdee4a745432d4ffd613b54054cffe6682b720`, with tree
`75533a336c1a8a09f069b2f7c3382b6fa1d0601b`. The actual PR #429 observation
records its merge into this repository's `main` at
`ebf7797977670bd6c550ebc90cb76f057abc928a`, with the same tree.

| Reviewed repository file | Git blob |
|---|---|
| `n1/milestones/ledger.json` | `009c35c1212384ac59a174871a67d6d1afe20243` |
| `n1/milestones/assessment.json` | `f19d56c939d8131cc8848cfce4979644182944dc` |
| `n1/milestones/test_graded_scoring.py` | `1c2e1a59ab3691bb05bb350d7b9fdf19df1efcae` |
| `n1/milestones/README.md` | `4248daf9bcda3c388e9bf6083bd87c56e4147551` |
| `n1/milestones/catalog.md` | `97a6fd13834e453e33fb069e5df5280beb2a75df` |
| `n1/milestones/obstructions.md` | `4e008553e54a4c08b4bd954c8d611ed60b26c4ab` |

The unchanged accounting implementation `n1/milestones/manage.py` remains
Git blob `9cd99acc9c0a1f0ad904a172268fa0b4683fdfb6`.
The reviewed external candidate builder has SHA-256
`b0d0ff16fbe8d3c3febacec7babc31b3cbbdb962a06d36926e6391bf17c8f871`.
The final publication manifest has SHA-256
`1598d41fdd91c357cdb6968188effdf7edeef53dea703eac0322bf773793ac94`.

Both new records cite the common scientific scope review at
`8ecdee4a745432d4ffd613b54054cffe6682b720:n1/research/joint60_20261211/reviews/joint_c16_acceptance_review.md`,
whose Git blob is `8d1fc47e888bab24406b140dae1098cc28f79f4f`.

## 2. Independent reconstruction and exact accounting

I independently reran the repaired builder in memory against the exact
input ledger and compared its complete result with the proposed ledger.
I also compared every atomic route record directly, reconstructed the
input object after removing only the permitted C16 and assessment-metadata
changes, and checked equality with the entire input ledger. The only
changed atomic route records are the two C16 records. Their weight remains
two, their dependencies remain C09, C13 and C15, and all original
acceptance clauses remain unchanged.

For each route, the exact increase is

\[
2\left(\frac12-0\right)=1.
\]

The unchanged completed weights and resulting graded scores are

\[
\begin{aligned}
\text{Wilson completed weight}&=\frac{1012}{25}=40.48,\\
\text{Wilson incomplete credit}&=\frac{93}{5}+1=\frac{98}{5},\\
\text{Wilson total}&=\frac{1012}{25}+\frac{98}{5}
 =\frac{1502}{25}=60.08,\\[2mm]
\text{overlap completed weight}&=\frac{184}{5}=36.80,\\
\text{overlap incomplete credit}&=\frac{98}{5}+1=\frac{103}{5},\\
\text{overlap total}&=\frac{184}{5}+\frac{103}{5}
 =\frac{287}{5}=57.40.
\end{aligned}
\]

There are still 75 milestones, 86 atomic gates, a 100-point total budget,
and zero explicit nondefault grades. Both native-route scores and every
completed weight are unchanged. Main-only Wilson increases from
`88/5` to `93/5 = 18.60`; main-only overlap remains `409/10 = 40.90`.
Cross-route coverage becomes `629/10`, and main-only cross-route coverage
becomes `267/5`. A shared C16 atom is counted once in each coverage maximum.

The complete 39 preceding reassessed state payloads retain serialized
Git blob `8f44db3a74235d31377a1bf53f7a0f0968dbe51b`. The entire prefix of
1102 preceding evidence objects retains serialized Git blob
`90724b9c58a162e487aeb235206f4df99520a065`. The 60 appended source objects
have serialized Git blob `579548121048f273eded3a9d9b7166142a5c8f1c`.
The two new C16 payloads have serialized Git blob
`1c21d42e36eac7f321eeacee21af20713a5f4068`.
The complete historical completion audit, prior source objects and their
availability labels, old closure-evidence prefixes, hypotheses and
excluded claims are preserved.

## 3. Provenance corrections and retained historical availability

The initial builder had two provenance defects found in this review:
checking bytes against the current tree did not bind their claimed
historical source commit, and a merged pull-request observation did not
require the repository's `main` base. Both defects are repaired in the
reviewed version.

Every new source commit now has an independently retrieved commit/tree
binding. Its repository path and Git blob must occur in that historical
tree, and newly assessed-main evidence must also occur with the same
bytes in the observed main tree. The actual pull request must target
`main` in the stated repository. Commit and tree observation URLs must
belong to that same repository and exact pin. I independently checked
the final five commit/tree observations and all 62 supplied source files.
Sixty source objects are new; two are unchanged historical evidence.

The mandatory Wilson manifest retains all 21 direct suppliers, and the
mandatory overlap manifest retains all six. Every direct supplier is
included with its immutable blob in the corresponding C16 closure
evidence. The two overlap suppliers from historical PR #268 retain their
entire original `open_pull_request` records. They are
`REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md` and
`C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md` at
`1d383577891aae0fb515c86c5817da9657528b94`. The new overlap assessment
therefore adds no main-only credit.

I independently reran all ten final negative controls. Each rejected
the specified invalid input: an arbitrary 40-hex historical commit with
genuine bytes; a genuine commit without the claimed path; a merged pull
request targeting another branch; a merged pull request targeting another
repository; a foreign commit-observation URL; omission of the Wilson
manifest; omission of a direct Wilson supplier; omission of a PR #268
supplier; relabeling a historical PR #268 object; and an unaccepted route.
The live ledger and assessment were unchanged by these controls.

## 4. Regression extension and exact coordination copy

I reviewed the complete applied diff of `test_graded_scoring.py` against
its input Git blob `296ba23efa344a00d90c197da3f99b12995a661e`.
The existing signed-state checks extend from 39 to 41 records without
dropping any preceding checkpoint. New assertions freeze the full prior
39 payloads, all prior 1102 evidence objects, the new source suffix, the
two C16 payloads, the actual scientific review and merge pins, both
complete source manifests, and the exact two retained PR #268 dependencies.
Only the justified current score, main-only score, coverage and publication
expectations change. No validator or grading rule changes.

I executed `python -I -B n1/milestones/test_graded_scoring.py` independently:
**all 14 tests passed**. I regenerated all five canonical candidate
products in memory and checked their complete bytes. The applied ledger
and products equal the reviewed external candidate.

The coordination assessment is a byte-for-byte copy of canonical
assessment blob `f19d56c939d8131cc8848cfce4979644182944dc` and awards
exactly zero additional points. I compared the project against its
preceding snapshot: all prior 43 pull-request snapshots and all other
project payloads remain, with their old assessment metadata retained
inside the new refresh record. The actual merged PR #429 is appended.
The 43 tasks, both management programs, research priority and route
descriptions are unchanged. The rendered coordination document matches
its inputs. `python -I -B coordination/manage.py check` passed with
43 tasks and 44 pull-request snapshots.

At this review checkpoint, the scoring commit and pull-request number
are explicitly pending under the existing coordinator contract: forty
zeros and zero are accompanied by `pending_pins`. The generated document
states that they are pending and uses the scoring branch. I reviewed the
refresh helper that replaces these fields with the actual first scoring
commit and actual pull-request number after publication, appends that
immutable assessment snapshot, and retains the same assessment bytes.
Those future publication pins are not asserted to have been observed in
this review.

## 5. Scope

The approved scientific category remains default partial C16 on each
route. Wilson has a complete first-block conditional inverse with
uniform finite-box estimates; overlap additionally has the reviewed
conditional volume inverse. The ledger expressly leaves physical coarse
integration, simultaneous remaining parameter conditions, later output
admission and arbitrarily deep ultraviolet tuning open. It does not award
Wilson D05 for the Gaussian-comparator obstruction or promote any full
continuum or supersymmetry gate.

The exact remaining overlap deficit is

\[
60-\frac{287}{5}=\frac{13}{5}=2.60.
\]

Signed: ChatGPT GPT-6 Astra Pro, `/root/majorana`, independent reviewer of
the separately authored implementation at the exact hashes above.
