# Convergence of the four magnetic modes on the auxiliary torus

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Adjoint overlap, U14–U16.
Li Botao, operator. OpenAI Codex GPT-6 /root, author and replay,
29 December 2026 UTC. No independent review of this extension.

[Derivation](../overlap_magnetic_limit_dec29.md).
Input `501d14c3aed56b2aaea064c7df38a146f15f29b4`. The [manifest](PINNED_AUDIT.json) binds 74 modules.

- [EdgeResidual](EdgeResidual.lean) and [TileTransfer](TileTransfer.lean)
  compare columns across exact subdivisions by commuting the signed
  transports and summing the second-order differences. The width is
  free at each grid size.
- [CellLimit](CellLimit.lean) gives one projection for all admitted
  starting sides and an explicit operator norm bound. [CellFour](CellFour.lean)
  proves complex rank four. [CellKernel](CellKernel.lean) proves
  the weak Dirac equation, the inclusion of the smooth kernel, and
  the complement estimate on $C^2$ sections. The regularity and
  analytic continuation argument identifying the entire smooth
  kernel is a written proof in §3 of the derivation.
- [CellTerminal](CellTerminal.lean) proves convergence of paired
  readings for arbitrary continuous real profiles on all admitted
  stationary graphs. [LocalChoice](LocalChoice.lean) selects a fixed
  separated pair of smooth cells in one short chart without using
  analytic regularity.
- [FieldApplication](FieldApplication.lean) proves `short_pair` and
  `reference_and_limit`. The same cells give a positive terminal
  reading and a strictly positive normalized original microscopic
  integral at every sufficiently fine cutoff. Its lower bound depends
  on the cutoff. Neither the physical mass gap nor a cutoff-independent
  interacting lower bound follows.

## Reproduction

Use Python 3.12 or later, the pinned Lean and Mathlib environment
of [MagneticGrid](../MagneticGrid/README.md#reproduction) and the
Git objects for the pinned sources. The run below uses new output directories.

~~~sh
set -eu
driver="$PWD/n1/research/overlap_adjoint_20261205/MagneticLimit/verify.py"
out=$(mktemp -d)
python3 -I -B -W error "$driver" "$out/sources" --sources-only
(
  cd n1/research/mass_gap_formal_20261227
  lake env python3 -I -B -c '
import os, sys
from pathlib import Path
here = Path(".lake/build/lib/lean").resolve()
os.environ["LEAN_PATH"] = os.pathsep.join(
    p for p in os.environ["LEAN_PATH"].split(os.pathsep)
    if p and Path(p).resolve() != here)
os.execv(sys.executable, [sys.executable, "-I", "-B", "-W", "error", "-u", *sys.argv[1:]])
' "$driver" "$out/limit"
)
cat "$out/limit/verified.json"
~~~

To reuse a trusted complete [physical-fields run](../../mass_gap_formal_20261227/PhysicalFields/REPLAY.md),
append `--fields /absolute/path/to/fields` to the invocation
ending in `"$out/limit"`. Check the provenance of the supplied
build independently. The default rebuilds the predecessors.

The optional `--sector /absolute/path/to/sector` follows `--fields`
and accepts only the compiled files of the completed author replay.
The verifier checks a fresh source traversal, the sector audit and a
single combined SHA-256 of the sector and fields object lists and bytes.
For independently generated objects, omit `--sector`.

## Author replay

Lean 4.19.0, commit `6caaee842e94`. Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. The source-only pass and
the full build agreed. The trusted physical-fields input supplied
690 modules and 4,107 reports. The `--fields --sector` run reused the
verified [sector build](../MagneticSector/README.md), after checking the
source chain and the digest of all compiled parent modules, and rebuilt
all 74 new modules using one thread and `--trust=0`. The 256 reports
matched. The joint file imports `AllMagneticSector` and `FieldApplication`.
The reports use only subsets of `propext`, `Classical.choice` and
`Quot.sound`. The joint import passed.

| SHA-256 record | Digest |
|---|---|
| Parent audit | `5a2a64bac3dc1ed8a2246224e14bca9a4b53e3f161b1ed2cf5e7258139ed24fe` |
| Sources | `04d6ec0a2f63c51dcd9245d1ddedecd94c527b7afcc7fd8f36d8628a3a216026` |
| Manifest | `0e94b14291491450df9464a2f4e258aba9eae2c93873fb6fe69558620b097c92` |
| Audit | `79f587b49df8f700bc8404b329eb04947897d0393e2256bf65b202215309237c` |
| Joint source | `bce06f2a7d750cc25301816ee78043aae32f0ec90a20d52114f9374c27b0375a` |
