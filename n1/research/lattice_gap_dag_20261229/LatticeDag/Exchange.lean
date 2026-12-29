import LatticeGap.Root

/-!
# The order of the fields under the Berezin integral

In `Obs` the gluino slots are free symbols: two different ones neither commute nor anticommute there. Signs appear
only under `berezin`. Here: the integral of U01 changes sign when two neighbouring slots of a word are exchanged,
so fields of definite parity may be exchanged inside a word up to a sign. No equation is claimed in `Obs`.
-/

open XuGap.ActualFiniteSU2OverlapU01 LatticeGap GoT Equiv
noncomputable section
namespace LatticeDag.Exchange

/-- The ordered word of U01 is alternating in its rows. -/
theorem orderedWord_perm {N k : ℕ} (A : Matrix (Fin N) (Fin N) ℂ) (f : Fin k → Fin N → ℂ) (σ : Perm (Fin k)) :
    orderedWord N k A (fun j => f (σ j)) = ((Perm.sign σ : ℤ) : ℂ) * orderedWord N k A f := by
  unfold orderedWord
  by_cases hN : N = 0
  · by_cases hk : k = 0
    · subst hk
      rw [Subsingleton.elim σ 1]; simp
    · simp [hN, hk]
  simp only [hN, dif_neg, not_false_eq_true]
  by_cases h : k ≤ N ∧ (N - k) % 2 = 0
  swap
  · simp [h]
  simp only [h, and_self, if_true]
  rw [← mul_div_assoc, Finset.mul_sum]
  congr 1
  let e : Fin k ↪ Fin N := Fin.castLEEmb h.1
  let τ : Perm (Fin N) := σ.viaFintypeEmbedding e
  have hτ : Perm.sign τ = Perm.sign σ := Perm.viaFintypeEmbedding_sign σ e
  have e1 : ∀ j : Fin k, (⟨j.val % N, Nat.mod_lt _ (Nat.pos_of_ne_zero hN)⟩ : Fin N) = e j := fun j =>
    Fin.ext (Nat.mod_eq_of_lt (j.2.trans_le h.1))
  have e2 : ∀ x : ℕ, k ≤ x → x < N →
      τ ⟨x % N, Nat.mod_lt _ (Nat.pos_of_ne_zero hN)⟩ = ⟨x % N, Nat.mod_lt _ (Nat.pos_of_ne_zero hN)⟩ := by
    intro x hx hx'
    apply Perm.viaFintypeEmbedding_apply_not_mem_range
    rintro ⟨j, hj⟩
    have := congrArg Fin.val hj
    simp only [e, Nat.mod_eq_of_lt hx'] at this
    have h2 : j.val = x := this
    omega
  rw [← Equiv.sum_comp (Equiv.mulRight τ)]
  refine Finset.sum_congr rfl fun π _ => ?_
  simp only [Equiv.coe_mulRight, Perm.sign_mul, hτ, Perm.mul_apply, e1]
  have h1 : ∀ j : Fin k, τ (e j) = e (σ j) := fun j => Perm.viaFintypeEmbedding_apply_image σ e j
  have p1 : ∏ j : Fin k, f (σ j) (π (τ (e j))) = ∏ j : Fin k, f j (π (e j)) := by
    simp only [h1]
    exact Equiv.prod_comp σ fun j => f j (π (e j))
  have p2 : ∏ j : Fin ((N - k) / 2), A (π (τ ⟨(k + 2 * j.val) % N, Nat.mod_lt _ (Nat.pos_of_ne_zero hN)⟩))
      (π (τ ⟨(k + 2 * j.val + 1) % N, Nat.mod_lt _ (Nat.pos_of_ne_zero hN)⟩)) =
      ∏ j : Fin ((N - k) / 2), A (π ⟨(k + 2 * j.val) % N, Nat.mod_lt _ (Nat.pos_of_ne_zero hN)⟩)
      (π ⟨(k + 2 * j.val + 1) % N, Nat.mod_lt _ (Nat.pos_of_ne_zero hN)⟩) := by
    refine Finset.prod_congr rfl fun j _ => ?_
    have := j.2
    rw [e2 _ (by omega) (by omega), e2 _ (by omega) (by omega)]
  rw [p1, p2]
  push_cast
  ring

set_option linter.unusedSectionVars false
variable {n : ℕ} [NeZero n]

/-- A word in the slots. -/
def mon (l : List (Slot n)) : Obs n := (l.map (FreeAlgebra.ι ℂ)).prod

theorem mon_append (l l' : List (Slot n)) : mon (l ++ l') = mon l * mon l' := by simp [mon]
theorem mon_cons (i : Slot n) (l : List (Slot n)) : mon (i :: l) = FreeAlgebra.ι ℂ i * mon l := by simp [mon]
theorem mon_nil : mon ([] : List (Slot n)) = 1 := rfl

theorem berezin_mon (U : Config n) (m : ℝ) (l : List (Slot n)) :
    berezin U m (mon l) = fieldWord U m l.length fun j i => if i = l.get j then 1 else 0 := by
  have h : (FreeAlgebra.equivMonoidAlgebraFreeMonoid (R := ℂ) (X := Slot n)) (mon l) =
      Finsupp.single (FreeMonoid.ofList l) (1 : ℂ) := by
    induction l with
    | nil => rw [mon_nil, map_one]; rfl
    | cons i l ih =>
      rw [mon_cons, map_mul, ih]
      have : (FreeAlgebra.equivMonoidAlgebraFreeMonoid (R := ℂ) (X := Slot n)) (FreeAlgebra.ι ℂ i) =
          MonoidAlgebra.single (FreeMonoid.of i) (1 : ℂ) := by
        simp [FreeAlgebra.equivMonoidAlgebraFreeMonoid, MonoidAlgebra.of_apply]
      rw [this]
      erw [MonoidAlgebra.single_mul_single]
      rw [one_mul]; rfl
  rw [berezin, LinearMap.comp_apply]
  erw [h, Finsupp.linearCombination_single]
  rw [one_smul]; rfl

/-- Two neighbours. -/
theorem berezin_swap (U : Config n) (m : ℝ) (l l' : List (Slot n)) (i j : Slot n) :
    berezin U m (mon (l ++ i :: j :: l')) = -berezin U m (mon (l ++ j :: i :: l')) := by
  let ind : Slot n → Fin (slotCount n) → ℂ := fun s x => if (slotOrder n).symm x = s then 1 else 0
  have key : ∀ v : List (Slot n), berezin U m (mon v) =
      orderedWord (slotCount n) v.length (orderedMatrix (majoranaMatrix U m)) fun x => ind (v.getD x.val i) := by
    intro v
    rw [berezin_mon]
    unfold fieldWord
    congr 1
    funext x y
    simp only [ind, List.get_eq_getElem, List.getD_eq_getElem _ _ x.2]
  rw [key, key]
  have hl : (l ++ j :: i :: l').length = (l ++ i :: j :: l').length := by simp
  rw [hl]
  set k := (l ++ i :: j :: l').length with hk
  have ha : l.length < k := by simp [hk]
  have hb : l.length + 1 < k := by simp [hk]
  let σ : Perm (Fin k) := Equiv.swap ⟨l.length, ha⟩ ⟨l.length + 1, hb⟩
  have hσ : Perm.sign σ = -1 := Perm.sign_swap (by simp [Fin.ext_iff])
  have h := orderedWord_perm (orderedMatrix (majoranaMatrix U m))
    (fun x : Fin k => ind ((l ++ j :: i :: l').getD x.val i)) σ
  rw [hσ] at h
  have e : (fun x : Fin k => ind ((l ++ i :: j :: l').getD x.val i)) =
      fun x : Fin k => ind ((l ++ j :: i :: l').getD (σ x).val i) := by
    funext x
    congr 1
    by_cases h1 : x = ⟨l.length, ha⟩
    · subst h1; simp [σ, List.getD_append_right]
    by_cases h2 : x = ⟨l.length + 1, hb⟩
    · subst h2; simp [σ, List.getD_append_right]
    rw [Equiv.swap_apply_of_ne_of_ne h1 h2]
    have h1' : x.val ≠ l.length := fun e => h1 (Fin.ext e)
    have h2' : x.val ≠ l.length + 1 := fun e => h2 (Fin.ext e)
    rcases lt_or_gt_of_ne h1' with h3 | h3
    · rw [List.getD_append _ _ _ _ h3, List.getD_append _ _ _ _ h3]
    · rw [List.getD_append_right _ _ _ _ h3.le, List.getD_append_right _ _ _ _ h3.le]
      obtain ⟨t, ht⟩ : ∃ t, x.val - l.length = t + 2 := ⟨x.val - l.length - 2, by omega⟩
      rw [ht]; simp
  rw [e, h]
  simp

theorem mem_mon (x : Obs n) : x ∈ Submodule.span ℂ (Set.range (mon (n := n))) := by
  induction x using FreeAlgebra.induction with
  | grade0 r =>
    rw [Algebra.algebraMap_eq_smul_one]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨[], mon_nil⟩)
  | grade1 i => exact Submodule.subset_span ⟨[i], by simp [mon]⟩
  | mul a b ha hb =>
    have h := Submodule.mul_mem_mul ha hb
    rw [Submodule.span_mul_span] at h
    refine Submodule.span_mono ?_ h
    rintro _ ⟨_, ⟨u, rfl⟩, _, ⟨v, rfl⟩, rfl⟩
    exact ⟨u ++ v, mon_append u v⟩
  | add a b ha hb => exact add_mem ha hb

/-- The elements whose integral vanishes inside every word. -/
def null (n : ℕ) [NeZero n] : Submodule ℂ (Obs n) where
  carrier := {x | ∀ U m A B, berezin U m (A * x * B) = 0}
  zero_mem' U m A B := by simp
  add_mem' h h' U m A B := by rw [mul_add, add_mul, map_add, h, h', add_zero]
  smul_mem' c x h U m A B := by rw [mul_smul_comm, smul_mul_assoc, map_smul, h, smul_zero]

theorem null_mul_left {x : Obs n} (h : x ∈ null n) (y : Obs n) : y * x ∈ null n := fun U m A B => by
  rw [← mul_assoc]; exact h U m (A * y) B

theorem null_mul_right {x : Obs n} (h : x ∈ null n) (y : Obs n) : x * y ∈ null n := fun U m A B => by
  rw [← mul_assoc, mul_assoc _ y B]; exact h U m A (y * B)

theorem anti (i j : Slot n) : (FreeAlgebra.ι ℂ i * FreeAlgebra.ι ℂ j + FreeAlgebra.ι ℂ j * FreeAlgebra.ι ℂ i : Obs n) ∈ null n := by
  intro U m A B
  induction mem_mon A using Submodule.span_induction with
  | zero => simp
  | add x y _ _ h h' => rw [add_mul, add_mul, map_add, h, h', add_zero]
  | smul c x _ h => rw [smul_mul_assoc, smul_mul_assoc, map_smul, h, smul_zero]
  | mem x hx =>
    obtain ⟨u, rfl⟩ := hx
    induction mem_mon B using Submodule.span_induction with
    | zero => simp
    | add x y _ _ h h' => rw [mul_add, map_add, h, h', add_zero]
    | smul c x _ h => rw [mul_smul_comm, map_smul, h, smul_zero]
    | mem x hx =>
      obtain ⟨v, rfl⟩ := hx
      have : mon u * (FreeAlgebra.ι ℂ i * FreeAlgebra.ι ℂ j + FreeAlgebra.ι ℂ j * FreeAlgebra.ι ℂ i) * mon v =
          mon (u ++ i :: j :: v) + mon (u ++ j :: i :: v) := by
        simp only [mon_append, mon_cons]; noncomm_ring
      rw [this, map_add, berezin_swap, neg_add_cancel]

theorem one_word (i : Slot n) (v : List (Slot n)) :
    FreeAlgebra.ι ℂ i * mon v - (-1 : ℂ) ^ v.length • (mon v * FreeAlgebra.ι ℂ i) ∈ null n := by
  induction v with
  | nil => simp [mon_nil]
  | cons j v ih =>
    have h1 := null_mul_right (anti i j) (mon v)
    have h2 := null_mul_left ih (FreeAlgebra.ι ℂ j)
    convert (null n).sub_mem h1 h2 using 1
    simp only [mon_cons, List.length_cons, pow_succ, mul_neg, mul_one, neg_smul, mul_sub, mul_smul_comm, add_mul, mul_assoc]
    abel

theorem word_word (u v : List (Slot n)) :
    mon u * mon v - (-1 : ℂ) ^ (u.length * v.length) • (mon v * mon u) ∈ null n := by
  induction u with
  | nil => simp [mon_nil]
  | cons i u ih =>
    have h1 := null_mul_left ih (FreeAlgebra.ι ℂ i)
    have h2 := (null n).smul_mem ((-1 : ℂ) ^ (u.length * v.length)) (null_mul_right (one_word i v) (mon u))
    convert (null n).add_mem h1 h2 using 1
    simp only [mon_cons, List.length_cons, Nat.succ_mul, pow_add, mul_sub, sub_mul, smul_sub, mul_smul_comm,
      smul_mul_assoc, smul_smul, mul_assoc]
    abel

/-- Observables with an even (`p = 0`) or odd (`p = 1`) number of slots. -/
def Par (n : ℕ) (p : ZMod 2) : Submodule ℂ (Obs n) :=
  Submodule.span ℂ {x | ∃ l : List (Slot n), (l.length : ZMod 2) = p ∧ x = mon l}

theorem Par.mul {p q : ZMod 2} {x y : Obs n} (hx : x ∈ Par n p) (hy : y ∈ Par n q) : x * y ∈ Par n (p + q) := by
  have h := Submodule.mul_mem_mul hx hy
  unfold Par at h
  rw [Submodule.span_mul_span] at h
  refine Submodule.span_mono ?_ h
  rintro _ ⟨_, ⟨u, hu, rfl⟩, _, ⟨v, hv, rfl⟩, rfl⟩
  exact ⟨u ++ v, by simp [hu, hv], (mon_append u v).symm⟩

theorem Par.scalar (c : ℂ) : algebraMap ℂ (Obs n) c ∈ Par n 0 := by
  rw [Algebra.algebraMap_eq_smul_one]
  exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨[], by simp, mon_nil.symm⟩)

theorem Par.row (f : Slot n → ℂ) : LatticeGap.row f ∈ Par n 1 :=
  Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨[i], by simp, by simp [mon]⟩)

/-- **The exchange rule.** Two observables of definite parity exchange up to a sign, inside every integral. -/
theorem exchange (p q : ZMod 2) : ∃ s : ℂ, ‖s‖ = 1 ∧ ∀ x ∈ Par n p, ∀ y ∈ Par n q, x * y - s • (y * x) ∈ null n := by
  refine ⟨(-1) ^ (p.val * q.val), by simp, fun x hx y hy => ?_⟩
  induction hx using Submodule.span_induction with
  | zero => simp
  | add a b _ _ h h' =>
    convert (null n).add_mem h h' using 1
    simp only [add_mul, mul_add, smul_add]; abel
  | smul c a _ h =>
    convert (null n).smul_mem c h using 1
    rw [smul_mul_assoc, mul_smul_comm, smul_sub, smul_comm c]
  | mem x hx =>
    obtain ⟨u, hu, rfl⟩ := hx
    induction hy using Submodule.span_induction with
    | zero => simp
    | add a b _ _ h h' =>
      convert (null n).add_mem h h' using 1
      simp only [add_mul, mul_add, smul_add]; abel
    | smul c a _ h =>
      convert (null n).smul_mem c h using 1
      rw [smul_mul_assoc, mul_smul_comm, smul_sub, smul_comm c]
    | mem y hy =>
      obtain ⟨v, hv, rfl⟩ := hy
      have e : (-1 : ℂ) ^ (p.val * q.val) = (-1) ^ (u.length * v.length) := by
        rw [← hu, ← hv, ZMod.val_natCast, ZMod.val_natCast, neg_one_pow_eq_pow_mod_two,
          neg_one_pow_eq_pow_mod_two (n := u.length * v.length), ← Nat.mul_mod]
      rw [e]
      exact word_word u v

/-! ## Parity of the polynomials -/

/-- The factor is a gluino field or one of its differences. -/
def isGluino : Factor → Bool
  | (.curv _ _ _, _) => false
  | (.gluino _ _, _) => true

/-- Polynomials with an even or odd number of gluino factors in each word. -/
def RawPar (p : ZMod 2) : Submodule ℂ Raw :=
  Submodule.span ℂ {P | ∃ l : List Factor, (l.countP isGluino : ZMod 2) = p ∧ P = word l}

theorem polyAt_par {p : ZMod 2} {P : Raw} (hP : P ∈ RawPar p) (a : ℝ) (U : Config n) (x : Site n) :
    polyAt a U x P ∈ Par n p := by
  induction hP using Submodule.span_induction with
  | zero => simp
  | add a b _ _ h h' => rw [map_add]; exact add_mem h h'
  | smul c a _ h => rw [map_smul]; exact Submodule.smul_mem _ _ h
  | mem P hP =>
    obtain ⟨l, hl, rfl⟩ := hP
    subst hl
    induction l with
    | nil => simpa [word] using Par.scalar (n := n) 1
    | cons f l ih =>
      have e : word (f :: l) = FreeAlgebra.ι ℂ f * word l := by simp [word]
      rw [e, map_mul, List.countP_cons, Nat.cast_add, add_comm]
      refine Par.mul ?_ ih
      rw [polyAt, FreeAlgebra.lift_ι_apply]
      refine Submodule.smul_mem _ _ ?_
      obtain ⟨g | g, a⟩ := f
      · simpa [isGluino, factorAt] using Par.scalar (n := n) _
      · simpa [isGluino, factorAt] using Par.row (n := n) _

theorem smear_par {tr : Trajectory} (R : Renormalization tr) (i N : ℕ) {V : Label} {p : ZMod 2}
    (h : ∀ γ, R.ren i N V γ ∈ RawPar p) (f : Test) (U : Config (tr.size i N)) : R.smear i N V f U ∈ Par (tr.size i N) p :=
  Submodule.sum_mem _ fun _ _ => Submodule.smul_mem _ _ <| Submodule.sum_mem _ fun γ _ =>
    Submodule.smul_mem _ _ (polyAt_par (h γ) _ _ _)

/-- An element of `null` does not change an expectation. -/
theorem expect_of_null {β m : ℝ} {A B : Config n → Obs n} {s : ℂ} (h : ∀ U, A U - s • B U ∈ null n) :
    expect β m A = s * expect β m B := by
  have e : ∀ U, berezin U m (A U) = s * berezin U m (B U) := fun U => by
    have := h U U m 1 1
    rw [one_mul, mul_one, map_sub, map_smul, sub_eq_zero] at this
    exact this
  unfold expect
  simp only [e]
  rw [← mul_div_assoc, ← MeasureTheory.integral_const_mul]
  congr 2
  funext U; ring

end LatticeDag.Exchange

#print axioms LatticeDag.Exchange.exchange
#print axioms LatticeDag.Exchange.smear_par
#print axioms LatticeDag.Exchange.expect_of_null
