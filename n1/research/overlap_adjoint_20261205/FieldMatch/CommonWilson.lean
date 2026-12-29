import CommonProducts

/-!
# Both radial Wilson expressions from the odd part in the displacement
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

open Continuum (Point Ops)
variable {s : Sector J.resolution.smooth} {m : Motion s} {g : Generators m}
    {Λ : Type*} {P : PointFamily m Λ} {q : Charges g P.grade}
    {w : Momentum} {z : Z} {v : ℂ} {ℓ : Fin 4 → Λ}
    {x : ℕ → ℝ → physicalSite q z w}

variable {φ : V} {z₀ : Z}
    [MeasurableSpace L] {B₀ : SpinKinematics Z₀.action}
    {R₀ : SpinSlots 1 5 →ₗ[ℂ] V} {encode : Hook.S → τ}
    {M₀ : SpinMultiplet C B₀ R₀}

theorem common_reverse (D : GradedLabels M₀ P q encode)
    (loc : (resolved P).Local g q.positive hookTests) (φ : V)
    (hw : ‖w‖ = 1) (h₀ : w 0 = 0)
    (u : clusterParameter) (t K : ℝ) (hk : 0 < K) :
    commonProduct D φ 0 2 u w t K = commonProduct D φ 2 0 u (-w) t K ∧
    commonProduct D φ 0 3 u w t K = commonProduct D φ 3 0 u (-w) t K ∧
    commonProduct D φ 1 2 u w t K = -commonProduct D φ 2 1 u (-w) t K := by
  have h (i j : Fin 4) : commonProduct D φ i j u w t K =
      gradePhase (clusterGrade i) (clusterGrade j) • commonProduct D φ j i u (-w) t K :=
    common_swap D loc hw h₀ _ _ _ _ t K hk
  exact ⟨by simpa [clusterGrade,gradePhase] using h 0 2,
    by simpa [clusterGrade,gradePhase] using h 0 3,
    by simpa [clusterGrade,gradePhase] using h 1 2⟩

theorem common_wilson (D : GradedLabels M₀ P q encode)
    (same : q.physical = Z₀.fields.susy) (loc : (resolved P).Local g q.positive hookTests)
    (tst : splitTests C encode)
    (par : ∀ i u, SingleParity F (clusterGrade i) (commonLabel F R₀ φ i u))
    (hz : det z₀ (perp z₀) = 1) (hw : ‖w‖ = 1) (h₀ : w 0 = 0) (t K : ℝ) (hk : 0 < K) :
    let u : clusterParameter := ⟨⟨z₀,hz⟩,w,h₀,hw⟩
    wilsonN C φ z₀ w t K = halfDistance (-t) • commonDifference D φ true u w t K ∧
    wilsonM C R₀ φ z₀ w t K = halfDistance (-t) • commonDifference D φ false u w t K := by
  let u : clusterParameter := ⟨⟨z₀,hz⟩,w,h₀,hw⟩
  have h (i j : Fin 4) : Tendsto
      (fun a => sep_order C (ordered_coordinates t (wilsonPath w a)) K
        (commonLabel F R₀ φ i u) (commonLabel F R₀ φ j u))
      (𝓝[>] (0:ℝ)) (𝓝 (commonProduct D φ i j u w t K)) :=
    common_boundary D same loc tst (par i u) (par j u) hw h₀ t K hk
  obtain ⟨e₁,e₂,e₃⟩ := common_reverse D loc φ hw h₀ u t K hk
  have no := ((h 2 0).sub (h 0 2)).const_smul (halfDistance (-t))
  have mo := (((h 3 0).sub (h 0 3)).add ((h 2 1).add (h 1 2))).const_smul (halfDistance (-t))
  rw [e₁] at no
  rw [e₂,e₃] at mo
  constructor
  · unfold wilsonN radialN site_N
    rw [columns_bar]
    exact no.limUnder_eq
  unfold wilsonM radialM site_M
  rw [columns_bar]
  refine mo.limUnder_eq.trans ?_
  apply congrArg (fun a : Op H => halfDistance (-t) • a)
  change _ = (commonProduct D φ 3 0 u w t K + commonProduct D φ 2 1 u w t K) -
    (commonProduct D φ 3 0 u (-w) t K + commonProduct D φ 2 1 u (-w) t K)
  abel

#print axioms XuGap.EnergyUnits.common_reverse
#print axioms XuGap.EnergyUnits.common_wilson

end EnergyUnits
end XuGap
