import XuGap.NativeOriginalB7PhysicalParts948
import D4Bridge.PhysicalRotationFlux
import XuGap.LeftCartan

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate Classical SchwartzMap FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947 NativeOriginalB7ShellQuotient947
set_option maxHeartbeats 1800000
set_option synthInstance.maxHeartbeats 250000
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} (F : PointMultiplet Z.fields.susy V τ)
    (A₀ : SiteData I V)
variable (s : ℕ → ℝ) (pos : ∀ n,0<s n)
local instance shapeAdd : AddCommGroup AnnularShape :=
  Submodule.addCommGroup (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance shapeMod : Module ℂ AnnularShape :=
  Submodule.module (R:=ℂ) (M:=SmoothFour) fixedAnnulus
local instance familyAdd : AddCommGroup (PhysicalShapeFamily s) :=
  Submodule.addCommGroup (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local instance familyMod : Module ℂ (PhysicalShapeFamily s) :=
  Submodule.module (R:=ℂ) (M:=ℕ → AnnularShape) (PhysicalShapeFamily s)
local notation "T" => physicalFamilyRotationTests s pos

theorem physicalFamily_matrix (i j : Fin 2) :
    (T).M i j = if i=j then leftEigen i else 0 := by
  fin_cases i <;> fin_cases j <;>
    norm_num [physicalFamilyRotationTests,physicalRotationTests,annularCartan,
      cartanPath,spinUnit,Pi.single_apply,leftEigen,entryWeight]

theorem physicalFamily_xi1_df (i j : Fin 2) (n : ℕ) :
    ((T).ξ₁ i ((T).df j)).val n = annularCartan.ξ₁ i (annularCartan.df j) := by
  have hz : (s n : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (pos n).ne'
  simp [RotationTests.ξ₁,physicalFamilyRotationTests,physicalRotationTests,
    familyEnd_read,familyCutoffJet,familySeed,map_smul,smul_smul,hz,
    Submodule.coe_add,Submodule.coe_smul,Pi.add_apply,Pi.smul_apply]

theorem physicalFamily_xi1_pf (i j : Fin 2) (n : ℕ) :
    ((T).ξ₁ i ((T).pf j)).val n = annularCartan.ξ₁ i (annularCartan.pf j) := by
  have hz : (s n : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (pos n).ne'
  simp [RotationTests.ξ₁,physicalFamilyRotationTests,physicalRotationTests,
    familyEnd_read,familyCutoffJet,familySeed,map_smul,smul_smul,hz,
    Submodule.coe_add,Submodule.coe_smul,Pi.add_apply,Pi.smul_apply]

theorem physicalFamily_xi2_df (i j : Fin 2) (n : ℕ) :
    ((T).ξ₂ i ((T).df j)).val n = annularCartan.ξ₂ i (annularCartan.df j) := by
  have hz : (s n : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (pos n).ne'
  simp [RotationTests.ξ₂,physicalFamilyRotationTests,physicalRotationTests,
    familyEnd_read,familyCutoffJet,familySeed,map_smul,smul_smul,hz,
    Submodule.coe_add,Submodule.coe_smul,Pi.add_apply,Pi.smul_apply]

theorem physicalFamily_xi2_pf (i j : Fin 2) (n : ℕ) :
    ((T).ξ₂ i ((T).pf j)).val n = annularCartan.ξ₂ i (annularCartan.pf j) := by
  have hz : (s n : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (pos n).ne'
  simp [RotationTests.ξ₂,physicalFamilyRotationTests,physicalRotationTests,
    familyEnd_read,familyCutoffJet,familySeed,map_smul,smul_smul,hz,
    Submodule.coe_add,Submodule.coe_smul,Pi.add_apply,Pi.smul_apply]

/-- The r factors in physical cutoff jets and the left velocity exactly
cancel. The old measured flux uses exactly the original FZ stress,
not a limit or a second normalization. -/
theorem nativePhysicalRead_flux (n : ℕ) (O : V) (k : I) :
    rawFluxRow F.fields T (nativePhysicalRead A₀ s) n O k 0 +
    rawFluxRow F.fields T (nativePhysicalRead A₀ s) n O k 1 =
      F.fields.flux annularCartan (annularMeasurement A₀ s O) n k := by
  simp only [rawFluxRow,nativePhysicalRead_apply,physicalFamily_xi1_df,physicalFamily_xi1_pf,
    physicalFamily_xi2_df,physicalFamily_xi2_pf,RotationFields.flux,RotationFields.fluxRow,
    LinearMap.add_apply, LinearMap.sub_apply,Pi.add_apply,Pi.sub_apply]

#print axioms XuGap.NativeSchwartz.physicalFamily_matrix
#print axioms XuGap.NativeSchwartz.physicalFamily_xi1_df
#print axioms XuGap.NativeSchwartz.physicalFamily_xi1_pf
#print axioms XuGap.NativeSchwartz.physicalFamily_xi2_df
#print axioms XuGap.NativeSchwartz.physicalFamily_xi2_pf
#print axioms XuGap.NativeSchwartz.nativePhysicalRead_flux
end XuGap.NativeSchwartz
