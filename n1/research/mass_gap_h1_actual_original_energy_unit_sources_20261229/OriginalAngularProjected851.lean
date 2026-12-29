import XuGap.OriginalAngularCorrection851

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
variable {V G:Type} [AddCommGroup V] [Module ℂ V]
  {d q k:ℕ} (out:Fin k→V) (one:G→V→ₗ[ℂ]ℂ)
  (two:G→SitePair→PairValue V) (w:V→ₗ[ℂ]SlotSpace q) (a b:V)
variable (c c':OriginalCoeffIndex d q k→ℝ→ℂ)
  {δ A:ℝ} (hA:0≤A)
  (hClose:∀ᶠ t in atTop,‖fun j:OriginalCoeffIndex d q k=>c j t-c' j t‖≤A*Real.exp (-δ*t))
  (raw:∀ g:G,∃ C:ℝ,0≤C ∧ ∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖two g (relativeSite t ω.val) a b-one g
        (∑ j:OriginalCoeffIndex d q k,c j t • indexedMonomial d j.1 ω • w a j.2.1 •
          w b j.2.2.1 • out j.2.2.2)‖≤C*Real.exp (-δ*t))
include hA hClose raw in
theorem originalAngular_projected (g:G):
    ∃ C:ℝ,0≤C ∧ ∀ᶠ t in atTop,∀ ω:UnitSphere₃,
      ‖two g (relativeSite t ω.val) a b-one g
        (∑ j:OriginalCoeffIndex d q k,c' j t • indexedMonomial d j.1 ω • w a j.2.1 •
          w b j.2.2.1 • out j.2.2.2)‖≤C*Real.exp (-δ*t) := by
  obtain ⟨B,hB,hRaw⟩:=raw g
  let D:=originalAngularCorrectionCost (d:=d) out (one g) w a b
  have hD:0≤D:=originalAngularCorrectionCost_nonneg (d:=d) out (one g) w a b
  refine ⟨B+D*A,by positivity,?_⟩
  filter_upwards [hClose,hRaw] with t ht h
  intro ω
  let x:=two g (relativeSite t ω.val) a b
  let y:=one g (∑ j:OriginalCoeffIndex d q k,c j t • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • out j.2.2.2)
  let z:=one g (∑ j:OriginalCoeffIndex d q k,c' j t • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • out j.2.2.2)
  have hyz : y-z=one g (∑ j:OriginalCoeffIndex d q k,(c j t-c' j t) • indexedMonomial d j.1 ω •
      w a j.2.1 • w b j.2.2.1 • out j.2.2.2) := by
    change _ = _
    simpa only [y,z,originalCoefficientTable_read] using
      originalAngularCorrection_difference out (one g) w a b c c' ω t
  have hy : ‖y-z‖≤D*(A*Real.exp (-δ*t)) := by
    rw [hyz]
    exact (originalAngularCorrection_bound out (one g) w a b (fun j=>c j t-c' j t) ω).trans
      (mul_le_mul_of_nonneg_left ht hD)
  change ‖x-z‖≤_
  rw [← sub_add_sub_cancel x y z]
  calc
    _ ≤ ‖x-y‖+‖y-z‖ := norm_add_le _ _
    _ ≤ B*Real.exp (-δ*t)+D*(A*Real.exp (-δ*t)) := add_le_add (h ω) hy
    _ = _ := by ring

#print axioms XuGap.originalAngular_projected
end XuGap
