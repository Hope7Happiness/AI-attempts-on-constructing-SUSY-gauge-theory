# Notes: decisions, errors found, open doubts

## Rules for a leaf
1. A Lean proposition with a paper proof (or marked "no paper proof found"), small enough for one pull request.
2. A nonzero lattice family can satisfy it. Reading alone did not catch a violation (see below), so each leaf has a reason in `WANTED.md`.
3. If it says "there are data such that ...", a trivial choice of the data must not prove it from its own conclusion.
4. A reviewer who did not write it tried to refute it, alone and together with the others.

## Errors found by these rules
- **An equality in the free algebra.** One clause asked that exchanging two odd fields gives the same element of the free algebra up to a sign. That holds
  only after the Berezin integral, so the clause was false for every nonzero family. Now `Exchange.lean` proves the exchange under the integral.
- **A weight in `ManyFields`** made the bound useless for `Chessboard`. The bound is now without weight.
- **Order of quantifiers in `PeriodicBound`.** The threshold of the cutoff depended on the tests. The note says that it does not.
- **`PeriodicLimits`** does not follow from `PeriodicBound` alone, as an earlier docstring said.
- **`Prescriptions`** looked like a leaf. Its data are free, and "some data exist" is equivalent to its conclusion. It is now a list of properties;
  a definition of the prescriptions of the notes in Lean comes first.
- **Several conditions on one map `P.R`.** The notes choose one prescription for each highest dimension. Our nodes use one map for all dimensions, with exact
  reflections, parity and the plus bilinear. `OneMap.exists_one` proves that one map can do all this without a change of any limit: take the mean over the
  finite group of the reflections and parity, then glue along invariant complements.

- **`Chessboard` as "for every programme"** was false: the adjoint of a label was tied to nothing (counterexample in Lean by the reviewer). The leaf now has
  the facts that its proof uses as premises, and the link between adjoint and reflection is the choice `AdjointIsReflection`.
- **`FreeLimit`, `SectorFreeLimit`.** The rescaling `T q` was free, so orthonormalizing at each scale proved them from the bound that they should give. The
  clause `CanonicalSize` now asks that `T q` scales by the canonical dimension up to a small power (`Checks/CanonicalSize.lean`). The limit form `Γ` is still not
  required to be the free one.

## Decisions
- Choices are separate from leaves: `Choice`, `Chosen`, `Named`, `Renorm`, `AdjointIsReflection`. A choice is something the prover may arrange; it is not a claim.
- All leaves speak of **one** programme `P`: the same trajectory serves the bounds, the vacuum energy and `ξ`. `final_of_family` picks the couplings.
- `FilledNumerator` stays as it is. #1766 (merged) proves the steps after the renormalization-group estimates and ends in our statement
  (`XuGap.Filled.cell_bound`). The existence of its `Representation` is equivalent to `FilledNumerator`, so it is no smaller leaf; #1766 says the same.
- `Notes.z i N V`, the scalar that is subtracted from a smeared field, is linear in the test function (`Conventions.linear`, `Renorm`). Before, it was an
  arbitrary function.
- `Compactness` comes from upstream's `compactness_late` (#1741). We keep only the finite cover (`Selection.lean`).
- `TwistedPair` asks only for a positive vacuum and a lower bound of the pair. The upper bound in the notes is not used. That the vacuum of P is real is
  proved (`TwistedReal.lean`).
- `ParityOfLabels` was a leaf without a paper proof. It is now proved (`Parity.lean`): under the integral, the first field of a word may go to the last place with
  the sign of its parity. It uses that `P.R` commutes with parity, now a clause of the choice `Renorm`, and the leaf `SeparatedWords`.
- `PlusRenormalized` was a leaf. It only says how `P.R` and the scalar `X.Z` are chosen, so it is now the clause `plus` of the choice `Renorm`. That the fields of the notes
  allow this choice is `Prescriptions.plus`, not proved.
- `PowerDecay` is a step of an argument by contradiction. With `LogLower` it says the same as `AnomalyNonzero`.

## Open doubts
- `LorentzFixed` has the weakest support among the sector leaves: it is false without locality.
- Satisfiability is argued least well for `SameExpansion`, `NullInP` and `PlusCarried`.
- No paper proof was found for: `MassZero` (clause `plus`), `PhiIsPlus`, `FluxAtRealTime`.
- **Contact terms.** The estimates of the notes are for self-ordered fields, our labels are ordinary polynomials. For dimension at most 5 the
  difference is a number and the mean subtraction removes it (`post100_actual_physical_source34_20261230`). From dimension 7 on it need not be a number before
  the integration. This contradicts no leaf, since the leaves speak about limits after the integration. But no paper proof was found that ordinary
  polynomials of dimension 7 and higher obey the estimates. The statement that would close this is `ContactIsLower` in `WANTED.md`, with the leaves it touches.
- The upper and lower bound of the magnetic pair in the notes depends on estimates of November that were not checked again.
