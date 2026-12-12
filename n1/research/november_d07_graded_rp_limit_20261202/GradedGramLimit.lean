import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases

open Filter
open scoped BigOperators Topology

namespace D07

def gramQ {I : Type*} [Fintype I] (G : I → I → ℂ) (c : I → ℂ) : ℂ :=
  ∑ i, ∑ j, star (c i) * G i j * c j

/-- Nonnegative real quadratic evaluation on all complex combinations. -/
def GramPSD {I : Type*} [Fintype I] (G : I → I → ℂ) : Prop :=
  ∀ c, (gramQ G c).im = 0 ∧ 0 ≤ (gramQ G c).re

private theorem tendsto_sum_aux {J : Type*} (s : Finset J)
    (u : ℕ → J → ℂ) (v : J → ℂ)
    (h : ∀ i, Tendsto (fun n => u n i) atTop (𝓝 (v i))) :
    Tendsto (fun n => ∑ i ∈ s, u n i) atTop (𝓝 (∑ i ∈ s, v i)) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    simp only [Finset.sum_insert hi]
    exact (h i).add ih

/-- Coefficientwise convergence of the full finite matrix implies convergence
of every finite reflected quadratic expression, with even moving coefficients. -/
theorem gramQ_tendsto {I : Type*} [Fintype I] (G : ℕ → I → I → ℂ)
    (Glim : I → I → ℂ) (c : ℕ → I → ℂ) (clim : I → ℂ)
    (hG : ∀ i j, Tendsto (fun n => G n i j) atTop (𝓝 (Glim i j)))
    (hc : ∀ i, Tendsto (fun n => c n i) atTop (𝓝 (clim i))) :
    Tendsto (fun n => gramQ (G n) (c n)) atTop (𝓝 (gramQ Glim clim)) := by
  unfold gramQ
  apply tendsto_sum_aux
  intro i
  apply tendsto_sum_aux
  intro j
  have hs : Tendsto (fun n => star (c n i)) atTop (𝓝 (star (clim i))) :=
    continuous_star.continuousAt.tendsto.comp (hc i)
  exact (hs.mul (hG i j)).mul (hc j)

theorem gramQ_sub {I : Type*} [Fintype I] (G H : I → I → ℂ) (c : I → ℂ) :
    gramQ G c - gramQ H c = gramQ (fun i j => G i j-H i j) c := by
  unfold gramQ
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem gram_entry_error_l1 {I : Type*} [Fintype I] (G H : I → I → ℂ)
    (c : I → ℂ) (ε : ℝ) (_hε : 0≤ε)
    (h : ∀ i j, ‖G i j-H i j‖≤ε) :
    ‖gramQ G c-gramQ H c‖≤ε*(∑ i, ‖c i‖)^2 := by
  rw [gramQ_sub]
  unfold gramQ
  calc
    _ ≤ ∑ i, ‖∑ j, star (c i)*(G i j-H i j)*c j‖ := norm_sum_le _ _
    _ ≤ ∑ i, ∑ j, ‖star (c i)*(G i j-H i j)*c j‖ :=
      Finset.sum_le_sum (fun i _ => norm_sum_le _ _)
    _ ≤ ∑ i, ∑ j, ‖c i‖*ε*‖c j‖ := by
      apply Finset.sum_le_sum
      intro i _
      apply Finset.sum_le_sum
      intro j _
      rw [norm_mul,norm_mul,norm_star]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (h i j) (norm_nonneg _)) (norm_nonneg _)
    _ = ε*(∑ i, ‖c i‖)^2 := by
      simp_rw [← Finset.mul_sum]
      rw [← Finset.sum_mul, ← Finset.sum_mul]
      ring

theorem gram_entry_error_l2 {I : Type*} [Fintype I] (G H : I → I → ℂ)
    (c : I → ℂ) (ε : ℝ) (hε : 0≤ε) (h : ∀ i j, ‖G i j-H i j‖≤ε) :
    ‖gramQ G c-gramQ H c‖ ≤ ε*(Fintype.card I)*(∑ i, ‖c i‖^2) := by
  apply (gram_entry_error_l1 G H c ε hε h).trans
  have hCS : (∑ i, ‖c i‖)^2 ≤ (Fintype.card I : ℝ)*∑ i, ‖c i‖^2 := by
    simpa using (Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : I => (1:ℝ)) (fun i => ‖c i‖))
  simpa only [mul_assoc] using mul_le_mul_of_nonneg_left hCS hε

theorem gram_approximate_psd {I : Type*} [Fintype I] (G H : I → I → ℂ)
    (c : I → ℂ) (ε δ : ℝ) (hε : 0≤ε)
    (herr : ∀ i j, ‖G i j-H i j‖≤ε)
    (hh : -(δ*(∑ i, ‖c i‖^2)) ≤ (gramQ H c).re)
    (him : (gramQ H c).im=0) :
    -((δ+ε*(Fintype.card I))*(∑ i, ‖c i‖^2)) ≤ (gramQ G c).re ∧
    |(gramQ G c).im| ≤ ε*(Fintype.card I)*(∑ i, ‖c i‖^2) := by
  have hd := gram_entry_error_l2 G H c ε hε herr
  have hr := (Complex.abs_re_le_norm (gramQ G c-gramQ H c)).trans hd
  have hi := (Complex.abs_im_le_norm (gramQ G c-gramQ H c)).trans hd
  rw [Complex.sub_re] at hr
  rw [Complex.sub_im,him,sub_zero] at hi
  refine ⟨?_,hi⟩
  have hlo := (abs_le.mp hr).1
  linarith

/-- Real and imaginary defect both pass through an arbitrary vanishing
error on the same sequence. -/
theorem scalar_approximate_limit {z : ℕ → ℂ} {zlim : ℂ}
    (h : Tendsto z atTop (𝓝 zlim)) (e : ℕ → ℝ)
    (he : Tendsto e atTop (𝓝 0))
    (hr : ∀ n, -e n≤(z n).re) (hi : ∀ n, |(z n).im|≤e n) :
    zlim.im=0 ∧ 0≤zlim.re := by
  have hre := Complex.continuous_re.continuousAt.tendsto.comp h
  have him := Complex.continuous_im.continuousAt.tendsto.comp h
  have hr' : -0≤zlim.re := le_of_tendsto_of_tendsto' he.neg hre hr
  have hi' : |zlim.im|≤0 := le_of_tendsto_of_tendsto' him.abs he hi
  exact ⟨abs_eq_zero.mp (le_antisymm hi' (abs_nonneg _)), by simpa using hr'⟩

/-- Approximate full quadratic positivity along the same cutoff sequence,
with coefficient-dependent finite norm cost. -/
theorem gram_psd_limit {I : Type*} [Fintype I] (G : ℕ → I → I → ℂ)
    (L : I → I → ℂ) (e : ℕ → ℝ)
    (hG : ∀ i j, Tendsto (fun n => G n i j) atTop (𝓝 (L i j)))
    (he : Tendsto e atTop (𝓝 0))
    (hr : ∀ n c, - (e n*(∑ i, ‖c i‖^2))≤(gramQ (G n) c).re)
    (hi : ∀ n c, |(gramQ (G n) c).im|≤e n*(∑ i, ‖c i‖^2)) :
    GramPSD L := by
  intro c
  have h := gramQ_tendsto G L (fun _ => c) c hG (fun _ => tendsto_const_nhds)
  apply scalar_approximate_limit h (fun n => e n*(∑ i, ‖c i‖^2))
  · simpa using he.mul (tendsto_const_nhds (x := (∑ i, ‖c i‖^2)))
  · exact fun n => hr n c
  · exact fun n => hi n c

theorem gram_exact_psd_limit {I : Type*} [Fintype I] (G : ℕ → I → I → ℂ)
    (L : I → I → ℂ)
    (hG : ∀ i j, Tendsto (fun n => G n i j) atTop (𝓝 (L i j)))
    (hPSD : ∀ n, GramPSD (G n)) : GramPSD L := by
  apply gram_psd_limit G L (fun _ => 0) hG tendsto_const_nhds
  · intro n c
    simpa using (hPSD n c).2
  · intro n c
    simp [(hPSD n c).1]

/-- Fixed-volume limits, THEN a common physical volume limit. -/
theorem ordered_two_limits {I : Type*} [Fintype I] (G : ℕ → ℕ → I → I → ℂ)
    (H : ℕ → I → I → ℂ) (L : I → I → ℂ)
    (h₁ : ∀ v i j, Tendsto (fun n => G v n i j) atTop (𝓝 (H v i j)))
    (h₂ : ∀ i j, Tendsto (fun v => H v i j) atTop (𝓝 (L i j)))
    (hPSD : ∀ v n, GramPSD (G v n)) : GramPSD L :=
  gram_exact_psd_limit H L h₂ (fun v => gram_exact_psd_limit (G v) (H v) (h₁ v) (hPSD v))

/-- A genuine parity block decomposition requires off-block zero, not merely
positivity of the pure parity subspaces. -/
theorem parity_blocks_psd {I : Type*} [Fintype I] (G : I → I → ℂ)
    (p : I → Bool) (hzero : ∀ i j, p i≠p j → G i j=0)
    (hblock : ∀ b c, (∀ i, p i≠b → c i=0) →
      (gramQ G c).im=0 ∧ 0≤(gramQ G c).re) :
    GramPSD G := by
  classical
  intro c
  let c0 : I → ℂ := fun i => if p i=false then c i else 0
  let c1 : I → ℂ := fun i => if p i=true then c i else 0
  have h0 := hblock false c0 (fun i hi => by simp [c0,hi])
  have h1 := hblock true c1 (fun i hi => by simp [c1,hi])
  have hs : gramQ G c = gramQ G c0 + gramQ G c1 := by
    unfold gramQ
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    cases hi : p i <;> cases hj : p j
    · simp [c0,c1,hi,hj]
    · simp [c0,c1,hi,hj,hzero i j (by simp [hi,hj])]
    · simp [c0,c1,hi,hj,hzero i j (by simp [hi,hj])]
    · simp [c0,c1,hi,hj]
  rw [hs,Complex.add_im,Complex.add_re,h0.1,h1.1,add_zero]
  exact ⟨rfl,add_nonneg h0.2 h1.2⟩

/-- Positive diagonals do not suffice, even for a real Hermitian matrix. -/
theorem positive_diagonal_counter :
    ∃ G : Bool → Bool → ℂ, (∀ i, G i i=1) ∧
      (∀ i j, G i j=star (G j i)) ∧ ¬ GramPSD G := by
  let G : Bool → Bool → ℂ := fun i j => if i=j then 1 else 2
  refine ⟨G,fun i => by simp [G],?_,?_⟩
  · intro i j
    cases i <;> cases j <;> simp [G]
  · intro h
    have hc := (h (fun i => if i then 1 else -1)).2
    norm_num [gramQ,G,Fintype.sum_bool] at hc

/-- The directly usable quantitative comparator theorem: finite full
quadratic lower defect δ and per-entry discrepancy ε both vanish. -/
theorem comparator_psd_limit {I : Type*} [Fintype I]
    (G H : ℕ → I → I → ℂ) (L : I → I → ℂ) (ε δ : ℕ → ℝ)
    (hG : ∀ i j, Tendsto (fun n => G n i j) atTop (𝓝 (L i j)))
    (hε : Tendsto ε atTop (𝓝 0)) (hδ : Tendsto δ atTop (𝓝 0))
    (hε0 : ∀ n, 0≤ε n) (hδ0 : ∀ n, 0≤δ n)
    (herr : ∀ n i j, ‖G n i j-H n i j‖≤ε n)
    (hr : ∀ n c, -((δ n)*(∑ i, ‖c i‖^2))≤(gramQ (H n) c).re)
    (hi : ∀ n c, (gramQ (H n) c).im=0) :
    GramPSD L := by
  let e : ℕ→ℝ := fun n => δ n + ε n*(Fintype.card I)
  have he : Tendsto e atTop (𝓝 0) := by
    simpa [e] using hδ.add (hε.mul (tendsto_const_nhds (x := (Fintype.card I:ℝ))))
  apply gram_psd_limit G L e hG he
  · intro n c
    exact (gram_approximate_psd (G n) (H n) c (ε n) (δ n) (hε0 n)
      (herr n) (hr n c) (hi n c)).1
  · intro n c
    apply (gram_approximate_psd (G n) (H n) c (ε n) (δ n) (hε0 n)
      (herr n) (hr n c) (hi n c)).2.trans
    apply mul_le_mul_of_nonneg_right
    · simp [e,hδ0 n]
    · exact Finset.sum_nonneg (fun _ _ => sq_nonneg _)

/-- Exact Hermitian relation also passes to the same entrywise limit. -/
theorem gram_hermitian_limit {I : Type*} (G : ℕ → I → I → ℂ) (L : I → I → ℂ)
    (hG : ∀ i j, Tendsto (fun n => G n i j) atTop (𝓝 (L i j)))
    (h : ∀ n i j, G n i j=star (G n j i)) : ∀ i j, L i j=star (L j i) := by
  intro i j
  have hs : Tendsto (fun n => star (G n j i)) atTop (𝓝 (star (L j i))) :=
    continuous_star.continuousAt.tendsto.comp (hG j i)
  exact tendsto_nhds_unique (hG i j) (hs.congr' (Eventually.of_forall fun n => (h n i j).symm))

/-- Every 2×2 principal block of this particular real Hermitian matrix is
positive on complex combinations, but the complete 3×3 matrix is not. -/
theorem pair_positive_counter :
    ∃ G : Fin 3 → Fin 3 → ℂ, (∀ i, G i i=1) ∧
      (∀ i j, G i j=star (G j i)) ∧
      (∀ i j, i≠j → GramPSD (fun a b : Bool =>
        G (if a then i else j) (if b then i else j))) ∧ ¬ GramPSD G := by
  let G : Fin 3 → Fin 3 → ℂ := fun i j => if i=j then 1 else -(3/4)
  refine ⟨G,fun i => by simp [G],?_,?_,?_⟩
  · intro i j
    by_cases h : i=j
    · subst j; simp [G]
    · simp [G,h,Ne.symm h]
  · intro i j hij c
    have hp : gramQ (fun a b : Bool => G (if a then i else j) (if b then i else j)) c =
        star (c false)*c false + star (c true)*c true -
        (3/4)*(star (c false)*c true+star (c true)*c false) := by
      simp [gramQ,G,hij,Ne.symm hij]
      ring
    rw [hp]
    constructor
    · simp [Complex.mul_im, Complex.add_im, Complex.sub_im]
      ring
    · simp [Complex.mul_re, Complex.add_re, Complex.sub_re]
      nlinarith [sq_nonneg ((c false).re-(c true).re), sq_nonneg ((c false).im-(c true).im),
        sq_nonneg ((c false).re),sq_nonneg ((c true).re),
        sq_nonneg ((c false).im),sq_nonneg ((c true).im)]
  · intro h
    have hc := (h (fun _ => 1)).2
    norm_num [gramQ,G,Fin.sum_univ_succ] at hc

/-- Moving test maps must deliver the full entrywise error, not only
separated-coordinate agreement. This passes the supplied error to the
same finite Gram limit. -/
theorem moving_gram_entries {I : Type*} (G H : ℕ → I → I → ℂ) (L : I → I → ℂ)
    (hG : ∀ i j, Tendsto (fun n => G n i j) atTop (𝓝 (L i j)))
    (hmove : ∀ i j, Tendsto (fun n => H n i j-G n i j) atTop (𝓝 0)) :
    ∀ i j, Tendsto (fun n => H n i j) atTop (𝓝 (L i j)) := by
  intro i j
  simpa only [sub_add_cancel,zero_add] using (hmove i j).add (hG i j)

/-- The raw source numerator comparison must be paid after division by
the actual strictly positive common scalar denominator. -/
theorem normalized_entry_error (a b : ℂ) (Z E : ℝ)
    (hZ : 0<Z) (hE : ‖a-b‖≤E) :
    ‖a/(Z:ℂ)-b/(Z:ℂ)‖≤E/Z := by
  rw [← sub_div,norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hZ]
  exact div_le_div_of_nonneg_right hE hZ.le

end D07
#print axioms D07.gramQ_tendsto
#print axioms D07.gramQ_sub
#print axioms D07.gram_entry_error_l1
#print axioms D07.gram_entry_error_l2
#print axioms D07.gram_approximate_psd
#print axioms D07.scalar_approximate_limit
#print axioms D07.gram_psd_limit
#print axioms D07.gram_exact_psd_limit
#print axioms D07.ordered_two_limits
#print axioms D07.parity_blocks_psd
#print axioms D07.positive_diagonal_counter
#print axioms D07.comparator_psd_limit
#print axioms D07.gram_hermitian_limit
#print axioms D07.pair_positive_counter
#print axioms D07.moving_gram_entries
#print axioms D07.normalized_entry_error
