import XuGap.ActualFarGridScalar
noncomputable section
open Filter Topology
namespace XuGap

theorem actualFarStep_lower (n:ℕ) (k:ℝ)
    (h:|k|≤((n:ℝ)+1)/2):
    |k|/(2*((n:ℝ)+1))≤‖actualFarStep n k-1‖:=by
  let r:ℝ:=(n:ℝ)+1
  have hr:0<r:=by dsimp [r]; positivity
  let z:ℂ:=((1/r*k:ℝ):ℂ)*Complex.I
  have hz:‖z‖=|k|/r:=by
    simp only [z,norm_mul,Complex.norm_I,mul_one,Complex.norm_real,Real.norm_eq_abs,
      abs_mul,abs_div,abs_one,abs_of_pos hr]
    ring
  have hz' : ‖z‖≤1/2:=by
    rw [hz,div_le_iff₀ hr]
    simpa only [r,div_eq_mul_inv,mul_comm,one_mul] using h
  have hT:=Complex.norm_exp_sub_one_sub_id_le (hz'.trans (by norm_num))
  have htri:‖z‖≤‖Complex.exp z-1‖+‖z‖^2:=by
    calc
      _=‖(Complex.exp z-1)-(Complex.exp z-1-z)‖:=by congr 1; ring
      _≤‖Complex.exp z-1‖+‖Complex.exp z-1-z‖:=norm_sub_le _ _
      _≤_:=add_le_add_left hT _
  have hhalf:‖z‖/2≤‖Complex.exp z-1‖:=by
    nlinarith [mul_nonneg (norm_nonneg z) (sub_nonneg.mpr hz')]
  change |k|/(2*r)≤‖Complex.exp z-1‖
  rw [hz] at hhalf
  convert hhalf using 1
  ring

theorem actualFarMean_decay (n:ℕ) (k:ℝ) (hk:k≠0)
    (h:|k|≤((n:ℝ)+1)/2):
    ‖actualFarMean n k‖≤4/(((n:ℝ)+1)*|k|):=by
  let r:ℝ:=(n:ℝ)+1
  have hr:0<r:=by dsimp [r]; positivity
  have hk' : 0 < |k| := abs_pos.mpr hk
  have hN:(actualFarN n:ℝ)=r^2:=by simp [actualFarN,r]
  have hm:=actualFarMean_times_step_bound n k
  rw [hN] at hm
  calc
    _≤(2/r^2)/(|k|/(2*r)):=by
      apply (le_div_iff₀ (by positivity)).2
      exact (mul_le_mul_of_nonneg_left (actualFarStep_lower n k h) (norm_nonneg _)).trans hm
    _=_:=by change (2/r^2)/(|k|/(2*r))=4/(r*|k|); field_simp; ring

theorem actualFarMean_tendsto (k:ℝ) (hk:k≠0):
    Tendsto (fun n:ℕ=>actualFarMean n k) atTop (𝓝 0):=by
  have hR:Tendsto (fun n:ℕ=>(n:ℝ)+1) atTop atTop:=
    tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop
  have hh:∀ᶠ n:ℕ in atTop,|k|≤((n:ℝ)+1)/2:=by
    filter_upwards [hR.eventually (eventually_ge_atTop (2*|k|))] with n hn
    linarith
  have hz:Tendsto (fun n:ℕ=>4/(((n:ℝ)+1)*|k|)) atTop (𝓝 0):=by
    have h:=tendsto_one_div_add_atTop_nhds_zero_nat
    convert h.const_mul (4/|k|) using 1
    · funext n; field_simp [abs_ne_zero.mpr hk]; ring
    · simp
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  exact squeeze_zero' (Eventually.of_forall fun n=>norm_nonneg _) 
    (hh.mono fun n hn=>actualFarMean_decay n k hk hn) hz

#print axioms XuGap.actualFarStep_lower
#print axioms XuGap.actualFarMean_decay
#print axioms XuGap.actualFarMean_tendsto
end XuGap
