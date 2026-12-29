import ScatterScalar

/-!
# One nonzero test volume fixes the mesh slope without a convergent reference reading
-/
noncomputable section
namespace XuGap.MagneticGrid
open Filter Topology
set_option maxHeartbeats 1000000

variable {ι : Type*} {s : Filter ι} {q : ι → ℝ}
variable {x δ a b : ℕ → ℝ} {M : ℝ}

def upperPrices (q : ι → ℝ) (s : Filter ι) := {p : ℝ | ∀ᶠ t in s, q t ≤ p}

theorem slope_trap [s.NeBot] (l u : ℝ)
    (r : ∀ᶠ t in s, l ≤ q t ∧ q t ≤ u) :
    l ≤ sInf (upperPrices q s) ∧ sInf (upperPrices q s) ≤ u := by
  have b : u ∈ upperPrices q s := r.mono fun _ h => h.2
  have d (y : ℝ) (h : y ∈ upperPrices q s) : l ≤ y := by
    obtain ⟨_,e,k⟩ := (r.and (show ∀ᶠ t in s, q t ≤ y from h)).exists
    exact e.1.trans k
  exact ⟨le_csInf ⟨_,b⟩ d,csInf_le ⟨l,fun y => d y⟩ b⟩

def meshBracket (s : Filter ι) (q : ι → ℝ) (x δ a b : ℕ → ℝ) :=
  ∀ᶠ m in atTop, ∀ᶠ t in s,
    ((1 - δ m)*x m - δ m) * a m ≤ q t ∧ q t ≤ ((1 + δ m)*x m + δ m) * b m

theorem slope_limit [s.NeBot] (e : meshBracket s q x δ a b)
    (p : Tendsto a atTop (𝓝 M)) (v : Tendsto b atTop (𝓝 M)) (u : 0 < M)
    (d : Tendsto δ atTop (𝓝 0)) :
    Tendsto x atTop (𝓝 (sInf (upperPrices q s) / M)) := by
  let R := sInf (upperPrices q s)
  have n := (tendsto_const_nhds (x:=(1:ℝ))).sub d
  have l := (tendsto_const_nhds (x:=(1:ℝ))).add d
  rw [sub_zero] at n
  rw [add_zero] at l
  have upper := (((tendsto_const_nhds (x:=R)).div p u.ne').add d).div n one_ne_zero
  have lower := (((tendsto_const_nhds (x:=R)).div v u.ne').sub d).div l one_ne_zero
  rw [add_zero,div_one] at upper
  rw [sub_zero,div_one] at lower
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' lower upper ?_ ?_
  · filter_upwards [e,v.eventually (lt_mem_nhds u),l.eventually (lt_mem_nhds one_pos)] with m h m₁ m₂
    change (R / b m - δ m)/(1+δ m) ≤ x m
    rw [div_le_iff₀ m₂,mul_comm (x m),sub_le_iff_le_add,div_le_iff₀ m₁]
    exact (slope_trap _ _ h).2
  filter_upwards [e,p.eventually (lt_mem_nhds u),n.eventually (lt_mem_nhds one_pos)] with m h m₁ m₂
  change x m ≤ (R / a m + δ m)/(1-δ m)
  rw [le_div_iff₀ m₂,mul_comm (x m),←sub_le_iff_le_add,le_div_iff₀ m₁]
  exact (slope_trap _ _ h).1

theorem bracket_limit {y : ℝ} (e : meshBracket s q x δ a b)
    (p : Tendsto a atTop (𝓝 M)) (v : Tendsto b atTop (𝓝 M))
    (d : Tendsto δ atTop (𝓝 0)) (k : Tendsto x atTop (𝓝 y)) :
    Tendsto q s (𝓝 (y*M)) := by
  have l := ((((tendsto_const_nhds (x:=(1:ℝ))).sub d).mul k).sub d).mul p
  have u := ((((tendsto_const_nhds (x:=(1:ℝ))).add d).mul k).add d).mul v
  simp only [sub_zero,one_mul,add_zero] at l u
  apply tendsto_order.mpr
  constructor
  · intro z h
    obtain ⟨m,q,a⟩ := (Eventually.and e (l.eventually (lt_mem_nhds h))).exists
    exact q.mono fun _ r => a.trans_le r.1
  intro z h
  obtain ⟨m,q,a⟩ := (Eventually.and e (u.eventually (gt_mem_nhds h))).exists
  exact q.mono fun _ r => r.2.trans_lt a

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.slope_trap
#print axioms XuGap.MagneticGrid.slope_limit
#print axioms XuGap.MagneticGrid.bracket_limit
