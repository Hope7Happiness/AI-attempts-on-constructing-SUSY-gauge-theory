import XuGap.NativeOriginalB7PrimitiveCompatibility947
import XuGap.NativeOriginalB7FirstTensor947
import XuGap.WilsonSlot
import XuGap.MeanTensor
noncomputable section
open Filter Topology
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}

variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
variable (Y : SpecialTensor R) (p₀ : ∀ i j, C.HasParity false (F.J i j))

theorem nativeOriginalFirstTensor_covariant :
    (nativeOriginalOldSpinMultiplet Y p₀).firstTensor (nativeOriginalFirstTensor (F:=F)) := by
  intro g x y z
  simp only [nativeOriginalFirstTensor_apply,nativeOriginalOldSpinMultiplet,map_smul,
    R.right,R.axial,SpinKinematics.row]

attribute [local instance] sphere_compact
variable {α : Type} {ρ : SphereLaw} {G : SphereFlows α}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [Fintype α] {A : AngleModes ρ G E}
    {I : Type} {P₀ : Separated I V} {L : I → ℝ → SpherePair V}
    {O : WilsonTable E V} {s : V}
variable {P : PointParity R} {W : PointRotation (F.rightHook.q (spinUnit 1))}
    {K : OrbitalLift A B}

def nativeOriginalMeanTensor (j : Fin O.n) :
    WeylPair →ₗ[ℂ] WeylPair →ₗ[ℂ] WeylPair →ₗ[ℂ] V :=
  let E_j := (O.op j (1,0)).flip s + O.op j (1,0) s
  LinearMap.mk₂ ℂ (fun x y => E_j.comp (nativeOriginalFirstTensor (F:=F) x y))
    (by intros; ext z; simp [map_add]) (by intros; ext z; simp [map_smul])
    (by intros; ext z; simp [map_add]) (by intros; ext z; simp [map_smul])

omit [MeasurableSpace Λ] [FiniteDimensional ℂ E] in
theorem nativeOriginalMeanTensor_apply (j : Fin O.n) (x y z : WeylPair) :
    nativeOriginalMeanTensor (F:=F) (O:=O) (s:=s) j x y z =
      O.both s (nativeOriginalFirstTensor (F:=F) x y z) (1,0) j := rfl

omit [FiniteDimensional ℂ E] in
theorem nativeOriginalMeanTensor_covariant (h₀ : WilsonAction P W K O)
    (hs : ∀ g, R.act g s = s) (j : Fin O.n) :
    (nativeOriginalOldSpinMultiplet Y p₀).firstTensor
      (nativeOriginalMeanTensor (F:=F) (O:=O) (s:=s) j) := by
  intro g x y z
  simp only [nativeOriginalMeanTensor_apply,WilsonTable.both,nativeOriginalOldSpinMultiplet,
    map_add,h₀.constant,hs]
  rw [show R.act g (nativeOriginalFirstTensor (F:=F) x y z) =
       nativeOriginalFirstTensor (F:=F) (B.matrix g x)
         (dottedMap (B.matrix g) y) (dottedMap (B.matrix g) z)
       from nativeOriginalFirstTensor_covariant Y p₀ g x y z]

def nativeOriginalMeanExpansion (d : OrderedOPE Y A O P₀ L s)
    (h₀ : WilsonAction P W K O) (hs : ∀ g, R.act g s = s) :
    MeanExpansion (nativeOriginalOldSpinMultiplet Y p₀) P₀ where
  n := O.n
  c := O.c
  fields := nativeOriginalMeanTensor (F:=F) (O:=O) (s:=s)
  tensor j := nativeOriginalMeanTensor_covariant Y p₀ h₀ hs j
  test y i := (d.component (conj y) i).word.test ()
  rem y i l := by
    have h := (d.component (conj y) i).word.rem () l
    simpa [OrderedOPE.component,WilsonTable.weak.insertion,TestExpansion.word,
      nativeOriginalMeanTensor_apply,nativeOriginalFirstTensor_basis] using h

#print axioms XuGap.nativeOriginalFirstTensor_covariant
#print axioms XuGap.nativeOriginalMeanTensor_apply
#print axioms XuGap.nativeOriginalMeanTensor_covariant
#print axioms XuGap.nativeOriginalMeanExpansion
end XuGap
