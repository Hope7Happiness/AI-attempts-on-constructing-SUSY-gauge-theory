import D4Bridge.CollisionRetract
import XuGap.SlotTable

/-! Project each Wilson coefficient on ordered pairs before restricting to the selected finite window. -/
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
variable {m : ℕ} {A : TensorWindow B₀ m}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {O : WilsonTable E V} {s : V}

def jointCoefficient (O : WilsonTable E V) (j : Fin O.n) (a : ℂ × E) :
    V ⊗[ℂ] V →ₗ[ℂ] V := TensorProduct.uncurry ℂ V V V (O.op j a)

def projectedSlots (O : WilsonTable E V) (A : TensorWindow B₀ m)
    (p : Module.End ℂ (V ⊗[ℂ] V)) : SlotTable E V m where
  n := O.n
  c := O.c
  op j :=
    { toFun a := TensorProduct.curry
        ((jointCoefficient O j a).comp (p.comp (TensorProduct.map A.restore A.restore)))
      map_add' x y := by
        ext v w
        simp only [jointCoefficient,TensorProduct.curry_apply,LinearMap.comp_apply,
          map_add,LinearMap.add_apply]
      map_smul' c x := by
        ext v w
        simp only [jointCoefficient,TensorProduct.curry_apply,LinearMap.comp_apply,
          map_smul,LinearMap.smul_apply,RingHom.id_apply] }

def jointSum (O : WilsonTable E V) (a : ℂ × E) (t : ℝ) : V ⊗[ℂ] V →ₗ[ℂ] V :=
  ∑ j, O.c j t • jointCoefficient O j a

theorem joint_tmul (O : WilsonTable E V) (a : ℂ × E) (t : ℝ) (x y : V) :
    jointSum O a t (x ⊗ₜ[ℂ] y) = O.value x y a t := by
  simp only [jointSum,jointCoefficient,LinearMap.sum_apply,LinearMap.smul_apply,
    TensorProduct.uncurry_apply,WilsonTable.value]

theorem projected_eval (O : WilsonTable E V) (A : TensorWindow B₀ m)
    (p : Module.End ℂ (V ⊗[ℂ] V)) (j : Fin O.n) (a : ℂ × E) (x y : SlotSpace m) :
    (projectedSlots O A p).op j a x y =
      jointCoefficient O j a (p (A.restore x ⊗ₜ[ℂ] A.restore y)) := by
  simp only [projectedSlots,LinearMap.coe_mk,AddHom.coe_mk,TensorProduct.curry_apply,LinearMap.comp_apply,TensorProduct.map_tmul]

def agreesAt (O : WilsonTable E V) (A : TensorWindow B₀ m)
    (p : Module.End ℂ (V ⊗[ℂ] V)) (x y : V) : Prop :=
  ∀ (j : Fin O.n) (a : ℂ × E), ((projectedSlots O A p).extend A.read).op j a x y = O.op j a x y

theorem projected_list (O : WilsonTable E V) (hw : A.contains Y s)
    (hp : fixesRange (collisionDomain P Y s) p) :
    CollisionList Y s (fun _ => agreesAt O A p) := by
  have h (b : Bool) (x y : V) (hxy : requiredPair Y s b x y) : agreesAt O A p x y := by
    obtain ⟨hx,hy⟩ := hxy _ hw
    intro j a
    rw [SlotTable.extend_apply,projected_eval,show A.restore (A.read x) = x from hx,
      show A.restore (A.read y) = y from hy,hp.2 _ (required_domain P hxy)]
    exact TensorProduct.uncurry_apply _ _ _
  exact (pair_required Y s).map h

#print axioms XuGap.NativeSchwartz.jointCoefficient
#print axioms XuGap.NativeSchwartz.projectedSlots
#print axioms XuGap.NativeSchwartz.jointSum
#print axioms XuGap.NativeSchwartz.joint_tmul
#print axioms XuGap.NativeSchwartz.projected_eval
#print axioms XuGap.NativeSchwartz.agreesAt
#print axioms XuGap.NativeSchwartz.projected_list
end XuGap.NativeSchwartz
