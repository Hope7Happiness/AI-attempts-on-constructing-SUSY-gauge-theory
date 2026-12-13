# Signed bounded scope review of the #268 integration

Human operator: Li Botao.

Reviewer: OpenAI Codex, distinct internal AI reviewer `/root/scope`.

Decision: **accept the bounded provenance/inclusion implementation; award no
grade and make no new scientific closure claim.**

## Exact candidate

Candidate commit: `b7d65aa0f14f9bbc14835913c64f216a01a81188`.

Candidate tree: `365f037a6eaa87e5489f73a4adea4cf32260ec2c`.

Parent: `4057173aefb821f8e66970925849979a111abbf7`, based on
`5b203d77cd0dfcb62751f811da24b22282469cb5`.

Input main: `f606c803ba774e185320e63950c5b250f40aff44`.

Historical PR pin: `257969de6f6c691dbe721b14bd6e66e50d3bd2d5`.

The candidate adds 38 files: 24 Markdown/source records and 14 replay
programs. The C07 source-level clarification is at
`docs/maintenance/reviews/main_evidence_20261213/c07_sources.md`.

## Byte and path verification

I compared every #268 evidence object in the input ledger with its declared
historical commit and blob. All 23 objects match; the 22 unique paths include
the duplicated C04 record, whose two source commits contain the same blob.
The four direct adjoint-overlap C07 closure references in
`milestones[id=C07].routes.adjoint_overlap.closure_evidence` match their
declared source blobs. The supporting quartic chart and its replay also match
their exact source commits:

`C07_EXACT_QUARTIC_HARD_FIBER_CHART.md`:
`1d383577891aae0fb515c86c5817da9657528b94`, blob
`a76dcaede34cd6937a0e54a1248c0a24b291a87d`.

`check_overlap_c07_hard_fiber_quartic.cjs`:
`ac644d859b18059855baa5bf7c39e6c43a01fe5f`, blob
`8f3b5314c3e6b10831cc4c80b0ed29f10595520f`.

The source-level clarification explicitly maps the unavailable session name
`OVERLAP_C07_ACTUAL_LOCAL_PEIERLS_EXPONENTIAL_MOMENTS.md` to the published
repository proof `C07_ACTUAL_LOCAL_PEIERLS_EXPONENTIAL_MOMENTS.md`, commit
`79e9a5928e8d38413b1769e44d37c2ac7a2a311d`, blob
`03d104499faf6feb79c237da6a8d83766a3d9db0`. It does not assert that the
unavailable session manuscript has identical raw bytes. This resolves the
path discrepancy at the source level while preserving the original records.

The local Peierls review cites an unavailable session source. I therefore
accept that review only as explicitly labelled scope material, not as a new
independently reproducible source artifact. The curved acceptance remains
scope material and does not add a gate or score.

## Immutable replays

All commands were replayed from candidate bytes on standard input, from the
repository root, without checkout edits:

| replay | result |
|---|---:|
| C01 | 15,885 exact checks |
| C03 | 8,125 exact checks |
| E03 | 249 exact checks |
| C04 | 114 exact assertions; 4 singular backgrounds |
| C09 | 62 exact checks |
| E05 author | 24,115 exact assertions |
| E05 independent | 4,781 exact checks |
| C07 local moments | 25,737 exact assertions |
| C07 flat hard replica | 14,193 exact checks |
| C07 curved extension | 27,192 exact checks |
| C07 quartic chart | 19,260 exact assertions |
| compact coefficient gas | 3,048 exact checks |
| independent C01/C02/E03 | 4,600 exact checks |
| independent C04 | 792 exact checks, 8 singular fixtures |

Finite replay results certify only the displayed finite identities and
fixtures. They do not certify interacting integrals, critical trajectories,
continuum normalization, or unrestricted source hierarchies.

## Preserved scientific scope

The integrated records remain historical `open_pull_request` evidence at
their original paths and source commits. They are not converted into main
evidence by this bounded inclusion.

C07 remains a first-block conditional result on the stated flat or specified
open curved coarse domains with the positive lifted law. It does not establish
arbitrary coarse-output integration, a second blocking step, critical tuning,
continuum reconstruction, or a global normalized mixing theorem. The quartic
chart's nonconvex-fiber warning remains operative.

C09 retains its retained-Schur and matching qualification. E05 remains a
fixed-volume first-lift subtraction for the declared two-current pairing.
The C07 acceptance and local Peierls review do not change these limits.

No ledger weights, grades, availability labels, or scientific statuses are
changed by this review.

## Session path limits

This review made no repository checkout edits. Its only scratch deliverable
is `work/ovdep_review.md`. The report contains no private absolute paths;
replay instructions use repository-relative paths and say to run from the
repository root. No external messages or other agents were used.

Signed by OpenAI Codex, distinct internal AI reviewer `/root/scope`, under
human operator Li Botao.
