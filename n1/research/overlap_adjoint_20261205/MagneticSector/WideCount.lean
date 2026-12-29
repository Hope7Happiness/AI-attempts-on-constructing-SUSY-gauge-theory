import WideResponse

/-!
# The six and two trial spaces with the response budget paid at the current side
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}
variable {C : ℝ}
open scoped Matrix.L2OpNorm
open XuGap.NativePTransitions947 (Mat)
variable {A : Config n} {ρ : ℝ}

theorem wide_estimates (s : Selection) (g : wideTime s B n K) (d : Band U B)
    (q : U ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) :
    finrank ℂ (occupied d.F) + 4 = finrank ℂ (physicalPlus n) ∧
    captures d.F K ∧
    (∀ u ∈ (physicalPlus n)ᗮ, s.ε/(96*(n:ℝ)) * ‖u‖ ≤ ‖u - onFields d.F u‖) := by
  obtain ⟨j,⟨k,side⟩,en,_,late,_,orbit⟩ := g.1
  have large := wide_price g
  have e := s.shift.1
  have h : s.ε ≤ 1 := le_trans s.shift.2.1 (by norm_num)
  have even : Even n := ⟨2*k*K, by rw [side]; ring⟩
  obtain ⟨six,two,η,hη,sep,up,lo⟩ := word_trials e late even d.width
  have diff := occupied_difference d s.hD.le s.words s.hC.le s.edges ⟨e.le,h⟩ q
  obtain ⟨pos,price⟩ := settled_price s.hC.le s.hD.le e sep large
  have small := s.shift.2.2.2.1
  obtain ⟨cost,half,low⟩ := trial_margins pos hη price small
  obtain ⟨lp,lm⟩ := direct_trials diff up lo
  have hsum := add_nonneg pos hη
  obtain ⟨hp,hm⟩ := complement_both orbit even cost diff six two hsum low lp lm
  have rank := base_rank d six two hsum half low lp hp hm lm
  obtain ⟨proj,_,self,_⟩ := band_graph d
  have stay (u : Fields n) : ‖onFields d.F u - onFields d.F u‖ ≤ 0*‖u‖ := by simp
  rw [←zero_add (distancePrice B s.C s.D s.ε n + η)] at price
  refine ⟨rank,s.controls n en k K side j d.F ?_,?_⟩
  · intro u hu
    obtain ⟨hz,hu⟩ := (missing_iff _ proj u).mp hu
    exact plus_remainder stay lp price hsum small hp u hu hz
  · have res := wide_response g d.F d.width
      (band_moved d s.hD.le s.words q)
    exact shifted_lower self stay lp lm price hsum s.shift hm res

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.wide_estimates
