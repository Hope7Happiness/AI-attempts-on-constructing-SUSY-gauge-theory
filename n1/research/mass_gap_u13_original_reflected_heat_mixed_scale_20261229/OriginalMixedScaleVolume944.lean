import XuGap.DyadicGrowth
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecificLimits.Basic

/-! The uniform scale bookkeeping in original Energy Proposition 1.
The group cover pays simultaneously for changed marker weights and
one retained cover reserve. The coarse unmarked induction and fine
scalar volume budget do not grow with the number of groups, periods,
or the resolution level. Analytic polymer recurrence inputs remain. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped BigOperators
namespace XuGap
set_option maxHeartbeats 1000000

theorem originalMixedCoverReserve944 {X c P A:ℝ} {m:ℕ}
    (hX:0≤X) (hc:0≤c) (hm:2≤m)
    (hP:P≤c*X/4) (hA:A≤c*X/2) :
    Real.exp ((m:ℝ)*P + A - 2*c*((m:ℝ)-1)*X +
      (c/2)*((m:ℝ)-1)*X) ≤ Real.exp (-(c*X/2)) := by
  apply Real.exp_le_exp.mpr
  have hmn: (2:ℝ)≤m:=by exact_mod_cast hm
  have hm0:0≤(m:ℝ):=by positivity
  have h0:0≤c*X:=mul_nonneg hc hX
  have e:=mul_le_mul_of_nonneg_left hP hm0
  have f:=mul_le_mul_of_nonneg_right (by linarith : 2≤(m:ℝ)) h0
  nlinarith

theorem originalMixedWeightAbsorb944 {X c P Q:ℝ} {m:ℕ}
    (hX:0≤X) (hc:0≤c) (hm:2≤m)
    (h:P+Q≤c*X/4) :
    Real.exp ((m:ℝ)*P) * Real.exp ((m:ℝ)*Q) *
      Real.exp (-2*c*((m:ℝ)-1)*X) *
      Real.exp ((c/2)*((m:ℝ)-1)*X) ≤ Real.exp (-(c*X/2)) := by
  have z:=originalMixedCoverReserve944 hX hc hm h (show (0:ℝ)≤c*X/2 by positivity)
  simp only [← Real.exp_add] at *
  apply le_of_eq_of_le _ z
  congr 1
  ring

/-- Below the resolution threshold, the full nonlinear series pays
only h/3 if the genuine evaluated array norm has p*h≤1/4. -/
theorem originalMixedCoarseSeries944 {p h:ℝ} (hp:0≤p) (hh:0≤h)
    (hsmall:p*h≤1/4) :
    (∑' i:ℕ,p^(i+1)*h^(i+2))≤h/3 := by
  have h0:0≤p*h:=mul_nonneg hp hh
  have h1:p*h<1:=by linarith
  have e:(fun i:ℕ=>p^(i+1)*h^(i+2)) =
      fun i:ℕ=>(h*(p*h))*(p*h)^i := by
    funext i
    rw [pow_succ p,pow_add h,pow_succ h,pow_one,mul_pow]
    ring
  rw [e,tsum_mul_left,tsum_geometric_of_lt_one h0 h1]
  rw [← div_eq_mul_inv]
  apply (div_le_iff₀ (by linarith)).mpr
  nlinarith [mul_le_mul_of_nonneg_left hsmall hh]

/-- The exact original condition C_j L^{-17/20}≤1/4 is stronger
than C_j≤L/4; combined with the nonlinear series it pays L². -/
theorem originalMixedCoarseStep944 {L Cj p h h' :ℝ}
    (hL:1≤L) (hp:0≤p) (hh:0≤h)
    (hC:Cj≤L^((17:ℝ)/20)/4) (hsmall:p*h≤1/4)
    (hrec:h'≤Cj*L*h+∑' i:ℕ,p^(i+1)*h^(i+2)) :
    h'≤L^2*h := by
  have hj:Cj≤L/4:=hC.trans
    (div_le_div_of_nonneg_right
      ((Real.rpow_le_rpow_of_exponent_le hL (by norm_num : (17:ℝ)/20≤1)).trans_eq
        (Real.rpow_one L)) (by norm_num))
  have e:=mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right hj (by linarith : 0≤L)) hh
  have f:=originalMixedCoarseSeries944 hp hh hsmall
  have z:L^2*h/4 + h/3≤L^2*h:=by
    nlinarith [mul_le_mul_of_nonneg_right (show (1:ℝ)≤L^2 by nlinarith) hh]
  exact hrec.trans ((add_le_add e f).trans (by linarith))

/-- Coarse normalized quantity M_s² h_s decreases toward the
fine threshold because M_{s+1}/M_s is the actual step ratio. -/
theorem originalMixedCoarseHistory944 (M h:ℕ→ℝ) (l0:ℕ)
    (hM:∀ s,0<M s) {C:ℝ} (_hC:0≤C)
    (rec:∀ s,s<l0→h s≤(M (s+1)/M s)^2*h (s+1))
    (initial:h l0≤C*(M l0)⁻¹^10) :
    ∀ s,s≤l0→h s≤C*(M s)⁻¹^2*(M l0)⁻¹^8 := by
  have step (s:ℕ) (hs:s<l0) :
      (M s)^2*h s≤(M (s+1))^2*h (s+1):=by
    refine (mul_le_mul_of_nonneg_left (rec s hs) (by positivity)).trans_eq ?_
    field_simp [ne_of_gt (hM s)]
  have total:∀ s,s≤l0→(M s)^2*h s≤(M l0)^2*h l0 := by
    intro s hs
    have go : ∀ k, s≤k→k≤l0→(M s)^2*h s≤(M k)^2*h k := by
      intro k hk
      induction k,hk using Nat.le_induction with
      | base => intro _; rfl
      | succ k hk ih =>
        intro hkl
        exact (ih (by omega)).trans (step k (by omega))
    exact go l0 hs le_rfl
  intro s hs
  have z: (M s)^2*h s≤C*(M l0)⁻¹^8:=
    (total s hs).trans ((mul_le_mul_of_nonneg_left initial (by positivity)).trans_eq (by
      field_simp [ne_of_gt (hM l0)]; ring))
  have x:=mul_le_mul_of_nonneg_left z (show 0≤(M s)⁻¹^2 by positivity)
  have e:(M s)⁻¹^2*((M s)^2*h s)=h s:=by
    field_simp [ne_of_gt (hM s)]
  rw [e] at x
  exact x.trans_eq (by ring)

/-- Fine scalar contribution decays at least as M^{-1};
use the quarter-power lower bound on M^{9/20} and degree 20. -/
theorem originalMixedFineScalar944 {M c:ℝ} (hM:1≤M) (hc:0<c) :
    M^4*Real.exp (-c*M^((9:ℝ)/20))≤
      ((20:ℕ).factorial:ℝ)/c^20 / M := by
  have Mpos:0<M:=zero_lt_one.trans_le hM
  have p: M^((1:ℝ)/4)≤M^((9:ℝ)/20):=
    Real.rpow_le_rpow_of_exponent_le hM (by norm_num)
  let y:=M^((1:ℝ)/4)
  have hy:0<y:=Real.rpow_pos_of_pos Mpos _
  have e: y^20=M^5:=by
    rw [show y=M^((1:ℝ)/4) by rfl,←Real.rpow_mul_natCast Mpos.le]
    convert Real.rpow_natCast M 5 using 1; norm_num
  have z:=Real.pow_div_factorial_le_exp (c*y) (by positivity) 20
  rw [div_le_iff₀ (by positivity : 0<((20:ℕ).factorial:ℝ)),mul_pow,e] at z
  have hz: M^4*Real.exp (-c*y)≤((20:ℕ).factorial:ℝ)/c^20/M := by
    apply (le_div_iff₀ Mpos).mpr
    apply (le_div_iff₀ (show 0<c^20 by positivity)).mpr
    have s:=mul_le_mul_of_nonneg_right z (Real.exp_pos (-c*y)).le
    calc
      _ = c^20 * M^5 * Real.exp (-c*y) := by ring
      _ ≤ (Real.exp (c*y) * ((20:ℕ).factorial:ℝ)) * Real.exp (-c*y) := s
      _ = _ := by
        rw [mul_comm (Real.exp (c*y)) _,mul_assoc,←Real.exp_add,neg_mul,add_neg_cancel,Real.exp_zero,mul_one]
  exact (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr
    (mul_le_mul_of_nonpos_left p (neg_nonpos.mpr hc.le))) (by positivity)).trans hz

theorem originalMixedScaleDyadic944 (M:ℕ→ℝ) (h0:1≤M 0)
    (hg:∀ s,2*M s≤M (s+1)) : ∀ s,(2:ℝ)^s≤M s := by
  intro s
  induction s with
  | zero=>simpa using h0
  | succ s ih =>
    rw [pow_succ,mul_comm]
    exact (mul_le_mul_of_nonneg_left ih (by norm_num)).trans (hg s)

/-- Fine scalar volume sum independent of number of levels and of l0. -/
theorem originalMixedFineVolume944 (M:ℕ→ℝ) (h0:1≤M 0)
    (hg:∀ s,2*M s≤M (s+1)) {c:ℝ}(hc:0<c) (l:ℕ) :
    ∑ s∈Finset.range l,M s^4*Real.exp (-c*(M s)^((9:ℝ)/20))≤
      2*((20:ℕ).factorial:ℝ)/c^20 := by
  let C:=((20:ℕ).factorial:ℝ)/c^20
  have hD:=originalMixedScaleDyadic944 M h0 hg
  have hs:Summable (fun s:ℕ=>(1/2:ℝ)^s):=summable_geometric_of_lt_one (by norm_num) (by norm_num)
  calc
    _ ≤ ∑ s∈Finset.range l,C*(1/2:ℝ)^s := by
      apply Finset.sum_le_sum
      intro s _
      have hm:1≤M s:=(one_le_pow₀ (by norm_num : (1:ℝ)≤2)).trans (hD s)
      refine (originalMixedFineScalar944 hm hc).trans ?_
      change C/M s≤C*(1/2:ℝ)^s
      rw [one_div,inv_pow,div_eq_mul_inv]
      exact mul_le_mul_of_nonneg_left (inv_anti₀ (by positivity) (hD s)) (by positivity)
    _ ≤ ∑' s:ℕ,C*(1/2:ℝ)^s :=
      (hs.mul_left C).sum_le_tsum _ (fun i _=>by positivity)
    _ = 2*((20:ℕ).factorial:ℝ)/c^20 := by
      rw [tsum_mul_left,tsum_geometric_of_lt_one (by norm_num : (0:ℝ)≤1/2) (by norm_num)]
      unfold C
      ring

/-- Coarse scalar volume is bounded independently of the first
fine level. A coarse count bound suffices; no additional cover needed. -/
theorem originalMixedCoarseVolume944 (M h:ℕ→ℝ) (l0:ℕ)
    (h0:1≤M 0) (hg:∀ s,2*M s≤M (s+1))
    {C:ℝ} (hC:0≤C)
    (rec:∀ s,s<l0→h s≤(M (s+1)/M s)^2*h (s+1))
    (initial:h l0≤C*(M l0)⁻¹^10) :
    ∑ s∈Finset.range l0,M s^4*h s≤C := by
  have hD:=originalMixedScaleDyadic944 M h0 hg
  have hm (s:ℕ):1≤M s:=(one_le_pow₀ (by norm_num : (1:ℝ)≤2)).trans (hD s)
  have pos (s:ℕ):0<M s:=zero_lt_one.trans_le (hm s)
  have mono:Monotone M:=monotone_nat_of_le_succ fun s => by
    have z:=hg s
    linarith [hm s]
  have hB:=originalMixedCoarseHistory944 M h l0 pos hC rec initial
  have a:∀ s:ℕ,s≤2^s:=by
    intro s
    induction s with
    | zero => decide
    | succ s ih =>
      rw [pow_succ]
      have p : 0<(2:ℕ)^s:=by positivity
      omega
  have al:(l0:ℝ)≤M l0:=(by exact_mod_cast a l0 : (l0:ℝ)≤2^l0).trans (hD l0)
  have e: (l0:ℝ) * (M l0)^2 ≤ (M l0)^8:=by
    calc
      _ ≤ M l0*(M l0)^2:=mul_le_mul_of_nonneg_right al (by positivity)
      _ = (M l0)^3:=by ring
      _ ≤ _ := pow_le_pow_right₀ (hm l0) (by norm_num)
  calc
    _ ≤ ∑ s∈Finset.range l0,C*(M l0)^2*(M l0)⁻¹^8 := by
      apply Finset.sum_le_sum
      intro s hs
      have hsl: s≤l0:=Nat.le_of_lt (Finset.mem_range.mp hs)
      calc
        _ ≤ (M s)^4*(C*(M s)⁻¹^2*(M l0)⁻¹^8):=
          mul_le_mul_of_nonneg_left (hB s hsl) (by positivity)
        _ = C*(M s)^2*(M l0)⁻¹^8:=by
          have ee : (M s)^4*(M s)⁻¹^2=(M s)^2 := by
            rw [inv_pow,show (M s)^4=(M s)^2*(M s)^2 by ring,mul_assoc,
              mul_inv_cancel₀ (pow_ne_zero 2 (ne_of_gt (pos s))),mul_one]
          calc
            _ = ((M s)^4*(M s)⁻¹^2)*C*(M l0)⁻¹^8:=by ring
            _ = _ := by rw [ee]; ring
        _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
          (pow_le_pow_left₀ (pos s).le (mono hsl) 2) hC) (by positivity)
    _ = (l0:ℝ)*(C*(M l0)^2*(M l0)⁻¹^8):=by simp
    _ = C*((l0:ℝ)*(M l0)^2)*(M l0)⁻¹^8:=by ring
    _ ≤ C*(M l0)^8*(M l0)⁻¹^8:=mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left e hC) (by positivity)
    _ = C:=by field_simp [ne_of_gt (pos l0)]

#print axioms XuGap.originalMixedCoarseVolume944
#print axioms XuGap.originalMixedCoverReserve944
#print axioms XuGap.originalMixedWeightAbsorb944
#print axioms XuGap.originalMixedCoarseSeries944
#print axioms XuGap.originalMixedCoarseStep944
#print axioms XuGap.originalMixedCoarseHistory944
#print axioms XuGap.originalMixedFineScalar944
#print axioms XuGap.originalMixedFineVolume944
end XuGap
