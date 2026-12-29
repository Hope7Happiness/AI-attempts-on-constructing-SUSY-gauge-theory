import XuGap.OriginalFreeProbeAngularRaw851

noncomputable section
open Filter Topology MeasureTheory Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeOriginalFreeSpectator947
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
variable {V G:Type} [AddCommGroup V] [Module ℂ V]
    (r:G→ℝ) (hr:∀ g,0<r g)
    (one:G→V→ₗ[ℂ]ℂ) (two:G→SitePair→PairValue V)
    (detects:∀ v w,(∀ g,one g v=one g w)→v=w)
    (smooth:∀ g x,separatedAt (r g) x→∀ v w,
      DifferentiableAt ℝ (fun y=>two g y v w) x)

theorem originalCanonicalFreeRaw {q d k:ℕ}
    (out:Fin k→V) (coeff:OriginalCoeffIndex d q k→ℝ→ℂ)
    (w:V→ₗ[ℂ]SlotSpace q) (a b:V) {δ:ℝ} (hδ:0<δ)
    (raw:∀ g:G,∃ C:ℝ,0≤C∧∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖two g (relativeSite t ω.val) a b-one g
        (∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
          w a j.2.1 • w b j.2.2.1 • out j.2.2.2)‖≤C*Real.exp (-δ*t))
    (i:ProbeIndex G) :
    ∃ C δ:ℝ,0≤C ∧ 0<δ ∧ ∀ᶠ t in atTop,
      ∀ᵐ ω:UnitSphere₃ ∂angularProbability,
      ‖(freeProbeSiteData r hr two smooth).obs i (relativeSite t ω.val) a b-
        (freeProbeEval one detects).eval i
          (((originalCoefficientTable out coeff).extend w).value a b (sphereInput d ω) t)‖≤
        C*Real.exp (-δ*t) := by
  obtain ⟨C,hC,hpos,h⟩ := originalFreeProbe_raw r hr one two detects smooth
      a b (fun ω t=>∑ j:OriginalCoeffIndex d q k,coeff j t • indexedMonomial d j.1 ω •
        w a j.2.1 • w b j.2.2.1 • out j.2.2.2) hδ raw i
  refine ⟨C,δ,hC,hpos,?_⟩
  filter_upwards [h] with t ht
  exact Eventually.of_forall fun ω=>by
    rw [originalCoefficientTable_read]
    exact ht ω

#print axioms XuGap.originalCanonicalFreeRaw
end XuGap
