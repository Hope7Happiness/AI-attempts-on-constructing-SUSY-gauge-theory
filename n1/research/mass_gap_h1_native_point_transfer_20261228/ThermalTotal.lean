import D4Bridge.ThermalPair

/-! A bounded heat-buffered reading is determined by pairs of individual exterior states. Only their linear spans need to be dense. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable {S T : Set H} {P Q : H →L[ℂ] H}
theorem total_entry {x y : H} (d : Dense (Submodule.span ℂ S : Set H))
    (h : ∀ u ∈ S, ⟪u,x⟫_ℂ = ⟪u,y⟫_ℂ) : x = y := by
  apply ext_inner_left ℂ
  have k : (Submodule.span ℂ S : Set H) ⊆ {u | ⟪u,x⟫_ℂ = ⟪u,y⟫_ℂ} := by
    intro u hu
    change u ∈ Submodule.span ℂ S at hu
    change ⟪u,x⟫_ℂ = ⟪u,y⟫_ℂ
    induction hu using Submodule.span_induction with
    | mem a ha => exact h a ha
    | zero => simp
    | add a b _ _ ha hb => rw [inner_add_left,inner_add_left,ha,hb]
    | smul a b _ hb => rw [inner_smul_left,inner_smul_left,hb]
  have hc : IsClosed {u : H | ⟪u,x⟫_ℂ = ⟪u,y⟫_ℂ} :=
    isClosed_eq (continuous_id.inner continuous_const) (continuous_id.inner continuous_const)
  exact fun u => closure_minimal k hc (d u)

theorem total_heat (ds : Dense (Submodule.span ℂ S : Set H))
    (dt : Dense (Submodule.span ℂ T : Set H))
    (h : ∀ u ∈ S, ∀ v ∈ T, ⟪u,P v⟫_ℂ = ⟪u,Q v⟫_ℂ) : P = Q := by
  have k : (Submodule.span ℂ T : Set H) ⊆ {v | P v = Q v} := by
    intro v hv
    change v ∈ Submodule.span ℂ T at hv
    change P v = Q v
    induction hv using Submodule.span_induction with
    | mem a ha => exact total_entry ds fun u hu => h u hu a ha
    | zero => simp
    | add a b _ _ ha hb => rw [map_add,map_add,ha,hb]
    | smul a b _ hb => rw [map_smul,map_smul,hb]
  ext v
  exact closure_minimal k (isClosed_eq P.continuous Q.continuous) (dt v)

#print axioms XuGap.NativeSchwartz.total_entry
#print axioms XuGap.NativeSchwartz.total_heat
end XuGap.NativeSchwartz
