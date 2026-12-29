# The nodes, and what they give

Status: **draft**. No node is proved here, except `VacuumNonzero`, which follows from upstream's U02 theorems (`Map/VacuumNonzero.lean`), and `ValueSquared` (`LatticeGap/ValueSquared.lean`). `LatticeGap/Nodes.lean` states them and `LatticeGap/Root.lean` proves
`existence_of_nodes` (all nodes → `Existence`) and `final_of_nodes` (all nodes → `Final`, by `GoT.gapOfTheory`).

All statements about the construction speak about one `Programme`: one family of lattices, one choice of
renormalized fields, and one limit theory `T` for each subsequence along which all correlation functions converge
(`Selection`). `T` is the mixture. It may have many vacua. `Uxx` are upstream's numbers.

## 1. Statements about every theory (no lattice)

| Node | Says | Upstream |
|---|---|---|
| `Compactness` | uniformly bounded correlation functions converge along a subsequence | part of U05 |
| `Disintegration` | a mixture is an average of theories with one vacuum, and these keep the operator clauses | U10 |
| `SectorExpansion` | the short-distance expansion holds in almost every vacuum with the same coefficients | no number |
| `SectorContinuation` | the correlation functions of the vacua continue to Euclidean points and average there to those of the mixture | no number |
| `ValueSquared` | in one vacuum `v² = ξ`, so `ξ ≠ 0` gives a condensate | no number (the note has it in Sectors, Theorem 4); **proved here in Lean** |

One false statement here would make `final_of_nodes` empty. A Claude agent that did not write them checked all five and found **all true**, by
proofs on paper from exactly the written hypotheses. In `Disintegration` the Lorentz invariance of each vacuum needs no extra hypothesis. In
`SectorExpansion` locality makes the products continuous in the points, so countably many shrinking sequences are enough. The same
review found no contradiction between the nodes: `ξ` does not depend on the selection, and a mean-zero `φ` in the mixture fits the
values `±√ξ` in the vacua. It added the premise † to three nodes and weakened `Bounds` to large cutoffs.

## 2. Statements about the construction

| Node | Upstream | `SYM` clauses it supplies |
|---|---|---|
| `VacuumNonzero` | U02 | none; it makes the correlation function of no fields equal to 1 |
| `UniformBounds` | U03 + U04 | none; input of `Compactness` |
| `Tie` | U05 | none; `converges`, `continues`, `onto`, `dim` of `IsLatticeLimit` |
| `NullFields` | U05, only as "nonfree local observables" | none; `null` of `IsLatticeLimit` |
| `FieldOperators` | U06 | `dim_mono` `dim_finite` `dim_top` `der_dim` `star_dim` `vacuum_norm` `vacuum_trans` `field_bound` `field_star` `field_der` `field_trans` `cyclic` |
| `VacuumEnergyZero` | U10, only as "zero energy" | none; premise of the nodes marked † |
| `GradedLocality` † | U06 | `local_even` `local_odd` |
| `LorentzRestored` † | **no sentence of its own** | `rot_dim` `rot_poly` `spectrum` `vacuum_lor` `field_lor` |
| `Supercharges` † | U11 | `a_pos` `δ_dim` `charge_*` `variation` |
| `CurrentMultiplet` † | U12, U13 | `φ_*` `R_*` `J_*` `Jb_trace` `Θ_*` `chiral` `δR` `δbR` `δbJ` `δJb` `trace` `trace_mirror` `F_ne` `Fb_ne` |
| `AnomalyNonzero` | U12 | `r_ne` `rb_ne` |
| `StressTranslates` † | U13 | `stress_charge` |
| `Curl` † | U13 | `curl_exact` |
| `RotationsOnCohomology` † | **no sentence of its own** | `rotation_trivial` |
| `Expansion` † | U13 | `expansion`, with `SectorExpansion` |
| `Ring` † | U13 | `ring`, with `SectorExpansion` |
| `XiNonzero` † | U17, split in §3 | `condensate`, with `ValueSquared` |
| `FieldsInSectors` † | U10, only as "all required spectral/invariance properties" | `field_injective`; also `NoNumber` of `Final` |

`vacuum_unique` comes from `Disintegration`. Every clause of `SYM` has a node.
The clauses about labels pass from the mixture to each vacuum by a proof (`LabelClauses.sector`), not by a node.

## 3. `XiNonzero` in parts

`LatticeGap/Xi/` splits this node and proves `xi_of_nodes` and `final_of_split_nodes`. The idea of the notes: `ξ` is the constant value of
`⟨φ(x) φ(y)⟩`. A lower bound in a growing box is hard. On a second, small torus P of fixed size, with periodic gluinos and one unit of
magnetic flux, there are exactly four zero modes and the pair is bounded below. Then the bound is carried to the large box, because
both have the same short-distance expansion.

| Node | Upstream | Says |
|---|---|---|
| `PairSaturation` | U15 | on the lattice P the normalized pair lies between two positive constants |
| `PeriodicFunctional` | U16 | the correlation functions of P converge, depend only on the labels of the large box and share its expansion |
| `AuxiliaryTransfer` | U17 | no lattice: then the pair has the same constant in both |
| `PlusField` | **no number** | the `φ` of the anomaly equation is the lattice gluino bilinear times a scalar |
| `EuclideanSymmetry` | **no number** | Ward identities, rotations and the charge mod 4 for the Euclidean correlation functions |
| `TwoPointIsXi` | **no number** | no lattice: the number in the ring relation is the constant two-point function |
| `FourModes` | U14 | the four zero modes. Not used: it only serves the proof of U15, and our version is a microscopic analogue, for sizes divisible by 4 |

**One trajectory serves both choices.** OA `overlap_gap_application_dec27.md` §1 derives `ξ ≠ 0` and zero vacuum energy, from the results it cites, for the same coupling, periods
and cutoffs. It covers almost every coupling in an interval at a large reference coupling, not every coupling. So the trajectory in U03 to U05
must already be this one.

## 4. What upstream's list does not say

1. No node mentions the **tie**: that the fields of the final theory are the limits of the lattice fields.
   Without it the list would allow an unrelated theory.
2. No node says that **rotations and the Lorentz group are restored**. The residual texts of U05 and U10 mention
   a rotation input. The clauses `field_lor`, `vacuum_lor`, `spectrum` need it, and OA Schedule symmetry gets
   it only for zero vacuum energy.
3. No node says that undotted rotations act trivially on the cohomology of `Q̄` (`rotation_trivial`).
4. No node says that no field is lost beyond the free field equations, in the mixture and in almost every vacuum.
5. **Vacuum energy zero is a choice of sequence.** The notes prove it for almost every coupling in an interval, with
   periods that may depend on the coupling (OA Vacuum energy zero, Theorem 1). A trajectory fixed in advance may fail.
   So whoever fixes the common trajectory (U03 to U05) must already make this choice, although upstream lists it at U10.
6. No node says that `φ` in the anomaly equation is the lattice gluino bilinear (`PlusField`). Without it a lower bound on the lattice says
   nothing about `ξ`. The notes have mass zero here; with a residual gluino mass this step is unchecked.
7. No node passes the short-distance expansion or the Euclidean correlation functions from the mixture to one vacuum.

## 5. Nodes of upstream that this composition does not mention

`UniformBounds` is the only thing the composition needs from U03 and U04. U14 to U16 enter only through §3.

U07, U08 and U09 (uniform control of the small eigenvalues of the overlap operator, for the low spectrum of the gluino two-point
function) are not mentioned here either. We looked for a use inside the proofs of the other nodes:

| Case | Finding |
|---|---|
| gluino mass 0 on each lattice | no use found in the proofs for U04, U05, U11, U12, U16, U17. Pairs of fields are removed before dividing by the Pfaffian, so no inverse appears |
| residual mass `m > 0` | the sharp comparison (U09) is not used. Simple bounds on inverse rows are used in U04 and U05. They follow from the mass and positivity |
| Lean | the conditional gap theorems and the U18 terminal theorem import nothing from these packets |

This is a reading of the listed proofs and a keyword search one level below them, not a proof. Deeper notes and the November
manuscript were not checked. Upstream's rubric does make U18 depend on U09, and the stronger claim D01.2 needs these nodes itself.
So the question for upstream is: **which proof step on the way to the mass gap uses U09?** Passages: [MAP.md](MAP.md).
