import XuGap.RawStress
import D4Bridge.CurrentReality
import D4Bridge.EvenStress

noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeSchwartz
variable {V τ H Λ ι : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}

theorem nativeE1_relativeCoefficient : realStarCoeff 2 = -(3/8:ℝ) := by
  norm_num [realStarCoeff]

theorem nativeE1_rawCartesian (i j k : HookIdx) :
    cartesian (F.rawTensor (fzStress F 2) 2 Complex.I) i j k =
      F.axisEnd i (readTwo (fzStress F 2) j k) - (3/8:ℂ) • F.axisEnd k (F.lowerStar i j) := by
  rw [F.raw_cartesian (fzStress F 2) 2 (Or.inl rfl),nativeE1_relativeCoefficient]
  simp [sub_eq_add_neg,neg_smul]

theorem nativeE1_projectedField (p : TripleIndex) :
    stressReading F 2 Complex.I p =
      cartesian (hookProject (F.rightHook.stress (fzStress F 2) +
        (-3/8:ℂ) • hookStar Complex.I (hookExterior F.rightHook.axial)))
        p.1 p.2.1 p.2.2 := by
  unfold stressReading PointMultiplet.tensor
  rw [F.raw_split (fzStress F 2) 2 (Or.inl rfl),nativeE1_relativeCoefficient]
  norm_num

variable {M : V →ₛₗ[starRingEnd ℂ] V}
theorem nativeE1_fieldReal (h : FieldDagger F M) (p : TripleIndex) :
    M (stressReading F 2 Complex.I p) = stressReading F 2 Complex.I p :=
  h.tensor (fz_dagger h 2) (Or.inl rfl) 2 p.1 p.2.1 p.2.2

theorem nativeE1_mixedComponents (h : FieldDagger F M) (b : Fin 2) (z : WeylPair) :
    F.Q b (F.rightHook.currentCurl z) =
      (2*Complex.I:ℂ) • hookRead (F.tensor (fzStress F 2) 2 Complex.I) b z ∧
    F.bar b (F.leftHook.currentCurl z) =
      -(2*Complex.I:ℂ) • hookRead (hookFlip (F.tensor (fzStress F 2) 2 Complex.I)) b z := by
  have hs := h.both (fz_dagger h 2) (κ:=2) (by norm_num)
    (fz_identity F (κ:=2) (by norm_num))
  simpa [mul_comm] using hs.components (l:=Complex.I) (Or.inl rfl) b z

#print axioms XuGap.NativeSchwartz.nativeE1_relativeCoefficient
#print axioms XuGap.NativeSchwartz.nativeE1_rawCartesian
#print axioms XuGap.NativeSchwartz.nativeE1_projectedField
#print axioms XuGap.NativeSchwartz.nativeE1_fieldReal
#print axioms XuGap.NativeSchwartz.nativeE1_mixedComponents
end XuGap.NativeSchwartz
