import XuGap.NativeOriginalFullRead947
noncomputable section
open Filter Topology
open scoped InnerProductSpace ComplexConjugate Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1600000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
  {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
  (C : MultipletChart Z F) {x y : Spatial}
  (h : x ≠ y) (t : ℝ) (u v : J.resolution.smooth)

include h in
theorem scaled_pair_distinct : Real.exp (-t) • x ≠ Real.exp (-t) • y :=
  fun eq => h ((smul_right_injective _ (ne_of_gt (Real.exp_pos (-t)))) eq)

/-- The exact same full physical point limit is bilinear in the
original two ordered labels. It need not be assumed for raw finite
profile approximants with different representatives. -/
def actualFullPhysicalPairRead : PairValue V where
  toFun a :=
    { toFun b := fullLineRead C h a b t u v
      map_add' b₁ b₂ := by
        apply tendsto_nhds_unique (full_line_hlim C h a (b₁+b₂) t u v)
        apply ((full_line_hlim C h a b₁ t u v).add (full_line_hlim C h a b₂ t u v)).congr'
        filter_upwards [] with n
        change _ = ⟪(u:H),C.pair physicalUnit (scaled_pair_distinct h t) a (b₁+b₂) n (v:H)⟫_ℂ
        rw [map_add,Pi.add_apply,ContinuousLinearMap.add_apply,inner_add_right]
        rfl
      map_smul' z b := by
        apply tendsto_nhds_unique (full_line_hlim C h a (z • b) t u v)
        apply ((full_line_hlim C h a b t u v).const_smul z).congr'
        filter_upwards [] with n
        change _ = ⟪(u:H),C.pair physicalUnit (scaled_pair_distinct h t) a (z • b) n (v:H)⟫_ℂ
        rw [map_smul,Pi.smul_apply,ContinuousLinearMap.smul_apply,inner_smul_right]
        rfl }
  map_add' a₁ a₂ := by
    ext b
    change fullLineRead C h (a₁+a₂) b t u v = fullLineRead C h a₁ b t u v + fullLineRead C h a₂ b t u v
    apply tendsto_nhds_unique (full_line_hlim C h (a₁+a₂) b t u v)
    apply ((full_line_hlim C h a₁ b t u v).add (full_line_hlim C h a₂ b t u v)).congr'
    filter_upwards [] with n
    change _ = ⟪(u:H),C.pair physicalUnit (scaled_pair_distinct h t) (a₁+a₂) b n (v:H)⟫_ℂ
    rw [map_add,LinearMap.add_apply,Pi.add_apply,ContinuousLinearMap.add_apply,inner_add_right]
    rfl
  map_smul' z a := by
    ext b
    change fullLineRead C h (z • a) b t u v = z • fullLineRead C h a b t u v
    apply tendsto_nhds_unique (full_line_hlim C h (z • a) b t u v)
    apply ((full_line_hlim C h a b t u v).const_smul z).congr'
    filter_upwards [] with n
    change _ = ⟪(u:H),C.pair physicalUnit (scaled_pair_distinct h t) (z • a) b n (v:H)⟫_ℂ
    rw [map_smul,LinearMap.smul_apply,Pi.smul_apply,ContinuousLinearMap.smul_apply,inner_smul_right]
    rfl

#print axioms XuGap.NativeSchwartz.actualFullPhysicalPairRead
end XuGap.NativeSchwartz
