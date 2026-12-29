import XuGap.NativeOriginalFreeSpectator947
import XuGap.OriginalCanonicalCoefficientTable851

/-! The original fixed output cutoff gives one positive remainder
exponent for each ordered input pair and every finite actual spectator
generator. Pass its literal scalar tests to the free probe span. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeOriginalFreeSpectator947
attribute [local instance] sphere_compact angularHilbert_finite
variable {V G:Type} [AddCommGroup V] [Module ℂ V]
    (r:G→ℝ) (hr:∀ g,0<r g)
    (one:G→V→ₗ[ℂ]ℂ) (two:G→SitePair→PairValue V)
    (hDet:∀ v w, (∀ g,one g v=one g w) → v=w)
    (hSmooth:∀ g x,separatedAt (r g) x→∀ v w,
      DifferentiableAt ℝ (fun y=>two g y v w) x)

theorem originalFreeProbe_raw
    (v w:V) (K:UnitSphere₃→ℝ→V) {δ:ℝ} (hδ:0<δ)
    (raw:∀ g,∃ C:ℝ,0≤C ∧ ∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖two g (relativeSite t ω.val) v w-one g (K ω t)‖≤C*Real.exp (-δ*t))
    (i:ProbeIndex G) :
    ∃ C:ℝ,0≤C ∧ 0<δ ∧ ∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖(freeProbeSiteData r hr two hSmooth).obs i (relativeSite t ω.val) v w-
        (freeProbeEval one hDet).eval i (K ω t)‖≤C*Real.exp (-δ*t) := by
  classical
  choose C hC hraw using raw
  refine ⟨∑ g∈i.support,‖i g‖*C g,Finset.sum_nonneg (fun g _=>mul_nonneg (norm_nonneg _) (hC g)),hδ,?_⟩
  have he : ∀ᶠ t in atTop, ∀ g∈i.support, ∀ ω:UnitSphere₃,
      ‖two g (relativeSite t ω.val) v w-one g (K ω t)‖≤C g*Real.exp (-δ*t) := by
    rw [Filter.eventually_all_finset]
    exact fun g _=>hraw g
  filter_upwards [he,eventually_separated (probeRadius_pos r hr i)] with t ht hsep ω
  change ‖freeProbePair r two i (relativeSite t ω.val) v w -
    Finsupp.linearCombination ℂ one i (K ω t)‖ ≤ _
  rw [freeProbePair_valid r two _ _ (hsep ω)]
  simp only [Finsupp.linearCombination_apply,Finsupp.sum,LinearMap.sum_apply,LinearMap.smul_apply]
  rw [← Finset.sum_sub_distrib]
  calc
    ‖∑ g∈i.support, ((i g) • two g (relativeSite t ω.val) v w -
       (i g) • one g (K ω t))‖
        ≤ ∑ g∈i.support, ‖(i g) • two g (relativeSite t ω.val) v w -
          (i g) • one g (K ω t)‖ := norm_sum_le _ _
    _ ≤ ∑ g∈i.support, (‖i g‖ * C g)*Real.exp (-δ*t) := by
      apply Finset.sum_le_sum
      intro g hg
      rw [← smul_sub,norm_smul,mul_assoc]
      exact mul_le_mul_of_nonneg_left (ht g hg ω) (norm_nonneg _)
    _ = _ := (Finset.sum_mul ..).symm

#print axioms XuGap.originalFreeProbe_raw
end XuGap
