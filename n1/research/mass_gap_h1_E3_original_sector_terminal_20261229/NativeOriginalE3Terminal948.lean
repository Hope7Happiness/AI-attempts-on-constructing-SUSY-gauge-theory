import XuGap.RootGap

/-! Exact original E3 terminal connector. The same finite label family,
original spectral H/J and vacuum are retained; E1 owns its E^5 estimates,
E2 owns its StressSystem and locality. No extra gap premise. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1400000
variable {H ι Λ : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  (Z : ContinuumSector J Λ ι) (i : TripleIndex → ι)
  (hi : ∀ p, Z.fields.conjugate (i p) = i p)
  (loc : OperatorLocality Z.fields) (ward : WardLocality Z.fields)
  (stress : StressSystem Z.fields i)

def OriginalE1ComponentData : Prop :=
  ∀ p : TripleIndex, ∃ R : ℝ, 0 ≤ R ∧
      (∀ E : ℝ, 0 < E → E ≤ 1/8 → ‖Z.tensorFamily i p E‖ ≤ R*E^5) ∧
      StrictVacuum (Z.tensorFamily i p) Z.fields.vacuum ∧
      ∀ E, 0 < E → E ≤ 1/8 → ∀ n : ℕ,
        ‖Z.shell.innerCut (Z.tensorFamily i p) E n‖ ≤ R*E^5*(1/2:ℝ)^(3*n)

include hi loc ward in
/-- Finite common family at the same actual source satisfies the
strict little-o point norm, not just separately bounded components. -/
theorem nativeE3SmallTensor (e1 : OriginalE1ComponentData Z i) : Z.smallTensor i := by
  choose R hn b w t using e1
  exact Z.sector_lift loc ward i hi (fun p => ⟨1/8,R p,by norm_num,b p⟩) w

/-- One common bound for transfer split, using the actual spectrum's
shell_agrees and finite component sum, not a separate chosen cut. -/
theorem nativeE3CommonSplit (e1 : OriginalE1ComponentData Z i) :
    Z.transferSplit i (1/8) := by
  choose R hn b w t using e1
  refine Z.split_of_tail i Z.shell_agrees (C:=∑ p,R p) ?_
  intro p E he hu n
  refine (t p E he hu n).trans ?_
  have h : R p ≤ ∑ j,R j :=
    Finset.single_le_sum (f:=R) (fun j _=>hn j) (Finset.mem_univ p)
  gcongr

include hi loc ward stress in
/-- One positive threshold simultaneously removes the positive energy
projection, identifies the full low-energy projection with the original
vacuum, and controls the invariant mass support on that same J. -/
theorem nativeE3Terminal (e1 : OriginalE1ComponentData Z i) :
    ∃ d : ℝ, 0 < d ∧ J.HP d = 0 ∧
      LinearMap.range (J.cut d).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum:H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p=0 ∨ d^2≤p.1^2-‖p.2‖^2 := by
  exact Z.gap_of_split i stress hi (nativeE3SmallTensor Z i hi loc ward e1)
    (by norm_num : (0:ℝ)<1/8) (by norm_num) (nativeE3CommonSplit Z i e1)

#print axioms XuGap.nativeE3SmallTensor
#print axioms XuGap.nativeE3CommonSplit
#print axioms XuGap.nativeE3Terminal
end XuGap
