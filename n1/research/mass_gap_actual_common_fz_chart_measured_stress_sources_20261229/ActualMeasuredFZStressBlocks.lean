import D4Bridge.SpinNormalization
import XuGap.MultipletChart
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ContDiff
namespace XuGap.NativeSchwartz
variable {V τ:Type} [AddCommGroup V] [Module ℂ V]
  {H:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {L ι:Type} [Group L] [TopologicalSpace L] {J:JointSpectrum H}
  {Z:ContinuumSector J L ι} {F:PointMultiplet Z.fields.susy V τ}
  (U:SpinStress V) {κ:ℝ}

/-- All three original normalized blocks are required. The equal-dotted
polarized StressIdentity alone leaves the scalar trace invisible. -/
theorem actualFzStress_from_fullOriginalBlocks (hk:κ≠0)
    (sym:∀ x y,U x y=U y x)
    (pp:∀ i k,(Complex.I*κ:ℂ)•U (i,0) (k,0)=F.fields.Tpp i k)
    (pm:∀ i k,(Complex.I*κ:ℂ)•U (i,0) (k,1)=F.fields.Tpm i k)
    (mm:∀ i k,(Complex.I*κ:ℂ)•U (i,1) (k,1)=F.fields.Tmm i k):
    fzStress F κ=U:=by
  have hκ:(Complex.I*κ:ℂ)≠0:=mul_ne_zero Complex.I_ne_zero (by exact_mod_cast hk)
  have hpp(i k:Fin 2):fzStress F κ (i,0) (k,0)=U (i,0) (k,0):=by
    apply smul_right_injective V hκ
    change (Complex.I*κ:ℂ) • fzStress F κ (i,0) (k,0) =
      (Complex.I*κ:ℂ) • U (i,0) (k,0)
    have h₁ : (Complex.I*κ:ℂ) • fzStress F κ (i,0) (k,0)=F.fields.Tpp i k:=
      current_pp F hk i k
    exact h₁.trans (pp i k).symm
  have hpm(i k:Fin 2):fzStress F κ (i,0) (k,1)=U (i,0) (k,1):=by
    apply smul_right_injective V hκ
    change (Complex.I*κ:ℂ) • fzStress F κ (i,0) (k,1) =
      (Complex.I*κ:ℂ) • U (i,0) (k,1)
    have h₁ : (Complex.I*κ:ℂ) • fzStress F κ (i,0) (k,1)=F.fields.Tpm i k:=
      current_pm F hk i k
    exact h₁.trans (pm i k).symm
  have hmm(i k:Fin 2):fzStress F κ (i,1) (k,1)=U (i,1) (k,1):=by
    apply smul_right_injective V hκ
    change (Complex.I*κ:ℂ) • fzStress F κ (i,1) (k,1) =
      (Complex.I*κ:ℂ) • U (i,1) (k,1)
    have h₁ : (Complex.I*κ:ℂ) • fzStress F κ (i,1) (k,1)=F.fields.Tmm i k:=
      current_mm F hk i k
    exact h₁.trans (mm i k).symm
  funext x y
  rcases x with ⟨i,j⟩
  rcases y with ⟨k,l⟩
  have hj:j=0∨j=1:=by omega
  have hl:l=0∨l=1:=by omega
  rcases hj with rfl|rfl <;> rcases hl with rfl|rfl
  · exact hpp i k
  · exact hpm i k
  · rw [fz_symmetric, sym (i,1) (k,0)]
    exact hpm k i
  · exact hmm i k


#print axioms XuGap.NativeSchwartz.actualFzStress_from_fullOriginalBlocks
end XuGap.NativeSchwartz
