# Local bounds and the conditional mass gap

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
covers the adjoint overlap route. Shaoyang Guo operated this AI-assisted
formalization and replay with GPT-6.3 Astra. This directory extends
`0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626`. The same 64 modules also compile
on the [displacement development](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bf98aac1b5c48fb2550342c34fd0ada62658018c)
and its [successor](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/17dbdaf15cb354e8a965d4e4c612d3dc08550e82).
All three builds are recorded below.
The mathematical reference is Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§§3, 6–7 and Appendices C–E, with the conventions of the
[parent development](../README.md).

## What the final Lean statement says

[SpinGap.lean](SpinGap.lean) proves two conditional statements on one
graded Hilbert space with a common smooth domain.

1. `XuGap.Compose.from_spin` selects two finite families of probes
   before the second orbit, the nonzero condensate and the common
   primitive are specified. The exact quantifiers are in
   [`from_tests`](Probes.lean). An ordinary displacement estimate on the
   first family and a strict displacement estimate on the paired vacuum
   columns on the second family suffice for the conclusion.
2. `XuGap.Compose.gap_of_spin` takes fixed witnesses for both estimates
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

The hypotheses still include a point multiplet, nonzero normalization,
real smears with the prescribed primary fields, a joint spectral model
with boosts agreeing with the translations, a measurable isometric
realization of the null projection, a physical implementation of the
action and an axial packet transformation law. The stress law, conservation,
energy cyclicity, strong locality and a local polynomial variation are
also required.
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

The verifier checks the input pins, rebuilds the 142, 159 or 177 base modules
and all 64 additional modules, compiles `XuGap` and generates a joint import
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
# Alternatively use 17dbdaf15cb354e8a965d4e4c612d3dc08550e82
dir=n1/research/mass_gap_formal_20261227
tmp=$(mktemp -d)
git archive "$base" lean "$dir" | tar -x -C "$tmp"
git archive HEAD "$dir/LocalBounds" | tar -x -C "$tmp"
cd "$tmp/$dir"
lake env python3 -I -B -W error LocalBounds/verify_bounds.py "$tmp/out" --jobs 28 --threads 6
```

## Verification records

All three fresh Linux x86-64 runs on 28 December 2026 (UTC+8) used pinned
external Mathlib objects on `LEAN_PATH` and the following command from
the root of each source snapshot, with the values shown in the table.

```sh
python3 -I -B -W error -u n1/research/mass_gap_formal_20261227/LocalBounds/verify_bounds.py build --jobs "$jobs" --threads "$threads"
```

| Parent | Jobs | Threads | Targets including the generated import | Distinct axiom reports |
| --- | ---: | ---: | ---: | ---: |
| `0dbd0f4f` | 25 | 11 | 208 | 2,105 |
| `bf98aac1` | 32 | 6 | 225 | 2,165 |
| `17dbdaf1` | 27 | 9 | 243 | 2,248 |

All 64 additional modules had identical source, compiler log and
object hashes across the three runs. They account for 1,342 reports
in each run. Both final statements use only `propext`, `Classical.choice`
and `Quot.sound`. The sorted audit excludes paths and timings.

| Parent | File | SHA-256 |
| --- | --- | --- |
| All | `ProofSources.sha256` | `01a2f7773e44d6b07776ecbe2b6b5eebc14436ade653b2da879b0b38a12407af` |
| `0dbd0f4f` | `inputs.json` | `2988a73bdcb59eb60d00f1d444cfe6a72e0501b01cd08cd23435e64087d2f31d` |
| `0dbd0f4f` | `audit.json` | `d55dccb6cfedf610323c0538becb0fd3a63cca7943a6b582b4be5e23982f47b9` |
| `bf98aac1` | `inputs.json` | `022ba6b5c47130c11c05e33e72e6923e11678f429e82d7e659e577d7b688a851` |
| `bf98aac1` | `audit.json` | `4d273caa223ac246d50801197d190cb9f3dabf0c911726044db8f0124d481df6` |
| `17dbdaf1` | `inputs.json` | `e8040b3fb2f5899aa292f5a85795fd18a0a5d30fb46514d290fbcbe18aa5eda8` |
| `17dbdaf1` | `audit.json` | `9a79e06960cd4f4eeeb529341d8a9cbebb035d6af6c2ee09f9d4482f8210b6bc` |

The [59-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/35b529740b6c058154f96e9e2b595c8371675623)
checked the abstract field theorem on the first two parents.
The [earlier 47-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/14d7389ef6f7311e5345c2dd24629924f33f33ff)
recorded 191 targets and 1,851 reports on the first parent.
