import GridChoice

/-!
# Exact ranks, reduced gap and separated readings on one projection
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 1350000
set_option maxRecDepth 4000

open Matrix Module Submodule
open XuGap.ActualFiniteSU2OverlapU01 (Slot Op Config Site)
open XuGap.ActualMagneticGraphBound XuGap.ActualMagneticGraphClosure
variable {n K : ℕ} [NeZero n] {U : Config n} {ε δ B C D t : ℝ}

theorem base_rank (d : Band U B)
    (six : finrank ℂ (trialPlus n) = 6) (two : finrank ℂ (trialMinus n) = 2)
    {η : ℝ} (hη : 0 ≤ η) (hs : η ≤ 1/2) (sep : 2*η < 1/(6*(n:ℝ)))
    (lp : ∀ u ∈ trialPlus n, ‖onFields d.M u‖ ≤ η*‖u‖)
    (lm : ∀ u ∈ trialMinus n, ‖u - onFields d.M u‖ ≤ η*‖u‖) :
    finrank ℂ (occupied d.M) + 4 = finrank ℂ (physicalPlus n) := by
  have p : ∀ u, ((occupied d.M).orthogonalProjection u : Fields n) = onFields d.M u :=
    onFields_projection _ d.self d.sq
  have a (u : Fields n) : ‖(occupied d.M).orthogonalProjection u‖ = ‖onFields d.M u‖ := by
    rw [←p]; rfl
  refine six_two_rank _ _ _ _ (trial_plus n) (trial_minus n) six two hη hs sep ?_ ?_ ?_ ?_
  · intro u hu
    rw [a]
    exact lower_rescale (residual_test d.delay d.absorb _ _ (d.hp u hu))
  · intro u hu
    rw [occupied_complement_norm _ p]
    exact lower_rescale (residual_test d.delay d.absorb _ _ (d.hm u hu))
  · intro u hu
    rw [a]
    exact lp u hu
  · intro u hu
    rw [occupied_complement_norm _ p]
    exact lm u hu

theorem band_estimates (s : Selection) (g : ready s B n K) (d : Band U B)
    (q : U ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) :
    finrank ℂ (occupied d.F) + 4 = finrank ℂ (physicalPlus n) ∧
    captures d.F K ∧
    (∀ u ∈ (physicalPlus n)ᗮ, s.ε/(96*(n:ℝ)) * ‖u‖ ≤ ‖u - onFields d.F u‖) := by
  obtain ⟨j,⟨k,side⟩,en,rn,late,large⟩ := g
  have e := s.shift.1
  have h : s.ε ≤ 1 := le_trans s.shift.2.1 (by norm_num)
  obtain ⟨six,two,η,hη,hη',sep,lp,lm⟩ := settled_trials e late d.base
  have diff := occupied_difference d s.hD.le s.words s.hC.le s.edges ⟨e.le,h⟩ q
  obtain ⟨pos,price⟩ := settled_price s.hC.le s.hD.le e sep large
  have small := s.shift.2.2.2.1
  have near := near_of_motion small pos hη price diff
  have rank := base_rank d six two hη hη' (sep.trans_le
    (div_le_div_of_nonneg_right h (by positivity))) lp lm
  have p : ∀ u, ((occupied d.M).orthogonalProjection u : Fields n) = onFields d.M u :=
    onFields_projection _ d.self d.sq
  obtain ⟨proj,_,self,_⟩ := band_graph d
  rw [nearby_projection_rank (occupied d.M) (occupied d.F) (by
    intro u hu; rw [p,proj]; exact near _ hu)] at rank
  refine ⟨rank,s.controls n en k K side j d.F ?_,?_⟩
  · intro u hu
    obtain ⟨hz,hu⟩ := (missing_iff _ proj u).mp hu
    exact plus_remainder diff lp price hη small
      (fun v hv => residual_test d.delay d.absorb _ _ (d.hp v hv)) u hu hz
  · have res := (response_delay (2*B+s.D) s.ε e).choose_spec n rn d.F d.width
      (band_moved d s.hD.le s.words q)
    exact shifted_lower self diff lp lm price hη s.shift
      (fun v hv => residual_test d.delay d.absorb _ _ (d.hm v hv)) res

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.base_rank
#print axioms XuGap.MagneticGrid.band_estimates
