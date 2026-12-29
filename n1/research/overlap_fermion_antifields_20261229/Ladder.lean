import Green

/-!
# Fermion and antifield ladder relations

F creates a fermion in the rotated polarization, G is its adjoint.
b differentiates an antifield, c multiplies by it. Relations are
pointwise on the algebraic pre-Hilbert space.
-/
noncomputable section
open scoped InnerProductSpace
namespace Overlap.Fermion

variable {ι H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

structure Ladder (F G b c : ι → Module.End ℂ H) : Prop where
  adjF : ∀ i x y, ⟪G i x,y⟫_ℂ = ⟪x,F i y⟫_ℂ
  adjB : ∀ i x y, ⟪c i x,y⟫_ℂ = ⟪x,b i y⟫_ℂ
  nil : ∀ i x, F i (F i x) = 0
  swapF : ∀ i j x, F i (F j x) = -F j (F i x)
  one : ∀ i x, F i (G i x) + G i (F i x) = x
  swapG : ∀ i j, i ≠ j → ∀ x, F i (G j x) = -G j (F i x)
  bc : ∀ i j, i ≠ j → ∀ x, b i (c j x) = c j (b i x)
  derivative : ∀ i x, b i (c i x) = c i (b i x) + x
  bb : ∀ i j x, b i (b j x) = b j (b i x)
  bF : ∀ i j x, b i (F j x) = F j (b i x)
  bG : ∀ i j x, b i (G j x) = G j (b i x)
  cF : ∀ i j x, c i (F j x) = F j (c i x)
  cG : ∀ i j x, c i (G j x) = G j (c i x)

def channels (A B : ι → Module.End ℂ H) (i : ι) : Module.End ℂ H := A i * B i

def total (A : ι → Module.End ℂ H) : List ι → Module.End ℂ H
  | [] => 0
  | i :: s => total A s + A i

theorem total_other (A : ι → Module.End ℂ H) (T : Module.End ℂ H)
    (s : List ι) (h : ∀ j ∈ s, ∀ x, T (A j x) = -(A j (T x))) (x : H) :
    T (total A s x) = -(total A s (T x)) := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    rw [total,LinearMap.add_apply,map_add,h i (by simp),
      ih (fun j hj => h j (by simp [hj])),LinearMap.add_apply,neg_add]

theorem total_square (A : ι → Module.End ℂ H)
    (h : ∀ i x, A i (A i x) = 0)
    (ha : ∀ i j x, A i (A j x) = -A j (A i x)) (s : List ι) (x : H) :
    total A s (total A s x) = 0 := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    simp only [total,LinearMap.add_apply,map_add,h,ih]
    rw [total_other A (A i) s (fun j _ => ha i j)]
    abel

theorem total_pair (A B U V : ι → Module.End ℂ H)
    (h : ∀ i x, A i (B i x) + B i (A i x) = U i x + V i x)
    (ha : ∀ i j, i ≠ j → ∀ x, A i (B j x) = -B j (A i x))
    (s : List ι) (hs : s.Nodup) (x : H) :
    total A s (total B s x) + total B s (total A s x) =
      total U s x + total V s x := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    obtain ⟨hi,hs'⟩ := List.nodup_cons.mp hs
    have u := total_other B (A i) s (fun j hj => ha i j (by rintro rfl; exact hi hj)) x
    have v := total_other A (B i) s (fun j hj y => by
      rw [ha j i (by rintro rfl; exact hi hj),neg_neg]) x
    simp only [total,LinearMap.add_apply,map_add]
    rw [u,v]
    calc
      _ = (total A s (total B s x) + total B s (total A s x)) +
        (A i (B i x) + B i (A i x)) := by abel
      _ = _ := by rw [ih hs',h]; abel

theorem lap_total (P : ι → Module.End ℂ H) (s : List ι) (r : ℕ) (x : H) :
    lap P s r x = total P s x + (r : ℂ) • x := by
  induction s with
  | nil => simp [lap,total]
  | cons i s ih =>
    rw [lap,total,LinearMap.add_apply,LinearMap.add_apply,ih]
    abel

variable {F G b c : ι → Module.End ℂ H} (l : Ladder F G b c)
include l

theorem Ladder.adjF' (i : ι) (x y : H) : ⟪F i x,y⟫_ℂ = ⟪x,G i y⟫_ℂ := by
  rw [← inner_conj_symm,← l.adjF,inner_conj_symm]

theorem Ladder.swapStar (i j : ι) (x : H) : G i (G j x) = -G j (G i x) := by
  apply sub_eq_zero.mp
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  rw [inner_sub_left,inner_neg_left,l.adjF,l.adjF,l.adjF,l.adjF,
    l.swapF j i,inner_neg_right,sub_self]

theorem Ladder.commuteF (i j : ι) (h : i ≠ j) (x : H) :
    F j (F i (G i x)) = F i (G i (F j x)) := by
  rw [l.swapF j i,l.swapG j i h.symm,map_neg,neg_neg]

theorem Ladder.commuteG (i j : ι) (h : i ≠ j) (x : H) :
    G j (F i (G i x)) = F i (G i (G j x)) := by
  rw [l.swapStar i j,map_neg,l.swapG i j h,neg_neg]

theorem Ladder.occupations : Occupations (channels F G) := by
  constructor
  · intro i x
    have h := l.one i (G i x)
    replace h := congrArg (F i) h
    rw [map_add,l.nil,zero_add] at h
    exact h
  · intro i j x
    by_cases h : i = j
    · subst j; rfl
    change F i (G i (F j (G j x))) = F j (G j (F i (G i x)))
    rw [l.commuteG i j h,l.commuteF i j h]
  · intro i x y
    change ⟪F i (G i x),y⟫_ℂ = ⟪x,F i (G i y)⟫_ℂ
    rw [l.adjF',l.adjF]

theorem Ladder.nil_channel (i : ι) (x : H) :
    channels F b i (channels F b i x) = 0 := by
  change F i (b i (F i (b i x))) = 0
  rw [l.bF,l.nil]

theorem Ladder.anti_channel (i j : ι) (x : H) :
    channels F b i (channels F b j x) = -channels F b j (channels F b i x) := by
  change F i (b i (F j (b j x))) = -F j (b j (F i (b i x)))
  rw [l.bF,l.bF,l.swapF,l.bb i j]

theorem Ladder.cross_channel (i j : ι) (h : i ≠ j) (x : H) :
    channels F b i (channels G c j x) = -channels G c j (channels F b i x) := by
  change F i (b i (G j (c j x))) = -G j (c j (F i (b i x)))
  rw [l.bG,l.cF,l.swapG i j h,l.bc i j h]

theorem Ladder.channel_formula (i : ι) (x : H) :
    channels F b i (channels G c i x) + channels G c i (channels F b i x) =
      channels F G i x + channels c b i x := by
  change F i (b i (G i (c i x))) + G i (c i (F i (b i x))) =
    F i (G i x) + c i (b i x)
  rw [l.bG,l.cF,l.derivative,map_add,map_add,add_comm (F i (G i (c i (b i x)))),
    add_assoc,l.one]

#print axioms Overlap.Fermion.Ladder
#print axioms Overlap.Fermion.channels
#print axioms Overlap.Fermion.total
#print axioms Overlap.Fermion.total_other
#print axioms Overlap.Fermion.total_square
#print axioms Overlap.Fermion.total_pair
#print axioms Overlap.Fermion.lap_total
#print axioms Overlap.Fermion.Ladder.adjF'
#print axioms Overlap.Fermion.Ladder.swapStar
#print axioms Overlap.Fermion.Ladder.commuteF
#print axioms Overlap.Fermion.Ladder.commuteG
#print axioms Overlap.Fermion.Ladder.occupations
#print axioms Overlap.Fermion.Ladder.nil_channel
#print axioms Overlap.Fermion.Ladder.anti_channel
#print axioms Overlap.Fermion.Ladder.cross_channel
#print axioms Overlap.Fermion.Ladder.channel_formula

end Overlap.Fermion
