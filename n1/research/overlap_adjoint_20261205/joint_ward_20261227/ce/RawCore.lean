import SingletCore

/-! The uncompressed chain. X and Y are the raw (25200 times) differentials,
E and F are the stacked raising maps, and U,V are bases for their kernels.
The right differential is actually multiplied by V, including its zero rows. -/
namespace SparseInverse.Split
universe u
variable {W : Type u} (M : ZModule W)

private theorem shift_int (T : Mat) (r z : Row) (x : Nat → Int) :
    dot (shift 1 r) (fun i => dot (stack 1 (fun _ => z) T i) x) =
    dot r (fun i => dot (T i) x) := by
  induction r with
  | nil => rfl
  | cons p ps ih =>
    change p.2 * dot (stack 1 (fun _ => z) T (p.1+1)) x +
        dot (shift 1 ps) (fun i => dot (stack 1 (fun _ => z) T i) x) =
      p.2 * dot (T p.1) x + dot ps (fun i => dot (T i) x)
    have hj : stack 1 (fun _ => z) T (p.1+1) = T p.1 := by
      rw [stack, if_neg (Nat.not_lt_of_ge (Nat.le_add_left 1 p.1)), Nat.add_sub_cancel]
    rw [hj, ih]

/-- Evaluate a formal sparse product on arbitrary additive carriers. -/
theorem product_action (T : Mat) (r : Row) (x : Nat → W) :
    M.dot (product T r) x = M.dot r (fun i => M.dot (T i) x) := by
  let P := stack 1 (fun _ => product T r) T
  let s : Row := (0, -1) :: shift 1 r
  have rel : ∀ v : Nat → Int, dot s (fun i => dot (P i) v) = 0 := by
    intro v
    change (-1 : Int) * dot (product T r) v +
      dot (shift 1 r) (fun i => dot (stack 1 (fun _ => product T r) T i) v) = 0
    rw [shift_int, dot_product, Int.neg_mul, Int.one_mul]
    exact Int.add_left_neg _
  have h := M.of_columns P s 0 0 (fun k => by rw [rel, Int.zero_mul]) x
  rw [M.zero_smul] at h
  change M.add (M.smul (-1) (M.dot (product T r) x))
    (M.dot (shift 1 r) (fun i => M.dot (stack 1 (fun _ => product T r) T i) x)) = M.zero at h
  rw [dot_shift] at h
  exact ((M.add_zero _).symm.trans (by
    rw [← h, ← M.add_assoc, M.add_neg, M.zero_add]))

def compose (Y V : Mat) : Mat := fun i => product V (Y i)

def incomingTest (u : Nat) (U V X A : Mat) (i : Nat) : Bool :=
  inside (X i) u && decide (product U (X i) = product A (V i))

def outgoingTest (v m : Nat) (V Y A : Mat) (i : Nat) : Bool :=
  inside (Y i) v && cycleTest m A (compose Y V) i

structure Square (u v a m t : Nat) (U V X Y A H S : Mat) (d : Int) : Prop where
  incoming : On (incomingTest u U V X A) 0 v
  outgoing : On (outgoingTest v m V Y A) 0 t
  splitRows : On (splitTest a t A (compose Y V) H S d) 0 m
  domainH : On (fun k => inside (H k) m) 0 a
  nonzero : d ≠ 0

/-- On the middle kernel of F, every Y-cycle is an X-image of an E-invariant
vector and conversely. No injective codomain basis is needed. -/
def AmbientExact (u v t e f : Nat) (E F X Y : Mat) : Prop :=
  (∀ i : Nat, i < v → inside (X i) u = true) ∧
  (∀ i : Nat, i < t → inside (Y i) v = true) ∧
  ∀ x : Nat → W, Kernel M F f x →
    (Kernel M Y t x ↔ ∃ y : Nat → W, Kernel M E e y ∧ ∀ i : Nat, i < v → M.dot (X i) y = x i)

namespace Square
variable {u v a m t e f : Nat} {U V E F X Y A H S : Mat} {d : Int}
variable (h : Square u v a m t U V X Y A H S d)
include h

theorem reduced : Witness a m t A (compose Y V) H S d where
  nonzero := h.nonzero
  square := fun i hi hi' => (Bool.and_eq_true _ _ |>.mp (h.outgoing i hi hi')).2
  split := h.splitRows
  domainH := h.domainH

theorem incomingAction (y w : Nat → W)
    (hy : ∀ j, j < u → M.dot (U j) w = y j) (i : Nat) (hi : i < v) :
    M.dot (X i) y = M.dot (V i) (fun j => M.dot (A j) w) := by
  obtain ⟨hb,hp⟩ : inside (X i) u = true ∧ decide (product U (X i) = product A (V i)) = true :=
    (Bool.and_eq_true _ _).mp (h.incoming i (Nat.zero_le _) hi)
  rw [← dot_congr M (X i) u hb _ y hy, ← product_action, of_decide_eq_true hp, product_action]

theorem outgoingAction (x z : Nat → W)
    (hx : ∀ j, j < v → M.dot (V j) z = x j) (i : Nat) (hi : i < t) :
    M.dot (compose Y V i) z = M.dot (Y i) x := by
  have insideY : inside (Y i) v = true :=
    (Bool.and_eq_true _ _ |>.mp (h.outgoing i (Nat.zero_le _) hi)).1
  exact (product_action M V (Y i) z).trans (dot_congr M (Y i) v insideY _ _ hx)

theorem transfer (hu : RationalAction M)
    (prev : SpansKernel M a u e U E) (mid : SpansKernel M m v f V F)
    (bounds : ∀ i, i < v → inside (V i) m = true) :
    AmbientExact M u v t e f E F X Y := by
  refine ⟨fun i hi => (Bool.and_eq_true _ _ |>.mp (h.incoming i (Nat.zero_le _) hi)).1,
    fun i hi => (Bool.and_eq_true _ _ |>.mp (h.outgoing i (Nat.zero_le _) hi)).1, ?_⟩
  intro x hF
  obtain ⟨z,hz⟩ := (mid.1 x).mp hF
  have pass := h.outgoingAction M x z hz
  have exactAt := h.reduced.rational M hu z
  constructor
  · intro hx
    obtain ⟨w, hw⟩ := exactAt.mp (fun i hi => (pass i hi).trans (hx i hi))
    let y := fun j => M.dot (U j) w
    refine ⟨y,(prev.1 y).mpr ⟨w,fun _ _ => rfl⟩,?_⟩
    intro i hi
    rw [h.incomingAction M y w (fun _ _ => rfl) i hi]
    have vp : ∀ j, j < m → M.dot (A j) w = z j := hw
    exact (dot_congr M (V i) m (bounds i hi) _ z vp).trans (hz i hi)
  · rintro ⟨y,hy,he⟩ i hi
    obtain ⟨w,hw⟩ := (prev.1 y).mp hy
    have eq : ∀ k, k < v → M.dot (V k) (fun j => M.dot (A j) w) = M.dot (V k) z :=
      fun k hk => (h.incomingAction M y w hw k hk).symm.trans ((he k hk).trans (hz k hk).symm)
    have image : Boundary M A m z := ⟨w,mid.2 _ _ eq⟩
    exact (pass i hi).symm.trans (exactAt.mpr image i hi)

end Square
theorem Frame.insideA {a m b : Nat} {A G H S : Mat} {d : Int}
    (h : Frame a m b A G H S d) (i : Nat) (hi : i < m) : inside (A i) a = true :=
  ((Bool.and_eq_true _ _).mp ((Bool.and_eq_true _ _).mp (h.split i (Nat.zero_le _) hi)).1).1
theorem Frame.insideG {a m b : Nat} {A G H S : Mat} {d : Int}
    (h : Frame a m b A G H S d) (i : Nat) (hi : i < b) : inside (G i) m = true :=
  ((Bool.and_eq_true _ _).mp (h.square i (Nat.zero_le _) hi)).1
#print axioms Frame.insideA
#print axioms Frame.insideG
#print axioms product_action
#print axioms Square.reduced
#print axioms Square.incomingAction
#print axioms Square.outgoingAction
#print axioms Square.transfer
end SparseInverse.Split
