import XuGap.NativeOriginalB7MeanTensor947
import XuGap.SphereGradient
import XuGap.CommonCollision
noncomputable section
open Filter Topology
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable {E₁ E₂ I : Type}
    [NormedAddCommGroup E₁] [InnerProductSpace ℂ E₁] [FiniteDimensional ℂ E₁]
    [NormedAddCommGroup E₂] [InnerProductSpace ℂ E₂] [FiniteDimensional ℂ E₂]
    {Δ : AngularExpansion UnitSphere₃ E₁ E₂} {P₀ : Separated I V}
    {s one : V} {x : Spatial}
variable (G : GradientOPE C s x P₀ E₂)
    (S : DottedSpin V WeylPair) (v : V) (ω : UnitSphere₃)

/-- Retain the very same angular/radial rows and matrix action. The
original B1 spin system and primitive are selected once before u. -/
def nativeOriginalB7Gradient :
    UnitGradient Δ S P₀ (H →L[ℂ] H) where
  w := ω
  v := v
  i := C.onCut 1
  N := G.N
  L := G.matrix
  hL := G.test
  ray := G.ray
  lin := G.lin
  hlin := G.hlin

variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (Y : SpecialTensor R)
    (p₀ : ∀ i j, C.HasParity false (F.J i j))
variable {L : FinitePart} {Φ : AngularWord P₀ Unit}
    (root : ScalarRoot C s one L S Φ)

def nativeOriginalB7Collision
    (U : MeanExpansion (nativeOriginalOldSpinMultiplet Y p₀) P₀)
    (hD : DottedDecomposition (nativeOriginalOldSpinMultiplet Y p₀) S root.Y) :
    CommonCollision (nativeOriginalOldSpinMultiplet Y p₀)
      (nativeOriginalB7Gradient (Δ:=Δ) G S root.Y ω) L one (C.mean s) where
  Φ := Φ
  U := U
  decomposition := hD
  scalar j := by
    have h := congrArg (P₀.eval j) root.relation
    simp only [map_sub,map_smul,smul_eq_mul,← Φ.test_part] at h
    exact h
  target := by
    change S.target (S.q root.Y) = S.q root.Y
    rw [← root.relation]
    exact root.target

#print axioms XuGap.nativeOriginalB7Gradient
#print axioms XuGap.nativeOriginalB7Collision
end XuGap
