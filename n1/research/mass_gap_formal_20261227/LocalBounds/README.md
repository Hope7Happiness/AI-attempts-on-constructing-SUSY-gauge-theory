# Local bounds and the conditional mass gap

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
covers the adjoint overlap route. Shaoyang Guo operated this AI-assisted
formalization and replay with GPT-6.3 Astra. This directory extends
`0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626`. The same 70 modules also compile
on the [displacement development](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bf98aac1b5c48fb2550342c34fd0ada62658018c)
and the [next displacement estimates](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/17dbdaf15cb354e8a965d4e4c612d3dc08550e82)
as well as the [tensor estimates](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8050f2740bc2237c508c00f275188c3d2c42de19).
All four builds are recorded below.
The mathematical reference is Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§§3, 6–7 and Appendices C–E, with the conventions of the
[parent development](../README.md).

## What the final Lean statement says

[SpinPhysical.lean](SpinPhysical.lean) proves two conditional statements on one
graded Hilbert space with a common smooth domain.

1. `XuGap.Compose.from_motion` selects two finite families of probes
   before the second orbit, the nonzero condensate and the common
   primitive are specified. The exact quantifiers are in
   [`from_tests`](Probes.lean). An ordinary displacement estimate on the
   first family and a strict displacement estimate on the paired vacuum
   columns on the second family suffice for the conclusion.
2. `XuGap.Compose.gap_of_motion` takes fixed witnesses for both estimates
   on every covered probe and applies the first theorem. It gives a
   single positive cutoff $d$. The projected components vanish at $2d$,
   the compressed energy at $d$ is zero, the range of the cut at $d$ is
   the vacuum span, and every nonzero point of joint spectral support
   has invariant mass at least $d$.

The earlier [field theorem](Master.lean) derives the filtered `D2.Read`
from field data and an abstract transitive action. [SpinGroup](SpinGroup.lean)
constructs a nonzero right-invariant measure on $SL(2,\mathbb C)$.
[SpinAction](SpinAction.lean) and [SpinCone](SpinCone.lean) give the action
on test directions and transitivity on the punctured future null cone.
[SpinFrame](SpinFrame.lean) constructs a frame at the pole and transports
it to every null momentum. Those data are now derived within the proof.

[PauliBoost](PauliBoost.lean) and [SpinBoost](SpinBoost.lean) construct
the directional boosts from the strongly continuous representation.
[CanonicalTranslation](CanonicalTranslation.lean) identifies the
compressed translation actions using `m.U x = Z₀.U (-x)`.
[SpinVolume](SpinVolume.lean) proves the absolute determinant is one.
[SpinSmears](SpinSmears.lean) uses that Jacobian to obtain the axial
packet law from four vacuum identities for each compactly supported
real test. [SpinPhysical](SpinPhysical.lean) combines these steps.

The hypotheses still include a point multiplet, nonzero normalization,
real smears with the prescribed primary fields, a joint spectral model,
a strongly continuous spin representation with translation covariance
and the four axial vacuum identities. The stress law, conservation,
energy cyclicity, strong locality and a local polynomial variation are
also required. The null projection must admit the specified isometric
realization with a spectral intertwiner.

The displacement results at `bf98aac1`, including
`ScaledPairFrame.rooted` and `ShellEstimate.after_derivative`, have
their own premises. Replaying them alongside this proof does not
construct witnesses for both estimates in the interacting theory.
The nonzero condensate and the common primitive also remain inputs.
These results leave H1 and the construction ledger unchanged.

## Proof dependencies

- [Continuum](Continuum.lean), [SpectralRealization](SpectralRealization.lean)
  and [Common](Common.lean) relate the smooth domain, unitary action,
  energy cutoffs and spectral integrals on the same space. The diagonal
  representation of the joint spectral measure is an input.
  `Fields.energy_cyclic` gives energy cyclicity from Hilbert cyclicity,
  positivity and the generators. `Currents.conserved` uses the divergence law.
- [Displace](Displace.lean), [Gradient](Gradient.lean) and [Timelike](Timelike.lean)
  give the shell and paired vacuum estimates for the finite test request.
  [Projection](Projection.lean), [Bridge](Bridge.lean) and [Null](Null.lean)
  handle the tensor coefficient and the null contribution under the stated
  spectral hypotheses.
- [Small](Small.lean), [Cone](Cone.lean), [Bounded](Bounded.lean) and
  [Lift](Lift.lean) pass from a small-region estimate and short smears to
  strict smallness of the compressed field. In particular,
  `D3.Units.domain_iff` identifies the energy domain condition with
  membership in all powers of the spectral weight. Under this graph
  condition `D3.small_region_from_graph` applies to an even local
  contraction with $Er\le 1$ in a physical net.
- [Scaled](Scaled.lean) identifies the two vacuum legs and the full column.
  The four-dimensional change of variables precedes removal of the left
  energy cutoff. [Hook](Hook.lean), [PhysicalHook](PhysicalHook.lean) and
  [Compose](Compose.lean) implement the tested Ward identities and the
  low-energy conclusion.
- [Mollify](Mollify.lean) proves strong convergence of time averages and
  preservation of commutation on a strictly smaller diamond.
  [LocalPolynomial](LocalPolynomial.lean) treats the graded extension to
  local polynomials. [PolynomialNet](PolynomialNet.lean) and
  [PolynomialGap](PolynomialGap.lean) use finite polynomial variations
  while keeping the bounded algebras of the double cones unchanged.
- [ConeRead](ConeRead.lean), [Covariant](Covariant.lean) and
  [Null](Null.lean) supply the null spectral read, axial covariance
  and transport of frames used in [Master](Master.lean).
  [Transport](Transport.lean) transfers scalar multipliers through the
  intertwiner on their domains of application.

## Reproduction

Use Lean 4.19.0, commit `6caaee842e94`, Python 3.10 or later and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b` with the parent Lake manifest.
From the repository root, with the pinned Mathlib dependencies installed,
choose a fresh output directory.

```sh
cd n1/research/mass_gap_formal_20261227
(cd LocalBounds && sha256sum -c ProofSources.sha256)
out=$(mktemp -d)
lake env python3 -I -B -W error LocalBounds/verify_bounds.py "$out/build" --jobs 8 --threads 2
cat "$out/build/verified.json"
```

The verifier checks the input pins, rebuilds the 142, 159, 177 or 200 base modules
and all 70 additional modules, compiles `XuGap` and generates a joint import
`AllBounds`. It passes `--trust=0` to Lean and checks the public theorem
and lemma reports against the permitted axioms `propext`, `Quot.sound`
and `Classical.choice`. The 72 separate `#guard_msgs` definition checks in
`Small` are excluded from the public theorem count. The thread count controls each Lean invocation.
The job count limits simultaneous modules. Only dependencies outside
the project may be supplied as prebuilt objects.

The replay writes the dependency graph, source hashes, compiler logs,
per-module records, a sorted theorem audit and a final summary to the
fresh directory. It does not write the parent evidence table or score.

To reproduce another base from a checkout containing the cited commits,
start at the repository root and assemble the sources in an empty directory.
Use the same pinned Mathlib build for each replay.

```sh
base=bf98aac1b5c48fb2550342c34fd0ada62658018c
# The other pins are 17dbdaf15cb354e8a965d4e4c612d3dc08550e82
# and 8050f2740bc2237c508c00f275188c3d2c42de19
dir=n1/research/mass_gap_formal_20261227
tmp=$(mktemp -d)
git archive "$base" lean "$dir" | tar -x -C "$tmp"
git archive HEAD "$dir/LocalBounds" | tar -x -C "$tmp"
cd "$tmp/$dir"
lake env python3 -I -B -W error LocalBounds/verify_bounds.py "$tmp/out" --jobs 28 --threads 6
```

## Verification records

All four fresh Linux x86-64 runs on 28 December 2026 (UTC+8) used pinned
external Mathlib objects on `LEAN_PATH` and the following command from
the root of each source snapshot, with the values shown in the table.

```sh
python3 -I -B -W error -u n1/research/mass_gap_formal_20261227/LocalBounds/verify_bounds.py build --jobs "$jobs" --threads "$threads"
```

| Parent | Jobs | Threads | Targets including the generated import | Distinct axiom reports |
| --- | ---: | ---: | ---: | ---: |
| `0dbd0f4f` | 24 | 8 | 214 | 2,147 |
| `bf98aac1` | 24 | 6 | 231 | 2,207 |
| `17dbdaf1` | 24 | 7 | 249 | 2,290 |
| `8050f274` | 32 | 8 | 272 | 2,385 |

All 70 additional modules had identical source, compiler log and
object hashes across the four runs. They account for 1,384 reports
in each run. Both final statements use only `propext`, `Classical.choice`
and `Quot.sound`. The sorted audit excludes paths and timings.

The fourth build used the verifier with a fourth pair of parent
hashes added to `PARENTS`. The first three used the same verifier
without that entry. The rest of the Python syntax tree was identical.

| Parent | File | SHA-256 |
| --- | --- | --- |
| All | `ProofSources.sha256` | `45b635c8a7b4d7291d875158dc4f593449532d914dfc0e10c41ab760e9ee838c` |
| `0dbd0f4f` | `inputs.json` | `45af7c33e0f2bcc9b88937142a5b01a46855b7073ff4fc7bc3c17902943be0b0` |
| `0dbd0f4f` | `audit.json` | `0e74a3b58a1c89bf4f20964c105fbd3f50c873ab5e7c5f31ee09ea90fe84242c` |
| `bf98aac1` | `inputs.json` | `7e00cf668792cdb9ad9397d858874b045717cee558ffabefff549827a6edd851` |
| `bf98aac1` | `audit.json` | `201000403f091a7b2ec88354a15b5bd22152670f8f69144ab55eba5861898a20` |
| `17dbdaf1` | `inputs.json` | `aca4923db59efe0255395f957980e78090480993983277e67a725bbed0b80305` |
| `17dbdaf1` | `audit.json` | `c4bff2449b5ec9ba678b162345283b8f091ff89562744b8aceb46d59020a4165` |
| `8050f274` | `inputs.json` | `f6a733dd6e1a309061b357f5ca3a24d1b39f9bf469326b9e5a271922d194af4b` |
| `8050f274` | `audit.json` | `66860f196a43957a3aba38e5adcf98a5bec1a72fcc7fbb5f10966880e747725e` |

The [64-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bc5d942b59ae24677f12e97eb46f74af95705589)
checked the spin action and frame construction on the first three.
The [59-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/35b529740b6c058154f96e9e2b595c8371675623)
checked the abstract field theorem on the first two parents.
The [earlier 47-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/14d7389ef6f7311e5345c2dd24629924f33f33ff)
recorded 191 targets and 1,851 reports on the first parent.
