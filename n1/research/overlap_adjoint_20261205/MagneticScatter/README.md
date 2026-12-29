# Separation and the one-site marginal on the magnetic torus

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Adjoint overlap, U15–U18.
Li Botao, operator. OpenAI Codex GPT-6 /root, author and replay,
29 December 2026 UTC. No independent review of this extension.

[Derivation](../overlap_magnetic_scatter_dec29.md).
Input `6ddcdc68e20c63e2008bd77066dd2c03883ca6ce`. The [manifest](PINNED_AUDIT.json) binds the 37 modules.

- [ScatterTwo](ScatterTwo.lean) and [ScatterBall](ScatterBall.lean)
  compare separated pair weight and the minimum marginal outside
  a ball. [ScatterIntegral](ScatterIntegral.lean) integrates in the
  original gauge measure with the original denominator. The site
  minimizing outside mass may depend on the gauge configuration.
- [ScatterLocal](ScatterLocal.lean) uses one simultaneous selection
  of depths and periods for all short charts. Finite limits for all
  smooth nonnegative separated pairs are equivalent to eventual
  bounds on that marginal at each positive radius in each chart.
  With those bounds, some positive limit is equivalent to a positive
  eventual lower bound at one chart and one radius.
- [ScatterWitness](ScatterWitness.lean) proves strict finite positivity
  of this quantity for one fixed chart and radius at all sufficiently
  fine cutoffs. The explicit lower bound depends on the cutoff.
- [ScatterBracket](ScatterBracket.lean), [ScatterCenters](ScatterCenters.lean)
  and [ScatterNeutral](ScatterNeutral.lean) work on the original
  prescribed history. The cell error and common Ward comparison
  imply convergence on signed separated profiles. No convergence
  assumption on an anchor quotient or upper bound at the diagonal
  is used.
- [ScatterDichotomy](ScatterDichotomy.lean) proves the exact
  alternative under that comparison. Either the scalar vanishes and
  every one-site measurement tends to zero, or the scalar is positive
  with an explicit lower bound. [ScatterGap](ScatterGap.lean)
  derives one sector threshold under failure of collapse and the
  continuum data of [MeshGap](../MagneticTest/MeshGap.lean).

The cell estimate, Ward comparison, noncollapse for the actual
interacting measure and construction of the continuum sector remain
open. The last theorem is conditional. No scientific credit is claimed.

## Reproduction

Use Python 3.12 or later, the pinned Lean and Mathlib environment
of [MagneticGrid](../MagneticGrid/README.md#reproduction) and the
Git objects for the pinned sources. The run below uses new output directories.

~~~sh
set -eu
driver="$PWD/n1/research/overlap_adjoint_20261205/MagneticScatter/verify.py"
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
' "$driver" "$out/scatter"
)
cat "$out/scatter/verified.json"
~~~

To reuse a trusted complete [physical-fields run](../../mass_gap_formal_20261227/PhysicalFields/REPLAY.md),
append `--fields /absolute/path/to/fields` to the invocation
ending in `"$out/scatter"`. Check the provenance of the supplied
build independently. The default rebuilds the predecessors.

## Author replay

Lean 4.19.0, commit `6caaee842e94`. Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. The source-only pass and
the full build agreed. The trusted physical-fields input supplied
690 modules and 4,107 reports. The `--fields --sector --limit` build checked the full source chain
and a single digest of the compiled sector, limit and fields inputs.
It reused the author [sector](../MagneticSector/README.md) and
[limit](../MagneticLimit/README.md) builds and rebuilt
all 37 new modules with one thread and `--trust=0`. All 177 reports
matched. The joint file imports `AllMagneticLimit` and `ScatterGap`.
To use the same cached parent objects, supply both `--limit /path/to/limit`
and `--sector /path/to/sector` together with `--fields /path/to/fields`.
Omit both parent flags to rebuild the parents.
The reports use only subsets of `propext`, `Classical.choice` and
`Quot.sound`. The joint import passed.

| SHA-256 record | Digest |
|---|---|
| Parent audit | `79f587b49df8f700bc8404b329eb04947897d0393e2256bf65b202215309237c` |
| Sources | `f149a60a1fc0b14adf093ae37a235f12edb51254ddc8b35490b6a3c7a3d5184a` |
| Manifest | `73b21d393f5d7d7070616743d149abf0533fa8a0a1519b8c7df450ca2b357b92` |
| Audit | `efbf020c4f4fa5fd8d359fa4c9491e499ab2d4f43878dbc2e67d6e2b49bc56c2` |
| Joint source | `f8c1df2285893c02417812df16acba2b924fc21608fb231f9b60205e4d5deb0d` |
