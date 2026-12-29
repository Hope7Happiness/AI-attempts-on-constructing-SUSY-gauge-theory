import XuGap.OriginalCanonicalFreeRaw851

/-! The original finite coordinate correction has uniformly small readings
at all sphere directions, for each fixed literal probe. This is enough
to retain the original raw angular OPE, not merely its finite part. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite angularProbability_prob
variable {V : Type} [AddCommGroup V] [Module ℂ V]
  {d q k:ℕ} (out:Fin k→V) (one:V→ₗ[ℂ]ℂ)
  (w:V→ₗ[ℂ]SlotSpace q) (a b:V)
local notation "I" => OriginalCoeffIndex d q k
def originalAngularCorrectionCost : ℝ :=
   ∑ j:I,‖indexedMonomial d j.1‖*‖w a j.2.1‖*‖w b j.2.2.1‖*‖one (out j.2.2.2)‖

theorem originalAngularCorrectionCost_nonneg :
    0≤originalAngularCorrectionCost (d:=d) out one w a b := by
  unfold originalAngularCorrectionCost
  positivity

theorem originalAngularCorrection_bound (z:I→ℂ) (ω:UnitSphere₃):
    ‖one (∑ j:I,z j • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • out j.2.2.2)‖
      ≤ originalAngularCorrectionCost (d:=d) out one w a b * ‖z‖ := by
  simp only [map_sum,map_smul]
  apply (norm_sum_le _ _).trans
  unfold originalAngularCorrectionCost
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro j _
  simp only [norm_smul]
  calc
    _ ≤ ‖z‖*(‖indexedMonomial d j.1‖*(‖w a j.2.1‖*(‖w b j.2.2.1‖*‖one (out j.2.2.2)‖))) :=
      mul_le_mul (norm_le_pi_norm z j)
        (mul_le_mul_of_nonneg_right ((indexedMonomial d j.1).norm_coe_le_norm ω) (by positivity))
        (by positivity) (norm_nonneg _)
    _ = _ := by ring

theorem originalAngularCorrection_difference (c c':I→ℝ→ℂ) (ω:UnitSphere₃) (t:ℝ):
    one (((originalCoefficientTable out c).extend w).value a b (sphereInput d ω) t) -
    one (((originalCoefficientTable out c').extend w).value a b (sphereInput d ω) t) =
    one (∑ j:I,(c j t-c' j t) • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • out j.2.2.2) := by
  rw [originalCoefficientTable_read,originalCoefficientTable_read]
  simp only [map_sum,map_smul,sub_smul,map_sub,Finset.sum_sub_distrib]

#print axioms XuGap.originalAngularCorrectionCost_nonneg
#print axioms XuGap.originalAngularCorrection_bound
#print axioms XuGap.originalAngularCorrection_difference
end XuGap
