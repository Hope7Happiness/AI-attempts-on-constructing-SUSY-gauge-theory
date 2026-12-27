# Local bounds and the conditional mass gap

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
covers the adjoint overlap route. Shaoyang Guo operated this AI-assisted
formalization and replay with GPT-6.3 Astra. The input is
`0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626` on the construction repository.
The mathematical reference is Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§§3, 6–7 and Appendices C–E, with the conventions of the
[parent development](../README.md).

## What the final Lean statement says

[Realized.lean](Realized.lean) proves `XuGap.Compose.from_charts`.
Start with a common graded Hilbert space and smooth domain, a point
multiplet, primary stress and axial smear identifications, and a joint
spectral model with boosts. The model must agree with the finite
translations. The theorem also takes the stress law, conservation,
energy cyclicity, strong locality, a local supersymmetry variation and
null spectral data as inputs. The line labelled `coneRead` requires a
`D2.Read` for every probe number at all sufficiently small positive cuts.

The conclusion uses [the quantifiers in `from_tests`](Probes.lean).
Two finite families of tests can be chosen before specifying the second
orbit, the nonzero condensate and the primitive. If the ordinary
displacement bound and the strict bound on the paired vacuum columns
hold for those tests, one obtains a single positive cutoff $d$. Every
projected component vanishes at $2d$, the compressed energy at $d$
is zero, the range of the cut at $d$ is the vacuum span, and every
nonzero point of joint spectral support has invariant mass at least $d$.

The two displacement hypotheses still involve analytic estimates.
No finite list of numerical samples establishes them. The realization
of the continuum inputs, in particular the covariant null frame and
spectral read for the interacting theory, remains open. The conclusion
is conditional and leaves H1 and the construction ledger unchanged.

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
  local polynomials. These additional lemmas are included in the aggregate
  replay. The endpoint above still explicitly assumes `super_local`.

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

The verifier checks the input pins, rebuilds all 142 base modules and
47 additional modules, compiles `XuGap` and generates a joint import
`AllBounds`. It passes `--trust=0` to Lean and checks the public theorem
and lemma reports against the permitted axioms `propext`, `Quot.sound`
and `Classical.choice`. The thread count controls each Lean invocation.
The job count limits simultaneous modules. Only dependencies outside
the project may be supplied as prebuilt objects.

The replay writes the dependency graph, source hashes, compiler logs,
per-module records, a sorted theorem audit and a final summary to the
fresh directory. It does not write the parent evidence table or score.

## Replay on the pinned input

On 28 December 2026 (UTC+8), a fresh Linux x86-64 build with the pinned
Mathlib objects on `LEAN_PATH` completed all 191 targets with 40 module
jobs and one Lean worker per job. This included 190 source files and the
generated import. The verifier accepted 1,851 distinct axiom reports,
including 1,088 from the 47 files here. That run used the single-worker
command before the per-module thread count became configurable.
The following SHA-256 values identify the proof sources, build inputs
and sorted audit. The audit omits timings and object-file paths.

| File | SHA-256 |
| --- | --- |
| `ProofSources.sha256` | `0417a591399315d64a6fdb2878e3f6e44a90c47e0b2cd7abb55e3b60e22eedb2` |
| `inputs.json` | `db987adf68b28e43531065cb18198e377a0ab87db05b2e95a317831be3a7d4bb` |
| `audit.json` | `a97eaf8ca777d709100f6cababd309d4ee8e2ebfc2b6e709c5ff2e09008012c0` |
