import XuGap.RootVariation

/-! Numerical dyadic summability in the reviewed original odd hStrong
proof. This does not assert any new physical annular estimate or grade. -/
noncomputable section
open Filter Topology
namespace XuGap
set_option maxHeartbeats 1000000

/-- Original Eq10 odd high shell weight times chosen Schwartz decay:
for s≥1, N=9 is enough for s^-4 domination. -/
theorem nativeE4OddScalarHigh {L s : ℝ} (hL : 1≤L) (hs : 1≤s) :
    (L*s^((7:ℝ)/2)+s^((9:ℝ)/2))/(1+s)^9 ≤
      (L+1)/(s^4) := by
  have hp : 0<s := zero_lt_one.trans_le hs
  have h35 : s^((7:ℝ)/2)≤s^(5:ℕ) := by
    rw [←Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le hs (by norm_num)
  have h45 : s^((9:ℝ)/2)≤s^(5:ℕ) := by
    rw [←Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le hs (by norm_num)
  have hnum : L*s^((7:ℝ)/2)+s^((9:ℝ)/2) ≤ (L+1)*s^5 := by
    rw [add_mul,one_mul]
    exact add_le_add (mul_le_mul_of_nonneg_left h35 (zero_le_one.trans hL)) h45
  calc
    _ ≤ ((L+1)*s^5)/(1+s)^9 :=
      div_le_div_of_nonneg_right hnum (by positivity)
    _ ≤ ((L+1)*s^5)/s^9 := by
      exact div_le_div_of_nonneg_left (by positivity) (by positivity)
        (pow_le_pow_left₀ (by positivity : 0≤s) (by linarith) _)
    _ = _ := by field_simp; ring

/-- Low shell refined weight is dominated by the third power, while
the original coarse Eq9 lower tail is handled separately. -/
theorem nativeE4OddScalarLow {L s : ℝ} (hL : 1≤L) (hs : 0<s) (hs' : s≤1) :
    (L*s^((7:ℝ)/2)+s^((9:ℝ)/2))/(1+s)^9 ≤
      (L+1)*s^3 := by
  have h35 : s^((7:ℝ)/2)≤s^(3:ℕ) := by
    rw [←Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_ge hs hs' (by norm_num)
  have h45 : s^((9:ℝ)/2)≤s^(3:ℕ) := by
    rw [←Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_ge hs hs' (by norm_num)
  have hnum : L*s^((7:ℝ)/2)+s^((9:ℝ)/2) ≤ (L+1)*s^3 := by
    rw [add_mul,one_mul]
    exact add_le_add (mul_le_mul_of_nonneg_left h35 (zero_le_one.trans hL)) h45
  calc
    _ ≤ ((L+1)*s^3)/(1+s)^9 := div_le_div_of_nonneg_right hnum (by positivity)
    _ ≤ _ := div_le_self (by positivity) (by
      exact one_le_pow₀ (by linarith))

/-- Exact positive dyadic tail, from the scalar high-shell envelope.
One fixed j,k lower transfer m is before the infinite sum. -/
theorem nativeE4OddDyadicHighTail {L : ℝ} (m : ℕ) :
    ∑' n : ℕ, (L+1)*((1/16:ℝ)^(m+n)) =
      (L+1)*(1/16:ℝ)^m*(16/15) := by
  simp_rw [pow_add,←mul_assoc,tsum_mul_left]
  rw [tsum_geometric_of_lt_one (by norm_num : (0:ℝ)≤1/16) (by norm_num : (1/16:ℝ)<1)]
  norm_num

#print axioms XuGap.nativeE4OddScalarHigh
#print axioms XuGap.nativeE4OddScalarLow
#print axioms XuGap.nativeE4OddDyadicHighTail
end XuGap
