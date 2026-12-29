import XuGap.NativeOriginalFreeSpectatorWard947
noncomputable section
open Filter Topology
open scoped Classical ComplexConjugate InnerProductSpace
namespace XuGap.NativeOriginalFreeSpectator947
variable {V G : Type} [AddCommGroup V] [Module ℂ V]
variable (r : G → ℝ) (hr : ∀ g, 0 < r g)
variable (two : G → SitePair → PairValue V)
    (hSmooth : ∀ g x, separatedAt (r g) x → ∀ v w,
      DifferentiableAt ℝ (fun y => two g y v w) x)

include hSmooth in
theorem freeProbePair_fderiv (i : ProbeIndex G) (x : SitePair)
    (hx : separatedAt (probeRadius r i) x) (v w : V) :
    fderiv ℝ (fun y => freeProbePair r two i y v w) x =
      ∑ g ∈ i.support, i g • fderiv ℝ (fun y => two g y v w) x := by
  classical
  have e : (fun y => freeProbePair r two i y v w) =ᶠ[𝓝 x]
      fun y => ∑ g ∈ i.support,i g * two g y v w := by
    filter_upwards [(freeProbe_valid_open (probeRadius r i)).mem_nhds hx] with y hy
    rw [freeProbePair_valid r two i y hy]
    simp [Finsupp.linearCombination_apply,Finsupp.sum,smul_eq_mul]
  have z : HasFDerivAt (fun y => ∑ g ∈ i.support,i g * two g y v w)
      (∑ g ∈ i.support, i g • fderiv ℝ (fun y => two g y v w) x) x := by
    apply HasFDerivAt.sum
    intro g hg
    exact ((hSmooth g x ⟨lt_of_lt_of_le hx.1 (probeRadius_le r i g hg),hx.2⟩ v w).hasFDerivAt).const_mul (i g)
  exact (z.congr_of_eventuallyEq e).fderiv

/-- Exact primary differentiated point read on each exterior generator,
extended to free finite spectator sums. The literal wickPhase is
retained; the actual original position chart supplies its phase. -/
theorem freeProbe_positionLaw (Q : Fin 4 → Module.End ℂ V)
    (hPos : ∀ g x, separatedAt (r g) x → ∀ v w j,
      fderiv ℝ (fun y => two g y v w) x (euclidAxis j,0) =
        wickPhase j * two g x (Q j v) w ∧
      fderiv ℝ (fun y => two g y v w) x (0,euclidAxis j) =
        wickPhase j * two g x v (Q j w)) :
    (freeProbeSiteData r hr two hSmooth).positionLaw Q := by
  intro i x hx v w j
  change fderiv ℝ (fun y => freeProbePair r two i y v w) x (euclidAxis j,0) =
      wickPhase j * freeProbePair r two i x (Q j v) w ∧
    fderiv ℝ (fun y => freeProbePair r two i y v w) x (0,euclidAxis j) =
      wickPhase j * freeProbePair r two i x v (Q j w)
  rw [freeProbePair_fderiv r two hSmooth i x hx v w]
  simp only [freeProbePair_valid r two i x hx,Finsupp.linearCombination_apply,
    Finsupp.sum,LinearMap.sum_apply,LinearMap.smul_apply,ContinuousLinearMap.sum_apply,
    ContinuousLinearMap.smul_apply,smul_eq_mul,Finset.mul_sum]
  constructor <;> apply Finset.sum_congr rfl <;> intro g hg
  · rw [(hPos g x ⟨lt_of_lt_of_le hx.1 (probeRadius_le r i g hg),hx.2⟩ v w j).1]
    ring
  · rw [(hPos g x ⟨lt_of_lt_of_le hx.1 (probeRadius_le r i g hg),hx.2⟩ v w j).2]
    ring

#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbePair_fderiv
#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbe_positionLaw
end XuGap.NativeOriginalFreeSpectator947
