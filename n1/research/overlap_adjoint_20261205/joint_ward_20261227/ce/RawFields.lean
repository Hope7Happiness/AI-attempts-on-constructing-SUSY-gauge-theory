import RawCore
import Chart

namespace SparseInverse.Split
universe u
noncomputable section
variable {K : Type u} [Field K] [CharZero K]
variable {a m b n t e f : Nat} {A G H S E F X Y : Mat} {d : Int}

/-- Equality of the differential kernel and invariant image, in the original
normalization. The carrier consists of arbitrary vectors on the full input
and middle weight-zero word lists, with simultaneous raising constraints. -/
def NormalizedExact (K : Type u) [Field K] (n m t e f : Nat) (E F X Y : Mat) : Prop :=
  ∀ x : Fin m → K, (∀ k : Fin f, matVec f F x k = 0) →
    ((∀ k : Fin t, matVec t Y x k / 25200 = 0) ↔
      ∃ y : Fin n → K, (∀ j : Fin e, matVec e E y j = 0) ∧
        ∀ i : Fin m, matVec m X y i / 25200 = x i)

def ZeroDomain (K : Type u) [Field K] (m b : Nat) (G : Mat) : Prop :=
  ∀ x : Fin m → K, (∀ j : Fin b, matVec b G x j = 0) → x = 0

theorem Frame.empty (h : Frame 0 m b A G H S d) (K : Type u) [Field K] [CharZero K] :
    ZeroDomain K m b G := by
  intro x hx
  obtain ⟨y,hy⟩ := (h.toWitness.finite K x).mp hx
  funext i
  have z : pad y = fun _ => (0 : K) := by
    funext j
    exact dif_neg (Nat.not_lt_zero _)
  exact (hy i).symm.trans ((overField K).dot_zero _ (pad y) (fun j => congrFun z j))

theorem AmbientExact.normalized (h : AmbientExact (overField K) n m t e f E F X Y)
    (he : ∀ i, i < e → inside (E i) n = true) :
    NormalizedExact K n m t e f E F X Y := by
  have hn : (25200 : K) ≠ 0 := by norm_num
  intro x hF
  let z := fun j => (25200 : K) * x j
  have ze : ∀ i : Fin m, pad z i.val = 25200 * x i := fun i => dif_pos i.isLt
  have gz : Kernel (overField K) F f (pad z) := by
    intro i hi
    change matVec f F (fun j => (25200 : K) * x j) ⟨i,hi⟩ = 0
    rw [matVec_mul, hF, mul_zero]
  have eq : (∀ k : Fin t, matVec t Y x k / 25200 = 0) ↔
      Kernel (overField K) Y t (pad z) := by
    constructor
    · intro hx k hk
      change matVec t Y (fun j => (25200 : K) * x j) ⟨k,hk⟩ = 0
      have hz : matVec t Y x ⟨k,hk⟩ = 0 :=
        (div_eq_zero_iff.mp (hx ⟨k,hk⟩)).resolve_right hn
      rw [matVec_mul, hz, mul_zero]
    · intro hz k
      have u : matVec t Y (fun j => (25200 : K) * x j) k = 0 := hz k.val k.isLt
      rw [matVec_mul] at u
      rw [(mul_eq_zero.mp u).resolve_left hn, zero_div]
  rw [eq,h.2.2 (pad z) gz]
  constructor
  · rintro ⟨y,hy,hxy⟩
    let w : Fin n → K := fun i => y i.val
    have hw : ∀ j, j < n → pad w j = y j := fun _ hj => dif_pos hj
    refine ⟨w,?_,?_⟩
    · intro i
      exact (dot_congr (overField K) _ n (he i.val i.isLt) _ y hw).trans (hy i.val i.isLt)
    · intro i
      have wxy : matVec m X w i = 25200 * x i :=
        (dot_congr (overField K) _ n (h.1 i.val i.isLt) _ y hw).trans
          ((hxy i.val i.isLt).trans (ze i))
      rw [wxy, mul_comm, mul_div_cancel_right₀ _ hn]
  · rintro ⟨y,hy,hxy⟩
    refine ⟨pad y,fun j hj => hy ⟨j,hj⟩,?_⟩
    intro i hi
    have hh := (div_eq_iff hn).mp (hxy ⟨i,hi⟩)
    rw [mul_comm] at hh
    exact hh.trans (ze ⟨i,hi⟩).symm

end
#print axioms Frame.empty
#print axioms AmbientExact.normalized
end SparseInverse.Split
