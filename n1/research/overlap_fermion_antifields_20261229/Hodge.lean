import Green

/-!
# A uniform homotopy without a nonsingular field kernel

We work on the algebraic direct sum with its pre-Hilbert norm. Degree
conditions are eigenvector equalities for the number operator.
-/
noncomputable section
open scoped InnerProductSpace
namespace Overlap.Fermion

variable {ι H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {P : ι → Module.End ℂ H} {s : List ι} {d a N : Module.End ℂ H}

theorem harmonic_eigen (P : ι → Module.End ℂ H) (T : Module.End ℂ H)
    (p : ∀ i y, T (P i y) = P i (T y))
    {c : ℂ} (s : List ι) (r : ℕ) (x : H) (hx : T x = c • x) :
    T (harmonic P s r x) = c • harmonic P s r x := by
  induction s generalizing x with
  | nil => by_cases h : r = 0 <;> simp [harmonic,h,hx]
  | cons i s h =>
    exact h _ (by rw [map_sub,p,hx,map_smul,smul_sub])

theorem Occupations.lap_harmonic (p : Occupations P) (s : List ι) (r : ℕ) (x : H) :
    lap P s r (harmonic P s r x) = 0 := by
  induction s generalizing x with
  | nil => by_cases h : r = 0 <;> simp [lap,harmonic,h]
  | cons i s h =>
    have e := harmonic_eigen P (P i) (p.permute i) (c := 0) s r
      (x - P i x) (by rw [map_sub,p.square,sub_self,zero_smul])
    rw [lap,harmonic,LinearMap.add_apply,h,e,zero_smul,add_zero]

structure Resolution (P : ι → Module.End ℂ H) (s : List ι)
    (d a N : Module.End ℂ H) : Prop extends Occupations P where
  square_zero : ∀ x, d (d x) = 0
  adjoint : ∀ x y, ⟪a x,y⟫_ℂ = ⟪x,d y⟫_ℂ
  preserve : ∀ i y, N (P i y) = P i (N y)
  formula : ∀ (r : ℕ) x, N x = (r : ℂ) • x → d (a x) + a (d x) = lap P s r x

def liftWord (P : ι → Module.End ℂ H) (s : List ι) (a : Module.End ℂ H)
    (r : ℕ) (x : H) : H := a (green P s r x)

variable (u : Resolution P s d a N)
include u

theorem Resolution.adjoint' (x y : H) : ⟪d x,y⟫_ℂ = ⟪x,a y⟫_ℂ := by
  rw [← inner_conj_symm,← u.adjoint,inner_conj_symm]

theorem Resolution.star_zero (x : H) : a (a x) = 0 := by
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  rw [u.adjoint,u.adjoint,u.square_zero,inner_zero_right]

theorem Resolution.energy (x : H) :
    RCLike.re ⟪x,d (a x) + a (d x)⟫_ℂ = ‖a x‖^2 + ‖d x‖^2 := by
  rw [inner_add_right,← u.adjoint x (a x),← u.adjoint' x (d x),map_add,
    inner_self_eq_norm_sq,inner_self_eq_norm_sq]

variable {x : H} {r : ℕ}

theorem Resolution.closed_harmonic (hx : N x = (r : ℂ) • x) :
    a (harmonic P s r x) = 0 ∧ d (harmonic P s r x) = 0 := by
  have e := u.formula r _ (harmonic_eigen P N u.preserve s r x hx)
  rw [u.toOccupations.lap_harmonic] at e
  have f := u.energy (harmonic P s r x)
  rw [e,inner_zero_right,map_zero] at f
  exact ⟨norm_eq_zero.mp (by nlinarith [sq_nonneg ‖d (harmonic P s r x)‖]),
    norm_eq_zero.mp (by nlinarith [sq_nonneg ‖a (harmonic P s r x)‖])⟩

theorem Resolution.decompose (hx : N x = (r : ℂ) • x) :
    d (liftWord P s a r x) + a (d (green P s r x)) = x - harmonic P s r x := by
  rw [liftWord,u.formula r _ (green_eigen P N u.preserve s r x hx),
    u.toOccupations.lap_green]

theorem Resolution.projection_pair (hx : N x = (r : ℂ) • x) :
    ⟪x,harmonic P s r x⟫_ℂ = ⟪harmonic P s r x,harmonic P s r x⟫_ℂ := by
  obtain ⟨b,c⟩ := u.closed_harmonic hx
  apply sub_eq_zero.mp
  rw [← inner_sub_left,← u.decompose hx,inner_add_left,u.adjoint',u.adjoint,
    b,c,inner_zero_right,inner_zero_right,zero_add]

theorem Resolution.projection_contracts (hx : N x = (r : ℂ) • x) :
    ‖x - harmonic P s r x‖ ≤ ‖x‖ := by
  have f : ⟪x - harmonic P s r x,harmonic P s r x⟫_ℂ = 0 := by
    rw [inner_sub_left,u.projection_pair hx,sub_self]
  have g := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero _ _ f
  rw [sub_add_cancel] at g
  nlinarith [norm_nonneg x,sq_nonneg ‖harmonic P s r x‖]

theorem Resolution.lift_bound (hx : N x = (r : ℂ) • x) :
    gapFactor r * ‖liftWord P s a r x‖^2 ≤ ‖x‖^2 := by
  have hg := u.toOccupations.green_bound s r x
  have e := u.energy (green P s r x)
  rw [u.formula r _ (green_eigen P N u.preserve s r x hx),
    u.toOccupations.lap_green] at e
  have t : gapFactor r * ‖green P s r x‖ ≤ ‖x‖ := by
    rw [← mul_pow] at hg
    nlinarith [norm_nonneg x]
  calc
    _ ≤ gapFactor r * (‖a (green P s r x)‖^2 + ‖d (green P s r x)‖^2) :=
        mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (sq_nonneg _)) (gapFactor_pos _).le
    _ ≤ gapFactor r * (‖green P s r x‖ * ‖x - harmonic P s r x‖) := by
      rw [← e]
      exact mul_le_mul_of_nonneg_left (re_inner_le_norm _ _) (gapFactor_pos _).le
    _ ≤ ‖x‖^2 := by
      rw [← mul_assoc,pow_two]
      exact mul_le_mul t (u.projection_contracts hx) (norm_nonneg _) (norm_nonneg _)

theorem Resolution.lift_cycle (hx : N x = (r : ℂ) • x) (dx : d x = 0) :
    d (liftWord P s a r x) = x - harmonic P s r x := by
  have f := congrArg d (u.decompose hx)
  rw [map_add,u.square_zero,zero_add,map_sub,dx,(u.closed_harmonic hx).2,sub_zero] at f
  have b : a (d (green P s r x)) = 0 := by
    apply (inner_self_eq_zero (𝕜 := ℂ)).mp
    rw [u.adjoint,f,inner_zero_right]
  simpa only [b,add_zero] using u.decompose hx

theorem Resolution.obstruction (hx : N x = (r : ℂ) • x) :
    (∃ y, d y = x) ↔ d x = 0 ∧ harmonic P s r x = 0 := by
  constructor
  · rintro ⟨y,hy⟩
    refine ⟨hy ▸ u.square_zero y,?_⟩
    apply (inner_self_eq_zero (𝕜 := ℂ)).mp
    rw [← u.projection_pair hx]
    calc
      _ = ⟪d y,harmonic P s r x⟫_ℂ := congrArg (fun z => ⟪z,harmonic P s r x⟫_ℂ) hy.symm
      _ = 0 := by rw [u.adjoint',(u.closed_harmonic hx).1,inner_zero_right]
  · rintro ⟨dx,b⟩
    exact ⟨_,by rw [u.lift_cycle hx dx,b,sub_zero]⟩

theorem Resolution.lift_minimal (r : ℕ) (x y : H)
    (hy : d y = d (liftWord P s a r x)) :
    ‖y‖^2 = ‖liftWord P s a r x‖^2 + ‖y - liftWord P s a r x‖^2 := by
  have f : ⟪liftWord P s a r x,y - liftWord P s a r x⟫_ℂ = 0 := by
    unfold liftWord at *
    rw [u.adjoint,map_sub,hy,sub_self,inner_zero_right]
  simpa only [add_sub_cancel,pow_two] using
    norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero _ _ f

/-- Positive degree cycles have primitives with a constant independent
of the number of equations. -/
theorem Resolution.positive (hx : N x = ((r+1 : ℕ) : ℂ) • x) (dx : d x = 0) :
    ∃ y, d y = x ∧ ((r+1 : ℕ) : ℝ) * ‖y‖^2 ≤ ‖x‖^2 := by
  have hr : 1 ≤ ((r+1 : ℕ) : ℝ) := by simp
  refine ⟨liftWord P s a (r+1) x,?_,?_⟩
  · rw [u.lift_cycle hx dx,harmonic_pos,sub_zero]
  · simpa only [gapFactor,max_eq_right hr] using u.lift_bound hx

/-- Two coexact words with the same differential are equal. -/
theorem Resolution.coexact_unique {y z : H} (e : d (a y) = d (a z)) : a y = a z := by
  apply sub_eq_zero.mp
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  rw [inner_sub_left,u.adjoint,u.adjoint,map_sub,e,sub_self,inner_zero_right,
    inner_zero_right,sub_zero]

theorem Resolution.homotopy (hx : N x = (r : ℂ) • x)
    (hd : N (d x) = ((r-1 : ℕ) : ℂ) • d x) :
    d (liftWord P s a r x) + liftWord P s a (r-1) (d x) = x - harmonic P s r x := by
  have hdx : harmonic P s (r-1) (d x) = 0 :=
    ((u.obstruction hd).mp ⟨_,rfl⟩).2
  have e := congrArg d (u.decompose hx)
  rw [map_add,u.square_zero,zero_add,map_sub,(u.closed_harmonic hx).2,sub_zero] at e
  have f : liftWord P s a (r-1) (d x) = a (d (green P s r x)) := by
    apply u.coexact_unique
    rw [← liftWord,u.lift_cycle hd (u.square_zero x),hdx,sub_zero,e]
  rw [f,u.decompose hx]

theorem Resolution.coclosed (hx : N x = (r : ℂ) • x) (ax : a x = 0) :
    liftWord P s a r x = 0 := by
  have f := congrArg a (u.decompose hx)
  rw [map_add,u.star_zero,add_zero,map_sub,ax,(u.closed_harmonic hx).1,sub_zero] at f
  have g : d (liftWord P s a r x) = 0 := by
    apply (inner_self_eq_zero (𝕜 := ℂ)).mp
    rw [u.adjoint',f,inner_zero_right]
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  unfold liftWord at *
  rw [u.adjoint,g,inner_zero_right]

theorem Resolution.lift_twice (hx : N x = (r : ℂ) • x)
    (ha : ∀ y, N y = (r : ℂ) • y → N (a y) = ((r+1 : ℕ) : ℂ) • a y) :
    liftWord P s a (r+1) (liftWord P s a r x) = 0 :=
  u.coclosed (ha _ (green_eigen P N u.preserve s r x hx)) (u.star_zero _)

#print axioms Overlap.Fermion.harmonic_eigen
#print axioms Overlap.Fermion.Occupations.lap_harmonic
#print axioms Overlap.Fermion.Resolution
#print axioms Overlap.Fermion.liftWord
#print axioms Overlap.Fermion.Resolution.adjoint'
#print axioms Overlap.Fermion.Resolution.star_zero
#print axioms Overlap.Fermion.Resolution.energy
#print axioms Overlap.Fermion.Resolution.closed_harmonic
#print axioms Overlap.Fermion.Resolution.decompose
#print axioms Overlap.Fermion.Resolution.projection_pair
#print axioms Overlap.Fermion.Resolution.projection_contracts
#print axioms Overlap.Fermion.Resolution.lift_bound
#print axioms Overlap.Fermion.Resolution.lift_cycle
#print axioms Overlap.Fermion.Resolution.obstruction
#print axioms Overlap.Fermion.Resolution.lift_minimal
#print axioms Overlap.Fermion.Resolution.positive
#print axioms Overlap.Fermion.Resolution.coexact_unique
#print axioms Overlap.Fermion.Resolution.homotopy
#print axioms Overlap.Fermion.Resolution.coclosed
#print axioms Overlap.Fermion.Resolution.lift_twice

end Overlap.Fermion
