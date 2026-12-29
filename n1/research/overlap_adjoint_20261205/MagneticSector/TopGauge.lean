import TopCollar

/-!
# Wilson price on both physical lifts at the fine spacing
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

def gaugeFloor (n : ℕ) (β C : ℝ) :=
  (Real.exp (β - β/2 * (C*(n:ℝ)⁻¹^2)^2)*capPrice)^(6*n^4)

omit [NeZero n] in
theorem gaugeFloor_pos (n : ℕ) (β C : ℝ) : 0 < gaugeFloor n β C :=
  pow_pos (mul_pos (Real.exp_pos _) cap_positive) _

omit [NeZero n] in
theorem plane_margin (p : 0 ≤ β) (t : C*(n:ℝ)⁻¹^2 ≤ 1/960)
    (u : SU2) (a : ‖fundamental u - 1‖ ≤ C*(n:ℝ)⁻¹^2) :
    Real.exp (β - β/2 * (C*(n:ℝ)⁻¹^2)^2)*capPrice ≤
      plaquetteWeight β (fundamental u) := by
  refine mul_le_mul (Real.exp_le_exp.mpr ?_) (collar_floor u (a.trans t))
    cap_positive.le (Real.exp_pos _).le
  have e := pow_le_pow_left₀ (norm_nonneg _) a 2
  rw [norm_sub_rev,fundamental_chord_sq] at e
  linarith only [mul_le_mul_of_nonneg_left e p]

theorem gauge_margin (p : 0 ≤ β) (t : C*(n:ℝ)⁻¹^2 ≤ 1/960)
    (h : ∀ x i j, i ≠ j → ‖(coverSquare A x i j:Mat)-1‖ ≤ C*(n:ℝ)⁻¹^2) :
    gaugeFloor n β C ≤ twistedGauge β A := by
  let b := Real.exp (β - β/2 * (C*(n:ℝ)⁻¹^2)^2)*capPrice
  let q (i j : Fin 4) := if i < j then b else 1
  have hq (i j : Fin 4) : 0 ≤ q i j := by
    unfold q
    split
    · exact (mul_pos (Real.exp_pos _) cap_positive).le
    exact zero_le_one
  have e : (∏ i : Fin 4, ∏ j : Fin 4, q i j) = b^6 := by
    simp [q,Fin.prod_univ_four]
    ring
  have f : gaugeFloor n β C = ∏ _x : Site n, ∏ i : Fin 4, ∏ j : Fin 4, q i j := by
    rw [e,prod_const,card_univ,←pow_mul]
    change b^(6*n^4) = _
    congr 1
    simp [Site]
    ring
  rw [f]
  refine prod_le_prod (fun x _ => prod_nonneg fun i _ => prod_nonneg fun j _ => hq i j)
    (fun x _ => prod_le_prod (fun i _ => prod_nonneg fun j _ => hq i j)
      (fun i _ => prod_le_prod (fun j _ => hq i j) fun j _ => ?_))
  unfold q planeWeight
  split
  next g => exact plane_margin p t (special _ (cover_special A x i j)) (h x i j g.ne)
  exact le_rfl

omit [NeZero n] in
theorem gauge_after (C : ℝ) : ∃ N : ℕ, ∀ n : ℕ, N ≤ n → C*(n:ℝ)⁻¹^2 ≤ 1/960 := by
  obtain ⟨l,b⟩ := exists_nat_gt (960*C)
  refine ⟨l+1,?_⟩
  intro n t
  have p : 1 ≤ (n:ℝ) := by exact_mod_cast (show 1 ≤ n by omega)
  have q : 0 < (n:ℝ) := zero_lt_one.trans_le p
  rw [inv_pow,← div_eq_mul_inv,div_le_div_iff₀ (by positivity) (by norm_num)]
  nlinarith only [p,b,(Nat.cast_le (α:=ℝ)).mpr (show l ≤ n by omega)]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.gaugeFloor_pos
#print axioms XuGap.MagneticGrid.plane_margin
#print axioms XuGap.MagneticGrid.gauge_margin
#print axioms XuGap.MagneticGrid.gauge_after
