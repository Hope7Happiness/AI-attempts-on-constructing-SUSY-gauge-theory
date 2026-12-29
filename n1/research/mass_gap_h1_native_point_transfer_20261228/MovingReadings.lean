import D4Bridge.MatchedPoints
import XuGap.SurfaceRemainders

/-! Ordered spacetime readings of the three radial expressions, including the distance factors for N and M from logarithmic differentiation. -/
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

def measuredN (C : MultipletChart Z F) (x : Spatial) (s d : V)
    (u v : J.resolution.smooth) (t : ℝ) (j : ℕ) : ℂ :=
  (Real.exp (-t) : ℂ) * (movingObservation C x true false d s u v t j -
    movingObservation C x false true s d u v t j)

def measuredCurrent (C : MultipletChart Z F) (x : Spatial) (s a : V)
    (u v : J.resolution.smooth) (t : ℝ) (j : ℕ) : ℂ :=
  movingObservation C x true false a s u v t j + movingObservation C x false true s a u v t j

def measuredM (C : MultipletChart Z F) (x : Spatial) (s a d b : V)
    (u v : J.resolution.smooth) (t : ℝ) (j : ℕ) : ℂ :=
  (Real.exp (-t) : ℂ) * (movingObservation C x false false b s u v t j -
    movingObservation C x false false s b u v t j +
    (movingObservation C x true true d a u v t j + movingObservation C x true true a d u v t j))

theorem measured_N_match (C : MultipletChart Z F) (hs : SingleParity F false s)
    (hd : SingleParity F true d) (hx : x ≠ 0) (u v : J.resolution.smooth) (t : ℝ) :
    matched (measuredN C x s d u v t)
      (fun n => ⟪(u:H),C.logN x s d n (-t) (v:H)⟫_ℂ) := by
  simp only [MultipletChart.logN,MultipletChart.lineN,ContinuousLinearMap.smul_apply,
    ContinuousLinearMap.sub_apply,inner_smul_right,inner_sub_right]
  exact matched_scale _ (matched_minus (moving_match C hd hs hx u v t)
    (moving_match C hs hd hx u v t))

theorem measured_current_match (C : MultipletChart Z F) (hs : SingleParity F false s)
    (ha : SingleParity F true a) (hx : x ≠ 0) (u v : J.resolution.smooth) (t : ℝ) :
    matched (measuredCurrent C x s a u v t)
      (fun n => ⟪(u:H),C.logCurrent x s a n (-t) (v:H)⟫_ℂ) := by
  simp only [MultipletChart.logCurrent,MultipletChart.lineW,
    ContinuousLinearMap.add_apply,inner_add_right]
  exact matched_plus (moving_match C ha hs hx u v t) (moving_match C hs ha hx u v t)

theorem measured_M_match (C : MultipletChart Z F) (hs : SingleParity F false s)
    (ha : SingleParity F true a) (hd : SingleParity F true d) (hb : SingleParity F false b)
    (hx : x ≠ 0) (u v : J.resolution.smooth) (t : ℝ) :
    matched (measuredM C x s a d b u v t)
      (fun n => ⟪(u:H),C.logM x s a d b n (-t) (v:H)⟫_ℂ) := by
  simp only [MultipletChart.logM,MultipletChart.lineM,ContinuousLinearMap.smul_apply,
    ContinuousLinearMap.add_apply,ContinuousLinearMap.sub_apply,inner_smul_right,inner_add_right,
    inner_sub_right]
  exact matched_scale _ (matched_plus (matched_minus (moving_match C hb hs hx u v t)
    (moving_match C hs hb hx u v t)) (matched_plus (moving_match C hd ha hx u v t)
      (moving_match C ha hd hx u v t)))

#print axioms XuGap.NativeSchwartz.measuredN
#print axioms XuGap.NativeSchwartz.measuredCurrent
#print axioms XuGap.NativeSchwartz.measuredM
#print axioms XuGap.NativeSchwartz.measured_N_match
#print axioms XuGap.NativeSchwartz.measured_current_match
#print axioms XuGap.NativeSchwartz.measured_M_match
end XuGap.NativeSchwartz
