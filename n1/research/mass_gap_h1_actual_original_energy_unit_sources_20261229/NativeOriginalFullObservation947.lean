import D4Bridge.CorePairLimit
import XuGap.ChartMotion

/-! All four original parity-labelled compact pairs, with the same bump
index and no intermediate energy cut, give the actual full chart linePair.
No abstract nonhomogeneous pair approximation is assumed. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 800000

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
  {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
  (C : MultipletChart Z F) {x y : Spatial}

def fullCorePiece (h : x ≠ y) (a b : V) (p q : Bool)
    (u v : J.resolution.smooth) (j : ℕ) : ℂ :=
  let r := ‖y-x‖/16
  have hr : 0 < r := div_pos (norm_pos_iff.mpr (sub_ne_zero.mpr h.symm)) (by norm_num)
  let A := Z.pointApprox (C.label p a) physicalUnit hr
  let B := Z.pointApprox (C.label q b) physicalUnit hr
  ⟪(u:H),((((A.A j).placed physicalUnit x).product
    ((B.A j).placed physicalUnit y)).act v : H)⟫_ℂ

def fullCoreObservation (h : x ≠ y) (a b : V)
    (u v : J.resolution.smooth) (j : ℕ) : ℂ :=
  (fullCorePiece C h a b false false u v j +
    fullCorePiece C h a b false true u v j) +
  (fullCorePiece C h a b true false u v j +
    fullCorePiece C h a b true true u v j)

theorem full_piece_match (h : x ≠ y) (a b : V) (p q : Bool)
    (u v : J.resolution.smooth) :
    matched (fullCorePiece C h a b p q u v)
      (fun n : ℕ => ⟪(u:H),J.atPair physicalUnit x y
        (Z.pointSlice (C.label p a) physicalUnit)
        (Z.pointSlice (C.label q b) physicalUnit) n (v:H)⟫_ℂ) := by
  let r := ‖y-x‖/16
  have hx : 0 < ‖y-x‖ := norm_pos_iff.mpr (sub_ne_zero.mpr h.symm)
  have hr : 0 < r := by unfold r; positivity
  have hs : 12*r < ‖y-x‖ := by unfold r; linarith
  exact matched_pair (Z.pointApprox (C.label p a) physicalUnit hr)
    (Z.pointApprox (C.label q b) physicalUnit hr) hr hs u v

theorem full_pair_sum (h : x ≠ y) (a b : V) :
    J.atPair physicalUnit x y (C.scaledPoint physicalUnit a) (C.scaledPoint physicalUnit b) =
    (J.atPair physicalUnit x y (Z.pointSlice (C.label false a) physicalUnit)
      (Z.pointSlice (C.label false b) physicalUnit) +
     J.atPair physicalUnit x y (Z.pointSlice (C.label false a) physicalUnit)
      (Z.pointSlice (C.label true b) physicalUnit)) +
    (J.atPair physicalUnit x y (Z.pointSlice (C.label true a) physicalUnit)
      (Z.pointSlice (C.label false b) physicalUnit) +
     J.atPair physicalUnit x y (Z.pointSlice (C.label true a) physicalUnit)
      (Z.pointSlice (C.label true b) physicalUnit)) := by
  let r := ‖y-x‖/16
  have hx : 0 < ‖y-x‖ := norm_pos_iff.mpr (sub_ne_zero.mpr h.symm)
  have hr : 0 < r := by unfold r; positivity
  let w : ContDiffBump (0:ℝ) := ⟨r/2,r,by positivity,by linarith⟩
  have hm : 6*(r+w.rOut) < ‖y-x‖ := by change 6*(r+r) < _; unfold r; linarith
  let A (p : Bool) := J.atSite physicalUnit x (Z.pointSlice (C.label p a) physicalUnit)
  let B (q : Bool) := J.atSite physicalUnit y (Z.pointSlice (C.label q b) physicalUnit)
  have hp (p q : Bool) : PairSummable J physicalUnit (A p) (B q) :=
    (Z.pointApprox (C.label p a) physicalUnit hr).summable
      (Z.pointApprox (C.label q b) physicalUnit hr) hm
  change pairSlice J physicalUnit (C.site physicalUnit x a) (C.site physicalUnit y b) =
    (pairSlice J physicalUnit (A false) (B false) +
     pairSlice J physicalUnit (A false) (B true)) +
    (pairSlice J physicalUnit (A true) (B false) +
     pairSlice J physicalUnit (A true) (B true))
  rw [C.site_parts,C.site_parts]
  change pairSlice J physicalUnit (A false + A true) (B false + B true) = _
  rw [(((hp false false).add_right (hp false true)).1.add_left
    ((hp true false).add_right (hp true true)).1).2,
    ((hp false false).add_right (hp false true)).2,
    ((hp true false).add_right (hp true true)).2]

theorem full_observation_match (h : x ≠ y) (a b : V) (u v : J.resolution.smooth) :
    matched (fullCoreObservation C h a b u v)
      (fun n : ℕ => ⟪(u:H),J.atPair physicalUnit x y
        (C.scaledPoint physicalUnit a) (C.scaledPoint physicalUnit b) n (v:H)⟫_ℂ) := by
  rw [full_pair_sum C h a b]
  simp only [Pi.add_apply,ContinuousLinearMap.add_apply,inner_add_right]
  exact matched_plus
    (matched_plus (full_piece_match C h a b false false u v)
      (full_piece_match C h a b false true u v))
    (matched_plus (full_piece_match C h a b true false u v)
      (full_piece_match C h a b true true u v))

theorem full_line_observation_match (h : x ≠ y) (a b : V) (t : ℝ)
    (u v : J.resolution.smooth) :
    ∃ z : ℂ, Tendsto (fun j => fullCoreObservation C
      (x:=Real.exp (-t) • x) (y:=Real.exp (-t) • y)
      (fun eq => h ((smul_right_injective _ (ne_of_gt (Real.exp_pos (-t)))) eq))
      a b u v j) atTop (𝓝 z) ∧
      Tendsto (fun n : ℕ => ⟪(u:H),C.linePair physicalUnit x y a b
        (Real.exp (-t)) n (v:H)⟫_ℂ) atTop (𝓝 z) := by
  exact full_observation_match C
    (fun eq => h ((smul_right_injective _ (ne_of_gt (Real.exp_pos (-t)))) eq)) a b u v

#print axioms XuGap.NativeSchwartz.fullCoreObservation
#print axioms XuGap.NativeSchwartz.full_piece_match
#print axioms XuGap.NativeSchwartz.full_pair_sum
#print axioms XuGap.NativeSchwartz.full_observation_match
#print axioms XuGap.NativeSchwartz.full_line_observation_match
end XuGap.NativeSchwartz
