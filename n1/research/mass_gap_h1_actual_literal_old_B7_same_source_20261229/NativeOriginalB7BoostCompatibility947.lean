import XuGap.NativeOriginalB7SpinAxes947
import XuGap.AlignedPointBoost
import XuGap.PointAxisLift
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
variable {u : WeylPair}

/-- The actual defining matrix SL2 group is faithful. This is not
asserted of arbitrary abstract SpinKinematics. -/
theorem nativeOriginal_old_new_rotate (hu : spinRay u 0 = 1)
    (faithful : Function.Injective B.matrix) (r : RestAxes B u) :
    r.rot = B.rotateTo hu := by
  apply inv_injective
  apply faithful
  apply nativeOriginal_spinMap_ext
  intro i
  rw [r.reverse]
  fin_cases i
  · change spinAxes u 0 = B.matrix (B.rotateTo hu)⁻¹ (spinUnit 0)
    rw [show spinAxes u 0 = u by rfl,← B.rotated_first hu,B.action_cancel]
  · change spinAxes u 1 = B.matrix (B.rotateTo hu)⁻¹ (spinUnit 1)
    rw [nativeOriginal_spinAxes_partner,← B.rotated_second hu,B.action_cancel]

theorem nativeOriginal_old_new_long (faithful : Function.Injective B.matrix) (t : ℝ) :
    B.forward t = B.longitudinal t := by
  apply faithful
  rw [B.forward_symbol]
  apply nativeOriginal_spinMap_ext
  intro i
  fin_cases i
  · change longSpin (Real.exp (t/2) : ℂ) (spinUnit 0) = B.matrix (B.longitudinal t) (spinUnit 0)
    rw [(longSpin_standard _).1]
    exact (B.diagonal t).choose_spec.1.symm
  · change longSpin (Real.exp (t/2) : ℂ) (spinUnit 1) = B.matrix (B.longitudinal t) (spinUnit 1)
    rw [(longSpin_standard _).2]
    exact (B.diagonal t).choose_spec.2.1.symm

theorem nativeOriginal_old_new_lab (hu : spinRay u 0 = 1)
    (faithful : Function.Injective B.matrix) (r : RestAxes B u) (t : ℝ) :
    R.act (B.labBoost hu t) = r.localAct R t := by
  rw [SpinKinematics.labBoost,← nativeOriginal_old_new_rotate hu faithful r,
    ← nativeOriginal_old_new_long faithful t]
  apply LinearMap.ext
  intro v
  simp only [RestAxes.localAct,PointLorentz.pull,map_mul,Module.End.mul_apply,
    LinearMap.comp_apply]

#print axioms XuGap.nativeOriginal_old_new_rotate
#print axioms XuGap.nativeOriginal_old_new_long
#print axioms XuGap.nativeOriginal_old_new_lab
end XuGap
