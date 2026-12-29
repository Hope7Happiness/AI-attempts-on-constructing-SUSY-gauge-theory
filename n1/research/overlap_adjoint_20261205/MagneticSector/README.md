# Finite magnetic positivity and the two-source criterion

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Adjoint overlap, U14–U16.
Li Botao, operator. OpenAI Codex GPT-6 /root, author and replay,
29 December 2026 UTC. No independent review of this extension.

[Derivation](../overlap_magnetic_sector_dec29.md).
Input `dbedf00210b0ded2e7bb918a653004dd7402f3ed`.
The [manifest](PINNED_AUDIT.json) pins all 51 local modules.

- [TopScale](TopScale.lean) bounds the signed reduced determinant from
  the pointwise complement estimate. [WideBand](WideBand.lean) compares
  the exact periodic overlap to the center word on the link ball of
  radius $1/(Mn)$. [WideOriginal](WideOriginal.lean) gives a common
  depth after which the original vacuum and marked integrals are both
  strictly positive, with an explicit cutoff-dependent ratio bound.
- [PairTotal](PairTotal.lean) identifies the exact support and all
  paired frames of the contributing four-mode sector. [PairCeiling](PairCeiling.lean)
  proves the unit bound and disjointness from the vacuum.
- [PairSelection](PairSelection.lean) selects one ordered sequence for
  the pair share and positive probability law. [PairDichotomy](PairDichotomy.lean)
  gives the simultaneous limit on continuous profiles when the share
  is less than one and unit-test divergence at one.
- [PairCriterion](PairCriterion.lean) retains the eventual upper bound
  on the unit reading on both sides. Within that class it characterizes
  a positive separated reading by a positive lower bound for the unit
  reading and an averaged variance bound in one of eight circle modes.

The fixed-cutoff bounds do not prove a uniform lower bound after removal
of the cutoff. The current construction and physical mass gap scores
are unchanged.

## Reproduction

Use Python 3.12 or later, the pinned Lean and Mathlib environment
of [MagneticGrid](../MagneticGrid/README.md#reproduction) and the
Git objects for the pinned sources. The run below uses new output directories.

~~~sh
set -eu
driver="$PWD/n1/research/overlap_adjoint_20261205/MagneticSector/verify.py"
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
' "$driver" "$out/sector"
)
cat "$out/sector/verified.json"
~~~

To reuse a trusted complete [physical-fields run](../../mass_gap_formal_20261227/PhysicalFields/REPLAY.md),
append `--fields /absolute/path/to/fields` to the invocation
ending in `"$out/sector"`. Check the provenance of the supplied
build independently. The default rebuilds the predecessors.

## Author replay

Lean 4.19.0, commit `6caaee842e94`. Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. The source-only pass and
the `--fields` build agreed. The trusted physical-fields input supplied
690 modules and 4,107 reports. The one-thread `--trust=0` build rebuilt
126 operator modules, 314 grid modules, 92 native modules, 134 source
modules, 52 test modules, 214 fine modules and these 51 sector modules.
All 204 reports matched. The joint file imports `AllMagneticFine`
and `PairCriterion`.
The reports use only subsets of `propext`, `Classical.choice` and
`Quot.sound`. The joint import passed.

| SHA-256 record | Digest |
|---|---|
| Parent audit | `80d868f8afd1a18f41f5f3c25b0c5c99caf28187ba044c407317b6541eb3740c` |
| Sources | `74e874d481f3a51d180f91db03191041283975da4139f7b75b0845d599331913` |
| Manifest | `1a28796f8959c06a0492c6dabbf2b49186550ab8a87673256150e587883fd65c` |
| Audit | `5a2a64bac3dc1ed8a2246224e14bca9a4b53e3f161b1ed2cf5e7258139ed24fe` |
| Joint source | `7eb8819ab3711f239d94fee253bd568d579acdcadcaeb1aafafc686f55ec0bd9` |
