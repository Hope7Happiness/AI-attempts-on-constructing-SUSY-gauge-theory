import XuGap.BoostSelection

/-!
# The point primitive in all dotted frames

Project the primitive of the scalar relation in one reference
frame, then rotate. The Casimir on the remaining point fields
is indexed by spin 3/2, 5/2, ... . The fundamental component
transforms by one common linear map of the dotted spinor.
-/
noncomputable section
namespace XuGap

/-- Representation data for the point fields. The projection takes
the odd, left scalar, dotted weight 1/2 component. The target
projection takes even left scalars of dotted weight zero. -/
structure DottedSpin (V Z : Type*) [AddCommGroup V] [Module ℂ V]
    [AddCommGroup Z] [Module ℂ Z] where
  q : Module.End ℂ V
  source : Module.End ℂ V
  target : Module.End ℂ V
  proj : ∀ v, q (source v) = target (q v)
  casimir : Module.End ℂ V
  first : Module.End ℂ V
  fundamental : V →ₗ[ℂ] Z →ₗ[ℂ] V
  component : ℕ → Module.End ℂ V
  finite : ∀ v, ∃ s : Finset ℕ, source v = first v + ∑ k ∈ s, component k v
  small : ∀ v, casimir (first v) = (3/4:ℂ) • first v
  large : ∀ k v, casimir (component k v) =
    (((k:ℂ)+3/2)*((k:ℂ)+5/2)) • component k v

variable {V Z : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup Z] [Module ℂ Z]
  (D : DottedSpin V Z)

structure DottedFrame (z : Z) (q : Module.End ℂ V) where
  act : Module.End ℂ V
  rotate : ∀ v, q (act v) = act (D.q v)
  commute : ∀ v, D.casimir (act v) = act (D.casimir v)
  column : ∀ v, act (D.first v) = D.fundamental v z

def DottedSpin.High (v : V) :=
  ∃ (s : Finset ℕ) (a : ℕ → V), v = ∑ k ∈ s, a k ∧
    ∀ k ∈ s, D.casimir (a k) = (((k:ℂ)+3/2)*((k:ℂ)+5/2)) • a k

variable {D} {z : Z} {q : Module.End ℂ V} (g : DottedFrame D z q)

def DottedFrame.Y (v : V) : V := g.act (D.source v)

def DottedFrame.higher (v : V) : V := g.Y v - D.fundamental v z

theorem DottedFrame.project_root (v x : V) (h : x = D.q v)
    (ht : D.target x = x) (hg : g.act x = x) : x = q (g.Y v) := by
  rw [DottedFrame.Y, g.rotate, D.proj, ← h, ht, hg]

include g in
theorem DottedFrame.small (v : V) :
    D.casimir (D.fundamental v z) = (3/4:ℂ) • D.fundamental v z := by
  rw [← g.column, g.commute, D.small, map_smul]

theorem DottedFrame.high (v : V) : D.High (g.higher v) := by
  obtain ⟨s,h⟩ := D.finite v
  refine ⟨s, fun k => g.act (D.component k v), ?_, ?_⟩
  · rw [DottedFrame.higher, DottedFrame.Y, h, map_add, g.column, map_sum,
      add_sub_cancel_left]
  · intro k _
    rw [g.commute, D.large, map_smul]

theorem DottedFrame.split (v : V) :
    g.Y v = D.fundamental v z + g.higher v := by
  rw [DottedFrame.higher, add_sub_cancel]

#print axioms XuGap.DottedFrame.project_root
#print axioms XuGap.DottedFrame.small
#print axioms XuGap.DottedFrame.high
#print axioms XuGap.DottedFrame.split

end XuGap
