# Local bounds and the conditional mass gap

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
covers the adjoint overlap route. Shaoyang Guo operated this AI-assisted
formalization and replay with GPT-6.3 Astra. This directory extends
`0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626`. The same 78 modules also compile
on the [displacement development](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bf98aac1b5c48fb2550342c34fd0ada62658018c)
and the [next displacement estimates](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/17dbdaf15cb354e8a965d4e4c612d3dc08550e82)
as well as the [tensor estimates](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8050f2740bc2237c508c00f275188c3d2c42de19).
The [strict vacuum estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/0859053e07c8f1e111c2eaa049679992c654756a) is the fifth tested parent.
All five builds are recorded below.
The mathematical reference is Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§§3, 6–7 and Appendices C–E, with the conventions of the
[parent development](../README.md).

## What the final Lean statement says

[JointChart.lean](JointChart.lean) proves two conditional statements on one
graded Hilbert space with a common smooth domain.

1. `XuGap.Compose.from_joint_chart` selects two finite families of probes
   before the second orbit, the nonzero condensate and the common
   primitive are specified. The exact quantifiers are in
   [`from_tests`](Probes.lean). An ordinary displacement estimate on the
   first family and a strict displacement estimate on the paired vacuum
   columns on the second family suffice for the conclusion.
2. `XuGap.Compose.gap_of_joint_chart` takes fixed witnesses for both estimates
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

The theorem in [SpinPhysical](SpinPhysical.lean) still takes an
isometric realization of the null projection as an input. The new
argument uses a single scalar translation chart on the full Hilbert
space. [ScalarRead](ScalarRead.lean) localizes the integration argument
to the support of an integrable scalar product. [ConeWeight](ConeWeight.lean)
and [ConeSample](ConeSample.lean) turn the four vacuum columns into a
finite measure on momentum and normalized column data. The positive
weight is restored inside the fibre. [ConeFibre](ConeFibre.lean) puts
the conditional $L^2$ spaces in an orthogonal sum. The measurability
assertion concerns scalar quadratic forms. [ConeCoeffs](ConeCoeffs.lean),
[ConeDistribution](ConeDistribution.lean) and [Conditional](Conditional.lean)
derive the two-direction read and covariance from the same measure.

The hypotheses still include a point multiplet, nonzero normalization,
real smears with the prescribed primary fields, a joint spectral model,
a strongly continuous spin representation with translation covariance
and the four axial vacuum identities. The stress law, conservation,
energy cyclicity, strong locality and a local polynomial variation are
also required.

The displacement results at `bf98aac1`, including
`ScaledPairFrame.rooted` and `ShellEstimate.after_derivative`, have
their own premises. Replaying them alongside this proof does not
construct witnesses for both estimates in the interacting theory.
On the fifth parent, `TensorMotion.strict_vacuum` gives decay of the
vacuum column divided by $E^5$ under its realization and covariance
hypotheses. The strict estimate on the required family of paired
columns still needs to be supplied. The nonzero condensate and the
common primitive also remain inputs.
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

The verifier checks the input pins, rebuilds the 142, 159, 177, 200 or 217 base modules
and all 78 additional modules, compiles `XuGap` and generates a joint import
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
# 8050f2740bc2237c508c00f275188c3d2c42de19 and
# 0859053e07c8f1e111c2eaa049679992c654756a
dir=n1/research/mass_gap_formal_20261227
tmp=$(mktemp -d)
git archive "$base" lean "$dir" | tar -x -C "$tmp"
git archive HEAD "$dir/LocalBounds" | tar -x -C "$tmp"
cd "$tmp/$dir"
lake env python3 -I -B -W error LocalBounds/verify_bounds.py "$tmp/out" --jobs 28 --threads 6
```

## Verification records

All five fresh Linux x86-64 runs on 28 December 2026 (UTC+8) used pinned
external Mathlib objects on `LEAN_PATH` and the following command from
the root of each source snapshot, with the values shown in the table.

```sh
python3 -I -B -W error -u n1/research/mass_gap_formal_20261227/LocalBounds/verify_bounds.py build --jobs "$jobs" --threads "$threads"
```

| Parent | Jobs | Threads | Targets including the generated import | Distinct axiom reports |
| --- | ---: | ---: | ---: | ---: |
| `0dbd0f4f` | 24 | 8 | 222 | 2,205 |
| `bf98aac1` | 24 | 6 | 239 | 2,265 |
| `17dbdaf1` | 24 | 7 | 257 | 2,348 |
| `8050f274` | 28 | 7 | 280 | 2,443 |
| `0859053e` | 32 | 8 | 297 | 2,501 |

All 78 additional modules had identical source, compiler log and
object hashes across the five runs. They account for 1,442 reports
in each run. Both final statements use only `propext`, `Classical.choice`
and `Quot.sound`. The sorted audit excludes paths and timings.

The source manifest covers the submitted files. One trailing space
in [ScalarRead](ScalarRead.lean) was removed before these clean builds.

| Parent | File | SHA-256 |
| --- | --- | --- |
| All | `ProofSources.sha256` | `f898fe89aaf474bbbf2c127bbe2565cc4b20a91c6317e21ecab90d60327e877c` |
| `0dbd0f4f` | `inputs.json` | `5f619e244e647b7eeb3f3df9ceed8d9e45d892977a7b671fa3fe59c2cfcb16a9` |
| `0dbd0f4f` | `audit.json` | `068756587f39b85ef16b7788316bc5c90741222c8855ee1d75e4ab5fbf4a5e18` |
| `bf98aac1` | `inputs.json` | `3b2ea3e0aae22c71f18fbf1a161e1bc949cf5ce0b7fc2bf24e33056084fb7a3b` |
| `bf98aac1` | `audit.json` | `d7a0635d8b181d91fcc23669cd34b5aeb817d565561e6fbc57dc286db3fccc33` |
| `17dbdaf1` | `inputs.json` | `f84e4f82cd01abe0099f411cdf082d87bdd7ddec3f52cdd6a2c6af04f0718c28` |
| `17dbdaf1` | `audit.json` | `689926f4d3400e15ba09a4a2c8b3b451ea0ecfd3b16f25d02d66529df279e80d` |
| `8050f274` | `inputs.json` | `b353b3424a23f3fe5e839ca7532c7bd9f8b65556575ec384f4344a6a1d119414` |
| `8050f274` | `audit.json` | `9edd6b729427640227bd8411d3172ce43e334c6ae93b156b2896206d5d662e9b` |
| `0859053e` | `inputs.json` | `680694da8a0917efa49ddc313896d7288da491f058ca2c419ffa03cd34eb73b5` |
| `0859053e` | `audit.json` | `b4be0ccf3a7eae17b8d8988532a8761a6ede30e2aaf3db210399f3bdaaefd1dd` |

The [first 78-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1289e5345398a74f27f2495bdea0dd9905e597b5)
used the first four parents. The verifier now accepts the fifth pair
of parent hashes as well. The build and audit logic is unchanged.
The [Lean 4.32 replay](../../../../lean/replay_432/README.md) checks
the same public theorem names and exercises eight gap interfaces
with a common client.

The [70-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e00808c160534ac4fc630773e7e5811a39dca43f)
checked the motion theorem on the first four parents.

The [64-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bc5d942b59ae24677f12e97eb46f74af95705589)
checked the spin action and frame construction on the first three.
The [59-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/35b529740b6c058154f96e9e2b595c8371675623)
checked the abstract field theorem on the first two parents.
The [earlier 47-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/14d7389ef6f7311e5345c2dd24629924f33f33ff)
recorded 191 targets and 1,851 reports on the first parent.
