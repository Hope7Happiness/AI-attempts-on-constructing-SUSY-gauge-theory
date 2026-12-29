import WideDelay

/-!
# Haar lower bounds for the enlarged microscopic neighborhoods
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (SU2 Mat2 fundamental traceReal collar cutoffBump gaugeHaar
  linkMeasure plaquetteWeight)
open XuGap.ActualU1GaugeAdmissionU01 (fund_mul fund_inv fund_unitaryL fund_norm_one fundamental_chord_sq)
open XuGap.NativePTransitions947 (Mat)
open scoped Matrix.L2OpNorm
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}

def fineVolume (M n : ℕ) := ((1/5832:ℝ)*((M:ℝ)*n)⁻¹^3)^(4*n^4)

theorem fine_volume_pos (m : 0 < M) : 0 < fineVolume M n := by
  have p : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  unfold fineVolume
  positivity

omit [NeZero n] in
theorem single_ball (k : ℕ) (h : 0 < k) (v : SU2) :
    (1/5832:ℝ)*(k:ℝ)⁻¹^3 ≤ gaugeHaar.real (linkBall v (k:ℝ)⁻¹) := by
  have p : 1 ≤ (k:ℝ) := by exact_mod_cast h
  have a := haar_count (4*k) (by positivity) v
  push_cast at a
  rw [show (4:ℝ)/(4*k) = (k:ℝ)⁻¹ by field_simp] at a
  have c : (8:ℝ)*(2*(4*k)+1)^3 ≤ 5832*(k:ℝ)^3 := by
    calc
      _ ≤ 8*(9*(k:ℝ))^3 :=
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) (by linarith) 3) (by norm_num)
      _ = _ := by ring
  have t := a.trans (mul_le_mul_of_nonneg_right c measureReal_nonneg)
  rw [inv_pow,←div_eq_mul_inv,div_div]
  exact (div_le_iff₀ (by positivity)).mpr (by rwa [mul_comm])

theorem ball_volume (m : 0 < M) (A : Config n) :
    fineVolume M n ≤ (linkMeasure n).real (patch A ((M:ℝ)⁻¹/n)) := by
  have card : Fintype.card (Link n) = 4*n^4 := by
    simp [Link,Site]
    ring
  rw [patch_mass,fineVolume,←card,←Finset.card_univ,←Finset.prod_const]
  apply Finset.prod_le_prod
  · exact fun _ _ => by positivity
  intro i _
  have h := single_ball (M*n) (Nat.mul_pos m (NeZero.pos n)) (A i)
  rw [Nat.cast_mul,mul_inv,←div_eq_mul_inv] at h
  rw [mul_inv,←div_eq_mul_inv]
  exact h

omit [NeZero n] in
theorem small_lift (ρ C : ℝ) :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n → (C+4*ρ*n)*(n:ℝ)⁻¹^2 ≤ 1/960 := by
  obtain ⟨k,b⟩ := gauge_after (2*C)
  obtain ⟨l,y⟩ := exists_nat_gt (7680*ρ)
  refine ⟨k+l+1,?_⟩
  intro n z
  have h := y.trans_le (Nat.cast_le.mpr (show l ≤ n by omega))
  have hn : 0 < (n:ℝ) := Nat.cast_pos.mpr (by omega)
  have t : (4*ρ*n)*(n:ℝ)⁻¹^2 = 4*ρ/n := by field_simp; ring
  rw [add_mul,t]
  have e : 4*ρ/n ≤ 1/1920 :=
    (div_le_div_iff₀ hn (by norm_num)).mpr (by linarith only [h])
  linarith only [e,b n (by omega)]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.fine_volume_pos
#print axioms XuGap.MagneticGrid.single_ball
#print axioms XuGap.MagneticGrid.ball_volume
#print axioms XuGap.MagneticGrid.small_lift
