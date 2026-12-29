# The nodes, and what they give

Status: **draft**. No node is proved here. `LatticeGap/Nodes.lean` states them and `LatticeGap/Root.lean` proves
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
| `ValueSquared` | in one vacuum `v² = ξ`, so `ξ ≠ 0` gives a condensate | no number (the note has it in Sectors, Theorem 4) |

## 2. Statements about the construction

| Node | Upstream | `SYM` clauses it supplies |
|---|---|---|
| `VacuumNonzero` | U02 | none; it makes the correlation function of no fields equal to 1 |
| `UniformBounds` | U03 + U04 | none; input of `Compactness` |
| `Tie` | U05 | none; `converges`, `continues`, `onto`, `dim` of `IsLatticeLimit` |
| `NullFields` | U05, only as "nonfree local observables" | none; `null` of `IsLatticeLimit` |
| `FieldOperators` | U06 | `dim_mono` `dim_finite` `dim_top` `der_dim` `star_dim` `vacuum_norm` `vacuum_trans` `field_bound` `field_star` `field_der` `field_trans` `cyclic` |
| `VacuumEnergyZero` | U10, only as "zero energy" | none; hypothesis of the next two nodes and of `Supercharges` |
| `GradedLocality` | U06 | `local_even` `local_odd` |
| `LorentzRestored` | **no sentence of its own** | `rot_dim` `rot_poly` `spectrum` `vacuum_lor` `field_lor` |
| `Supercharges` | U11 | `a_pos` `δ_dim` `charge_*` `variation` |
| `CurrentMultiplet` | U12, U13 | `φ_*` `R_*` `J_*` `Jb_trace` `Θ_*` `chiral` `δR` `δbR` `δbJ` `δJb` `trace` `trace_mirror` `F_ne` `Fb_ne` |
| `AnomalyNonzero` | U12 | `r_ne` `rb_ne` |
| `StressTranslates` | U13 | `stress_charge` |
| `Curl` | U13 | `curl_exact` |
| `RotationsOnCohomology` | **no sentence of its own** | `rotation_trivial` |
| `Expansion` | U13 | `expansion`, with `SectorExpansion` |
| `Ring` | U13 | `ring`, with `SectorExpansion` |
| `XiNonzero` | U17, served by U14, U15, U16 | `condensate`, with `ValueSquared` |
| `FieldsInSectors` | U10, only as "all required spectral/invariance properties" | `field_injective`; also `NoNumber` of `Final` |

`vacuum_unique` comes from `Disintegration`. Every clause of `SYM` has a node.
The clauses about labels pass from the mixture to each vacuum by a proof (`LabelClauses.sector`), not by a node.

## 3. What upstream's list does not say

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
6. No node passes the short-distance expansion or the Euclidean correlation functions from the mixture to one vacuum.

## 4. Nodes of upstream that this composition does not mention

`UniformBounds` is the only thing the composition needs from U03 and U04. U14 to U16 enter only through `XiNonzero`.
U07, U08 and U09 are not mentioned here. That does **not** say they are unnecessary: a proof of another node may use them.
