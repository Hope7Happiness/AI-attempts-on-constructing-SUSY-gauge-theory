# Stage40 publication and evidence integration

**Human operator:** Li Botao. **AI system:** ChatGPT, GPT-6 Astra Pro,
primary agent with separately attributed compact, quartic and extraction
agents. **Task:** `stage40-wilson`, Issue #27. **Research PR:** #30, stacked
on canonical milestone PR #8.

## Published immutable inputs and outputs

| Role | Commit |
|---|---|
| Input scientific assessment, Wilson 35 | `d64c0cdffbe046fd4fdcd7042a754d156ff189d6` |
| Input proof | `724a2c5c7779f23ca1ae4438220ff155008e53eb` |
| Concurrent upstream integration preserved | `76cceaa005b497bf3355ed6ad472d33e68477444` |
| New 41-file proof packet and shared research links | `b1ebb2fb92d7108ac4f4ffd577ae05acd4cd7e9a` |
| Blob-pinned evidence ledger | `6b374823bc32135bf2dbeefeccc2b82db28bd0f1` |

The complete locally verified proof tree and the uploaded GitHub proof tree
agree exactly: `1cacc3b35112e13fa840f72d5d74d5c380ef64c1`. The complete
ledger trees likewise agree: `00371edbb5a7df0f9999f49c21d98d2474216369`.
Existing native work and coordination records are preserved. The standalone
human overview was left untouched.

## Scientific status

The frozen core digest remains
`dce8f575980a2e71705f48da07c57d5c8118fee2acdfe9692e9e14cef850bf4d`:
map 1.0.0, 75 milestones, 100 points, unchanged acceptance statements,
weights, dependencies, routes and completion target. Native totals remain
24 and 26; Wilson remains 35. The only status transition is Wilson C13 from
open to partial, with point delta zero. C07 and C12 remain partial.

The principal new theorem controls the actual normalized averaged compact
block and its nonlinear full-fine-Pfaffian mixed regions. The complete finite
quartic has 495 rational coefficients independently reproduced by a different
full-field method. Deterministic connected Majorana boundary locality and
complete coefficient extraction are proved at their stated scopes. These
do not establish the connected marked compact gauge norm, curved relative
normalization or actual interacting iteration. No score 40, continuum theory
or supercharge algebra is claimed.

## Separate reviews and checks

Each mathematical lane has a review by another research agent. The root
reviewed the nonlinear compact scalar argument and checked the primary
Brascamp–Lieb input. The quartic reviewer corrected a finite-torus path
choice in extraction. The complete-chart counterexample was corrected to
include all coarse variables and their augmented connected supports. The
independent quartic replay uses a different 324-edge calculation and matches
all 495 entries. All reviews are explicitly internal AI reviews.

Eight exact finite programs passed. Their commands, executors, environment,
scope and script/certificate hashes are recorded in
`n1/research/stage40_20261124/verification_manifest.json`. The checks certify
only the finite statements executed; analytic uniformity is the subject of
the written proofs and reviews.

The following integration checks also passed:

```sh
python -I -B n1/milestones/manage.py render
python -I -B n1/milestones/manage.py check
python -I -B coordination/manage.py render
python -I -B coordination/manage.py check
python -I -B coordination/test_manage.py
git diff --cached --check
```

The coordination negative-case suite ran ten tests. The coordination
assessment is copied byte for byte from the published ledger assessment
blob `7de5851d91186286b7b18c338ada9b7a77d412be`. It is a provenance-checked
snapshot, not a second independently scored ledger.

Issue #27 remains open for the stated connected-estimate continuation.
The existing C07/C12 task ownership records were not replaced. The source
pin and proof pin make every partial finding reviewable without turning
the requested score into an assumed conclusion.
