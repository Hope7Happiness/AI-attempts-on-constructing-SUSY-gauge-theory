import Hodge
import Ladder

/-!
# Filtered Euler complex from creation and deletion relations

The same argument works for an arbitrary list of distinct slots.
-/
noncomputable section
open scoped InnerProductSpace
namespace Overlap.Fermion

variable {ι H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem total_comm (A : ι → Module.End ℂ H) (T : Module.End ℂ H) (s : List ι)
    (h : ∀ j ∈ s, ∀ x, T (A j x) = A j (T x)) (x : H) :
    T (total A s x) = total A s (T x) := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    rw [total,LinearMap.add_apply,map_add,h i (by simp),
      ih (fun j hj => h j (by simp [hj])),LinearMap.add_apply]

theorem total_shift (A B : ι → Module.End ℂ H)
    (h : ∀ i x, B i (A i x) = A i (B i x) + B i x)
    (ha : ∀ i j, i ≠ j → ∀ x, B i (A j x) = A j (B i x))
    (s : List ι) (hs : s.Nodup) (x : H) :
    total B s (total A s x) = total A s (total B s x) + total B s x := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    obtain ⟨hi,hs'⟩ := List.nodup_cons.mp hs
    have u := total_comm A (B i) s (fun j hj => ha i j (by rintro rfl; exact hi hj)) x
    have v := total_comm B (A i) s (fun j hj y => by
      rw [ha j i (by rintro rfl; exact hi hj)]) x
    simp only [total,LinearMap.add_apply,map_add]
    rw [u,v,h,ih hs']
    abel

variable {F G b c : ι → Module.End ℂ H} (l : Ladder F G b c)
  {s : List ι} {x : H} {r : ℕ}

include l

theorem Ladder.adjoint (s : List ι) (x y : H) :
    ⟪total (channels G c) s x,y⟫_ℂ = ⟪x,total (channels F b) s y⟫_ℂ := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    rw [total,total,LinearMap.add_apply,LinearMap.add_apply,inner_add_left,inner_add_right,ih]
    change _ + ⟪G i (c i x),y⟫_ℂ = _ + ⟪x,F i (b i y)⟫_ℂ
    rw [l.adjF,l.adjB,l.bF]

theorem Ladder.preserve (s : List ι) (i : ι) (x : H) :
    total (channels c b) s (channels F G i x) =
      channels F G i (total (channels c b) s x) := by
  symm
  apply total_comm
  intro j _ y
  change F i (G i (c j (b j y))) = c j (b j (F i (G i y)))
  rw [l.bF,l.bG,l.cF,l.cG]

theorem Ladder.resolution (hs : s.Nodup) :
    Resolution (channels F G) s (total (channels F b) s) (total (channels G c) s)
      (total (channels c b) s) where
  toOccupations := l.occupations
  square_zero := total_square _ l.nil_channel l.anti_channel s
  adjoint := l.adjoint s
  preserve := l.preserve s
  formula r y hy := by
    rw [total_pair _ _ _ _ l.channel_formula l.cross_channel s hs,hy,lap_total]

theorem Ladder.shift (hs : s.Nodup) (x : H) :
    total (channels F b) s (total (channels c b) s x) =
      total (channels c b) s (total (channels F b) s x) + total (channels F b) s x := by
  refine total_shift _ _ ?_ ?_ s hs x
  · intro i y
    change F i (b i (c i (b i y))) = c i (b i (F i (b i y))) + F i (b i y)
    rw [l.derivative,map_add,l.bF,l.cF]
  · intro i j hij y
    change F i (b i (c j (b j y))) = c j (b j (F i (b i y)))
    rw [l.bc i j hij,l.bb i j,l.bF,l.cF]

theorem Ladder.number_adjoint (s : List ι) (x y : H) :
    ⟪total (channels c b) s x,y⟫_ℂ = ⟪x,total (channels c b) s y⟫_ℂ := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    simp only [total,LinearMap.add_apply,inner_add_left,inner_add_right,ih]
    change _ + ⟪c i (b i x),y⟫_ℂ = _ + ⟪x,c i (b i y)⟫_ℂ
    have e : ⟪b i x,b i y⟫_ℂ = ⟪x,c i (b i y)⟫_ℂ := by
      rw [← inner_conj_symm,← l.adjB,inner_conj_symm]
    rw [l.adjB,e]

theorem Ladder.number_positive (s : List ι) (x : H) :
    0 ≤ RCLike.re ⟪total (channels c b) s x,x⟫_ℂ := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    rw [total,LinearMap.add_apply,inner_add_left,map_add]
    refine add_nonneg ih ?_
    change 0 ≤ RCLike.re ⟪c i (b i x),x⟫_ℂ
    rw [l.adjB,inner_self_eq_norm_sq]
    exact sq_nonneg _

theorem Ladder.down (hs : s.Nodup) (hx : total (channels c b) s x = (r : ℂ) • x) :
    total (channels c b) s (total (channels F b) s x) =
      ((r-1 : ℕ) : ℂ) • total (channels F b) s x := by
  have h := l.shift hs x
  rw [hx,map_smul] at h
  cases r with
  | zero =>
    simp only [Nat.cast_zero,zero_smul] at h
    have e := l.number_positive s (total (channels F b) s x)
    rw [eq_neg_of_add_eq_zero_left h.symm,inner_neg_left,map_neg,inner_self_eq_norm_sq] at e
    have k : total (channels F b) s x = 0 := norm_eq_zero.mp (by nlinarith)
    simp [k]
  | succ r =>
    rw [Nat.cast_succ,add_smul,one_smul] at h
    exact (add_right_cancel h).symm

theorem Ladder.up (hs : s.Nodup) (hx : total (channels c b) s x = (r : ℂ) • x) :
    total (channels c b) s (total (channels G c) s x) =
      ((r+1 : ℕ) : ℂ) • total (channels G c) s x := by
  rw [Nat.cast_succ,add_smul,one_smul,← map_smul,← hx]
  suffices e : ∀ y : H, ⟪total (channels c b) s (total (channels G c) s x),y⟫_ℂ =
      ⟪total (channels G c) s (total (channels c b) s x) + total (channels G c) s x,y⟫_ℂ by
    apply sub_eq_zero.mp
    apply (inner_self_eq_zero (𝕜 := ℂ)).mp
    rw [inner_sub_left,e,sub_self]
  intro y
  rw [l.number_adjoint,l.adjoint,l.shift hs,inner_add_right,inner_add_left,
    l.adjoint,l.number_adjoint,l.adjoint]

/-- All constants are independent of the number of selected slots. -/
theorem Ladder.homotopy_bound (hs : s.Nodup)
    (hx : total (channels c b) s x = (r : ℂ) • x) :
    let q := total (channels F b) s
    let h := liftWord (channels F G) s (total (channels G c) s)
    let π := harmonic (channels F G) s r x
    q (h r x) + h (r-1) (q x) = x - π ∧
    h (r+1) (h r x) = 0 ∧
    gapFactor r * ‖h r x‖^2 ≤ ‖x‖^2 ∧
    ((∃ y, q y = x) ↔ q x = 0 ∧ π = 0) ∧
    (∀ y, q y = q (h r x) → ‖y‖^2 = ‖h r x‖^2 + ‖y - h r x‖^2) := by
  have u := l.resolution hs
  exact ⟨u.homotopy hx (l.down hs hx),u.lift_twice hx (fun _ e => l.up hs e),
    u.lift_bound hx,u.obstruction hx,u.lift_minimal r x⟩

theorem Ladder.lift_positive (hs : s.Nodup)
    (hx : total (channels c b) s x = ((r+1 : ℕ) : ℂ) • x)
    (dx : total (channels F b) s x = 0) :
    ∃ y, total (channels F b) s y = x ∧
      total (channels c b) s y = ((r+2 : ℕ) : ℂ) • y ∧
      ((r+1 : ℕ) : ℝ) * ‖y‖^2 ≤ ‖x‖^2 := by
  have u := l.resolution hs
  refine ⟨liftWord (channels F G) s (total (channels G c) s) (r+1) x,?_,?_,?_⟩
  · rw [u.lift_cycle hx dx,harmonic_pos,sub_zero]
  · exact l.up hs (green_eigen _ _ u.preserve s (r+1) x hx)
  · have hr : 1 ≤ ((r+1 : ℕ) : ℝ) := by simp
    simpa only [gapFactor,max_eq_right hr] using u.lift_bound hx

#print axioms Overlap.Fermion.total_comm
#print axioms Overlap.Fermion.total_shift
#print axioms Overlap.Fermion.Ladder.adjoint
#print axioms Overlap.Fermion.Ladder.preserve
#print axioms Overlap.Fermion.Ladder.resolution
#print axioms Overlap.Fermion.Ladder.shift
#print axioms Overlap.Fermion.Ladder.number_adjoint
#print axioms Overlap.Fermion.Ladder.number_positive
#print axioms Overlap.Fermion.Ladder.down
#print axioms Overlap.Fermion.Ladder.up
#print axioms Overlap.Fermion.Ladder.homotopy_bound
#print axioms Overlap.Fermion.Ladder.lift_positive

end Overlap.Fermion
