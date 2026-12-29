import D4Bridge.SquareAction
import D4Bridge.ParityRetract
import D4Bridge.CollisionSamples

/-! Projection on pairs equivariant under Lorentz transformations and parity. -/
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

def square (a : Module.End ℂ V) : Module.End ℂ (V ⊗[ℂ] V) := TensorProduct.map a a

theorem square_tmul (a : Module.End ℂ V) (x y : V) :
    square a (x ⊗ₜ[ℂ] y) = a x ⊗ₜ[ℂ] a y := TensorProduct.map_tmul _ _ _ _

def intertwines (p : Module.End ℂ (V ⊗[ℂ] V)) (a : Module.End ℂ V) : Prop :=
  ∀ z, square a (p z) = p (square a z)

theorem intertwines_comp {a b : Module.End ℂ V}
    (ha : intertwines p a) (hb : intertwines p b) : intertwines p (a.comp b) := by
  have e : square (a.comp b) = (square a).comp (square b) := by
    ext x y
    simp [square]
  intro z
  rw [e,LinearMap.comp_apply,LinearMap.comp_apply,hb,ha]

theorem spin_retraction (P : PointParity R)
    (hf : ∀ x, polyReading B (fun g => R.act g x))
    (hw : spinStable (pairAct R.act) W) (hs : ∀ x ∈ W, square P.sign x ∈ W) :
    ∃ p : Module.End ℂ (V ⊗[ℂ] V), fixesRange W p ∧
      (∀ g, intertwines p (R.act g)) ∧ intertwines p P.sign := by
  have h := pair_hull_top B (pairAct R.act) (pair_polynomial hf)
  obtain ⟨q,hq,he⟩ := stable_retract B h hw
  refine average_retract (σ := square P.sign) hq he ?_ ?_ hs
  · intro x
    induction x using TensorProduct.induction_on with
    | zero => simp
    | tmul v w => rw [square_tmul,square_tmul,P.invol,P.invol]
    | add v w a b => rw [map_add,map_add,a,b]
  · intro g x
    induction x using TensorProduct.induction_on with
    | zero => simp
    | tmul v w => rw [square_tmul,act_pair,act_pair,square_tmul,P.rotate,P.rotate]
    | add v w a b => rw [map_add,map_add,map_add,map_add,a,b]

#print axioms XuGap.NativeSchwartz.square
#print axioms XuGap.NativeSchwartz.square_tmul
#print axioms XuGap.NativeSchwartz.intertwines
#print axioms XuGap.NativeSchwartz.intertwines_comp
#print axioms XuGap.NativeSchwartz.spin_retraction
end XuGap.NativeSchwartz
