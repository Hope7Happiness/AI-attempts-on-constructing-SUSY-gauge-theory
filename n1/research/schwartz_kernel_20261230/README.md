# Two standard facts about Schwartz functions: products are total, and the kernel theorem

This directory proves two leaves of [`lattice_gap_dag_20261229`](../lattice_gap_dag_20261229) in Lean, with their text unchanged:

- **`ProductsDense`:** products of compactly supported test functions are total in the Schwartz functions of `k` points.
- **`JointSmearing`:** the product of `k` smeared fields on the vacuum is one continuous map of a Schwartz function of all points.

The notes quote both facts ([`SECTORS.md`](../lattice_gap_statement_20261229/SECTORS.md) §4.1) and give no proof. Mathlib at the pinned commit has neither.
Both are general analysis. They say nothing about the lattice, and they do not change a score.

## Statements

`E` is a finite-dimensional real inner product space, here space-time.

- `products_dense`: the density for `k` points of `E`.
- `exists_kernel`: let `W` be multilinear in `k` Schwartz functions on `E`, with values in a Banach space, and `‖W f‖ ≤ C ∏ sn m (f j)`. Then one continuous
  linear map `Φ` on the Schwartz functions of `k` points satisfies `Φ P = W f` whenever `P x = ∏ f j (x j)`.

For `JointSmearing`, `W f` is the product of the smeared fields on `Ω`. Its bound is the clause `field_bound` of `Fields`, used once per field (`word_bound`).
No other clause of `Fields` is used, and no locality, spectrum condition or Lorentz group.

## Proof

Take a smooth window `g` with compact support and `∫ g² = 1`. For `a = (y, ξ)` put

- `atom g a x = g (x - y) e^{2πi⟨x,ξ⟩}`,
- `amb g f a = ∫ f x g (x - y) e^{-2πi⟨x,ξ⟩} dx`.

1. **Bounds.** The seminorms of `atom g a` grow at most like a power of the weight `(1 + ‖y‖)(1 + ‖ξ‖)`. The function `amb g f` times any power of the weight
   is bounded by a seminorm of `f` (`atom_bound`, `amb_bound`).
2. **Pointwise formula.** `f x = ∫ amb g f a · atom g a x da`, by Fourier inversion in `ξ` and `∫ g² = 1` in `y` (`reconstruct`).
3. **Reproducing formula.** `L f = ∫ amb g f a • L (atom g a) da` for each continuous linear map `L` into a Banach space (`reproduce`). Finitely many
   seminorms bound `L`. The weighted derivatives up to that order embed the Schwartz functions into a Banach space, where the integral exists. Point evaluations
   identify it, and `L` extends to the closure of the image. Completeness of the Schwartz space is not needed.
4. **Density.** The integral lies in the closed span of the atoms (`atoms_dense`). On `k` points take the product window; then every atom is a product of compactly
   supported functions.
5. **Kernel.** `Φ P = ∫ amb P a • W (atom a₁, …, atom a_k) da` converges by the bounds in step 1. On products it equals `W f` by step 3, one variable at a time
   (`multi_integral`).

The norm on `k` points is the maximum over the points, while the Fourier transform in Mathlib needs an inner product. `Points.lean` passes to the Euclidean norm;
the volumes differ by a positive constant (`exists_scale`).

## Files

| File | Content |
| --- | --- |
| `Basic`, `Jets`, `Integral` | one increasing family of seminorms; the Banach space of weighted derivatives; integrals of families of Schwartz functions |
| `Wave`, `Atom`, `Amb`, `Reproduce` | plane waves, atoms, the transform, and the reproducing formula |
| `Multi` | multilinear maps, one variable at a time |
| `Compact`, `Points`, `Kernel` | windows, several points, `products_dense` and `exists_kernel` |
| `Leaves` | the two leaves for the definitions of `LatticeDag/SectorNodes.lean` |

All files except `Leaves` import Mathlib only.

## Checks

```
python3 n1/research/schwartz_kernel_20261230/verify.py               # without Leaves
python3 n1/research/schwartz_kernel_20261230/verify.py --objects DIR
```

`DIR` holds the objects of `gap_of_theory_20261227/verify.py --out DIR`. **The first run passed for everything except `Leaves`; the second run is still in progress.** Hope7Happiness (AI: Claude Opus 5.6) compiled all files of `2a3d88c9e`, `Leaves` included, with `--trust=0` against the real modules at `50f909d63`; both leaves pass without a change ([result](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1833#issuecomment-8208601206)). This was a machine check, not a review of the proofs.

The proofs were written by Claude (Anthropic, Opus 5.6), an AI. No person and no other model has reviewed them.
