import D4Bridge.ThermalTotal

/-! Identification against a bounded primary heat operator needs individual exterior-word limits on two total families. Undoing the heat then recovers every positive energy window. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable {S T : Set H} {P Q : H →L[ℂ] H}
variable [CompleteSpace H] {B : ℝ → H →L[ℂ] H} {X : H → H → ℕ → ℂ}
omit [CompleteSpace H] in
theorem heat_unique (d : heatsTo J X B)
    (ds : Dense (Submodule.span ℂ S : Set H)) (dt : Dense (Submodule.span ℂ T : Set H))
    (w : ∀ u ∈ S, ∀ v ∈ T, Tendsto (X u v) atTop (𝓝 ⟪u,P v⟫_ℂ)) :
    ∀ u v, Tendsto (fun n : ℕ => ⟪J.buffer u,B n (J.buffer v)⟫_ℂ) atTop (𝓝 ⟪u,P v⟫_ℂ) := by
  obtain ⟨A,L,h,hA,hL⟩ := d
  suffices e : L = P by rwa [← e]
  refine total_heat ds dt (fun u hu v hv => ?_)
  have hv' := (continuous_id (X := H →L[ℂ] H)).clm_apply (continuous_const (y := v))
  apply tendsto_nhds_unique _ (w u hu v hv)
  exact ((tendsto_const_nhds (x := u)).inner (𝕜 := ℂ)
    ((hv'.tendsto L).comp h)).congr' (Eventually.of_forall fun j => hA j u v)

theorem heat_identify (a : CoherentSlice J physicalUnit B) (d : heatsTo J X B)
    (ds : Dense (Submodule.span ℂ S : Set H)) (dt : Dense (Submodule.span ℂ T : Set H))
    (w : ∀ u ∈ S, ∀ v ∈ T, Tendsto (X u v) atTop (𝓝 ⟪u,P v⟫_ℂ))
    (e : ℝ) (he : 0 < e) :
    B e = heatSandwich (J.read (undoBuffer e)) P := by
  ext v
  apply ext_inner_left ℂ
  intro u
  rw [heat_entry]
  refine tendsto_nhds_unique ?_ (heat_unique d ds dt w _ _)
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop e)] with n hn
  have ha : compressed (J.cut e) (B n) = B e := by
    simpa only [physicalUnit,mul_one] using a he hn
  rw [← ContinuousLinearMap.mul_apply J.buffer,← ContinuousLinearMap.mul_apply J.buffer,
    J.buffer_undo,(J.cut_band e).hermitian,← ha]
  rfl

#print axioms XuGap.NativeSchwartz.heat_unique
#print axioms XuGap.NativeSchwartz.heat_identify
end XuGap.NativeSchwartz
