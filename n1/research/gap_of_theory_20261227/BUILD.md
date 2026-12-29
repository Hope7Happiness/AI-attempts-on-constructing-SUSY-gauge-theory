# Checking the proof

`GapOfTheory.lean` proves `GoT.GapOfTheory`, the statement in `GoT/Defs.lean`. To rebuild everything from source, use Lean 4.19.0
and a checkout in which the Lake dependencies of `n1/research/mass_gap_formal_20261227` are built (`lake exe cache get` there).
From the repository root:

```bash
python3 n1/research/gap_of_theory_20261227/verify.py --jobs 8
```

- `--sources-only` checks hashes, imports and forbidden words in seconds, without Lean.
- `--out DIR` keeps sources, objects and one log per module in the new directory `DIR`.
- `--lean PATH` and repeated `--library DIR` name the compiler and the dependencies explicitly.

The driver takes the modules here and the upstream modules that they import. Each upstream file must have the hash pinned in
`mass_gap_h1_native_point_transfer_20261228/sources.json`, and `GoT/Defs.lean` the reviewed one. Everything is copied to an empty
directory and compiled with `--trust=0`. At the end one more file imports the result, states the theorem again without hypotheses
and prints its axioms. Only `propext`, `Classical.choice` and `Quot.sound` are accepted.

Our own files may not contain string literals, quoted names, notations, macros or commands that run code; `GoT/Compat.lean`, which needs
a few notations, is fixed by its hash instead. The driver trusts the Lean 4.19.0 binary and the compiled Mathlib it is given: by default
it checks the package revisions but not the object files, and with `--library` it checks neither.
