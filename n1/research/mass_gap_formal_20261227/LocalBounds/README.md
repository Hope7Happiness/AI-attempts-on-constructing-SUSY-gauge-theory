# Local bounds and the conditional mass gap

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
covers the adjoint overlap route. Shaoyang Guo operated this AI-assisted
formalization and replay with GPT-6.3 Astra. This directory extends
`0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626`. The same 59 modules also compile
on the [displacement development](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bf98aac1b5c48fb2550342c34fd0ada62658018c)
at `bf98aac1b5c48fb2550342c34fd0ada62658018c`. Both builds are recorded below.
The mathematical reference is Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§§3, 6–7 and Appendices C–E, with the conventions of the
[parent development](../README.md).

## What the final Lean statement says

[Master.lean](Master.lean) proves two conditional statements on one
graded Hilbert space with a common smooth domain.

1. `XuGap.Compose.from_fields` selects two finite families of probes
   before the second orbit, the nonzero condensate and the common
   primitive are specified. The exact quantifiers are in
   [`from_tests`](Probes.lean). An ordinary displacement estimate on the
   first family and a strict displacement estimate on the paired vacuum
   columns on the second family suffice for the conclusion.
2. `XuGap.Compose.gap_of_fields` takes fixed witnesses for both estimates
   on every covered probe and applies the first theorem. It gives a
   single positive cutoff $d$. The projected components vanish at $2d$,
   the compressed energy at $d$ is zero, the range of the cut at $d$ is
   the vacuum span, and every nonzero point of joint spectral support
   has invariant mass at least $d$.

The earlier [`from_charts`](Realized.lean) required a filtered `D2.Read`
for every probe at sufficiently small positive cuts. The new argument
derives this read from real smears, the identification of the primary
fields, and a measurable isometric realization of the null spectral
projection. It constructs the frames from a frame at one point and a
transitive action. The covariance of the axial amplitude follows from
the transformation law for the fields and the spectral intertwiner.

The hypotheses still include a point multiplet, nonzero normalization,
a joint spectral model with boosts agreeing with the translations,
the stress law, conservation, energy cyclicity, strong locality, and
a local polynomial variation. The transitive action, invariant measure,
null realization, base frame and transformation law must be supplied.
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
- [Displace](Displace.lean), [Gradient](Gradient.lean) and [Timelike](Timelike.lean)
  give the shell and paired vacuum estimates for the finite test request.
  [Projection](Projection.lean), [Bridge](Bridge.lean) and [Null](Null.lean)
  handle the tensor coefficient and the null contribution under the stated
  spectral hypotheses.
- [Small](Small.lean), [Cone](Cone.lean), [Bounded](Bounded.lean) and
  [Lift](Lift.lean) pass from a small-region estimate and short smears to
  strict smallness of the compressed field.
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

The verifier checks the input pins, rebuilds the 142 or 159 base modules
and all 59 additional modules, compiles `XuGap` and generates a joint import
`AllBounds`. It passes `--trust=0` to Lean and checks the public theorem
and lemma reports against the permitted axioms `propext`, `Quot.sound`
and `Classical.choice`. The thread count controls each Lean invocation.
The job count limits simultaneous modules. Only dependencies outside
the project may be supplied as prebuilt objects.

The replay writes the dependency graph, source hashes, compiler logs,
per-module records, a sorted theorem audit and a final summary to the
fresh directory. It does not write the parent evidence table or score.

To reproduce the second base from a checkout containing both commits,
start at the repository root and assemble the sources in an empty directory.
Use the same pinned Mathlib build for each replay.

```sh
base=bf98aac1b5c48fb2550342c34fd0ada62658018c
dir=n1/research/mass_gap_formal_20261227
tmp=$(mktemp -d)
git archive "$base" lean "$dir" | tar -x -C "$tmp"
git archive HEAD "$dir/LocalBounds" | tar -x -C "$tmp"
cd "$tmp/$dir"
lake env python3 -I -B -W error LocalBounds/verify_bounds.py "$tmp/out" --jobs 28 --threads 6
```

## Verification records

Both fresh Linux x86-64 runs on 28 December 2026 (UTC+8) used pinned
external Mathlib objects on `LEAN_PATH` and the following command from
the root of each source snapshot, with the values shown in the table.

```sh
python3 -I -B -W error -u n1/research/mass_gap_formal_20261227/LocalBounds/verify_bounds.py build --jobs "$jobs" --threads "$threads"
```

| Parent | Jobs | Threads | Targets including the generated import | Distinct axiom reports |
| --- | ---: | ---: | ---: | ---: |
| `0dbd0f4f` | 26 | 7 | 203 | 1,898 |
| `bf98aac1` | 28 | 6 | 220 | 1,958 |

All 59 additional modules had identical source, compiler log and
object hashes between runs. They account for 1,135 reports in each
run. Both final statements use only `propext`, `Classical.choice` and
`Quot.sound`. The sorted audit excludes paths and timings.

| Parent | File | SHA-256 |
| --- | --- | --- |
| Both | `ProofSources.sha256` | `7754296c73809828b19bf682183c4df336a706b4c6b7926b7a97d701e71c1259` |
| `0dbd0f4f` | `inputs.json` | `217b69a9b10706559dd85f7edcd433662b07a37d7b569aaae37a7c5a7b25f98c` |
| `0dbd0f4f` | `audit.json` | `bd49e34801bff17ea90a4730ede18d9da5bf5a3f1cbdcd74f8f20be57ec63aa5` |
| `bf98aac1` | `inputs.json` | `46dbd9a7340e12634dab7f785c6ad4ee2d1192438df3e0f20748ba99583cdf4f` |
| `bf98aac1` | `audit.json` | `5ca19de2e35c0b1e146cfc5df5a0d90d79a4ebbf9ccedbf1c64e1fce2e3bb82e` |

The [earlier 47-module replay](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/14d7389ef6f7311e5345c2dd24629924f33f33ff)
recorded 191 targets and 1,851 reports on the first parent.
