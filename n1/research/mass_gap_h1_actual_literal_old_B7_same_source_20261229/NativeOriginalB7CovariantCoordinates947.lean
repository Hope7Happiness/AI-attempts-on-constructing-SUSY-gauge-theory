import XuGap.OriginalCanonicalCoefficientTable851
import XuGap.WilsonAction

/-! Regroup the literal full coordinate array into a single invariant
finite coefficient basis before taking any finite parts. In particular,
an individual coordinate monomial need not be covariant. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite
variable {V : Type} [AddCommGroup V] [Module ℂ V]
variable {d q k : ℕ}

abbrev NativeCanonicalCoordinates (d q k : ℕ) := OriginalCoeffIndex d q k → ℂ

def nativeCanonicalSlotTensor (out : Fin k → V) :
    NativeCanonicalCoordinates d q k →ₗ[ℂ] (ModeInput d →ₗ[ℂ] SlotPairing q V) where
  toFun z := ∑ j : OriginalCoeffIndex d q k, z j •
    (monomialReader j.1).smulRight (originalCoeffPair j.2.1 j.2.2.1 (out j.2.2.2))
  map_add' x y := by simp [Pi.add_apply,add_smul,Finset.sum_add_distrib]
  map_smul' c x := by simp [Pi.smul_apply,smul_smul,Finset.smul_sum]

theorem nativeCanonicalSlotTensor_read (out : Fin k → V)
    (c : OriginalCoeffIndex d q k → ℝ → ℂ) (w : V →ₗ[ℂ] SlotSpace q)
    (p : ModeInput d) (a b : V) (t : ℝ) :
    (nativeCanonicalSlotTensor out (fun j => c j t) p) (w a) (w b) =
      ((originalCoefficientTable out c).extend w).value a b p t := by
  unfold WilsonTable.value
  simp only [nativeCanonicalSlotTensor,LinearMap.coe_mk,AddHom.coe_mk,LinearMap.sum_apply,
    LinearMap.smul_apply,originalCoefficientTable,SlotTable.extend_apply]
  exact ((originalCoeffRow d q k).sum_comp (fun j : OriginalCoeffIndex d q k =>
    c j t • ((monomialReader j.1).smulRight
      (originalCoeffPair j.2.1 j.2.2.1 (out j.2.2.2))) p (w a) (w b))).symm

section Symmetry
variable {τ H Λ ι : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F} [MeasurableSpace Λ]
    {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R) (W : PointRotation (F.rightHook.q (spinUnit 1)))
    (K : OrbitalLift (cartesianModes d) B)
    (out : Fin k → V) (w : V →ₗ[ℂ] SlotSpace q)

def nativeCanonicalTensorRead (p : ModeInput d) (a b : V) :
    NativeCanonicalCoordinates d q k →ₗ[ℂ] V where
  toFun z := nativeCanonicalSlotTensor out z p (w a) (w b)
  map_add' x y := by simp
  map_smul' c z := by simp

def nativeCovariantCoordinates : Submodule ℂ (NativeCanonicalCoordinates d q k) where
  carrier := {z |
    (∀ p a b, P.sign (nativeCanonicalTensorRead out w p a b z) =
      nativeCanonicalTensorRead out w p (P.sign a) (P.sign b) z) ∧
    (∀ g p a b, R.act g (nativeCanonicalTensorRead out w p a b z) =
      nativeCanonicalTensorRead out w (modeLift (K.T g) p) (R.act g a) (R.act g b) z) ∧
    (∀ a b, W.act (nativeCanonicalTensorRead out w (1,0) a b z) =
      nativeCanonicalTensorRead out w (1,0) (W.act a) b z +
      nativeCanonicalTensorRead out w (1,0) a (W.act b) z)}
  zero_mem' := by simp
  add_mem' := by
    intro x y hx hy
    obtain ⟨hxg,hxr,hxc⟩ := hx
    obtain ⟨hyg,hyr,hyc⟩ := hy
    exact ⟨fun p a b => by simp [hxg,hyg],fun g p a b => by simp [hxr,hyr],
      fun a b => by simp only [map_add,hxc,hyc]; abel⟩
  smul_mem' := by
    intro c z hz
    obtain ⟨hg,hr,hc⟩ := hz
    exact ⟨fun p a b => by simp [hg],fun g p a b => by simp [hr],
      fun a b => by simp [hc,smul_add]⟩

end Symmetry

#print axioms XuGap.nativeCanonicalSlotTensor_read
#print axioms XuGap.nativeCanonicalTensorRead
#print axioms XuGap.nativeCovariantCoordinates
end XuGap
