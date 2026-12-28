# Reproducing the projected angular measurement argument

[Statement](README.md) · [Lifted measurements](MARKED.md) · [Angular measurements](OBSERVED.md) · [Compact rotations](CIRCULAR.md) · [Euclidean tests](EUCLIDEAN.md) · [Shell measurements](SHELL.md) · [Scalar relation](RELATION.md) · [Dotted spin](MODES.md) · [Energy bands](WINDOWS.md) · [Reference measurements](REFERENCE.md) · [Physical rays](LABORATORY.md) · [Currents](CURRENTS.md) · [Observable quotient](QUOTIENT.md) · [Sample conditions](SAMPLES.md) · [Trace and quantifiers](MEASUREMENT.md) · [Field sources](Sources.sha256) · [Earlier bounds](../LocalBounds/ProofSources.sha256)

The proof layer contains 546 source files with 1,786 public theorems. Of these, 216 files and 700 theorems were present in the [tensor reduction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7b72523421c6cbf519dd818ef1742df0d329fef5/n1/research/mass_gap_formal_20261227/PhysicalFields/REPLAY.md). The angular reduction added 88 files and 268 theorems. The subsequent compact measurements and stress argument add 45 files and 134 theorems. The physical ray argument adds 23 files and 55 theorems. The matrix-element reduction adds 8 files and 23 theorems. The reference-frame reduction adds 17 files and 75 theorems. The energy-band reduction adds 10 files and 28 theorems. The dotted spin reduction adds 10 files and 57 theorems. The weak charge and parity-sample reduction adds 16 files and 36 theorems. The field action and quotient add 22 files and 58 theorems. The construction of the currents adds 11 files and 34 theorems. The scalar relation argument adds 17 files and 75 theorems. The two-insertion shell argument adds 9 files and 28 theorems. The Euclidean shell argument adds 18 files and 86 theorems. The compact stabilizer argument adds 9 files and 35 theorems. The angular measurement argument adds 15 files and 56 theorems. The projected angular measurement argument adds 12 files and 38 theorems. The following counts include the pinned inputs.

| Graph | Parent modules | Earlier local bounds | Field sources | Import lists | Total modules | Public theorems |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Prior](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3854b445723dc42df7d2602ccdbc5ff6c3feaca7) | 259 | 98 | 546 | 2 | 905 | 4,554 |
| [Extended](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a726649c896765f332f6d4f447f0c0ca4ac64dc9) | 374 | 98 | 546 | 2 | 1,020 | 5,193 |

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
d14d696343cac1dd9d0426d4bfe95ea08b36cd9b9d324cbd4668f1510810ccbd  prior-sources/inputs.json
e95c6b42d3fbff239acfa88ef2e0622712e91a204ceadb2c1eb28fd1c038d2e8  extended-sources/inputs.json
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

Repeat the preparation and incremental steps for `mode=419` and `mode=432`. The latter uses Lean 4.32.0 at `8c9756b28d64dab099da31a4c09229a9e6a2ef35` and Mathlib at `81a5d257c8e410db227a6665ed08f64fea08e997`. It applies [75 field edits in 52 modules](../../../../lean/replay_432/field_edits.jsonl) and [79 supplemental edits in 36 modules](../../../../lean/replay_432/supplement_edits.jsonl) in scratch space, with `-Dbackward.isDefEq.respectTransparency=false`. Two of the field edits use `simpa using!` in [ComplexAxis](LocalBounds/ComplexAxis.lean#L55) for conversion at the complex additive group instance. Four more edits in [ComplexJet](LocalBounds/ComplexJet.lean) and [OrbitJet](LocalBounds/OrbitJet.lean) use `using!` or `convert!` for the same elaboration change. [CartanWords](LocalBounds/CartanWords.lean#L65) omits a redundant simplification in the 4.32 scratch copy. [EuclideanJet](LocalBounds/EuclideanJet.lean) uses pointwise addition, scalar multiplication and multiplication at the function level. [EuclideanSeries](LocalBounds/EuclideanSeries.lean#L31) unfolds function composition. [EntireFields](LocalBounds/EntireFields.lean) uses `using!` at four conversions involving function spaces. [WilsonTrace](LocalBounds/WilsonTrace.lean) and [WilsonModes](LocalBounds/WilsonModes.lean) use three additional simplifier adjustments in Lean 4.32. [RotationEigen](LocalBounds/RotationEigen.lean) uses the new Mathlib matrix spectrum import path, the eigenvector unitary property and a conversion adjustment. [ComplexColumn](LocalBounds/ComplexColumn.lean) and [CompactAction](LocalBounds/CompactAction.lean) adjust conversion and function multiplication. The driver checks the import list after identifying the two matrix spectrum paths. Both versions use `--trust=0`. The driver compares each public name and its reported axioms to the environment scan. Only `propext`, `Classical.choice` and `Quot.sound` are allowed.

## Verified runs

The clean 4.19 build checked all 1,020 modules from source, with zero warnings. Its 5,193 public theorem reports split into 1,863 parent, 1,544 local-bound and 1,786 field theorems. The public name and axiom map agreed byte for byte with both extended incremental runs.

| Graph | Lean | Reused | Built | Constants | Theorem occurrences | Distinct theorem names | Warnings in built modules |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Prior | 4.19 | 358 | 547 | 16,127 | 10,918 | 10,909 | 0 |
| Prior | 4.32 | 358 | 547 | 16,912 | 11,458 | 11,433 | 768 |
| Extended | 4.19 | 904 | 116 | 18,104 | 12,288 | 12,275 | 0 |
| Extended | 4.32 | 904 | 116 | 19,003 | 12,888 | 12,858 | 88 |

The scans include generated theorems. A few generated names such as `eq_1` and `congr_simp` occur in multiple modules. The occurrence count keeps the module index. No public theorem name is repeated. The public counts in the first table are the names declared and audited by the project. The warning column counts diagnostics from the newly compiled part of each run. Both 4.32 stages retain warnings.

The checks above use modest example job counts. The recorded clean run used 14 jobs with four threads each. The incremental runs used 14 jobs with four threads in 4.19, ten with three in 4.32 and ten native scan shards. The following SHA-256 values identify the checked outputs. File order in environment dumps may depend on the scanner and its shard count.

```text
488677a51bea69e913c147cc7fe98e6834049ae5d1768c951bc63ad4e807ed6d  clean/audit.json
e3acdb6b4dd85a95e9fab01e77dc6d9027d51ec9025f49f7faa83fbba4a221e4  prior/public.json (both versions)
d379979633af0a0ee1b3fe35c6033f52f12f4f01906b9d6c522a219dc0777b8e  extended/public.json (both versions)
0f403c9b4e31fbad1fdf1466a5a8b2369d80e8141aa357c1bb933a5d0f7e1f87  prior-419/audit.jsonl
62922001c26dff76173681cf402684c285979b173ddd7dc792f68fa201db37ac  prior-432/audit.jsonl
16d2bfd39bdee6eac69309d39933f344f7b54a50d1e6966b1d660fb674dd83ea  extended-419/audit.jsonl
6cf90ef26b9b880130b0da4f9869e63b399eb473fdcb6372f30d3cfc6917c60b  extended-432/audit.jsonl
```

These runs check the Lean implications and their allowed axioms. Verifying the interpretation of the physical inputs requires a separate mathematical review.
