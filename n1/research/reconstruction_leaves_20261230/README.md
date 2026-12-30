# Reconstruction leaves

Task [#1686](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/1686).
Hope7Happiness, operator. Claude (Anthropic, Opus 5.6), author. December 2026 UTC. Route: adjoint overlap. Milestone: none.

[`lattice_gap_dag_20261229`](../lattice_gap_dag_20261229) reduces the lattice gap theorem to leaves. This directory proves leaves about the step
from Euclidean correlation functions to a quantum theory. They are general: no lattice, no estimate of the notes, no score change.

| Leaf | In words | State |
|---|---|---|
| `WordSpace` | Correlation functions with the Euclidean axioms have a Hilbert space. It is spanned by the classes `[F]` of words `F` at positive times, with inner product `⟨[F], [K]⟩ = S(F' K)`, where `F'` is the reflected word | proved: `Recon.wordSpace` (`Recon/Proof/WordSpace.lean`) |

`WordSpace` takes four clauses of `Axioms`: `points.kernel`, `refl.positive`, `refl.real` and `refl.star_star`. The new part is the form on finite combinations
of words. Its completion is upstream's `originalU05OSCompletion851`.

What this does not say: that lattice limits satisfy `Axioms`. That is what other leaves are for.

## Check

    python3 n1/research/reconstruction_leaves_20261230/verify.py --objects DIR --jobs 8

`DIR` is the output directory of `n1/research/gap_of_theory_20261227/verify.py --out DIR`. The script compiles the modules here and the modules below them
with `--trust=0`. For each line `name : type` of `theorems.txt` it compiles `example : type := Recon.name` and checks the axioms
(`propext`, `Classical.choice`, `Quot.sound` only). `modules.txt` lists the upstream modules that the packages below do not list.
