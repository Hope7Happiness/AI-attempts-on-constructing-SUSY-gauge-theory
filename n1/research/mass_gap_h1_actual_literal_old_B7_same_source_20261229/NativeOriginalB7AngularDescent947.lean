import XuGap.NativeOriginalB7Collision947
import XuGap.NativeOriginalB7BoostCompatibility947
import XuGap.AngularColumn
noncomputable section
open Filter Topology
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (Y : SpecialTensor R)
    (p₀ : ∀ i j, C.HasParity false (F.J i j))
variable {u : WeylPair} (hu : spinRay u 0 = 1)

theorem nativeOriginalB7_rotation_q :
    ((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu).q =
      F.rightHook.q (oppositeColumn u) := by
  rw [((nativeOriginalOldSpinMultiplet Y p₀).rotation_slot hu).charge,
    nativeOriginal_spinPartner_opposite]

theorem nativeOriginalB7_rotation_p (i : Fin 2) :
    ((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu).p i =
      F.rightHook.p i (conj u) :=
  ((nativeOriginalOldSpinMultiplet Y p₀).rotation_slot hu).axis i

theorem nativeOriginalB7_rotation_along :
    ((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu).along u =
      F.nullD u := by
  apply LinearMap.ext
  intro v
  rw [((nativeOriginalOldSpinMultiplet Y p₀).rotation_slot hu).translation,F.null_translation]

variable {E₁ E₂ I : Type}
    [NormedAddCommGroup E₁] [InnerProductSpace ℂ E₁] [FiniteDimensional ℂ E₁]
    [NormedAddCommGroup E₂] [InnerProductSpace ℂ E₂] [FiniteDimensional ℂ E₂]
    {Δ : AngularExpansion UnitSphere₃ E₁ E₂} {P₀ : Separated I V}
    {S : DottedSpin V WeylPair} {K : UnitGradient Δ S P₀ (H →L[ℂ] H)}
    {L : FinitePart} {one : V} {v : ℂ}
    (a : CommonCollision (nativeOriginalOldSpinMultiplet Y p₀) K L one v)

def nativeOriginalB7MeanDescent (m : MeanWard F u a.Φ)
    (same : ∀ i, (a.U.word (conj u) i).test () = (m.U i).test ()) :
    MeanDescent a hu where
  Q := m.Q
  T := m.T
  moveQ j x := by rw [nativeOriginalB7_rotation_q Y p₀ hu]; exact m.charge j x
  moveP i j x := by rw [nativeOriginalB7_rotation_p Y p₀ hu i]; exact m.momentum i j x
  first i j := by
    change (a.U.word (conj u) i).test () (m.Q j) =ᶠ[atTop] a.Φ.test () (m.T i j)
    rw [same i]
    exact m.separated i j

def nativeOriginalB7AngularMotion
    (m : AngularMotion Δ K.N (conj u) (F.nullD u) (F.rightHook.q (oppositeColumn u))) :
    AngularMotion Δ K.N (conj u)
      (((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu).along u)
      ((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu).q where
  U := m.U
  M := m.M
  T := m.T
  Q := m.Q
  hp i v := by rw [nativeOriginalB7_rotation_along Y p₀ hu]; exact m.hp i v
  hq i v := by rw [nativeOriginalB7_rotation_q Y p₀ hu]; exact m.hq i v
  motion := m.motion

#print axioms XuGap.nativeOriginalB7_rotation_q
#print axioms XuGap.nativeOriginalB7_rotation_p
#print axioms XuGap.nativeOriginalB7_rotation_along
#print axioms XuGap.nativeOriginalB7MeanDescent
#print axioms XuGap.nativeOriginalB7AngularMotion
end XuGap
