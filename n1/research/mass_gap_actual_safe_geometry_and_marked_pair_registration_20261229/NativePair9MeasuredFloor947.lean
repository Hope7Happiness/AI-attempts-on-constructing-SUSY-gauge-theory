import XuGap.NativePair9ActualMarkedBinder947
import Mathlib.Analysis.SpecialFunctions.Exp
namespace XuGap.NativePair9MeasuredFloor947
noncomputable section
open XuGap.NativePair9ActualMarkedBinder947

/-- Exact original compensated scalar and occupied determinant lower
from Pair(3), Band(9), at the one fixed terminal P side. The exponent
is the actual positive nonzero occupied rank, not a volume prefactor
in the sampled read. -/
def pair9WeightFloor (C x:ℝ) (n:ℕ) (c a₀ h:ℝ):ℝ:=
  Real.exp (-C*(1+x)*(n:ℝ)^4)*(c/(n:ℝ))^(6*n^4-4)*a₀^8*(h⁻¹)^4

theorem pair9_weight_floor_pos (C x:ℝ) (n:ℕ) [NeZero n]
    (c a₀ h:ℝ) (hc:0<c) (ha:0<a₀) (hh:0<h):
    0<pair9WeightFloor C x n c a₀ h:=by
  unfold pair9WeightFloor
  have hn:0<(n:ℝ):=by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  positivity

theorem pair9_weight_floor_le (C x:ℝ) (n:ℕ) [NeZero n]
    (c a₀ h G A:ℝ) (hc:0<c) (ha:0<a₀) (hh:0<h)
    (hG:Real.exp (-C*(1+x)*(n:ℝ)^4)≤G)
    (hA:(c/(n:ℝ))^(6*n^4-4)≤A):
    pair9WeightFloor C x n c a₀ h≤pair9MeasuredWeight G A a₀ h:=by
  unfold pair9WeightFloor pair9MeasuredWeight
  have hn:0<(n:ℝ):=by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  have hc0:0≤(c/(n:ℝ))^(6*n^4-4):=by positivity
  have hGp:0≤G:=(Real.exp_pos _).le.trans hG
  have h1:=mul_le_mul hG hA hc0 hGp
  exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right h1 (by positivity)) (by positivity)

end
end XuGap.NativePair9MeasuredFloor947
#print axioms XuGap.NativePair9MeasuredFloor947.pair9_weight_floor_pos
#print axioms XuGap.NativePair9MeasuredFloor947.pair9_weight_floor_le
