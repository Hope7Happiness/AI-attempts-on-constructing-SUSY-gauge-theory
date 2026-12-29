import XuGap.NativeOriginalB7CovariantCoordinates947
import XuGap.WindowAction
import XuGap.KernelUniqueness

/-! The original finite compact coefficient has exact sphere/real-plane and
mean Cartan identities on complete tensor-copy coordinates. The entire
field-space covariance follows without projecting or modifying any array;
the measured window itself descends the three original actions. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite
variable {V τ H Λ ι : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    {C:MultipletChart Z F} [MeasurableSpace Λ]
    {B:SpinKinematics Z.action} {R:PointLorentz C B}
    (P:PointParity R) (Rot:PointRotation (F.rightHook.q (spinUnit 1)))
    {tb:TensorBasis V} {d q k:ℕ} (W:TensorWindow tb q)
    (law:TensorLaw P tb) (hRot:Rot.act=tb.axis diagonalRate)
    (K:OrbitalLift (cartesianModes d) B)
    (out:Fin k→V) (z:NativeCanonicalCoordinates d q k)
local notation "E" => W.action law hRot
local notation "T" => nativeCanonicalSlotTensor out z

def originalK20SlotMode944 (a b : SlotSpace q) : ModeInput d →ₗ[ℂ] V :=
  ((T).flip a).flip b

theorem originalK20SlotMode944_apply (a b:SlotSpace q) (p:ModeInput d) :
    originalK20SlotMode944 out z a b p = T p a b := rfl

theorem originalK20WindowCovariance944
    (hGrade:∀ ω:UnitSphere₃,∀ a b:SlotSpace q,
      P.sign (T (sphereInput d ω) a b)=T (sphereInput d ω) ((E).sign a) ((E).sign b))
    (hTurn:∀ g:Λ,∀ ω:UnitSphere₃,∀ a b:SlotSpace q,
      R.act g (T (sphereInput d ω) a b)=
        T (modeLift (K.T g) (sphereInput d ω)) ((E).rep g a) ((E).rep g b))
    (hCartan:∀ a b:SlotSpace q,
      Rot.act (T (1,0) a b)=T (1,0) ((E).left a) b+T (1,0) a ((E).left b)) :
    z∈nativeCovariantCoordinates P Rot K out W.read := by
  refine ⟨fun p a b=>?_,fun g p a b=>?_,fun a b=>?_⟩
  · change P.sign (T p (W.read a) (W.read b)) =
      T p (W.read (P.sign a)) (W.read (P.sign b))
    have h : P.sign.comp (originalK20SlotMode944 out z (W.read a) (W.read b)) =
      originalK20SlotMode944 out z ((E).sign (W.read a)) ((E).sign (W.read b)) := by
      apply sphereInput_ext
      intro ω
      exact hGrade ω (W.read a) (W.read b)
    have e := LinearMap.congr_fun h p
    have ea : W.read (P.sign a) = (E).sign (W.read a) := (E).parity a
    have eb : W.read (P.sign b) = (E).sign (W.read b) := (E).parity b
    rw [ea,eb]
    exact e
  · change R.act g (T p (W.read a) (W.read b)) =
      T (modeLift (K.T g) p) (W.read (R.act g a)) (W.read (R.act g b))
    have h : (R.act g).comp (originalK20SlotMode944 out z (W.read a) (W.read b)) =
      (originalK20SlotMode944 out z ((E).rep g (W.read a)) ((E).rep g (W.read b))).comp (modeLift (K.T g)) := by
      apply sphereInput_ext
      intro ω
      exact hTurn g ω (W.read a) (W.read b)
    have e := LinearMap.congr_fun h p
    have ea : W.read (R.act g a) = (E).rep g (W.read a) := (E).group g a
    have eb : W.read (R.act g b) = (E).rep g (W.read b) := (E).group g b
    rw [ea,eb]
    exact e
  · change Rot.act (T (1,0) (W.read a) (W.read b)) =
      T (1,0) (W.read (Rot.act a)) (W.read b)+ T (1,0) (W.read a) (W.read (Rot.act b))
    have ea : W.read (Rot.act a) = (E).left (W.read a) := (E).cartan a
    have eb : W.read (Rot.act b) = (E).left (W.read b) := (E).cartan b
    rw [ea,eb]
    exact hCartan (W.read a) (W.read b)

#print axioms XuGap.originalK20WindowCovariance944
end XuGap
