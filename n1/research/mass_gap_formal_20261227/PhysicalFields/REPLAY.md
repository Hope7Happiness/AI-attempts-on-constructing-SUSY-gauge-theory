# Reproducing the compact measurement and stress reduction

[Statement](README.md) · [Trace and quantifiers](MEASUREMENT.md) · [Field sources](Sources.sha256) · [Earlier bounds](../LocalBounds/ProofSources.sha256)

The proof layer contains 349 source files with 1,102 public theorems. Of these, 216 files and 700 theorems were present in the [tensor reduction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7b72523421c6cbf519dd818ef1742df0d329fef5/n1/research/mass_gap_formal_20261227/PhysicalFields/REPLAY.md). The angular reduction added 88 files and 268 theorems. The subsequent compact measurements and stress argument add 45 files and 134 theorems. The following counts include the pinned inputs.

| Graph | Parent modules | Earlier local bounds | Field sources | Import lists | Total modules | Public theorems |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Prior](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3854b445723dc42df7d2602ccdbc5ff6c3feaca7) | 259 | 98 | 349 | 2 | 708 | 3,870 |
| [Extended](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a726649c896765f332f6d4f447f0c0ca4ac64dc9) | 374 | 98 | 349 | 2 | 823 | 4,509 |

The [source verifier](verify_fields.py) pins two historical parents, including their own verification programs. Later changes to the parent ledger or verifier can invalidate a direct invocation on a moving checkout. Use the two archives below. The verifier puts the three extra imports of the extended prelude (`PhysicalLift`, `SmallMeasurement` and `HookWord`) in the final aggregate, preserving the checked 19-import prelude for the older proofs. All 115 extra modules and 639 extra public statements are in the extended environment.

Two integration details matter. The proof in [RaySpan](LocalBounds/RaySpan.lean) uses `ring_nf` directly in four branches to avoid suggestions in the 4.19 output. A first 4.19 run failed on name resolution in [AngularSamples](LocalBounds/AngularSamples.lean). The source now names `BoostCover.angular_cover` explicitly. All results below use the same corrected inputs.

## Prepare both source trees

Use Bash from the repository root, Python 3.10 or later and a local clone containing the two parent commits. For a source check alone set `tmp=$(mktemp -d)`. For the incremental replay first follow [the small-region instructions](../../../../lean/replay_432/REGIONS.md) through the `regions.py` step. Keep its `tmp`, `mode`, `lean` and `math`. Use a separate scratch directory for each Lean version.

```bash
set -euo pipefail
d=n1/research/mass_gap_formal_20261227
q="$d/PhysicalFields"
r=lean/replay_432
snap=$(git rev-parse HEAD)
for graph in prior extended
do
  if test "$graph" = prior
  then
    pin=3854b445723dc42df7d2602ccdbc5ff6c3feaca7
  else
    pin=a726649c896765f332f6d4f447f0c0ca4ac64dc9
  fi
  git cat-file -e "$pin^{commit}"
  mkdir "$tmp/$graph"
  git archive "$pin" -- lean "$d" | tar -x -C "$tmp/$graph"
  git archive "$snap" -- "$r" "$d/LocalBounds" "$q" | tar -x -C "$tmp/$graph"
  python3 -I -B -W error "$tmp/$graph/$q/verify_fields.py" \
    "$tmp/$graph-sources" --sources-only
done
(
  cd "$tmp"
  sha256sum -c - <<'PINS'
100420534df76e8b6f110710bdc118127e4a563fe85ce03231767149d9c91056  prior-sources/inputs.json
f1c66d677461988dae38520590594c1d34c0e6de2313a12ff4d20d2e8cc6dd92  extended-sources/inputs.json
PINS
)
```

Each `inputs.json` records module digests, imports and public theorem names. The two generated import lists have no declarations. The source check alone does not start Lean.

## Clean Lean 4.19.0 replay

Set `lean` to the absolute path of the Lean 4.19.0 executable (commit `6caaee842e94`) and `math` to the absolute path of a built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Use only its dependency libraries. No earlier project objects are required.

```bash
libs="$math/.lake/build/lib/lean"
for path in "$math"/.lake/packages/*/.lake/build/lib/lean
do
  if test -d "$path"
  then
    libs="$libs:$path"
  fi
done
PATH="$(dirname "$lean"):$PATH" LEAN_PATH="$libs" \
  python3 -I -B -W error -u "$tmp/extended/$q/verify_fields.py" \
    "$tmp/clean" --jobs 4 --threads 2
cmp "$tmp/clean/inputs.json" "$tmp/extended-sources/inputs.json"
sha256sum "$tmp/clean/audit.json"
```

## Incremental replay and environment audit

The [driver](../../../../lean/replay_432/fields.py) starts from the audited local output of `regions.py`. It checks the source and object hashes, retained import closure, per-module reports and the final environment. Use a trusted local build for the prerequisite. A manifest shipped with a cache only establishes consistency with that manifest.

```bash
python3 -I -B -W error -u "$tmp/prior/$r/fields.py" --mode "$mode" \
  --lean "$lean" --mathlib "$math" --base "$tmp/inc" \
  --out "$tmp/fields" --jobs 4 --threads 2
python3 -I -B -W error -u "$tmp/extended/$r/fields.py" --mode "$mode" \
  --lean "$lean" --mathlib "$math" --base "$tmp/fields" \
  --out "$tmp/join" --supplement --jobs 4 --threads 2
for stage in fields join
do
  cat "$tmp/$stage/verified.json"
  sha256sum "$tmp/$stage/public.json" "$tmp/$stage/audit.jsonl"
done
```

Repeat the preparation and incremental steps for `mode=419` and `mode=432`. The latter uses Lean 4.32.0 at `8c9756b28d64dab099da31a4c09229a9e6a2ef35` and Mathlib at `81a5d257c8e410db227a6665ed08f64fea08e997`. It applies [49 field edits in 37 modules](../../../../lean/replay_432/field_edits.jsonl) and [79 supplemental edits in 36 modules](../../../../lean/replay_432/supplement_edits.jsonl) in scratch space, with `-Dbackward.isDefEq.respectTransparency=false`. Both versions use `--trust=0`. The driver compares each public name and its reported axioms to the environment scan. Only `propext`, `Classical.choice` and `Quot.sound` are allowed.

## Verified runs

The clean 4.19 build checked all 823 modules from source, with zero warnings. Its 4,509 public theorem reports split into 1,863 parent, 1,544 local-bound and 1,102 field theorems. The public name and axiom map agreed byte for byte with both extended incremental runs.

| Graph | Lean | Reused | Built | Constants | Theorem occurrences | Distinct theorem names | Warnings in built modules |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Prior | 4.19 | 358 | 350 | 14,485 | 9,573 | 9,566 | 0 |
| Prior | 4.32 | 358 | 350 | 15,285 | 10,132 | 10,113 | 559 |
| Extended | 4.19 | 707 | 116 | 16,462 | 10,943 | 10,932 | 0 |
| Extended | 4.32 | 707 | 116 | 17,376 | 11,562 | 11,538 | 88 |

The scans include generated theorems. A few generated names such as `eq_1` and `congr_simp` occur in multiple modules. The occurrence count keeps the module index. No public theorem name is repeated. The public counts in the first table are the names declared and audited by the project. The warning column counts diagnostics from the newly compiled part of each run. Both 4.32 stages retain warnings.

The checks above use modest example job counts. The recorded clean run used 14 jobs with four threads each. The incremental runs used 14 jobs with four threads in 4.19, ten with three in 4.32 and ten native scan shards. The following SHA-256 values identify the checked outputs. File order in environment dumps may depend on the scanner and its shard count.

```text
295f1fc5e373a905501e51a08e1206fba4145e87f6432cd07fdec0d0bc0da1b6  clean/audit.json
35819eb1dc368a3cd0c0ecdc7cb3ebd8e0e0e193e6799245626d4eface5f68cc  prior/public.json (both versions)
390c683dcd2cbd55a853d906efc349bedb30103f2db7a168ffb7919819bb3200  extended/public.json (both versions)
f0fbfbf1c822ba7a15c3dbcb4c216d0e83a6b6de639909d67080c0d1b6f5c74f  prior-419/audit.jsonl
dfdb1f66b87471f74a8b5237b6536fe7dd0130936669e1a194adb13275a0f997  prior-432/audit.jsonl
8aff8bdcbbbb5e8f175f9f115490333211e1c6fe89cbda489f0cefb92dbcbc56  extended-419/audit.jsonl
423ddc0ab6a683a381a17813e5f32244a3fca7fd72635e695ea525c9aa789460  extended-432/audit.jsonl
```

These runs check the Lean implications and their allowed axioms. Verifying the interpretation of the physical inputs requires a separate mathematical review.
