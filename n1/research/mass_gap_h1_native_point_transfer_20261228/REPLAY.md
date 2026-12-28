# Reproducing the native point-transfer proof

[Statement and residual hypotheses](README.md) · [Kernel driver](verify.py) · [Source closure](sources.json)

All 1,263 earlier Lean sources match [fe2fa872c](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/fe2fa872c9d7454c973aad7b4a07fb72b3c08763). The new files use the module prefix `D4Bridge` and the namespace `XuGap.NativeSchwartz`.

## Source check

From the repository root, with Python 3.9 or later, run

```bash
d=n1/research/mass_gap_h1_native_point_transfer_20261228
python3 -I -B -W error "$d/verify.py" --sources-only
```

This checks the lock, source bytes, imports, reachability and explicit audit names without running Lean. The driver copies each source to the corresponding module path in a new directory. It rejects duplicate audited names and unexpected declarations among the public statements of this supplement.

## Kernel replay

Use Lean 4.19.0 (commit `6caaee842e94`) and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with the [pinned dependencies](../mass_gap_formal_20261227/lake-manifest.json). No previous project objects are needed. In a prepared checkout with Lake dependencies built in the formal project, run

```bash
python3 -I -B -W error "$d/verify.py" --jobs 2
```

The recorded isolated replay used Bash, Python 3.10.12 and the following explicit package paths. Set `lean` to the absolute executable path and `math` to the matching built Mathlib checkout. The explicit mode checks the project manifest and compiler version. It relies on the operator to provision matching trusted external package libraries. Our environment checked its recorded package-object hashes before starting the driver.

```bash
set -euo pipefail
d=n1/research/mass_gap_h1_native_point_transfer_20261228
scratch=$(mktemp -d)
args=(--library "$math/.lake/build/lib/lean")
for p in "$math"/.lake/packages/*/.lake/build/lib/lean
do
  if test -d "$p"
  then
    args+=(--library "$p")
  fi
done
python3 -I -B -W error -u "$d/verify.py" --lean "$lean" \
  "${args[@]}" --out "$scratch/proofs" --jobs 20
sha256sum "$d/sources.json" "$scratch/proofs/reports/PublicCheck.log"
```

Every source is rebuilt with `-j1 --trust=0`. The verifier accepts only explicit axiom reports, allowing `propext`, `Classical.choice` and `Quot.sound`. It then checks the 659 new public names again in one file importing only `D4Bridge.WeakChargeGap`.

| Layer | Modules | Distinct audited names |
| --- | ---: | ---: |
| Formal project and root inputs | 925 | 3,998 |
| Earlier native supplements | 338 | 1,024 |
| This supplement | 198 | 659 |
| Total | 1,461 | 5,681 |

The new names comprise 524 theorems and 135 definitions. The second check is excluded from the total. The clean run reported zero diagnostics. These SHA-256 values identify the inputs and the single-import report.

```text
f83c38e10217a4c870ba818e0947c8f4c4e02d51d88694803f55da6f52a34e8a  sources.json
a2688a9f6b88f6c8db574c9c4967bc2cd978a2d94e434b2402a9964b75d3aeff  proofs/reports/PublicCheck.log
```

A second local check compared the returned logs and the staged bytes with every locked source and checked the same 659 reports against the per-module records. Mathematical review of the interface to the physical theory is separate.
