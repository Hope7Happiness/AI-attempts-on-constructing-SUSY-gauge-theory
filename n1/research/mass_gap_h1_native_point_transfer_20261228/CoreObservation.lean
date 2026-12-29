import D4Bridge.CorePairLimit
import XuGap.SingleParity
import XuGap.ChartMotion

/-! Actual spacetime tests at separated sites on the smooth domain. We set the unused diagonal value to zero. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


variable {s a b d : V} {p q : Bool} {x y : Spatial}

def coreObservation (C : MultipletChart Z F) (x y : Spatial) (p q : Bool) (s a : V)
    (u v : J.resolution.smooth) (j : ℕ) : ℂ :=
  if hx : 0 < ‖y-x‖ then
    let test := spacetimeBump (shortBump (mul_pos (inv_pos.mpr physicalUnit.property.1)
      (show 0 < ‖y-x‖/16 by positivity)) j)
    let X := (Z.fields.smear (C.label p s) test).placed physicalUnit x
    let Y := (Z.fields.smear (C.label q a) test).placed physicalUnit y
    ⟪(u:H),(X.act (Y.act v) : H)⟫_ℂ
  else 0

theorem observation_match (C : MultipletChart Z F) (hs : SingleParity F p s)
    (ha : SingleParity F q a) (h : x ≠ y) (u v : J.resolution.smooth) :
    matched (coreObservation C x y p q s a u v)
      (fun n => ⟪(u:H),J.atPair physicalUnit x y (C.scaledPoint physicalUnit s)
        (C.scaledPoint physicalUnit a) n (v:H)⟫_ℂ) := by
  have hx : 0 < ‖y-x‖ := norm_pos_iff.mpr (sub_ne_zero.mpr h.symm)
  have hr : 0 < ‖y-x‖/16 := by positivity
  have he : C.scaledPoint physicalUnit s = Z.pointSlice (C.label p s) physicalUnit :=
    funext fun _ => C.single hs _
  have hf : C.scaledPoint physicalUnit a = Z.pointSlice (C.label q a) physicalUnit :=
    funext fun _ => C.single ha _
  rw [he,hf]
  unfold coreObservation
  simp only [dif_pos hx]
  exact matched_pair (x := x) (y := y) (Z.pointApprox (C.label p s) physicalUnit hr)
    (Z.pointApprox (C.label q a) physicalUnit hr) hr (by linarith) u v

#print axioms XuGap.NativeSchwartz.coreObservation
#print axioms XuGap.NativeSchwartz.observation_match
end XuGap.NativeSchwartz
