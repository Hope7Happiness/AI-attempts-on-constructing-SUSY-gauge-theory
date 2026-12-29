import D4Bridge.ChiralGround

/-! Opposite chiral kernels pair through the original vacuum line, without an assumption at positive energy. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}

theorem chiral_pairing {x y : J.resolution.smooth} (hx : ∀ i, Z.fields.susy.Q i x = 0)
    (hy : ∀ i, Z.fields.susy.bar i y = 0) :
    ⟪x,y⟫_ℂ = ⟪x,Z.fields.vacuum⟫_ℂ * ⟪Z.fields.vacuum,y⟫_ℂ := by
  let K := leftKernel Z.fields.susy
  have hk' : IsClosed (K : Set H) := Submodule.isClosed_orthogonal _
  letI : CompleteSpace K := hk'.completeSpace_coe
  let z : H := K.orthogonalProjection (y:H)
  have hz : z ∈ K := (K.orthogonalProjection (y:H)).property
  have hw : (y:H) - z ∈ Kᗮ := K.sub_orthogonalProjection_mem_orthogonal _
  have hfix : z = J.cut 0 z := by
    apply tendsto_nhds_unique (J.cut_tendsto z)
    exact tendsto_const_nhds.congr' (Eventually.of_forall (fun n =>
      (left_projected_band hy hz hw (show 0 ≤ (n:ℝ) by positivity)).symm))
  have hk (v : J.resolution.smooth) (h : ∀ i, Z.fields.susy.Q i v = 0) :
      ⟪(v:H),(y:H)⟫_ℂ = ⟪(v:H),z⟫_ℂ := by
    have hh := (Submodule.mem_orthogonal _ _).mp hw _ (left_mem _ h)
    rwa [inner_sub_right,sub_eq_zero] at hh
  change ⟪(x:H),(y:H)⟫_ℂ =
    ⟪(x:H),(Z.fields.vacuum:H)⟫_ℂ * ⟪(Z.fields.vacuum:H),(y:H)⟫_ℂ
  rw [hk x hx,hk Z.fields.vacuum (fun i => (Z.vacuum_susy i).1)]
  conv_lhs => rw [hfix,J.vacuum_projection _ Z.fields.normalized Z.ground Z.unique,
    inner_smul_right]
  exact mul_comm _ _

#print axioms XuGap.NativeSchwartz.chiral_pairing
end XuGap.NativeSchwartz
