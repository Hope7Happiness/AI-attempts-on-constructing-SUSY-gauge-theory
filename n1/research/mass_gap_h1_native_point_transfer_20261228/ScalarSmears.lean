import D4Bridge.ChiralSmears
import XuGap.ScalarSource
import XuGap.WeightVacuum
import XuGap.PointProbe

/-! The chart scalar is chiral for complex compact smears. Normalized real bumps read its actual mean. -/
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

theorem scalar_closed (a : ScalarSource C s l) (f : SpaceTest) (hf : HasCompactSupport ⇑f) :
    rightClosed Z (Z.fields.smear (C.label false s) f) := by
  intro i x
  have h (t : τ) : Z.fields.susy.bar i * (F.fz t).scalar =
      (F.fz t).scalar * Z.fields.susy.bar i := sub_eq_zero.mp ((F.fz t).chiral i)
  have hc (t : τ) : Z.fields.susy.bar i ((F.fz t).scalar x) =
      (F.fz t).scalar (Z.fields.susy.bar i x) := DFunLike.congr_fun (h t) x
  rw [← C.sample f hf false s,a.smears,a.smears]
  simp only [LinearMap.add_apply,LinearMap.smul_apply,map_add,map_smul,hc]

theorem scalar_smear_mean (a : ScalarSource C s l) (b : ContDiffBump (0:Momentum)) :
    ⟪Z.fields.vacuum,(Z.fields.smear (C.label false s) (spacetimeBump b)).act
      Z.fields.vacuum⟫_ℂ = C.mean s := by
  have hv (x : Momentum) : (Z.fields.form (C.label false s)).read x Z.fields.vacuum
      Z.fields.vacuum = C.mean s := by
    have h := Z.translate (C.label false s) 0 x Z.fields.vacuum Z.fields.vacuum
    rw [zero_add,Z.core_vacuum] at h
    exact h.trans (C.even_entry a.scalar.1 _ _).symm
  refine (Z.fields.sample _ _ (spacetimeBump_compact b) _ _).trans ?_
  simp only [hv]
  rw [integral_mul_const]
  change (∫ x, (b.normed volume x : ℂ)) * C.mean s = _
  rw [integral_complex_ofReal,b.integral_normed,Complex.ofReal_one,one_mul]

#print axioms XuGap.NativeSchwartz.scalar_closed
#print axioms XuGap.NativeSchwartz.scalar_smear_mean
end XuGap.NativeSchwartz
