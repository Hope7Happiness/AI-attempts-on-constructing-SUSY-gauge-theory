import D4Bridge.ProjectedSlots
import XuGap.CartesianSlot
import D4Bridge.ProfileCollision

/-! Keeping all collision coefficients on arbitrary spatial displacements and preserving the specified finite part. -/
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

theorem projected_value {x y : V} (h : agreesAt O A p x y) (a : ℂ × E) (t : ℝ) :
    ((projectedSlots O A p).extend A.read).value x y a t = O.value x y a t := by
  apply Finset.sum_congr rfl
  intro j _
  rw [h]
  rfl

theorem projected_axes {ξ : Momentum → V} {x : V} (e : AxisExpansion ξ)
    (h : onAxes (agreesAt O A p) ξ x) (w : Momentum) :
    onBoth (agreesAt O A p) (ξ w) x := by
  rw [e w]
  constructor
  · intro j a
    simp only [map_sum,map_smul,LinearMap.sum_apply,LinearMap.smul_apply]
    exact Finset.sum_congr rfl fun i _ => congrArg (fun z => (w i:ℂ) • z) ((h i).1 j a)
  · intro j a
    simp only [map_sum,map_smul]
    exact Finset.sum_congr rfl fun i _ => congrArg (fun z => (w i:ℂ) • z) ((h i).2 j a)

theorem projected_collision (h : agreesAt O A p s s) (c : FinitePart) :
    ((projectedSlots O A p).extend A.read).collision c s = O.collision c s := by
  apply Finset.sum_congr rfl
  intro j _
  rw [h]
  rfl

def projected_identity {c : FinitePart} {l : V} (h : agreesAt O A p s s)
    (X : WilsonIdentity R O c s l) :
    WilsonIdentity R ((projectedSlots O A p).extend A.read) c s l where
  source := X.source
  scalar := X.scalar
  unit := X.unit
  Y := X.Y
  relation := by rw [projected_collision h]; exact X.relation
  nonzero := X.nonzero

#print axioms XuGap.NativeSchwartz.projected_value
#print axioms XuGap.NativeSchwartz.projected_axes
#print axioms XuGap.NativeSchwartz.projected_collision
#print axioms XuGap.NativeSchwartz.projected_identity
end XuGap.NativeSchwartz
