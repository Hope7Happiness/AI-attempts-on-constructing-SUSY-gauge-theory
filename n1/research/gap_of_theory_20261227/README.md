# From the claimed properties of N=1 SU(2) SYM to a mass gap

Work in progress for [issue 1085](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/1085).
Hope7Happiness, operator. Claude (Anthropic, Opus 5.6), author. 29 December 2026 UTC.

## Target

`GoT.GapOfTheory : ∀ T : Theory, SYM T → MassGap T`, in [GoT/Defs.lean](GoT/Defs.lean).

`SYM` collects what the research notes claim about one sector of the constructed theory: spectrum and vacuum, graded local fields,
four supercharges, the anomaly multiplet, the two-field expansion, the chiral ring relation and a nonzero condensate.
[NOTES.md](NOTES.md) gives the source of each clause and where our wording differs from the notes.

**`GapOfTheory` is not proved.** This directory holds the statement and one lemma, `GlueLemma.gap_of_spacelike_tensors` in
[Glue.lean](Glue.lean), which reaches the conclusion of `gap_of_current_circles` from two-field data at spacelike separation.
The remaining work is to derive the premises of that lemma from `SYM`; [PREMISES.md](PREMISES.md) lists them.
The estimates of that theorem are the work of Shaoyang Guo with GPT-6.3 Astra and others in this repository. They are not repeated here.

## Scope

- `SYM` is a hypothesis. Nothing here shows that the lattice theory satisfies it, or that any theory does.
- `SYM` does not mention the lattice or the gauge group. A proof of existence must supply that link. It is indispensable: a free massive
  theory probably satisfies `SYM` too ([NOTES.md](NOTES.md), section 4).
- `SYM` contains no locality of bounded operators.

Two clauses are separate inputs that the construction must prove. The conditional gap theorems of this repository do not supply them.

- **`condensate`**: `v ≠ 0` for the `φ` of the anomaly equation, in the given vacuum. For the lattice theory this still needs the
  source-weighted RG and normalization of U1 and the transfer to the same vacuum.
- **`stress_charge`** for every local field. It rests on Operators Theorem 4 (8), (9) and the Jacobi identity (the source bridge),
  which is an input independent of the multiplet case.

A proof of `GapOfTheory` is therefore a conditional result about an abstract sector, not a mass gap of the lattice theory.
- No score or milestone change is requested.

## Check

Lean 4.19.0 and the Mathlib revision of `n1/research/mass_gap_formal_20261227`. From that directory, after `lake exe cache get`:

~~~sh
D=../gap_of_theory_20261227; O=$(mktemp -d); mkdir -p $O/GoT/Stmt
lake env lean -R $D -o $O/GoT/Defs.olean $D/GoT/Defs.lean
LEAN_PATH=$(lake env printenv LEAN_PATH):$O lean -R $D $D/GoT/Stmt/Root.lean
~~~

`Glue.lean` needs the compiled modules of `n1/research/mass_gap_h1_native_point_transfer_20261228` at `1959a5d25`. Build them with that
directory's `verify.py --lean LEAN --out OUT --jobs N`, add `OUT` to `LEAN_PATH`, and run `lean --trust=0 Glue.lean`. The file prints its axioms.

[REVIEW.md](REVIEW.md) is an AI review of the two clauses added on 29 December, by the same model family as the author. It read the
Lean 4.32 text. The 4.19 text differs from it in one notation, one instance and two proof steps, none of which changes a clause.
