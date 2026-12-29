import XuGap.TimeFrequency
import Mathlib.Algebra.GeomSum
noncomputable section
open Filter Topology Finset
namespace XuGap

def actualFarN (n:ℕ):ℕ:=(n+1)^2
def actualFarStep (n:ℕ) (k:ℝ):ℂ:=timePhase k (1/((n:ℝ)+1))
def actualFarMean (n:ℕ) (k:ℝ):ℂ:=
  (actualFarN n:ℂ)⁻¹ * ∑ j∈range (actualFarN n),(actualFarStep n k)^j

theorem actualFarN_pos (n:ℕ):0<actualFarN n:=by
  unfold actualFarN
  positivity

theorem actualFarStep_norm (n:ℕ) (k:ℝ):‖actualFarStep n k‖=1:=
  timePhase_norm _ _

theorem actualFarMean_norm (n:ℕ) (k:ℝ):‖actualFarMean n k‖≤1:=by
  have hn:0<(actualFarN n:ℝ):=by exact_mod_cast actualFarN_pos n
  unfold actualFarMean
  rw [norm_mul,norm_inv,Complex.norm_natCast]
  calc
    _≤(actualFarN n:ℝ)⁻¹ * ∑ j∈range (actualFarN n),‖actualFarStep n k ^ j‖:=
      mul_le_mul_of_nonneg_left (norm_sum_le _ _) (by positivity)
    _=1:=by simp [norm_pow,actualFarStep_norm,inv_mul_cancel₀ hn.ne']

theorem actualFarMean_zero (n:ℕ):actualFarMean n 0=1:=by
  have hn:(actualFarN n:ℂ)≠0:=by exact_mod_cast (actualFarN_pos n).ne'
  simp [actualFarMean,actualFarStep,timePhase,hn]

theorem actualFarMean_geometric (n:ℕ) (k:ℝ):
    actualFarMean n k*(actualFarStep n k-1)=
      (actualFarN n:ℂ)⁻¹*((actualFarStep n k)^(actualFarN n)-1):=by
  unfold actualFarMean
  rw [mul_assoc,geom_sum_mul]

theorem actualFarMean_times_step_bound (n:ℕ) (k:ℝ):
    ‖actualFarMean n k‖*‖actualFarStep n k-1‖≤2/(actualFarN n:ℝ):=by
  rw [←norm_mul,actualFarMean_geometric,norm_mul,norm_inv,Complex.norm_natCast]
  calc
    _≤(actualFarN n:ℝ)⁻¹*(‖actualFarStep n k ^ (actualFarN n)‖+‖(1:ℂ)‖):=
      mul_le_mul_of_nonneg_left (norm_sub_le _ _) (by positivity)
    _=2/(actualFarN n:ℝ):=by
      simp only [norm_pow,actualFarStep_norm,one_pow,norm_one,div_eq_mul_inv]
      ring

#print axioms XuGap.actualFarN_pos
#print axioms XuGap.actualFarStep_norm
#print axioms XuGap.actualFarMean_norm
#print axioms XuGap.actualFarMean_zero
#print axioms XuGap.actualFarMean_geometric
#print axioms XuGap.actualFarMean_times_step_bound
end XuGap
