import Split

/-!
A split injection whose image is the full common raising kernel.
No rank formula or characteristic-p lifting is required.
-/
namespace SparseInverse.Split
universe u
variable {V : Type u} {a m b : Nat} {A G H S : Mat} {d : Int}

structure Frame (a m b : Nat) (A G H S : Mat) (d : Int) : Prop
    extends Witness a m b A G H S d where
  inverse : On (fun i => check A (H i) i d) 0 a

def UniqueImage (M : ZModule V) (a m : Nat) (A : Mat) : Prop :=
  ∀ y z : Nat → V, (∀ i : Nat, i < m → M.dot (A i) y = M.dot (A i) z) →
    ∀ j : Nat, j < a → y j = z j

def SpansKernel (M : ZModule V) (a m b : Nat) (A G : Mat) : Prop :=
  ExactAt M m b A G ∧ UniqueImage M a m A

theorem Frame.unique (h : Frame a m b A G H S d) (M : ZModule V) (hu : UnitAt M d) :
    UniqueImage M a m A := by
  obtain ⟨u,hl,_⟩ := hu
  intro y z e j hj
  have inv := h.inverse j (Nat.zero_le _) hj
  have same := dot_congr M (H j) m (h.domainH j (Nat.zero_le _) hj) _ _ e
  rw [M.action A (H j) j d inv y, M.action A (H j) j d inv z] at same
  exact (hl _).symm.trans ((congrArg u same).trans (hl _))

theorem Frame.basis (h : Frame a m b A G H S d) (M : ZModule V) (hu : RationalAction M) :
    SpansKernel M a m b A G :=
  ⟨h.toWitness.rational M hu, h.unique M (hu d h.nonzero)⟩

#print axioms Frame.unique
#print axioms Frame.basis
end SparseInverse.Split
