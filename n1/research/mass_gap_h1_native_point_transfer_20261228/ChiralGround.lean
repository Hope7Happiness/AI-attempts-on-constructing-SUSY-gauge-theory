import D4Bridge.ChiralKernel

/-! The projection of a right-closed vector onto the left kernel has zero energy on every band. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}

omit [CompleteSpace H] in
theorem zero_chiral_energy {D : Submodule ℂ H} (S : Superalgebra D) (x : D)
    (h : ⟪S.P 0 x,x⟫_ℂ = 0) : S.P 0 x = 0 := by
  have h' := inner_eq_zero_symm.mp h
  have hz (i : Fin 2) : S.Q i x = 0 ∧ S.bar i x = 0 := by
    have a := S.component x i
    rw [h',Complex.zero_re,mul_zero] at a
    constructor <;> apply norm_eq_zero.mp <;>
      nlinarith [sq_nonneg ‖S.Q i x‖, sq_nonneg ‖S.bar i x‖]
  have u : ((4:ℂ) • S.P 0) x = 0 := by
    rw [← S.trace,LinearMap.sum_apply]
    exact Finset.sum_eq_zero (fun i _ => by
      rw [LinearMap.add_apply,Module.End.mul_apply,Module.End.mul_apply,
        (hz i).1,(hz i).2,map_zero,map_zero,add_zero])
  simpa using u

theorem left_projected_band {y : J.resolution.smooth} (hy : ∀ i, Z.fields.susy.bar i y = 0)
    {z : H} (hz : z ∈ leftKernel Z.fields.susy)
    (hw : (y:H) - z ∈ (leftKernel Z.fields.susy)ᗮ) {e : ℝ} (he : 0 ≤ e) :
    J.cut e z = J.cut 0 z := by
  let S := Z.fields.susy
  let u := Z.energy.core he z
  have hu : ∀ i, S.Q i u = 0 := left_cut S Z.energy he hz
  have hp : ∀ i, S.Q i (S.P 0 u) = 0 := by
    intro i
    rw [← Module.End.mul_apply,← (S.commQ 0 i).eq,Module.End.mul_apply,hu,map_zero]
  have h := (Submodule.mem_orthogonal _ _).mp hw _ (left_mem S hp)
  rw [inner_sub_right,sub_eq_zero] at h
  have hf : J.cut e (S.P 0 u) = (S.P 0 u : H) := by
    rw [Z.energy.reduce e he]
    exact congrArg (fun w => (S.P 0 w : H)) (Subtype.ext (Z.energy.core_fixed he z))
  have h0 : S.P 0 u = 0 := by
    apply zero_chiral_energy S
    change ⟪(S.P 0 u : H),J.cut e z⟫_ℂ = 0
    rw [← (J.cut_band e).hermitian,hf,← h]
    exact crossed_energy S hu hy
  apply J.cut_kernel he
  have hcut : J.HP e * J.cut e = J.HP e := by
    have hc : Commute (J.HP e) (J.cut e) := J.cut_comm (firstMoment_bounded e) e
    rw [hc.eq,J.cut_HP,min_self]
  have ht : J.HP e u = J.HP e z := congrArg (fun A : H →L[ℂ] H => A z) hcut
  change Z.fields.susy.P 0 u = 0 at h0
  rw [← ht,← (Z.generators 0).energy e he u,h0,Submodule.coe_zero,map_zero]

#print axioms XuGap.NativeSchwartz.zero_chiral_energy
#print axioms XuGap.NativeSchwartz.left_projected_band
end XuGap.NativeSchwartz
