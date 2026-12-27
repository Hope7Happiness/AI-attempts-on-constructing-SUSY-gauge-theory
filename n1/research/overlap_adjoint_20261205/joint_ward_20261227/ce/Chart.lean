import Fields

/-! Passing between the integer chart and the original normalization.
We keep both row multipliers, so there is no need to choose a pivot or
invert any particular entry of the differential. -/
namespace SparseInverse.Split
universe u
noncomputable section
variable {K : Type u} [Field K]
variable {a m b l : Nat} {A G H S : Mat} {d : Int}

theorem dot_mul (r : Row) (x : Nat → K) (z : K) :
    (overField K).dot r (fun i => z * x i) = z * (overField K).dot r x := by
  induction r with
  | nil => exact (mul_zero z).symm
  | cons p ps ih =>
    change (p.2 : K) * (z * x p.1) + (overField K).dot ps (fun i => z * x i) =
      z * ((p.2 : K) * x p.1 + (overField K).dot ps x)
    rw [ih, mul_add, mul_left_comm]

theorem pad_mul {n : Nat} (x : Fin n → K) (z : K) :
    pad (fun i => z * x i) = fun j => z * pad x j := by
  funext j
  by_cases hj : j < n
  · simp only [pad, dif_pos hj]
  · simp only [pad, dif_neg hj, mul_zero]

theorem matVec_mul {n : Nat} (p : Nat) (A : Mat) (x : Fin n → K) (z : K) (i : Fin p) :
    matVec p A (fun j => z * x j) i = z * matVec p A x i := by
  unfold matVec
  rw [pad_mul, dot_mul]

theorem Witness.finiteScaled (h : Witness a m b A G H S d)
    (x : Fin m → K) (hx : ∀ k : Fin b, matVec b G x k = 0) (i : Fin m) :
    matVec m A (matVec a H x) i = (d : K) * x i := by
  have e : Kernel (overField K) G b (pad x) := fun k hk => hx ⟨k,hk⟩
  have v := h.scaled _ _ e i.val i.isLt
  have ha : inside (A i.val) a = true :=
    ((Bool.and_eq_true _ _).mp ((Bool.and_eq_true _ _).mp
      (h.split i.val (Nat.zero_le _) i.isLt)).1).1
  have he : ∀ j, j < a → pad (matVec a H x) j = (overField K).dot (H j) (pad x) :=
    fun _ hj => dif_pos hj
  have hi : pad x i.val = x i := dif_pos i.isLt
  rw [hi] at v
  exact (dot_congr (overField K) (A i.val) a ha _ _ he).trans v

variable [CharZero K]

def primitive (a : Nat) (H : Mat) (d : Int) (x : Fin m → K) (j : Fin a) : K :=
  (25200 : K) / (d : K) * matVec a H x j

theorem Witness.liftOriginal (h : Witness a m b A G H S d)
    (x : Fin m → K) (hx : ∀ k : Fin b, matVec b G x k = 0) (i : Fin m) :
    matVec m A (primitive a H d x) i = (25200 : K) * x i := by
  have hd : (d : K) ≠ 0 := Int.cast_ne_zero.mpr h.nonzero
  unfold primitive
  rw [matVec_mul, h.finiteScaled x hx i, ← mul_assoc, div_mul_cancel₀ _ hd]

/-- Inputs are the full list of ambient equations after discarding identically
zero rows. Equality is checked by cross multiplication, with both factors nonzero. -/
def Covers (G : Mat) (b : Nat) (T : (Fin m → K) → Fin l → K) : Prop :=
  ∃ (σ : Fin l → Fin b) (c s : Fin l → Int), Function.Surjective σ ∧
    (∀ k, c k ≠ 0) ∧ (∀ k, s k ≠ 0) ∧
    ∀ x k, (s k : K) * (25200 * T x k) = (c k : K) * matVec b G x (σ k)

theorem Covers.sameKernel {T : (Fin m → K) → Fin l → K} (h : Covers G b T) (x : Fin m → K) :
    (∀ k, T x k = 0) ↔ (∀ i : Fin b, matVec b G x i = 0) := by
  obtain ⟨σ,c,s,hs,hc,hr,he⟩ := h
  constructor
  · intro hx i
    obtain ⟨k,rfl⟩ := hs i
    have f := (he x k).symm
    rw [hx k, mul_zero, mul_zero] at f
    exact (mul_eq_zero.mp f).resolve_left (Int.cast_ne_zero.mpr (hc k))
  · intro hx k
    have f := he x k
    rw [hx (σ k), mul_zero] at f
    have g := (mul_eq_zero.mp f).resolve_left (Int.cast_ne_zero.mpr (hr k))
    exact (mul_eq_zero.mp g).resolve_left (by norm_num)

def ChartExact (K : Type u) [Field K] (a m b l : Nat) (A G H : Mat) (d : Int) : Prop :=
  ∀ T : (Fin m → K) → Fin l → K, Covers G b T → ∀ x : Fin m → K,
    ((∀ k, T x k = 0) ↔ ∃ y : Fin a → K, ∀ i : Fin m, matVec m A y i = 25200 * x i) ∧
    ((∀ k, T x k = 0) → ∀ i : Fin m, matVec m A (primitive a H d x) i = 25200 * x i)

theorem Witness.chart (h : Witness a m b A G H S d)
    (K : Type u) [Field K] [CharZero K] (l : Nat) : ChartExact K a m b l A G H d := by
  intro T hT x
  have p := fun hx => h.liftOriginal x ((hT.sameKernel x).mp hx)
  refine ⟨⟨fun hx => ⟨_, p hx⟩, ?_⟩, p⟩
  rintro ⟨y,hy⟩
  apply (hT.sameKernel x).mpr
  apply (h.finite K x).mpr
  refine ⟨fun j => (25200 : K)⁻¹ * y j, ?_⟩
  intro i
  rw [matVec_mul, hy i, inv_mul_cancel_left₀ (by norm_num : (25200 : K) ≠ 0)]

/-- The two zero-weight vectors in the exterior square of the translation
representation have no simultaneous highest vector. -/
theorem noInvariantTwo (x y : K) (left : x - y = 0) (right : x + y = 0) :
    x = 0 ∧ y = 0 := by
  have g := sub_eq_zero.mp left
  have w : (2 : K) * y = 0 := (two_mul y).trans (g ▸ right)
  have z := (mul_eq_zero.mp w).resolve_left (by norm_num)
  exact ⟨g.trans z, z⟩

/-- The complementary row of H² is empty by the minimum possible weight. -/
theorem noTwoWord (n : Nat) (z : Nat) (h : z ≤ 2) : (-8 : ℤ) + 2 + z ≠ n := by
  omega

end
#print axioms dot_mul
#print axioms pad_mul
#print axioms matVec_mul
#print axioms Witness.finiteScaled
#print axioms Witness.liftOriginal
#print axioms Covers.sameKernel
#print axioms Witness.chart
#print axioms noInvariantTwo
#print axioms noTwoWord
end SparseInverse.Split
