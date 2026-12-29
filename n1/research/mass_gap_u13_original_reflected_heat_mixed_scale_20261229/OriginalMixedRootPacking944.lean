import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Floor.Defs
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

/-! Counting original groups at one lifted lattice root. Rescale the
physical separation before rounding. No dependence on number of labels
or period once actual separated group centers have been chosen. -/
noncomputable section
namespace XuGap
set_option maxHeartbeats 1000000

theorem originalRootPackingGrid944 {m R:ℕ} (x:Fin m→Fin 4→ℝ)
    (box:∀ i k,-(R:ℝ)≤x i k ∧ x i k≤(R:ℝ))
    (sep:∀ i j,i≠j→∃ k:Fin 4,1≤|x i k-x j k|) :
    m≤(2*R+1)^4 := by
  have low (i:Fin m) (k:Fin 4) : 0≤⌊x i k⌋+(R:ℤ) := by
    have e : -(R:ℤ)≤⌊x i k⌋ := (Int.le_floor).mpr (by exact_mod_cast (box i k).1)
    omega
  have high (i:Fin m) (k:Fin 4) :
      (⌊x i k⌋+(R:ℤ)).toNat<2*R+1 := by
    have e: (⌊x i k⌋:ℝ)≤(R:ℝ):=(Int.floor_le _).trans (box i k).2
    have f: ⌊x i k⌋≤(R:ℤ):=by exact_mod_cast e
    omega
  let b (i:Fin m) (k:Fin 4) : Fin (2*R+1):=
    ⟨(⌊x i k⌋+(R:ℤ)).toNat,high i k⟩
  have inj:Function.Injective b:=by
    intro i j eq
    by_contra h
    obtain ⟨k,hk⟩:=sep i j h
    have ee: (⌊x i k⌋+(R:ℤ)).toNat=(⌊x j k⌋+(R:ℤ)).toNat :=
      congrArg Fin.val (congrFun eq k)
    have f: ⌊x i k⌋=⌊x j k⌋:=by
      have hi:=low i k
      have hj:=low j k
      omega
    have lo1:=Int.floor_le (x i k)
    have hi1:=Int.lt_floor_add_one (x i k)
    have lo2:=Int.floor_le (x j k)
    have hi2:=Int.lt_floor_add_one (x j k)
    rw [f] at lo1 hi1
    have ab : |x i k-x j k|<1 := (abs_lt).mpr ⟨by linarith,by linarith⟩
    exact (not_lt_of_ge hk) ab
  simpa using Fintype.card_le_of_injective b inj

/-- In four dimensions a group pair at Euclidean distance ε has
some coordinate difference at least ε/2. The premises below state
that coordinate consequence directly, avoiding a norm convention. -/
theorem originalRootPackingPhysical944 {m R:ℕ} {ε:ℝ} (hε:0<ε)
    (x:Fin m→Fin 4→ℝ)
    (box:∀ i k,-(R:ℝ)*ε≤x i k∧x i k≤(R:ℝ)*ε)
    (sep:∀ i j,i≠j→∃ k:Fin 4,ε/2≤|x i k-x j k|) :
    m≤(4*R+1)^4 := by
  have pos:0<ε/2:=by linarith
  have z:=originalRootPackingGrid944 (R:=2*R) (fun i k=>x i k/(ε/2)) (by
    intro i k
    push_cast
    exact ⟨(le_div_iff₀ pos).mpr (by nlinarith [ (box i k).1]),
      (div_le_iff₀ pos).mpr (by nlinarith [(box i k).2])⟩) (by
    intro i j h
    obtain ⟨k,hk⟩:=sep i j h
    refine ⟨k,?_⟩
    rw [← sub_div,abs_div,abs_of_pos pos]
    exact (le_div_iff₀ pos).mpr (by simpa using hk))
  simpa [←Nat.mul_assoc] using z

#print axioms XuGap.originalRootPackingGrid944
#print axioms XuGap.originalRootPackingPhysical944
end XuGap
