# Reviews of the all-antiperiodic hierarchy and its volume bound

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18, D07.2 and D10.2.
Li Botao, operator. Recorded by Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Notes reviewed: [hierarchy](overlap_antiperiodic_hierarchy_dec25.md) and
[volume](overlap_antiperiodic_volume_dec25.md), with their
[checker](check_overlap_antiperiodic_dec25.py).

Three separate Claude agents reviewed the notes. They are of the **same model
family** as the author. This is not external refereeing, formal verification
or a scope review. A reading by another model family is still needed.

## 1. Who read what

* **Reader 1**, who had audited the C16 packet: hierarchy §§1–3 for the
  occupied notes, §§4–5, and the gram notes except halves.
* **Reader 2**, who had audited the C17 packet: volume §§1, 2 and 4, and
  hierarchy §§1–3 for the division, birth, matching and density notes.
* **Reader 3**: volume §§1 and 3–7, the relations in hierarchy §4, and the
  checker.

None had the November manuscript. The proofs of the packets themselves were
not rederived here.

## 2. Findings and what was done

No reader found an error that breaks a boxed bound. Each of the following
was confirmed at source by the author and repaired.

1. **Marks under the exchange of time and space** (readers 1 and 2,
   independently). The packets symmetrize the placements of marked terms
   only for reflections of single axes. The first text used covariance
   under the exchange without proving it. The placements are now averaged over the
   signed permutations fixing a root, before the maps are defined.
2. **Raw auxiliary rows** (reader 1). The positivity claim was stated for the
   words of the buffer note, which include raw rows. It is now restricted to
   centered rows.
3. **Sign on odd words** (reader 3). For odd words the reflected form is
   positive in one half and negative in the other. The first text said positive in
   both. The chessboard argument uses one half and absolute values, and is
   not affected.
4. **Tags in the filled torus** (readers 2 and 3). The factorization of the
   $L^1$ norms needs the joint independence of separated tags. It is now cited
   with the distance that gives it.
5. **Definite parity** of cell words, **proper** signed permutations, the
   position of the face planes, consistency between observing levels, common
   constants for the two characters, and the independence of the density
   note from the D05 margin (all readers).
6. **Description of the gates** (reader 3). The missing Ward reading, elementary
   tags and other flux sectors are unmet requirements. Only the change of spin
   prescription is a scope decision.

A second reading of the repaired text by readers 1 and 3 found three more
points. The exchange of axes is not monomial in the spin basis, so the averaged
norms change by fixed representation constants. The density in volume §4 needs
gauge averaging. The transfer between observing levels depends on the fitted
parameters, so these must converge in the same diagonal. All three are
repaired. The last repair follows the reader's suggestion and was checked by the
author against trajectory §§2 and 4 and density (3).

An earlier draft claimed that spatial reflection positivity **fails** for the
interacting thermal ensemble. Reader 3 showed that its free example does not
imply this, since an average over holonomies changes the sign. The claim was
removed.

## 3. Controls

The [checker](check_overlap_antiperiodic_dec25.py) passes. Its first version
tested odd words only through general operator inequalities. It now
uses the actual reflections and seam signs. Deliberate errors in the seam
sign, the spin matrix, the antilinearity and the exponent $1/M^4$ each make
it fail. In the four-axis test with two cells per axis it does not
distinguish periodic from antiperiodic seams. That contrast is tested on
one axis with four cells, where the ratio of the two sides of the bound reaches
0.99986 for antiperiodic and 3.7 for periodic spin.

Separate scripts of reader 1, not archived here, found the free form
positive on the antiperiodic axes and indefinite on the periodic ones, also in
random link backgrounds symmetric under the reflection.

All these are finite free or fixed-background tests. None tests the
interacting integral or a uniform bound.

## 4. What remains

* The November estimates under changed hypotheses, as in
  the thermal packets.
* A scope decision on the spin prescription of the finite torus.
* The separated Ward reading, elementary and raw fields, measured tags, and
  nontrivial center flux for this ensemble.
* Uniqueness, clustering, rotations and nontriviality of the four-space limit.

No grade change is recommended.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
