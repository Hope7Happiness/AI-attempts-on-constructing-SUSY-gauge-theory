# Main evidence for Wilson–Majorana and adjoint overlap

12 December 2026, America/Los_Angeles. Li Botao, human operator.
OpenAI Codex GPT-6 /root, integration and verification.
Tasks [#15](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/15)
B08-wilson, [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149)
cliff40-15 and [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
overlap-adjoint-20261205. Input main `f606c803ba774e185320e63950c5b250f40aff44`.

## Evidence boundary

The input ledger has 1,288 sources. The two active routes cite 609 distinct
commit and path pairs in the closure evidence of their atomic records.
The direct Git comparison gives the following partition.

| Input label and actual location | Distinct source records |
|---|---:|
| Assessed main, already reachable | 416 |
| Historical PR label, already reachable | 134 |
| Historical PR label, outside the input main | 59 |

The 59 records use 58 distinct paths. C04 has the same proof at two revisions.
The archive preserves all 58 plus 144 supporting files. All 202 files are
at their original paths with unchanged bytes and authorship. The underlying
three PRs stay separate. Their other work is outside this integration.

| PR | Inspected head | Direct paths | Support |
|---|---|---:|---:|
| [#166](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/166) | `2ba2f6970e4f4ab87f25911f5f1dcb94287b9151` | 29 | 117 |
| [#239](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/239) | `ec52621d5f3b68c565bc20562091d8332c18b6bb` | 8 | 11 |
| [#268](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/268) | `257969de6f6c691dbe721b14bd6e66e50d3bd2d5` | 21 | 16 |

For the 134 records already reachable, 130 have the same bytes at
the same path in the input tree. Three stage-25 proofs or checks moved
to `archive/dormant_routes/native_25_26/`. The original B08 README survives
in `refining_original_ward/inputs/original_b08.md`. Two revisions of the
same all-slab transfer proof use one blob at one path. Thus the 193
historical PR records have 191 distinct counterparts. The [verifier](verify_inputs.py)
checks each original, including both occurrences of each shared proof.
The [manifest](sources.json) retains source commits, Git blobs, modes and
SHA-256 for the import. The [citation map](original_links.md) locates the
copied Wilson references, including the two superseded scoring utilities
that were deliberately left in their historical trees. See also the
[C07 source clarification](c07_sources.md).

## Replay

Use a full checkout with the three recorded PR heads available. A shallow
checkout can run the local file check alone. The last command below checks
a specified integration revision. The variable here selects the candidate
that finalized the manifest check.

```sh
d=docs/maintenance/reviews/main_evidence_20261213
python3 -I -B "$d/verify_inputs.py" --files-only
git fetch --no-tags origin 2ba2f6970e4f4ab87f25911f5f1dcb94287b9151 ec52621d5f3b68c565bc20562091d8332c18b6bb 257969de6f6c691dbe721b14bd6e66e50d3bd2d5
python3 -I -B "$d/verify_inputs.py" --coverage c417ed9e6c87f1154aff4aa23ccdc8bdf249cc56
```

On Darwin with Python 3.14.3, SymPy 1.14.0 and Node 22.22.0, the following
19 distinct entry points passed. Use a temporary directory for the captured
output. The Wilson results comprise twelve common-zero groups, 36 calibration
checks, nineteen Wronskian groups, five current groups with 389 exact
assertions and two positive-endpoint groups. The positive-endpoint output
and calibration output each equal their saved receipt byte for byte.
The overlap replays include the earlier quartic chart and retain one copy
of the Peierls checker.

```sh
set -e
w=$(mktemp -d)
b=n1/research/cliff40_20261126/15
t=$b/b08_actual_tuning_20261128/tuning
m=$b/b08_numerator_conditioning/mass
e=$b/b08_complete_current_energy_20261128/integrated
python3 -I -B "$t/verify_original_ward_common_zero_geometry.py" --check > "$w/commonzero_replay.json"
python3 -I -B "$m/verify_full_ward_numerator_calibration.py" > "$w/calibration_replay.json"
cmp "$m/verification.json" "$w/calibration_replay.json"
python3 -I -B "$e/verify_complete_current_short_time_bound.py" --check
f=n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/mass; python3 -I -B "$f/verify_explicit_positive_endpoint.py" > "$w/positive_replay.json"; cmp "$f/explicit_positive_endpoint_receipt.json" "$w/positive_replay.json"; shasum -a 256 "$w/positive_replay.json"
shasum -a 256 "$w/commonzero_replay.json" "$w/calibration_replay.json"
python3 -I -B n1/research/cliff40_20261126/15/b08_physical_conditioning_20261128/shape/verify_strict_physical_wronskian.py --check
o=n1/research/openai_november_reproduction_20261201/overlap
for f in "$o"/*.cjs "$o"/*.mjs; do echo "$f"; node "$f"; done
for f in "$o"/*.py; do echo "$f"; python3 -I -B "$f"; done
```

The [Wilson replay review](wdep_review.md),
[overlap scope review](ovdep_review.md) and
[byte audit](bytes_review.md) are distinct internal AI reviews.
The checks concern the specified files and finite calculations.
They grant zero new scientific credit. In particular they do not establish
the signed lower Ward signal, the physical critical trajectory, complete
overlap massless source normalization or repeated output admission.
No historical score inside an imported manuscript replaces the current
canonical assessment.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
