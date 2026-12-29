import D4Bridge.ScalarSmears
import D4Bridge.CoreObservation

/-! Vacuum factorization for each actual ordered product, including every finite regularization at distinct sites. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

theorem scalar_pair_mean (a : ScalarSource C s l) (x y : Spatial) (b b' : ContDiffBump (0:Momentum)) :
    let X := (Z.fields.smear (C.label false s) (spacetimeBump b)).placed physicalUnit x
    let Y := (Z.fields.smear (C.label false s) (spacetimeBump b')).placed physicalUnit y
    ⟪Z.fields.vacuum,X.act (Y.act Z.fields.vacuum)⟫_ℂ = (C.mean s)^2 := by
  have h := ((scalar_closed a _ (spacetimeBump_compact b)).placed physicalUnit x).factor
    ((scalar_closed a _ (spacetimeBump_compact b')).placed physicalUnit y)
  rw [placed_mean,placed_mean,scalar_smear_mean a,scalar_smear_mean a,← sq] at h
  exact h

theorem scalar_observation (a : ScalarSource C s l) {x y : Spatial} (h : x ≠ y) (j : ℕ) :
    coreObservation C x y false false s s Z.fields.vacuum Z.fields.vacuum j = (C.mean s)^2 := by
  have hxy := norm_pos_iff.mpr (sub_ne_zero.mpr (Ne.symm h))
  rw [coreObservation,dif_pos hxy]
  exact scalar_pair_mean a x y _ _

#print axioms XuGap.NativeSchwartz.scalar_pair_mean
#print axioms XuGap.NativeSchwartz.scalar_observation
end XuGap.NativeSchwartz
