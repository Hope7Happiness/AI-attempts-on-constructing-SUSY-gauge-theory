# From `SYM` to a gap theorem of this repository

[Glue.lean](Glue.lean) joins two results already on `main`, pinned at `1959a5d25`: the spacelike two-field chain of `XuGap`
(`ShortRadial`, `SpacelikeInputs`) and `gap_of_current_circles`. Its last theorem, `GlueLemma.gap_of_spacelike_tensors`, has the
conclusion of `gap_of_current_circles` and does not assume `PhysicalCircles`, `CapLift`, `WardLocality` or `StressSystem`.
It compiles with standard axioms only. `OperatorLocality`, `BoundedLocality` and `AmbientNet` occur in no definition its statement uses.
`MultipletChart.gap_of_spacelike_expansion` uses the same chain but assumes `OperatorLocality`.

To prove `GapOfTheory`, the premises below must be built from `SYM`. This is a plan. None of these rows is proved in Lean at upstream's types yet.

| Premise | Clauses of `SYM` it should follow from |
|---|---|
| `JointSpectrum`, `ContinuumSector` | `spectrum`, vacuum clauses, `cyclic`, `rot_poly`, `rot_dim`, `dim_finite` |
| `ContinuumFields` | `field_bound`, `field_star`, `local_even`, `local_odd` |
| `PointMultiplet`, `MultipletChart` | `δR`, `δbR`, the trace equations, `δbJ` |
| `SpinKinematics`, `PointLorentz`, `PointParity` | `charge_lor`, `field_lor`, `rot_poly`, `par` |
| `SpecialTensor` | `curl_exact` with the highest weight condition |
| `PointRotation` | `rotation_trivial` |
| `TensorLaw`, `W.act = B₀.axis diagonalRate` | `rot_poly`, `rot_dim`, `dim_finite` |
| `ChiralProduct` (with v ≠ 0) | `expansion`, `ring` with invariance, `condensate`, `φ_scalar`, `φ_star` |
| `ShortRadial` | `expansion` |
| `SpacelikeInputs` | `expansion`, `ring`, `curl_exact` |
| `weakNormalization` | `stress_charge`, for all fields |
| `pointLabels`, `C.realTests`, `κ ≠ 0` | our choice of field names, tests and normalization |

`ShortRadial` and `SpacelikeInputs` are the largest part.
