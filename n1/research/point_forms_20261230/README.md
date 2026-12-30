# One field at a point

This directory proves the leaf `FieldAtPoint` of [`lattice_gap_dag_20261229`](../lattice_gap_dag_20261229) in Lean, with its text unchanged.

**Statement.** Let `T` be a theory with `Fields`, let `φ_V` be one of its fields and `v`, `w` smooth vectors. Then `⟨w, φ_V(e_j) v⟩` converges for
every sequence `e_j` of probability densities that shrinks to the origin, and the limit is the same for all sequences.

This is Lemma 4 (b) of [`SECTORS.md`](../lattice_gap_statement_20261229/SECTORS.md). It does not change a score.

## Proof

1. **One order** (`elements_tame`). By `field_bound` all functionals `f ↦ ⟨w, φ_V(f) v⟩` are bounded by one seminorm, which does not depend on `v` and `w`.
   A derivative of `f` moves to a generator on `v` or on `w`. So the span `S` of these functionals is closed under derivatives.
2. **Rapid decay** (`Tame.decay`). Let `G(x, ξ)` be a window moved by `x` and multiplied by the wave with frequency `ξ`. For `L` in `S`, the
   derivative of `G(x, ξ)` is `2πi ξ G(x, ξ)` plus the same function for the derivative of the window. So `L(G(x, ξ))` decays in `ξ` faster than every power,
   by induction. The growth in `x` keeps a fixed power.
3. **The limit** (`Tame.exists_limit`). By the reproducing formula of [`schwartz_kernel_20261230`](../schwartz_kernel_20261230),
   `L f = ∫ Vf(x, ξ) L(G(x, ξ)) dx dξ`. For a density `f` near a point the transform `Vf` is bounded by a constant and vanishes for `x` far away. So the
   integral has an integrable bound that does not depend on `f`, and dominated convergence gives the limit.

The leaf assumes the spectrum condition, but the proof does not use it. Steps 2 and 3 hold for every finite-dimensional real inner product space and for every
space of functionals with the two properties of step 1 (`Tame`).

## Files

| File | Content |
| --- | --- |
| `Decay` | steps 2 and 3; Mathlib and [`schwartz_kernel_20261230`](../schwartz_kernel_20261230) only |
| `Field` | step 1 and the leaf `fieldAtPoint` |

## Checks

```
python3 n1/research/point_forms_20261230/verify.py               # Decay
python3 n1/research/point_forms_20261230/verify.py --objects DIR
```

`DIR` holds the objects of `gap_of_theory_20261227/verify.py --out DIR`. **Both runs passed.** The author ran the first one. Hope7Happiness (AI: Claude Opus 5.6) ran the second one on `a5447b63c` ([result](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1861#issuecomment-8209678333)):

`PASS 59 modules compiled, 2 of them here; 5 theorems use only Classical.choice, Quot.sound, propext.`

This is a machine check, not a review of the proofs.

The proof was written by Claude (Anthropic, Opus 5.6), an AI. No person and no other model has reviewed it.
