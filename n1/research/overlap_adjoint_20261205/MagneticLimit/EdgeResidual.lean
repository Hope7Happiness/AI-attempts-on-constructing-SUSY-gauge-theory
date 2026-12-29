import EdgeTaylor

/-!
# Width-independent first derivative and repeated steps
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 1200000
set_option maxRecDepth 4000

open Finset
open XuGap.ActualFiniteSU2OverlapU01 (Config Site Op Slot SU2 advance coord)
open XuGap.ActualMagneticSignedPaths (Step stepVector opposite stepVector_opposite opposite_opposite)
open XuGap.ActualNativeTorusWeight (torusShift torusShift_add torusShift_zero)
open XuGap.ActualNativeSpinColorLift
open XuGap.ActualMagneticPathTransport (displacement)
open XuGap.ActualNativeFinitePath (gridPath)
open XuGap.ActualNativeHaarWeights (Index indexLength)
open XuGap.MagneticSpin947 (Spin)
open XuGap.ActualNativeBandKernel (KOp KOp_weighted_summable KOp_weighted_uniform)
variable {n : ℕ} [NeZero n] {A : Config n} {δ D B C r : ℝ} {u v : Fields n}

theorem word_derivative (hn : 8 ≤ n) (p : 0 ≤ D) (q : 0 ≤ B) (h : loops A (D*(n:ℝ)⁻¹^2))
    {k : ℕ} (a : ‖word k A (asSite v)‖ ≤ B*(n:ℝ)⁻¹^2*‖v‖) :
    ‖affineDirac (linkDerivative A v)‖ ≤
      (B+secondCost D B*secondMoment)*(n:ℝ)⁻¹^2*‖v‖ := by
  have z := (derivative_prices p q).2
  have d := linear_word (by positivity)
    (link_remainder (by positivity) (link_second hn p q h a)) k
  refine (norm_le_norm_add_norm_sub (word k A (asSite v)) _).trans ?_
  exact (add_le_add a d).trans_eq (by ring)

def repeatSteps (m : ℕ) (l : List Step) : List Step :=
  l.flatMap fun s => List.replicate m s

theorem repeat_length (m : ℕ) (l : List Step) :
    (repeatSteps m l).length = m*l.length := by
  induction l with
  | nil => simp [repeatSteps]
  | cons s l ih =>
    rw [repeatSteps,List.flatMap_cons,List.length_append,List.length_replicate,
      ←repeatSteps,ih,List.length_cons,mul_add,mul_one,add_comm]

theorem linear_repeat {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (W : Fin 4 → E) (l r : List Step) :
    linearSteps W (l++r) = linearSteps W l + linearSteps W r := by
  induction l with
  | nil => simp [linearSteps]
  | cons s l ih => rw [List.cons_append,linearSteps,ih,linearSteps,add_assoc]

theorem linear_long {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (W : Fin 4 → E) (m : ℕ) (l : List Step) :
    linearSteps W (repeatSteps m l) = (m:ℂ) • linearSteps W l := by
  have r (s : Step) (j : ℕ) :
      linearSteps W (List.replicate j s) = (j:ℂ) • ((dir s:ℂ) • W s.1) := by
    induction j with
    | zero => simp [linearSteps]
    | succ j ih => rw [List.replicate_succ,linearSteps,ih,Nat.cast_succ,add_smul,one_smul,add_comm]
  induction l with
  | nil => simp [linearSteps,repeatSteps]
  | cons s l ih =>
    rw [repeatSteps,List.flatMap_cons,linear_repeat,r,←repeatSteps,ih,linearSteps,smul_add]

theorem long_error (p : 0 ≤ r) (h : secondAt (linkSteps A) v r) (m : ℕ) (z : Index) :
    ‖pathField A (repeatSteps m (shortest (winding z))) v -
      affineField v ((m:ℂ) • linkDerivative A v) z‖ ≤
      r*(m:ℝ)^2 * (1+indexLength z)^2 := by
  have d := walk_cost h p (repeatSteps m (shortest (winding z)))
  rw [link_ride,tangent,linear_long,steps_sum,shortest_end,smul_sum,
    repeat_length,Nat.cast_mul,shortest_length,reflected_length,mul_pow,←mul_assoc] at d
  simp only [affineField,Pi.smul_apply,smul_comm (winding z _ : ℂ) (m:ℂ)]
  exact d.trans (mul_le_mul_of_nonneg_left (by linarith [index_nonneg z]) (by positivity))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.word_derivative
#print axioms XuGap.MagneticGrid.repeat_length
#print axioms XuGap.MagneticGrid.linear_repeat
#print axioms XuGap.MagneticGrid.linear_long
#print axioms XuGap.MagneticGrid.long_error
