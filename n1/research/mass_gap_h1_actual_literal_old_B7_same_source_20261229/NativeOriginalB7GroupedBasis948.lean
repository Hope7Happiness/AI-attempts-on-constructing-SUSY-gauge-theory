import XuGap.NativeOriginalB7CovariantCoordinates947

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite
variable {V τ H Λ ι : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F} [MeasurableSpace Λ]
    {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R) (W : PointRotation (F.rightHook.q (spinUnit 1)))
    {d q k : ℕ} (K : OrbitalLift (cartesianModes d) B)
    (out : Fin k → V) (w : V →ₗ[ℂ] SlotSpace q)
    (c : OriginalCoeffIndex d q k → ℝ → ℂ)
    (hCov : ∀ t, (fun j => c j t) ∈ nativeCovariantCoordinates P W K out w)

local notation "M" => nativeCovariantCoordinates P W K out w
local notation "b" => Module.finBasis ℂ M

def nativeGroupedCoefficientTable : SlotTable (AngularHilbert d) V q where
  n := Module.finrank ℂ M
  c i t := (b).repr ⟨fun j => c j t, hCov t⟩ i
  op i := nativeCanonicalSlotTensor out (b i).val

theorem nativeGroupedCoefficientTable_value (p : ModeInput d) (a b₀ : V) (t : ℝ) :
    ((nativeGroupedCoefficientTable P W K out w c hCov).extend w).value a b₀ p t =
      ((originalCoefficientTable out c).extend w).value a b₀ p t := by
  rw [← nativeCanonicalSlotTensor_read]
  have hb := congrArg (fun x : M => nativeCanonicalTensorRead out w p a b₀ x.val)
    ((b).sum_repr (⟨fun j => c j t, hCov t⟩ : M))
  simpa only [nativeGroupedCoefficientTable, WilsonTable.value, SlotTable.extend_apply,
    nativeCanonicalTensorRead, Submodule.coe_sum, Submodule.coe_smul,
    map_sum,map_smul, LinearMap.coe_mk, AddHom.coe_mk] using hb

theorem nativeGroupedCoefficientTable_action :
    WilsonAction P W K ((nativeGroupedCoefficientTable P W K out w c hCov).extend w) := by
  constructor
  · intro j
    exact (b j).property.1
  · intro g j
    exact (b j).property.2.1 g
  · intro j
    exact (b j).property.2.2

theorem nativeGroupedCoefficientTable_continuous
    (hc : ∀ j, Continuous (c j))
    (i : Fin (nativeGroupedCoefficientTable P W K out w c hCov).n) :
    Continuous ((nativeGroupedCoefficientTable P W K out w c hCov).c i) := by
  have hz : Continuous (fun t : ℝ => (⟨fun j => c j t, hCov t⟩ : M)) :=
    (continuous_pi hc).subtype_mk _
  change Continuous (fun t : ℝ => (b).repr (⟨fun j => c j t,hCov t⟩ : M) i)
  let L : M →ₗ[ℂ] ℂ := (b).coord i
  exact L.continuous_of_finiteDimensional.comp hz

#print axioms XuGap.nativeGroupedCoefficientTable_continuous
#print axioms XuGap.nativeGroupedCoefficientTable_value
#print axioms XuGap.nativeGroupedCoefficientTable_action
end XuGap
