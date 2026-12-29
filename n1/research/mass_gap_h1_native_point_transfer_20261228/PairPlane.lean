import D4Bridge.SquareRetract
import XuGap.WickField
import XuGap.HarmonicPath

/-! Entire extension of the diagonal action on ordered pairs, tested only by algebraic functionals. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped InnerProductSpace ComplexConjugate ENNReal Classical


variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {B₀ : TensorBasis V} {R : PointLorentz C B}
    {P : PointParity R} {Y : SpecialTensor R}
open scoped TensorProduct
variable {W : Submodule ℂ (V ⊗[ℂ] V)} {p : Module.End ℂ (V ⊗[ℂ] V)}

theorem square_entire (K : TensorBasis V) (w : K.L.indices → ℂ)
    (v : V ⊗[ℂ] V) (f : V ⊗[ℂ] V →ₗ[ℂ] ℂ) :
    Differentiable ℂ (fun z => f (square (K.angle w z) v)) := by
  induction v using TensorProduct.induction_on with
  | zero => simp
  | add x y hx hy =>
    simp only [map_add]
    exact hx.add hy
  | tmul x y =>
    rw [← K.decompose x,← K.decompose y]
    simp only [square_tmul,map_sum,map_smul,K.angle_basis,TensorProduct.sum_tmul,
      TensorProduct.tmul_sum,TensorProduct.smul_tmul_smul,smul_eq_mul]
    refine Differentiable.sum fun i _ => Differentiable.sum fun j _ => ?_
    fun_prop

theorem plane_intertwines (D : TensorLaw P B₀)
    (h : ∀ g, intertwines p (R.act g)) (z : ℂ) :
    intertwines p (B₀.angle B₀.planeLevel z) := by
  intro v
  apply sub_eq_zero.mp
  apply (Module.forall_dual_apply_eq_zero_iff ℂ _).mp
  intro f
  rw [map_sub,sub_eq_zero]
  have k := square_entire B₀ B₀.planeLevel (p v) f
  have l := square_entire B₀ B₀.planeLevel v (f.comp p)
  have e := entire_real_axis (k.comp (differentiable_id'.mul_const Complex.I))
    (l.comp (differentiable_id'.mul_const Complex.I)) (fun t => by
      simp only [Function.comp_apply,LinearMap.comp_apply,D.plane_end,PointLorentz.pull]
      rw [h])
  have r := congrFun e (z / Complex.I)
  simpa only [Function.comp_apply,LinearMap.comp_apply,div_mul_cancel₀ _ Complex.I_ne_zero] using r

#print axioms XuGap.NativeSchwartz.square_entire
#print axioms XuGap.NativeSchwartz.plane_intertwines
end XuGap.NativeSchwartz
