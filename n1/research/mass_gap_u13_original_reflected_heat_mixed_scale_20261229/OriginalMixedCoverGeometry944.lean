import XuGap.OriginalMixedRootPacking944
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.MetricSpace.Basic

/-! Original Products §5/Operators §2 cover geometry: the traversal
visits one actual descendant from each distinct group, so its length
is at least ε(m−1). The physical ball and first-resolution powers
then give exactly the 9/20 cover exponent of the mixed-scale source. -/
noncomputable section
open scoped BigOperators
namespace XuGap
set_option maxHeartbeats 1000000

theorem originalCoverTourLower944 {X:Type} [PseudoMetricSpace X] {m:ℕ}
    (x:Fin (m+1)→X) {ε:ℝ}
    (sep:∀ i j,i≠j→ε≤dist (x i) (x j)) :
    (m:ℝ)*ε≤∑ i:Fin m,dist (x i.castSucc) (x i.succ) := by
  calc
    _ = ∑ _i:Fin m,ε := by simp
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      exact sep _ _ (by intro h; have e:=congrArg Fin.val h; simp at e)

theorem originalMixedCoverExponent944 {M a0 b B ε η c n m:ℝ}
    (hM:0<M) (ha:0<a0) (hB:0<B) (hc:0≤c) (hn:0≤n) (hm:0≤m)
    (ball:b≤B*M^((1:ℝ)/20))
    (resolution:η*M^(-(1:ℝ)/2)≤ε)
    (tour:c*m*ε≤n*b*(a0/M)) :
    (c*η/(B*a0))*m*M^((9:ℝ)/20)≤n := by
  have z : c*m*(η*M^(-(1:ℝ)/2)) ≤ n*(B*M^((1:ℝ)/20))*(a0/M) :=
    (mul_le_mul_of_nonneg_left resolution (mul_nonneg hc hm)).trans
      (tour.trans (mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left ball hn) (by positivity)))
  have h19:0≤M^((19:ℝ)/20):=(Real.rpow_pos_of_pos hM _).le
  have k:=mul_le_mul_of_nonneg_right z h19
  have eL :
      c*m*(η*M^(-(1:ℝ)/2))*M^((19:ℝ)/20)=c*m*η*M^((9:ℝ)/20):=by
    rw [mul_assoc (c*m) _ _,mul_assoc η _ _,← Real.rpow_add hM]
    norm_num
    ring
  have eR :
      n*(B*M^((1:ℝ)/20))*(a0/M)*M^((19:ℝ)/20)=n*B*a0:=by
    calc
      _ = (n*B*a0)*(M^((1:ℝ)/20)*M^((19:ℝ)/20))/M:=by ring
      _ = _ := by rw [← Real.rpow_add hM]; norm_num; field_simp
  rw [eL,eR] at k
  have hb:0<B*a0:=mul_pos hB ha
  calc
    _ = (c*m*η*M^((9:ℝ)/20))/(B*a0) := by ring
    _ ≤ n := (div_le_iff₀ hb).mpr (k.trans_eq (by ring))

theorem originalMixedResolutionThreshold944 {M ε C1:ℝ}
    (hM:0<M) (hε:0<ε) (hC:0≤C1)
    (threshold:C1/ε^2≤M) :
    Real.sqrt C1 * M^(-(1:ℝ)/2)≤ε := by
  have hSq : C1≤M*ε^2:=(div_le_iff₀ (by positivity : 0<ε^2)).mp threshold
  have hS:Real.sqrt C1≤ε*Real.sqrt M:=by
    apply le_of_sq_le_sq _ (by positivity)
    rw [Real.sq_sqrt hC,mul_pow,Real.sq_sqrt hM.le]
    simpa [mul_comm] using hSq
  rw [show -(1:ℝ)/2 = -((1:ℝ)/2) by ring,Real.rpow_neg hM.le,
    ←Real.sqrt_eq_rpow,←div_eq_mul_inv]
  exact (div_le_iff₀ (Real.sqrt_pos.2 hM)).mpr hS

theorem originalMixedCoverThreshold944 {M a0 b B ε C1 c n m:ℝ}
    (hM:0<M) (ha:0<a0) (hB:0<B) (hc:0≤c) (hn:0≤n) (hm:0≤m)
    (hε:0<ε) (hC:0≤C1)
    (ball:b≤B*M^((1:ℝ)/20))
    (threshold:C1/ε^2≤M)
    (tour:c*m*ε≤n*b*(a0/M)) :
    (c*Real.sqrt C1/(B*a0))*m*M^((9:ℝ)/20)≤n :=
  originalMixedCoverExponent944 hM ha hB hc hn hm ball
    (originalMixedResolutionThreshold944 hM hε hC threshold) tour

#print axioms XuGap.originalMixedResolutionThreshold944
#print axioms XuGap.originalMixedCoverThreshold944
#print axioms XuGap.originalCoverTourLower944
#print axioms XuGap.originalMixedCoverExponent944
end XuGap
